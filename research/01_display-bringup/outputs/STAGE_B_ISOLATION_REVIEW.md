# TB-X505X Stage B Boot-Isolation Review

## Decision

`CURRENT module_blacklist SUITABLE FOR STAGE B: NO`

`modprobe.blacklist=msm,ubwc_config: SUPPORTED_AND_EARLY`

Recommended Stage B isolation is to replace the current kernel-enforced command-line token:

```text
module_blacklist=msm,ubwc_config
```

with the kmod/userspace token:

```text
modprobe.blacklist=msm,ubwc_config
```

on the sole active extlinux `append` line. No initramfs rebuild is required. No tablet file was changed during this review.

## Exact live initramfs audit

- Live image: `/boot/initramfs`.
- SHA256: `9e28c0e0f3f8c121fcb03758c53ab0178a28c09505ab9690fbe0eae235e9af66`.
- Format: gzip-compressed `newc` cpio; uncompressed size reported as 30,380,520 bytes.
- postmarketOS initramfs package: `postmarketos-initramfs-3.12.3-r1`.
- Generator installed on the root filesystem: `postmarketos-mkinitfs-2.11.1-r0`.
- Early shell: BusyBox `ash`; BusyBox version `1.38.0`.
- Embedded module stack: kmod `34.2`; `/usr/bin/modprobe` is a link to the kmod multicall binary.
- Embedded udev: `systemd-udevd-262_rc3-r0`; embedded `udevadm` reports version `262`; `udevd` and `systemd-udevd` resolve to the same multicall binary.
- Embedded binary identities match the live rootfs copies byte-for-byte: kmod `aa3715b1...a930`, libkmod `dd0f6a0b...d1ce`, and udevadm/systemd-udevd `223eecf1...ef3`.
- The initramfs contains no `/etc/modprobe.d`, `/run/modprobe.d`, `/usr/local/lib/modprobe.d`, `/usr/lib/modprobe.d`, or `/lib/modprobe.d` configuration. The rootfs `/etc/modprobe.d` is therefore unavailable when early coldplug runs.

The actual boot sequence is:

1. `/init` mounts proc/sys/dev and parses the kernel command line.
2. Because `/init_2nd.sh` is present in this exact image, the first `jump_init_2nd` immediately executes it.
3. That immediate jump bypasses Stage 1 `setup_mdev` and `load_modules /lib/modules/initramfs.load`. The file `initramfs.load` does contain `msm`, but that explicit `modprobe -a` path is not executed in this image.
4. `/init_2nd.sh` calls `setup_udev` before splash or root mounting.
5. `setup_udev` runs `udevd -d --resolve-names=never`, then `udevadm trigger --type=devices --action=add`, then `udevadm settle`.
6. Embedded `80-drivers.rules` handles any device with `MODALIAS` using `RUN{builtin}+="kmod load"`.
7. For the reviewed MDSS node, alias lookup resolves to stock `msm`; stock `ubwc_config` is an MSM dependency.

This is the exact early-autoload mechanism.

## Why `modprobe.blacklist` is proven early

kmod 34.2 `libkmod-config.c` always parses `/proc/cmdline` while creating a normal kmod context. It recognizes `modprobe.blacklist=`, splits its value on commas, and adds every item to the userspace blacklist. Its own `module-param-kcmdline9` test explicitly verifies that `modprobe.blacklist=foo,bar` becomes two blacklist entries.

systemd-udevd 262 creates its builtin module context with `kmod_new(NULL, NULL)`, which uses the normal configuration and command-line parser. Its `kmod load` builtin calls `module_load_and_warn()`, and that path calls `kmod_module_probe_insert_module()` with `KMOD_PROBE_APPLY_BLACKLIST`. A blacklisted top-level `msm` lookup therefore returns before MSM or its dependency list is inserted. Consequently stock `ubwc_config` is not pulled in through MSM.

The embedded hashes match the live copies to which these exact-version sources apply. Primary source references:

