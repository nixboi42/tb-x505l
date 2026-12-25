#!/bin/sh
# One-shot native Stage B hardware probe. Never retry in the same boot.
set -u

PKG=/root/tbx505x-display-probe-02-native-01
STATE=$PKG/state/native-stage-b-01
EXPECTED_BOOT=<UUID>
EXPECTED_DTB=4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d
EXPECTED_MSM=0f7f12dda7d5d8861771b8a9571acf7a59c44d2faae69ba4d232641f7f1b19c3
EXPECTED_PANEL=785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6
EXPECTED_UBWC=397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953

loaded() { grep -Eq "^$1[[:space:]]" /proc/modules; }
hash_is() { [ "$(sha256sum "$1" | awk '{print $1}')" = "$2" ]; }
event() {
    printf '%s uptime=%s %s\n' "$(date -Iseconds)" "$(cut -d ' ' -f 1 /proc/uptime)" "$*" | tee -a "$STATE/events.log"
}
capture() {
    label=$1
    out=$STATE/$label
    mkdir "$out" || return 1
    date -Iseconds > "$out/date.txt"
    cat /proc/uptime > "$out/uptime.txt"
    cat /proc/sys/kernel/random/boot_id > "$out/boot-id.txt"
    uname -a > "$out/uname.txt"
    cat /proc/cmdline > "$out/cmdline.txt"
    cat /proc/modules > "$out/proc-modules.txt"
    lsmod > "$out/lsmod.txt" 2>&1 || :
    ls -la /dev/dri > "$out/dev-dri.txt" 2>&1 || :
    ls -lR /sys/class/drm > "$out/sys-class-drm.txt" 2>&1 || :
    readlink /sys/class/drm/card0/device/driver > "$out/card0-driver.txt" 2>&1 || :
    cat /proc/fb > "$out/proc-fb.txt" 2>&1 || :
    ls -lR /sys/class/graphics > "$out/sys-class-graphics.txt" 2>&1 || :
    ls -lR /sys/class/backlight > "$out/sys-class-backlight.txt" 2>&1 || :
    {
        for f in /sys/class/drm/card*/status /sys/class/drm/card*/enabled /sys/class/drm/card*/modes /sys/class/drm/card*/dpms; do
            [ -r "$f" ] || continue
            printf '%s: ' "$f"
            cat "$f"
        done
    } > "$out/drm-connector-state.txt" 2>&1 || :
    {
        for f in /sys/kernel/debug/dri/*/name /sys/kernel/debug/dri/*/clients /sys/kernel/debug/dri/*/state /sys/kernel/debug/dri/*/framebuffer; do
            [ -r "$f" ] || continue
            printf '\n===== %s =====\n' "$f"
            cat "$f"
        done
    } > "$out/drm-debugfs-safe.txt" 2>&1 || :
    dmesg > "$out/dmesg-full.txt" 2>&1 || :
    grep -Ei 'TBX505X|drm|simpledrm|simple-framebuffer|msm|mdss|mdp|dpu|dsi|panel|ili9881|cmd|dma|irq|timeout|frame|vblank|clk|clock|rcg|pll|phy|vcca|regulator|iommu' "$out/dmesg-full.txt" > "$out/dmesg-focus.txt" 2>&1 || :
    journalctl -k -b --no-pager > "$out/journal-kernel.txt" 2>&1 || :
    [ -r /sys/kernel/debug/clk/clk_summary ] && cat /sys/kernel/debug/clk/clk_summary > "$out/clk-summary.txt" 2>&1 || :
    [ -r /sys/kernel/debug/regulator/regulator_summary ] && cat /sys/kernel/debug/regulator/regulator_summary > "$out/regulator-summary.txt" 2>&1 || :
    find /sys/kernel/iommu_groups -maxdepth 3 -print > "$out/iommu-groups.txt" 2>&1 || :
    sha256sum /boot/sdm429-lenovo-tbx505x.dtb /boot/extlinux/extlinux.conf /boot/vmlinuz /boot/initramfs > "$out/boot-artifacts.sha256"
    sha256sum "$PKG"/payload/dtb/*.dtb "$PKG"/payload/modules/*.ko > "$out/payloads.sha256"
    {
        for n in             /proc/device-tree/soc@0/display-subsystem@1a00000             /proc/device-tree/soc@0/display-subsystem@1a00000/dsi@1a94000             /proc/device-tree/soc@0/display-subsystem@1a00000/dsi@1a94000/panel@0             /proc/device-tree/soc@0/display-subsystem@1a00000/phy@1a94400             /proc/device-tree/chosen/framebuffer@90001000; do
            printf '%s\n' "$n"
            [ -r "$n/compatible" ] && tr '\000' '\n' < "$n/compatible"
            if [ -r "$n/status" ]; then tr -d '\000' < "$n/status"; printf '\n'; fi
        done
    } > "$out/display-dt-nodes.txt"
}

[ "$(id -u)" = 0 ] || { echo 'FAIL: root required' >&2; exit 1; }
[ -d "$PKG" ] || { echo 'FAIL: package absent' >&2; exit 1; }
[ ! -e "$STATE" ] || { echo 'FAIL: native Stage B state already exists; no retry' >&2; exit 1; }
mkdir -p "$PKG/state"
mkdir "$STATE" || exit 1

event 'native Stage B one-shot orchestrator started'
if "$PKG/tablet/20-stage-b-preflight.sh" > "$STATE/preflight.txt" 2>&1; then
    event 'updated Stage B preflight PASS'
else
    rc=$?
    event "updated Stage B preflight FAIL rc=$rc; STOP before module changes"
    exit "$rc"
fi

[ "$(cat /proc/sys/kernel/random/boot_id)" = "$EXPECTED_BOOT" ] || { event 'boot ID mismatch; STOP'; exit 1; }
hash_is /boot/sdm429-lenovo-tbx505x.dtb "$EXPECTED_DTB" || { event 'active DTB mismatch; STOP'; exit 1; }
for n in msm ubwc_config panel_inx_ili9881c_800p; do
    loaded "$n" && { event "$n unexpectedly loaded; STOP"; exit 1; }
done
modinfo "$PKG/payload/modules/msm.ko" > "$STATE/patched-msm-modinfo.txt" 2>&1 || { event 'cannot read patched MSM metadata; STOP'; exit 1; }
modinfo -F depends "$PKG/payload/modules/msm.ko" > "$STATE/patched-msm-depends.txt" 2>&1 || { event 'cannot read patched MSM dependencies; STOP'; exit 1; }
capture pre-probe || { event 'pre-probe capture failed; STOP'; exit 1; }

boundary="TBX505X_STAGE_B_01_BOUNDARY_$(date -u +%Y%m%dT%H%M%SZ)"
printf '%s\n' "$boundary" > "$STATE/log-boundary.txt"
printf '<6>%s\n' "$boundary" > /dev/kmsg
event "kernel log boundary emitted: $boundary"

while IFS= read -r dep; do
    [ -n "$dep" ] || continue
    safe=$(printf '%s' "$dep" | tr '-' '_')
    if loaded "$safe"; then
        event "stock dependency already loaded: $dep"
    else
        event "START modprobe $dep"
        if modprobe "$dep" >> "$STATE/dependency-load-output.txt" 2>&1; then rc=0; else rc=$?; fi
        event "END modprobe $dep rc=$rc"
        cat /proc/modules > "$STATE/modules-after-dependency-$safe.txt"
        dmesg > "$STATE/dmesg-after-dependency-$safe.txt" 2>&1 || :
        [ "$rc" -eq 0 ] || { event "dependency $dep failed; STOP"; exit "$rc"; }
    fi
    if loaded msm || loaded ubwc_config; then
        event "forbidden stock msm/ubwc appeared after $dep; STOP without unload"
        exit 1
    fi
done < "$PKG/evidence/stock-dependencies.txt"

hash_is "$PKG/payload/modules/ubwc_config.ko" "$EXPECTED_UBWC" || { event 'custom UBWC hash mismatch; STOP'; exit 1; }
loaded msm && { event 'msm loaded before custom UBWC; STOP'; exit 1; }
loaded ubwc_config && { event 'ubwc already loaded before custom UBWC; STOP'; exit 1; }
event 'START exact-path insmod custom ubwc_config'
if insmod "$PKG/payload/modules/ubwc_config.ko" >> "$STATE/custom-load-output.txt" 2>&1; then rc=0; else rc=$?; fi
event "END exact-path insmod custom ubwc_config rc=$rc"
capture post-ubwc
[ "$rc" -eq 0 ] || { event 'custom UBWC insertion failed; STOP'; exit "$rc"; }
loaded ubwc_config || { event 'custom UBWC insertion returned success but module absent; STOP'; exit 1; }
loaded msm && { event 'msm appeared during custom UBWC insertion; STOP'; exit 1; }

hash_is "$PKG/payload/modules/panel-inx-ili9881c-800p.ko" "$EXPECTED_PANEL" || { event 'panel hash mismatch; STOP'; exit 1; }
event 'START exact-path insmod custom panel'
if insmod "$PKG/payload/modules/panel-inx-ili9881c-800p.ko" >> "$STATE/custom-load-output.txt" 2>&1; then rc=0; else rc=$?; fi
event "END exact-path insmod custom panel rc=$rc"
capture post-panel
[ "$rc" -eq 0 ] || { event 'custom panel insertion failed; STOP before MSM'; exit "$rc"; }
loaded panel_inx_ili9881c_800p || { event 'panel insertion returned success but module absent; STOP'; exit 1; }
loaded msm && { event 'msm appeared during panel insertion; STOP'; exit 1; }

capture final-pre-msm || { event 'final pre-MSM capture failed; STOP'; exit 1; }
loaded ubwc_config || { event 'custom UBWC absent at final gate; STOP'; exit 1; }
loaded panel_inx_ili9881c_800p || { event 'custom panel absent at final gate; STOP'; exit 1; }
loaded msm && { event 'msm present at final gate; STOP'; exit 1; }
[ -e /dev/dri/card0 ] || { event 'card0 absent at final gate; STOP'; exit 1; }
hash_is "$PKG/payload/modules/msm.ko" "$EXPECTED_MSM" || { event 'patched/traced MSM hash mismatch; STOP'; exit 1; }

printf '%s\n' "$(date -Iseconds)" > "$STATE/msm-attempted.flag"
event 'START FIRST AND ONLY exact-path insmod patched/traced msm'
if insmod "$PKG/payload/modules/msm.ko" >> "$STATE/custom-load-output.txt" 2>&1; then msm_rc=0; else msm_rc=$?; fi
event "END FIRST AND ONLY exact-path insmod patched/traced msm rc=$msm_rc"
printf '%s\n' "$msm_rc" > "$STATE/msm-insmod.rc"

capture immediate-post-msm
sleep 3
capture post-msm-plus-3s
sync
if [ "$msm_rc" -eq 0 ]; then
    event 'ONE_NATIVE_PROBE_COMPLETED insmod_rc=0; STOP without unload/retry/reboot'
else
    event "ONE_NATIVE_PROBE_COMPLETED insmod_rc=$msm_rc; STOP without unload/retry/reboot"
fi
printf 'NATIVE_STAGE_B_PROBE_COMPLETE rc=%s state=%s\n' "$msm_rc" "$STATE"
exit "$msm_rc"

