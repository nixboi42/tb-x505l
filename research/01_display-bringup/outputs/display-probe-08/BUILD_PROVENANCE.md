# Probe-08 exact build provenance

Accepted parent Probe-07 MSM`d0e8a53e4c7523b8f4c69ebe798c521ab78657efd2ca70c2912d3658eae2a5cd`; source HEAD57ea9b913b941efb86215f9997e13c8ad7172986; parent tracked diff0a9de03c10af172f43f7a73dbb3fa132032214404fbd35dbae086a7a1d45ad3c. Parent source/module/evidence verified before creating the new disposable tree; Probe-07 remains untouched.

Separate `/home/user/tbx505x/session-2026-09-27/dsi-video-build-08/{source,build,objects-probe08}`. Clone same committed basis, apply exact parent tracked patch, copy accepted untracked customPHY/Probe04/06/07 headers, copy accepted prepared build/config basis. Three-file TRACE_ONLY addition patch SHA256`a6a676996ac6c2bdefe8979f5e26c55e06958a445a7351856c1b1e6062f16e81`; source file identities in instrumented-source.sha256. No old build/module/package/result modified.

Live config SHA25672c151f1bcb983224c604646719f313274e0b52b0be46196e5d666fe02d6e74e, normalized custom12nm .config64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803. CFI/BTF_MODULES enabled and MODVERSIONS disabled, unchanged from accepted parent.

Clang/LLD22.1.8 and repaired pahole1.31 at the existing abi-repair-01/tooling/dwarves-build/pahole path. Exact commands are in session-files/probe08-bootstrap.sh, probe08-stage-source.sh, probe08-build.sh: modules_prepare then `make -C source O=build ARCH=arm64 LLVM=-22 PAHOLE=<repaired-pahole> LOCALVERSION= M=<source>/drivers/gpu/drm/msm MO=<objects-probe08> -j4 modules`. Module-only build01 succeeded without compiler warnings/errors; BTF generation skipped for missing local vmlinux, matching accepted deployment state. No Image/kernel/initramfs/DTB build/install.

Actual built MSM SHA256`8ed1e924b6816899facae9e434ba66277801716314ab277776bb7df8f491cf17`. ABI report validates actual module independently. Source identity RELATED_SOURCE. Diagnostic scheduling overhead and unavailable packetizer/electrical-state fields are explicitly documented; no behavioral workaround introduced to manufacture observability.
