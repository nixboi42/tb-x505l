# TB-X505X hardware session report

Updated: 2026-09-29 (Europe/Istanbul)

> **USER-ACCEPTED RECOVERY OVERRIDE:**  
> Stage A is proceeding despite no verified offline DTB recovery path.  
> If the reviewed DTB prevents boot/SSH, the tablet may remain unavailable until a recovery method is developed.

## Gate summary

- **BUILD READY** — patched/traced ARM64 `msm.ko` built and packaged.
- **ABI PASS** — live stock-module comparison, KCFI, import availability, module policy, and dependency graph checks pass.
- **TABLET BASELINE READY** — full read-only baseline captured and final unchanged-state check passed.
- **RECOVERY GATE FAIL — EXPLICITLY OVERRIDDEN BY USER** — handoff explicitly lacks a precise, tested offline DTB restore command/partition target applicable to this tablet.
- **PROBE-02 READY** — final local package hashes and fail-closed scripts pass.
- **STAGE_A_FAIL** — the reviewed DTB booted and SSH returned, but stock `msm.ko.zst` and `ubwc_config.ko.zst` loaded despite the root-filesystem blacklist; stock MSM then failed its MDSS probe with error `-22`.
- **STAGE_A2_PASS** — the early kernel blacklist produced a clean reviewed-DTB/simpledrm boot with stock MSM/UBWC absent.
- **STAGE_B_BASELINE_PASS** — the kmod-only `modprobe.blacklist=msm,ubwc_config` baseline is verified and direct exact-path insertion is no longer kernel-blacklisted.
- **FIRST NATIVE STAGE B ATTEMPT: MODULE FORMAT REJECTED.** Custom UBWC and panel inserted once; patched/traced MSM was rejected before initialization because its `.gnu.linkonce.this_module` is 64 bytes smaller than the accepted reference modules. No DSI trace was produced; no retry, unload, depmod, or module-tree mutation followed.

## Stage A hardware result

Verdict: **STAGE_A_FAIL**.

- User explicitly accepted the unresolved recovery risk and authorized Stage A only, including its required reboot.
- Pre-mutation recheck at `2026-09-28T19:43:59+03:00` passed: kernel `7.1.3-msm89x7`, architecture `aarch64`, stock DTB SHA256 `f1e33bf16e6a35e945ff2bf205817f014208f94598d93600d4c27df8b5ef0637`, MSM/UBWC unloaded, simple-framebuffer bound to card0, and the audited flat-DTB extlinux layout unchanged.
- The transferred package passed every `SHA256SUMS` entry on the tablet. Its four payload hashes matched the reviewed DTB, new MSM, panel, and UBWC identities; no `Image` or `boot.img` was present.
- Root preflight passed. The pre-Stage-A capture is `state/logs/20260928T164928Z-3874`; its first off-tablet archive is SHA256 `b1723e8e122d4be5f4fa296c8f57ea703648307fc739c56c0a8eca2c5f6b742e`.
- Stage A installation ran from `2026-09-28T19:51:47+03:00` to `19:51:52+03:00`. It saved the actual live DTB at `/root/tbx505x-display-probe-02/state/stage-a/stock.dtb`, recorded its exact stock hash, installed only the reviewed DTB at `/boot/sdm429-lenovo-tbx505x.dtb`, and created `/etc/modprobe.d/tbx505x-display-probe-02.conf` containing only `blacklist msm`.
- Independent pre-reboot verification found active DTB SHA256 `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`; rollback DTB SHA256 `f1e33bf16e6a35e945ff2bf205817f014208f94598d93600d4c27df8b5ef0637`; unchanged kernel and extlinux hashes; MSM/UBWC/panel unloaded; and byte hashes unchanged across all 780 files under `/lib/modules/7.1.3-msm89x7`.
- The installed-state archive, including the rollback DTB, was copied off-tablet and verified at SHA256 `4df12310f592179c099557aa4922ceb11712d3eefdd65a36b89791b9d8496c01` before reboot.
- Reboot was requested at `2026-09-28T19:56:35+03:00`. The tablet left the network, returned to ping, and SSH was confirmed at `2026-09-28T19:58:04+03:00` with uptime approximately one minute.
- After boot, kernel and architecture were unchanged; the reviewed DTB remained active; simpledrm remained bound to `/dev/dri/card0`; and the expected live MDSS, DSI, `inx,ili9881c-800p` panel, custom 12 nm PHY, and simple-framebuffer nodes were present.
- Failure condition: stock `/lib/modules/7.1.3-msm89x7/kernel/drivers/gpu/drm/msm/msm.ko.zst` was loaded, along with stock `ubwc_config`. Later Stage A2 diagnosis proved the path: postmarketOS initramfs Stage 2 starts udev and cold-plugs devices before mounting the root filesystem; its `80-drivers.rules` invokes kmod for each `MODALIAS`; live MDSS and GPU OF aliases resolve to `msm`; and the initramfs contains no modprobe configuration. The rootfs blacklist therefore did not exist in the loader's configuration at load time.
- New boot log: `msm-mdss 1a00000.display-subsystem: probe with driver msm-mdss failed with error -22`. The log also contains fixed dependency-cycle messages among the clock controller, display controller, DSI, panel, and PHY. simpledrm initialized normally and remained functional.
- The complete post-boot failure evidence archive was copied off-tablet and verified at SHA256 `e671dd28dd9ed3a91818167adaa4f325d2b5c313c9d621a958165fa7853bd846`.
- The tablet remained reachable over SSH. No module was unloaded, no rollback was installed, and Stage B was not attempted.

