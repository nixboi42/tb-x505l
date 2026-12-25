#!/bin/sh
set -eu
. /root/tbx505x-display-probe-05-native-04-v2/tools/common.sh
guard
grep -q '^PROBE_05_SEMANTIC_PREFLIGHT_PASS$' "$STATE/preflight.txt" || stop preflight
modinfo -F depends "$PKG/payload/modules/msm.ko" > "$STATE/msm-depends.txt"
[ "$(cat "$STATE/msm-depends.txt")" = 'drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper' ] || stop dependencies
for dep in drm_exec drm_gpuvm gpu-sched mdt_loader drm_display_helper; do
    loaded msm && stop 'MSM appeared'
    loaded ubwc_config && stop 'UBWC appeared'
    safe=$(printf '%s' "$dep" | tr '-' '_')
    [ ! -e "$STATE/dep-$safe.rc" ] || stop 'dependency operation already recorded'
    if loaded "$safe"; then rc=0; event "support $dep already loaded"; else
        event "START modprobe ordinary support $dep"
        if modprobe "$dep" > "$STATE/dep-$safe-output.txt" 2>&1; then rc=0; else rc=$?; fi
        event "END modprobe $dep rc=$rc"
    fi
    printf '%s\n' "$rc" > "$STATE/dep-$safe.rc"
    cat /proc/modules > "$STATE/modules-after-$safe.txt"
    lsmod > "$STATE/lsmod-after-$safe.txt"
    dmesg > "$STATE/dmesg-after-$safe.txt"
    loaded msm && stop 'forbidden MSM loaded after support'
    loaded ubwc_config && stop 'forbidden UBWC loaded after support'
    [ "$rc" = 0 ] || stop 'support load failed'
done
event 'ORDINARY_SUPPORT_PASS'
