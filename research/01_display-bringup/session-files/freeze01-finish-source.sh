#!/bin/bash
set -euo pipefail
src=/home/user/tbx505x/session-2026-09-27/worktrees/display-clean-src
out="$PWD/outputs/display-freeze-01"
f=drivers/gpu/drm/msm/dsi/dsi_host.c
cp "$out/clean-source/$f" "$src/$f"
git -C "$src" diff --check
git -C "$src" add "$f"
git -C "$src" -c user.name=DisplayFreeze -c user.email=display-freeze@localhost commit -F "$PWD/session-files/freeze01-message-6.txt"
test -z "$(git -C "$src" status --porcelain)"
git -C "$src" format-patch -o "$out/patches" 57ea9b913b941efb86215f9997e13c8ad7172986
git -C "$src" diff 57ea9b913b941efb86215f9997e13c8ad7172986 --check
git -C "$src" diff 57ea9b913b941efb86215f9997e13c8ad7172986 --stat > "$out/clean-source/DIFF_STAT.txt"
git -C "$src" log --format='%H %s' --reverse 57ea9b913b941efb86215f9997e13c8ad7172986..HEAD > "$out/clean-source/COMMITS.txt"
python3 session-files/freeze01-static.py
printf 'CLEAN_SOURCE_STATIC_PASS\n'