## Stage A2 diagnosis continuation (read-only)

This continuation preserved the Stage A evidence unchanged and performed only diagnostics/evidence capture. No module unload, DTB rollback, Stage B action, or boot-file edit occurred.

- Fresh snapshot: `/root/tbx505x-display-probe-02/state/logs/20260928T172357Z-4244`, captured at `2026-09-28T20:23:57+03:00`. Its off-tablet archive SHA256 is `39de8632a5c29c80e726e95ef34faacc2c3eb5fa4e3c7c0d82e51748a43b901d`.
- `systemd-modules-load.service` did not request MSM or UBWC. Its boot log records only built-in `uinput` and insertion of `uhid` and `i2c_dev`; modules-load configuration contains only `uinput`, `uhid`, `i2c_dev`, and `fuse`. `/etc/modules` contains only `af_packet` and `ipv6`.
- The initramfs enters Stage 2 at kernel time `0.957131`. `init_2nd.sh` immediately calls `setup_udev`; that function starts `udevd`, executes `udevadm trigger --type=devices --action=add`, and settles. Its `80-drivers.rules` contains `ENV{MODALIAS}=="?*", RUN{builtin}+="kmod load"`.
- The live MDSS platform device has modalias `of:Ndisplay-subsystemT(null)Cqcom,mdss`; live module aliases map `of:N*T*Cqcom,mdss` to `msm`. The live Adreno device also has an MSM-matching alias. Udev initialization metadata records MDSS at `USEC_INITIALIZED=1352629` and GPU at `1352935`, making MDSS the first observed MSM-matching coldplug device.
- The reviewed DT's enabled `qcom,mdss` node is therefore a direct and sufficient MSM autoload trigger. The Adreno node is a second direct MSM alias trigger. DSI/panel/PHY nodes are not independent UBWC triggers.
- `ubwc_config` has no module alias. Both `modinfo` and `modules.dep` identify it as an MSM dependency; `/proc/modules` shows it held by MSM. Its load is dependency autoload, not an independent DT modalias.
- Earliest module-execution evidence in dmesg: `Couldn't find UBWC config data for this platform!` at `1.706789`, followed by `msm-mdss ... failed with error -22` at `1.707801`. Both occur in initramfs, before the root filesystem is mounted at `5.156948` and before systemd modules-load runs.
- The initramfs contains no `/etc/modprobe.d`, `/usr/lib/modprobe.d`, `/lib/modprobe.d`, or `modprobe.conf`. The rootfs `blacklist msm` is effective after switch-root (`modprobe -c` shows it, and a safe `modprobe -n -v -b --show-depends msm` is suppressed), but it was unavailable to initramfs udev when coldplug occurred.
- Exact restored kernel source at commit `57ea9b913b941efb86215f9997e13c8ad7172986` implements `module_blacklist=` in `kernel/module/main.c`: a comma-separated list is registered with `core_param`; `early_mod_check()` compares each entry with the ELF module's internal name and returns `-EPERM` before insertion. The running kernel exposes `/sys/module/kernel/parameters/module_blacklist`, and its current value is `(null)`.
- List values are exact byte comparisons; hyphen/underscore normalization is not performed by the blacklist check. Actual module names are `msm` and `ubwc_config`, so the underscore form is required. The mechanism applies to loadable modules regardless of whether initramfs udev, modprobe, or another userspace caller requests insertion. Built-in code is unaffected. Both targets here are loadable `.ko.zst` modules.
- Recommended kernel argument: `module_blacklist=msm,ubwc_config`. Blacklisting both matters because kmod normally loads MSM dependencies before MSM itself; the kernel must reject UBWC as well as MSM.
- An initramfs-visible modprobe blacklist would require rebuilding the initramfs and is unnecessary. `modprobe.blacklist=` is userspace/kmod policy and is less direct than the kernel-enforced mechanism. No unrelated DRM, simpledrm, panel, clock, or PHY component is included.
- Active boot stanza: the sole `postmarketOS` label in `/boot/extlinux/extlinux.conf`, selected by `default postmarketOS`. Current config SHA256 is `d7c10e0534548af23d1c9b237b8b46137834793d1148d709c7a798de01faaa5f`; its one `append` line is the current `/proc/cmdline` and contains no blacklist argument.
- Minimal proposed change, not yet made: append exactly `module_blacklist=msm,ubwc_config` to that one active `append` line in `/boot/extlinux/extlinux.conf`.
- Stage A2 backup plan: reverify reachability, active reviewed DTB and existing stock-DTB backup; create a new non-overwriting `state/stage-a2/`; copy and hash the current extlinux file there; record cmdline, kernel, DTB, boot ID, module state, and blacklist; stage a one-line extlinux edit through a verified same-directory temporary file; verify the diff, sync, and copy the new evidence off-tablet before reboot. Kernel, DTB, initramfs, `/lib/modules`, and module files remain unchanged.
- Status: **STOPPED AT STAGE A2 MUTATION APPROVAL GATE**.

