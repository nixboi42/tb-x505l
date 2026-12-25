#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-05
fresh=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-06
test ! -e "$fresh"
python3 session-files/subtract06-audit.py before
mkdir "$fresh"
cp -a "$old/source" "$fresh/source"
cp -a "$old/build" "$fresh/build"
git -C "$fresh/source" apply "$PWD/outputs/display-freeze-01/cleanup-regression-06/c1-only.patch"
python3 session-files/subtract06-audit.py after
printf 'C1_SOURCE_GATE_PASS\n'
