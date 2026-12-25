// SPDX-License-Identifier: GPL-2.0-only
/*
 * tbx505x_qg_ro v4 - READ-ONLY battery telemetry for the Lenovo TB-X505X (PMI632).
 *
 * Reads, never writes, PMI632 registers through the regmap that the existing
 * qcom-spmi-pmic driver owns for SPMI USID 2:
 *   QG   0x4808 STATUS1 (QG_OK bit7, BATTERY_PRESENT bit0), 0x480A STATUS3 ([3:0] FIFO length)
 *   QG   0x4870 S7 PON OCV (u16), 0x4880 S2 average V (u16)
 *   QG   0x488B..0x488E I accumulator (24 bit) + sample count (8 bit)
 *   QG   0x48A0.. I FIFO (8 x s16, interval averages), 0x48C0 LAST_ADC_V, 0x48C2 LAST_ADC_I
 *   CHGR 0x1006 BATTERY_CHARGER_STATUS_1 ([2:0] charger state), 0x1007 STATUS_2 (bit1 BAT_OV)
 *   USB  0x1310 USBIN INT_RT_STS (bit4 USBIN plugged)
 * No QG hold bits, no SDAM, no SMB5 configuration: it relies on boot firmware
 * having left the QG running (verified live 2026-12-06 and 2026-12-14).
 *
 * Capacity: coulomb counting from the QG hardware accumulator, anchored at
 * probe from the power-on OCV (or a voltage estimate), set to 100 % at
 * charge termination, and pulled slowly toward the voltage-based estimate
 * while discharging so it cannot drift without bound.
 * Full capacity is the design value (4850 mAh); the stock learned capacity in
 * SDAM is empty on this device.
 */
#include <linux/device.h>
#include <linux/err.h>
#include <linux/hwmon.h>
#include <linux/hwmon-sysfs.h>
#include <linux/ktime.h>
#include <linux/module.h>
#include <linux/mutex.h>
#include <linux/of.h>
#include <linux/of_platform.h>
#include <linux/platform_device.h>
#include <linux/pm.h>
#include <linux/power_supply.h>
#include <linux/regmap.h>
#include <linux/sysfs.h>
#include <linux/workqueue.h>

#include "tbx505x_qg_ro_conv.h"
#include "tbx505x_qg_cc.h"

#define QG_BASE			0x4800
#define QG_PERPH_TYPE		(QG_BASE + 0x04)
#define QG_STATUS1		(QG_BASE + 0x08)
#define QG_OK_BIT		BIT(7)
#define QG_BATT_PRESENT_BIT	BIT(0)
#define QG_STATUS3		(QG_BASE + 0x0A)
#define QG_S7_PON_OCV_V		(QG_BASE + 0x70)
#define QG_S2_AVG_V		(QG_BASE + 0x80)
#define QG_I_ACCUM		(QG_BASE + 0x8B)	/* 3 bytes + ACCUM_CNT at 0x8E */
#define QG_I_FIFO0		(QG_BASE + 0xA0)
#define QG_FIFO_LEN		8
#define QG_LAST_ADC_V		(QG_BASE + 0xC0)
#define QG_LAST_ADC_I		(QG_BASE + 0xC2)
#define QG_TYPE_VAL		0x0D
#define QG_SUBTYPE_VAL		0x03
#define QG_INVALID_RAW		0x8000

#define CHGR_BASE		0x1000
#define CHGR_PERPH_TYPE		(CHGR_BASE + 0x04)
#define CHGR_STATUS1		(CHGR_BASE + 0x06)
#define CHGR_STATUS2		(CHGR_BASE + 0x07)
#define CHGR_BAT_OV_BIT		BIT(1)
#define CHGR_TYPE_VAL		0x02
#define CHGR_SUBTYPE_VAL	0x80

#define USBIN_INT_RT_STS	0x1310
#define USBIN_PLUGIN_RT_BIT	BIT(4)

/* donor smb5-reg.h BATTERY_CHARGER_STATUS_1 enum */
#define CHG_ST_TRICKLE		1
#define CHG_ST_PRE		2
#define CHG_ST_FULLON		3
#define CHG_ST_TAPER		4
#define CHG_ST_TERMINATE	5

