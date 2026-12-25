#!/bin/bash
set -euo pipefail
fresh=/home/user/tbx505x/session-2026-09-27/dsi-video-build-10
out=outputs/dsi-video-build-10
for f in dsi/dsi_host.c tbx_probe07_video.h tbx_probe09.h; do
    cp "$out/source-files/$f" "$fresh/source/drivers/gpu/drm/msm/$f"
done
git -C "$fresh/source" diff --check
git -C "$fresh/source" diff --binary > "$out/full-tracked.patch"
git -C "$fresh/source" status --short > "$out/source-status.txt"
printf 'PROBE10_STAGED; NO_TABLET_ACCESS\n'
