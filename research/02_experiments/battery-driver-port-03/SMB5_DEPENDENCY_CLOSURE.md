# SMB5 dependency closure at the safety stop

**Compiler-verified complete SMB5 closure: NOT ESTABLISHED.** The initial exact-donor build tried qpnp-smb5, smb5-lib, battery and step-chg-jeita concurrently. All four stopped on missing vendor headers. Flash/storm were in the requested object list but were not reached by this failed build. This does not prove that merely replacing those headers completes the closure.

Six required donor C files: qpnp-smb5.c, smb5-lib.c, battery.c, step-chg-jeita.c, schgm-flash.c, storm-watch.c. Six local headers accompany them: smb5-lib.h, smb5-reg.h, battery.h, step-chg-jeita.h, schgm-flash.h, storm-watch.h. They are byte-exact diagnostic inputs in staging/, with DONOR_SHA256SUMS. No directory import and no QG implementation were added to the kernel worktree.

battery.c is charger-master, not an optional secondary path: its FCC/FV/USB_ICL callbacks forward requests to the main supply and its elections are consumed by smblib. step-chg-jeita is required by both stock flags; flash init is called in the PMI632 hardware initializer; storm-watch protects weak-adapter fault paths. Parameter conversion and USB/APSD are in smb5-lib, not independent donor C files. Phase-A voter/profile/PM/SDAM support remains reproducible.

Native subsystem dependencies: power_supply, extcon-provider, regulator, regmap/SPMI MFD, IIO ADC, threaded IRQs, workqueues, alarmtimer, wakeup_source, OF and device/class APIs. Board Y-cable/USB-ID/off-mode state and thermal display/call state are real policy dependencies. Their absence must not be replaced by fixed values or CONFIG_KERNEL_CUSTOM_P407.

Classification applies to all 204 frozen candidate files from Phase A. REQUIRED_NOW can mean a required semantic provider boundary, not permission to copy the vendor provider. UNKNOWN is retained where the failed compiler run did not determine transitive scope. Full compiler-opened header/symbol closure remains a future gate.

Counts: {"POLICY_NOT_REQUIRED_FOR_TBX505X": 156, "QG_ONLY": 21, "REQUIRED_NOW": 18, "SHARED_BUT_ALREADY_PHASE_A": 4, "UNKNOWN": 5}.