## Continuation point

The 2026-09-28 continuation recovered the existing WSL session rather than rebuilding. It completed the live ABI/dependency checks, reconfirmed the tablet baseline, strengthened the Stage A evidence backup plan, revalidated `display-probe-02`, and closed the recovery gate as FAIL. Existing build/log evidence was preserved.

## Windows and WSL environment

- Host: Windows 10 LTSC, x86-64.
- WSL: version 2; default distro Debian 11 x86-64.
- WSL kernel: `5.10.16.3-microsoft-standard-WSL2`.
- Source/build filesystem: WSL ext4 (`/dev/sdb`), not NTFS.
- Session root: `/home/user/tbx505x/session-2026-09-27`.
- Toolchain: Debian LLVM/Clang/LLD 22.1.8 at `/usr/lib/llvm-22/bin`.
- `check-host.sh`: required tools available. Its first-line-only version parser reports false negatives for `llvm-nm`, `llvm-objcopy`, and `llvm-strip`; each tool's second version line identifies Debian LLVM 22.1.8 from the exact versioned package.

## Handoff integrity

- Extracted root: `C:\Users\user\Desktop\tbx505x-x86-handoff-2026-09-27`.
- ZIP SHA256: `e3eb99430412c5eefc726fb7ff80fd7ed540b86b6691908c9799f58a6e95acb5` — PASS.
- `scripts/verify-handoff.sh`: 9 PASS, 0 WARN, 0 FAIL, repeated after the host power loss.
- `sha256sum -c SHA256SUMS`: all 312 covered files PASS.
- Critical reference identities PASS: DTB `4eeb4c...634d`, MSM `af8baf...b4b6`, panel `785c64...13d6`, UBWC `397959...b953`.
- Failed Image SHA `c62ef2...db4b` is absent as a binary. No deployable `Image`, `boot.img`, or `.img` was produced or packaged.

## Restored source and patches

- Source: `/home/user/tbx505x/src/msm89x7-linux`.
- Base HEAD: `57ea9b913b941efb86215f9997e13c8ad7172986`.
- Branch: `hw/display-probe-02`.
- Restored dirty state matched `source/display-clang22-src.status` exactly.
- Patches applied only after `git apply --check`, in reviewed order:
  1. `0001-dsi-phy-12nm-vcca-supply.patch` — `5ce4e012db4bd901637d6bb9a30d3c44b8b293316dd793ce5fbe8af7c66d417a`
  2. `0002-msm-dsi-propagate-power-clock-errors.patch` — `584913a3d7a9fa09fee6173466b4e2682447a7bad88a90a0978c9e77163560b0`
  3. `0003-tbx505x-targeted-dsi-tracing.patch` — `7c713d205a66eebd95022ec10abe091b041c154a3ffb05f0dbf2797326bde5b8`
- No manual source edit was used to make a patch apply.
- Resulting diff: 8 tracked files, 167 insertions, 17 deletions, plus the restored untracked custom `dsi_phy_12nm.c`.

