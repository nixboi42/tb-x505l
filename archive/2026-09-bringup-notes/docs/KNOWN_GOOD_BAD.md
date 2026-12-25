# Artifact safety classification

Hash identity outranks path labels. "Reference" means locally hashed and statically inspected; it does **not** mean a fully working panel was observed.

## KNOWN GOOD / REFERENCE

| Artifact | SHA256 | Evidence |
|---|---|---|
| Reviewed display DTB `artifacts/test-bundles/tbx505x-test-bundles/display-cold-01/artifacts/dtb/sdm429-lenovo-tbx505x.dtb` | `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d` | VERIFIED_LOCAL identity; intended Stage A candidate, not yet Stage A tested. |
| `final-clang22-nobtf/msm.ko` | `af8baf374627c388484ced7e52833580d8861edb2d08c6bfc44586e9e556b4b6` | VERIFIED_LOCAL SHA, AArch64 ELF/vermagic, no BTF sections. Historical probe attribution is HANDOFF_FACT/analysis. |
| `final-clang22-nobtf/panel-inx-ili9881c-800p.ko` | `785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6` | Same evidence level. |
| `final-clang22-nobtf/ubwc_config.ko` | `397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953` | Same evidence level. |

The module path prefix is `/work/tbx505x/artifacts/test-bundles/tbx505x-test-bundles/display-cold-01/`. Prior analysis describes a native probe with a Clang 22 module set, but raw on-tablet captures were not found in this VM audit. Treat the modules as reference candidates for the staged probe, not a confirmed working display stack.

## KNOWN FAILED

**`c62ef2a9c5787e8b14f645bc0ab174b460892e2bbc45190bbd76ca485f76db4b` — full Image, FAILED, DO_NOT_DEPLOY.** It exists at both `.../instrumented-clock-probe-01/Image` and `/work/tbx505x/artifacts/known-good/clang22-critical/symbols/Image`. The failed boot/blinking cursor/lost SSH attribution is HANDOFF_FACT; both file hashes are VERIFIED_LOCAL. The directory name `known-good` is false for this Image.

## EXPERIMENTAL

Instrumented `msm.ko` SHA256 `7d87a32cb6533f59ae14ea423885d65922fbdaad720493d5edcb759060d15d81` is associated with the failed full-Image experiment. Historical build record says panel and UBWC module copies reused the reference outputs, and the DTB was byte-identical; that does not make the instrumented Image safe.

## UNCLASSIFIED

Other GCC-built modules, older native-handoff bundle, PMOS chroot boot files, and files under `known-good/clang22-critical/modules` have different hashes. Their labels do not establish applicability to the current tablet. See the 141-row [TSV](ARTIFACT_MANIFEST.tsv).

## DO NOT DEPLOY

Do not deploy the c62ef... Image or the associated instrumented module as a rescue shortcut. Do not mix any rebuilt Image with an older installed module tree merely because release, vermagic, and KCFI match: the failed-boot BTF-base mismatch is a **working diagnosis**, not proven from a preserved validator log. First get a coherent Image plus matching module tree or avoid a full-Image experiment.
