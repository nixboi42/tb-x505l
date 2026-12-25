# Battery telemetry 01: read-only live audit (2026-12-06)

Primary classification: **MINIMAL_QG_READONLY_DRIVER_FEASIBLE** (secondary: SOC_STOCK_USERSPACE_DEPENDENT / REQUIRES_NEW_ESTIMATOR).

Tablet boot `<UUID>`, kernel 7.1.3-msm89x7 (apk 7.1.3-r0, pinned). No hardware writes, no driver
binding, no module load, no DT change. Display DTB in /boot unchanged (sha256 4eeb4cce...), guard path unit active.
Root reads went through a single root-owned script (`scripts/tbx505x-pmic-readonly`, sha256 a6077f5a...76ed9) run via a
temporary doas rule; it reads the mainline regmap debugfs file `/sys/kernel/debug/regmap/0-02/registers` (mode 0400,
CONFIG_REGMAP_ALLOW_WRITE_DEBUGFS not set) one register per read(2).

## Answers
| Question | Answer | Evidence |
| --- | --- | --- |
| Does it charge under Linux today? | **Yes**, autonomously on PMI632 hardware/bootloader settings, no Linux charger driver | CHGR_STATUS1 0x1006 = FULLON then TAPER; QG IBAT -460 → -635 → -550 mA; VBAT rose 4.300 → 4.370 V |
| Charger settings in effect | FV reg 0x1070=0x4b → 4.35 V; FCC reg 0x1061=0x14 → 1.0 A; CHARGING_ENABLE_CMD 0x1042=0x01 | donor qpnp-smb5.c smb5_pmi632_params (FV 3.6 V + 10 mV/step, FCC 50 mA/step) |
| Safety flags | BAT_OV (0x1007 bit1) clear; STATUS7 0x100D = 0 (no JEITA soft/hard limit); CHGR/BATIF INT_RT = 0 | raw/30, raw/31 |
| Input | USBIN plugged (0x1310 bit4), APSD result 0x1308=0x02 = OCP adapter; ~4.75 V, ~0.7–0.8 A (ADC usb_in_i × 2.5, stock scale) | raw/31 |
| QG active after boot firmware? | **Yes**: QG_STATUS1 0x4808 = 0xC3 (QG_OK, battery present) | READABLE_IF_FIRMWARE_LEFT_QG_ACTIVE |
| VBAT | Available: QG LAST_ADC_V (0x48C0, ×194.637 µV) and ADC5 vbat_sns; agree within ~10 mV | raw/32 |
| Signed IBAT | Available: QG LAST_ADC_I (0x48C2, s16 ×152.588 µA, negative = charging); bare reads stable, taper shape plausible | raw/32 |
| Battery temp | **Not available** as a reading. No batt_therm channel in current DT; `bat_id` channel ~674 k (unconverted) | raw/10 |
| batt-id | Raw only (ADC5 bat_id), resistance conversion not validated | raw/10 |
| Presence | QG_STATUS1 bit0 | raw/30 |
| SOC | **Not autonomous**: QG SDAM state block 0xB146–0xB175 all zero (no valid saved SOC), SOC_MONOTONIC 0xFF | raw/30 |

## Open questions (do not block level-1/2 telemetry)
- CV plateau measured at 4.370 V by both QG and ADC5 while FV code decodes to 4.35 V: either a 20 mV measurement offset, regulation at a
  different point, or the PMI632 FV encoding differs from the donor table. Still below stock fv-max 4.40 V.
- CHGR_STATUS2 0x1007 = 0x28: bits 5 and 3 are not defined in the donor header.
- Power-path / ICL registers are at DCDC base 0x1100 (0x1107/0x110B), not 0x1607/0x160B as the script read; those two values in raw/ are
  unrelated MISC registers and are not interpreted.
- Burst-average IBAT (0x48C6) is read without the stock hold bit; occasional mismatch vs LAST_ADC_I shows it can be torn. Use LAST_ADC_I.

See CURRENT_TELEMETRY_SOURCES.md, QG_LIVE_STATE.md, NEXT_ACTION.md.

## Update: driver deployed (2026-12-06, same day)
Kerem asked to deploy, then for a percentage, then to make it permanent. Module tbx505x_qg_ro v3
(sha256 f82c166a...a639c6) is installed at /lib/modules/7.1.3-msm89x7/extra/ with /etc/modules-load.d/tbx505x-qg-ro.conf
(scripts/tbx505x-qg-ro-install.sh, undo with tbx505x-qg-ro-uninstall.sh). After reboot (boot 5bae4a62...) it loaded on its own;
UPower shows the battery charging with an estimated percentage; display DTB still 4eeb4cce..., guard active (raw/70-after-reboot.txt).
Capacity is a voltage-based estimate (see FIRST_LIVE_TEST_DESIGN.md), not stock QG SOC. Module only reads registers.
Known limit: the first estimate is taken at probe while boot load is high, so it can start a few % low; on battery it then only falls.
The temporary doas rule and /usr/local/sbin/tbx505x-pmic-readonly were removed by Kerem.
