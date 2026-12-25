# Probe-04 MSM static ABI report

- SHA256: `b44b3db568d5b3df729822d0ca6cfa6fc92c6e65400138f9535b2be9db4ebec2`
- Format: ELF64 little-endian AArch64, relocatable, unstripped
- Kernel release/vermagic: `7.1.3-msm89x7 SMP preempt mod_unload aarch64` (exact; no dirty-tree `+` suffix)
- `.gnu.linkonce.this_module`: `0x500`
- Live BTF `struct module`: `0x500`
- KCFI module-init type: `0x6fbb3035`
- KCFI type-id symbols: 241
- MODVERSIONS: disabled in module and live config
- Config BTF modules: enabled; deployed module BTF sections absent because no local `vmlinux` was supplied, matching accepted Probe-03 deployment state
- Dependencies: `drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper`
- Live config SHA256: `72c151f1bcb983224c604646719f313274e0b52b0be46196e5d666fe02d6e74e`
- Normalized build config SHA256: `64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803`
- Source identity versus live stock kernel: `RELATED_SOURCE`, not exact/proven identity

Required kprobe, nofault, clock and I/O helper symbols are exported by the preserved build `Module.symvers`. Final validation result: `PROBE04_STATIC_ABI_PASS`.
