#!/usr/bin/env bash
set -eu

MANIFEST=${1:-}
[[ -f "$MANIFEST" ]] || { printf 'Usage: %s /path/to/venus-install-manifest.env\n' "$0" >&2; exit 2; }
DTB_MANIFEST=${2:-}
get_value() { sed -n "s/^$1=//p" "$MANIFEST" | head -n1; }
get_dtb_value() { [[ -n "$DTB_MANIFEST" ]] || return 0; sed -n "s/^$1=//p" "$DTB_MANIFEST" | head -n1; }

BACKUP_DIR=$(get_value FIRMWARE_BACKUP_DIR)
TARGET_DIR=$(get_value TARGET_DIR)
[[ -n "$BACKUP_DIR" && -d "$BACKUP_DIR" ]] || { printf 'Invalid firmware backup directory.\n' >&2; exit 3; }
[[ -n "$TARGET_DIR" && -d "$TARGET_DIR" ]] || { printf 'Invalid firmware target directory.\n' >&2; exit 4; }

declare -a FILES=(venus.mdt venus.b00 venus.b01 venus.b02 venus.b03 venus.b04)
for name in "${FILES[@]}"; do
    backup=$(get_value "BACKUP_$name")
    expected=$(get_value "HASH_$name")
    [[ -n "$backup" && -n "$expected" ]] || { printf 'No complete rollback record for %s.\n' "$name" >&2; exit 5; }
    if [[ "$backup" != ABSENT ]]; then
        [[ -f "$backup" && $(sha256sum "$backup" | awk '{print $1}') == "$expected" ]] || { printf 'Backup hash mismatch for %s.\n' "$name" >&2; exit 6; }
    fi
done

if [[ -n "$DTB_MANIFEST" ]]; then
    [[ -f "$DTB_MANIFEST" ]] || { printf 'DTB rollback manifest not found.\n' >&2; exit 7; }
fi
DTB_TARGET=$(get_dtb_value DTB_TARGET)
DTB_BACKUP=$(get_dtb_value DTB_BACKUP)
if [[ -n "$DTB_TARGET" || -n "$DTB_BACKUP" ]]; then
    [[ -n "$DTB_TARGET" && -n "$DTB_BACKUP" && -f "$DTB_BACKUP" ]] || { printf 'Incomplete DTB rollback record.\n' >&2; exit 8; }
    [[ ! -b "$DTB_TARGET" && ! -c "$DTB_TARGET" ]] || { printf 'Refusing block/character DTB target.\n' >&2; exit 9; }
fi

for name in "${FILES[@]}"; do
    backup=$(get_value "BACKUP_$name")
    if [[ "$backup" == ABSENT ]]; then
        target="$TARGET_DIR/$name"
        [[ ! -b "$target" && ! -c "$target" ]] || { printf 'Refusing device target: %s\n' "$target" >&2; exit 10; }
        if [[ -e "$target" ]]; then
            [[ $(sha256sum "$target" | awk '{print $1}') == "$(get_value "HASH_$name")" ]] || { printf 'Refusing to remove changed target: %s\n' "$target" >&2; exit 11; }
            rm -f -- "$target"
        fi
    else
        install -m 0644 -- "$backup" "$TARGET_DIR/$name"
    fi
done
if [[ -n "$DTB_TARGET" ]]; then
    install -m 0644 -- "$DTB_BACKUP" "$DTB_TARGET"
fi
sync
printf 'Rollback completed from %s. Unrelated firmware was not removed.\n' "$MANIFEST"
