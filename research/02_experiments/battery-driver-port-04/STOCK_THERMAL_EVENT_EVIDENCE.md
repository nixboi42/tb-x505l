# Exact stock and related-source evidence

Existing matched S001149 DT/config/vendor policy from bringup-02 was reused; no firmware download, DT selection, profile/dependency reanalysis or device session was performed. Only five relevant members were extracted read-only from the preserved vendor.img. Image SHA256 23907b2dc4b35dac04d446400940d6f7f856e9a5394752cd583bcc6229445e30 matched the previous receipt. Members/hashes and extraction limitations are in raw/vendor-member-extraction.json. Exact producer code is related Lenovo source, not recovered production kernel source.

| Label | Finding | Supporting artifact |
|---|---|---|
| EXACT_STOCK_EVIDENCE | FB=y, FB_NOTIFY=y, FB_MSM/MDSS=y, DRM not set; stock uses the framebuffer/MDSS configuration | raw/stock/dt/x505x/stock.config |
| EXACT_STOCK_EVIDENCE | Battery monitor policy: quiet-therm-adc; sampling5000; thresholds40000/42000/44000; clears38000/40000/42000; actions battery; action_info2/4/5 | raw/stock/firmware/x505x/vendor/etc/thermal-engine.conf |
| EXACT_STOCK_EVIDENCE | quiet-therm-adc uses user_space governor and phandle/channel 0x8c/0x53; quiet-therm-step uses same sensor with step_wise and passive1000 ms | raw/selected-contract-nodes.json, full matched DT snapshot |
| EXACT_STOCK_EVIDENCE | Charger caps USB/FCC2,000,000 uA, FV4,400,000 uV; six exact thermal cells; SW JEITA, step charging and HW die mitigation flags | same matched DT |
| EXACT_STOCK_EVIDENCE | thermal-engine service class main/root; explicit persist.usb.chgdisabled writes charging_enabled 0/1 | raw/vendor-extract/etc/init/hw/init.target.rc:99,102,134 |
| EXACT_STOCK_EVIDENCE | Matched thermal-engine binary contains battery/system_temp_level path and battery mitigation/init-level-zero messages | raw/stock-thermal-binary-strings.txt; binary SHA in extraction receipt |
| EXACT_STOCK_EVIDENCE | Binary also contains fb0/msm_fb_thermal_level; this proves a string's presence, not a connection to SMB5's display callback | same strings |
| DONOR_SOURCE_EVIDENCE | THERMAL_CONFIG_FB defined in smb5-lib.h:111; FB early-unblank and late-powerdown callback registered under CONFIG_FB | raw/donor sources |
| DONOR_SOURCE_EVIDENCE | Donor battery descriptor exposes CHARGE_CONTROL_LIMIT/MAX and uses setter for CHARGE_CONTROL_LIMIT, whereas SYSTEM_TEMP_LEVEL appears in writeability switch only | qpnp-smb5.c:1340,1552,1650 |
| INFERENCE | quiet sensor policy manages a board/skin-related charging budget independently of supplier battery thermistor data | shared quiet sensor DT/cooling maps plus vendor policy; physical sensor placement is not established |

Important ABI gap: exact production thermal-engine's system_temp_level string does not establish a working interface to the related donor descriptor's charge_control_limit. Strings do not prove successful opens/writes, runtime call state or production-kernel notifier timing. No thermalcall writer was found in the five extracted relevant init files or selected binary strings; this is a scoped negative result, not proof no application writes it. Stock init can request charging_enabled=1; an eventual port must route enable through its inhibit gate.

There is no exact-stock evidence here of DRM/panel notification, or of suspend/resume replacing the framebuffer contract. Related fbmem/MDSS source proves the event producer's ordering, not the exact 4.9.205 compiled implementation. Exact runtime display relaxation remains unverified. The chosen stronger policy does not need it: missing/unusable thermal producer or unknown profile must leave charging inhibited. No production binary was executed.
