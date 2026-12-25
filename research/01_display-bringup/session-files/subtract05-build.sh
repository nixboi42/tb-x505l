#!/bin/bash
set -euo pipefail
fresh=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-05
base=/home/user/tbx505x/session-2026-09-27/abi-repair-01
out="$PWD/outputs/display-freeze-01/cleanup-regression-05"
test -s "$out/STATIC_REVIEW.md"
test -s "$out/SOURCE_AFTER_RECEIPT.json"
test "$(clang-22 --version | head -n1)" = 'Debian clang version 22.1.8 (++20260613092316+e80beda6e255-1~exp1~20260613092335.86)'
test "$($base/tooling/dwarves-build/pahole --version)" = v1.31
test "$(sha256sum "$fresh/build/.config" | cut -d' ' -f1)" = 64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803
args=(-C "$fresh/source" O="$fresh/build" ARCH=arm64 LLVM=-22 PAHOLE="$base/tooling/dwarves-build/pahole" LOCALVERSION=)
make "${args[@]}" modules_prepare
test "$(make "${args[@]}" -s kernelrelease)" = 7.1.3-msm89x7
test "$(sha256sum "$fresh/build/.config" | cut -d' ' -f1)" = 64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803
test ! -e "$fresh/objects-subtract05"
mkdir "$fresh/objects-subtract05"
make "${args[@]}" M="$fresh/source/drivers/gpu/drm/msm" MO="$fresh/objects-subtract05" -j4 modules
test ! -e "$out/msm.unstripped.ko"
cp "$fresh/objects-subtract05/msm.ko" "$out/msm.unstripped.ko"
cp "$fresh/build/.config" "$out/CONFIG"
sha256sum "$out/msm.unstripped.ko" "$out/CONFIG"
printf 'B2_PROVIDER_MODULE_BUILD_COMPLETE\n'
