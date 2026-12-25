#!/bin/sh
set -eu
. /root/tbx505x-display-probe-12-stock-phy/tools/common.sh
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$STATE/expected-boot-id")" ]
[ -e "$STATE/msm-attempted.flag" ]
sh "$ROOT/tools/capture.sh" "$STATE/final-post-probe"
{
    for f in /sys/kernel/debug/clk/clk_summary /sys/kernel/debug/regulator/regulator_summary; do
        [ -r "$f" ] || continue
        printf '\nFILE %s\n' "$f"
        timeout 3 cat "$f" || :
    done
} > "$STATE/final-clock-regulator.txt" 2>&1
cat "$STATE/final-clock-regulator.txt"
sha256sum /boot/extlinux/extlinux.conf /boot/vmlinuz /boot/initramfs /boot/sdm429-lenovo-tbx505x.dtb > "$STATE/final-boot-artifacts.sha256"
find /lib/modules/7.1.3-msm89x7 -type f -exec sha256sum {} + | sort > "$STATE/final-lib-modules.sha256"
cmp "$STATE/final-lib-modules.sha256" /root/tbx505x-display-probe-02/state/stage-b-baseline/lib-modules.before.sha256
python3 "$ROOT/tools/package.py" > "$STATE/final-preserved-package-check.txt"
cat "$STATE/events.log" "$STATE/final-boot-artifacts.sha256" "$STATE/final-preserved-package-check.txt"
printf 'FULL_DMESG_BEGIN\n'
dmesg
printf 'FULL_DMESG_END\n'
bundle=$ROOT/probe12-stock-phy-tablet-state.tar.gz
[ ! -e "$bundle" ]
tar -czf "$bundle" -C "$ROOT" state TOOLS.sha256 package/SHA256SUMS package/PAYLOAD_MANIFEST.tsv package/ABI_REPORT.md package/BUILD_PROVENANCE.md
sha256sum "$bundle"
printf 'PROBE12_TABLET_EVIDENCE_PRESERVED_STOP\n'
