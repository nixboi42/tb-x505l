#!/bin/bash
# Builds a RAM-only rescue boot.img for lk2nd `fastboot boot`: the perf
# "control" kernel + its own initramfs + the live DTB (088cb322), with
# pmos.debug-shell so the initramfs opens a telnet root shell over USB
# (172.16.42.1) instead of booting the root filesystem. Flashes nothing.
set -euo pipefail
T=$(cd "$(dirname "$0")" && pwd)
W=${RESCUE_WORK:-$HOME/rescue-boot}
C=${CONTROL_DIR:-$HOME/perf713-series/control}
mkdir -p "$W"; cd "$W"
(cd "$C" && sha256sum -c --quiet SHA256SUMS)
cp "$C/Image" "$C/initramfs" .
cp "$T/live-088cb322.dtb" dtb
echo "088cb322b015ebd2a854c8713823de429517df567ebcc020b399f040254bfe8c  dtb" | sha256sum -c --quiet
gzip -9n -c Image > Image.gz
cat Image.gz dtb > Image.gz-dtb
CMD="pmos.debug-shell pmos_boot_uuid=<UUID> pmos_root_uuid=<UUID> pmos_rootfsopts=defaults"
mkbootimg --kernel Image.gz-dtb --ramdisk initramfs --cmdline "$CMD" \
  --base 0x80000000 --kernel_offset 0x00008000 --ramdisk_offset 0x01000000 \
  --tags_offset 0x00000100 --pagesize 2048 --header_version 0 -o rescue-boot.img
cp rescue-boot.img "$T/"
sha256sum rescue-boot.img; ls -la rescue-boot.img
zstd -dc initramfs | cpio -i --quiet --to-stdout init_functions.sh | grep -n "debug.shell\|telnetd" | head
