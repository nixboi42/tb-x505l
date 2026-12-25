#!/bin/sh
set -eu
HERE=$(CDPATH= cd "$(dirname "$0")" && pwd -P)
PKG=$(CDPATH= cd "$HERE/.." && pwd -P)
. "$HERE/common.sh"
if [ "${1:-}" != --rollback ] || [ "$#" -ne 1 ]; then
    printf 'No changes made. This restores the saved stock DTB and removes only this package blacklist.\n'
    printf 'Run %s --rollback on the BOOTED tablet when SSH works.\n' "$0"
    exit 2
fi
need_root
[ -d "$STAGE_A_STATE" ] || die 'Stage A state directory absent'
[ ! -e "$STAGE_A_STATE/rolled-back.flag" ] || die 'rollback already recorded; refusing rerun'
[ -f "$STAGE_A_STATE/stock.dtb" ] || die 'saved stock DTB absent'
[ -f "$STAGE_A_STATE/stock.sha256" ] || die 'saved stock hash absent'
[ "$(cat "$STAGE_A_STATE/active-path.txt")" = "$ACTIVE_DTB" ] || die 'saved active path differs from reviewed flat /boot path'
saved_hash=$(cat "$STAGE_A_STATE/stock.sha256")
printf '%s\n' "$saved_hash" | grep -Eq '^[0-9a-f]{64}$' || die 'invalid saved stock hash'
has_hash "$STAGE_A_STATE/stock.dtb" "$saved_hash" || die 'stock backup hash mismatch'
current_hash=$(file_hash "$ACTIVE_DTB") || die 'current active DTB unreadable'
if [ "$current_hash" != "$EXPECTED_DTB" ] && [ "$current_hash" != "$saved_hash" ]; then die 'active DTB was changed outside this package; refusing overwrite'; fi
[ -f /boot/vmlinuz ] && has_hash /boot/vmlinuz "$(cat "$STAGE_A_STATE/kernel.sha256")" || die 'kernel file changed; inspect before rollback'
if [ -e "$BLACKLIST" ]; then blacklist_is_ours || die 'package blacklist was edited; refusing to alter it'; fi
[ ! -e "$ACTIVE_DTB.rollback-probe-01.tmp" ] || die 'rollback temp path already exists'
[ ! -e "$STAGE_A_STATE/blacklist.removed.conf" ] || die 'saved removed-blacklist path already exists'
cp -p "$STAGE_A_STATE/stock.dtb" "$ACTIVE_DTB.rollback-probe-01.tmp"
has_hash "$ACTIVE_DTB.rollback-probe-01.tmp" "$saved_hash" || die 'temporary restore DTB hash mismatch'
mv "$ACTIVE_DTB.rollback-probe-01.tmp" "$ACTIVE_DTB"
sync
has_hash "$ACTIVE_DTB" "$saved_hash" || die 'restored DTB hash mismatch'
if [ -e "$BLACKLIST" ]; then mv "$BLACKLIST" "$STAGE_A_STATE/blacklist.removed.conf"; fi
sync
[ ! -e "$BLACKLIST" ] || die 'package blacklist remains unexpectedly'
printf 'rolled back\n' > "$STAGE_A_STATE/rolled-back.flag"
printf 'Restored: %s SHA256 %s\n' "$ACTIVE_DTB" "$saved_hash"
printf 'Removed only package blacklist: %s; prior modprobe files were never altered.\n' "$BLACKLIST"
printf 'Kernel Image and /lib/modules unchanged. Any insmod-loaded modules remain until manual reboot.\n'
printf 'ROLLBACK INSTALLED; REBOOT REQUIRED. Do not reboot until logs are preserved.\n'
