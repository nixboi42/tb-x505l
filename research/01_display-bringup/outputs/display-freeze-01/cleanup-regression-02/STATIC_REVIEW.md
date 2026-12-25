# Post-PHY subtraction static gate: PASS

The full frozen-source comparison verified 93,829 regular files and 100 symlink targets. Exactly one regular file differs: `drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c`; the patch deletes only two `dev_info` statements (10 lines), including six read-only MMIO argument reads. All other source file bytes, modes and symlink targets match the independent frozen Probe-12 archive. The archive hash is recorded in both source receipts.

Semantic review: the analog-on and stock-timing-pre-video readback/logging statements are removed after the existing `wmb()` and before the existing return. All PHY writes, waits and ordering remain unchanged. VCCA, stock PHY timing, OPP workaround, PM/error paths, panel sequence/waits, clocks, DSI flags and all other Probe-12 instrumentation remain intact. No timestamp or explicit barrier is removed. MMIO reads may carry ordering and logging may add latency; distinguishing those effects is intentionally deferred. Execution-time reduction is not measurable from existing brackets.

The exact replacement was checked programmatically, as was equality of the PHY write/barrier/wait operation sequence. `git apply --check` against the frozen source and `git diff --check` passed. Frozen build configuration SHA256: `64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803`.

Build uses a separate copy, LLVM/Clang 22.1.8 and pahole 1.31, module-only. No accepted clean-production or frozen source is modified. Hardware remains prohibited until build, ABI and package gates pass.
