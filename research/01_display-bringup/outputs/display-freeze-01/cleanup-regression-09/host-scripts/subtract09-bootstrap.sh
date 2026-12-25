#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-07
fresh=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-09
test ! -e "$fresh"
python3 session-files/subtract09-audit.py before
mkdir "$fresh"
cp -a "$old/source" "$fresh/source"
cp -a "$old/build" "$fresh/build"
git -C "$fresh/source" apply "$PWD/outputs/display-freeze-01/cleanup-regression-09/counter-only.patch"
python3 session-files/subtract09-audit.py after
printf 'COUNTER_SOURCE_GATE_PASS\n'
