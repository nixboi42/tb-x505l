/* SPDX-License-Identifier: GPL-2.0-only */
/*
 * Pure conversion helpers for the TB-X505X read-only PMI632 QG telemetry module.
 * Shared by the kernel module and the host unit test. Scales are taken from the
 * Lenovo/Qualcomm donor qg-defs.h:
 *   V_RAW_TO_UV(V_RAW) = div_u64(194637ULL * V_RAW, 1000)
 *   I_RAW_TO_UA(I_RAW) = div_s64(152588LL * I_RAW, 1000), I_RAW = sign_extend32(raw, 15)
 * Donor sign convention: negative current = charging.
 */
#ifndef TBX505X_QG_RO_CONV_H
#define TBX505X_QG_RO_CONV_H

#define QGRO_V_NUM	194637LL
#define QGRO_I_NUM	152588LL
#define QGRO_DEN	1000LL

/* raw: 16-bit little-endian register pair value (0..65535) */
static inline long long qgro_vbat_uv(unsigned int raw)
{
	return ((long long)(raw & 0xffff) * QGRO_V_NUM) / QGRO_DEN;
}

static inline long long qgro_ibat_ua(unsigned int raw)
{
	int s = (int)(raw & 0xffff);

	if (s & 0x8000)
		s -= 0x10000;
	/* C division truncates toward zero, like div_s64 */
	return ((long long)s * QGRO_I_NUM) / QGRO_DEN;
}

/* PMI632 SMB5 BATTERY_CHARGER_STATUS_1 [2:0], donor smb5-reg.h enum */
static inline const char *qgro_chg_state_name(unsigned int reg)
{
	static const char *const names[8] = {
		"inhibit", "trickle", "pre-charge", "full-on",
		"taper", "terminate", "pause", "disabled",
	};
	return names[reg & 0x7];
}

/*
 * Voltage-based SOC ESTIMATE (not the stock QG algorithm, which needs userspace
 * and saved SDAM state that this device does not have):
 *   ocv ~= vbat + ibat * R   (ibat in donor sign, positive = discharging)
 *   soc  = interpolate(stock ATL 4850 mAh OCV table at 25 C, ocv)
 * v1 table while charging, v2 while discharging, as stock lookup_soc_ocv() does.
 */
struct qgro_ocv_pt {
	int pct;	/* percent * 100 */
	int ocv;	/* 100 uV units */
};
#include "tbx505x_qg_ro_ocv.h"

#define QGRO_RBATT_MOHM	120	/* assumed; stock ATL pc-temp-z1 at 25 C, 100 % = 11911 (x0.01 mOhm) */

static inline long long qgro_ocv_estimate_uv(long long vbat_uv, long long ibat_ua, int r_mohm)
{
	return vbat_uv + (ibat_ua * r_mohm) / 1000;
}

/* table sorted by descending pct and descending ocv */
static inline int qgro_ocv_to_pct100(const struct qgro_ocv_pt *t, int n, long long ocv_uv)
{
	long long o = ocv_uv / 100;
	int i;

	if (o >= t[0].ocv)
		return t[0].pct;
	for (i = 1; i < n; i++) {
		if (o >= t[i].ocv) {
			long long dv = t[i - 1].ocv - t[i].ocv;

			if (dv <= 0)
				return t[i].pct;
			return t[i].pct + (int)(((o - t[i].ocv) * (t[i - 1].pct - t[i].pct)) / dv);
		}
	}
	return t[n - 1].pct;
}

/*
 * Rate-limited, direction-monotonic display value (percent*100).
 * dir > 0 charging: only rises; dir < 0 discharging: only falls; 0: hold.
 * prev < 0 means no previous value.
 */
static inline int qgro_soc_step(int prev, int target, int dir, int max_step)
{
	if (prev < 0)
		return target;
	if (dir > 0 && target > prev)
		return target - prev > max_step ? prev + max_step : target;
	if (dir < 0 && target < prev)
		return prev - target > max_step ? prev - max_step : target;
	return prev;
}

#endif