| Candidate | Classification | Decision |
| --- | --- | --- |
| `arch/arm64/configs/msm8937_defconfig` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `drivers/hwmon/Kconfig` | UNKNOWN | Transitive provider/policy scope needs compiler and semantics proof after the stop is resolved |
| `drivers/hwmon/qpnp-adc-common.c` | REQUIRED_NOW | Required provider/interface semantics; adapt native APIs, do not import the whole provider |
| `drivers/hwmon/qpnp-adc-voltage.c` | REQUIRED_NOW | Required provider/interface semantics; adapt native APIs, do not import the whole provider |
| `drivers/of/Kconfig` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `drivers/of/of_batterydata.c` | SHARED_BUT_ALREADY_PHASE_A | Use the scoped Phase-A voter/profile implementation/interface |
| `drivers/platform/msm/Kconfig` | UNKNOWN | Transitive provider/policy scope needs compiler and semantics proof after the stop is resolved |
| `drivers/platform/msm/qpnp-revid.c` | REQUIRED_NOW | Required provider/interface semantics; adapt native APIs, do not import the whole provider |
| `drivers/power/supply/Kconfig` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `drivers/power/supply/power_supply.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `drivers/power/supply/power_supply_core.c` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `drivers/power/supply/power_supply_sysfs.c` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `drivers/power/supply/qcom/Kconfig` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `drivers/power/supply/qcom/Makefile` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `drivers/power/supply/qcom/battery.c` | REQUIRED_NOW | SMB5 object/header closure; preserved byte-exact in staging, not ported |
| `drivers/power/supply/qcom/battery.h` | REQUIRED_NOW | SMB5 object/header closure; preserved byte-exact in staging, not ported |
| `drivers/power/supply/qcom/fg-alg.c` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/fg-alg.h` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/fg-core.h` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/fg-reg.h` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/pmic-voter.c` | SHARED_BUT_ALREADY_PHASE_A | Use the scoped Phase-A voter/profile implementation/interface |
| `drivers/power/supply/qcom/qg-battery-profile.c` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/qg-battery-profile.h` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/qg-core.h` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/qg-defs.h` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/qg-profile-lib.c` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/qg-profile-lib.h` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/qg-reg.h` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/qg-sdam.c` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/qg-sdam.h` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/qg-soc.c` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/qg-soc.h` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/qg-util.c` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/qg-util.h` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/qpnp-qg.c` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `drivers/power/supply/qcom/qpnp-smb5.c` | REQUIRED_NOW | SMB5 object/header closure; preserved byte-exact in staging, not ported |
| `drivers/power/supply/qcom/schgm-flash.c` | REQUIRED_NOW | SMB5 object/header closure; preserved byte-exact in staging, not ported |
| `drivers/power/supply/qcom/schgm-flash.h` | REQUIRED_NOW | SMB5 object/header closure; preserved byte-exact in staging, not ported |
| `drivers/power/supply/qcom/smb-lib.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `drivers/power/supply/qcom/smb-reg.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `drivers/power/supply/qcom/smb5-lib.c` | REQUIRED_NOW | SMB5 object/header closure; preserved byte-exact in staging, not ported |
| `drivers/power/supply/qcom/smb5-lib.h` | REQUIRED_NOW | SMB5 object/header closure; preserved byte-exact in staging, not ported |
| `drivers/power/supply/qcom/smb5-reg.h` | REQUIRED_NOW | SMB5 object/header closure; preserved byte-exact in staging, not ported |
| `drivers/power/supply/qcom/step-chg-jeita.c` | REQUIRED_NOW | SMB5 object/header closure; preserved byte-exact in staging, not ported |
| `drivers/power/supply/qcom/step-chg-jeita.h` | REQUIRED_NOW | SMB5 object/header closure; preserved byte-exact in staging, not ported |
| `drivers/power/supply/qcom/storm-watch.c` | REQUIRED_NOW | SMB5 object/header closure; preserved byte-exact in staging, not ported |
| `drivers/power/supply/qcom/storm-watch.h` | REQUIRED_NOW | SMB5 object/header closure; preserved byte-exact in staging, not ported |
| `drivers/usb/phy/phy-msm-usb.c` | REQUIRED_NOW | Required provider/interface semantics; adapt native APIs, do not import the whole provider |
| `include/linux/acpi.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/alarmtimer.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/async.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/atomic.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/batterydata-interface.h` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `include/linux/batterydata-lib.h` | UNKNOWN | No claimed compiler closure through this candidate at the safety stop |
| `include/linux/bitops.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/blkdev.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/bootmem.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/buffer_head.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/cache.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/cdev.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/cgroup.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/clk.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/completion.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/context_tracking.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/cpu.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/cpuset.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/ctype.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/debug_locks.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/debugfs.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/debugobjects.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/delay.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/delayacct.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/device.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/dma-mapping.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/efi.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/elevator.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/err.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/errno.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/extcon.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/fb.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/fcntl.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/fs.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/ftrace.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/gpio.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/hwmon-sysfs.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/hwmon.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/idr.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/init.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/initrd.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/input/qpnp-power-on.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/integrity.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/interrupt.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/io.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/ioport.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/irq.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/irqreturn.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/kaiser.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/kallsyms.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/kernel.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/kernel_stat.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/key.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/kgdb.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/kmemcheck.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/kmemleak.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/kmod.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/kthread.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/ktime.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/leds-qpnp-flash-v2.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/leds-qpnp-flash.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/leds-qpnp-wled.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/leds.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/list.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/lockdep.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/log2.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/mempolicy.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/module.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/moduleparam.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/msm-bus.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/msm_ext_display.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/mutex.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/notifier.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/of.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/of_batterydata.h` | SHARED_BUT_ALREADY_PHASE_A | Use the scoped Phase-A voter/profile implementation/interface |
| `include/linux/of_gpio.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/of_irq.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/of_platform.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/page_ext.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/percpu.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/perf_event.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/pid_namespace.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/pinctrl/consumer.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/platform_device.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/pm_runtime.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/pm_wakeup.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/pmic-voter.h` | SHARED_BUT_ALREADY_PHASE_A | Use the scoped Phase-A voter/profile implementation/interface |
| `include/linux/power_supply.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/printk.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/proc_fs.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/proc_ns.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/profile.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/ptrace.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/pwm.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/qpnp/pin.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/qpnp/pwm.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/qpnp/qpnp-adc.h` | REQUIRED_NOW | Required provider/interface semantics; adapt native APIs, do not import the whole provider |
| `include/linux/qpnp/qpnp-misc.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/qpnp/qpnp-pbs.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/qpnp/qpnp-revid.h` | REQUIRED_NOW | Required provider/interface semantics; adapt native APIs, do not import the whole provider |
| `include/linux/random.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/ratelimit.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/rcupdate.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/regmap.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/regulator/consumer.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/regulator/driver.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/regulator/machine.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/regulator/of_regulator.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/regulator/qpnp-labibb-regulator.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/regulator/qpnp-regulator.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/reset.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/rmap.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/rtc.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/sched.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/sched_clock.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/security.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/seq_file.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/sfi.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/shmem_fs.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/signal.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/slab.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/smp.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/sort.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/spinlock.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/spmi.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/stackprotector.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/start_kernel.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/stat.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/string.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/string_helpers.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/suspend.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/syscalls.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/taskstats_kern.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/thermal.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/tick.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/tty.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/types.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/uaccess.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/usb.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/usb/gadget.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/usb/hcd.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/usb/msm_hsusb.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/usb/msm_hsusb_hw.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/usb/otg.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/usb/ulpi.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/usb_bam.h` | UNKNOWN | Transitive provider/policy scope needs compiler and semantics proof after the stop is resolved |
| `include/linux/vmalloc.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/workqueue.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/linux/writeback.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/soc/qcom/scm.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/uapi/asm-generic/ioctl.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/uapi/linux/batterydata-interface.h` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `include/uapi/linux/ioctl.h` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
| `include/uapi/linux/qg-profile.h` | QG_ONLY | No full gauge/algorithm port in Phase B |
| `include/uapi/linux/qg.h` | UNKNOWN | No claimed compiler closure through this candidate at the safety stop |
| `init/main.c` | POLICY_NOT_REQUIRED_FOR_TBX505X | Donor build/header scaffolding; use target native API, not a source import |
