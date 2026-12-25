#!/bin/sh
set -eu
HERE=$(CDPATH= cd "$(dirname "$0")" && pwd -P)
PKG=$(CDPATH= cd "$HERE/.." && pwd -P)
. "$HERE/common.sh"
if [ "${1:-}" != --apply ] || [ "$#" -ne 1 ]; then
    printf 'No changes made. This installs ONLY the reviewed DTB and a dedicated msm blacklist.\n'
    printf 'Run %s --apply after reading README and confirming a rescue route.\n' "$0"
    exit 2
fi
need_root
"$HERE/00-preflight.sh" || die 'preflight failed; no installation started'
verify_payload_hashes || die 'payload hash mismatch'
verify_package_sums >/dev/null || die 'package checksum mismatch'
no_forbidden_payload || die 'forbidden Image/boot.img or failed hash in package'
check_extlinux || die 'active flat /boot DTB layout not established'
[ -d /etc/modprobe.d ] || die '/etc/modprobe.d absent'
[ ! -e "$BLACKLIST" ] || die 'dedicated blacklist path already exists; refusing overwrite'
[ ! -e "$STAGE_A_STATE" ] || die 'Stage A state already exists; refusing rerun or overwrite'
[ ! -e "$ACTIVE_DTB.probe-02.tmp" ] || die 'package DTB temp path already exists'
[ -r /proc/sys/kernel/random/boot_id ] || die 'boot ID unavailable'
current_hash=$(file_hash "$ACTIVE_DTB") || die 'cannot hash current active DTB'
[ "$current_hash" != "$EXPECTED_DTB" ] || die 'reviewed DTB already installed; refusing to replace it again'
need_tool cp; need_tool mv; need_tool sync
"$HERE/90-capture-everything.sh" || die 'baseline capture failed before installation'
mkdir -p "$PKG/state"
mkdir "$STAGE_A_STATE"
mkdir "$STAGE_A_STATE/modprobe-d-before"
cp -p "$ACTIVE_DTB" "$STAGE_A_STATE/stock.dtb"
has_hash "$STAGE_A_STATE/stock.dtb" "$current_hash" || die 'stock DTB backup verification failed'
printf '%s\n' "$current_hash" > "$STAGE_A_STATE/stock.sha256"
printf '%s\n' "$ACTIVE_DTB" > "$STAGE_A_STATE/active-path.txt"
file_hash /boot/vmlinuz > "$STAGE_A_STATE/kernel.sha256"
cp -p /boot/extlinux/extlinux.conf "$STAGE_A_STATE/extlinux.conf"
file_hash /boot/extlinux/extlinux.conf > "$STAGE_A_STATE/extlinux.sha256"
has_hash "$STAGE_A_STATE/extlinux.conf" "$(cat "$STAGE_A_STATE/extlinux.sha256")" || die 'extlinux evidence copy verification failed'
cat /proc/sys/kernel/random/boot_id > "$STAGE_A_STATE/boot-id-before"
for f in /etc/modprobe.d/*.conf; do
    [ -f "$f" ] || continue
    if grep -Eq '(^|[[:space:]])(blacklist|install|options)[[:space:]]+msm([[:space:]]|$)' "$f"; then
        cp -p "$f" "$STAGE_A_STATE/modprobe-d-before/$(basename "$f")"
    fi
done
printf 'blacklist msm\n' > "$BLACKLIST"
blacklist_is_ours || die 'dedicated blacklist verification failed; use rollback before proceeding'
cp -p "$PKG/payload/dtb/sdm429-lenovo-tbx505x.dtb" "$ACTIVE_DTB.probe-02.tmp"
has_hash "$ACTIVE_DTB.probe-02.tmp" "$EXPECTED_DTB" || die 'staged DTB hash mismatch; use rollback'
mv "$ACTIVE_DTB.probe-02.tmp" "$ACTIVE_DTB"
sync
has_hash "$ACTIVE_DTB" "$EXPECTED_DTB" || die 'installed DTB hash mismatch; use rollback'
has_hash "$STAGE_A_STATE/stock.dtb" "$current_hash" || die 'rollback DTB backup changed; use rollback'
printf 'installed\n' > "$STAGE_A_STATE/installed.flag"
printf 'Changed: %s (saved stock SHA256 %s at %s/stock.dtb)\n' "$ACTIVE_DTB" "$current_hash" "$STAGE_A_STATE"
printf 'Created: %s\n' "$BLACKLIST"
printf 'Kernel Image and /lib/modules were not touched.\n'
printf 'STAGE A INSTALLED; REBOOT REQUIRED; DO NOT RUN STAGE B YET\n'