#define COHERENT_TRIES		4
#define QGRO_POLL_MS		5000
#define QGRO_GAP_MS		(4 * QGRO_POLL_MS)	/* longer = suspend or stall */
#define QGRO_MAX_STEP		17	/* display: ~1 % per 30 s at a 5 s poll */
#define QGRO_DESIGN_UAH		4850000LL	/* stock profile ATL/Sunwoda 4850 mAh */
#define QGRO_FULL_UAS		(QGRO_DESIGN_UAH * 3600)
#define QGRO_BLEND_SHIFT	9	/* pull 1/512 of the error per poll: ~43 min */
#define QGRO_FULL_TAPER_UA	120000	/* taper with less charge current = full */
#define QGRO_PON_MAX_UPTIME_S	180	/* PON OCV is only trusted right after boot */
#define QGRO_EMA_SHIFT		4	/* current average for time-to estimates: ~80 s */

struct qgro {
	struct device *dev;
	struct device *pmic;	/* SPMI USID 2 device, reference held */
	struct regmap *map;
	struct mutex lock;	/* serialises coherent multi-byte reads */
	struct power_supply *psy;
	struct power_supply *usb_psy;
	struct delayed_work work;

	struct mutex est_lock;	/* protects everything below */
	bool have_cc;		/* accumulator snapshot valid */
	bool ema_seeded;
	struct qgcc_snap snap;
	ktime_t snap_t;
	long long q_uas;	/* remaining charge, uA*s; < 0 = unknown */
	long long counter_uas;	/* net counted since load, positive = into battery */
	long long avg_ua;	/* last accumulator average, donor sign */
	long long ema_ua;	/* smoothed, donor sign */
	int soc;		/* displayed percent*100, -1 = unknown */
	int status;		/* POWER_SUPPLY_STATUS_* */
	int usb_online;
	int vest;		/* voltage-based estimate, percent*100 */
	long long last_ocv_uv;
	unsigned int gaps, restarts, anchors_full;
	const char *anchor;
};

static struct platform_device *qgro_pdev;

static int qgro_read_u8(struct qgro *q, unsigned int reg, unsigned int *val)
{
	return regmap_read(q->map, reg, val);
}

/* Read n bytes twice; accept only identical consecutive results. */
static int qgro_read_coherent(struct qgro *q, unsigned int reg, u8 *out, int n)
{
	u8 a[4], b[4];
	int i, rc;

	if (n > 4)
		return -EINVAL;
	mutex_lock(&q->lock);
	rc = regmap_bulk_read(q->map, reg, a, n);
	for (i = 0; !rc && i < COHERENT_TRIES; i++) {
		rc = regmap_bulk_read(q->map, reg, b, n);
		if (rc)
			break;
		if (!memcmp(a, b, n)) {
			memcpy(out, a, n);
			mutex_unlock(&q->lock);
			return 0;
		}
		memcpy(a, b, n);
	}
	mutex_unlock(&q->lock);
	return rc ? rc : -EAGAIN;
}

static int qgro_read_u16_coherent(struct qgro *q, unsigned int reg, unsigned int *val)
{
	u8 b[2];
	int rc = qgro_read_coherent(q, reg, b, 2);

	if (!rc)
		*val = b[0] | (b[1] << 8);
	return rc;
}

static int qgro_qg_ready(struct qgro *q)
{
	unsigned int st;
	int rc = qgro_read_u8(q, QG_STATUS1, &st);

	if (rc)
		return rc;
	if (!(st & QG_OK_BIT) || !(st & QG_BATT_PRESENT_BIT))
		return -ENODATA;
	return 0;
}

static int qgro_read_vi(struct qgro *q, long long *v_uv, long long *i_ua)
{
	unsigned int rv, ri;
	int rc = qgro_qg_ready(q);

	if (!rc)
		rc = qgro_read_u16_coherent(q, QG_LAST_ADC_V, &rv);
	if (!rc)
		rc = qgro_read_u16_coherent(q, QG_LAST_ADC_I, &ri);
	if (rc)
		return rc;
	*v_uv = qgro_vbat_uv(rv);
	*i_ua = qgro_ibat_ua(ri);
	return 0;
}

static int qgro_read_snap(struct qgro *q, struct qgcc_snap *s)
{
	u8 b[4];
	unsigned int st3;
	int rc;

	rc = qgro_read_u8(q, QG_STATUS3, &st3);
	if (!rc)
		rc = qgro_read_coherent(q, QG_I_ACCUM, b, 4);
	if (rc)
		return rc;
	s->acc = b[0] | (b[1] << 8) | (b[2] << 16);
	s->cnt = b[3];
	s->fifo = st3 & 0xf;
	return 0;
}

