# TB-X505X suspend, survey 2026-12-14 (read-only)

- Only s2idle exists (`/sys/power/mem_sleep` = `[s2idle]`). PSCI 1.0 with OS-initiated domains: cpu-sleep-0 (standalone power collapse) plus cluster-power-collapse. Never suspended this boot (suspend_stats all 0).
- Kernel: SUSPEND, PM_SLEEP, ARM_PSCI_CPUIDLE(_DOMAIN), QCOM_SPM, QCOM_STATS, QCOM_MPM=y. PM_DEBUG off (so no pm_test, pm_print_times, pm_debug_messages).
- Wake sources enabled now: PMIC power key, PMIC RTC, hall sensor (gpio-keys SW_LID, TLMM 41), modem remoteproc, the battery power_supply. Not wake-capable: volume up (gpio-keys TLMM 91, DT lacks `wakeup-source`), volume down (pm8941 resin, DT lacks `wakeup-source`), Goodix touch.
- DTS bug: hall pinctrl node configures gpio43, but the key uses gpio41 (stock DTBO hall,irq-gpio = 0x29 = 41). The bias-pull-up lands on the wrong pin.
- logind: HandleLidSwitch=suspend (default), HandlePowerKey=ignore. So closing a magnetic cover already asks for suspend (untested).
- Session: swayidle `before-sleep 'tablet-lock &'` backgrounds the lock, so swayidle -w doesn't wait for the lock to be shown. Possible unlocked flash on resume. Fix later.
- Inhibitors: NM, rtkit, UPower, swayidle (delay), power-key handler (handle-power-key block), sshd PAM sessions (block, only while SSH is open).

## Future kernel config (collect, don't build now)
- CONFIG_PM_DEBUG, CONFIG_PM_ADVANCED_DEBUG, CONFIG_PM_SLEEP_DEBUG
- CONFIG_CP15_BARRIER_EMULATION (already noted by Kerem; needs ARMV8_DEPRECATED)

## Future DTS changes
- `&pm8953_resin { wakeup-source; }` and `wakeup-source;` in key-volup (volume keys wake)
- hall pinctrl pins = "gpio41"
- `&venus_mem { status = "okay"; }` (already pending)

## Step 1 (needs root): s2idle-test.sh rtc 20 (sha256 f5077cfa...)

## Before the long drain test
- Check which tbx505x_qg_ro is loaded (v3 sha f82c166a..., or v4 from the battery thread with a pmi632-usb supply) and that it suspends/resumes cleanly (battery wakeup source, no aborts).
