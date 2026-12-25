#!/bin/sh
set -eu

STATE=/root/tbx505x-display-probe-02/state/stage-a2
CONF=/boot/extlinux/extlinux.conf
TMP=/boot/extlinux/extlinux.conf.stage-a2.tmp
ARG=module_blacklist=msm,ubwc_config
EXPECTED_CONF=d7c10e0534548af23d1c9b237b8b46137834793d1148d709c7a798de01faaa5f
EXPECTED_DTB=4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d
EXPECTED_STOCK=f1e33bf16e6a35e945ff2bf205817f014208f94598d93600d4c27df8b5ef0637

die() { printf 'FAIL: %s\n' "$*" >&2; exit 1; }
hash() { sha256sum "$1" | awk '{print $1}'; }

[ "$(id -u)" = 0 ] || die 'root required'
[ -d "$STATE" ] || die 'Stage A2 state directory absent'
[ ! -e "$STATE/installed.flag" ] || die 'Stage A2 already installed'
[ ! -e "$TMP" ] || die 'temporary extlinux path already exists'
[ "$(hash "$CONF")" = "$EXPECTED_CONF" ] || die 'live extlinux hash changed'
[ "$(hash "$STATE/extlinux.conf.before")" = "$EXPECTED_CONF" ] || die 'extlinux backup hash mismatch'
[ "$(hash /boot/sdm429-lenovo-tbx505x.dtb)" = "$EXPECTED_DTB" ] || die 'active reviewed DTB changed'
[ "$(hash /root/tbx505x-display-probe-02/state/stage-a/stock.dtb)" = "$EXPECTED_STOCK" ] || die 'stock DTB backup changed'
[ "$(grep -Ec '^[[:space:]]*label[[:space:]]+' "$CONF")" = 1 ] || die 'expected exactly one extlinux label'
[ "$(grep -Ec '^[[:space:]]*label[[:space:]]+postmarketOS[[:space:]]*$' "$CONF")" = 1 ] || die 'active label differs'
[ "$(grep -Ec '^[[:space:]]*default[[:space:]]+postmarketOS[[:space:]]*$' "$CONF")" = 1 ] || die 'default label differs'
[ "$(grep -Ec '^[[:space:]]*append[[:space:]]+' "$CONF")" = 1 ] || die 'expected exactly one append line'
if grep -Fq 'module_blacklist=' "$CONF"; then die 'a module_blacklist argument already exists'; fi

date -Iseconds > "$STATE/apply-start.txt"
cp -p "$0" "$STATE/stage-a2-apply.sh"
sha256sum "$STATE/stage-a2-apply.sh" > "$STATE/stage-a2-apply.sha256"
cp -p "$CONF" "$TMP"
sed -i '/^[[:space:]]*append[[:space:]]/s/$/ module_blacklist=msm,ubwc_config/' "$TMP"

[ "$(grep -Fc "$ARG" "$TMP")" = 1 ] || die 'expected argument count is not one'
grep -Eq "^[[:space:]]*append[[:space:]].*[[:space:]]${ARG}$" "$TMP" || die 'argument is not at the end of the sole append line'
sed "s/ ${ARG}$//" "$TMP" | cmp -s - "$CONF" || die 'proposed file differs by more than the intended suffix'
if diff -u "$CONF" "$TMP" > "$STATE/extlinux.diff"; then
    die 'proposed file has no change'
else
    rc=$?
    [ "$rc" = 1 ] || die 'diff failed'
fi
cp -p "$TMP" "$STATE/extlinux.conf.after"
sha256sum "$STATE/extlinux.conf.after" > "$STATE/extlinux-after.sha256"

mv "$TMP" "$CONF"
sync
cmp -s "$CONF" "$STATE/extlinux.conf.after" || die 'installed extlinux file differs from verified proposal'
grep -Eq "^[[:space:]]*append[[:space:]].*[[:space:]]${ARG}$" "$CONF" || die 'installed argument verification failed'
[ "$(hash "$STATE/extlinux.conf.before")" = "$EXPECTED_CONF" ] || die 'backup changed after install'
sha256sum "$CONF" > "$STATE/extlinux-live.sha256.after"
date -Iseconds > "$STATE/apply-end.txt"
printf 'installed\n' > "$STATE/installed.flag"
sync

printf 'STAGE_A2_CONFIG_INSTALLED\n'
cat "$STATE/extlinux.diff"
sha256sum "$STATE/extlinux.conf.before" "$CONF"
