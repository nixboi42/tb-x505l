#!/bin/sh
# Installs the Venus-enabled TB-X505X DTB (reviewed display DTB 4eeb4cce... with
# /reserved-memory/venus status = "okay", nothing else changed) and points the
# display DTB guard at it. Run as root. Rollback: tbx505x-venus-dtb-rollback.sh
set -eu
NEW=/home/user/sdm429-lenovo-tbx505x-venus.dtb
NEWSUM=4e77ed68924908f157c5d17725f8abfb3803e48d3f296b0c20453b91533e38e5
OLDSUM=4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d
REFDIR=/usr/local/share/tbx505x-display
GUARD=/usr/local/sbin/tbx505x-display-dtb-guard

[ "$(sha256sum "$NEW" | cut -d' ' -f1)" = "$NEWSUM" ] || { echo "new DTB hash mismatch"; exit 1; }
[ "$(sha256sum "$REFDIR/sdm429-lenovo-tbx505x.dtb" | cut -d' ' -f1)" = "$OLDSUM" ] || { echo "current reference is not 4eeb4cce, stopping"; exit 1; }

# Backups for rollback
cp -n "$REFDIR/sdm429-lenovo-tbx505x.dtb" "$REFDIR/sdm429-lenovo-tbx505x.dtb.4eeb4cce-display-only"
cp -n "$GUARD" "$GUARD.bak-pre-venus"

# 1. Reference copy, 2. guard hash, 3. live DTBs (guard then sees a match)
cp "$NEW" "$REFDIR/sdm429-lenovo-tbx505x.dtb.tmp" && mv "$REFDIR/sdm429-lenovo-tbx505x.dtb.tmp" "$REFDIR/sdm429-lenovo-tbx505x.dtb"
sed -i "s/^WANT=$OLDSUM\$/WANT=$NEWSUM/" "$GUARD"
grep -q "^WANT=$NEWSUM\$" "$GUARD" || { echo "guard WANT update failed"; exit 1; }
for t in /boot/sdm429-lenovo-tbx505x.dtb /boot/dtbs/qcom/sdm429-lenovo-tbx505x.dtb; do
    cp "$NEW" "$t.tmp" && mv "$t.tmp" "$t"
done
sync
"$GUARD"
sha256sum "$REFDIR/sdm429-lenovo-tbx505x.dtb" /boot/sdm429-lenovo-tbx505x.dtb /boot/dtbs/qcom/sdm429-lenovo-tbx505x.dtb
echo "OK: Venus DTB installed; reboot to apply."
