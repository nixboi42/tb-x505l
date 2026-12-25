#!/bin/sh
# Shared read-only checks. Sourced by the entry-point scripts.
EXPECTED_RELEASE=7.1.3-msm89x7
EXPECTED_DTB=4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d
EXPECTED_MSM=0f7f12dda7d5d8861771b8a9571acf7a59c44d2faae69ba4d232641f7f1b19c3
EXPECTED_PANEL=785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6
EXPECTED_UBWC=397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953
FAILED_IMAGE=c62ef2a9c5787e8b14f645bc0ab174b460892e2bbc45190bbd76ca485f76db4b
ACTIVE_DTB=/boot/sdm429-lenovo-tbx505x.dtb
BLACKLIST=/etc/modprobe.d/tbx505x-display-probe-02.conf
STAGE_A_STATE=$PKG/state/stage-a
STAGE_B_KMOD_TOKEN=modprobe.blacklist=msm,ubwc_config
STAGE_B_KERNEL_TOKEN=module_blacklist=msm,ubwc_config

pass() { printf 'PASS: %s\n' "$*"; }
warn() { printf 'WARN: %s\n' "$*"; }
fail() { printf 'FAIL: %s\n' "$*" >&2; }
die() { fail "$*"; exit 1; }
need_root() { [ "$(id -u)" = 0 ] || die 'root is required for this action'; }
need_tool() { command -v "$1" >/dev/null 2>&1 || die "required tool missing: $1"; }
file_hash() {
    [ -f "$1" ] || return 1
    hash_line=$(sha256sum "$1") || return 1
    printf '%s\n' "${hash_line%% *}"
}
has_hash() { [ "$(file_hash "$1")" = "$2" ]; }
module_loaded() { awk -v n="$1" '$1 == n { found=1 } END { exit !found }' /proc/modules; }
cmdline_token_count() {
    awk -v wanted="$1" '{ for (i = 1; i <= NF; i++) if ($i == wanted) count++ } END { print count + 0 }' /proc/cmdline
}
compatible_has() { [ -r /proc/device-tree/compatible ] && tr '\000' '\n' < /proc/device-tree/compatible | grep -Fxq "$1"; }
node_compatible() { [ -r "$1/compatible" ] && tr '\000' '\n' < "$1/compatible" | grep -Fxq "$2"; }
node_okay() { [ -r "$1/status" ] && [ "$(tr -d '\000' < "$1/status")" = okay ]; }
check_live_display_nodes() {
    dt=/proc/device-tree
    node_compatible "$dt/soc@0/display-subsystem@1a00000" qcom,mdss || return 1
    node_okay "$dt/soc@0/display-subsystem@1a00000" || return 1
    node_compatible "$dt/soc@0/display-subsystem@1a00000/dsi@1a94000" qcom,mdss-dsi-ctrl || return 1
    node_okay "$dt/soc@0/display-subsystem@1a00000/dsi@1a94000" || return 1
    node_compatible "$dt/soc@0/display-subsystem@1a00000/dsi@1a94000/panel@0" inx,ili9881c-800p || return 1
    node_compatible "$dt/soc@0/display-subsystem@1a00000/phy@1a94400" qcom,dsi-phy-12nm || return 1
    node_okay "$dt/soc@0/display-subsystem@1a00000/phy@1a94400" || return 1
    node_compatible "$dt/chosen/framebuffer@90001000" simple-framebuffer || return 1
}
check_simpledrm() {
    [ -e /dev/dri/card0 ] || return 1
    drv=$(readlink /sys/class/drm/card0/device/driver 2>/dev/null || true)
    case "$drv" in *simple-framebuffer*|*simpledrm*) return 0;; esac
    [ -r /sys/class/drm/card0/device/uevent ] && grep -Eq '^DRIVER=(simple-framebuffer|simpledrm)$' /sys/class/drm/card0/device/uevent
}
check_extlinux() {
    [ -r /boot/extlinux/extlinux.conf ] || return 1
    [ "$(grep -Ec '^[[:space:]]*label[[:space:]]+' /boot/extlinux/extlinux.conf)" = 1 ] || return 1
    grep -Eq '^[[:space:]]*fdtdir[[:space:]]+/$' /boot/extlinux/extlinux.conf || return 1
    grep -Eq '^[[:space:]]*kernel[[:space:]]+/vmlinuz$' /boot/extlinux/extlinux.conf || return 1
    if grep -Eq '^[[:space:]]*fdt[[:space:]]+' /boot/extlinux/extlinux.conf; then return 1; fi
    [ -f "$ACTIVE_DTB" ] && [ -f /boot/vmlinuz ]
}
verify_payload_hashes() {
    has_hash "$PKG/payload/dtb/sdm429-lenovo-tbx505x.dtb" "$EXPECTED_DTB" || return 1
    has_hash "$PKG/payload/modules/msm.ko" "$EXPECTED_MSM" || return 1
    has_hash "$PKG/payload/modules/panel-inx-ili9881c-800p.ko" "$EXPECTED_PANEL" || return 1
    has_hash "$PKG/payload/modules/ubwc_config.ko" "$EXPECTED_UBWC" || return 1
}
verify_package_sums() { (cd "$PKG" && sha256sum -c SHA256SUMS); }
verify_msm_abi_evidence() {
    metadata=$PKG/evidence/module-metadata.txt
    notes=$PKG/evidence/abi-notes.txt
    [ -r "$metadata" ] && [ -r "$notes" ] || return 1
    msm_metadata=$(awk '
        /^FILE=payload\/modules\/msm\.ko$/ { inside=1 }
        inside { print }
        inside && /^$/ { exit }
    ' "$metadata") || return 1
    printf '%s\n' "$msm_metadata" | grep -Fxq "SHA256=$EXPECTED_MSM" || return 1
    printf '%s\n' "$msm_metadata" | grep -Fxq 'NAME=msm' || return 1
    printf '%s\n' "$msm_metadata" | grep -Fxq 'VERMAGIC=7.1.3-msm89x7 SMP preempt mod_unload aarch64' || return 1
    printf '%s\n' "$msm_metadata" | grep -Fxq 'BTF_SECTIONS=none' || return 1
    printf '%s\n' "$msm_metadata" | grep -Fxq 'KCFI_TYPEID_SYMBOLS=241' || return 1
    printf '%s\n' "$msm_metadata" | grep -Fxq 'MODULE_INIT_TYPEID=0x6fbb3035' || return 1
    grep -Fxq 'Static/live ABI gate: PASS. Runtime insertion itself has not been attempted.' "$notes"
}
no_forbidden_payload() {
    if find "$PKG" \( -name Image -o -name boot.img \) -print | grep -q .; then return 1; fi
    if find "$PKG" -type l -print | grep -q .; then return 1; fi
    if find "$PKG" -type f -exec sha256sum '{}' ';' | grep -q "^$FAILED_IMAGE "; then return 1; fi
}
blacklist_is_ours() { [ -f "$BLACKLIST" ] && [ "$(cat "$BLACKLIST")" = 'blacklist msm' ]; }
stage_bad() { fail "$*"; STAGE_A_VERDICT=STAGE_A_FAIL; }
stage_uncertain() { warn "$*"; [ "$STAGE_A_VERDICT" = STAGE_A_FAIL ] || STAGE_A_VERDICT=STAGE_A_INCONCLUSIVE; }
check_stage_a_state() {
    STAGE_A_VERDICT=STAGE_A_PASS
    [ -f "$STAGE_A_STATE/installed.flag" ] || stage_bad 'package Stage A installed marker absent'
    [ -f "$STAGE_A_STATE/stock.dtb" ] || stage_bad 'stock DTB backup absent'
    [ -f "$STAGE_A_STATE/stock.sha256" ] || stage_bad 'stock backup hash metadata absent'
    if [ -f "$STAGE_A_STATE/stock.dtb" ] && [ -f "$STAGE_A_STATE/stock.sha256" ]; then
        saved_hash=$(cat "$STAGE_A_STATE/stock.sha256")
        has_hash "$STAGE_A_STATE/stock.dtb" "$saved_hash" || stage_bad 'stock backup hash mismatch'
    fi
    check_extlinux || stage_bad 'flat /boot fdtdir layout differs from audited layout'
    compatible_has lenovo,tbx505x || stage_bad 'live lenovo,tbx505x compatible absent'
    compatible_has qcom,sdm429 || stage_bad 'live qcom,sdm429 compatible absent'
    if [ -r /proc/device-tree/model ]; then
        [ "$(tr -d '\000' < /proc/device-tree/model)" = 'Lenovo Tab M10 HD' ] || stage_bad 'live model differs'
    else stage_uncertain 'live model not readable'; fi
    [ "$(uname -r)" = "$EXPECTED_RELEASE" ] || stage_bad 'kernel release changed'
    if [ -f "$STAGE_A_STATE/kernel.sha256" ]; then
        has_hash /boot/vmlinuz "$(cat "$STAGE_A_STATE/kernel.sha256")" || stage_bad 'boot kernel file hash changed'
    else stage_bad 'saved boot kernel hash absent'; fi
    if [ -f "$STAGE_A_STATE/extlinux.sha256" ] && [ -f "$STAGE_A_STATE/extlinux.conf" ]; then
        has_hash "$STAGE_A_STATE/extlinux.conf" "$(cat "$STAGE_A_STATE/extlinux.sha256")" || stage_bad 'saved extlinux evidence hash mismatch'
        has_hash /boot/extlinux/extlinux.conf "$(cat "$STAGE_A_STATE/extlinux.sha256")" || stage_bad 'extlinux configuration changed'
    else stage_bad 'saved extlinux evidence absent'; fi
    has_hash "$ACTIVE_DTB" "$EXPECTED_DTB" || stage_bad 'reviewed DTB not at active flat path'
    blacklist_is_ours || stage_bad 'package msm blacklist absent or modified'
    module_loaded msm && stage_bad 'msm is loaded' || :
    if ! check_simpledrm; then stage_uncertain 'card0 simpledrm driver not proven by sysfs'; fi
    if ! check_live_display_nodes; then stage_bad 'expected live MDSS/DSI0/panel/12nm PHY/simplefb nodes absent'; fi
    if [ -f "$STAGE_A_STATE/boot-id-before" ] && [ -r /proc/sys/kernel/random/boot_id ]; then
        [ "$(cat "$STAGE_A_STATE/boot-id-before")" != "$(cat /proc/sys/kernel/random/boot_id)" ] || stage_uncertain 'reboot since install not proven'
    else stage_uncertain 'boot ID evidence missing'; fi
    [ -n "${SSH_CONNECTION:-}${SSH_CLIENT:-}" ] || stage_uncertain 'SSH session context not visible; run via SSH to prove reachability'
    printf '%s\n' "$STAGE_A_VERDICT"
    case "$STAGE_A_VERDICT" in STAGE_A_PASS) return 0;; STAGE_A_INCONCLUSIVE) return 2;; *) return 1;; esac
}
stage_b_bad() { fail "$*"; STAGE_B_VERDICT=STAGE_B_BASELINE_FAIL; }
check_stage_b_baseline() {
    STAGE_B_VERDICT=STAGE_B_BASELINE_PASS
    check_extlinux || stage_b_bad 'flat /boot fdtdir layout differs from audited layout'
    compatible_has lenovo,tbx505x || stage_b_bad 'live lenovo,tbx505x compatible absent'
    compatible_has qcom,sdm429 || stage_b_bad 'live qcom,sdm429 compatible absent'
    if [ -r /proc/device-tree/model ]; then
        [ "$(tr -d '\000' < /proc/device-tree/model)" = 'Lenovo Tab M10 HD' ] || stage_b_bad 'live model differs'
    else
        stage_b_bad 'live model not readable'
    fi
    [ "$(uname -r)" = "$EXPECTED_RELEASE" ] || stage_b_bad 'kernel release changed'
    [ "$(uname -m)" = aarch64 ] || stage_b_bad 'kernel architecture is not aarch64'
    has_hash "$ACTIVE_DTB" "$EXPECTED_DTB" || stage_b_bad 'reviewed DTB not at active flat path'
    [ "$(cmdline_token_count "$STAGE_B_KMOD_TOKEN")" = 1 ] || stage_b_bad 'kmod blacklist token missing or duplicated'
    [ "$(cmdline_token_count "$STAGE_B_KERNEL_TOKEN")" = 0 ] || stage_b_bad 'kernel module_blacklist token remains'
    if [ -r /sys/module/kernel/parameters/module_blacklist ]; then
        kernel_blacklist=$(tr -d '\n' < /sys/module/kernel/parameters/module_blacklist)
        case "$kernel_blacklist" in ''|'(null)') : ;; *) stage_b_bad 'kernel module_blacklist parameter is active' ;; esac
    else
        stage_b_bad 'kernel module_blacklist parameter is unreadable'
    fi
    if command -v modprobe >/dev/null 2>&1 && modprobe_config=$(modprobe -c 2>/dev/null); then
        printf '%s\n' "$modprobe_config" | grep -Fxq 'blacklist msm' || stage_b_bad 'effective kmod configuration does not blacklist msm'
        printf '%s\n' "$modprobe_config" | grep -Fxq 'blacklist ubwc_config' || stage_b_bad 'effective kmod configuration does not blacklist ubwc_config'
    else
        stage_b_bad 'effective kmod blacklist configuration is unreadable'
    fi
    module_loaded msm && stage_b_bad 'msm is loaded' || :
    module_loaded ubwc_config && stage_b_bad 'ubwc_config is loaded' || :
    module_loaded panel_inx_ili9881c_800p && stage_b_bad 'custom panel is loaded' || :
    check_simpledrm || stage_b_bad 'card0 simpledrm driver not proven by sysfs'
    check_live_display_nodes || stage_b_bad 'expected live MDSS/DSI0/panel/12nm PHY/simplefb nodes absent'
    if dmesg_text=$(dmesg 2>/dev/null); then
        printf '%s\n' "$dmesg_text" | grep -Fq 'msm-mdss 1a00000.display-subsystem' && stage_b_bad 'stock msm-mdss probe occurred' || :
        printf '%s\n' "$dmesg_text" | grep -Fq 'probe with driver msm-mdss failed with error -22' && stage_b_bad 'stock msm-mdss -22 probe failure occurred' || :
    else
        stage_b_bad 'kernel log is unreadable; stock msm-mdss probe absence cannot be proven'
    fi
    printf '%s\n' "$STAGE_B_VERDICT"
    [ "$STAGE_B_VERDICT" = STAGE_B_BASELINE_PASS ]
}
