# First live test: tbx505x_qg_ro (read-only)

Artifact: build/tbx505x_qg_ro.deploy.ko sha256 d19ecd513321fda7b169b4e5100f92ad32477201f70a4fde75fb1e56744dd5af
(= tbx505x_qg_ro.ko 8df9ea29... with .BTF stripped, like the deployed display modules; unsigned, sig_enforce=N).
Source: source/tbx505x_qg_ro.c, source/tbx505x_qg_ro_conv.h, Kbuild; built out-of-tree against
~/tbx505x/worktrees/battery-phase-a-build (vermagic 7.1.3-msm89x7 SMP preempt mod_unload aarch64), Debian clang 22.1.8, W=1, 0 warnings,
modpost and BTF pass. All 26 undefined symbols resolve in the live kernel (raw/42). The only regmap calls are regmap_read and
regmap_bulk_read (raw/41 undefined-symbol list has no write/update_bits). Host tests: all 65536 raw codes for V and I, ASan/UBSan PASS.

Behaviour: refuses to load unless machine is lenovo,tbx505x, parent PMIC is qcom,pmi632 and QG/CHGR peripheral IDs read 0D/03 and 02/80.
No DT, no power_supply, no SMB5 binding, no SDAM, no QG hold bits. Exposes hwmon tbx505x_qg_ro (in0 vbat mV, curr1 ibat mA, negative =
charging) and /sys/devices/platform/tbx505x-qg-ro/{present,qg_status1,voltage_now_uv,current_now_ua,charger_state}.

Deployment: not installed in /lib/modules, so nothing persists past a reboot; DTB, initramfs and the display guard are untouched.
  load:     sudo insmod /home/user/tbx505x_qg_ro.ko
  rollback: sudo rmmod tbx505x_qg_ro   (or reboot)
Pass criteria: probe message logged; VBAT within ~20 mV of ADC5 vbat_sns and of the raw register dump; IBAT sign negative while
charging and matching raw 0x48C2; charger_state equal to raw 0x1006; no new errors in dmesg.

## Result of v1 (2026-12-06 20:16 local)
Loaded by Kerem with insmod. Probe logged; taint 12288 (out-of-tree + unsigned, same as display modules). Driver VBAT 4.3696 V vs ADC5
vbat_sns 4.3700 V and raw 0x57B4 (4.3700 V); driver IBAT -236/-240 mA vs raw 0xFA00 (-234 mA); charger_state taper = raw 0x1006 0x04.
PASS. Evidence raw/50-live-module-verify.txt.

## v2: percentage estimate (requested by Kerem)
build/tbx505x_qg_ro_v2.deploy.ko sha256 0de6c50972205ade20bef9f70c8d93b73c22f12a57c2a1a5d9677afdba3df3a4. Adds a power_supply "battery"
(STATUS, PRESENT, TECHNOLOGY, VOLTAGE_NOW, CURRENT_NOW (+ = charging), CAPACITY, CHARGE_FULL_DESIGN 4850 mAh, SCOPE system).
CAPACITY is a voltage-based ESTIMATE: OCV ~= VBAT + IBAT x 120 mOhm (assumed), looked up in the stock ATL 4850 mAh 25 C OCV
tables (v1 charging / v2 discharging, extracted by scripts/extract-ocv.py from qg-batterydata-atl-4850mah.dtsi sha256 d06c78e8...).
Shown value only rises while charging and only falls while discharging, by at most 1 % per 30 s poll; FULL when charger reports
terminate. No temperature compensation (no battery thermistor reading). Still register reads only (regmap_read/regmap_bulk_read).
Host tests PASS (tables monotonic, exact points, IR comp, step limiter). 34/34 symbols resolve (system_percpu_wq is data, confirmed
via the loaded in-tree mac80211.ko import). UPower on the tablet: UsePercentageForPolicy=true, PercentageAction=2 %,
CriticalPowerAction=HybridSleep, so the estimate now drives low-battery policy.
Swap: sudo rmmod tbx505x_qg_ro ; sudo insmod /home/user/tbx505x_qg_ro_v2.ko   Rollback: sudo rmmod tbx505x_qg_ro (or reboot).

## v2 live (Kerem loaded it): UPower shows "charging, 96 %", power_supply uevent correct (raw/60-v2-live.txt). Kerem: works, but
Phosh takes a while to show charge/discharge changes (status only refreshed every 30 s).
## v3: poll 5 s (status change -> power_supply_changed within 5 s), step limit 17 x0.01 % per poll (~1 %/30 s, unchanged rate).
build/tbx505x_qg_ro_v3.deploy.ko sha256 f82c166afaf12c7ba74294d2dbb035a6b7165bcb9b85fb250f6eaa9fc5a639c6, same 34 symbols, 0 warnings, tests PASS.
