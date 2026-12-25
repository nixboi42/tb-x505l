#!/bin/sh
set -eu
HERE=$(CDPATH= cd "$(dirname "$0")" && pwd -P)
PKG=$(CDPATH= cd "$HERE/.." && pwd -P)
. "$HERE/common.sh"
verify_package_sums >/dev/null || die 'package SHA256SUMS failed'
verify_payload_hashes || die 'one or more payload hash mismatches'
no_forbidden_payload || die 'forbidden Image/boot.img or failed hash found'
verify_msm_abi_evidence || die 'patched/traced MSM ABI evidence is incomplete or mismatched'
if check_stage_b_baseline; then pass 'verified Stage B baseline recheck passed'; else die 'Stage B baseline not proven; native probe forbidden'; fi
for n in msm ubwc_config panel_inx_ili9881c_800p; do
    if module_loaded "$n"; then die "custom/stock $n already loaded; no unload will be attempted"; fi
done
[ -d "/lib/modules/$EXPECTED_RELEASE" ] || die 'stock module tree absent'
[ -r "/lib/modules/$EXPECTED_RELEASE/modules.dep" ] || die 'stock modules.dep absent'
[ -w "$PKG" ] || die 'package directory not writable for logs'
need_tool modprobe; need_tool insmod; need_tool dmesg
expected_vermagic='7.1.3-msm89x7 SMP preempt mod_unload aarch64'
if command -v modinfo >/dev/null 2>&1; then
    for f in "$PKG"/payload/modules/*.ko; do
        actual=$(modinfo -F vermagic "$f") || die "cannot read vermagic of $f"
        [ "$actual" = "$expected_vermagic" ] || die "vermagic mismatch: $f: $actual"
    done
    pass 'all three module vermagic values match running release/ABI'
else
    [ "$(grep -Fc "VERMAGIC=$expected_vermagic" "$PKG/evidence/module-metadata.txt")" = 3 ] || die 'verified static metadata lacks expected vermagic for all three modules'
    warn 'target modinfo unavailable; exact payload hashes bind the VM-verified vermagic metadata'
fi
[ -r "$PKG/evidence/stock-dependencies.txt" ] || die 'derived stock dependency list absent'
while IFS= read -r dep; do
    [ -n "$dep" ] || continue
    case "$dep" in *[!a-zA-Z0-9_-]*) die "invalid dependency name: $dep";; esac
    [ "$dep" != msm ] && [ "$dep" != ubwc_config ] || die 'stock dependency list contains forbidden module'
    found=$(find "/lib/modules/$EXPECTED_RELEASE" -type f -name "$dep.ko*" -print | head -n 1)
    [ -n "$found" ] || die "stock dependency missing: $dep"
    pass "stock dependency $dep: $found"
done < "$PKG/evidence/stock-dependencies.txt"
pass 'Stage B preflight passed; exact-path insmod is statically viable'
