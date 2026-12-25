#!/bin/sh
set -eu
HERE=$(CDPATH= cd "$(dirname "$0")" && pwd -P)
PKG=$(CDPATH= cd "$HERE/.." && pwd -P)
. "$HERE/common.sh"
errors=0
check() { if "$@"; then pass "$*"; else fail "$*"; errors=$((errors + 1)); fi; }
for tool in sha256sum cp mv mkdir grep sed awk cat sync modprobe insmod lsmod dmesg find tr readlink id uname date tee sleep head basename dirname; do
    if command -v "$tool" >/dev/null 2>&1; then pass "tool $tool"; else fail "missing tool $tool"; errors=$((errors + 1)); fi
done
if [ "$(id -u)" = 0 ]; then pass 'running as root'; else warn 'root required for Stage A/B and full dmesg capture'; fi
check test "$(uname -r)" = "$EXPECTED_RELEASE"
check test "$(uname -m)" = aarch64
check compatible_has lenovo,tbx505x
check compatible_has qcom,sdm429
if [ -r /proc/device-tree/model ]; then
    model=$(tr -d '\000' < /proc/device-tree/model)
    check test "$model" = 'Lenovo Tab M10 HD'
else warn 'live DT model not readable'; fi
if module_loaded msm; then fail 'msm is already loaded'; errors=$((errors + 1)); else pass 'msm unloaded'; fi
check check_simpledrm
check test -e /dev/dri/card0
check check_extlinux
check test -d "/lib/modules/$EXPECTED_RELEASE"
check verify_payload_hashes
check verify_package_sums
check no_forbidden_payload
if [ -r "$ACTIVE_DTB" ]; then pass "current DTB SHA256 $(file_hash "$ACTIVE_DTB") at $ACTIVE_DTB"; else fail "active DTB not readable: $ACTIVE_DTB"; errors=$((errors + 1)); fi
if [ "$errors" -ne 0 ]; then fail "preflight blocked: $errors check(s) failed"; exit 1; fi
pass 'preflight checks passed; this script changed nothing'
