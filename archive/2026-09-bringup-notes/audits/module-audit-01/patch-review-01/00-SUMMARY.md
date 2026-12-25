# TB-X505X focused DSI patch review

Scope: the completed `/work/tbx505x/analysis/module-audit-01` is the evidence base. This pass reviewed the two HIGH findings and produced three unapplied patches. No tablet, source worktree, reference artifact, prepared package, or kernel Image was changed.

## Decisions

1. **Existing VCCA patch: YES, correct as written.** It adds required `vcca` to the existing devm bulk-acquisition and generic PHY enable/disable path. No replacement was needed; patch 0001 is an identical copy in this directory. The host's PHY reset precedes generic regulator enable in the existing manager; the patch does not change that established ordering.
2. **Regulator lifecycle:** acquire at PHY probe; enable once on bridge PHY enable before analog programming and PLL rate/prepare; keep voted through all panel transfers; disable after host/link clocks are off. Generic unwind balances PM and regulator on failure. See `PHY_POWER_LIFECYCLE.md`.
3. **DSI error handling:** patch 0002 checks transfer runtime resume, link rate and link enable; on failure it aborts before DSI register changes and balances the acquired host PM reference. It also checks initial host power-on runtime resume, unwinds SFPB/regulator/PM, and releases the 6G OPP vote when clock setup fails before clocks become active. This does not change packet bytes or the 200 ms wait.
4. **RCG `-EBUSY`:** abort and report it. The RCG update bit failed to clear in the local 500 us poll; cached CCF rates cannot prove hardware applied the new rate. No blind retry or assumed success.
5. **First hardware test:** use VCCA and error handling together, with temporary patch 0003 tracing. Testing with the known unvoted rail would make the result less safe and less interpretable.
6. **Trace:** packet ordinal/type/first 4 bytes, first-three and timeout DSI snapshots, clock/PM results and rates, IRQ raw bit/mask with monotonic timestamps, VCCA enable/status/voltage, and PHY PLL lock/status. GCC RCG CMD/CFG must be captured through a validated read-only mechanism if available; module code does not map GCC registers.
7. **Next build:** module-only `msm.ko` against the working `7.1.3-msm89x7` Image is plausible because all three patches touch only MSM module objects and no exported ABI or DTB. Verify modversions and dependencies against the tablet before deployment. Do not use the failed instrumented Image.
8. **Old probe package:** Stage B is obsolete for a patched trial. Its `msm.ko` and hardcoded hash are the old reference. Rebuild a new package and revalidate its manifest/scripts; Stage A DTB and procedure can remain byte-identical if its gates still pass. No current package file was edited.
9. **Leading hypotheses:** ignored clock failure is MODERATE, DMA/IRQ lifecycle MODERATE, unstable/unvoted PHY rail or lane state MODERATE for relevance to the historical timeout. These are not causal probabilities. A clean first-three-packet trace can distinguish them.
10. **Panel:** no change justified. All 209 init packets match stock type and payload; `01 00` is a stock vendor-page write.

`BUILD_VALIDATION.md` records successful Clang 22 compilation of production and temporary traced `msm.ko`. Compilation proves syntax/link compatibility with the copied build context, not runtime correctness. `FINAL_VALIDATION.md` records the remote mutation check.
