#!/bin/sh
set -eu
ROOT=/root/tbx505x-display-probe-04-native-03
ARCHIVE=/home/user/probe04-deployment.tar.gz
EXPECTED_ARCHIVE=e55b9d95914709e27dc07a4ca1aadafe1ccc44413b9509102e4bd463cc69caa5
[ "$(id -u)" = 0 ]
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
for n in msm ubwc_config panel_inx_ili9881c_800p; do ! grep -Eq "^$n[[:space:]]" /proc/modules; done
[ ! -e "$ROOT" ]
[ "$(sha256sum "$ARCHIVE" | cut -d ' ' -f1)" = "$EXPECTED_ARCHIVE" ]
mkdir "$ROOT"
tar -xzf "$ARCHIVE" -C "$ROOT"
chown -R root:root "$ROOT"
mkdir -p "$ROOT/state/native-stage-b-03"
printf '%s\n' <UUID> > "$ROOT/state/native-stage-b-03/expected-boot-id"
cd "$ROOT"
sha256sum -c TOOLS.sha256
cd package
sha256sum -c SHA256SUMS
python3 "$ROOT/tools/package.py"
python3 "$ROOT/tools/abi.py"
sh "$ROOT/tools/preflight.sh" > "$ROOT/state/native-stage-b-03/preflight.txt" 2>&1
cat "$ROOT/state/native-stage-b-03/preflight.txt"
