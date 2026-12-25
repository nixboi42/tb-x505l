#!/bin/sh
set -eu

PKG=/root/tbx505x-display-probe-02
STATE=$PKG/state/stage-b-baseline
CONF=/boot/extlinux/extlinux.conf
TMP=/boot/extlinux/extlinux.conf.stage-b-baseline.tmp
ARCHIVE=/home/user/tbx505x-stage-b-baseline-installed-state.tar.gz
RELEASE=7.1.3-msm89x7
EXPECTED_BEFORE=e9a8ff2a2c63184fc6f558dc6fa6b5791262da6e72da191bdc7e25557fc4a8ce
EXPECTED_AFTER=9089c6d380235d069ac6a919c0af95e59d335b0e676ec605e6bc220ef36a95e2
OLD=module_blacklist=msm,ubwc_config
NEW=modprobe.blacklist=msm,ubwc_config

die() { printf 'FAIL: %s\n' "$*" >&2; exit 1; }
hash() { sha256sum "$1" | awk '{print $1}'; }
loaded() { grep -Eq "^$1[[:space:]]" /proc/modules; }

[ "$(id -u)" = 0 ] || die 'root required'
[ -d "$STATE" ] || die 'Stage B baseline backup state missing'
[ ! -e "$STATE/installed.flag" ] || die 'Stage B baseline already installed'
[ ! -e "$TMP" ] || die 'temporary extlinux path already exists'
[ ! -e "$ARCHIVE" ] || die 'installed-state archive path already exists'
[ "$(hash "$STATE/extlinux.conf.before")" = "$EXPECTED_BEFORE" ] || die 'saved prechange config hash mismatch'
[ "$(hash "$CONF")" = "$EXPECTED_BEFORE" ] || die 'live extlinux changed since backup'
[ "$(grep -Fo "$OLD" "$CONF" | wc -l)" = 1 ] || die 'old token missing or duplicated'
[ "$(grep -Fo "$NEW" "$CONF" | wc -l)" = 0 ] || die 'new token already present'
loaded msm && die 'msm unexpectedly loaded before edit'
loaded ubwc_config && die 'ubwc_config unexpectedly loaded before edit'

date -Iseconds > "$STATE/apply-start.txt"
sed "s/$OLD/$NEW/" "$CONF" > "$TMP"
chown root:root "$TMP"
chmod 0644 "$TMP"
[ "$(hash "$TMP")" = "$EXPECTED_AFTER" ] || die 'candidate hash differs from offline-verified value'
[ "$(grep -Fo "$OLD" "$TMP" | wc -l)" = 0 ] || die 'old token remains in candidate'
[ "$(grep -Fo "$NEW" "$TMP" | wc -l)" = 1 ] || die 'new token absent or duplicated in candidate'
if diff -u "$STATE/extlinux.conf.before" "$TMP" > "$STATE/extlinux.diff"; then
    die 'candidate has no difference'
else
    [ "$?" = 1 ] || die 'diff failed'
fi
cp -p "$TMP" "$STATE/extlinux.conf.after"
sha256sum "$STATE/extlinux.conf.after" > "$STATE/extlinux.after.sha256"
mv "$TMP" "$CONF"
sync

[ "$(hash "$CONF")" = "$EXPECTED_AFTER" ] || die 'installed extlinux hash mismatch'
[ "$(grep -Fo "$OLD" "$CONF" | wc -l)" = 0 ] || die 'old token remains after install'
[ "$(grep -Fo "$NEW" "$CONF" | wc -l)" = 1 ] || die 'new token absent or duplicated after install'
sha256sum \
    /boot/vmlinuz \
    /boot/initramfs \
    /boot/sdm429-lenovo-tbx505x.dtb \
    "$PKG/state/stage-a/stock.dtb" > "$STATE/boot-artifacts.after.sha256"
cmp -s "$STATE/boot-artifacts.before.sha256" "$STATE/boot-artifacts.after.sha256" || die 'boot artifact other than extlinux changed'
find "/lib/modules/$RELEASE" -type f -exec sha256sum {} + | sort > "$STATE/lib-modules.after.sha256"
cmp -s "$STATE/lib-modules.before.sha256" "$STATE/lib-modules.after.sha256" || die '/lib/modules changed'
cat /proc/modules > "$STATE/proc-modules.after-edit"
loaded msm && die 'msm loaded unexpectedly during edit'
loaded ubwc_config && die 'ubwc_config loaded unexpectedly during edit'
date -Iseconds > "$STATE/apply-end.txt"
printf 'STAGE_B_BASELINE_CONFIG_INSTALLED\n' > "$STATE/installed.flag"
sync

tar -C "$PKG" -czf "$ARCHIVE" state/stage-b-baseline state/stage-a/stock.dtb
chown kerem:kerem "$ARCHIVE"
sha256sum "$ARCHIVE"
printf 'STAGE_B_BASELINE_CONFIG_READY_FOR_REBOOT\n'