## Build

- Final output: `/home/user/tbx505x/session-2026-09-27/build/display-probe-02-resume1`.
- Configuration: preserved reference config, `ARCH=arm64`, `LOCALVERSION=`, kernel release `7.1.3-msm89x7`.
- The portable handoff intentionally omitted `vmlinux`, `vmlinux.o`, and `Module.symvers`. A fresh all-modules pass therefore first failed at global modpost with missing `vmlinux.o`/symbols; no partial module was packaged.
- The coherent local `vmlinux` target was then built solely to reconstruct symbol/modpost context. The `Image` target was never invoked. A second `modules` run passed global modpost and completed with exit 0.
- Unrelated warnings were recorded in session logs (PMIC secure-write prototypes, SMB charger variable analysis, IPA warnings, and one missing module description); none touched the display patches.
- Original unmodified build product retained at `build/display-probe-02-resume1/drivers/gpu/drm/msm/msm.ko`.

## New MSM deployment artifact and ABI

- SHA256: `0f7f12dda7d5d8861771b8a9571acf7a59c44d2faae69ba4d232641f7f1b19c3`.
- Size: 27,925,064 bytes.
- ELF: 64-bit little-endian AArch64 relocatable, debug info present, not stripped.
- Module name: `msm`.
- Vermagic: `7.1.3-msm89x7 SMP preempt mod_unload aarch64`.
- Dependencies: `drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper`.
- KCFI: 241 `__kcfi_typeid_*` symbols; module-init type ID bytes `35 30 bb 6f` = `0x6fbb3035`, matching reference.
- BTF: `.BTF`, `.BTF.ext`, and `.BTF.base` absent in the original build, so no objcopy transformation was needed. The package copy is byte-identical to the preserved original.
- Reference comparison: MSM defined-symbol sets 1297/1297 and section-name sets 74/74 with no differences. Panel and UBWC symbol/section sets also match their references exactly.
- Live stock MSM: compressed as Zstandard in the tablet tree; locally decompressed copy is ELF64 AArch64, name `msm`, identical vermagic/dependency list, 241 KCFI type-ID symbols, and init type ID `0x6fbb3035`. Stock contains `.BTF`; the reviewed deployment copy intentionally does not.
- Live kernel policy: `CONFIG_CFI=y`, integer normalization enabled, permissive CFI disabled, `CONFIG_MODVERSIONS` disabled, signature enforcement not forced, module compression Zstd, module BTF enabled.
- Undefined-symbol comparison: new MSM has 672 requirements versus stock's 668. The only additions are `clk_get_parent`, `__clk_is_enabled`, `regulator_get_voltage`, and `regulator_is_enabled`; all four are present in live `/proc/kallsyms`.
- ABI verdict: **ABI_PASS**. Exact-path insertion is ABI-supported; this is not a claim that runtime probing will succeed.

## Stock dependency and companion-module analysis

- Actual MSM dependencies: `drm_exec`, `drm_gpuvm`, `gpu-sched`, `mdt_loader`, `ubwc_config`, `drm_display_helper`.
- All required stock support modules exist in `/lib/modules/7.1.3-msm89x7`; `mdt_loader` is already loaded for other hardware.
- Live `modprobe -n -v` results prove that loading `drm_exec`, `drm_gpuvm`, `gpu-sched`, `mdt_loader`, and `drm_display_helper` does not pull in stock `msm` or `ubwc_config`. `drm_gpuvm` pulls `drm_exec`; `drm_display_helper` pulls `cec`.
- No live modules-load/modprobe configuration references MSM, UBWC, or those support dependencies.
- Reference panel `785c643...13d6`: ELF64 AArch64, expected vermagic, no dependencies, no BTF, module-init KCFI type `0x6fbb3035`; all 25 undefined symbols exist in live kallsyms.
- Reference UBWC `397959...b953`: ELF64 AArch64, expected vermagic, no dependencies, no BTF, no module init entry; both undefined symbols exist in live kallsyms.
- Companion-module compatibility: PASS for exact-path panel/UBWC insertion after the verified support-dependency sequence.

## display-probe-02

