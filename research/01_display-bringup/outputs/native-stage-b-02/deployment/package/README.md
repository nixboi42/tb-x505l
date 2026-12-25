# TB-X505X display-probe-03 — local-only Stage B payload

**Built against the live postmarketOS kernel ABI. Repaired `msm.ko` has `.gnu.linkonce.this_module = 0x500`.** This package is staged **off-tablet only**. Nothing in it has been transferred, loaded, or tested on the tablet. Do not use it in the current boot: the previous native attempt left custom UBWC and panel modules loaded. A clean reboot and a separately approved fresh Stage B procedure are required before any hardware retry.

Payloads:

| File | SHA256 |
| --- | --- |
| `payload/dtb/sdm429-lenovo-tbx505x.dtb` | `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d` |
| `payload/modules/msm.ko` | `003a271d8d827b4b33027281b5805e509250a53099531bdba9b88e73baee59e7` |
| `payload/modules/panel-inx-ili9881c-800p.ko` | `785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6` |
| `payload/modules/ubwc_config.ko` | `397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953` |

The DTB, panel, and UBWC binaries are unchanged from display-probe-02. The repaired MSM is a new module-only build seeded with the directly captured running kernel config. The original build product is preserved separately under `../abi-repair-01/original-build/msm.ko`; the package copy is byte-identical and unstripped. No `Image`, `boot.img`, boot-file edit, or tablet-side script is included. The prior rejected MSM, SHA256 `0f7f12dda7d5d8861771b8a9571acf7a59c44d2faae69ba4d232641f7f1b19c3`, is **DO NOT DEPLOY — this_module 0x4c0**.

`ABI_REPORT.md` and `BUILD_PROVENANCE.md` document the loader gates and source/config inputs. `SOURCE_MANIFEST.tsv` records payload provenance. Run `sha256sum -c SHA256SUMS` from this package directory to validate every included file; this is an off-tablet check only. The detailed live config/BTF captures and exact config diffs are in the sibling `abi-repair-01` analysis directory.
