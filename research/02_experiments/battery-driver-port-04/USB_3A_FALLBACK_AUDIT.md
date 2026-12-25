# Persistent 3 A fallback audit

DONOR_SOURCE_EVIDENCE, pinned related source. Exact matched DT says2,000,000 uA. No hardware operation was performed.

| Sequence | Source | Value/effect |
|---|---|---|
| allocate | qpnp-smb5.c:3100 devm_kzalloc | chip->dt.usb_icl_ua=0; chg->hw_max_icl_ua=0 initially |
| identify/configure | probe:3128 -> smb5_chg_config_init:283 | PMI632 branch:324..326 chooses dt.usb_icl_ua>0 ? value : PMI632_MAX_ICL_UA(3000000) |
| parse | probe:3135 -> smb5_parse_dt:402 | qcom,usb-icl-ua read:437..440 ->2,000,000 stock, or -EINVAL sentinel on absence/read failure; dcp_icl_ua assigned:525 |
| library setup | probe:3141 -> smblib_init | voter/provider setup happens after parsing; qcom_batt_init registers work/notifiers and can acquire an existing main supply; a present parallel supply also triggers stat-sw-override register writing before init_hw. No fallback-specific vote before parse |
| hardware init | probe:3180 -> smb5_init_hw:2041 | many configuration writes, APSD/flash/mode operations occur before HW_LIMIT vote within this function, but after parsing |
| persistent vote | init_hw:2197..2198 | USB_ICL, HW_LIMIT_VOTER, enabled iff hw_max_icl_ua>0, value=3000000 |
| register main | probe:3200 | main supply becomes available after initial HW_LIMIT vote; battery.c callback returns if main_psy absent |
| initial status/post init | probe:3228,3241; post_init:2441 rerun_election | callback can forward effective value once main is known |

Only assignment to hw_max_icl_ua in the audited source is the preparse one. Parsing does not repair it. Thus it is NOT a harmless placeholder overwritten before use. It can influence a MIN election. A 3 A ceiling does not force3 A if a smaller active vote wins; normal stock DCP_CURRENT_UA and parsed DCP_VOTER are2 A, SDP/CDP/POGO/THUB can be lower. HVDCP and TypeC-high constants are3 A, though exact stock has hvdcp-disable and the target port must retain its validated connector/protocol policy. Do not use those generic branches as proof they physically occur on this stock tablet.

Preparse verdict: the local3 A value is not passed into a voter, property setter or write before parse completion. Config-init reads subtype/revid and assigns software descriptors/state; no3 A register write occurs there. Early returns on subtype/DT parse error do not run init_hw. Hardware already enabled before that point? UNKNOWN: neither preserved stock config nor this source establishes bootloader/firmware charge state. Obtaining a regmap is not disabling charging.

Afterparse verdict: a source-allowed3 A effective/request path exists, with no TB-X505X clamp. The main setter accepts direct values and bypasses voter ceilings. Numeric ICL descriptor max3 A admits it. This is UNSAFE FOR TB-X505X as a port guarantee, independently of how often the exact stock policy would choose a lower vote. Tests confirm its encoding with the exact donor parameter setter; they do not establish actual current on hardware.

Required correction design: identify subtype without using unparsed current; select immutable board2 A capability; validate mandatory DT/profile; set hw_max_icl_ua=min(parsedUSB,boardUSB) after successful validation, with no3 A board fallback. Add final numeric/raw/inhibit enforcement from CURRENT_CEILING_DESIGN.md. Missing/invalid DT must fail, not fill a hardware-read or descriptor-max default. Until all bypass/mode/enable paths are bounded in an actual adaptation, result is NOT SAFELY_BOUNDED.
