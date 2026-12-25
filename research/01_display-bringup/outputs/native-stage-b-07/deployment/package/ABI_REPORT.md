# Probe-08 actual ELF ABI result

PROBE08_STATIC_ABI_PASS. Actual MSM SHA256`8ed1e924b6816899facae9e434ba66277801716314ab277776bb7df8f491cf17`. ELF64LE AArch64; `.gnu.linkonce.this_module=0x500`; vermagic `7.1.3-msm89x7 SMP preempt mod_unload aarch64`; KCFI init prefix0x6fbb3035/init_module at.init.text+4,241type IDs; MODVERSIONS disabled/no __versions. Deployment .BTF/.BTF.ext absent as accepted, while build CONFIG_DEBUG_INFO_BTF_MODULES=y retains the live0x500 layout. Actual normalized config SHA256`64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803`.

Dependencies `drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper`. Directly captured live config and established minimal custom12nm delta preserved. No historical0x4c0 build/config used. Source correspondence remains RELATED_SOURCE, not exact/proven live kernel source. Repeat exact module/config/ELF checks on tablet immediately before the one insertion; static ABI does not imply hardware success.
