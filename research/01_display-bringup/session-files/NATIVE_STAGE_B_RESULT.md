# TB-X505X first native Stage B result

## Outcome

**NATIVE_STAGE_B_MODULE_FORMAT_REJECTED — one MSM attempt, no DSI runtime probe.**

The patched/traced MSM module was inserted exactly once, from the current verified package, at `2026-09-30T18:45:57+03:00`. `insmod` returned `1` with `Invalid module format`. The kernel rejected `.gnu.linkonce.this_module` because its section size did not match the running kernel's `struct module` size. MSM never initialized; the historical DSI `CMD_DMA_DONE` timeout could not be retested. There were **zero** `TBX505X_TRACE` lines.

## Provenance and gate

- Tablet boot ID remained `<UUID>`; kernel `7.1.3-msm89x7`, AArch64.
- Reviewed active DTB SHA256: `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`.
- Active extlinux SHA256: `9089c6d380235d069ac6a919c0af95e59d335b0e676ec605e6bc220ef36a95e2`.
- Exact `modprobe.blacklist=msm,ubwc_config` token present once; kernel `module_blacklist=` token absent and kernel parameter unset.
- The dedicated tablet package at `/root/tbx505x-display-probe-02-native-01` matched the authoritative local package across all 43 file paths, sizes, and hashes. All 37 package checksum entries passed, executable scripts were confirmed, and no `Image`, `boot.img`, or symlink payload was present.
- Updated Stage B preflight returned `0` and `STAGE_B_BASELINE_PASS`.
- The earlier stalled 816 KiB partial archive had been removed without extraction. Its measured SHA256 was `566cf92abae5fd45825d60582f118cd4d9ebf20c9a8957f6d794e75d5d16c1b7`; the path was confirmed absent at continuation.
- The off-tablet kernel stream was confirmed live before any module action and captured the insertion marker and rejection.

## Payload identities

| Payload | SHA256 |
| --- | --- |
| Reviewed DTB | `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d` |
| Patched/traced MSM | `0f7f12dda7d5d8861771b8a9571acf7a59c44d2faae69ba4d232641f7f1b19c3` |
| Reference INX panel | `785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6` |
| Reference UBWC | `397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953` |

## Insertion sequence

| Step | Result |
| --- | --- |
| `modprobe drm_exec` | `rc=0`; MSM/UBWC absent |
| `modprobe drm_gpuvm` | `rc=0`; MSM/UBWC absent |
| `modprobe gpu-sched` | `rc=0`; MSM/UBWC absent |
| `mdt_loader` | already loaded; not reloaded |
| `modprobe drm_display_helper` | `rc=0`; MSM/UBWC absent |
| exact-path `insmod ubwc_config.ko` | `rc=0`; custom UBWC loaded, MSM absent |
| exact-path `insmod panel-inx-ili9881c-800p.ko` | `rc=0`; panel driver registered, MSM absent |
| exact-path `insmod msm.ko` | `rc=1`, `Invalid module format`; one attempt only |

The panel driver registration alone did not bind a DSI host or send initialization packets. After the MSM rejection, the two companion modules remained loaded and MSM remained absent. SSH remained reachable on the same boot. `/dev/dri/card0` and `/proc/fb` still showed simpledrm/simple-framebuffer; native DRM did not initialize. A user-visible screen observation was not available when this report was written.

## Hardware-question classification

| Question | Result | Basis |
| --- | --- | --- |
| VCCA acquisition/enable | **INCONCLUSIVE (not reached)** | MSM initialization rejected before PHY code |
| Runtime PM | **INCONCLUSIVE (not reached)** | no DSI host transfer |
| Clocks | **INCONCLUSIVE (not reached)** | no MSM display probe or transfer |
| RCG `-EBUSY` | **NOT_REACHED** | no clock set-rate call from patched MSM |
| Last successful panel packet | **none attempted** | zero trace lines; no DSI host probe |
| First failing panel packet | **none attempted** | failure occurred in module loader |
| Command DMA kick | **NOT_REACHED** | no command transfer |
| `CMD_DMA_DONE` raw status | **NOT_REACHED** | no DMA kick or IRQ sample |
| IRQ handler | **NOT_REACHED** | no command transfer |
| PLL | **INCONCLUSIVE (not reached)** | no PHY initialization |
| Native DRM | **FAILED before initialization** | kernel rejected MSM ELF module |
| simpledrm | **RETAINED** | card0 remains bound to simple-framebuffer; `/proc/fb` shows `simpledrmdrmfb` |

**Primary failure domain: OTHER — module-header ABI mismatch. Confidence: high.** The patched MSM's `.gnu.linkonce.this_module` is `0x4c0` (1216 bytes); captured stock MSM and both successfully inserted reference companion modules have `0x500` (1280 bytes). The local kernel source checks this ELF section's size against `sizeof(struct module)` and emits the exact observed error before module initialization. This demonstrates a gap in the earlier static ABI gate despite matching vermagic, KCFI, imports, and hashes. It does not identify which build configuration or header difference produced the 64-byte mismatch.

## Most informative live kernel lines

There are no `TBX505X_TRACE` lines to quote. The continuous off-tablet stream contains these decisive context lines:

```
[75653.618738] goon unknown: TBX505X_STAGE_B_01_LOGGER_BOUNDARY_20260930T1532Z
[76191.249138] goon unknown: TBX505X_STAGE_B_01_SUPPORT_DEPS_DONE
[76237.912604] goon kernel: ubwc_config: module verification failed: signature and/or required key missing - tainting kernel
[76370.197282] goon unknown: TBX505X_STAGE_B_01_PANEL_LOADED_PRE_MSM
[76492.768240] goon unknown: TBX505X_STAGE_B_01_MSM_INSERT_START
[76492.805755] goon kernel: module msm: .gnu.linkonce.this_module section size must match the kernel's built struct module size at run time
```

The UBWC signature message tainted the kernel but did not prevent its successful insertion. The MSM rejection is the terminal result of this one-shot attempt.

## Evidence and stop state

- Full evidence bundle: `outputs/native-stage-b-01-evidence.tar.gz`.
- Bundle SHA256: `338f88ca23b1b1fa3008a18fc63973644bfcb0b92593db30aa1a0c9e262`.
- It contains the complete tablet state archive (SHA256 `d8d7ea9e24fa5a9733abd47877ef975d53cdc32f9c6a38342902629e0ee90995`), timestamped continuous kernel stream (SHA256 `4bfbf49abb91f46b2e216135acd5bae3690a27129b6e92544427c61998a00352`), pre-probe and pre-MSM state archives, package inventories, package validation, and module-layout analysis.
- Tablet evidence remains under `/root/tbx505x-display-probe-02-native-01/state/native-stage-b-01/`.

No retry, unload, rollback, reboot, source edit, boot edit, `depmod`, or `/lib/modules` modification followed the first MSM attempt. The companion modules remain loaded in this boot.

