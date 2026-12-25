#!/bin/sh
printf '\n=== PHOC_FULL_BOOT_LOG ===\n'
journalctl -b _COMM=phoc --no-pager
printf '\n=== GPU_DEBUG_IDENTITY ===\n'
head -n 55 /sys/kernel/debug/dri/1/gpu
printf '\n=== SOURCE_HEADER ===\n'
cat /usr/include/libdrm/msm_drm.h /usr/include/libdrm/freedreno_drmif.h 2>/dev/null
printf '\n=== PACKAGE_VERSIONS ===\n'
apk info -v mesa mesa-egl mesa-gles mesa-gbm mesa-dri-gallium phoc wlroots 2>/dev/null
printf '\n=== IOMMU_DT ===\n'
for f in /sys/firmware/devicetree/base/soc@0/iommu@1e20000/* /sys/firmware/devicetree/base/soc@0/gpu@1c00000/opp-table/*/*; do [ -f "$f" ] && { printf '\n%s\n' "$f"; od -An -tx1 "$f"; }; done
printf '\n=== OPEN_DRM_FDS ===\n'
ls -l /proc/5593/fd | grep /dev/dri
printf '\n=== CURRENT_NATIVE_STATE ===\n'
cat /sys/kernel/debug/dri/1/state
printf '\n=== MODULE_IDENTITY ===\n'
cat /sys/module/msm/parameters/separate_gpu_drm /sys/module/msm/parameters/no_gpu
printf '\n=== GPU_LOGS ===\n'
dmesg | grep -Ei 'adreno|a5xx|gpu|firmware|zap|iommu|smmu|fault|ring|hang|timeout|devfreq|regulator|clock|opp'
