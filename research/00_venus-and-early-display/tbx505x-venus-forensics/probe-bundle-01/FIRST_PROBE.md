# First Venus probe

This is a controlled first-boot/probe procedure. It does not decode video.

## Before deployment

1. Run the pretest script and save its output directory.
2. Confirm the future artifacts are exact: kernel release `7.1.3-msm89x7`,
   patched TB-X505X DTB hash, `venus.ko` plus dependency closure, and the six
   firmware hashes in `FIRMWARE_MANIFEST.txt`.
3. Record a firmware rollback manifest and keep the stock DTB backup manifest
   produced by `03-deploy-dtb.sh`.
4. Deploy only through the guarded scripts with explicit arguments. Never use
   a block-device DTB target and never run `update-initramfs`.

## Probe boot

1. Boot once with no application workload and no network stream.
2. Wait for normal userspace to settle, then run
   `04-capture-venus-probe.sh`.
3. Do not open a decoder, queue buffers, or run a stress test on this boot.
4. If the device is unstable, stop interacting with it and use
   `05-recovery-capture.sh` after the next successful boot.

## PASS criteria

All of the following must hold:

- The device boots normally with no new panic, watchdog, or repeated reboot.
- The firmware request succeeds for the complete six-file set.
- No new PAS/SCM authentication or IOMMU translation fault appears.
- Venus power/clock/HFI initialization reaches a completed state.
- `venus.ko` and required dependencies are loaded with the expected release.
- At least one expected `/dev/video*` node and, where applicable, media
  topology appear without registration errors.
- The probe capture is saved and the relevant dmesg is clean enough to
  attribute later failures.

## FAIL/STOP criteria

Stop before any decode attempt on a panic, boot loop, watchdog, persistent
HFI timeout, PAS/SCM failure, IOMMU fault, unexplained memory fault, thermal
or power instability, or missing firmware payload. Capture evidence, then
rollback using `06-rollback.sh <firmware-manifest> <dtb-manifest>` if the
failure is attributable to deployment. The second argument is optional when
the DTB was not deployed.