- WSL package: `/home/user/tbx505x/session-2026-09-27/display-probe-02`.
- Contents: reviewed DTB; new patched/traced MSM; unchanged reference panel and UBWC modules; updated fail-closed scripts and documentation.
- Historical `af8baf...` MSM binary absent.
- Package `sha256sum -c SHA256SUMS`: PASS for every covered file after copying to WSL.
- All 10 tablet shell files pass `sh -n`.
- Stage A, Stage B, and rollback mutation entry points were invoked without their required action arguments and exited without changes.
- Stage A now preserves the live extlinux configuration and hash as evidence in addition to stock DTB, kernel hash, boot ID, and relevant modprobe configuration.
- Status label: `DISPLAY-PROBE-02 — PATCHED + TRACED MSM — NOT YET HARDWARE VALIDATED`.

## Tablet read-only baseline

- Target: `<LAN-IP>`.
- Documented postmarketOS username: `kerem` (`project/docs/PMOS.md`).
- SSH authentication succeeded with the user-supplied credential. No credential was stored in the report or package.
- Kernel: `7.1.3-msm89x7`; architecture: `aarch64`; compiler string: Alpine Clang/LLD 22.1.8.
- Model/compatible: `Lenovo Tab M10 HD`; `lenovo,tbx505x`; `qcom,sdm429`.
- Display: `/dev/dri/card0` present; driver `simple-framebuffer`; dmesg shows simpledrm initialized and fb0 active.
- `msm` unloaded; `ubwc_config` unloaded.
- Extlinux: one `postmarketOS` label, `kernel /vmlinuz`, `fdtdir /`, `initrd /initramfs`.
- Active flat DTB: `/boot/sdm429-lenovo-tbx505x.dtb`, SHA256 `f1e33bf16e6a35e945ff2bf205817f014208f94598d93600d4c27df8b5ef0637`. The same hash is present at `/boot/dtbs/qcom/sdm429-lenovo-tbx505x.dtb`.
- Current stock DT has MDSS/DSI0/12 nm PHY nodes disabled and no panel node; this is the expected pre-Stage-A stock state.
- Active DTB and stock MSM/UBWC modules were streamed off-tablet into the local WSL baseline; no file was created on the tablet.
- Full dmesg, mounts, disk usage, boot listing, DRM sysfs, module metadata/hashes, and module-policy configuration are under `tablet-baseline/live-2026-09-27/`.
- Final read-only recheck at 2026-09-28 19:31 +03 confirmed the same kernel, architecture, DTB hash, `fdtdir /`, simpledrm/card0, and unloaded MSM/UBWC.

## Recovery gate

Verdict: **RECOVERY GATE NOT SATISFIED**.

The handoff documents historical lk2nd selection and `pmbootstrap flasher flash_rootfs`, plus TB-X505L-labeled stock boot/dtbo images. It also explicitly states that current partition layout, a precise offline restore command, and compatibility of those images with the live TB-X505X were not verified. The expected original userdata image is absent. SSH rollback is insufficient because a bad DTB could prevent SSH from returning.

Required before Stage A: establish and test, with the physical tablet and current equipment, an offline route that can restore the exact tablet DTB saved from `/boot/sdm429-lenovo-tbx505x.dtb`, without inventing a partition name or flashing command.

No exact recovery procedure can be supplied from current evidence. Specifically, the evidence does not establish (1) an exercised key/button path into a usable recovery state, (2) a safe Windows/WSL command and target, (3) how the PMOS boot filesystem would be mounted offline, (4) how the saved DTB would be written back, (5) how its SHA256 would be verified before boot, or (6) the tested command to return to normal PMOS. Historical lk2nd and `flash_rootfs` references do not fill those gaps.

## Stage A backup and mutation layout (executed)

Package path: `/root/tbx505x-display-probe-02`.

Before system mutation, `10-stage-a-install-dtb.sh --apply` created and verified:

- `state/logs/<timestamp>/` — fresh read-only baseline;
- `state/stage-a/stock.dtb` — actual live DTB, required SHA `f1e33bf...0637`;
- `state/stage-a/stock.sha256` and `active-path.txt`;
- `state/stage-a/extlinux.conf` and `extlinux.sha256`;
- `state/stage-a/kernel.sha256` and `boot-id-before`;
- `state/stage-a/modprobe-d-before/` — copies of any pre-existing msm-related configuration.

System-configuration mutations are limited to replacing `/boot/sdm429-lenovo-tbx505x.dtb` with reviewed SHA `4eeb4c...634d` and creating `/etc/modprobe.d/tbx505x-display-probe-02.conf` containing `blacklist msm`. A temporary `/boot/sdm429-lenovo-tbx505x.dtb.probe-02.tmp` is verified and atomically renamed. Extlinux, `/boot/vmlinuz`, and `/lib/modules` are not changed. The rollback source is the actual live `state/stage-a/stock.dtb`, not a VM reference.

