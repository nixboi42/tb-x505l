#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-06
fresh=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-07
test ! -e "$fresh"
python3 session-files/subtract07-audit.py before
mkdir "$fresh"
cp -a "$old/source" "$fresh/source"
cp -a "$old/build" "$fresh/build"
git -C "$fresh/source" apply "$PWD/outputs/display-freeze-01/cleanup-regression-07/c2-only.patch"
python3 session-files/subtract07-audit.py after
printf 'C2_SOURCE_GATE_PASS\n'
