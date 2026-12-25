#!/bin/sh
# Housekeeping step 1 (run as root): back up, pin, refresh indexes, dry run.
# Changes only /etc/apk/world (3 lines appended) and the apk index cache.
# Undo: sudo sh ~/housekeeping/rollback-step1.sh
set -eu
B=/var/backups/housekeeping-20261214
OUT=/home/user/housekeeping/out
[ "$(id -u)" = 0 ] || { echo "run with sudo"; exit 1; }
mkdir -p "$OUT"

echo "== free space"
df -h / /boot
avail=$(df -Pk / | awk 'NR==2{print $4}')
[ "$avail" -gt 3000000 ] || { echo "less than 3 GB free on /, stopping"; exit 1; }

if [ ! -e "$B/DONE" ]; then
    echo "== backup to $B"
    mkdir -p "$B"; chmod 700 "$B"
    cp -a /etc/apk/world "$B/world"
    cp -a /lib/apk/db/installed "$B/apk-installed"
    apk list -I > "$B/apk-list-installed.txt" 2>/dev/null || true
    tar -C / -czf "$B/etc.tgz" etc
    tar -C / -czf "$B/boot.tgz" boot
    tar -C / -czf "$B/usr-local.tgz" usr/local
    tar -C / -czf "$B/modules-extra.tgz" lib/modules/7.1.3-msm89x7/extra
    tar -C / -czf "$B/greetd-dropins.tgz" usr/lib/systemd/system/greetd.service.d
    cp -a /var/lib/greetd "$B/var-lib-greetd" 2>/dev/null || true
    (cd "$B" && sha256sum world apk-installed etc.tgz boot.tgz usr-local.tgz modules-extra.tgz greetd-dropins.tgz > SHA256SUMS)
    touch "$B/DONE"
else
    echo "== backup already present in $B, keeping it"
fi
du -sh "$B"

echo "== pin custom packages and avoid the gnome-settings-daemon-mobile conflict"
add() { grep -qxF "$1" /etc/apk/world || echo "$1" >> /etc/apk/world; }
add 'labwc-omarchy><Q1SueB8xX2pqVj2aejCWEYhIvVu9E='
add 'quickshell><Q1mt1k1Nk2k9CMi6eMBQ1dO7rvos8='
add '!gnome-settings-daemon-mobile'
grep -nE '^(linux-postmarketos|tablet-shell|omarchy-a|labwc-omarchy|quickshell|!gnome)' /etc/apk/world

echo "== apk update"
apk update || echo "(apk update reported an error, see above)"

echo "== dry run"
apk upgrade --simulate > "$OUT/plan.txt" 2>&1 || true
chown -R kerem:kerem "$OUT"
grep -v Downloading "$OUT/plan.txt" | grep -c '/' | sed 's/^/operations: /'
tail -1 "$OUT/plan.txt"
echo "touching kernel/custom packages (must be empty):"
grep -E 'linux-postmarketos|tablet-shell|omarchy|quickshell|labwc|device-qcom' "$OUT/plan.txt" || echo "  none"
echo "== step 1 done; nothing was upgraded. Plan saved to $OUT/plan.txt"
