# PMI632 SMB5 resources — preserved stock evidence

Authority: battery-bringup-02/dt/x505x/selected-power-tree.json, matched X505X configuration already validated in prior phases. No firmware or variant analysis was repeated. raw/stock-resource-evidence.json retains the selected existing nodes and raw property bytes. Numeric stock phandles are evidence, not portable binding labels.

Controller 0x0200f000; PM8953 USIDs 0/1; PMI632 USIDs 2/3. Charger under USID2: CHGR 0x1000, DCDC 0x1100, BATIF 0x1200, USBIN 0x1300, TYPEC 0x1500, MISC 0x1600, FLASH 0xa600; each span 0x100. Constants in smb5-reg.h map the first six banks; schgm-flash owns flash constants. DCIN 0x1400 is a generic donor bank and is not a selected stock child. Do not assume a Type-C physical connector from the peripheral name; donor checks hardware mode registers.

Parent MFD regmap and current qcom_pmic_get provide the native boundaries. Donor qcom,pmic-revid phandle maps revision/errata information, not an invented silicon revision. Silicon revision remains unknown pending a separately authorized hardware stage.

dpdm-supply references the stock USB PHY regulator provider (phandle 0xcb); native regulator ownership is required. Stock OTG current limit1A concerns source mode, not allowed charging FCC. USB-state TLMM86, pogo-state90, OTG-enable94, pogo-enable130, input OVP25; stock cells have flags0. Donor manually interprets USB/pogo state low as present. Descriptor polarity must be verified per line, not blindly applied globally. USB-ID124 and Y-cable support strap127 are USB-policy coupling, not SMB5 DT GPIO properties.

Charger qcom,chg-vadc and QG qcom,qg-vadc refer to PMI632 ADC0x3100; battery-ID/thermistor channels0x4b/0x4a. Stock ADC thermal monitor0x3500 is separate. Native IIO channel names, raw/processed scale and supplier 30k thermistor behavior remain unadapted. SDAM0xb100/0x100 belongs to QG persistence; SMB5 has no direct SDAM call. Phase-A NVMEM adapter remains shared support, not permission to share QG writes. Battery-data phandle 0xcd names both profiles.

FCC/FV/USB_ICL elections are created by battery.c; CHG_DISABLE and event-specific votes are in smblib. Registration, callback ownership and destruction ordering require the master/main interface in CHARGER_MASTER.md.

Named IRQ tuples below are exact stock USID/peripheral/interrupt/trigger cells. The donor walks children and uses of_irq_get_byname; it requests only entries with non-null handlers, not every stock name. Preserve missing/unsupported names visibly and verify required fault/wakeup handlers before any bind. No IRQ was requested in this task.

