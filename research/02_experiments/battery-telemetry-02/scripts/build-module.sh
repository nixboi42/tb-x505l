#!/bin/bash
# Build tbx505x_qg_ro v4 out-of-tree against the accepted Phase-A build tree (same kernelrelease/config as the
# running 7.1.3-msm89x7). v3 sources in ~/tbx505x/worktrees/battery-telemetry-src stay untouched.
set -euo pipefail
T=/mnt/c/Users/user/Documents/Codex/tablet/outputs/battery-telemetry-02
S=/home/user/tbx505x/worktrees/battery-telemetry-v4
mkdir -p "$S" "$T/build" "$T/raw"
cp "$T"/source/{tbx505x_qg_ro.c,tbx505x_qg_ro_conv.h,tbx505x_qg_ro_ocv.h,tbx505x_qg_cc.h,Kbuild} "$S"/
export PATH=/usr/lib/llvm-22/bin:$PATH
cd "$T/tests"
clang -std=c11 -O1 -g -Wall -Wextra -Werror -fsanitize=address,undefined -fno-sanitize-recover=all test_cc.c -o /tmp/qgcc_test
/tmp/qgcc_test | tee host-test.log
cd "$S"
K="make -C /home/user/tbx505x/worktrees/battery-phase-a-src O=/home/user/tbx505x/worktrees/battery-phase-a-build ARCH=arm64 LLVM=1 LOCALVERSION= W=1 -j4 M=$S"
$K clean >/dev/null
$K PAHOLE=/home/user/tbx505x/session-2026-09-27/abi-repair-01/tooling/dwarves-build/pahole modules 2>&1 | tee "$T/raw/40-compile.log"
llvm-objcopy --remove-section=.BTF --remove-section=.BTF.base tbx505x_qg_ro.ko tbx505x_qg_ro_v4.deploy.ko
cp tbx505x_qg_ro.ko tbx505x_qg_ro_v4.deploy.ko "$T/build/"
{
  echo "## modinfo"; /sbin/modinfo tbx505x_qg_ro_v4.deploy.ko
  echo "## sections"; llvm-readelf -S tbx505x_qg_ro_v4.deploy.ko | grep -iE 'btf|modinfo|text'
  echo "## undefined symbols"; llvm-nm -u tbx505x_qg_ro_v4.deploy.ko
  echo "## regmap write symbols (must be empty)"; llvm-nm -u tbx505x_qg_ro_v4.deploy.ko | grep -iE 'regmap_(write|update|bulk_write|multi_reg_write|field_write)' || echo none
  echo "## warnings in compile log"; grep -ciE 'warning' "$T/raw/40-compile.log" || true
} > "$T/raw/41-module-audit.txt"
cat "$T/raw/41-module-audit.txt"
sha256sum tbx505x_qg_ro.ko tbx505x_qg_ro_v4.deploy.ko
