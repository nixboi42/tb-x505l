# Source checks: characterization passes; safety proof fails

Reproducible [scripts/source_checks.py](scripts/source_checks.py) produces [tests/source-checks.json](tests/source-checks.json). Logicalexit 2 denotesexpectedunmetproductionobligations; exit 1 woulddenoteacharacterizationmismatch. Counts:15 PASS characterization checks;13 FAILproductionobligations. Neitherregexmatchingnorapassinghostspec is a formal whole-kernel ownership proof.

| Check | Result | Kind | Evidence / counterexample |
| --- | --- | --- | --- |
| Captured sources match receipt | PASS | CHARACTERIZATION | raw/source-receipt.json |
| Primary numeric writer sites each one | PASS | CHARACTERIZATION | queries/inventory-counts.json |
| Three command enable sites / one input suspend site | PASS | CHARACTERIZATION | queries/writers.json |
| INT_MAX skips numeric programming | PASS | CHARACTERIZATION | smb5-lib.c:1079 |
| Soft JEITA direct off/on | PASS | CHARACTERIZATION | smb5-lib.c:2804,2810 |
| No-vote sentinel differs from comment | PASS | CHARACTERIZATION | pmic-voter.c:116-117 |
| USB callback converts NULL to INT_MAX | PASS | CHARACTERIZATION | battery.c:872-873 |
| USB final setter result discarded | PASS | CHARACTERIZATION | battery.c:921 |
| Master has no PM ops | PASS | CHARACTERIZATION | qpnp-smb5.c platform_driver initializer |
| Peer VOLTAGE_MAX means OV | PASS | CHARACTERIZATION | smb1355-charger.c:825 |
| Peer enables before ICL | PASS | CHARACTERIZATION | smb1355-charger.c:786-791 |
| Unbounded slave_pct assignment | PASS | CHARACTERIZATION | battery.c:306; kstrtoul -> int without range validation |
| Target also retains force callback | PASS | CHARACTERIZATION | target voter.c; force_active mode 0444, callback/fops remain |
| Native generic regmap debug writes excluded | PASS | CHARACTERIZATION | regmap-debugfs.c:294 |
| Selected overlay describes two enabled peers | PASS | CHARACTERIZATION | candidate-019.json fragment@36 |
| Every production writer exclusively guarded | FAIL | PRODUCTION_SAFETY_OBLIGATION | Generic full/masked/bulk wrappers unrestricted; external MFD/SPMI owners not globally excluded |
| Every raw bypass closed | FAIL | PRODUCTION_SAFETY_OBLIGATION | Soft-JEITA direct enable and input/mode writes lack transaction/readback |
| Every mode ends at bounded committed policy | FAIL | PRODUCTION_SAFETY_OBLIGATION | INT_MAX unsuspend, unplug restoration, role routing, watchdog, PM no transaction |
| Every sentinel bounded before election/arithmetic | FAIL | PRODUCTION_SAFETY_OBLIGATION | INT_MAX/no-vote branch; negative FCC/FV retained; u32 force conversions and unbounded slave_pct |
| No 3 A default can reach hardware | FAIL | PRODUCTION_SAFETY_OBLIGATION | Exact donor test accepts 3 A; preserved hw_max_icl=3 A -> HW_LIMIT -> main setter |
| No alternate >2A FCC request | FAIL | PRODUCTION_SAFETY_OBLIGATION | Main property descriptor 3 A; secondary descriptor 6 A; aggregate unclosed |
| No alternate >4.4V FV request | FAIL | PRODUCTION_SAFETY_OBLIGATION | Main property descriptor 4.8V; exact donor INT_MAX test |
| Early safe physical inhibit proven | FAIL | PRODUCTION_SAFETY_OBLIGATION | Bits known, physical stop/ordering/peer/pogo acknowledgements undocumented |
| Aggregate parallel bound proven | FAIL | PRODUCTION_SAFETY_OBLIGATION | Two descriptions; unbounded percent, arithmetic and independently enabled peer |
| Pogo electrical ownership proven | FAIL | PRODUCTION_SAFETY_OBLIGATION | GPIO description/policy exists; no schematic/independent limiter/concurrent input proof |
| Hard USB invariant integrated | FAIL | PRODUCTION_SAFETY_OBLIGATION | No guarded SMB5 consumer exists in Phase B |
| Hard FCC invariant integrated | FAIL | PRODUCTION_SAFETY_OBLIGATION | No guarded SMB5 consumer exists in Phase B |
| Hard FV invariant integrated | FAIL | PRODUCTION_SAFETY_OBLIGATION | No guarded SMB5 consumer exists in Phase B |


Search scope/evidence: eightimplementationfiles parsedlexically, everycopieddonorC/header searchedforrawI/O, sentinels, callbacks and limits; nativeMFD/regmap/SPMI/voters inspected. Missing exact production 4.9.205source, Cfunctionpointerexternalclients, computed addresses, hardware autonomous behavior and electrical wiring are explicit closure limits. Unconditionalwriterlists are not presentedaspreprocessedstock-call reachability. PhaseBhasacceptedcommonsupportonly, no SMB5 consumerguards; no safecompileportclaim.


Evidence scope: unchanged related Lenovo donor commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25` (4.9.122), preserved exact S001149/4.9.205 DT/config findings from Phase 02, and native Phase-A support/transport at `30570021083af89e2deb4803f2d8d7eff1ca71cd`. Related donor source is not the exact production kernel or a PMI632 silicon specification. Source receipts: [raw/source-receipt.json](raw/source-receipt.json). All line references below refer to preserved raw source. No tablet, SPMI, charger, kernel probe, deployment or production edit occurred. Thermal SAFE_STRONGER_EQUIVALENT is accepted history and was not re-investigated.