| Stock child | IRQ name | Exact tuple |
| --- | --- | --- |
| `qcom,chgr@1000` | `chgr-error` | `<0x2 0x10 0x0 0x1>` |
| `qcom,chgr@1000` | `chg-state-change` | `<0x2 0x10 0x1 0x1>` |
| `qcom,chgr@1000` | `step-chg-state-change` | `<0x2 0x10 0x2 0x1>` |
| `qcom,chgr@1000` | `step-chg-soc-update-fail` | `<0x2 0x10 0x3 0x1>` |
| `qcom,chgr@1000` | `step-chg-soc-update-req` | `<0x2 0x10 0x4 0x1>` |
| `qcom,chgr@1000` | `fg-fvcal-qualified` | `<0x2 0x10 0x5 0x1>` |
| `qcom,chgr@1000` | `vph-alarm` | `<0x2 0x10 0x6 0x1>` |
| `qcom,chgr@1000` | `vph-drop-prechg` | `<0x2 0x10 0x7 0x1>` |
| `qcom,dcdc@1100` | `otg-fail` | `<0x2 0x11 0x0 0x1>` |
| `qcom,dcdc@1100` | `otg-oc-disable-sw` | `<0x2 0x11 0x1 0x1>` |
| `qcom,dcdc@1100` | `otg-oc-hiccup` | `<0x2 0x11 0x2 0x1>` |
| `qcom,dcdc@1100` | `bsm-active` | `<0x2 0x11 0x3 0x3>` |
| `qcom,dcdc@1100` | `high-duty-cycle` | `<0x2 0x11 0x4 0x3>` |
| `qcom,dcdc@1100` | `input-current-limiting` | `<0x2 0x11 0x5 0x3>` |
| `qcom,dcdc@1100` | `concurrent-mode-disable` | `<0x2 0x11 0x6 0x1>` |
| `qcom,dcdc@1100` | `switcher-power-ok` | `<0x2 0x11 0x7 0x3>` |
| `qcom,batif@1200` | `bat-temp` | `<0x2 0x12 0x0 0x1>` |
| `qcom,batif@1200` | `all-chnl-conv-done` | `<0x2 0x12 0x1 0x1>` |
| `qcom,batif@1200` | `bat-ov` | `<0x2 0x12 0x2 0x3>` |
| `qcom,batif@1200` | `bat-low` | `<0x2 0x12 0x3 0x3>` |
| `qcom,batif@1200` | `bat-therm-or-id-missing` | `<0x2 0x12 0x4 0x3>` |
| `qcom,batif@1200` | `bat-terminal-missing` | `<0x2 0x12 0x5 0x3>` |
| `qcom,batif@1200` | `buck-oc` | `<0x2 0x12 0x6 0x3>` |
| `qcom,batif@1200` | `vph-ov` | `<0x2 0x12 0x7 0x3>` |
| `qcom,usb@1300` | `usbin-collapse` | `<0x2 0x13 0x0 0x3>` |
| `qcom,usb@1300` | `usbin-vashdn` | `<0x2 0x13 0x1 0x3>` |
| `qcom,usb@1300` | `usbin-uv` | `<0x2 0x13 0x2 0x1>` |
| `qcom,usb@1300` | `usbin-ov` | `<0x2 0x13 0x3 0x3>` |
| `qcom,usb@1300` | `usbin-plugin` | `<0x2 0x13 0x4 0x3>` |
| `qcom,usb@1300` | `usbin-revi-change` | `<0x2 0x13 0x5 0x3>` |
| `qcom,usb@1300` | `usbin-src-change` | `<0x2 0x13 0x6 0x1>` |
| `qcom,usb@1300` | `usbin-icl-change` | `<0x2 0x13 0x7 0x1>` |
| `qcom,typec@1500` | `typec-or-rid-detect-change` | `<0x2 0x15 0x0 0x3>` |
| `qcom,typec@1500` | `typec-vpd-detect` | `<0x2 0x15 0x1 0x3>` |
| `qcom,typec@1500` | `typec-cc-state-change` | `<0x2 0x15 0x2 0x1>` |
| `qcom,typec@1500` | `typec-vconn-oc` | `<0x2 0x15 0x3 0x1>` |
| `qcom,typec@1500` | `typec-vbus-change` | `<0x2 0x15 0x4 0x3>` |
| `qcom,typec@1500` | `typec-attach-detach` | `<0x2 0x15 0x5 0x1>` |
| `qcom,typec@1500` | `typec-legacy-cable-detect` | `<0x2 0x15 0x6 0x1>` |
| `qcom,typec@1500` | `typec-try-snk-src-detect` | `<0x2 0x15 0x7 0x1>` |
| `qcom,misc@1600` | `wdog-snarl` | `<0x2 0x16 0x0 0x1>` |
| `qcom,misc@1600` | `wdog-bark` | `<0x2 0x16 0x1 0x1>` |
| `qcom,misc@1600` | `aicl-fail` | `<0x2 0x16 0x2 0x1>` |
| `qcom,misc@1600` | `aicl-done` | `<0x2 0x16 0x3 0x1>` |
| `qcom,misc@1600` | `smb-en` | `<0x2 0x16 0x4 0x3>` |
| `qcom,misc@1600` | `imp-trigger` | `<0x2 0x16 0x5 0x1>` |
| `qcom,misc@1600` | `temp-change` | `<0x2 0x16 0x6 0x1>` |
| `qcom,misc@1600` | `temp-change-smb` | `<0x2 0x16 0x7 0x1>` |
| `qcom,schgm-flash@a600` | `flash-state-change` | `<0x2 0xa6 0x2 0x1>` |
| `qcom,schgm-flash@a600` | `ilim1-s1` | `<0x2 0xa6 0x5 0x1>` |
| `qcom,schgm-flash@a600` | `ilim2-s2` | `<0x2 0xa6 0x6 0x1>` |
| `qcom,schgm-flash@a600` | `vreg-ok` | `<0x2 0xa6 0x7 0x3>` |

No DTS fragment was created, no enabled node was added, and no DT build or deployment occurred.
