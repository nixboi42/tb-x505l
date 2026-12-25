# Host state-machine and source characterization results

Memory-only files [tests/state_machine.py](tests/state_machine.py), [tests/raw_guard.py](tests/raw_guard.py), [tests/donor_tests.c](tests/donor_tests.c), [tests/donor-excerpts.h](tests/donor-excerpts.h). Extraction receipt records six unchanged source bodyhashes; mocktransport/structures replacekernel/hardware. No actual charger access.

| Test | Measured result |
| --- | --- |
| Categorical policy grid | 44800 combinations: config, cable, input, thermal, JEITA, PM, parallel, vote presence, sentinel |
| Exhaustive five-event traces | 100000 traces over 10 events includingremoval, INT_MAX, thermal recovery, PM, fault |
| Deterministic property traces | 4,000 x 80 events;57-event alphabet; seed 0x505632 |
| I/Ofault/readback mismatch | 216cases at 18 stage points across USB/POGO/BOTH and peer on/off; recoverysubsequences |
| Total state model | 865,243 transitions;12,114,278 assertions PASS |
| Raw guard | 19,921 assertions PASS: byte/mask/bulk, identity, unknown old byte, command token, address wrap |
| Exact donor characterization | Six functions; fivecounterexampleclasses; ASan/UBSan PASS |
| HostCcompiler | Clang 22.1.8; -std=c11 -Wall -Wextra -Werror; zero emitted diagnostics; explicitlyscopedunusedlegacyparameterexception |
| Production source proof | 15 characterization PASS;13 requiredsafetyobligationsFAIL (expected logicalexit 2) |


Outputs distinguish permission/requested limits from inherited hardware image. Invalid configuration, missing contract, PM, fault, unknown input, invalid JEITA, removed votes and INT_MAX suppress permission. All positive finite ceilings use board caps beforequantization. Nonstacked peer model allocates a combined USB/FCC budget; actual peer pin/wiring/OV contract is explicitly anunprovenenvironmentpremise. Conservative thermal latch survivescable/vote/PM/fault changes and only fresh level 0 recovery releases it.

Modelinitialimage deliberatelycontains 3 A USB/3 A FCC/4.8 V FV and command enabled. When physical stop contract UNKNOWN, model emitsnowrites, request output zero, permission false and physical UNKNOWN; it doesnotclaiminheritedhardwareisofforbounded. Proven contract=true tests are hypotheticalspecificationexecution, not hardware proof. Everyinjectedackfailure revokes permission evenif anenablewritealreadyoccurred; physical state UNKNOWN is reported. Physical off latency, autonomous intermediate currents andrealconcurrency are outside hostmodelproof.

Rawguardspec is anillustrativenumeric/coremodeallowlist, not complete field production guard. It preflightsspans withoutdoingI/O. Donor tests mock SDP helper (itsmodevaluescoveredbysourceaudit); exact INT_MAX/non-SDP andJEITAbodiesexerciseactualsourcecontrolflow. An unused client_id in unchanged vote_min requiresalocal diagnostic exception forimportedexcerpts; nootherharnesswarningissuppressed. Output logs andJSON results preserved; productioncodeisuntouched.

Reproduction in WSL Debian: python 3 scripts/collect.py; python 3 scripts/audit.py; python 3 scripts/extract_donor.py; python 3 scripts/run_donor_tests.py; python 3 tests/state_machine.py; python 3 tests/raw_guard.py; python 3 scripts/source_checks.py (logicalexit 2 expected); python 3 scripts/reports.py. Runfromthisbundle or use absolute paths. Sourcecollection requiresalreadyexistingacceptedworktreeandpriorbundles; no hardware dependencies.


Evidence scope: unchanged related Lenovo donor commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25` (4.9.122), preserved exact S001149/4.9.205 DT/config findings from Phase 02, and native Phase-A support/transport at `30570021083af89e2deb4803f2d8d7eff1ca71cd`. Related donor source is not the exact production kernel or a PMI632 silicon specification. Source receipts: [raw/source-receipt.json](raw/source-receipt.json). All line references below refer to preserved raw source. No tablet, SPMI, charger, kernel probe, deployment or production edit occurred. Thermal SAFE_STRONGER_EQUIVALENT is accepted history and was not re-investigated.
