# Hardware-free static tests

**42, 065 assertions PASS under ASan/UBSan:**21, 306 reproduced Phase-A assertions and 20, 759 donor-logic/election assertions. Neither suite accesses hardware. No sanitizer diagnostics were reported.

Phase-A tests compile the actual new-worktree voter.c and battery-data.c with test-only host facsimiles. They revalidate replacement/disable/MIN/MAX/SET_ANY and callback ordering, concurrency/allocator failures, both exact supplier profile sets, 16 LUTs each,~56kOhm ATL/~21kOhm Sunwoda and no-match handling. Original authoritative profile analysis was reused.

SMB5 tests extract six named donor functions with source line and SHA receipts: get/set_charge_param, get/set_aicl_cont_threshold, get_apsd_result and set_prop_system_temp_level. The actual Phase-A voter.c is included; register/GPIO/provider reads and writes are memory-only controlled fixtures. Production code contains no fake API implementations. One APSD array induction variable is explicitly changed to size_t only in the host excerpt, with original failing signedness log preserved; the other five bodies are unchanged.

| Required topic | Actual coverage | Limit |
| --- | --- | --- |
| Parameter conversion | FCC/FV range clamp, rounding, decode; two-range AICL conversion; read/write error propagation | donor hardware ranges3A/4.8V; no board safety claim |
| Votable interaction | real MIN and SET_ANY with thermal/board/profile/request votes | no unported master hardware callback execution |
| Current clamping | requests0..3.5A bounded by explicit2A MIN HW vote; donor parameter clamps characterized | driver init-order/direct-write gap remains |
| Voltage clamping | requests3.6..5V bounded by explicit4.4V MIN HW vote; donor range characterized | no ported writer-path proof |
| Thermal lookup | level0, 1..5, 6 disable, negative/high/zero-table invalid; screen-off reserved suppression; call-active apply | absent native display observer intentionally unresolved |
| Charger type | APSD unknown/read-failure, seven basic/QC results, QC override, POGO/THUB precedence | no native role/board/provider mapping or electrical test |
| Property translation | NOT IMPLEMENTED / NOT TESTED | do not claim a nonexistent adapter passed |

Compiler diagnostic tests independently confirm missing vendor headers and the exact thermal event mismatch. They are expected failures, not successful module tests. Host pure-policy results do not complete SMB5 compiler/link/BTF closure or authorize a probe.
