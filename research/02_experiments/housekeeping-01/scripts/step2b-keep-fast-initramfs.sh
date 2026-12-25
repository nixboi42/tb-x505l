#!/bin/sh
# Optional, after step 2 (run as root): put back the current fast initramfs
# (sha256 98b44cf9...: stock 3.12.3 archive + fast root lookup in
# init_functions.sh + Goodix v2 module, zstd) over the stock one the upgrade
# regenerated. Safe only while the kernel and modules are unchanged, which
# this checks. The regenerated stock image is kept as initramfs.stock-upgrade.
# Undo: sudo sh step2b-keep-fast-initramfs.sh undo
set -eu
B=/var/backups/housekeeping-20261214
FAST=98b44cf90753ea7b840034dd8f35a4f59ef57712014a32242f15de8d535afd2d
[ "$(id -u)" = 0 ] || { echo "run with sudo"; exit 1; }
cd /boot
chk() { echo "$1  $2" | sha256sum -c - >/dev/null || { echo "hash mismatch: $2"; exit 1; }; }
if [ "${1:-}" = undo ]; then
    [ -e initramfs.stock-upgrade ] || { echo "nothing to undo"; exit 1; }
    cp initramfs.stock-upgrade .initramfs.tmp && sync && mv -f .initramfs.tmp initramfs && sync
    echo "stock initramfs back"; exit 0
fi
chk a9bdef0b8aeb80231576b4859bd80d2fb7a7e0387bb594111309b4cfa5f7022d vmlinuz
chk b815bd3f63ef7f25dbed2b2ec2067aacb21e1e49c0e8d41bda2ba9a0ae1676ab /lib/modules/7.1.3-msm89x7/kernel/drivers/input/touchscreen/goodix_ts.ko.zst
[ "$(sha256sum initramfs | cut -d' ' -f1)" != "$FAST" ] || { echo "fast initramfs already in place"; exit 0; }
t=$(mktemp -d)
tar -xzf "$B/boot.tgz" -C "$t" boot/initramfs
chk "$FAST" "$t/boot/initramfs"
cp -p initramfs initramfs.stock-upgrade
cp "$t/boot/initramfs" .initramfs.tmp; rm -rf "$t"
chk "$FAST" .initramfs.tmp
sync; mv -f .initramfs.tmp initramfs; sync
chk "$FAST" initramfs
echo "fast initramfs restored (stock kept as /boot/initramfs.stock-upgrade)"
