#!/usr/bin/env bash
# TB-X505X one-shot recovery evidence capture
# Read-only with respect to tablet storage: NO flash/erase/continue/reboot commands.
# Safe to run whether currently in stock fastboot or lk2nd fastboot.

set -u
set -o pipefail

LK2ND="${LK2ND:-/home/parallels/tb-x505l-linux/lk2nd-msm8952.img}"
ROOT="${ROOT:-/home/parallels/.local/var/pmbootstrap/chroot_rootfs_qcom-msm89x7}"
KREL="${KREL:-7.1.3-msm89x7}"
STAMP="$(date +%Y%m%d-%H%M%S)"
OUT="${OUT:-$HOME/tbx505x-recovery-capture-$STAMP}"
mkdir -p "$OUT"

log() { printf '\n[%s] %s\n' "$(date '+%H:%M:%S')" "$*" | tee -a "$OUT/run.log"; }

for c in fastboot sha256sum file strings grep find readelf; do
    command -v "$c" >/dev/null 2>&1 || { echo "Missing required command: $c" >&2; exit 1; }
done

if [[ ! -f "$LK2ND" ]]; then
    echo "lk2nd image not found: $LK2ND" >&2
    exit 1
fi

# ---------- Local/offline evidence ----------
log "Capturing local PMOS boot/module information"
{
    echo "=== DATE ==="
    date -Is
    echo
    echo "=== LK2ND ==="
    ls -l "$LK2ND"
    sha256sum "$LK2ND"
    file "$LK2ND"
    echo
    echo "=== PMOS BOOT TREE ==="
    if [[ -d "$ROOT/boot" ]]; then
        find "$ROOT/boot" -maxdepth 4 -type f -printf '%p\t%s bytes\n' | sort
        echo
        echo "=== EXTLINUX ==="
        cat "$ROOT/boot/extlinux/extlinux.conf" 2>/dev/null || true
        echo
        echo "=== DTBs ==="
        find "$ROOT/boot" -type f -name '*.dtb' -printf '%p\t%s bytes\n' 2>/dev/null | sort
        echo
        echo "=== KERNEL / INITRAMFS ==="
        for f in "$ROOT/boot/vmlinuz" "$ROOT/boot/initramfs"; do
            if [[ -f "$f" ]]; then
                file "$f"
                sha256sum "$f"
            fi
        done
    else
        echo "Missing: $ROOT/boot"
    fi
} > "$OUT/local-boot-info.txt" 2>&1

log "Scanning local module tree for BTF sections"
MODROOT="$ROOT/lib/modules/$KREL"
{
    echo "Module root: $MODROOT"
    if [[ ! -d "$MODROOT" ]]; then
        echo "Module tree missing."
        exit 0
    fi

    total=0
    checked=0
    with_btf=0
    compressed=0

    while IFS= read -r -d '' m; do
        total=$((total+1))
        case "$m" in
            *.ko)
                checked=$((checked+1))
                if readelf -SW "$m" 2>/dev/null | grep -qE '[[:space:]]\.BTF([[:space:]]|$)'; then
                    printf 'BTF\t%s\n' "$m"
                    with_btf=$((with_btf+1))
                else
                    printf 'NO_BTF\t%s\n' "$m"
                fi
                ;;
            *.ko.xz|*.ko.gz|*.ko.zst)
                compressed=$((compressed+1))
                printf 'COMPRESSED_UNCHECKED\t%s\n' "$m"
                ;;
        esac
    done < <(find "$MODROOT" -type f \( -name '*.ko' -o -name '*.ko.xz' -o -name '*.ko.gz' -o -name '*.ko.zst' \) -print0 2>/dev/null)

    echo
    echo "TOTAL=$total"
    echo "UNCOMPRESSED_CHECKED=$checked"
    echo "WITH_BTF=$with_btf"
    echo "COMPRESSED_UNCHECKED=$compressed"
} > "$OUT/module-btf-scan.txt" 2>&1

# ---------- Fastboot helpers ----------
wait_fastboot() {
    local timeout="${1:-20}"
    local i
    for ((i=0; i<timeout*2; i++)); do
        if fastboot devices 2>/dev/null | grep -q '[[:space:]]fastboot$'; then
            return 0
        fi
        sleep 0.5
    done
    return 1
}

get_product() {
    fastboot getvar product 2>&1 | sed -n 's/^(bootloader) product://p' | tail -n1 | tr -d '\r'
}

ensure_lk2nd() {
    if ! wait_fastboot 12; then
        log "No fastboot device found."
        return 1
    fi

    local p
    p="$(get_product || true)"
    log "Current fastboot product: ${p:-unknown}"

    if [[ "$p" == "lk2nd-msm8952" ]]; then
        return 0
    fi

    log "Temporarily booting lk2nd (no flashing)"
    if ! fastboot boot "$LK2ND" >>"$OUT/run.log" 2>&1; then
        log "fastboot boot lk2nd failed"
        return 1
    fi

    if ! wait_fastboot 15; then
        log "lk2nd did not reappear in fastboot"
        return 1
    fi

    p="$(get_product || true)"
    log "After temporary boot, fastboot product: ${p:-unknown}"
    [[ "$p" == "lk2nd-msm8952" ]]
}