## Stage results and engineering conclusion

- Stage A: **STAGE_A_FAIL** — boot and SSH recovered, but stock MSM/UBWC autoloaded and MSM's MDSS probe returned `-22`.
- Stage A2: **STAGE_A2_PASS** — early `module_blacklist=msm,ubwc_config` prevented the stock modules from loading while the reviewed DTB and simpledrm/card0 remained healthy.
- First native Stage B attempt: **MODULE FORMAT REJECTED** before MSM initialization. UBWC and panel remain loaded, MSM absent, and simpledrm/card0 retained.
- Custom MSM packet/PM/clock/RCG/DMA/IRQ/VCCA/PLL runtime evidence: unavailable because the kernel module loader rejected the MSM ELF before any patched code ran.
- Stage A2 checkpoint boot ID was `<UUID>`; the current Stage B boot ID is `<UUID>`.
- Current tablet state: reviewed DTB `4eeb4cce...634d` installed, extlinux SHA256 `9089c6d3...95e2`, kmod-only blacklist active, simpledrm/card0 functional, custom UBWC and panel loaded, MSM absent, SSH stable.
- The prior stock `msm-mdss` `-22` probe is absent. Fixed device-tree dependency-cycle warnings remain and are non-fatal.
- Kernel, initramfs, DTBs, and the complete 780-file module-tree manifest match the recorded Stage A2 identities.
- Final evidence bundle: `/home/user/tbx505x/session-2026-09-27/stage-a/stage-a2-final-evidence.tar.gz`, SHA256 `363bde99681d666362118453dc441ce8ea1d6c306326a5909ac3a45cca440ec4`.
- Stage A2 details and backup identities are in `STAGE_A2_RESULT.md`.
- Stop point: first native Stage B MSM insertion attempted exactly once and rejected by the module loader. No retry or rollback was performed.

## Stage B baseline preparation

Verdict: **STAGE_B_BASELINE_PASS**. This was baseline preparation only; the native Stage B module probe was not run.

- The sole active extlinux append line was changed atomically from `module_blacklist=msm,ubwc_config` to `modprobe.blacklist=msm,ubwc_config`. Its installed SHA256 is `9089c6d380235d069ac6a919c0af95e59d335b0e676ec605e6bc220ef36a95e2`, exactly matching the offline-reviewed candidate.
- The authorized reboot produced boot ID `<UUID>`. SSH returned and remained stable.
- The exact live cmdline is `quiet splash plymouth.ignore-serial-consoles plymouth.prefer-fbcon pmos_boot_uuid=<UUID> pmos_root_uuid=<UUID> pmos_rootfsopts=defaults modprobe.blacklist=msm,ubwc_config`.
- The reviewed DTB remains active at SHA256 `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`. MSM, UBWC, and the custom panel module are absent; simpledrm/card0 and all reviewed display nodes remain present.
- The kernel `module_blacklist` cmdline token is absent. Its sysfs parameter renders the unset NULL value as `(null)`, so later exact-path `insmod` is not kernel-blacklisted. No actual insertion was used to prove this.
- Dmesg contains simpledrm initialization and no stock `msm-mdss` probe or prior `msm-mdss -22` failure. Journal “MSM Modem UIM” messages are unrelated modem-service retries.
- Kernel SHA256 `a9bdef0b8aeb80231576b4859bd80d2fb7a7e0387bb594111309b4cfa5f7022d`, initramfs SHA256 `9e28c0e0f3f8c121fcb03758c53ab0178a28c09505ab9690fbe0eae235e9af66`, DTBs, and all 780 module-tree files are unchanged.
- The original first-pass `STAGE_B_BASELINE_FAIL` is preserved as a verifier false-negative: it expected an empty sysfs string rather than this kernel's `(null)` rendering. A non-overwriting semantic recheck on the same boot preserved the explanation and wrote the authoritative `STAGE_B_BASELINE_PASS` to `verdict-final.txt`.
- Final evidence archive SHA256: `3a6e11514a0661bad05d2a189bfaffe02028ac499e1f8bceecb16885baaf5558`. Backup-before-edit and installed-state archives are `ab2c63fb3058139777155d005a4019282b709baf8c27ade4cb1880d703dc8439` and `31c8181ac9bce602a8fc56a11e9317d1fd36929ef89d12e1eb6d4cb160b236b6`.
- Local probe-02 preflight now validates the live semantic baseline instead of the historical Stage A whole-file extlinux hash, and binds the patched/traced MSM ABI evidence to the exact payload. All shell syntax and static/package checks pass.
- Updated local `display-probe-02.tar.gz` SHA256: `220f7500dde30db65643394f5432ba971276eebb3ed64e85d0ee36144f427fb4`. It was not copied to the tablet.
- No module load/unload, depmod, additional boot edit, or additional reboot occurred. The root-owned baseline state remains preserved on the tablet; only verified temporary transfer copies were removed.

