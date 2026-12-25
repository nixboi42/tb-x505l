#!/bin/sh
set -eu
ROOT=/root/tbx505x-display-probe-05-native-04-v2
OLD=/root/tbx505x-display-probe-05-native-04
BOOT=<UUID>
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$BOOT" ]
for n in msm ubwc_config panel_inx_ili9881c_800p; do ! grep -Eq "^$n[[:space:]]" /proc/modules; done
[ -c /dev/dri/card0 ]
[ ! -e "$ROOT" ]
[ "$(sha256sum "$OLD/package/SHA256SUMS" | cut -d' ' -f1)" = 86725487b969dee9d7e338b038e552206f266fb5ca60ab84a7a09d8ae2cb73d3 ]
cd "$OLD/package"
sha256sum -c SHA256SUMS
[ "$(sha256sum /home/user/probe05-tools-v2.tar.gz | cut -d' ' -f1)" = 0fcc6431b862451068dfce5031a20abb6750dd96a9529d77e06889cf1f5e6c22 ]
mkdir "$ROOT"
cp -a "$OLD/package" "$ROOT/package"
tar -xzf /home/user/probe05-tools-v2.tar.gz -C "$ROOT"
chown -R root:root "$ROOT"
mkdir -p "$ROOT/state/native-stage-b-04"
printf '%s\n' "$BOOT" > "$ROOT/state/native-stage-b-04/expected-boot-id"
cd "$ROOT"
sha256sum -c TOOLS.sha256
python3 tools/package.py
python3 tools/abi.py
sh tools/preflight.sh > "$ROOT/state/native-stage-b-04/preflight.txt" 2>&1
cat "$ROOT/state/native-stage-b-04/preflight.txt"
