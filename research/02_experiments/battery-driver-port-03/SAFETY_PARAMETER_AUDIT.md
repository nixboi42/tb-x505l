# Safety parameters and source order

No Phase-B production driver/default was permitted to compile or bind. Values below reuse exact stock evidence; related 4.9.122 source is not exact production source.

| Parameter | Approved value | Provenance | Donor consumption / gap |
| --- | --- | --- | --- |
| Float | 4400000uV | DT qcom,fv-max-uv; both profiles qcom,max-voltage-uv | parse_dt -> HW_LIMIT FV vote and profile FV; generic parameter max 4800000uV is not a board ceiling |
| FCC | 2000000uA | DT qcom,fcc-max-ua; both profiles qcom,fastchg-current-ma=2000 | parse_dt -> HW_LIMIT FCC vote; generic range max 3000000uA is not an approved default |
| USB ICL | 2000000uA | DT qcom,usb-icl-ua | **Order defect:** subtype config runs before DT parsing and selects 3000000uA fallback from zeroed chip->dt; later parse does not recompute hw_max_icl_ua |
| Thermal | 2000000/1500000/1000000/800000/500000/200000uA | DT qcom,thermal-mitigation | six cells; level0 removes thermal vote, levels1..5 use table[1..5], level6 disables charge |
| Warm FV | 4150000uV | supplier JEITA FV profile ranges | Keep separate from board 4400000uV maximum |
| Charger termination | -170mA, encoded0xffffff56 | DT qcom,chg-term-current-ma | Preserve signed conversion and signed16-bit/big-endian threshold encoding; distinct from QG270mA |
| Recharge | 4350mV and 99%SOC | DT auto-recharge-vbat-mv / auto-recharge-soc | preserve source selection/order; truthful SOC provider is deferred |
| Watchdog bark/bite | related source 64s/8s | DRIVER_DEFAULT / absent bark override in exact DT | actual production firmware state unknown; do not call this validated stock timing |
| Safety timer | no explicit recovered DT override | FIRMWARE/UNKNOWN runtime value | preserve donor register behavior; unknown timer state is not license to disable it |
| Lower termination threshold | zeroed source field if absent | DRIVER_DEFAULT; chg-term-base-current-ma absent | audit exact source behavior before deployment |

Source order evidence: qpnp-smb5.c:282; qpnp-smb5.c:324; qpnp-smb5.c:325; qpnp-smb5.c:326; qpnp-smb5.c:3128; qpnp-smb5.c:3135. Probe allocates chip with devm_kzalloc. smb5_chg_config_init consults chip->dt.usb_icl_ua before smb5_parse_dt populates it. The later HW_LIMIT ICL vote uses hw_max_icl_ua. The stock USB property is therefore not a reliable2A hard ceiling in this related source sequence. Normal charger-type votes may lower it, but their presence does not repair every setter/direct-register path.

Required future correction: parse and validate board limits before deriving subtype limits, or recompute after parsing with checked prerequisites; enforce immutable board ceilings on all setter/direct-write paths as well as votes; profile/thermal votes may only lower them. Missing/invalid limit, battery-ID, temperature or selected-profile readiness keeps persistent inhibit. No fallback may select3A or4.8V. This is a required design correction, not an implemented patch.

Host tests characterize donor register clamping at the generic3A/4.8V ranges, and separately exercise actual Phase-A MIN voters with explicit stock 2A/4.4V HW_LIMIT votes. They do not prove the unported driver has board clamps.
