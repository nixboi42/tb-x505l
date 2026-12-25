# Exact reference artifacts

All bytes were inspected on the Debian VM; pre/post hashes are in `evidence/reference-sha256-before.txt` and the final check. An audit tool transiently changed the three module mtimes; they were restored, and ctimes changed. See `FINAL_VALIDATION.md`. Reference path prefix: `/work/tbx505x/artifacts/test-bundles/tbx505x-test-bundles/display-cold-01/`. The three modules are ELF64 little-endian AArch64 relocatable objects; all report `7.1.3-msm89x7 SMP preempt mod_unload aarch64`, Clang 22.1.8 in `.comment`, and no `.BTF`, `.BTF.ext` or `.BTF.base`. The reviewed DTB is 52,527 bytes. Full `file`, ELF header/section/symbol/relocation/nm/strings inspections are preserved under `evidence/*-elf.txt`; `/sbin/modinfo` results are in `evidence/module-identity.txt` (the initial PATH omitted `/sbin`, then the executable was found).

| Artifact | SHA256 | Build ID / srcversion | Key linkage |
|---|---|---|---|
| `final-clang22-nobtf/msm.ko` | `af8baf374627c388484ced7e52833580d8861edb2d08c6bfc44586e9e556b4b6` | Build ID `43123bf2c15504646590a40166999cbf6bb61c44`; srcversion `A1FE47AC1A347CBC9358E9D` | Depends on `drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper`; 241 KCFI typeid symbols; contains MDP5, DSI and custom 12 nm PHY symbols/strings. |
| `final-clang22-nobtf/panel-inx-ili9881c-800p.ko` | `785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6` | `81d29444f52f5b5388c78a0a0ce004f8021cc536`; `611B9A11AFDA2FDFFA23F8F` | OF alias `inx,ili9881c-800p`; 25 KCFI typeid symbols; source path points to historical `msm89x7-display-clang22-src`. |
| `final-clang22-nobtf/ubwc_config.ko` | `397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953` | `55dd0b598083b94d8242b0bdb50a62cf72dda4f5`; `E2ECFB0A5BC2B74868B8C6A` | Exports `qcom_ubwc_config_get_data`; no OF module alias or init function. |
| `artifacts/dtb/sdm429-lenovo-tbx505x.dtb` | `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d` | n/a | `qcom,sdm429`, MDP5, DSI0, 12 nm PHY, INX panel. |

`readelf -r`, `nm -u` and disassembly establish that module metadata alone is insufficient to certify executable behavior. The preserved failed full Image `c62ef...` was excluded from this semantic audit except as historical context; it was never built or deployed here.
