# Cleanup regression control checkpoint

## FINAL STOP — supersedes historical next-step text below

Exact frozen Probe-12 control completed: CLEANUP_REGRESSION_CONFIRMED. Fresh boot<UUID>; support/UBWC/panel/MSM rc0; exactly one reboot and one MSM attempt. User confirms fully functional display/brightness/backlight-off control. Initial brightness lower. Correct PHY readback and PLL/RCG state; no sampled/logged FIFO overflow or MDP underrun; known HS-timeout sampled and left non-blocking. Full reports/trace/exact-source comparison off-tablet. Logger stopped locally only; modules/tablet left untouched. No further hardware operation, patch/build, delay addition, reload, reboot, Goodix or GPU work in this task. Recommended single-boundary reduction control is NOT implemented/authorized by this checkpoint. Bundle receipt will live outside this report to avoid hash recursion.

## Historical pre-control checkpoint (completed)

Pre-control static stages complete. Current clean boot<UUID> preserved read-only at2026-10-05T16:33:33+03:00 in current-clean-failure-full-state-02.txt, SHA2562a5dc718504f0e3139f8f762e7a800b08f0a0c3cabd3d48cd2e1d3fd68380748. Prior two-boot bundle reverified SHA256766ee963bc669d0187753e816c9eb5a82d586ce645ac7786bed9350daaeb7a30.

Complete full frozen source vs base scan and exact preserved clean tree verification completed; semantic removal inventory and timing/stock delay reports written. Local exact frozen package/ELF gate PASS, plus tablet's existing exact frozen package manifest/tools/live ABI gate PASS in pre-reboot-artifact-gate.txt. Existing frozen tablet directory will be reused only after repeating checks on a fresh baseline; its package/tools are not modified. Separate controller state directory /root/tbx505x-cleanup-regression-control-01; no historical result overwrite.

No new DSI getter/setter, blanking, module unload, source edit or build performed. WSL unavailable; disposable Windows SSH client enforces the previously saved ECDSA fingerprint before password authentication. Initial PuTTY attempt rejected its default Ed25519 selection before any credentials/remote command; empty failed capture retained as transport evidence.

Next authorized step: exactly one clean reboot, fresh baseline/package/ABI PASS, off-tablet logging verified, ordinary dependencies then exact frozen UBWC/panel/MSM. Exactly one MSM attempt, no injected brightness operation/getter. Notify user at insertion. After control preserve/analyze/report, then stop: no retry/reboot/unload/build/fix/GPU work.
