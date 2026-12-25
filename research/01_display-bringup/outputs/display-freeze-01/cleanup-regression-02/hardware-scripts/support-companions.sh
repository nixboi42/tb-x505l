#!/bin/sh
set -eu
ROOT=/root/tbx505x-post-phy-subtract-02
STATE=$ROOT/state
PKROOT=/root/tbx505x-post-phy-subtract-02
PKG=$PKROOT/package
loaded() { grep -Eq "^$1[[:space:]]" /proc/modules; }
guard() {
    [ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$STATE/expected-boot-id")" ]
    [ ! -e "$STATE/msm-attempted.flag" ]
    ! loaded msm
    [ -c /dev/dri/card0 ]
    case "$(readlink /sys/class/drm/card0/device/driver)" in *simple-framebuffer*|*simpledrm*) :;; *) exit 1;; esac
}
guard
[ ! -e "$STATE/logger-confirmed.flag" ]
(set -C; date -Iseconds > "$STATE/logger-confirmed.flag")
grep -q POST_PHY_SUBTRACT02_FRESH_BASELINE_PACKAGE_ABI_PASS "$STATE/baseline-pass.flag"
[ "$(modinfo -F depends "$PKG/payload/modules/msm.ko")" = 'drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper' ]
for dep in drm_exec drm_gpuvm gpu-sched mdt_loader drm_display_helper; do
    guard; ! loaded ubwc_config
    safe=$(printf '%s' "$dep" | tr '-' '_')
    [ ! -e "$STATE/dep-$safe-attempted.flag" ]
    (set -C; date -Iseconds > "$STATE/dep-$safe-attempted.flag")
    printf 'SUPPORT_START %s ' "$dep"; date -Iseconds
    if loaded "$safe"; then rc=0; else
        if modprobe "$dep" > "$STATE/dep-$safe-output.txt" 2>&1; then rc=0; else rc=$?; fi
    fi
    printf '%s\n' "$rc" > "$STATE/dep-$safe.rc"
    printf 'SUPPORT_END %s rc=%s\n' "$dep" "$rc"
    cat /proc/modules | tee "$STATE/modules-after-$safe.txt"
    guard; ! loaded ubwc_config; [ "$rc" = 0 ]
done
for name in ubwc_config panel-inx-ili9881c-800p; do
    guard
    case "$name" in
        ubwc_config) hash=397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953; ! loaded ubwc_config;;
        *) hash=785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6; loaded ubwc_config; ! loaded panel_inx_ili9881c_800p;;
    esac
    [ "$(sha256sum "$PKG/payload/modules/$name.ko" | cut -d ' ' -f1)" = "$hash" ]
    [ ! -e "$STATE/$name-attempted.flag" ]
    (set -C; date -Iseconds > "$STATE/$name-attempted.flag")
    printf 'COMPANION_START %s ' "$name"; date -Iseconds
    if insmod "$PKG/payload/modules/$name.ko" > "$STATE/$name-output.txt" 2>&1; then rc=0; else rc=$?; fi
    printf '%s\n' "$rc" > "$STATE/$name.rc"
    printf 'COMPANION_END %s rc=%s\n' "$name" "$rc"
    cat "$STATE/$name-output.txt"
    cat /proc/modules | tee "$STATE/modules-after-$name.txt"
    dmesg > "$STATE/dmesg-after-$name.txt"
    guard; [ "$rc" = 0 ]
    if dmesg | grep -Eq 'BUG:|Oops:|Kernel panic|Unable to handle kernel'; then exit 1; fi
done
loaded ubwc_config; loaded panel_inx_ili9881c_800p; guard
printf 'POST_PHY_SUBTRACT02_SUPPORT_COMPANIONS_PASS\n'
