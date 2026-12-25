#!/bin/sh
set -eu
HERE=$(CDPATH= cd "$(dirname "$0")" && pwd -P)
PKG=$(CDPATH= cd "$HERE/.." && pwd -P)
. "$HERE/common.sh"
if [ "${1:-}" != --probe ] || [ "$#" -ne 1 ]; then
    printf 'No changes made. No modules loaded. This attempts native MSM/DPU/DSI probing only after Stage A passes.\n'
    printf 'Run %s --probe only after reading the Stage A verdict.\n' "$0"
    exit 2
fi
need_root
"$HERE/20-stage-b-preflight.sh" || die 'Stage B preflight failed; no modules loaded'
"$HERE/90-capture-everything.sh" || die 'pre-probe capture failed; no modules loaded'
LOGBASE=$PKG/state/logs
STAMP=$(date -u +%Y%m%dT%H%M%SZ)
RUN=$LOGBASE/probe-$STAMP-$$
mkdir "$RUN"
dmesg > "$RUN/dmesg-before.txt" 2>&1 || die 'cannot capture immediate pre-probe dmesg'
cat /proc/modules > "$RUN/modules-before.txt"
ls -la /dev/dri > "$RUN/dri-before.txt" 2>&1 || :
cp "$PKG/evidence/stock-dependencies.txt" "$RUN/stock-dependencies-used.txt"
if command -v journalctl >/dev/null 2>&1; then
    if command -v nohup >/dev/null 2>&1; then nohup journalctl -kf > "$RUN/kernel-follow.log" 2>&1 </dev/null &
    else journalctl -kf > "$RUN/kernel-follow.log" 2>&1 </dev/null & fi
    WATCH_PID=$!
else
    if command -v nohup >/dev/null 2>&1; then nohup dmesg -w > "$RUN/kernel-follow.log" 2>&1 </dev/null &
    else dmesg -w > "$RUN/kernel-follow.log" 2>&1 </dev/null & fi
    WATCH_PID=$!
fi
sleep 2
kill -0 "$WATCH_PID" 2>/dev/null || die 'persistent kernel log follower failed to start; no modules loaded'
printf '%s\n' "$WATCH_PID" > "$RUN/kernel-follow.pid"
printf 'Kernel log follower PID %s, output %s/kernel-follow.log\n' "$WATCH_PID" "$RUN"
run_load() {
    label=$1; shift
    printf '%s START %s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$label" | tee -a "$RUN/load-events.txt"
    if "$@" >> "$RUN/load-output.txt" 2>&1; then load_rc=0; else load_rc=$?; fi
    printf '%s END %s rc=%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$label" "$load_rc" | tee -a "$RUN/load-events.txt"
    return "$load_rc"
}
probe_rc=0
while IFS= read -r dep; do
    [ -n "$dep" ] || continue
    if ! run_load "stock:$dep" modprobe "$dep"; then probe_rc=1; break; fi
    if module_loaded msm || module_loaded ubwc_config; then fail 'unexpected stock msm/ubwc load; stopping before custom modules'; probe_rc=1; break; fi
done < "$PKG/evidence/stock-dependencies.txt"
if [ "$probe_rc" -eq 0 ]; then
    verify_payload_hashes || die 'payload changed immediately before custom insertion; STOP'
    if ! run_load 'custom:ubwc_config' insmod "$PKG/payload/modules/ubwc_config.ko"; then probe_rc=1; fi
fi
if [ "$probe_rc" -eq 0 ]; then
    verify_payload_hashes || die 'payload changed immediately before panel insertion; STOP'
    if ! run_load 'custom:panel_inx_ili9881c_800p' insmod "$PKG/payload/modules/panel-inx-ili9881c-800p.ko"; then probe_rc=1; fi
fi
if [ "$probe_rc" -eq 0 ]; then
    verify_payload_hashes || die 'payload changed immediately before msm insertion; STOP'
    if ! run_load 'custom:msm' insmod "$PKG/payload/modules/msm.ko"; then probe_rc=1; fi
fi
dmesg > "$RUN/dmesg-after.txt" 2>&1 || :
cat /proc/modules > "$RUN/modules-after.txt"
ls -la /dev/dri > "$RUN/dri-after.txt" 2>&1 || :
"$HERE/90-capture-everything.sh" || warn 'comprehensive post-probe capture failed'
sync
printf 'PROBE_LOG_DIR=%s\n' "$RUN"
printf 'Preserve/copy all package state/logs before any reboot or further experiment. Do not unload modules automatically.\n'
if [ "$probe_rc" -eq 0 ]; then printf 'PROBE_COMMANDS_COMPLETED; hardware display success is NOT established.\n'; else fail 'PROBE_COMMAND_FAILED; logs preserved'; fi
exit "$probe_rc"
