#!/bin/sh
# Undo step 1: put back the apk world file from before the pins.
set -eu
B=/var/backups/housekeeping-20261214
[ "$(id -u)" = 0 ] || { echo "run with sudo"; exit 1; }
[ -e "$B/world" ] || { echo "no backup at $B"; exit 1; }
cp -a /etc/apk/world /etc/apk/world.pinned-20261214
cp -a "$B/world" /etc/apk/world
echo "world restored (pinned copy kept as /etc/apk/world.pinned-20261214)"
