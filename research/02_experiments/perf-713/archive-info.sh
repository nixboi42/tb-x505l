set -eu
sha256sum ../../idle/*goodix*zst ../../idle/initramfs.goodix
zstd -dc ../../idle/initramfs.goodix | cpio -it 2>/dev/null | grep -E 'modules/[^/]+/[^/]+$|etc/modules|^lib$|init$' | head -45
/sbin/depmod --version; ls -l /usr/bin/zstd
ls -l ~/perf713-series/src/drivers/gpu/drm/panel/msm89x7-generated/*inx* | head
cat ~/perf713-series/control/live.diff
grep -E '(^CONFIG_(KALLSYMS|LOCALVERSION|MODULE_COMPRESS))' ~/perf713-series/control/config
