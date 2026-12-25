import pathlib
W=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-a-src')
D=W/'drivers/power/supply/qcom-battery-common'
def write(rel, text):
    (W/rel).write_text(text.lstrip())
write('include/linux/qcom-battery-data.h', r'''
/* SPDX-License-Identifier: GPL-2.0-only */
#ifndef _QCOM_BATTERY_DATA_H
#define _QCOM_BATTERY_DATA_H
#include <linux/types.h>
#include <linux/bitops.h>
struct device_node;
#define QCOM_BATTERY_TABLES 16
/* Cells retain all 32 bits in native byte order; no scaling is done here.
 * Temperature legends and signed coefficients use cell_s32(). Tables are
 * row-major. Single-row FCC tables may omit row legends.
 */
struct qcom_battery_lut {
	const char *name;
	u32 rows, cols;
	u32 *row, *col, *data;
};
struct qcom_battery_profile {
	struct device_node *node; /* Owns names and all unparsed stock properties. */
	const char *name;
	struct qcom_battery_lut table[QCOM_BATTERY_TABLES];
};
static inline s32 qcom_battery_cell_s32(u32 cell)
{
	return sign_extend32(cell, 31);
}
/* Both inputs are integer kOhm; donor tolerance truncates toward zero. */
s64 qcom_battery_id_delta(u32 nominal, int measured, u32 percent);
/* Returns an owned OF reference, NULL for no match, ERR_PTR on bad container.
 * Exact type selection, when requested, follows donor name override semantics.
 */
struct device_node *qcom_battery_best_profile(struct device_node *container,
		int batt_id_kohm, const char *type);
struct qcom_battery_profile *qcom_battery_profile_parse(struct device_node *node);
void qcom_battery_profile_free(struct qcom_battery_profile *profile);
#endif
''')
write('drivers/power/supply/qcom-battery-common/battery-data.c', r'''
// SPDX-License-Identifier: GPL-2.0-only
/* Selection and LUT representation adapted from Qualcomm of_batterydata.c
 * (2012-2018) and qg-battery-profile.c (2018), related Lenovo 4.9 donor.
 * This library has no DT match table, probe, or hardware accesses.
 */
#include <linux/module.h>
#include <linux/of.h>
#include <linux/slab.h>
#include <linux/math64.h>
#include <linux/qcom-battery-data.h>

static const char * const table_names[QCOM_BATTERY_TABLES] = {
	"qcom,pc-temp-v1-lut", "qcom,pc-temp-v2-lut",
	"qcom,fcc1-temp-lut", "qcom,fcc2-temp-lut",
	"qcom,pc-temp-z1-lut", "qcom,pc-temp-z2-lut",
	"qcom,pc-temp-z3-lut", "qcom,pc-temp-z4-lut",
	"qcom,pc-temp-z5-lut", "qcom,pc-temp-z6-lut",
	"qcom,pc-temp-y1-lut", "qcom,pc-temp-y2-lut",
	"qcom,pc-temp-y3-lut", "qcom,pc-temp-y4-lut",
	"qcom,pc-temp-y5-lut", "qcom,pc-temp-y6-lut",
};

s64 qcom_battery_id_delta(u32 nominal, int measured, u32 percent)
{
	s64 delta = (s64)nominal - measured;
	u64 limit = div_u64((u64)nominal * percent, 100);

	if (measured < 0)
		return -EINVAL;
	if (delta < 0)
		delta = -delta;
	return (u64)delta <= limit ? delta : -EINVAL;
}
EXPORT_SYMBOL_NS_GPL(qcom_battery_id_delta, "QCOM_BATTERY_COMMON");

struct device_node *qcom_battery_best_profile(struct device_node *container,
		int batt_id_kohm, const char *type)
{
	struct device_node *node, *best = NULL;
	u32 percent = 0, id;
	s64 best_delta = 0, delta;
	int count, i, ret;
	const char *name;

	if (!container || batt_id_kohm < 0)
		return ERR_PTR(-EINVAL);
	ret = of_property_read_u32(container, "qcom,batt-id-range-pct", &percent);
	if (ret && ret != -EINVAL)
		return ERR_PTR(-ENXIO);
	for_each_child_of_node(container, node) {
		if (type) {
			if (!of_property_read_string(node, "qcom,battery-type", &name) &&
			    !strcmp(type, name)) {
				of_node_put(best);
				/* Loop owns this reference; return it directly. */
				return node;
			}
			continue;
		}
		count = of_property_count_u32_elems(node, "qcom,batt-id-kohm");
		/* Donor MAX_BATT_ID_NUM is 4; malformed profiles are skipped. */
		if (count < 1 || count > 4)
			continue;
		for (i = 0; i < count; i++) {
			ret = of_property_read_u32_index(node, "qcom,batt-id-kohm", i, &id);
			if (ret)
				break;
			delta = qcom_battery_id_delta(id, batt_id_kohm, percent);
			if (delta >= 0 && (!best || delta < best_delta)) {
				of_node_put(best);
				best = of_node_get(node);
				best_delta = delta;
			}
		}
	}
	return best;
}
EXPORT_SYMBOL_NS_GPL(qcom_battery_best_profile, "QCOM_BATTERY_COMMON");

void qcom_battery_profile_free(struct qcom_battery_profile *profile)
{
	int i;

	if (!profile)
		return;
	for (i = 0; i < QCOM_BATTERY_TABLES; i++) {
		kfree(profile->table[i].row);
		kfree(profile->table[i].col);
		kfree(profile->table[i].data);
	}
	of_node_put(profile->node);
	kfree(profile);
}
EXPORT_SYMBOL_NS_GPL(qcom_battery_profile_free, "QCOM_BATTERY_COMMON");

static int read_cells(struct device_node *node, const char *name, int count, u32 **out)
{
	*out = kcalloc(count, sizeof(**out), GFP_KERNEL);
	if (!*out)
		return -ENOMEM;
	return of_property_read_u32_array(node, name, *out, count);
}

struct qcom_battery_profile *qcom_battery_profile_parse(struct device_node *node)
{
	struct qcom_battery_profile *profile;
	struct device_node *child;
	struct qcom_battery_lut *lut;
	int i, rows, cols, cells, ret;

	if (!node)
		return ERR_PTR(-EINVAL);
	profile = kzalloc(sizeof(*profile), GFP_KERNEL);
	if (!profile)
		return ERR_PTR(-ENOMEM);
	profile->node = of_node_get(node);
	ret = of_property_read_string(node, "qcom,battery-type", &profile->name);
	if (ret)
		goto fail;
	for (i = 0; i < QCOM_BATTERY_TABLES; i++) {
		child = of_get_child_by_name(node, table_names[i]);
		if (!child) {
			ret = -ENODEV;
			goto fail;
		}
		lut = &profile->table[i];
		lut->name = table_names[i];
		cols = of_property_count_u32_elems(child, "qcom,lut-col-legend");
		rows = of_property_count_u32_elems(child, "qcom,lut-row-legend");
		if (rows == -EINVAL && !of_find_property(child, "qcom,lut-row-legend", NULL))
			rows = 1;
		cells = of_property_count_u32_elems(child, "qcom,lut-data");
		/* Bound allocation and reject malformed or overflowed dimensions. */
		if (rows < 1 || cols < 1 || rows > 4096 || cols > 4096 ||
		    cells != rows * cols) {
			ret = -EINVAL;
			goto put_fail;
		}
		lut->rows = rows;
		lut->cols = cols;
		ret = read_cells(child, "qcom,lut-col-legend", cols, &lut->col);
		if (ret)
			goto put_fail;
		if (of_find_property(child, "qcom,lut-row-legend", NULL)) {
			ret = read_cells(child, "qcom,lut-row-legend", rows, &lut->row);
			if (ret)
				goto put_fail;
		}
		ret = read_cells(child, "qcom,lut-data", cells, &lut->data);
		if (ret)
			goto put_fail;
		of_node_put(child);
	}
	return profile;
put_fail:
	of_node_put(child);
fail:
	qcom_battery_profile_free(profile);
	return ERR_PTR(ret);
}
EXPORT_SYMBOL_NS_GPL(qcom_battery_profile_parse, "QCOM_BATTERY_COMMON");
''')
write('include/linux/qcom-battery-sdam.h', r'''
/* SPDX-License-Identifier: GPL-2.0-only */
#ifndef _QCOM_BATTERY_SDAM_H
#define _QCOM_BATTERY_SDAM_H
#include <linux/types.h>
struct nvmem_device;
/* Handle is borrowed; caller owns provider reference, serializes persistence
 * transactions, and keeps it alive until all transfers have completed.
 */
struct qcom_battery_sdam {
	struct nvmem_device *nvmem;
	size_t size;
};
int qcom_battery_sdam_init(struct qcom_battery_sdam *sdam, struct nvmem_device *nvmem);
int qcom_battery_sdam_read(struct qcom_battery_sdam *sdam, unsigned int offset,
			 size_t length, void *buffer);
int qcom_battery_sdam_write(struct qcom_battery_sdam *sdam, unsigned int offset,
			  size_t length, void *buffer);
#endif
''')
write('drivers/power/supply/qcom-battery-common/sdam.c', r'''
// SPDX-License-Identifier: GPL-2.0-only
/* Related QG SDAM layout; byte transfers preserve little-endian donor cells.
 * No provider lookup, probe, initial read/write, or automatic persistence.
 */
#include <linux/module.h>
#include <linux/nvmem-consumer.h>
#include <linux/qcom-battery-sdam.h>

int qcom_battery_sdam_init(struct qcom_battery_sdam *sdam, struct nvmem_device *nvmem)
{
	if (!sdam || IS_ERR_OR_NULL(nvmem))
		return -EINVAL;
	sdam->nvmem = nvmem;
	sdam->size = nvmem_dev_size(nvmem);
	return 0;
}
EXPORT_SYMBOL_NS_GPL(qcom_battery_sdam_init, "QCOM_BATTERY_COMMON");

static bool sdam_range(struct qcom_battery_sdam *sdam, unsigned int offset,
		       size_t length, void *buffer)
{
	/* Restrict this adapter to the validated persistence area 0x46..0xbd.
	 * Offsets are peripheral-relative; never subtract 0x40. In particular the
	 * 0xbc PON cell may exceed the provider's exposed size and must fail.
	 */
	return sdam && sdam->nvmem && buffer && length && offset >= 0x46 &&
		offset < 0xbe && length <= 0xbe - offset && offset < sdam->size &&
		length <= sdam->size - offset;
}

int qcom_battery_sdam_read(struct qcom_battery_sdam *sdam, unsigned int offset,
			 size_t length, void *buffer)
{
	int ret;

	if (!sdam_range(sdam, offset, length, buffer))
		return -EINVAL;
	ret = nvmem_device_read(sdam->nvmem, offset, length, buffer);
	return ret < 0 ? ret : ret == length ? 0 : -EIO;
}
EXPORT_SYMBOL_NS_GPL(qcom_battery_sdam_read, "QCOM_BATTERY_COMMON");

int qcom_battery_sdam_write(struct qcom_battery_sdam *sdam, unsigned int offset,
			  size_t length, void *buffer)
{
	int ret;

	if (!sdam_range(sdam, offset, length, buffer))
		return -EINVAL;
	ret = nvmem_device_write(sdam->nvmem, offset, length, buffer);
	return ret < 0 ? ret : ret == length ? 0 : -EIO;
}
EXPORT_SYMBOL_NS_GPL(qcom_battery_sdam_write, "QCOM_BATTERY_COMMON");
''')
write('include/linux/qcom-battery-pm.h', r'''
/* SPDX-License-Identifier: GPL-2.0-only */
#ifndef _QCOM_BATTERY_PM_H
#define _QCOM_BATTERY_PM_H
#include <linux/alarmtimer.h>
#include <linux/mutex.h>
#include <linux/spinlock.h>
#include <linux/workqueue.h>
struct device;
struct wakeup_source;
struct qcom_battery_alarm_work {
	struct alarm alarm;
	struct work_struct work;
	struct wakeup_source *ws;
	struct mutex control_lock;
	spinlock_t lock;
	bool stopped, pending;
	void (*run)(void *data);
	void *data;
};
/* init/start/destroy are sleepable. run() executes on system workqueue and may
 * sleep/vote; it may rearm, but MUST NOT destroy its own work. Owner serializes
 * destruction against API users and frees this object only after destroy.
 */
int qcom_battery_alarm_work_init(struct qcom_battery_alarm_work *aw,
		struct device *dev, const char *name, void (*run)(void *), void *data);
int qcom_battery_alarm_work_start(struct qcom_battery_alarm_work *aw, ktime_t delay);
void qcom_battery_alarm_work_destroy(struct qcom_battery_alarm_work *aw);
#endif
''')
write('drivers/power/supply/qcom-battery-common/pm.c', r'''
// SPDX-License-Identifier: GPL-2.0-only
/* Native void alarm callback and registered device-owned wake source. */
#include <linux/module.h>
#include <linux/device.h>
#include <linux/pm_wakeup.h>
#include <linux/qcom-battery-pm.h>

static void battery_alarm(struct alarm *alarm, ktime_t now)
{
	struct qcom_battery_alarm_work *aw = container_of(alarm,
			struct qcom_battery_alarm_work, alarm);
	unsigned long flags;

	/* Atomic callback: no votable, NVMEM, or sleeping policy work here. */
	spin_lock_irqsave(&aw->lock, flags);
	if (!aw->stopped) {
		aw->pending = true;
		__pm_stay_awake(aw->ws);
		schedule_work(&aw->work);
	}
	spin_unlock_irqrestore(&aw->lock, flags);
}

static void battery_work(struct work_struct *work)
{
	struct qcom_battery_alarm_work *aw = container_of(work,
			struct qcom_battery_alarm_work, work);
	unsigned long flags;

	for (;;) {
		spin_lock_irqsave(&aw->lock, flags);
		if (aw->stopped || !aw->pending) {
			aw->pending = false;
			__pm_relax(aw->ws);
			spin_unlock_irqrestore(&aw->lock, flags);
			return;
		}
		aw->pending = false;
		spin_unlock_irqrestore(&aw->lock, flags);
		aw->run(aw->data);
	}
}

int qcom_battery_alarm_work_init(struct qcom_battery_alarm_work *aw,
		struct device *dev, const char *name, void (*run)(void *), void *data)
{
	if (!aw || !dev || !run || !name)
		return -EINVAL;
	if (!alarmtimer_get_rtcdev())
		return -ENODEV;
	aw->ws = wakeup_source_register(dev, name);
	if (!aw->ws)
		return -ENOMEM;
	mutex_init(&aw->control_lock);
	spin_lock_init(&aw->lock);
	aw->stopped = false;
	aw->pending = false;
	aw->run = run;
	aw->data = data;
	INIT_WORK(&aw->work, battery_work);
	alarm_init(&aw->alarm, ALARM_BOOTTIME, battery_alarm);
	return 0;
}
EXPORT_SYMBOL_NS_GPL(qcom_battery_alarm_work_init, "QCOM_BATTERY_COMMON");

int qcom_battery_alarm_work_start(struct qcom_battery_alarm_work *aw, ktime_t delay)
{
	int ret = 0;

	mutex_lock(&aw->control_lock);
	if (aw->stopped)
		ret = -ESHUTDOWN;
	else if (ktime_to_ns(delay) < 0)
		ret = -EINVAL;
	else
		alarm_start_relative(&aw->alarm, delay);
	mutex_unlock(&aw->control_lock);
	return ret;
}
EXPORT_SYMBOL_NS_GPL(qcom_battery_alarm_work_start, "QCOM_BATTERY_COMMON");

void qcom_battery_alarm_work_destroy(struct qcom_battery_alarm_work *aw)
{
	unsigned long flags;

	mutex_lock(&aw->control_lock);
	spin_lock_irqsave(&aw->lock, flags);
	aw->stopped = true;
	spin_unlock_irqrestore(&aw->lock, flags);
	/* Release control_lock before sync cancellation: run() may be rearming. */
	mutex_unlock(&aw->control_lock);
	alarm_cancel(&aw->alarm);
	cancel_work_sync(&aw->work);
	__pm_relax(aw->ws);
	wakeup_source_unregister(aw->ws);
}
EXPORT_SYMBOL_NS_GPL(qcom_battery_alarm_work_destroy, "QCOM_BATTERY_COMMON");
''')
write('drivers/power/supply/qcom-battery-common/Makefile', '''
# SPDX-License-Identifier: GPL-2.0-only
obj-$(CONFIG_QCOM_BATTERY_COMMON) += qcom-battery-common.o
qcom-battery-common-y := voter.o battery-data.o sdam.o pm.o
''')
write('drivers/power/supply/qcom-battery-common/Kconfig', '''
# SPDX-License-Identifier: GPL-2.0-only
config QCOM_BATTERY_COMMON
	tristate "Qualcomm charger/gauge common framework"
	depends on OF && NVMEM && RTC_CLASS && PM_SLEEP
	help
	  Generic votables, stock battery profile representation, bounded NVMEM
	  transfers, and alarm/work wake handling for later charger/gauge ports.
	  This library registers no hardware driver or power supply. Selecting
	  it does not enable charging, bind a PMIC, or select a battery profile.
''')
f=W/'drivers/power/supply/Makefile'
f.write_text(f.read_text()+'\nobj-$(CONFIG_QCOM_BATTERY_COMMON) += qcom-battery-common/\n')
f=W/'drivers/power/supply/Kconfig'
f.write_text(f.read_text().replace('endif # POWER_SUPPLY','source "drivers/power/supply/qcom-battery-common/Kconfig"\n\nendif # POWER_SUPPLY'))
