set -eu
zstd -dc ../../idle/pre-goodix.zst | cpio -it 2>/dev/null | grep -c '\.ko'
zstd -dc ../../idle/pre-goodix.zst | cpio -i --to-stdout init init_functions.sh 2>/dev/null | grep -nE '7\.1|modprobe|\.ko|modules/' | head -25
cat ~/perf713-series/control/live.diff || :
ls -l ~/perf713-series/src/drivers/gpu/drm/panel/msm89x7-generated/*inx* | head
cat ~/perf713-series/src/scripts/Makefile.modinst | grep -nE 'compress|zst|INSTALL_MOD_PATH|depmod|strip' | head -24
