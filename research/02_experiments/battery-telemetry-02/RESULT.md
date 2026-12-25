# Battery telemetry 02: coulomb-counting read-only module (2026-12-14)

Hard rule kept: no SMB5 charger writes, and no writes at all. The module has no regmap write symbols (raw/41-module-audit.txt).

## Findings
- **Mainline:** Val Packett's qcom_qg v1 (phone-devel, 12 Nov 2026) is not merged. It gives OCV-table SOC only, with no coulomb counting. Its STATUS is only Charging or Discharging. It writes the QG hold bits 0x4841/0x4842 and 0x4809. Not adopted.
- **The QG hardware accumulator runs with no setup** (raw/probe-bat-unplugged.txt, raw/probe-charging.txt):
  - Registers: I_ACCUM 0x488B..D (s24 sum of raw IBAT samples) and ACCUM_CNT 0x488E.
  - Rate: about 3.3 samples/s.
  - Both restart about every 256 samples (~78 s), when the STATUS3[3:0] FIFO length changes. The FIFO is flushed on plug-in.
  - The sign is negative while charging, and it decodes correctly.
- **S2 average V (0x4880)** is valid. **S3 good OCV (0x4874)** is 0x8000 (no sleep OCV yet), and SDAM learned capacity is 0.
- **Temperature:** the stock battery thermistor is ADC5 channel 0x4a with a 100k pull-up. The in-tree qcom-spmi-adc5 (built in) has no ADC5_BAT_THERM_100K_PU table entry, so a kernel patch plus DT channel@4a is needed (cf. Packett series patches 3/5 and 4/5).

## v4 (source/, build/tbx505x_qg_ro_v4.deploy.ko sha256 a7ce0a7d...)
- **Capacity:** charge is integrated from the accumulator. The anchor is the PON OCV if loaded within 180 s of boot, else a voltage estimate. It is set to 100 % at TERMINATE, or at TAPER with less than 120 mA. While discharging, it pulls toward the voltage estimate by 1/512 per poll (~43 min). After suspend, the boottime gap is integrated with the FIFO mean.
- **Status:** Full and Not charging are reported, not only Charging and Discharging.
- **Properties:** health (BAT_OV), voltage_avg, voltage_ocv (estimate), current_avg, charge_now/full/counter, time_to_empty/full_avg.
- **Supplies:** a new `pmi632-usb` supply (ONLINE), supplied_to battery.
- **Polling:** suspend cancels the poll and resume requeues it.
- **Live test (7ce9a450 build, before the EMA seed fix):**
  - Charging 68 %, cc and voltage estimate agree (68.2 vs 67.9 %).
  - UPower sees the battery charging plus line power online, with 6.9 h to full.
  - tablet-shell reads the first supply with a capacity file, which is `battery`.

## Scripts (on the tablet in ~/battery-telemetry-02)
- `v4-try.sh`: session-only swap.
- `v4-install.sh`: persistent install. It backs up v3 to /root/tbx505x-qg-ro-v3-backup.
- `v4-rollback.sh`: puts v3 back.
- Rebuild with any kernel change: `scripts/build-module.sh`.
