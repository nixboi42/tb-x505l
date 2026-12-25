# Frozen donor and final port files

Related donor commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25` (4.9.122-TB-X505), not authenticated S001149/4.9.205 production source. All 204 prior pinned source receipts were rehashed; ten required/reference files are copied under staging/donor/. No top-level charger/gauge source is in the target worktree patch.

Donor classification counts: {"LATER_POLICY": 7, "PHASE_A_REQUIRED": 10, "QG_ONLY": 13, "SMB5_ONLY": 12, "UNUSED": 162}. PHASE_A_REQUIRED denotes an imported part or a required semantic reference, not permission to import every line of that file. Generic donor kernel headers are UNUSED for import and supplied by the current kernel.

Final target: **12 files**, including 10 new files and two parent Kconfig/Makefile edits. `source/` contains their exact final bytes. These are the complete patch file set; no display/GPU/DT file is part of the battery patch.

| Target file | SHA256 |
| --- | --- |
| drivers/power/supply/Kconfig | 37b717e504a8903d4fa1d51585afa159ec0ca8e220caab11fbae0e5696096ffe |
| drivers/power/supply/Makefile | d502cb22bd3eb66bb5cbb626298d7470268521e9a5f696eb6f8310228a4bc45c |
| drivers/power/supply/qcom-battery-common/Kconfig | f15803307d5b68afc827e5c28129d8647779ef48a54b5364a809e4e070c2a3e6 |
| drivers/power/supply/qcom-battery-common/Makefile | 8d10e6754192eb73e36ce9faa5935d76b69127b05568f1eb562310281604a95f |
| drivers/power/supply/qcom-battery-common/battery-data.c | 288605bec787ccc715bebaa84df462839922605056c7ad62c637087c18a37df2 |
| drivers/power/supply/qcom-battery-common/pm.c | 3d196ba40322ba38d96fcbd120fd74bb23c6ddf36c1e7b8cd29a9b10e2a5b89e |
| drivers/power/supply/qcom-battery-common/sdam.c | d54643940a0c6cb8e76714d9437e19201609d050c12674404f3b134e72d8605e |
| drivers/power/supply/qcom-battery-common/voter.c | 0434477d3f5b2b5e5143da2b2020800ad6a3bff4b1dd6373adf8a1b5d14aec5c |
| include/linux/qcom-battery-data.h | e4f6f0c442c71cf63c013afcb89837e981c11a38440cd135998a102a3a97b517 |
| include/linux/qcom-battery-pm.h | a6cd84abef7b4983f98fa64b3a2b702016b445691918f9a16ad1b16fda1e3ca2 |
| include/linux/qcom-battery-sdam.h | 767a471b7ed0932bf7f35a0055c95bd14003930a2ed86d3641b1c390e773850a |
| include/linux/qcom-battery-voter.h | ecc4039f2134061ee0a5f43aa77c40fb23b298fef7426d612a8022449babacb3 |


All frozen donor files:

| Donor path | Classification | Use |
| --- | --- | --- |
| arch/arm64/configs/msm8937_defconfig | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| drivers/hwmon/Kconfig | LATER_POLICY | ADC/revision/board USB provider adaptation belongs to later hardware/policy phases |
| drivers/hwmon/qpnp-adc-common.c | LATER_POLICY | ADC/revision/board USB provider adaptation belongs to later hardware/policy phases |
| drivers/hwmon/qpnp-adc-voltage.c | LATER_POLICY | ADC/revision/board USB provider adaptation belongs to later hardware/policy phases |
| drivers/of/Kconfig | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| drivers/of/of_batterydata.c | PHASE_A_REQUIRED | Used get_best_profile selector only; legacy nearest-without-tolerance parser is unused |
| drivers/platform/msm/Kconfig | LATER_POLICY | ADC/revision/board USB provider adaptation belongs to later hardware/policy phases |
| drivers/platform/msm/qpnp-revid.c | LATER_POLICY | ADC/revision/board USB provider adaptation belongs to later hardware/policy phases |
| drivers/power/supply/Kconfig | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| drivers/power/supply/power_supply.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| drivers/power/supply/power_supply_core.c | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| drivers/power/supply/power_supply_sysfs.c | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| drivers/power/supply/qcom/Kconfig | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| drivers/power/supply/qcom/Makefile | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| drivers/power/supply/qcom/battery.c | SMB5_ONLY | Charger/master/JEITA/flash policy or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/battery.h | SMB5_ONLY | Charger/master/JEITA/flash policy or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/fg-alg.c | QG_ONLY | Gauge algorithms, consumer UAPI or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/fg-alg.h | QG_ONLY | Gauge algorithms, consumer UAPI or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/fg-core.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| drivers/power/supply/qcom/fg-reg.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| drivers/power/supply/qcom/pmic-voter.c | PHASE_A_REQUIRED | Full generic elections and optional debug controls adapted into voter.c |
| drivers/power/supply/qcom/qg-battery-profile.c | PHASE_A_REQUIRED | Only immutable LUT parser/table descriptors; char device and ioctl implementation deferred |
| drivers/power/supply/qcom/qg-battery-profile.h | QG_ONLY | Gauge algorithms, consumer UAPI or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/qg-core.h | QG_ONLY | Gauge algorithms, consumer UAPI or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/qg-defs.h | QG_ONLY | Gauge algorithms, consumer UAPI or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/qg-profile-lib.c | QG_ONLY | Gauge algorithms, consumer UAPI or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/qg-profile-lib.h | QG_ONLY | Gauge algorithms, consumer UAPI or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/qg-reg.h | PHASE_A_REQUIRED | SDAM offsets and byte lengths reference, not copied into target |
| drivers/power/supply/qcom/qg-sdam.c | PHASE_A_REQUIRED | Persistence transfer semantics audited; no singleton/raw-regmap import |
| drivers/power/supply/qcom/qg-sdam.h | PHASE_A_REQUIRED | Persistence API/layout reference; replaced by borrowed NVMEM handle |
| drivers/power/supply/qcom/qg-soc.c | PHASE_A_REQUIRED | Only atomic alarm callback, wake interval and cancellation ordering reference; SOC algorithms deferred |
| drivers/power/supply/qcom/qg-soc.h | QG_ONLY | Gauge algorithms, consumer UAPI or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/qg-util.c | QG_ONLY | Gauge algorithms, consumer UAPI or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/qg-util.h | QG_ONLY | Gauge algorithms, consumer UAPI or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/qpnp-qg.c | QG_ONLY | Gauge algorithms, consumer UAPI or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/qpnp-smb5.c | SMB5_ONLY | Charger/master/JEITA/flash policy or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/schgm-flash.c | SMB5_ONLY | Charger/master/JEITA/flash policy or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/schgm-flash.h | SMB5_ONLY | Charger/master/JEITA/flash policy or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/smb-lib.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| drivers/power/supply/qcom/smb-reg.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| drivers/power/supply/qcom/smb5-lib.c | SMB5_ONLY | Charger/master/JEITA/flash policy or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/smb5-lib.h | SMB5_ONLY | Charger/master/JEITA/flash policy or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/smb5-reg.h | SMB5_ONLY | Charger/master/JEITA/flash policy or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/step-chg-jeita.c | SMB5_ONLY | Charger/master/JEITA/flash policy or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/step-chg-jeita.h | SMB5_ONLY | Charger/master/JEITA/flash policy or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/storm-watch.c | SMB5_ONLY | Charger/master/JEITA/flash policy or hardware-specific types; not in Phase A |
| drivers/power/supply/qcom/storm-watch.h | SMB5_ONLY | Charger/master/JEITA/flash policy or hardware-specific types; not in Phase A |
| drivers/usb/phy/phy-msm-usb.c | LATER_POLICY | ADC/revision/board USB provider adaptation belongs to later hardware/policy phases |
| include/linux/acpi.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/alarmtimer.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/async.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/atomic.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/batterydata-interface.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/batterydata-lib.h | PHASE_A_REQUIRED | MAX_BATT_ID_NUM=4; legacy BMS LUT types not imported |
| include/linux/bitops.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/blkdev.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/bootmem.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/buffer_head.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/cache.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/cdev.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/cgroup.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/clk.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/completion.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/context_tracking.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/cpu.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/cpuset.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/ctype.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/debug_locks.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/debugfs.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/debugobjects.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/delay.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/delayacct.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/device.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/dma-mapping.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/efi.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/elevator.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/err.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/errno.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/extcon.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/fb.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/fcntl.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/fs.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/ftrace.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/gpio.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/hwmon-sysfs.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/hwmon.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/idr.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/init.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/initrd.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/input/qpnp-power-on.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/integrity.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/interrupt.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/io.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/ioport.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/irq.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/irqreturn.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/kaiser.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/kallsyms.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/kernel.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/kernel_stat.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/key.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/kgdb.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/kmemcheck.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/kmemleak.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/kmod.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/kthread.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/ktime.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/leds-qpnp-flash-v2.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/leds-qpnp-flash.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/leds-qpnp-wled.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/leds.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/list.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/lockdep.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/log2.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/mempolicy.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/module.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/moduleparam.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/msm-bus.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/msm_ext_display.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/mutex.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/notifier.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/of.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/of_batterydata.h | PHASE_A_REQUIRED | Selector contract reference; old full BMS parser ABI not imported |
| include/linux/of_gpio.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/of_irq.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/of_platform.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/page_ext.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/percpu.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/perf_event.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/pid_namespace.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/pinctrl/consumer.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/platform_device.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/pm_runtime.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/pm_wakeup.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/pmic-voter.h | PHASE_A_REQUIRED | Namespaced generic vote API |
| include/linux/power_supply.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/printk.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/proc_fs.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/proc_ns.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/profile.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/ptrace.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/pwm.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/qpnp/pin.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/qpnp/pwm.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/qpnp/qpnp-adc.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/qpnp/qpnp-misc.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/qpnp/qpnp-pbs.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/qpnp/qpnp-revid.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/random.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/ratelimit.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/rcupdate.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/regmap.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/regulator/consumer.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/regulator/driver.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/regulator/machine.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/regulator/of_regulator.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/regulator/qpnp-labibb-regulator.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/regulator/qpnp-regulator.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/reset.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/rmap.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/rtc.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/sched.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/sched_clock.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/security.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/seq_file.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/sfi.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/shmem_fs.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/signal.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/slab.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/smp.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/sort.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/spinlock.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/spmi.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/stackprotector.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/start_kernel.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/stat.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/string.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/string_helpers.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/suspend.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/syscalls.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/taskstats_kern.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/thermal.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/tick.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/tty.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/types.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/uaccess.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/usb.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/usb/gadget.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/usb/hcd.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/usb/msm_hsusb.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/usb/msm_hsusb_hw.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/usb/otg.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/usb/ulpi.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/usb_bam.h | LATER_POLICY | ADC/revision/board USB provider adaptation belongs to later hardware/policy phases |
| include/linux/vmalloc.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/workqueue.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/linux/writeback.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/soc/qcom/scm.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/uapi/asm-generic/ioctl.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/uapi/linux/batterydata-interface.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/uapi/linux/ioctl.h | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |
| include/uapi/linux/qg-profile.h | QG_ONLY | Gauge algorithms, consumer UAPI or hardware-specific types; not in Phase A |
| include/uapi/linux/qg.h | QG_ONLY | Gauge algorithms, consumer UAPI or hardware-specific types; not in Phase A |
| init/main.c | UNUSED | Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies |


Full donor SHA256/size records: raw/donor-classification.json. Final source manifest SHA256 `18c4dac15328d89a6669e2b3793d2fcab16761a5f179782d384fd4c31e910f84`. Patch: patches/0001-qcom-battery-phase-a-common.patch, SHA256 `3a15c5d367a6410a15af3a26d944dd6efa6081d95bacb784461cd93aa70adad5`.
