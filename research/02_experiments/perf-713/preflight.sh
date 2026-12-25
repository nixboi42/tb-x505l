set -eu
base=$HOME/tbx505x/session-2026-09-27
src=$(readlink -f "$base/display-clean-build-01/build/source")
p=$base/abi-repair-01/tooling/dwarves-build/pahole
"$p" --version
sha256sum ../battery-telemetry-01/source/*.c ~/tbx505x/worktrees/battery-telemetry-src/*.c
ls -l ../../idle/*zst
zstd -dc ../../idle/initramfs.goodix | cpio -it 2>/dev/null | grep -E 'goodix|tbx505|panel-inx|modules.dep|msm.ko|venus' | head -30
df -h /mnt/c
ls -la "$base/abi-repair-01/tooling/"
grep -E '^CONFIG_(DRM_PANEL_INX|DRM_MSM_DSI_12NM|DEBUG_INFO_BTF|PAHOLE_VERSION)' "$base/display-clean-build-01/build/.config"
command -v depmod || ls /sbin/depmod; grep -n 'tbx505\|inx\|12NM' "$src/drivers/gpu/drm/msm/Kconfig" | head
ls /usr/bin/*objcopy*; du -sh "$base/display-clean-build-01/build"
