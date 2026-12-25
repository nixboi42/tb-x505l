#!/bin/sh
set -eu
ROOT=/root/tbx505x-display-probe-05-native-04
ARCHIVE=/home/user/probe05-deployment.tar.gz
BOOT=<UUID>
[ "$(id -u)" = 0 ]
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$BOOT" ]
for n in msm ubwc_config panel_inx_ili9881c_800p; do ! grep -Eq "^$n[[:space:]]" /proc/modules; done
[ ! -e "$ROOT" ]
[ "$(sha256sum "$ARCHIVE" | cut -d ' ' -f1)" = a9b056f027470db4d5d9148d22281ac2dba603bb864dcdeacf107e4e9d1ae94b ]
mkdir "$ROOT"
tar -xzf "$ARCHIVE" -C "$ROOT"
chown -R root:root "$ROOT"
mkdir -p "$ROOT/state/native-stage-b-04"
printf '%s\n' "$BOOT" > "$ROOT/state/native-stage-b-04/expected-boot-id"
cd "$ROOT"
sha256sum -c TOOLS.sha256
cd package
sha256sum -c SHA256SUMS
python3 "$ROOT/tools/package.py"
python3 "$ROOT/tools/abi.py"
sh "$ROOT/tools/preflight.sh" > "$ROOT/state/native-stage-b-04/preflight.txt" 2>&1
cat "$ROOT/state/native-stage-b-04/preflight.txt"
