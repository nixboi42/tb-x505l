# Technical chronology

Dates below are commit timestamps or preserved file modification times unless explicitly marked as a hardware event. A file timestamp does not by itself prove deployment or causal order.

| Date/time (VM timezone where shown) | Event and evidence |
|---|---|
| 2026-07-25 | Earlier generated panel-driver history appears in commit `15c904f9ffe013d23bbd71d3d2113b4e8ef12687`; current source is later and dirty. |
| 2026-09-14 00:20–00:42 +03 | Git commits `97c7f887...` GPU enablement, `5c4b367b...` panel addition, `57ea9b913...` TB-X505X display DTS. All current active worktrees share latter HEAD. |
| 2026-09-19 21:32 UTC | `artifacts/test-bundles/.../BUILD_RECORD.txt` records GCC cold-display build, release `7.1.3-msm89x7+`; not the Clang 22 reference modules. |
| 2026-09-20 00:23 +03 | Reviewed DTB's preserved mtime; hash `4eeb4cce...`. |
| 2026-09-20 18:50 +03 | Three final Clang 22 no-BTF module files' preserved mtimes; BUILD_INFO gives historical build provenance. |
| 2026-09-20 ~19:07 (reported probe clock) | Historical native probe analysis reports DPU/IOMMU/PLL progression, RCG warning, DSI DMA `-110`, panel failure; raw tablet journal not found in VM audit. |
| 2026-09-20 19:27 +03 | Two display analysis reports' preserved mtimes. Their first-command/root-cause interpretations conflict with later handoff and current panel source. |
| 2026-09-20 20:44–20:50 +03 | Failed-hash Image copies' preserved mtimes under `known-good/.../symbols` and `instrumented-clock-probe-01`; same SHA `c62ef2a9...`. A later failed boot is HANDOFF_FACT, not dated by these mtimes. |
| 2026-09-21/22 | PMOS chroot installation/cache files and current boot files have preserved mtimes; fresh tablet installation is HANDOFF_FACT. |
| 2026-09-26 | This Debian VM documentation audit; no tablet operations. |

The recovery-report documents describe an earlier Mac archive and migration. Treat their dates/paths as archive history; the present VM worktrees and hashes are the current authority. See [CONFLICTS](CONFLICTS.md).