/* Mean of the valid I FIFO entries (interval averages), donor sign, uA. */
static int qgro_fifo_mean_ua(struct qgro *q, long long *ua)
{
	u8 b[2 * QG_FIFO_LEN];
	long long sum = 0;
	int i, n = 0, rc;

	rc = regmap_bulk_read(q->map, QG_I_FIFO0, b, sizeof(b));
	if (rc)
		return rc;
	for (i = 0; i < QG_FIFO_LEN; i++) {
		unsigned int raw = b[2 * i] | (b[2 * i + 1] << 8);

		if (raw == QG_INVALID_RAW)
			continue;
		sum += qgro_ibat_ua(raw);
		n++;
	}
	if (!n)
		return -ENODATA;
	*ua = sum / n;
	return 0;
}

static int qgro_usb_online(struct qgro *q)
{
	unsigned int usb;

	if (qgro_read_u8(q, USBIN_INT_RT_STS, &usb))
		return -1;
	return !!(usb & USBIN_PLUGIN_RT_BIT);
}

/* ibat_ua in donor sign (negative = charging) */
static int qgro_read_status(struct qgro *q, int usb, long long ibat_ua)
{
	unsigned int s1;

	if (usb < 0 || qgro_read_u8(q, CHGR_STATUS1, &s1))
		return POWER_SUPPLY_STATUS_UNKNOWN;
	if (!usb)
		return POWER_SUPPLY_STATUS_DISCHARGING;
	switch (s1 & 0x7) {
	case CHG_ST_TAPER:
		if (-ibat_ua < QGRO_FULL_TAPER_UA)
			return POWER_SUPPLY_STATUS_FULL;
		fallthrough;
	case CHG_ST_TRICKLE:
	case CHG_ST_PRE:
	case CHG_ST_FULLON:
		return POWER_SUPPLY_STATUS_CHARGING;
	case CHG_ST_TERMINATE:
		return POWER_SUPPLY_STATUS_FULL;
	default:
		return POWER_SUPPLY_STATUS_NOT_CHARGING;
	}
}

static int qgro_pct100_from_ocv(long long ocv_uv, bool charging)
{
	if (charging)
		return qgro_ocv_to_pct100(qgro_ocv_chg, ARRAY_SIZE(qgro_ocv_chg), ocv_uv);
	return qgro_ocv_to_pct100(qgro_ocv_dis, ARRAY_SIZE(qgro_ocv_dis), ocv_uv);
}

static long long qgro_pct100_to_uas(int pct100)
{
	return div_s64(QGRO_FULL_UAS * pct100, 10000);
}

static int qgro_uas_to_pct100(long long uas)
{
	long long p = div64_s64(uas * 10000, QGRO_FULL_UAS);	/* divisor > 32 bit */

	return (int)clamp_val(p, 0, 10000);
}

/* Integrate the accumulator since the last poll. Called with est_lock held. */
static void qgro_count(struct qgro *q, ktime_t now)
{
	struct qgcc_snap cur;
	long long dt_ms, avg16, ua, duas;
	bool gap;

	if (qgro_read_snap(q, &cur)) {
		q->have_cc = false;
		return;
	}
	if (!q->have_cc) {
		q->snap = cur;
		q->snap_t = now;
		q->have_cc = true;
		return;
	}

	dt_ms = ktime_ms_delta(now, q->snap_t);
	gap = dt_ms > QGRO_GAP_MS;
	if (gap) {
		/* suspended or stalled: the accumulator restarted many times meanwhile */
		q->gaps++;
		if (qgro_fifo_mean_ua(q, &ua))
			ua = q->ema_ua;
	} else {
		if (cur.fifo != q->snap.fifo || (cur.cnt & 0xff) < (q->snap.cnt & 0xff))
			q->restarts++;
		if (qgcc_avg_raw16(&q->snap, &cur, &avg16) > 0)
			q->avg_ua = qgcc_raw16_to_ua(avg16);
		ua = q->avg_ua;
		if (!q->ema_seeded) {	/* start the average at the first reading, not at 0 */
			q->ema_ua = ua;
			q->ema_seeded = true;
		}
		q->ema_ua += (ua - q->ema_ua) >> QGRO_EMA_SHIFT;
	}

	duas = qgcc_uas(ua, dt_ms);	/* donor sign: positive = out of battery */
	q->counter_uas -= duas;
	if (q->q_uas >= 0)
		q->q_uas = clamp_val(q->q_uas - duas, 0, QGRO_FULL_UAS);

	q->snap = cur;
	q->snap_t = now;
}