# Execute an lk2nd command, reacquiring lk2nd once if USB/device vanished.
run_lk2nd_text() {
    local outfile="$1"; shift
    if "$@" >"$outfile" 2>&1; then
        return 0
    fi

    printf '\n--- first attempt failed; reacquiring lk2nd ---\n' >>"$outfile"
    ensure_lk2nd || return 1
    "$@" >>"$outfile" 2>&1
}

# Run an OEM command that stages data, then fetch it immediately.
stage_and_fetch() {
    local label="$1"
    local dest="$2"
    shift 2

    local cmdlog="$OUT/${label}-command.txt"

    if ! "$@" >"$cmdlog" 2>&1; then
        printf '\nFirst command attempt failed; reacquiring lk2nd...\n' >>"$cmdlog"
        ensure_lk2nd || return 1
        "$@" >>"$cmdlog" 2>&1 || return 1
    fi

    # Fetch immediately; if USB dropped, do NOT re-run a different staging
    # command first because that could overwrite the staged buffer.
    if ! fastboot get_staged "$dest" >>"$cmdlog" 2>&1; then
        printf '\nget_staged failed; attempting one lk2nd reacquire + same stage command again...\n' >>"$cmdlog"
        ensure_lk2nd || return 1
        "$@" >>"$cmdlog" 2>&1 || return 1
        fastboot get_staged "$dest" >>"$cmdlog" 2>&1 || return 1
    fi
}

# ---------- Tablet evidence ----------
log "Ensuring lk2nd fastboot is active"
if ! ensure_lk2nd; then
    log "Could not obtain lk2nd fastboot. Local evidence is still in $OUT"
    exit 2
fi

log "Capturing lk2nd variables/help/regions quickly"
run_lk2nd_text "$OUT/lk2nd-vars.txt" fastboot getvar all || true
run_lk2nd_text "$OUT/lk2nd-help.txt" fastboot oem help || true
run_lk2nd_text "$OUT/ramoops-regions.txt" fastboot oem ramoops regions || true
run_lk2nd_text "$OUT/lk2nd-parsed-cmdline.txt" fastboot oem parsed-cmdline || true

log "Fetching lk2nd log"
stage_and_fetch "lk2nd-log" "$OUT/lk2nd-log.txt" fastboot oem log || true

log "Fetching ramoops console"
stage_and_fetch "ramoops-console" "$OUT/ramoops-console.txt" fastboot oem ramoops console || true

log "Fetching ramoops raw"
stage_and_fetch "ramoops-raw" "$OUT/ramoops-raw.bin" fastboot oem ramoops raw || true

# Do NOT use `oem ramoops dump`: it already returned "Dump corrupted" and
# caused a USB broken pipe on this device. console + raw preserve the useful data.

if [[ -s "$OUT/ramoops-raw.bin" ]]; then
    log "Hashing / extracting raw ramoops"
    {
        ls -lh "$OUT/ramoops-raw.bin"
        sha256sum "$OUT/ramoops-raw.bin"
    } > "$OUT/ramoops-raw-info.txt" 2>&1

    strings -a "$OUT/ramoops-raw.bin" \
        | grep -Ei -B8 -A8 'BPF:|BTF|failed to validate module|module.*BTF|Invalid name|panic|Oops|CFI|BUG:' \
        > "$OUT/ramoops-interesting.txt" 2>/dev/null || true
fi

if [[ -s "$OUT/ramoops-console.txt" ]]; then
    grep -Ei -B8 -A8 'BPF:|BTF|failed to validate module|module.*BTF|Invalid name|panic|Oops|CFI|BUG:' \
        "$OUT/ramoops-console.txt" > "$OUT/console-interesting.txt" 2>/dev/null || true
fi

log "Creating summary"
{
    echo "Capture directory: $OUT"
    echo
    echo "=== FASTBOOT DEVICE ==="
    fastboot devices 2>/dev/null || true
    echo
    echo "=== KEY FILES ==="
    ls -lh "$OUT" 2>/dev/null
    echo
    echo "=== RAMOOPS CONSOLE TAIL ==="
    tail -n 100 "$OUT/ramoops-console.txt" 2>/dev/null || true
    echo
    echo "=== INTERESTING RAMOOPS ==="
    cat "$OUT/ramoops-interesting.txt" 2>/dev/null || \
        cat "$OUT/console-interesting.txt" 2>/dev/null || true
    echo
    echo "=== MODULE BTF SUMMARY ==="
    tail -n 10 "$OUT/module-btf-scan.txt" 2>/dev/null || true
} > "$OUT/SUMMARY.txt" 2>&1

log "DONE. Nothing was flashed/erased/rebooted/continued."
echo
echo "Results:"
echo "  $OUT"
echo
echo "Show the summary with:"
echo "  cat '$OUT/SUMMARY.txt'"
