# Probe-09 actual ELF ABI

PROBE09_STATIC_ABI_PASS. MSM SHA256 `ab0dc96aee2c9b9c722a0fec1d24d03d0e9112a64577d0996b9a8121816a8b29`. ELF64LE AArch64; `.gnu.linkonce.this_module=0x500`; vermagic `7.1.3-msm89x7 SMP preempt mod_unload aarch64`; KCFI module-init prefix/type0x6fbb3035, init_module at.init.text+4,241type IDs; MODVERSIONS disabled/no __versions. Deployment .BTF/.BTF.ext absent matching accepted parent; CONFIG_DEBUG_INFO_BTF_MODULES=y retained for live module layout.

Normalized accepted custom12nm config SHA256 `64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803`; directly captured live config `72c151f1bcb983224c604646719f313274e0b52b0be46196e5d666fe02d6e74e`. No historical0x4c0 config used. Source identity RELATED_SOURCE, not exact/proven live stock source.

Actual dependencies: drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper. Repeat actual ELF/live-config checks immediately before insertion; this static report is not a substitute for tablet validation.