static void qgro_update(struct qgro *q)
{
	long long v, i, ocv;
	int usb, status, target, dir, old_soc, old_status, old_usb, est;
	ktime_t now = ktime_get_boottime();

	usb = qgro_usb_online(q);
	if (qgro_read_vi(q, &v, &i))
		return;
	status = qgro_read_status(q, usb, i);

	ocv = qgro_ocv_estimate_uv(v, i, QGRO_RBATT_MOHM);
	est = qgro_pct100_from_ocv(ocv, status == POWER_SUPPLY_STATUS_CHARGING);

	mutex_lock(&q->est_lock);
	qgro_count(q, now);

	if (q->q_uas < 0) {
		/* first anchor (normally done at probe) */
		q->q_uas = qgro_pct100_to_uas(est);
		q->anchor = "voltage";
	}
	if (status == POWER_SUPPLY_STATUS_FULL) {
		if (q->q_uas != QGRO_FULL_UAS)
			q->anchors_full++;
		q->q_uas = QGRO_FULL_UAS;
		q->anchor = "full";
	} else if (status == POWER_SUPPLY_STATUS_DISCHARGING) {
		/* bounded drift: pull slowly toward the voltage estimate */
		q->q_uas += (qgro_pct100_to_uas(est) - q->q_uas) >> QGRO_BLEND_SHIFT;
	}

	target = qgro_uas_to_pct100(q->q_uas);
	if (status == POWER_SUPPLY_STATUS_FULL)
		dir = 1, target = 10000;
	else if (status == POWER_SUPPLY_STATUS_CHARGING)
		dir = 1, target = min(target, 9900);	/* 100 % only when full */
	else if (status == POWER_SUPPLY_STATUS_DISCHARGING)
		dir = -1;
	else
		dir = 0;

	old_soc = q->soc;
	old_status = q->status;
	old_usb = q->usb_online;
	q->soc = qgro_soc_step(q->soc, target, dir, QGRO_MAX_STEP);
	q->status = status;
	q->usb_online = usb;
	q->vest = est;
	q->last_ocv_uv = ocv;
	mutex_unlock(&q->est_lock);

	if (q->psy && (old_soc / 100 != q->soc / 100 || old_status != status))
		power_supply_changed(q->psy);
	if (q->usb_psy && old_usb != usb)
		power_supply_changed(q->usb_psy);
}

static void qgro_work_fn(struct work_struct *w)
{
	struct qgro *q = container_of(to_delayed_work(w), struct qgro, work);

	qgro_update(q);
	schedule_delayed_work(&q->work, msecs_to_jiffies(QGRO_POLL_MS));
}

/* Initial anchor: power-on OCV if we are early in boot, else a voltage estimate. */
static void qgro_initial_anchor(struct qgro *q)
{
	unsigned int raw;
	long long v, i;
	struct timespec64 up;

	ktime_get_boottime_ts64(&up);
	if (up.tv_sec < QGRO_PON_MAX_UPTIME_S &&
	    !qgro_read_u16_coherent(q, QG_S7_PON_OCV_V, &raw) &&
	    raw && raw != QG_INVALID_RAW) {
		q->last_ocv_uv = qgro_vbat_uv(raw);
		q->q_uas = qgro_pct100_to_uas(qgro_pct100_from_ocv(q->last_ocv_uv, false));
		q->anchor = "pon-ocv";
		return;
	}
	if (!qgro_read_vi(q, &v, &i)) {
		q->q_uas = qgro_pct100_to_uas(qgro_pct100_from_ocv(
				qgro_ocv_estimate_uv(v, i, QGRO_RBATT_MOHM), i < 0));
		q->anchor = "voltage";
	}
}

/* ---- hwmon ---- */

static int qgro_hwmon_read(struct device *dev, enum hwmon_sensor_types type,
			   u32 attr, int channel, long *val)
{
	struct qgro *q = dev_get_drvdata(dev);
	long long v, i;
	int rc = qgro_read_vi(q, &v, &i);

	if (rc)
		return rc;
	if (type == hwmon_in && attr == hwmon_in_input) {
		*val = (long)(v / 1000);
		return 0;
	}
	if (type == hwmon_curr && attr == hwmon_curr_input) {
		*val = (long)(i / 1000);
		return 0;
	}
	return -EOPNOTSUPP;
}

