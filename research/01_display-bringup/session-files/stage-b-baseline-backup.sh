#!/bin/sh
set -eu

PKG=/root/tbx505x-display-probe-02
STATE=$PKG/state/stage-b-baseline
CONF=/boot/extlinux/extlinux.conf
ARCHIVE=/home/user/tbx505x-stage-b-baseline-backup-before-edit.tar.gz
RELEASE=7.1.3-msm89x7
EXPECTED_CONF=e9a8ff2a2c63184fc6f558dc6fa6b5791262da6e72da191bdc7e25557fc4a8ce
EXPECTED_DTB=4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d
EXPECTED_INITRAMFS=9e28c0e0f3f8c121fcb03758c53ab0178a28c09505ab9690fbe0eae235e9af66
EXPECTED_KERNEL=a9bdef0b8aeb80231576b4859bd80d2fb7a7e0387bb594111309b4cfa5f7022d
EXPECTED_STOCK=f1e33bf16e6a35e945ff2bf205817f014208f94598d93600d4c27df8b5ef0637
OLD=module_blacklist=msm,ubwc_config
NEW=modprobe.blacklist=msm,ubwc_config

die() { printf 'FAIL: %s\n' "$*" >&2; exit 1; }
hash() { sha256sum "$1" | awk '{print $1}'; }
loaded() { grep -Eq "^$1[[:space:]]" /proc/modules; }

[ "$(id -u)" = 0 ] || die 'root required'
[ ! -e "$STATE" ] || die 'non-overwriting Stage B baseline state already exists'
[ ! -e "$ARCHIVE" ] || die 'backup archive path already exists'
[ "$(uname -r)" = "$RELEASE" ] || die 'kernel release mismatch'
[ "$(uname -m)" = aarch64 ] || die 'architecture mismatch'
[ "$(hash "$CONF")" = "$EXPECTED_CONF" ] || die 'extlinux prechange hash mismatch'
[ "$(hash /boot/sdm429-lenovo-tbx505x.dtb)" = "$EXPECTED_DTB" ] || die 'reviewed DTB mismatch'
[ "$(hash /boot/initramfs)" = "$EXPECTED_INITRAMFS" ] || die 'initramfs mismatch'
[ "$(hash /boot/vmlinuz)" = "$EXPECTED_KERNEL" ] || die 'kernel file mismatch'
[ "$(hash "$PKG/state/stage-a/stock.dtb")" = "$EXPECTED_STOCK" ] || die 'stock DTB backup mismatch'
[ "$(grep -Fo "$OLD" /proc/cmdline | wc -l)" = 1 ] || die 'live kernel blacklist missing or duplicated'
[ "$(grep -Fo "$OLD" "$CONF" | wc -l)" = 1 ] || die 'extlinux old token missing or duplicated'
[ "$(grep -Fo "$NEW" "$CONF" | wc -l)" = 0 ] || die 'extlinux already contains new token'
loaded msm && die 'msm unexpectedly loaded'
loaded ubwc_config && die 'ubwc_config unexpectedly loaded'
[ -e /dev/dri/card0 ] || die 'card0 absent'
case "$(readlink /sys/class/drm/card0/device/driver 2>/dev/null || true)" in
    *simple-framebuffer*|*simpledrm*) ;;
    *) die 'card0 is not simpledrm/simple-framebuffer' ;;
esac

mkdir "$STATE"
date -Iseconds > "$STATE/backup-start.txt"
cp -p "$CONF" "$STATE/extlinux.conf.before"
sha256sum "$STATE/extlinux.conf.before" > "$STATE/extlinux.before.sha256"
cat /proc/cmdline > "$STATE/cmdline.before"
cat /proc/sys/kernel/random/boot_id > "$STATE/boot-id.before"
uname -a > "$STATE/uname.before"
cat /proc/modules > "$STATE/proc-modules.before"
lsmod > "$STATE/lsmod.before"
ls -la /dev/dri > "$STATE/dev-dri.before" 2>&1
ls -lR /sys/class/drm > "$STATE/sys-class-drm.before" 2>&1
readlink /sys/class/drm/card0/device/driver > "$STATE/card0-driver.before"
cat /etc/modprobe.d/tbx505x-display-probe-02.conf > "$STATE/rootfs-blacklist.before"
sha256sum \
    /boot/vmlinuz \
    /boot/initramfs \
    /boot/sdm429-lenovo-tbx505x.dtb \
    "$PKG/state/stage-a/stock.dtb" > "$STATE/boot-artifacts.before.sha256"
find "/lib/modules/$RELEASE" -type f -exec sha256sum {} + | sort > "$STATE/lib-modules.before.sha256"
find "/lib/modules/$RELEASE" -type f | sort > "$STATE/lib-modules.paths.before"
date -Iseconds > "$STATE/backup-end.txt"
printf 'PRECHANGE_VERIFIED\n' > "$STATE/prechange-verdict.txt"
sync

tar -C "$PKG" -czf "$ARCHIVE" state/stage-b-baseline state/stage-a/stock.dtb
chown kerem:kerem "$ARCHIVE"
sha256sum "$ARCHIVE"
printf 'STAGE_B_BASELINE_BACKUP_READY\n'
