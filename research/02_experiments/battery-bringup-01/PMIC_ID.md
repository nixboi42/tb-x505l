# PMIC identification

| Model | USID | Live compatible | reg | Confidence |
| --- | --- | --- | --- | --- |
| PM8953 | 0 | "qcom,pm8953", "qcom,spmi-pmic" | <0x0 0x0> | EXACT_TARGET_CONFIRMED (live DT identity) |
| PM8953 (second USID) | 1 | "qcom,pm8953", "qcom,spmi-pmic" | <0x1 0x0> | EXACT_TARGET_CONFIRMED (live DT identity) |
| PMI632 | 2 | "qcom,pmi632", "qcom,spmi-pmic" | <0x2 0x0> | EXACT_TARGET_CONFIRMED (live DT identity) |
| PMI632 (second USID) | 3 | "qcom,pmi632", "qcom,spmi-pmic" | <0x3 0x0> | EXACT_TARGET_CONFIRMED (live DT identity) |

Controller `/soc@0/spmi@200f000`, compatible `qcom,spmi-pmic-arb`, bus `spmi-0`; devices `0-00` through `0-03`. Two PMICs use two USIDs each; these are not four separate chips. Controller log reports PMIC arbiter v2. No silicon revision number is exposed in collected normal sysfs/logs; raw revision-register reads were not attempted. EXACT_TARGET_CONFIRMED above means the target's live DT and bound topology, not a newly measured chip marking/revision.

Stock SDM429 candidate `stock/boot/candidate-001` uses the same PM8953@0/@1 and PMI632@2/@3 names and SPMI IDs. Its root PMIC selection tuple is `<0x10016 0x25 0x0 0x0>`. This corroborates SAME_FAMILY_LIKELY hardware, without proving Lenovo SKU/battery identity.

PM8953: PON 0x0800; temperature alarm 0x2400; VADC 0x3100; RTC 0x6000; GPIO 0xc000. Current regulators are controlled through the RPM regulator node `qcom,rpm-pm8953-regulators`. PMI632: charger ranges 0x1000–0x1600 and flash 0xa600 in stock; QG 0x4800 with SDAM 0xb100 in stock; current ADC5 0x3100, disabled ADC-TM 0x3500, PBS 0x7400, SDAM 0xb600, GPIO 0xc000. PMI632 USID3 has LPG/vibrator/display bias peripherals; they are outside the proposed change scope.

Evidence: `current/live.dts`, `current/live.json`, `stock/boot/candidate-001.dts`, and live SPMI/sysfs logs. Stock revid nodes exist at 0x0100 for PM8953 and PMI632, but their presence is not a live revision measurement.