static int qgro_hwmon_read_string(struct device *dev, enum hwmon_sensor_types type,
				  u32 attr, int channel, const char **str)
{
	if (type == hwmon_in && attr == hwmon_in_label) {
		*str = "vbat";
		return 0;
	}
	if (type == hwmon_curr && attr == hwmon_curr_label) {
		*str = "ibat";
		return 0;
	}
	return -EOPNOTSUPP;
}

static umode_t qgro_hwmon_is_visible(const void *data, enum hwmon_sensor_types type,
				     u32 attr, int channel)
{
	return 0444;
}

static const struct hwmon_channel_info *const qgro_hwmon_info[] = {
	HWMON_CHANNEL_INFO(in, HWMON_I_INPUT | HWMON_I_LABEL),
	HWMON_CHANNEL_INFO(curr, HWMON_C_INPUT | HWMON_C_LABEL),
	NULL
};

static const struct hwmon_ops qgro_hwmon_ops = {
	.is_visible = qgro_hwmon_is_visible,
	.read = qgro_hwmon_read,
	.read_string = qgro_hwmon_read_string,
};

static const struct hwmon_chip_info qgro_chip_info = {
	.ops = &qgro_hwmon_ops,
	.info = qgro_hwmon_info,
};

/* ---- battery power_supply ---- */

static enum power_supply_property qgro_psy_props[] = {
	POWER_SUPPLY_PROP_STATUS,
	POWER_SUPPLY_PROP_PRESENT,
	POWER_SUPPLY_PROP_HEALTH,
	POWER_SUPPLY_PROP_TECHNOLOGY,
	POWER_SUPPLY_PROP_VOLTAGE_NOW,
	POWER_SUPPLY_PROP_VOLTAGE_AVG,
	POWER_SUPPLY_PROP_VOLTAGE_OCV,
	POWER_SUPPLY_PROP_CURRENT_NOW,
	POWER_SUPPLY_PROP_CURRENT_AVG,
	POWER_SUPPLY_PROP_CAPACITY,
	POWER_SUPPLY_PROP_CHARGE_NOW,
	POWER_SUPPLY_PROP_CHARGE_FULL,
	POWER_SUPPLY_PROP_CHARGE_FULL_DESIGN,
	POWER_SUPPLY_PROP_CHARGE_COUNTER,
	POWER_SUPPLY_PROP_TIME_TO_EMPTY_AVG,
	POWER_SUPPLY_PROP_TIME_TO_FULL_AVG,
	POWER_SUPPLY_PROP_SCOPE,
};

static int qgro_psy_get(struct power_supply *psy, enum power_supply_property psp,
			union power_supply_propval *val)
{
	struct qgro *q = power_supply_get_drvdata(psy);
	long long v, i, x;
	unsigned int st;
	int rc = 0;

	switch (psp) {
	case POWER_SUPPLY_PROP_PRESENT:
		rc = qgro_read_u8(q, QG_STATUS1, &st);
		if (!rc)
			val->intval = !!(st & QG_BATT_PRESENT_BIT);
		return rc;
	case POWER_SUPPLY_PROP_HEALTH:
		rc = qgro_read_u8(q, CHGR_STATUS2, &st);
		if (!rc)
			val->intval = (st & CHGR_BAT_OV_BIT) ? POWER_SUPPLY_HEALTH_OVERVOLTAGE
							     : POWER_SUPPLY_HEALTH_GOOD;
		return rc;
	case POWER_SUPPLY_PROP_TECHNOLOGY:
		val->intval = POWER_SUPPLY_TECHNOLOGY_LION;
		return 0;
	case POWER_SUPPLY_PROP_VOLTAGE_NOW:
	case POWER_SUPPLY_PROP_CURRENT_NOW:
		rc = qgro_read_vi(q, &v, &i);
		if (!rc)	/* power_supply ABI: positive current = charging */
			val->intval = (psp == POWER_SUPPLY_PROP_VOLTAGE_NOW) ? (int)v : (int)-i;
		return rc;
	case POWER_SUPPLY_PROP_VOLTAGE_AVG:
		rc = qgro_read_u16_coherent(q, QG_S2_AVG_V, &st);
		if (!rc && (st == QG_INVALID_RAW || !st))
			rc = -ENODATA;
		if (!rc)
			val->intval = (int)qgro_vbat_uv(st);
		return rc;
	case POWER_SUPPLY_PROP_SCOPE:
		val->intval = POWER_SUPPLY_SCOPE_SYSTEM;
		return 0;
	case POWER_SUPPLY_PROP_CHARGE_FULL:
	case POWER_SUPPLY_PROP_CHARGE_FULL_DESIGN:
		val->intval = (int)QGRO_DESIGN_UAH;
		return 0;
	default:
		break;
	}

