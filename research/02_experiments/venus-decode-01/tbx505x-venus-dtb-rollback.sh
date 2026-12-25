#!/bin/sh
# Puts back the display-only reviewed DTB (4eeb4cce...) and the original guard. Run as root, then reboot.
set -eu
REFDIR=/usr/local/share/tbx505x-display
GUARD=/usr/local/sbin/tbx505x-display-dtb-guard
OLD="$REFDIR/sdm429-lenovo-tbx505x.dtb.4eeb4cce-display-only"
[ "$(sha256sum "$OLD" | cut -d' ' -f1)" = 4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d ] || { echo "backup missing"; exit 1; }
cp "$GUARD.bak-pre-venus" "$GUARD"
cp "$OLD" "$REFDIR/sdm429-lenovo-tbx505x.dtb"
for t in /boot/sdm429-lenovo-tbx505x.dtb /boot/dtbs/qcom/sdm429-lenovo-tbx505x.dtb; do
    cp "$OLD" "$t.tmp" && mv "$t.tmp" "$t"
done
sync
"$GUARD"
echo "Rolled back to display-only DTB; reboot to apply."
