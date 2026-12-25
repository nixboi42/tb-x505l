#!/bin/sh
set -eu
ROOT=/root/tbx505x-display-probe-06-native-05
BOOT=<UUID>
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$BOOT" ]
for n in msm ubwc_config panel_inx_ili9881c_800p; do ! grep -Eq "^$n[[:space:]]" /proc/modules; done
[ -c /dev/dri/card0 ]
[ ! -e "$ROOT" ]
[ "$(sha256sum /home/user/probe06-native05-deployment.tar.gz | cut -d' ' -f1)" = cc5ff408b257b267b277c443ea92e86f45a74ee3352aecd5c02e68bbe1e66d15 ]
mkdir "$ROOT"
tar -xzf /home/user/probe06-native05-deployment.tar.gz -C "$ROOT"
chown -R root:root "$ROOT"
mkdir -p "$ROOT/state/native-stage-b-05"
printf '%s\n' "$BOOT" > "$ROOT/state/native-stage-b-05/expected-boot-id"
cd "$ROOT"
sha256sum -c TOOLS.sha256
python3 tools/package.py
python3 tools/abi.py
sh tools/preflight.sh > "$ROOT/state/native-stage-b-05/preflight.txt" 2>&1
cat "$ROOT/state/native-stage-b-05/preflight.txt"