	mutex_lock(&q->est_lock);
	switch (psp) {
	case POWER_SUPPLY_PROP_STATUS:
		val->intval = q->status;
		break;
	case POWER_SUPPLY_PROP_VOLTAGE_OCV:	/* estimate: vbat + ibat * R */
		val->intval = (int)q->last_ocv_uv;
		break;
	case POWER_SUPPLY_PROP_CURRENT_AVG:
		val->intval = (int)-q->avg_ua;
		break;
	case POWER_SUPPLY_PROP_CAPACITY:
		if (q->soc < 0)
			rc = -ENODATA;
		else
			val->intval = (q->soc + 50) / 100;
		break;
	case POWER_SUPPLY_PROP_CHARGE_NOW:
		if (q->q_uas < 0)
			rc = -ENODATA;
		else
			val->intval = (int)div_s64(q->q_uas, 3600);
		break;
	case POWER_SUPPLY_PROP_CHARGE_COUNTER:
		val->intval = (int)div_s64(q->counter_uas, 3600);
		break;
	case POWER_SUPPLY_PROP_TIME_TO_EMPTY_AVG:
		if (q->status != POWER_SUPPLY_STATUS_DISCHARGING || q->ema_ua < 10000 || q->q_uas < 0)
			rc = -ENODATA;
		else
			val->intval = (int)div64_s64(q->q_uas, q->ema_ua);
		break;
	case POWER_SUPPLY_PROP_TIME_TO_FULL_AVG:
		x = -q->ema_ua;
		if (q->status != POWER_SUPPLY_STATUS_CHARGING || x < 10000 || q->q_uas < 0)
			rc = -ENODATA;
		else	/* constant-current estimate: optimistic in the taper phase */
			val->intval = (int)div64_s64(QGRO_FULL_UAS - q->q_uas, x);
		break;
	default:
		rc = -EINVAL;
	}
	mutex_unlock(&q->est_lock);
	return rc;
}

static const struct power_supply_desc qgro_psy_desc = {
	.name = "battery",
	.type = POWER_SUPPLY_TYPE_BATTERY,
	.properties = qgro_psy_props,
	.num_properties = ARRAY_SIZE(qgro_psy_props),
	.get_property = qgro_psy_get,
};

/* ---- USB input power_supply (online only; the charger is not driven) ---- */

static enum power_supply_property qgro_usb_props[] = {
	POWER_SUPPLY_PROP_ONLINE,
};

static int qgro_usb_get(struct power_supply *psy, enum power_supply_property psp,
			union power_supply_propval *val)
{
	struct qgro *q = power_supply_get_drvdata(psy);
	int on;

	if (psp != POWER_SUPPLY_PROP_ONLINE)
		return -EINVAL;
	on = qgro_usb_online(q);
	if (on < 0)
		return -EIO;
	val->intval = on;
	return 0;
}

static const struct power_supply_desc qgro_usb_desc = {
	.name = "pmi632-usb",
	.type = POWER_SUPPLY_TYPE_USB,
	.properties = qgro_usb_props,
	.num_properties = ARRAY_SIZE(qgro_usb_props),
	.get_property = qgro_usb_get,
};

static char *qgro_usb_supplied_to[] = { "battery" };

static void qgro_cancel_work(void *data)
{
	cancel_delayed_work_sync(data);
}

/* ---- read-only platform-device attributes ---- */

static ssize_t soc_estimate_show(struct device *dev, struct device_attribute *a, char *buf)
{
	struct qgro *q = dev_get_drvdata(dev);
	ssize_t n;

	mutex_lock(&q->est_lock);
	n = sysfs_emit(buf,
		       "shown=%d cc=%d vest=%d (x0.01%%) q_uah=%lld counter_uah=%lld avg_ua=%lld ema_ua=%lld ocv_est_uv=%lld status=%d anchor=%s gaps=%u restarts=%u full_anchors=%u\n",
		       q->soc, q->q_uas < 0 ? -1 : qgro_uas_to_pct100(q->q_uas), q->vest,
		       q->q_uas < 0 ? -1 : div_s64(q->q_uas, 3600), div_s64(q->counter_uas, 3600),
		       q->avg_ua, q->ema_ua, q->last_ocv_uv, q->status,
		       q->anchor ? q->anchor : "none", q->gaps, q->restarts, q->anchors_full);
	mutex_unlock(&q->est_lock);
	return n;
}
static DEVICE_ATTR_RO(soc_estimate);

