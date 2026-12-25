# Reference ↔ fresh Clang 22 module comparison

Fresh modules came from the completed clean output. Audit copies in `/work/builds/tbx505x/module-audit-01/compare` had `.BTF`, `.BTF.ext`, `.BTF.base` removed with `llvm-objcopy` to align with preserved no-BTF references; raw reproduction modules were not modified. An `llvm-objcopy --dump-section` inspection unexpectedly touched the three reference mtimes; bytes stayed identical and mtimes were restored. Their ctimes changed; see `FINAL_VALIDATION.md`. Raw and copied SHA values are in build output / comparison log. Whole-file hashes and build IDs differ (historical `/home/parallels/...` versus current `/work/...` debug paths), as expected.

| Module | Allocated PROGBITS sections equal byte-for-byte, excluding Build ID | Non-debug relocation sections equal | Full `nm -P` equal | Undefined symbols equal | `.modinfo` equal | Important disassembly |
|---|---:|---:|---|---|---|---|
| MSM | 29/29 | 20/20, 27,439 entries | Yes | Yes, 668 | Yes | `dsi_host_irq`, `dsi_host_transfer`, 12 nm VCO set/prepare identical |
| Panel | 14/14 | 9/9, 723 entries | Yes | Yes, 25 | Yes | prepare/unprepare identical |
| UBWC | 12/12 | 4/4, 70 entries | Yes | Yes, 2 | Yes | `qcom_ubwc_config_get_data` identical |

`evidence/repro-structural.json` contains section and symbol detail; `evidence/compare_relocs.py` verified non-debug relocation rows; `evidence/disasm-comparison.txt` records per-function `llvm-objdump` comparisons. Section inventories are equal after BTF removal. Full `readelf -Wr` differs only in debug relocation sections: debug strings/paths shift offsets. Whole-file Build IDs differ, but code-bearing, runtime allocated data, KCFI-bearing text/symbols, module metadata and non-debug relocations are identical. For all three modules the supported classification is **DEBUG_PATH_ONLY / BUILD_METADATA_ONLY**, with executable **CODEGEN_EQUIVALENT** at a stronger byte-for-byte runtime-section level. No semantic code difference was found in this reproduction. This substantially raises source↔binary provenance to HIGH, while leaving hardware register validity and execution state unproven.
