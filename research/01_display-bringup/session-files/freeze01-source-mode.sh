#!/bin/bash
set -euo pipefail
src=/home/user/tbx505x/session-2026-09-27/worktrees/display-clean-src
export GIT_SEQUENCE_EDITOR="python3 $PWD/session-files/freeze01-rebase-editor.py"
git -C "$src" -c user.name=DisplayFreeze -c user.email=display-freeze@localhost rebase -i HEAD~2
chmod 0644 "$src/drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c"
git -C "$src" add drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c
git -C "$src" -c user.name=DisplayFreeze -c user.email=display-freeze@localhost commit --amend --no-edit
git -C "$src" -c user.name=DisplayFreeze -c user.email=display-freeze@localhost rebase --continue
