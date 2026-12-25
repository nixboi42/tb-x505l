# Sentinel and arithmetic semantics

All occurrences preserved in [queries/sentinels.txt](queries/sentinels.txt) across the copied donor tree; table covers safety-relevant semantic classes and conversions. Display/gauge fake telemetry -EINVAL is not automatically a charger limit. A literal 0 has different meanings in different APIs.

| Value/site | Meaning / effective result | Encoder / hardware consequence | Unlimited / overflow / required disposition |
| --- | --- | --- | --- |
| INT_MAX in vote_min | Initializer, strict greater comparison; an onlyINT_MAX vote never gets a client; effective becomes-EINVAL | USB callback NULL ->INT_MAX; FCC/FV negative no-op | Not harmless infinity; donor body tested |
| no MIN/MAX vote | -EINVAL result, NULL client (comment sayingINT_MAX is stale) | USB maps NULL toINT_MAX then mode/unsuspend; FCC/FV leave old requests | Reject unresolved election; retain immutable ceiling/valid producer |
| INT_MAX USB setter | Explicit skip numeric and choosehc=false, override=false | Preserves 0x1370, writes mode/override, clears suspend, rerunsAICL | Autonomous selection/current UNKNOWN; must not forward sentinel |
| INT_MAX USB getter | ReturnsINT_MAX as function return if override clear; output pointer not set there | Can be mistaken for positive status; original output initialized? external use auditunclosed | Getter sentinel is distinct from errno and encoded value |
| INT_MAX FCC/FV main | Large finite signed request to generic encoder | Saturates to donor 3 A/4.8V; direct commands later can enable | Reject or map validated ceiling before split/encoder |
| INT_MAX parallel max / bcl | Unknown peer max / USBMID power budget initializer | min may impose no useful cap; input power/effective FV calculation | Use known finite peer/budget; denominator must be positive |
| UINT_MAX / u32 force_val | No explicit UINT_MAX token in five primary files; u32 field admits 0xffffffff | Conversion to int callback implementation-defined; may become-1; unsigned DT values also need check | Validate width before cast; never rely on wrap |
| 0 enabled USB / <=25mA | Suspends input; negative USB also takes suspend branch | Writes 0x1340 bit 0, no numeric zero | Does not prove battery/peer physically off |
| 0 FCC / FV generic | FCC0 code 0; FV 0 clamps to 3.6V | Writes numeric; not guaranteed enable off | Use explicit disable permission, not FV0 |
| 0 vote value, enabled false | Abstention for MIN/MAX; SET_ANY uses enabled asboolean | May raise winner/remove final vote; enabling 0 vs abstaining differ | Preserve board ceiling and valid-owner requirement |
| JEITA FCC/FV0 | Worker uses value?true:false, so zero removes restriction | Older profile election can be restored | Zero table entry is not necessarily 0 A hardware |
| CHG_DISABLE / INPUT_SUSPEND bool | Non zero int converted boolean including negative | Disable vote / suspend command; !value inverse for charging-enabled | Validate enum/bool at policy boundary |
| missing DT -EINVAL | Optional defaults in donor; profile may read firmware | Old numeric state can becomevotedprofile | Mandatory safety config fail, neverfirmwarereadfallback |
| callback failure / retry | Vote state/result saved before callback; repeated same vote can skip callback | No rollback/ack; rerun forwards cached result, not new acquisition | Separate desired/applied/verified generation; dirty until verified |
| slave_pct kstrtoul -> int | No 0..100rangecheck; truncation implementation-defined | slave_limited*pct signed 32 multiply; pct 200 gives 4 A | Reject before cast, checked 64 bit arithmetic |
| split/JEITA arithmetic | total+delta; settled main+peer; share*pct; total-share | Negative master USB may suspend while oversizedpeersharepersists; callbacks no-opnegativeFCC | Check each operand and aggregate; atomic inhibit transaction |
| parallel FV +50000 | Addition before peer OV setter | INT_MAX+50000would overflow if forcedlargeFV forwarded | Bound voltage before addition; separateOVsemantics |
| parameter encoding | ordinarydescriptors clamp before subtract/divide; set_proc bypassesgenericclamp | Validnumerics floor encode; rawu 8 truncation if custom outof range | Board hard max lowerthandescriptor; validatecustomproc separately |
| watchdog/sample/recharge 0 | Bitfields/timers/sample codes not current zero | Canalterenable/restart without limit write | Treatastransaction-affectingmodecommands |


Source-algebra proof is conditional, not UB simulation. Sanitized counterexamples use representable values; do not execute known signed overflow to call it safe. Current Phase-A qcom voter retains the same no-vote/force/conversion/callback caching semantics. Its force_active debug node is 0444 (donor 0644), force_val remains 0644 and the setter callback is still present. Restrictive mode alone does not constitute removal of a privileged debug bypass.


Evidence scope: unchanged related Lenovo donor commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25` (4.9.122), preserved exact S001149/4.9.205 DT/config findings from Phase 02, and native Phase-A support/transport at `30570021083af89e2deb4803f2d8d7eff1ca71cd`. Related donor source is not the exact production kernel or a PMI632 silicon specification. Source receipts: [raw/source-receipt.json](raw/source-receipt.json). All line references below refer to preserved raw source. No tablet, SPMI, charger, kernel probe, deployment or production edit occurred. Thermal SAFE_STRONGER_EQUIVALENT is accepted history and was not re-investigated.
