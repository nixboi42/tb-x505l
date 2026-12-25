# Clean production build validation

Result: **PASS**

- Source base: `57ea9b913b941efb86215f9997e13c8ad7172986`
- Clean commit: `5df0eb7858c4afbffad0c00b0735eb75c42ea22b`
- Clean tree: `27ecaa447ad0c63f767b4fe8d53be9663b4a5667`
- Kernel release: `7.1.3-msm89x7`
- Toolchain: LLVM/Clang 22.1.8; pahole 1.31
- Build log SHA256: `e2fa7b76bfc26f89b236599e8a90e1cd9b3f72a3f491352baa2965860249f09d`
- ABI receipt SHA256: `f90c110204a1f871fd7207cf82c0ab74b053ec7b79a34ee6662b3421f33f0f6e`

| Artifact | SHA256 | ABI result |
|---|---|---|
| `sdm429-lenovo-tbx505x.dtb` | `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d` | byte-identical to reviewed DTB |
| `ubwc_config.ko` | `25b2e8dc3de6b4745f44ead0373807d36b774a817426cee3cb1c6555e810f60c` | AArch64, 0x500, matching vermagic, no MODVERSIONS |
| `panel-inx-ili9881c-800p.ko` | `ee1dbdc2e88243afc637e152707b4cb4ed00dae50b12b9f78b46c72928023e8e` | AArch64, 0x500, KCFI init `0x6fbb3035`, no MODVERSIONS |
| `msm.ko` | `03e6215e182195bf99d67ed5c34471b08796f45c1a9423e875bb058d09c8473a` | AArch64, 0x500, KCFI init `0x6fbb3035`, 241 type IDs, no MODVERSIONS |

All modules have vermagic `7.1.3-msm89x7 SMP preempt mod_unload aarch64`.
The source and binary residue scans found no Probe-04--12 trace strings,
temporary readers, timers, kprobes, buffers, or framebuffer sampling.

The first ABI-check invocation incorrectly required every simple module to
have KCFI type-ID symbols and an init entry. Comparison with the successfully
loaded Probe-12 modules showed that the panel legitimately has zero type-ID
symbols and UBWC has no init entry. The checker was corrected without changing
any build artifact, then the complete ABI gate passed.