## Native Stage B continuation — package recovery (2026-09-30)

- The previous full-archive SSH transfer stalled after delivering a standalone 816 KiB partial file at `/home/user/display-probe-02-native-01.tar.gz`, SHA256 `566cf92abae5fd45825d60582f118cd4d9ebf20c9a8957f6d794e75d5d16c1b7`. It was never extracted; the previous turn removed only that known partial file. This continuation confirmed the path is absent.
- The authorized first native probe had not begun. At `2026-09-30T18:23:16+03:00`, the boot ID remained `<UUID>`, MSM/UBWC/panel modules were absent, and card0 remained bound to simple-framebuffer.
- The older `/root/tbx505x-display-probe-02` package and the non-overwriting copy `/root/tbx505x-display-probe-02-native-01` each contained 43 package files. Full path, size, hash, and mode inventories were preserved off-tablet. All four payload binaries matched the current local package byte-for-byte, including patched/traced MSM SHA256 `0f7f12dda7d5d8861771b8a9571acf7a59c44d2faae69ba4d232641f7f1b19c3`.
- Exactly eight small files differed from the current local package: `DEPLOY_CHECKLIST.md`, `README.md`, `SAFETY.md`, `SHA256SUMS`, `VERIFY_REPORT.md`, `tablet/20-stage-b-preflight.sh`, `tablet/common.sh`, and `tests/package-validation.txt`. The 9.5 KiB delta archive was SHA256 `a0421deee268ce7413b5583a79833f32ca7a2407d36904abbf96b81d8178d4da`; its tablet copy matched before extraction into the dedicated new package.
- The dedicated package then matched the current local package across all 43 paths, sizes, and SHA256 hashes. All 37 `SHA256SUMS` entries passed, scripts remained executable, and there were no `Image`, `boot.img`, or symlink payloads. The updated Stage B preflight returned 0 with `STAGE_B_BASELINE_PASS` and matching ABI/dependency checks.
- The same boot ID, reviewed DTB hash, extlinux hash, blacklist semantics, unloaded modules, simpledrm/card0, and absent stock MDSS probe were rechecked after reconstruction.
- A separate off-tablet `journalctl -kf` stream began at `2026-09-30T18:31:02+03:00` and received the unique boundary marker `TBX505X_STAGE_B_01_LOGGER_BOUNDARY_20260930T1532Z`, proving that live kernel output reaches the WSL evidence file.
- No Stage B dependency or custom module had been loaded as of this note.

## First native Stage B probe result (2026-09-30)

- The actual patched MSM dependency metadata was `drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper`. Ordinary stock support dependencies were loaded individually: `drm_exec`, `drm_gpuvm`, `gpu-sched`, and `drm_display_helper` each returned 0; `mdt_loader` was already loaded. MSM and UBWC remained absent after each stock support step.
- Exact-path custom UBWC insertion returned 0 at `18:41:43+03:00`. Exact-path reference INX panel insertion returned 0 at `18:42:57+03:00`. The panel driver registered without an immediate DSI host bind. The complete final pre-MSM state was preserved off-tablet.
- The sole exact-path patched/traced MSM insertion began and ended at `18:45:57+03:00`, returned 1, and userspace reported `Invalid module format`. The kernel logged: `module msm: .gnu.linkonce.this_module section size must match the kernel's built struct module size at run time`. There were zero `TBX505X_TRACE` lines.
- Read-only ELF analysis found `.gnu.linkonce.this_module` size `0x4c0` in the patched MSM versus `0x500` in captured stock MSM and both accepted reference companion modules. This is a 64-byte module-header ABI mismatch. The local kernel source performs an exact size check and returns `-ENOEXEC` before module initialization. The earlier static ABI gate did not cover this property.
- VCCA, runtime PM, clock/RCG, DSI packets, DMA kick, raw `CMD_DMA_DONE`, IRQ handler, and PLL were not reached. Native DRM failed before initialization; simpledrm/card0 remained active. The primary classification is **OTHER — module-header ABI mismatch**, high confidence. The historical DSI timeout remains untested.
- Boot ID stayed `<UUID>`; custom UBWC and panel remained loaded, MSM absent, and SSH reachable after the attempt. No retry, unload, rollback, reboot, source change, boot edit, `depmod`, or `/lib/modules` mutation followed.
- Full off-tablet evidence bundle: `outputs/native-stage-b-01-evidence.tar.gz`, SHA256 `338f88ca23b1b1fa3008a18fc63973644bfcb0b92593db30aa1a0c9e262`. Details are in `NATIVE_STAGE_B_RESULT.md` and `NATIVE_STAGE_B_MODULE_LAYOUT.md`.
- Checksum correction verified from the actual immutable archive: `338f88ca23b1b1fa3008a18b1a18fc63973644bfcb0b92593db30aa1a0c9e262`. The earlier prose omitted `b1a18`; no previous result file or archive was changed.

