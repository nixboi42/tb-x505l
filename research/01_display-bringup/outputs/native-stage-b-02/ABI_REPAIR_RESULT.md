# TB-X505X live module-ABI repair result

## Verdict and scope

The off-tablet repaired patched/traced MSM module passed the static loader-ABI gates for the running postmarketOS kernel. `display-probe-03` was created and verified locally. **No module or package was transferred to the tablet, no MSM retry occurred, no module was unloaded, and no reboot, boot-config edit, `/lib/modules` change, or Stage B hardware action occurred.** Hardware behavior remains untested. The next native probe requires a clean reboot and a separate Stage B authorization/procedure.

## Exact failure cause

The first Stage B MSM SHA256 `0f7f12dda7d5d8861771b8a9571acf7a59c44d2faae69ba4d232641f7f1b19c3` had `.gnu.linkonce.this_module = 0x4c0`; the live kernel requires `0x500`. The historical reference MSM was `0x500`, as were the accepted custom panel/UBWC and live stock MSM/UBWC. The old WSL `pahole` 1.20 made `olddefconfig` drop `CONFIG_DEBUG_INFO_BTF` and `CONFIG_DEBUG_INFO_BTF_MODULES`; this source requires pahole >=1.22 for BTF. The latter option controls four `struct module` members totaling 24 bytes. They shift the end of the struct across a 64-byte alignment boundary, yielding the measured 64-byte `0x4c0` → `0x500` difference. Live BTF and disposable DWARF controls confirm the exact fields and offsets. This is a kernel build-input/config ABI error, not a DSI runtime failure. See [STRUCT_MODULE_ABI.md](STRUCT_MODULE_ABI.md) and [config-diff.txt](config-diff.txt).

## Running-kernel evidence

- Direct `/proc/config.gz` capture: decompressed SHA256 `72c151f1bcb983224c604646719f313274e0b52b0be46196e5d666fe02d6e74e`; `/boot/config` and the preserved PMOS config are byte-identical. The live `/boot/vmlinuz` SHA256 remains `a9bdef0b8aeb80231576b4859bd80d2fb7a7e0387bb594111309b4cfa5f7022d` and is owned with `/boot/config` by `linux-postmarketos-qcom-msm89x7-7.1.3-r0`.
- Live build identity: `7.1.3-msm89x7`, `#1-postmarketOS SMP PREEMPT Fri Jul 24 22:00:03 UTC 2026`, Alpine Clang 22.1.8, LLD 22.1.8, AArch64. Local build used Debian Clang/LLD 22.1.8 plus isolated source-built pahole 1.31; the compiler vendor builds are not assumed byte-identical.
- Live BTF: **YES**, `/sys/kernel/btf/vmlinux` copied off-tablet at SHA256 `424688ec289746487f04fc13b2f7b4014eb92c170cc99debc0845afef0d2bac1`; decoded `struct module` size **1280 / `0x500`**. The decoder emitted unrelated declaration-tag warnings, retained in the evidence.
- Live `CONFIG_MODULES=y`, `CONFIG_MODULE_UNLOAD=y`, `CONFIG_DEBUG_INFO_BTF_MODULES=y`, `CONFIG_CFI=y`, `CONFIG_MODULES_TREE_LOOKUP=y`; `CONFIG_MODVERSIONS` is disabled. See [evidence/live-config](evidence/live-config) and [CONFIG_DIFF_ANALYSIS.md](CONFIG_DIFF_ANALYSIS.md).

## Module measurements

All listed modules have the same expected vermagic `7.1.3-msm89x7 SMP preempt mod_unload aarch64`.

