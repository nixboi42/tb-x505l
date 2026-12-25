# TB-X505X display probe 01 — prepared, not deployed

**NOT hardware-tested as a package.** This directory was built and statically checked on the Debian ARM64 VM. The tablet was unavailable and was not contacted. The payload is one reviewed DTB and three Clang 22 no-BTF reference modules. No kernel `Image` or `boot.img` is included.

**Stage A and Stage B are separate. Stage B MUST NOT run until Stage A boots and `11-stage-a-verify.sh` reports `STAGE_A_PASS`.** Keep the currently working kernel Image unchanged. The full Image SHA256 `c62ef2a9c5787e8b14f645bc0ab174b460892e2bbc45190bbd76ca485f76db4b` is FAILED / DO_NOT_DEPLOY even though one copy is under a directory named `known-good`. Do not substitute it or the associated instrumented `msm.ko`.

Stage A changes only `/boot/sdm429-lenovo-tbx505x.dtb` and creates `/etc/modprobe.d/tbx505x-display-probe-01.conf` with `blacklist msm`. It first backs up and hashes the **actual tablet** DTB to `state/stage-a/stock.dtb`. That backup must exist before replacement. Stage B loads five stock dependencies normally with `modprobe`, then the package's UBWC, panel and MSM modules by exact-path `insmod`. The stock `/lib/modules` tree stays intact; no `depmod` is needed for exact-path insertion. Scripts never reboot or unload modules automatically.

Keep the tablet connected to power during the probe. Preserve `state/logs` before any reboot or further change. A blank or unusable screen does not by itself prove that Linux stopped: retain SSH if possible and capture logs. If Stage A fails, stop; do not try Stage B. Read [SAFETY.md](SAFETY.md), [DEPLOY_CHECKLIST.md](DEPLOY_CHECKLIST.md), and [RECOVERY.md](RECOVERY.md) before the hardware session.

## Integrity and evidence

From the package root on the future tablet, run `sha256sum -c SHA256SUMS`. This checks payload, operational scripts, package instructions, manifests and evidence. It deliberately excludes `SHA256SUMS` itself, `VERIFY_REPORT.md`, `tests/` results and future `state/` logs/backups to avoid self-reference and runtime changes. The scripts also check the four payload hashes explicitly and scan for the failed Image/no `Image` or `boot.img` filenames. `SOURCE_MANIFEST.tsv` records the exact VM source of each binary; `evidence/` contains ELF, DTB and provenance details.

The VM PMOS chroot stock DTB hashes to `f1e33bf16e6a35e945ff2bf205817f014208f94598d93600d4c27df8b5ef0637`, but **the tablet's stock DTB hash is unknown**. The Stage A script records and verifies that tablet hash instead of assuming the VM copy is identical. No extra stock DTB backup is written into `/boot`: the audited layout does not prove that a second DTB-named file would be ignored by the boot selector. The verified backup remains in package `state/stage-a/` and should be copied off-tablet before reboot. The script accepts only the audited single-label extlinux layout with `fdtdir /` and flat `/boot/sdm429-lenovo-tbx505x.dtb`; any changed layout blocks installation. The package assumes a separate operator-verified recovery route exists before `--apply`.

## Command sequence after copying to the tablet

The package may be placed at `/root/tbx505x-display-probe-01`; run as root over SSH where possible. No transport operation was performed now.

```sh
cd /root/tbx505x-display-probe-01
sha256sum -c SHA256SUMS
./tablet/00-preflight.sh
./tablet/01-capture-baseline.sh
./tablet/10-stage-a-install-dtb.sh --apply
# Reboot manually, reconnect by SSH, then:
./tablet/11-stage-a-verify.sh
# Only after STAGE_A_PASS:
./tablet/20-stage-b-preflight.sh
./tablet/21-stage-b-native-probe.sh --probe
./tablet/22-stage-b-capture.sh
# Preserve state/logs. If returning to stock while booted:
./tablet/99-rollback.sh --rollback
# Reboot manually, then inspect stock/simpledrm state.
```

The mutation scripts do nothing without their exact action arguments. If the extlinux path, module state, live DT, SSH evidence or hashes differ from expectations, stop and inspect the logs. Do not bypass a failed gate.
