#!/bin/bash
# Build tbx505x_qg_ro.ko out-of-tree against the accepted Phase-A build tree (same kernelrelease/config).
set -euo pipefail
T=/mnt/c/Users/user/Documents/Codex/tablet/outputs/battery-telemetry-01
S=/home/user/tbx505x/worktrees/battery-telemetry-src
cp "$T"/source/{tbx505x_qg_ro.c,tbx505x_qg_ro_conv.h,tbx505x_qg_ro_ocv.h,Kbuild} "$S"/
export PATH=/usr/lib/llvm-22/bin:$PATH
cd "$T/tests"
clang -std=c11 -O1 -g -Wall -Wextra -Werror -fsanitize=address,undefined -fno-sanitize-recover=all test_conv.c -o /tmp/qgro_test
/tmp/qgro_test | tee host-test.log
cd "$S"
make -C /home/user/tbx505x/worktrees/battery-phase-a-src O=/home/user/tbx505x/worktrees/battery-phase-a-build \
  ARCH=arm64 LLVM=1 LOCALVERSION= W=1 -j4 M="$S" clean >/dev/null
make -C /home/user/tbx505x/worktrees/battery-phase-a-src O=/home/user/tbx505x/worktrees/battery-phase-a-build \
  ARCH=arm64 LLVM=1 LOCALVERSION= W=1 -j4 M="$S" \
  PAHOLE=/home/user/tbx505x/session-2026-09-27/abi-repair-01/tooling/dwarves-build/pahole modules 2>&1 | tee "$T/raw/40-compile.log"
# Deployed display modules carry no .BTF; strip it here too so a base-BTF mismatch cannot block loading.
llvm-objcopy --remove-section=.BTF --remove-section=.BTF.base tbx505x_qg_ro.ko tbx505x_qg_ro.deploy.ko
mkdir -p "$T/build"
cp tbx505x_qg_ro.ko tbx505x_qg_ro.deploy.ko "$T/build/"
{
  echo "## modinfo"; /sbin/modinfo tbx505x_qg_ro.deploy.ko
  echo "## sections"; llvm-readelf -S tbx505x_qg_ro.deploy.ko | grep -iE 'btf|modinfo|text'
  echo "## undefined symbols"; llvm-nm -u tbx505x_qg_ro.deploy.ko
  echo "## warnings in compile log"; grep -ciE 'warning' "$T/raw/40-compile.log" || true
  echo "## toolchain"; clang --version | head -1; sha256sum "$(command -v clang)"
} > "$T/raw/41-module-audit.txt"
cat "$T/raw/41-module-audit.txt"
sha256sum tbx505x_qg_ro.ko tbx505x_qg_ro.deploy.ko
