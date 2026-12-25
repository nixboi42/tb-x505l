# Probe-10 actual ELF ABI

PROBE10_STATIC_ABI_PASS. Actual MSM SHA256 af9ab17a5b926031b51de637747c9b7b559c729cfda0fb28b0cb747bbe4832a7. ELF64 little-endian AArch64; this_module section 0x500; vermagic 7.1.3-msm89x7 SMP preempt mod_unload aarch64; KCFI init prefix/type0x6fbb3035, init_module offset4,241type IDs. No __versions; MODVERSIONS disabled. Module .BTF/.BTF.ext absent, accepted deployment state; CONFIG_DEBUG_INFO_BTF_MODULES=y retained, no 0x4c0 layout regression.

Accepted build config SHA64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803 unchanged; captured live config72c151f1bcb983224c604646719f313274e0b52b0be46196e5d666fe02d6e74e. Dependencies drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper. Module-only build passed; BTF generation skipped because vmlinux absent. Source identity RELATED_SOURCE, not exact stock identity. Repeat actual deployed hash/ELF/live-config checks before insertion.
