#!/bin/sh
set -eu
. /root/tbx505x-display-clean-01/tools/common.sh
guard_load
grep -q '^CLEAN_SEMANTIC_PREFLIGHT_PASS$' "$STATE/preflight.txt" || stop preflight
for dep in drm_exec drm_gpuvm gpu-sched mdt_loader drm_display_helper; do
    loaded msm && stop 'MSM appeared'; loaded ubwc_config && stop 'UBWC appeared'
    safe=$(printf '%s' "$dep" | tr '-' '_')
    [ ! -e "$STATE/dep-$safe.rc" ] || stop 'dependency already recorded'
    if loaded "$safe"; then rc=0; event "support $dep already loaded"; else
        event "START modprobe ordinary support $dep"
        if modprobe "$dep" > "$STATE/dep-$safe-output.txt" 2>&1; then rc=0; else rc=$?; fi
        event "END modprobe $dep rc=$rc"
    fi
    printf '%s\n' "$rc" > "$STATE/dep-$safe.rc"
    cat /proc/modules > "$STATE/modules-after-$safe.txt"
    loaded msm && stop 'MSM appeared after support'; loaded ubwc_config && stop 'UBWC appeared after support'
    [ "$rc" = 0 ] || stop 'support failure'
done
event 'CLEAN_ORDINARY_SUPPORT_PASS'