static ssize_t qg_status1_show(struct device *dev, struct device_attribute *a, char *buf)
{
	struct qgro *q = dev_get_drvdata(dev);
	unsigned int v;
	int rc = qgro_read_u8(q, QG_STATUS1, &v);

	return rc ? rc : sysfs_emit(buf, "0x%02x qg_ok=%u present=%u\n", v,
				    !!(v & QG_OK_BIT), !!(v & QG_BATT_PRESENT_BIT));
}
static DEVICE_ATTR_RO(qg_status1);

static ssize_t accum_show(struct device *dev, struct device_attribute *a, char *buf)
{
	struct qgro *q = dev_get_drvdata(dev);
	struct qgcc_snap s;
	int rc = qgro_read_snap(q, &s);

	return rc ? rc : sysfs_emit(buf, "acc=%d cnt=%u fifo=%u\n", qgcc_sext24(s.acc), s.cnt, s.fifo);
}
static DEVICE_ATTR_RO(accum);

static ssize_t charger_state_show(struct device *dev, struct device_attribute *a, char *buf)
{
	struct qgro *q = dev_get_drvdata(dev);
	unsigned int s1, s2;
	int rc = qgro_read_u8(q, CHGR_STATUS1, &s1);

	if (!rc)
		rc = qgro_read_u8(q, CHGR_STATUS2, &s2);
	return rc ? rc : sysfs_emit(buf, "%s status1=0x%02x status2=0x%02x bat_ov=%u\n",
				    qgro_chg_state_name(s1), s1, s2, !!(s2 & CHGR_BAT_OV_BIT));
}
static DEVICE_ATTR_RO(charger_state);

static struct attribute *qgro_attrs[] = {
	&dev_attr_qg_status1.attr,
	&dev_attr_accum.attr,
	&dev_attr_charger_state.attr,
	&dev_attr_soc_estimate.attr,
	NULL
};
ATTRIBUTE_GROUPS(qgro);

/* ---- lookup of the existing PMI632 regmap ---- */

static void qgro_put_dev(void *data)
{
	put_device(data);
}

static int qgro_find_pmic(struct qgro *q)
{
	struct device_node *pmic_np, *child;
	struct platform_device *child_pdev = NULL;

	pmic_np = of_find_compatible_node(NULL, NULL, "qcom,pmi632");
	if (!pmic_np)
		return -ENODEV;

	/* Any already-registered child of pmic@2 gives us the SPMI parent device. */
	for_each_available_child_of_node(pmic_np, child) {
		child_pdev = of_find_device_by_node(child);
		if (child_pdev) {
			of_node_put(child);
			break;
		}
	}
	of_node_put(pmic_np);
	if (!child_pdev)
		return -EPROBE_DEFER;

	q->pmic = get_device(child_pdev->dev.parent);
	put_device(&child_pdev->dev);
	if (!q->pmic)
		return -ENODEV;
	if (devm_add_action_or_reset(q->dev, qgro_put_dev, q->pmic))
		return -ENOMEM;

	if (!q->pmic->of_node || !of_device_is_compatible(q->pmic->of_node, "qcom,pmi632"))
		return -ENODEV;

	q->map = dev_get_regmap(q->pmic, NULL);
	return q->map ? 0 : -ENODEV;
}

static int qgro_check_ids(struct qgro *q)
{
	u8 qg[2], chg[2];
	int rc;

	rc = regmap_bulk_read(q->map, QG_PERPH_TYPE, qg, 2);
	if (!rc)
		rc = regmap_bulk_read(q->map, CHGR_PERPH_TYPE, chg, 2);
	if (rc)
		return rc;
	if (qg[0] != QG_TYPE_VAL || qg[1] != QG_SUBTYPE_VAL ||
	    chg[0] != CHGR_TYPE_VAL || chg[1] != CHGR_SUBTYPE_VAL) {
		dev_err(q->dev, "unexpected peripheral ids qg=%02x/%02x chgr=%02x/%02x\n",
			qg[0], qg[1], chg[0], chg[1]);
		return -ENODEV;
	}
	return 0;
}

