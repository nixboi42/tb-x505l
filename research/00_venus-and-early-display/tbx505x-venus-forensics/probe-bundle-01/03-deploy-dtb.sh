#!/usr/bin/env bash
set -eu

EXPECTED_RELEASE=7.1.3-msm89x7
[[ $(uname -r) == "$EXPECTED_RELEASE" ]] || { printf 'Refusing DTB deployment: wrong kernel release.\n' >&2; exit 2; }
MODEL=$(cat /sys/firmware/devicetree/base/model 2>/dev/null || true)
COMPATIBLE=$(tr '\0' '\n' </sys/firmware/devicetree/base/compatible 2>/dev/null || true)
case "$MODEL $COMPATIBLE" in
    *TB-X505X*|*TB-X505L*|*lenovo,tbx505x*) ;;
    *) printf 'Refusing DTB deployment: device-tree model is not TB-X505X-compatible.\n' >&2; exit 3 ;;
esac

: "${DTB_SOURCE:?Set DTB_SOURCE to the verified patched DTB file}"
: "${DTB_SHA256:?Set DTB_SHA256 to the expected SHA-256}"
: "${DTB_TARGET:?Set DTB_TARGET to the exact regular-file target}"
[[ -f "$DTB_SOURCE" ]] || { printf 'DTB source is not a regular file.\n' >&2; exit 4; }
[[ ! -b "$DTB_TARGET" && ! -c "$DTB_TARGET" ]] || { printf 'Refusing block/character DTB target.\n' >&2; exit 5; }
[[ $(sha256sum "$DTB_SOURCE" | awk '{print $1}') == "$DTB_SHA256" ]] || { printf 'DTB hash mismatch.\n' >&2; exit 6; }

STAMP=$(date +%Y%m%d-%H%M%S)-$$
DTB_BACKUP=${DTB_BACKUP:-"$DTB_TARGET.pre-venus-$STAMP"}
DTB_MANIFEST=${DTB_MANIFEST:-"$DTB_BACKUP.rollback.env"}
[[ ! -e "$DTB_BACKUP" ]] || { printf 'Refusing overwrite of existing backup: %s\n' "$DTB_BACKUP" >&2; exit 7; }
[[ ! -e "$DTB_MANIFEST" ]] || { printf 'Refusing overwrite of existing rollback manifest: %s\n' "$DTB_MANIFEST" >&2; exit 7; }
if [[ -e "$DTB_TARGET" ]]; then cp -p -- "$DTB_TARGET" "$DTB_BACKUP"; fi
install -m 0644 -- "$DTB_SOURCE" "$DTB_TARGET"
[[ $(sha256sum "$DTB_TARGET" | awk '{print $1}') == "$DTB_SHA256" ]] || { printf 'Post-copy DTB hash mismatch.\n' >&2; exit 8; }
printf 'DTB_TARGET=%s\nDTB_BACKUP=%s\nDTB_SHA256=%s\n' "$DTB_TARGET" "$DTB_BACKUP" "$DTB_SHA256" >"$DTB_MANIFEST"
sync
printf 'DTB deployed. target=%s backup=%s manifest=%s\n' "$DTB_TARGET" "$DTB_BACKUP" "$DTB_MANIFEST"
