# Required and verified ABI gates

The package is created only after abi-validation.txt reports PROBE12_STATIC_ABI_PASS. Required ELF64 little-endian AArch64; this_module 0x500; vermagic 7.1.3-msm89x7 SMP preempt mod_unload aarch64; KCFI module-init type 0x6fbb3035 with init_module at .init.text+4; MODVERSIONS disabled and no __versions. Deployment .BTF/.BTF.ext absent, matching accepted module deployment state; build CONFIG_DEBUG_INFO_BTF_MODULES remains enabled so struct module layout stays 0x500.

Tablet semantic preflight independently repeats exact file SHA256, ABI, kernel identity and live config checks before insertion. No return to the retired 0x4c0 ABI build.
