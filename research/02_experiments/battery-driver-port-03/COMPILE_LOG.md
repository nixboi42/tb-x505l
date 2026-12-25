# Compile evidence

Clang 22.1.8 / LLD 22.1.8 / pahole 1.31; AArch64; kernelrelease 7.1.3-msm89x7. Exact tool version text and binary hashes are retained in build/ and VERIFICATION.json.

| Build | Result | Compiler warnings/errors | Link/BTF |
| --- | --- | --- | --- |
| Phase-A reproduction in new worktree | PASS |0 warnings /0 errors | native modpost + BTF PASS |
| Six-file unadapted donor diagnostic | FAIL |0 warnings /4 fatal missing-header errors | NOT REACHED |
| Exact donor thermal callback/current headers | FAIL |0 warnings /2 undeclared-event errors | NOT ATTEMPTED |
| Phase-A host voter/profile regression | PASS |0 final warnings/errors | host executable, ASan/UBSan |
| Donor host logic initial APSD index | FAIL |1 -Wsign-compare diagnostic promoted to error | host only |
| Donor host logic after documented test-only index repair | PASS |0 final warnings/errors | host executable, ASan/UBSan |

Baseline logs01..04 show olddefconfig, modules_prepare, clean and four C recompiles. Config remained byte-identical. The baseline script initially looked for the external-M output .ko under O= rather than the source M= directory, and artifact copying failed after the successful build. The collection path was corrected; diagnose.py collected the already successful fresh build. This was a script path error, not a missing or reused module. Kbuild external M= emits object artifacts under M=; the separate O= directory contains generated kernel headers/config/vmlinux. These generated source-directory artifacts are ignored and git remains clean.

Donor error handling: all four concurrent errors were understood as missing vendor interfaces; they were not bypassed by wholesale vendor-header imports. The thermal callback was isolated to obtain a targeted current-header diagnostic without those unrelated fatal includes. Required thermal observer semantics had no established native mapping, so production adaptation stopped as requested. The isolated test declarations contain no implemented hardware control or linking stubs.

Full SMB5 warnings/link/symbol closure are UNVERIFIED. No install/insmod/probe, DT or initramfs build/deployment, SPMI transaction, tablet connection or display/GPU change occurred.