static int qgro_probe(struct platform_device *pdev)
{
	struct power_supply_config cfg = {}, ucfg = {};
	struct power_supply *psy;
	struct device *hwmon;
	struct qgro *q;
	int rc;

	q = devm_kzalloc(&pdev->dev, sizeof(*q), GFP_KERNEL);
	if (!q)
		return -ENOMEM;
	q->dev = &pdev->dev;
	mutex_init(&q->lock);
	mutex_init(&q->est_lock);
	q->soc = -1;
	q->q_uas = -1;
	q->status = POWER_SUPPLY_STATUS_UNKNOWN;
	q->usb_online = -1;
	INIT_DELAYED_WORK(&q->work, qgro_work_fn);
	platform_set_drvdata(pdev, q);

	rc = qgro_find_pmic(q);
	if (rc)
		return dev_err_probe(q->dev, rc, "PMI632 regmap not found\n");
	rc = qgro_check_ids(q);
	if (rc)
		return rc;

	hwmon = devm_hwmon_device_register_with_info(q->dev, "tbx505x_qg_ro", q,
						     &qgro_chip_info, NULL);
	if (IS_ERR(hwmon))
		return PTR_ERR(hwmon);

	/* first anchor and estimate before userspace can see the battery */
	qgro_initial_anchor(q);
	qgro_update(q);

	cfg.drv_data = q;
	psy = devm_power_supply_register(q->dev, &qgro_psy_desc, &cfg);
	if (IS_ERR(psy))
		return dev_err_probe(q->dev, PTR_ERR(psy), "battery power_supply register failed\n");
	q->psy = psy;

	ucfg.drv_data = q;
	ucfg.supplied_to = qgro_usb_supplied_to;
	ucfg.num_supplicants = ARRAY_SIZE(qgro_usb_supplied_to);
	psy = devm_power_supply_register(q->dev, &qgro_usb_desc, &ucfg);
	if (IS_ERR(psy))
		return dev_err_probe(q->dev, PTR_ERR(psy), "usb power_supply register failed\n");
	q->usb_psy = psy;

	/* registered after the supplies, so devm cancels the work before unregistering them */
	rc = devm_add_action_or_reset(q->dev, qgro_cancel_work, &q->work);
	if (rc)
		return rc;
	schedule_delayed_work(&q->work, msecs_to_jiffies(QGRO_POLL_MS));

	dev_info(q->dev, "v4 read-only PMI632 QG telemetry ready (no writes); anchor=%s, coulomb counting from the QG accumulator\n",
		 q->anchor ? q->anchor : "none");
	return 0;
}

/*
 * No polling across system sleep: stop the work before suspend, run one update
 * right after resume (the boottime gap then takes the FIFO-mean path) and requeue.
 */
static int qgro_suspend(struct device *dev)
{
	struct qgro *q = dev_get_drvdata(dev);

	cancel_delayed_work_sync(&q->work);
	return 0;
}

static int qgro_resume(struct device *dev)
{
	struct qgro *q = dev_get_drvdata(dev);

	schedule_delayed_work(&q->work, 0);
	return 0;
}

static DEFINE_SIMPLE_DEV_PM_OPS(qgro_pm_ops, qgro_suspend, qgro_resume);

static struct platform_driver qgro_driver = {
	.probe = qgro_probe,
	.driver = {
		.name = "tbx505x-qg-ro",
		.dev_groups = qgro_groups,
		.pm = pm_sleep_ptr(&qgro_pm_ops),
	},
};

static int __init qgro_init(void)
{
	int rc;

	if (!of_machine_is_compatible("lenovo,tbx505x"))
		return -ENODEV;

	rc = platform_driver_register(&qgro_driver);
	if (rc)
		return rc;
	qgro_pdev = platform_device_register_simple("tbx505x-qg-ro", -1, NULL, 0);
	if (IS_ERR(qgro_pdev)) {
		platform_driver_unregister(&qgro_driver);
		return PTR_ERR(qgro_pdev);
	}
	return 0;
}

static void __exit qgro_exit(void)
{
	platform_device_unregister(qgro_pdev);
	platform_driver_unregister(&qgro_driver);
}

module_init(qgro_init);
module_exit(qgro_exit);

MODULE_DESCRIPTION("TB-X505X read-only PMI632 QG battery telemetry (coulomb counting)");
MODULE_VERSION("4");
MODULE_LICENSE("GPL");
