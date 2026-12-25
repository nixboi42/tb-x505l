# Probe-06 build provenance

Module SHA256: 6d151001f3726d4e80ca1d5a291b0a7cc2e5c77bd3104d567b001d258843c853.

Git HEAD 57ea9b913b941efb86215f9997e13c8ad7172986. Identity relative to live stock: RELATED_SOURCE, not exact/proven identity.

Accepted Probe-05 source/module basis retained: module 4dcaf1372f4a61b536324534298b1691e9c3a0af03df911f4b07a0ab7bfeeb24; tracked baseline diff 831b2121f2d6a9de20ffc85ccf275929492bad3bdd65f9332a2c184baced2880. Probe-06-only eleven-file diff 5794b50fc51c69f91e17ce3c27ac1898da0c46319487303d89a63e44295bc5cf. Full tracked diff a1b15a5e99907b3ea4f09e83742513f003bc09c7ca1ad75c48a9fa7492ef0474. New header is in the eleven-file diff. Existing untracked custom PHY and tracing header preserved unchanged.

Live config SHA256 72c151f1bcb983224c604646719f313274e0b52b0be46196e5d666fe02d6e74e; normalized config with established custom 12nm PHY delta 64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803. BTF_MODULES and CFI remain enabled, MODVERSIONS disabled. Copied preserved Module.symvers d689498361153cb241ef03e56f858ab759a3c5a3f891721b02959f9ef84b8821.

Disposable build /home/user/tbx505x/session-2026-09-27/scanout-build-06; source, build, objects-probe06. No replacement of accepted Probe-05 tree. Clang/LLD22.1.8; repaired isolated pahole1.31. make -C source O=build ARCH=arm64 LLVM=-22 PAHOLE=/home/user/tbx505x/session-2026-09-27/abi-repair-01/tooling/dwarves-build/pahole LOCALVERSION= modules_prepare; module-only make M=source/drivers/gpu/drm/msm MO=objects-probe06 -j4 modules. Commands recorded exactly in session-files/probe06-stage-build.sh; successful complete output in outputs/scanout-build-06/build-03.log. No kernel Image, initramfs or DTB build/deployment.

Two initial build failures retained/documented: invalid trace-only DSI struct reference; then unexported _printk_deferred. In-place observational corrections only; no recreated diff. Final compilation/link succeeded without compiler warnings. BTF generation was skipped because local vmlinux was unavailable, matching accepted deployment state while the correct BTF_MODULES struct layout remained enabled.

Static safety audit, source equality receipts, checkpoint patch/status, build logs and actual ELF ABI validation are preserved with this build. Existing clock workaround, PHY/panel/UBWC/DT and previous useful tracing are unchanged.
