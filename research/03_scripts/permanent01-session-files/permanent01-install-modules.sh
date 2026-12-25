#!/bin/sh
set -eu
b=/root/tbx505x-display-permanent-01
p=/root/tbx505x-cleanup-counter-09/package
k=/lib/modules/7.1.3-msm89x7
test "$(cat /proc/sys/kernel/random/boot_id)" = <UUID>
test ! -e "$b/modules-installed"
test "$(sha256sum "$b/pre-install.tar.gz" | cut -d' ' -f1)" = fc296481492b5f617b349a606c2e197749f4c4dd53dcb249cff4fca2bb1ff804
(cd "$p"; tr -d '\r' < SHA256SUMS | sha256sum -c -)
test "$(sha256sum "$p/payload/modules/msm.ko" | cut -d' ' -f1)" = cdae6297c19428f9421bbaaf831745b871396dd7a8fb2219079468c8a918ff74
test "$(sha256sum "$p/payload/modules/ubwc_config.ko" | cut -d' ' -f1)" = 397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953
test "$(sha256sum "$p/payload/modules/panel-inx-ili9881c-800p.ko" | cut -d' ' -f1)" = 785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6
test "$(sha256sum /boot/sdm429-lenovo-tbx505x.dtb | cut -d' ' -f1)" = 4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d
mkdir "$b/compressed"
for n in msm ubwc_config panel-inx-ili9881c-800p; do
 zstd -q -T1 -19 "$p/payload/modules/$n.ko" -o "$b/compressed/$n.ko.zst"
 zstd -dc "$b/compressed/$n.ko.zst" | sha256sum
done
install -m 644 "$b/compressed/msm.ko.zst" "$k/kernel/drivers/gpu/drm/msm/msm.ko.zst"
install -m 644 "$b/compressed/ubwc_config.ko.zst" "$k/kernel/drivers/soc/qcom/ubwc_config.ko.zst"
test ! -e "$k/kernel/drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.ko.zst"
install -m 644 "$b/compressed/panel-inx-ili9881c-800p.ko.zst" "$k/kernel/drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.ko.zst"
depmod -a 7.1.3-msm89x7
for n in msm ubwc_config panel-inx-ili9881c-800p; do
 f=$(modinfo -n "$n"); echo "CANONICAL $n $f"; modinfo -F vermagic "$n"
 zstd -dc "$f" | sha256sum
 modprobe --show-depends "$n"
done
modprobe -R 'of:NpanelT(null)Cinx,ili9881c-800p'
modprobe --show-depends 'of:Ndisplay-subsystemT(null)Cqcom,mdss'
test ! -e /etc/mkinitfs/modules/50-tbx505x-display.modules
printf 'panel-inx-ili9881c-800p\n' > /etc/mkinitfs/modules/50-tbx505x-display.modules
touch "$b/modules-installed"
sync
mkdir "$b/generated"
mkinitfs -no-bootdeploy -d "$b/generated"
printf '\nGENERATED_FILES\n'; find "$b/generated" -type f -exec ls -l {} \; -exec sha256sum {} \;
printf '\nUNCHANGED_BOOT\n'; sha256sum /boot/vmlinuz /boot/extlinux/extlinux.conf /boot/initramfs /boot/sdm429-lenovo-tbx505x.dtb
