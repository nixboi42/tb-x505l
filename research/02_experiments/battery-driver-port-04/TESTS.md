# Offline verification

Final result: PASS 7,424,054 assertions under Clang22.1.8 AddressSanitizer and UndefinedBehaviorSanitizer. Memory-only mocked I/O. No tablet, kernel probe, module loading or real regmap access. Final host compile uses -Wall -Wextra -Werror -Wshadow -Wformat=2 -Wstrict-prototypes, with zero warnings. Proposed model additionally passes -Wconversion syntax/type check with zero warnings.

Artifacts: tests/tests.c; tests/design-model.h; tests/donor-excerpts.h; tests/extraction-receipt.json; tests/compile.log; tests/run.log; tests/model-strict-compile.log; tests/toolchain.txt; tests/results.json; tests/static-source-checks.json. Reproduce with scripts/run_tests.py and scripts/static_checks.py inside local Debian WSL (compiler path /usr/lib/llvm-22/bin/clang). Test executable is created in /tmp, not deployed or registered as a kernel driver. Source/config checks independently verify event/order, fallback, bypass, target ordering, exact stock caps and separate supplier evidence.

Five exact donor bodies are extracted without edits: smblib_set_charge_param, smblib_set_prop_system_temp_level, thermal_fb_notifier_resume_work, thermal_notifier_callback, fb_blank. Extracted-body SHA receipts preserve line locations and source identity. Transport/work/vote/register mocks establish logical behavior, not physical timing or actual Linux workqueue concurrency.

| Test | Result / scope |
|---|---|
| early -> driver -> late; driver failure -> revert | actual fb_blank excerpt ordering PASS; SMB5 ignores revert |
| active/inactive all levels0..6 | exact donor restoration/relaxation and stronger fresh-request policy PASS |
| repeated events, coalesced work, call-state changes | actual extracted donor actions characterized; no automatic restoration solely from call toggle |
| all262,144 six-step sequences from8 operations | requests0/2/5/6, early active, late inactive, worker drain, call toggle; retained policy FCC<=donor permission at every serialized action PASS |
| unregister/removal | detached mock observer receives no events; proposed removed policy remains inhibited and rejects requests/writes; actual kernel lifetime synchronization NOT tested |
| missing node properties/profile/batt-id/thermal source/JEITA/topology | proposed validator rejects and inhibits PASS |
| malformed/negative/zero/overflow-sized limits/table | proposed validator rejects PASS; host object fixtures, not an OF parser integration |
| donor3 A fallback | exact donor parameter setter emits USB raw60; known unsafe capability CONFIRMED; bounded model maps3 A/INT_MAX to2 A |
| valid2 A and4.4 V/lower valid ceilings | exactly allowed/retained with downward quantization PASS |
| each mitigation level |0 base2 A;1..5=1.5/1/.8/.5/.2 A;6 disable; never index table[6] PASS |
| positive recovery/stale zero | latch retains stronger level until fresh validzero; stale/invalid input inhibits PASS |
| raw scalar/mask/batch | every byte0..255; all old bytes with16 mask values; overlapping spans for three numeric registers; range wrap/empty/invalidwidth rejection PASS |
| handover failures | all64 acknowledgement combinations; only all-ready combination arms; any modeled failure inhibits PASS |

Additional stricter conversion diagnostic: tests/compile-extra-conversion-check.log records the byte-exact donor's int->u8 encoding assignment warning under -Wconversion -Werror. It was not edited or hidden with warning suppressions. Final donor characterization uses standard unsuppressed warning flags above; the new model independently passes -Wconversion. This is not a zero-warning kernel build claim. Initial invocation also found no clang on WSL PATH; the existing explicit Clang22 path was then used.

Limits: numeric/raw guard tests do not model autonomous modes, actual hardware acknowledgement/order, other parent-regmap users, secondary chargers, supplier analog behavior, ABI delivery, or asynchronous C data races. There is no integrated SMB5 module to compile or test. The model's passing invariant must not be used to mark the existing source SAFELY_BOUNDED. Prior evidence/source integrity is reported separately in VERIFICATION.json.