- [kmod v34.2 command-line parser](https://github.com/kmod-project/kmod/blob/v34.2/libkmod/libkmod-config.c)
- [kmod v34.2 blacklist probe semantics](https://github.com/kmod-project/kmod/blob/v34.2/libkmod/libkmod-module.c)
- [systemd v262-rc3 udev kmod builtin](https://github.com/systemd/systemd/blob/v262-rc3/src/udev/udev-builtin-kmod.c)
- [systemd v262-rc3 module loader](https://github.com/systemd/systemd/blob/v262-rc3/src/shared/module-util.c)

Classification: `SUPPORTED_AND_EARLY`.

Important boundary: kmod blacklists normally do not prevent an administrator from explicitly requesting a module unless the caller applies blacklist semantics. The exact current image is safe because the explicit Stage 1 `modprobe -a msm` list is bypassed and early autoload is through udev's blacklist-aware builtin.

## Why exact-path custom `insmod` remains allowed

kmod 34.2's `insmod` implementation creates its context with an empty configuration vector, constructs the module from the supplied path, and calls `kmod_module_insert_module()` directly. It does not consult modprobe blacklist configuration or `modprobe.blacklist=`. The live `/sbin/insmod` is the same kmod 34.2 binary verified above.

Therefore, after the recommended boot, these later exact-path operations are not rejected by the userspace blacklist solely because the internal names are `ubwc_config` and `msm`. Normal kernel ABI, dependency, probe, and hardware failures remain possible.

By contrast, the current kernel source at commit `57ea9b913b941efb86215f9997e13c8ad7172986` checks `module_blacklist` inside `early_mod_check()` against the ELF module's internal name and returns `-EPERM`. It rejects stock and custom modules equally, regardless of path. That is why the current Stage A2 argument cannot remain for Stage B.

No module was inserted to validate this; exact source and binary identity provide the non-destructive proof.

## Other mechanisms

1. **A — `modprobe.blacklist=msm,ubwc_config`: recommended.** Proven by the embedded kmod/udev versions, early enough for the actual coldplug path, one-token boot-config replacement, and compatible with later exact-path `insmod`.
2. **B — explicit initramfs modprobe configuration: valid but second choice.** kmod's default paths include `/etc/modprobe.d` and `/lib/modprobe.d`; an embedded file containing `blacklist msm` and `blacklist ubwc_config` would be honored by the udev builtin while direct `insmod` would remain allowed. It requires generating and validating a new initramfs, so it is more invasive than A.
3. **C — modify the mkinitfs policy to copy the rootfs blacklist: valid in principle but less deterministic.** It still requires an initramfs rebuild, and the current rootfs file contains only `blacklist msm`, so it would also need an explicit UBWC policy decision.
4. **`rd.driver.blacklist=`: NOT_SUPPORTED by this exact path.** It appears neither in kmod 34.2's command-line parser nor systemd-udevd 262's module-loading path. It is commonly associated with other initramfs frameworks, not this postmarketOS image.
5. **`module_blacklist=`: supported and early, but unsuitable.** It is kernel-enforced and blocks the later custom exact-path modules.

Moving, deleting, overwriting, or renaming stock `.ko` files is unnecessary and not recommended.

## Minimum persistent change and offline candidate

System file that must change:

```text
/boot/extlinux/extlinux.conf
```

Only the active append-line token changes. An offline candidate was generated from the exact current file and diffed:

```diff
- module_blacklist=msm,ubwc_config
+ modprobe.blacklist=msm,ubwc_config
```

- Current known-working extlinux SHA256: `e9a8ff2a2c63184fc6f558dc6fa6b5791262da6e72da191bdc7e25557fc4a8ce`.
- Offline candidate SHA256: `9089c6d380235d069ac6a919c0af95e59d335b0e676ec605e6bc220ef36a95e2`.
- Current known-working initramfs SHA256: `9e28c0e0f3f8c121fcb03758c53ab0178a28c09505ab9690fbe0eae235e9af66`.
- Initramfs change required: **NO**.
- Reboot required: **YES**, after a separately approved preparation step.

The existing rootfs `/etc/modprobe.d/tbx505x-display-probe-02.conf` may remain unchanged. It does not block exact-path `insmod`; the command-line kmod blacklist supplies the early `ubwc_config` entry.

## Rollback and preparation requirements

Before any future mutation:

1. Create a new non-overwriting Stage B baseline-preparation state directory.
2. Copy and hash the current extlinux file and the current initramfs; preserve both off-tablet.
3. Verify the current hashes shown above before mutation.
4. Build the candidate beside the live extlinux file, prove that the single token replacement is the only difference, verify candidate hash `9089c6d3...95e2`, atomically install it, and `sync`.
5. Do not alter the DTB, kernel, initramfs, rootfs blacklist, or `/lib/modules`.

Booted rollback is exact: atomically restore the saved Stage A2 extlinux file with SHA256 `e9a8ff2a...a8ce`, `sync`, and reboot only with approval. No initramfs rollback is needed because the recommended method leaves it byte-identical. The stock-DTB rollback `f1e33bf1...0637` remains separately available.

The historical offline-recovery limitation remains; another boot still carries the already accepted recovery risk and requires explicit approval.

## Required Stage B baseline verification

Before any custom module insertion, a fresh boot must satisfy all of the following and end at `STAGE_B_BASELINE_PASS`:

- SSH returns and the kernel is `7.1.3-msm89x7` on `aarch64`.
- Reviewed DTB hash remains `4eeb4cce...634d`.
- Extlinux hash is the verified candidate `9089c6d3...95e2`.
- `/proc/cmdline` contains exactly one `modprobe.blacklist=msm,ubwc_config` and no `module_blacklist=`.
- `/sys/module/kernel/parameters/module_blacklist` is empty, proving the kernel-level insertion ban is gone.
- `msm`, `ubwc_config`, and the custom panel module are absent from `/proc/modules` and `/sys/module`.
- `/dev/dri/card0` remains bound to simple-framebuffer/simpledrm.
- The reviewed MDSS, DSI, INX panel, custom 12 nm PHY, and simple-framebuffer nodes remain live.
- No stock `msm-mdss ... failed with error -22` probe occurs.
- Kernel, initramfs, reviewed DTB, stock rollback DTB, and the complete 780-file module-tree manifest remain unchanged.
- No custom module or stock support dependency is loaded as part of this baseline test.

Direct custom insertion must not be used merely to test blacklist semantics; source inspection already proves it is allowed.

## display-probe-02 review

`PROBE-02 ABI: PASS`

- Patched/traced `msm.ko`: SHA256 `0f7f12dda7d5d8861771b8a9571acf7a59c44d2faae69ba4d232641f7f1b19c3`; ELF64 AArch64; unstripped; vermagic `7.1.3-msm89x7 SMP preempt mod_unload aarch64`; 241 KCFI type-ID symbols; module-init type `0x6fbb3035`; no BTF sections.
- Reference panel: SHA256 `785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6`; same vermagic; no dependencies; KCFI-compatible module-init type `0x6fbb3035`; no BTF sections.
- Reference `ubwc_config.ko`: SHA256 `397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953`; same vermagic; no dependencies; no module-init entry; no BTF sections.
- MSM dependencies: `drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper`.
- Stock support dependency dry-runs resolve only `drm_exec`, `drm_gpuvm`, `gpu-sched`, `mdt_loader`, `cec`, and `drm_display_helper`; they do not pull stock `msm` or `ubwc_config`.

Exact Stage B load order remains:

```text
stock drm_exec
stock drm_gpuvm
stock gpu-sched
stock mdt_loader
stock drm_display_helper (and its stock cec dependency)
-> custom exact-path ubwc_config.ko
-> custom exact-path panel-inx-ili9881c-800p.ko
-> patched/traced exact-path msm.ko
```

Operational warning: the current package `tablet/common.sh` still compares live extlinux against the original Stage A saved hash. It will reject the Stage A2/Stage B-baseline extlinux configuration even though the module ABI is valid. Before any native probe, the control tooling must be revised to require a preserved `STAGE_B_BASELINE_PASS` result and the new cmdline/extlinux invariants. `21-stage-b-native-probe.sh` already has the correct load order, but it must not be run through the stale preflight gate unchanged.

## Required final fields

```text
CURRENT module_blacklist SUITABLE FOR STAGE B:
    NO

EARLY AUTOLOAD MECHANISM:
    postmarketOS Stage 2 systemd-udevd 262 coldplug -> 80-drivers.rules
    -> builtin kmod load -> libkmod 34.2 alias resolution/probe

RECOMMENDED STAGE B ISOLATION:
    replace module_blacklist=msm,ubwc_config with
    modprobe.blacklist=msm,ubwc_config on the sole active append line

WHY STOCK MSM WILL BE BLOCKED:
    libkmod parses the comma-separated cmdline list before udev coldplug;
    udev uses KMOD_PROBE_APPLY_BLACKLIST and stops the msm alias load
    before dependencies are inserted

WHY CUSTOM INSMOD WILL STILL WORK:
    kmod insmod uses an empty config context and direct path insertion;
    the kernel-level module_blacklist will no longer be present

FILES THAT MUST CHANGE:
    system: /boot/extlinux/extlinux.conf only
    control tooling before native Stage B: add/require the new baseline gate;
    do not change any module payload

ROLLBACK:
    restore verified Stage A2 extlinux SHA e9a8ff2a...a8ce atomically,
    sync, and reboot only with approval; initramfs remains unchanged

INITRAMFS CHANGE REQUIRED:
    NO

REBOOT REQUIRED:
    YES

PROBE-02 ABI:
    PASS

STAGE B LOAD ORDER:
    stock support dependencies -> custom ubwc_config -> custom panel
    -> patched/traced msm
```

No boot configuration, initramfs, kernel, DTB, module tree, or loaded-module state was changed during this review. Stage B was not run.
