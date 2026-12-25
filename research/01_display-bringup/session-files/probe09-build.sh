#!/bin/bash
set -euo pipefail
fresh=/home/user/tbx505x/session-2026-09-27/dsi-video-build-09
base=/home/user/tbx505x/session-2026-09-27/abi-repair-01
test "$(sha256sum "$fresh/build/.config" | cut -d' ' -f1)" = 64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803
make -C "$fresh/source" O="$fresh/build" ARCH=arm64 LLVM=-22 PAHOLE="$base/tooling/dwarves-build/pahole" LOCALVERSION= modules_prepare
mkdir -p "$fresh/objects-probe09"
make -C "$fresh/source" O="$fresh/build" ARCH=arm64 LLVM=-22 PAHOLE="$base/tooling/dwarves-build/pahole" LOCALVERSION= M="$fresh/source/drivers/gpu/drm/msm" MO="$fresh/objects-probe09" -j4 modules
sha256sum "$fresh/objects-probe09/msm.ko"
printf 'PROBE09_MODULE_BUILD_PASS\n'
