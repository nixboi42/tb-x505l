# Probe-07 build provenance

Accepted parent Probe-06 MSM6d151001f3726d4e80ca1d5a291b0a7cc2e5c77bd3104d567b001d258843c853, source HEAD57ea9b913b941efb86215f9997e13c8ad7172986, full tracked patcha1b15a5e99907b3ea4f09e83742513f003bc09c7ca1ad75c48a9fa7492ef0474. Accepted Probe-06 tree/artifacts were never edited.

Separate `/home/user/tbx505x/session-2026-09-27/dsi-video-build-07/{source,build,objects-probe07}`. Clone same committed basis, apply saved accepted tracked patch, preserve custom12nm PHY/Probe04 trace/Probe06 header, then apply six-file TRACE_ONLY addition. Final addition patch SHA25616347a1e9f859326997f4ed884f7c6503f15c1ebdabee5df2255eeeb3d1126ff. Exact source file hashes are in instrumented-source.sha256.

Direct live config SHA25672c151f1bcb983224c604646719f313274e0b52b0be46196e5d666fe02d6e74e, established minimal custom12nm config delta preserved: normalized .config64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803. BTF_MODULES/CFI enabled, MODVERSIONS disabled. Preserved Module.symvers and module-only build basis copied, not a historical config substitution.

Clang/LLD22.1.8, isolated repaired pahole1.31. Exact commands: session-files/probe07-bootstrap.sh, probe07-stage-source.sh and probe07-build.sh. modules_prepare then `make -C source O=build ARCH=arm64 LLVM=-22 PAHOLE=.../abi-repair-01/tooling/dwarves-build/pahole LOCALVERSION= M=.../source/drivers/gpu/drm/msm MO=.../objects-probe07 -j4 modules`. No Image/initramfs/DTB build or installation.

build-01.log retains one trace-only compilation failure: trace helper referred to a conversion helper before its definition. Replaced with equivalent container_of in the new helper; original code unchanged. Final lane-control/underrun observational reads were included before build02. build-02.log shows successful compilation/link, no compiler warnings. BTF generation skipped without local vmlinux, matching accepted deployment state while correct BTF_MODULES struct layout remains enabled.

Final MSM SHA256**d0e8a53e4c7523b8f4c69ebe798c521ab78657efd2ca70c2912d3658eae2a5cd**. Exact ELF/vermagic/KCFI/this_module checks must pass separately and again on tablet. Source identity remains RELATED_SOURCE.