## Authorized fresh native Stage B probe-03 plan (2026-09-30)

- Module-header ABI repair is complete: repaired MSM SHA256 `003a271d8d827b4b33027281b5805e509250a53099531bdba9b88e73baee59e7`, `.gnu.linkonce.this_module=0x500`, matching independently decoded live BTF. Root cause was pahole 1.20 dropping `CONFIG_DEBUG_INFO_BTF_MODULES`. Source correspondence remains `RELATED_SOURCE`, not exact/proven identity.
- Immutable probe-03 archive SHA256 `293f586eaa6c4f2736628e048884c79b2b7dc3bfa33720f1674ec03993159351` was verified against `ABI_REPAIR_RESULT.md` and payload manifests.
- User explicitly authorized one fresh reboot, fresh baseline verification, and exactly one native MSM insertion. No extlinux, boot payload, module-tree, or source changes are authorized in this experiment. Prior custom UBWC/panel must not be unloaded; clean reboot is the starting boundary.
- New session harness is separate from the immutable original package and will be hash-checked independently. Off-tablet continuous logging must be confirmed before any dependency or custom module load. Any failed gate stops the experiment. After the one probe, preserve evidence and report without retry, unload, rollback, or reboot.

## Fresh native Stage B 02 result

- Single fresh boot `<UUID>` passed all baseline gates, including all 780 module-tree identities. Probe-03 package/actual on-tablet ELF ABI and semantic preflight passed. Original archive and source identity remain as recorded above.
- Support dependencies passed individually; custom UBWC/panel/MSM exact-path insertions each returned 0. MSM was inserted exactly once at 2026-09-30 21:18:50 +03:00; module-init was reached.
- VCCA enable succeeded (enabled=1, 1140000 µV), PM calls returned0, PLL locked (STAT0=3). First packet completed DMA and handler DONE. Second packet (`0x15`, length2, `01 00`) kicked but had no raw DONE and timed out -110.
- Pixel RCG update warnings recurred before packet2 despite public rate/enable RC0. Primary domain CLOCK, medium confidence; a clock-to-DMA/PHY-state causal distinction is not proven. Native DRM registered but overall bring-up is PARTIAL; simpledrm was replaced by card1/msmdrmfb with panel/DPU timeouts.
- Host continuous log preserves 69 trace lines. Full result is `native-stage-b-02/NATIVE_STAGE_B_02_RESULT.md`; raw local evidence and bundle/hash are preserved. Screen observation was not reported at finalization.
- No second insertion, unload, later reboot, rollback, patch, build, DT/boot edit, depmod, or module-tree change followed. Stop at the verdict.
# Probe-04 instrumentation checkpoint (2026-10-01)

The rejected Probe-02 `0x4c0` module remains retired. Probe-03 MSM `003a271d…59e7` proved the repaired live ABI (`this_module=0x500`) and reached native initialization. The next experiment uses new instrumentation-only Probe-04 MSM `b44b3db568d5b3df729822d0ca6cfa6fc92c6e65400138f9535b2be9db4ebec2` to correlate the observed pixel RCG UPDATE failure with packets 1/2. Source identity remains `RELATED_SOURCE`.

Probe-04 static audit, ABI validation and package verification passed. Archive SHA256 is `604065811bb5f400db42e2dd006d9a615acd0e2171e792117d23903de04a5fac`. No tablet transfer or reboot had occurred at this checkpoint. The current Stage B02 evidence bundle remains preserved off-tablet as `outputs/native-stage-b-02-evidence.tar.gz`, SHA256 `0c7e13d13ab6b1262d2107fec018706c15f705848ef529400a841a198185b1ac`.

