# Compile evidence and iteration record

Final result: **PASS**, final clean build `build/03-compile-5.log`; four C objects compiled with W=1, native modpost, module glue, link and BTF generation. Final compiler/build warnings: **0**. Actual target `7.1.3-msm89x7`, AArch64. Clang 22.1.8 and LLD 22.1.8; real pahole v1.31. Compiler/pahole binary hashes and exact version text are preserved. No production C API/type error was encountered, and no warning was suppressed with a cast.

Iteration 1: common C and modpost passed, but automatic pahole 1.20 detection removed accepted BTF config. Preserve this preliminary evidence as initial-* and compile-1.log; it is not the final accepted-config result.

Iteration 2: selected existing pahole 1.31; accepted config now differs by only the new common symbol. All C and modpost passed; BTF packaging failed because the frozen full vmlinux contained DWARF but lacked .BTF. No source edit used to hide the failure.

Prepared an isolated copy of that vmlinux and generated BTF from its real DWARF with flags from target scripts/Makefile.btf (receipt and command in build/btf-base-receipt.json / 04-btf-base.log). The preserved original vmlinux hash is unchanged.

Iteration 3: module/BTF packaging passed. Metadata review found the default dirty checkout '+' release suffix. Set native make LOCALVERSION= explicitly. Iteration 4: clean object rebuild/modpost/link/BTF passed with exact final vermagic. Final review retained the original donor force_active diagnostic file mode 0444. Iteration 5: clean rebuild, modpost/link/BTF and the host suite all passed on those final bytes. Config remained an exact one-symbol delta. No old .ko was loaded or reused as the final artifact.

Host-only issues and their exact failed logs are retained under tests/: glibc errno include interception, kfree const signature, and incorrect assumption about stock charging temperature legends. All were corrected in the harness; production election/parser code was not changed to satisfy mistaken expectations. Auxiliary script corrections used target Makefile.btf rather than a nonexistent older pahole helper and the actual drivers/base/power/wakeup.c path for provenance.

| Identity | SHA256 |
| --- | --- |
| accepted_baseline_archive_sha256 | fa49998b85102268308c1502b6003e2ccd9e1a296e28bb47459b4cef5fc04f1b |
| source_manifest_sha256 | 18c4dac15328d89a6669e2b3793d2fcab16761a5f179782d384fd4c31e910f84 |
| patch_sha256 | 3a15c5d367a6410a15af3a26d944dd6efa6081d95bacb784461cd93aa70adad5 |
| module_sha256 | 433ac6bf074a2198d95c0a455b3c88fde04552aae057243f2e4a85ec9bd014ed |
| config_sha256 | 6b152c1a807e81cdf57248f3eaa180ec618021177dac47eb12297b945c7c2f36 |
| kernel_symvers_sha256 | d689498361153cb241ef03e56f858ab759a3c5a3f891721b02959f9ef84b8821 |
| compiler_sha256 | 0abbeac87be0485cf94f93e3ab6b5849fc664768c6e313384a4342a3a3b14681 |
| pahole_sha256 | 9d603da8b23021dc3c425444a5b9385347572c77d5b8ca1db45c8362f126b661 |


Full final logs: olddefconfig, modules_prepare, clean-5, compile-5, host compile/run. `build/elf.txt`, modinfo.txt, undefined-symbols.txt, generated mod.c/.cmd/Module.symvers and source snapshots identify the actual artifact. One Phase-A patch is preserved. No install, insmod, reboot, DTB/initramfs generation, raw SPMI transfer or tablet command was executed.
