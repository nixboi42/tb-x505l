#!/usr/bin/env bash
set -eu

if [[ ${1:-} != --confirm ]]; then
    printf 'Refusing firmware install: pass --confirm explicitly.\n' >&2
    exit 2
fi

EXPECTED_RELEASE=7.1.3-msm89x7
if [[ $(uname -r) != "$EXPECTED_RELEASE" ]]; then
    printf 'Refusing firmware install: uname -r is %s, expected %s.\n' "$(uname -r)" "$EXPECTED_RELEASE" >&2
    exit 3
fi

MODEL=$(cat /sys/firmware/devicetree/base/model 2>/dev/null || true)
COMPATIBLE=$(tr '\0' '\n' </sys/firmware/devicetree/base/compatible 2>/dev/null || true)
case "$MODEL $COMPATIBLE" in
    *TB-X505X*|*TB-X505L*|*lenovo,tbx505x*) ;;
    *) printf 'Refusing firmware install: device-tree model is not TB-X505X-compatible.\n' >&2; exit 4 ;;
esac

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
FIRMWARE_DIR=${FIRMWARE_DIR:-"$SCRIPT_DIR/../firmware-extracted/2022/linux"}
TARGET_DIR=${TARGET_DIR:-/lib/firmware}
STAMP=$(date +%Y%m%d-%H%M%S)-$$
BACKUP_DIR=${BACKUP_DIR:-/var/backups/venus-install-$STAMP}
if [[ -e "$BACKUP_DIR" ]]; then
    printf 'Refusing install: backup directory already exists: %s\n' "$BACKUP_DIR" >&2
    exit 5
fi

declare -a FILES=(venus.mdt venus.b00 venus.b01 venus.b02 venus.b03 venus.b04)
declare -A HASHES=(
    [venus.mdt]=063fa9f9447ebd4f55453c1765896a5a35185bbdd3c922198afccf39ff0e9909
    [venus.b00]=7afe3ae1fcea0abfbce7e3eda90efed066a463de91d6e5c302f24759ed17508b
    [venus.b01]=59e69a79113e47cb2ff786a78fa0488d1023a9f4f2aed46b85efe20443c0752b
    [venus.b02]=8b08e351bb73ff1252cfe790e9ad55c2ffe98330205c3b61e856f60061fcecae
    [venus.b03]=7456e51558b86b5dbf71a4185f15879182ca899da7a10cc4801c83faa9f407c3
    [venus.b04]=43b09596e1496809aaa964b34c146580f0566c86bc9d7218a1288fd15fb93424
)
declare -A SIZES=([venus.mdt]=6812 [venus.b00]=212 [venus.b01]=6600 [venus.b02]=617460 [venus.b03]=7208 [venus.b04]=32)

for name in "${FILES[@]}"; do
    src="$FIRMWARE_DIR/$name"
    [[ -f "$src" ]] || { printf 'Missing source firmware: %s\n' "$src" >&2; exit 6; }
    [[ $(stat -c %s "$src") == "${SIZES[$name]}" ]] || { printf 'Size mismatch: %s\n' "$src" >&2; exit 7; }
    [[ $(sha256sum "$src" | awk '{print $1}') == "${HASHES[$name]}" ]] || { printf 'Hash mismatch: %s\n' "$src" >&2; exit 8; }
done

mkdir -p "$BACKUP_DIR"
printf 'FIRMWARE_BACKUP_DIR=%s\nTARGET_DIR=%s\nEXPECTED_RELEASE=%s\n' "$BACKUP_DIR" "$TARGET_DIR" "$EXPECTED_RELEASE" >"$BACKUP_DIR/venus-install-manifest.env"
for name in "${FILES[@]}"; do
    dst="$TARGET_DIR/$name"
    if [[ -e "$dst" ]]; then
        [[ ! -b "$dst" && ! -c "$dst" ]] || { printf 'Refusing device target: %s\n' "$dst" >&2; exit 9; }
        cp -p -- "$dst" "$BACKUP_DIR/$name"
        printf 'BACKUP_%s=%s\n' "$name" "$BACKUP_DIR/$name" >>"$BACKUP_DIR/venus-install-manifest.env"
    fi
    install -m 0644 -- "$FIRMWARE_DIR/$name" "$dst"
    printf 'HASH_%s=%s\n' "$name" "${HASHES[$name]}" >>"$BACKUP_DIR/venus-install-manifest.env"
done
sync
printf 'Firmware installed. Backup/manifest: %s\n' "$BACKUP_DIR/venus-install-manifest.env"
