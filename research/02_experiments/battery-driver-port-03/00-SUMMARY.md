# TB-X505X Phase B — safety stop

**SAFETY_SEMANTICS_BLOCKED**

Phase B began in a new clean worktree based on the hash-verified completed Phase-A patch. The common AArch64 module rebuilt for 7.1.3-msm89x7 with Clang 22.1.8, identical config, 0 warnings, modpost and BTF PASS. The existing Phase-A checkout and all authoritative prior evidence were preserved.

Required donor thermal blank/unblank events affect FCC/charge-disable votes but are absent in 7.1.3. An isolated exact-callback/current-header compiler diagnostic confirms two missing event constants; no equivalent named observer was found. CONFIG_FB_NOTIFY=y supplies registration but does not restore those events. Mapping numeric constants, no-op registration, fixed screen state or deleting the policy would not preserve required stock thermal semantics. Your explicit stop rule therefore stopped production porting. No new kernel source/DT/config integration was applied.

Further safety finding: donor subtype config runs before DT parsing, so its initial USB hard ceiling takes the 3A fallback even though validated stock DT specifies2A. Generic parameter ranges also permit3A FCC and 4.8V FV. These are identified repair prerequisites, not approved defaults.

| Requested result | Actual result |
| --- | --- |
| SMB5 production files ported | 0; six C + six headers preserved byte-exact as diagnostic inputs |
| Compiler-verified SMB5 closure | not established; four fatal missing-header errors before link |
| Charger-master | required battery.c; interface/ownership/removal audit recorded; unported |
| Private property adaptations | 0;59 existing missing properties reclassified against this closure;0 global additions/aliases/core edits |
| USB/APSD | donor pure policy tested; native board/role/provider mapping unresolved; stock HVDCP-disable retained as evidence |
| Pogo | PRESENT in exact stock configuration; no fabricated implementation |
| Thermal/JEITA | required thermal observer BLOCKED; both supplier data sets retained; donor readiness/lifetime gaps documented |
| Safety provenance | exact stock DT/profile 4.4V/2A FCC/2A USB and six thermal cells; defaults/firmware unknowns labeled |
| Tests |42, 065 ASan/UBSan assertions PASS; property translator does not exist and is untested |
| Warnings/errors | baseline 0/0; donor diagnostic 0/4; thermal diagnostic 0/2; host final0/0 after one recorded test-only index fix |
| SMB5 unresolved symbols | unknown; link/modpost not reached; no fake provider |
| Patches |0 Phase B;1 existing Phase-A patch preserved separately |
| SMB5 module SHA256 | unavailable: no SMB5 module built |
| Worktree | /home/user/tbx505x/worktrees/battery-phase-b-smb5-src |
| First hardware design | normal probe writes hardware; separate audited observer first; no read-only probe claim |

All 18 requested reports, source/donor manifests, accepted config, tool versions, hashes, raw diagnostics and host tests are preserved. No tablet connection, deployment, load, probe, register transfer, reboot, charging/current/voltage action or display/GPU modification occurred.

**One recommended next action:** resolve a device-scoped thermal event contract that preserves stock early-unblank/powerdown and call-state vote behavior, without display/GPU changes; then resume the isolated compile-only port with the mandatory board-limit ordering correction.
