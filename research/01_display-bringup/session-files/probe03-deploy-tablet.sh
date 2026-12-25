#!/bin/sh
set -eu
ROOT=/root/tbx505x-display-probe-03-native-02
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
for n in msm ubwc_config panel_inx_ili9881c_800p; do ! grep -Eq "^$n[[:space:]]" /proc/modules; done
[ ! -e "$ROOT" ]
sha256sum /home/user/probe03-deployment.tar.gz
[ "$(sha256sum /home/user/probe03-deployment.tar.gz | cut -d ' ' -f1)" = f90593550f72a08ec43df8ce1086d48dfa11eaeacbf45d5d4825d3a8fe0e769e ]
mkdir "$ROOT"
tar -xzf /home/user/probe03-deployment.tar.gz -C "$ROOT"
chown -R root:root "$ROOT"
mkdir -p "$ROOT/state/native-stage-b-02"
printf '%s\n' <UUID> > "$ROOT/state/native-stage-b-02/expected-boot-id"
cd "$ROOT"
sha256sum -c TOOLS.sha256
cd package
sha256sum -c SHA256SUMS
python3 "$ROOT/tools/package.py"
python3 "$ROOT/tools/abi.py"
sh "$ROOT/tools/preflight.sh" > "$ROOT/state/native-stage-b-02/preflight.txt" 2>&1
cat "$ROOT/state/native-stage-b-02/preflight.txt"
