# Probe-06 actual ELF ABI report

PROBE06_STATIC_ABI_PASS, from parsing the built file (abi-validation.txt).

- SHA256 6d151001f3726d4e80ca1d5a291b0a7cc2e5c77bd3104d567b001d258843c853
- ELF64 little-endian AArch64
- .gnu.linkonce.this_module = 0x500; previously captured live BTF struct module = 0x500
- Exact vermagic: 7.1.3-msm89x7 SMP preempt mod_unload aarch64
- KCFI module-init type 0x6fbb3035; init_module offset4 after type word; 241 KCFI type-id symbols
- MODVERSIONS disabled; no __versions section
- CFI and CONFIG_DEBUG_INFO_BTF_MODULES enabled in build configuration
- Deployed .BTF/.BTF.ext absent, accepted deployment state because no local vmlinux was supplied
- Dependencies drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper
- Normalized live-compatible build config SHA256 64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803
- Source identity versus live stock remains RELATED_SOURCE

Deployed ELF, package checksums and live configuration must be verified again before insertion. Header/layout compatibility is not proof of exact stock source identity.
