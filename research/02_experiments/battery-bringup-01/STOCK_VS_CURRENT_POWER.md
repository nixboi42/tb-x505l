# Stock versus current power topology

| Component | Stock | Current Linux | Match? | Variant confidence | Required? |
| --- | --- | --- | --- | --- | --- |
| SPMI controller | qcom,spmi-pmic-arb @0x200f000 | same controller, bound | Yes | EXACT_TARGET_CONFIRMED controller | Yes |
| PMIC nodes | PM8953 USID0/1 + PMI632 USID2/3 | matching live compatibles/USIDs | Yes, DT topology | EXACT_TARGET_CONFIRMED target identity; stock SAME_FAMILY_LIKELY | Yes |
| Regulators | downstream RPM/PMIC topology | RPM PM8953 regulators; bound consumers | functional subset; no wholesale equality | VARIANT_SPECIFIC settings | dependencies only |
| Charger | qcom,qpnp-smb5; blocks 0x1000–1600 | no charger node | NO: FIRST MISSING PIECE | SAME_FAMILY_LIKELY hardware; VARIANT_SPECIFIC settings | Yes |
| Fuel gauge/BMS | qcom,qpnp-qg @0x4800 + SDAM0xb100 | no gauge/BMS node | No | SAME_FAMILY_LIKELY | capacity/current/status |
| Battery profile | ATL/Sunwoda 4850 profiles; IDs56/21 | no battery-data/profile | No | UNKNOWN target; X505L_ONLY availability | stock QG/charging policy |
| ADC | PM8953 VADC + PMI632 downstream ADC5/VADC | PM8953 VADC + PMI632 ADC5 bound | blocks match; binding/channel semantics differ | SAME_FAMILY_LIKELY | dependencies/telemetry |
| USB/VBUS detection | SMB5 USBIN IRQs; DPDM; pogo/USB GPIOs | USB dummy extcon; VBUS regulator/typec disabled | partial USB stack only | VARIANT_SPECIFIC GPIO/connector path | charger input state |
| Thermal channels | PMIC ADC-TM + JEITA/profile + vendor thermal engine | PMIC die temperatures; ADC-TM disabled | No stock battery policy equivalent | VARIANT_SPECIFIC | safe charging |
| Charger IRQs | SPMI USID2 charger/USB/misc IRQ tuples | no charger IRQ consumers | No | SAME_FAMILY_LIKELY addresses | Yes |
| Battery ID | stock 15% selector, 56/21 kohm profiles | bat_id channel output673313; selector absent | unvalidated | UNKNOWN pack identity | profile-dependent |
| power_supply links | SMB5/QG registered supplies and dependencies | empty power_supply class | No | UNKNOWN exact stock runtime registration names | Yes |

First concrete blocker: charger DT description is absent, not merely status=disabled. Gauge and battery-data are also absent. This is a static diagnosis, not a claim that one DT patch would suffice: related source audit shows SMB5/QG support gaps. Do not substitute SMB2 compatibles or enable Type-C/VBUS as a shortcut. Stock generic board-ID/SoC-ID matches do not validate pogo GPIOs, current/voltage/thermal limits or battery profiles.
