#!/bin/sh
set -eu

IMAGE=/boot/initramfs
TMPDIR_AUDIT=$(mktemp -d /tmp/tbx505x-stage-b-initramfs.XXXXXX)
trap 'rm -rf "$TMPDIR_AUDIT"' EXIT HUP INT TERM
cd "$TMPDIR_AUDIT"

gzip -dc "$IMAGE" | cpio -idm \
    init \
    init_2nd.sh \
    init_functions.sh \
    init_functions_2nd.sh \
    etc/os-release \
    usr/bin/kmod \
    usr/bin/modprobe \
    usr/bin/udevadm \
    usr/bin/udevd \
    usr/lib/libkmod.so.2 \
    usr/lib/libkmod.so.2.5.1 \
    usr/lib/modules/initramfs.load \
    usr/lib/systemd/systemd-udevd \
    usr/lib/udev/rules.d/80-drivers.rules \
    usr/lib/udev/udev.conf

echo '=== IMAGE ==='
sha256sum "$IMAGE"
echo '=== EXTRACTED PATHS ==='
find . -type f -o -type l | sort
echo '=== EXTRACTED HASHES ==='
find . -type f -exec sha256sum {} + | sort -k2
echo '=== LIVE ROOTFS COMPARISON HASHES ==='
sha256sum \
    /usr/bin/kmod \
    /usr/bin/modprobe \
    /usr/bin/udevadm \
    /usr/bin/udevd \
    /usr/lib/libkmod.so.2 \
    /usr/lib/libkmod.so.2.5.1 \
    /usr/lib/systemd/systemd-udevd \
    /usr/lib/udev/rules.d/80-drivers.rules \
    /usr/lib/udev/udev.conf
echo '=== LINKS ==='
ls -l usr/bin/kmod usr/bin/modprobe usr/bin/udevadm usr/bin/udevd usr/lib/libkmod.so.2 usr/lib/systemd/systemd-udevd
echo '=== VERSIONS FROM EXTRACTED EXECUTABLES ==='
./usr/bin/kmod --version 2>&1 || true
./usr/bin/modprobe --version 2>&1 || true
./usr/bin/udevadm --version 2>&1 || true
./usr/lib/systemd/systemd-udevd --version 2>&1 || true
echo '=== KMOD BLACKLIST STRINGS ==='
busybox strings usr/bin/kmod usr/lib/libkmod.so.2.5.1 | grep -Ei 'modprobe\.blacklist|rd\.driver\.blacklist|module_blacklist|blacklist' | sort -u || true
echo '=== INIT ==='
sed -n '1,260p' init
echo '=== INIT_FUNCTIONS ==='
sed -n '1,420p' init_functions.sh
echo '=== INIT_2ND ==='
sed -n '1,320p' init_2nd.sh
echo '=== INIT_FUNCTIONS_2ND ==='
sed -n '1,420p' init_functions_2nd.sh
echo '=== 80-DRIVERS.RULES ==='
cat usr/lib/udev/rules.d/80-drivers.rules
echo '=== UDEV.CONF ==='
cat usr/lib/udev/udev.conf
echo '=== INITRAMFS.LOAD ==='
cat usr/lib/modules/initramfs.load
echo '=== OS-RELEASE ==='
cat etc/os-release
