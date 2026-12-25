#!/bin/sh
# Housekeeping step 2 (run as root): the full apk upgrade reviewed in out/plan.txt.
# Runs apk inside a transient systemd unit (hk-upgrade) so a dropped SSH
# connection cannot kill it halfway. Does not reboot.
set -eu
H=/home/user/housekeeping/out
LOG=$H/upgrade.log
[ "$(id -u)" = 0 ] || { echo "run with sudo"; exit 1; }
for l in 'linux-postmarketos-qcom-msm89x7=7.1.3-r0' 'labwc-omarchy><Q1SueB8xX2pqVj2aejCWEYhIvVu9E=' \
         'quickshell><Q1mt1k1Nk2k9CMi6eMBQ1dO7rvos8=' '!gnome-settings-daemon-mobile'; do
    grep -qxF "$l" /etc/apk/world || { echo "world line missing: $l (run step 1 first)"; exit 1; }
done
[ -e /var/backups/housekeeping-20261214/DONE ] || { echo "backup missing, run step 1 first"; exit 1; }

P=/home/user/housekeeping/pkgs
if [ -e "$P/SHA256SUMS" ]; then
    echo "== add the packages pre-downloaded on the PC to the apk cache"
    (cd "$P" && sha256sum -c SHA256SUMS >/dev/null) || { echo "pre-downloaded packages fail their checksums, stopping"; exit 1; }
    for f in "$P"/*.apk; do [ -e "/var/cache/apk/${f##*/}" ] || cp "$f" /var/cache/apk/; done
fi

echo "== re-check the plan"
apk upgrade --simulate > "$H/plan-step2.txt" 2>&1 || true
n=$(grep -v Downloading "$H/plan-step2.txt" | grep -c '/')
echo "operations now: $n (reviewed plan: 729)"
grep -m1 '^Downloading' "$H/plan-step2.txt" || echo "nothing left to download"
if grep -qE 'linux-postmarketos|tablet-shell|omarchy|quickshell|labwc|device-qcom' "$H/plan-step2.txt"; then
    echo "plan touches kernel/custom packages, stopping"; exit 1
fi
if [ "$n" -lt 700 ] || [ "$n" -gt 760 ]; then
    echo "plan changed a lot since review, stopping (see $H/plan-step2.txt)"; exit 1
fi

echo "== upgrading (log: $LOG); this takes a while"
: > "$LOG"; chown kerem:kerem "$LOG"
systemctl reset-failed hk-upgrade.service 2>/dev/null || true
systemd-run --unit=hk-upgrade --collect \
    -p StandardOutput=append:"$LOG" -p StandardError=append:"$LOG" \
    /sbin/apk upgrade --no-interactive
sleep 3
while systemctl is-active -q hk-upgrade.service; do
    tail -n 1 "$LOG"; sleep 10
done
echo "== apk finished"
tail -n 5 "$LOG"
grep -E '^ERROR|ERROR:' "$LOG" | head -20 || true

echo "== display DTB guard"
systemctl start tbx505x-display-dtb-guard.service || true
sha256sum /boot/sdm429-lenovo-tbx505x.dtb /boot/dtbs/qcom/sdm429-lenovo-tbx505x.dtb
systemctl daemon-reload
chown -R kerem:kerem "$H"
echo "== step 2 done. Do NOT reboot yet; tell Claude so it can verify first."
