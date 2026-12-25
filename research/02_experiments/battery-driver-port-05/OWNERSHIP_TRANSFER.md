# Firmware-to-Linux transfer: unsafe/unproven

| Order | Donor operation / evidence | Ownership significance |
| --- | --- | --- |
| 1 | smb5_probe:3092 allocates, acquires parent regmap:3122 | No physical state guarantee; device/USID identity needed |
| 2 | smb5_chg_config_init:3128 selects PMI 632 descriptor/default/revision; parse_dt:3136 | Revision is not limit read; DT parsed before stale 3 A HW vote; missing data may remain optional |
| 3 | smblib_init:3141 ->qcom_batt_init ->qcom_step_chg_init ->create_votables:4642 | Shared master ownsFCC/FV/USB_ICL; callbacks/workobjectscreated before verified clamps |
| 4 | smblib_init looksupbms/parallel; ifpeerexists stat_sw_override_cfg(false):4655 | Can clear STAT override 0x1648 bit 3: hardware hand off beforeinit_hw; depends registration order |
| 5 | register notifier:4664 and vbus/vconn/extcon interfaces | Other asynchronous owners become visible; noearly inhibit |
| 6 | smb5_init_hw:2039 reads FCC/FV only if DT negative; alwaysreadsUSBICL/AICL defaults:2050-2066 | First direct numeric reads; return values here ignored; inherited state can be used as profile/default |
| 7 | init_hw changes HVDCP/STAT/mode/OTG; votes DT/profile:2185-2194; staleHW_LIMITUSB:2197 | Noaggregatecommittedlimitimage; mainPSYnotyetregisteredso callbacks may return success without write |
| 8 | DEFAULTCHG_DISABLE false vote:2221 enables path; noverifiedinhibitpreceded it | Firstintendedenableaction can occur before main numeric callbacks are available |
| 9 | USB/main/battery PSY registration afterinit_hw:3179-3215 | Internal/elected requests nowcanreach final setters; external property clients accessible |
| 10 | determine_initial_status:3230 invokesIRQhandlersinclJEITA; request IRQs/post_init | Re-election/statusreplay canenableorreapply; no consolidated readback |
| 11 | cleanup/deinit/remove/shutdown | Workcancellation/mode changes; no universal verified off guarantee |


The first physical inhibit time is **not established**. A user/thermal/no-battery/OTG vote may later inhibit, but there is no unconditional early safe-stop transfer. Inherited firmware can remain charging at unknown current/voltage while parsing; source does not disprove it. This is possible retained state, not an observation of boot firmware.

Probe failure before validated access makes no new charger requests. It does not stop an already active firmware-controlled charger. A software model must retain UNOWNED/physical UNKNOWN and never report that merely returning an error means charging is off. The model deliberately starts with oversized inherited bytes and verifies this distinction.


Evidence scope: unchanged related Lenovo donor commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25` (4.9.122), preserved exact S001149/4.9.205 DT/config findings from Phase 02, and native Phase-A support/transport at `30570021083af89e2deb4803f2d8d7eff1ca71cd`. Related donor source is not the exact production kernel or a PMI632 silicon specification. Source receipts: [raw/source-receipt.json](raw/source-receipt.json). All line references below refer to preserved raw source. No tablet, SPMI, charger, kernel probe, deployment or production edit occurred. Thermal SAFE_STRONGER_EQUIVALENT is accepted history and was not re-investigated.
