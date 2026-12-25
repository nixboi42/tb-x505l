#!/usr/bin/env bash
set -u

OUT_DIR=${OUT_DIR:-/tmp/venus-pretest-$(date +%Y%m%d-%H%M%S)}
mkdir -p "$OUT_DIR"

capture() {
    local name=$1
    shift
    "$@" >"$OUT_DIR/$name" 2>&1 || true
}

capture uname.txt uname -a
capture uptime.txt uptime
capture cmdline.txt sh -c 'cat /proc/cmdline'
capture model.txt sh -c 'cat /sys/firmware/devicetree/base/model; printf "\ncompatible:\n"; tr "\000" "\n" </sys/firmware/devicetree/base/compatible'
capture kernel-release.txt sh -c 'uname -r'
capture firmware-files.txt sh -c 'ls -l /lib/firmware/venus* 2>/dev/null'
capture video-devices.txt sh -c 'ls -l /dev/video* /dev/media* 2>/dev/null'
capture lsmod.txt sh -c 'lsmod 2>/dev/null || cat /proc/modules'
capture venus-modules.txt sh -c 'lsmod 2>/dev/null | grep -Ei "venus|videobuf2|qcom_mdt|v4l2" || true'
capture reserved-memory.txt sh -c 'find /sys/firmware/devicetree/base/reserved-memory -maxdepth 2 -type f -o -type d 2>/dev/null | sort'
capture venus-device-tree.txt sh -c 'find /sys/firmware/devicetree/base -iname "*venus*" -o -iname "*video*" 2>/dev/null | sort'
capture iommu.txt sh -c 'find /sys/kernel/iommu_groups -maxdepth 3 -type l -o -type f 2>/dev/null | sort; grep -iE "iommu|smmu" /proc/interrupts 2>/dev/null || true'
capture dmesg-venus.txt sh -c 'dmesg 2>/dev/null | grep -Ei "venus|hfi|firmware|pas|scm|iommu|smmu|fault|fsr|far|fsynr|abort|v4l2|video"'

printf 'pretest capture: %s\n' "$OUT_DIR"