| Module | SHA256 | `this_module` | Current-kernel status |
| --- | --- | ---: | --- |
| Rejected patched/traced MSM | `0f7f12dda7d5d8861771b8a9571acf7a59c44d2faae69ba4d232641f7f1b19c3` | `0x4c0` | Rejected before init |
| Historical reference MSM | `af8baf374627c388484ced7e52833580d8861edb2d08c6bfc44586e9e556b4b6` | `0x500` | Not tried in current session |
| Reference INX panel | `785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6` | `0x500` | Accepted during first Stage B |
| Reference UBWC | `397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953` | `0x500` | Accepted during first Stage B |
| Live stock MSM | `5561d868296a04722b5a29b9c9fb916571ece6025574834a6dda522cc5888c97` | `0x500` | Header accepted in Stage A; driver probe failed `-22` |
| Live stock UBWC | `4d72c9bcd301f6412cb2f60e41e0d03fb4ba81d4f8edfe2ff1299272c615411f` | `0x500` | Accepted in Stage A |
| Fresh harmless live-config control | `d9f02088d01074e8e3108970b15853964276fd9ad34ff02507f1ffe007a47e1b` | `0x500` | Off-tablet only |
| Repaired patched/traced MSM | `003a271d8d827b4b33027281b5805e509250a53099531bdba9b88e73baee59e7` | `0x500` | Off-tablet only |

## Build and remaining uncertainty

The final build began with the directly captured live config in a fresh output directory. `olddefconfig` produced SHA256 `64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803`, preserving every core module-ABI option. The required custom MSM option is `CONFIG_DRM_MSM_DSI_12NM_PHY=y`; new panel options arose only from source Kconfig defaults and no new panel binary was built for the package. The three reviewed VCCA, DSI PM/clock error-propagation, and tracing patches were checked and applied unchanged to a fresh restored source checkout. Its tracked diff and recovered PHY file match the previous patched tree byte-for-byte. The source base is Git `57ea9b913b941efb86215f9997e13c8ad7172986`.

Source correspondence to the live stock kernel is **RELATED_SOURCE**, not proven identical. An unmodified same-HEAD MSM control built against the live config has `srcversion=F65AA5919AF2C065EBDA60B`, versus live stock `07A80A18E0E600046C1FF30`; `srcversion` alone cannot establish whole-kernel revision identity. The module-format failure's config cause, however, is directly proven by live BTF and the controlled builds.

The fresh module-only MSM build completed without producing an `Image`. It is ELF64 AArch64, exact expected vermagic and dependencies, 241 KCFI type-ID symbols, module-init type `0x6fbb3035`, and no `__versions` section (live `CONFIG_MODVERSIONS=n`). Its 672 imports exactly match the previous patched module's; relative to stock, only four live-confirmed clock/regulator exports were added. The original build and separate deployment copy are byte-identical and unstripped; neither has BTF sections because module BTF generation was skipped without a local `vmlinux`. The accepted custom companion modules likewise have no BTF. See [MODULE_ABI_COMPARISON.md](MODULE_ABI_COMPARISON.md).

## New local package

`display-probe-03` contains the unchanged reviewed DTB, accepted custom UBWC and panel, and repaired MSM; no old rejected MSM, `Image`, `boot.img`, symlink, or tablet-side action script is included. Its `SHA256SUMS` passed for all eight covered files. The archive [display-probe-03.tar.gz](../display-probe-03.tar.gz) has SHA256 `293f586eaa6c4f2736628e048884c79b2b7dc3bfa33720f1674ec03993159351`. The original MSM is preserved at [original-build/msm.ko](original-build/msm.ko); the package copy is SHA256 `003a271d8d827b4b33027281b5805e509250a53099531bdba9b88e73baee59e7`. The rejected `0f7f12dd…` MSM is **DO NOT DEPLOY — this_module `0x4c0`**.

The final read-only tablet check still showed boot ID `<UUID>`, MSM absent, custom UBWC and INX panel loaded, simple-framebuffer bound to card0, and reviewed DTB SHA256 `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`. No retry occurred.

LIVE_ABI_MODULE_READY_FOR_FRESH_STAGE_B
