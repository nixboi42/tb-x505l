#!/bin/sh
# Run as root on the tablet from ~kerem/display-restore-02
set -eu
cd "$(dirname "$0")"
B=/root/tbx505x-display-restore-02
WANT=4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d
[ "$(uname -r)" = 7.1.3-msm89x7 ]
[ "$(sha256sum sdm429-lenovo-tbx505x.reviewed.dtb | cut -d' ' -f1)" = "$WANT" ]
mkdir -p "$B"
# 1. backup of what is there now (the booting, display-less state)
tar -C / -czf "$B/pre-restore.tar.gz" boot/sdm429-lenovo-tbx505x.dtb boot/dtbs/qcom/sdm429-lenovo-tbx505x.dtb boot/initramfs boot/extlinux/extlinux.conf etc/apk/world
sha256sum "$B/pre-restore.tar.gz" > "$B/pre-restore.tar.gz.sha256"
# 2. reference copy + guard
install -D -m 0644 sdm429-lenovo-tbx505x.reviewed.dtb /usr/local/share/tbx505x-display/sdm429-lenovo-tbx505x.dtb
install -D -m 0755 tbx505x-display-dtb-guard /usr/local/sbin/tbx505x-display-dtb-guard
install -D -m 0644 tbx505x-display-dtb-guard.service /etc/systemd/system/tbx505x-display-dtb-guard.service
install -D -m 0644 tbx505x-display-dtb-guard.path /etc/systemd/system/tbx505x-display-dtb-guard.path
# 3. put reviewed DTB in /boot and in the boot-deploy source dir
/usr/local/sbin/tbx505x-display-dtb-guard
systemctl daemon-reload
systemctl enable tbx505x-display-dtb-guard.service tbx505x-display-dtb-guard.path
systemctl start tbx505x-display-dtb-guard.path
sync
sha256sum /boot/sdm429-lenovo-tbx505x.dtb /boot/dtbs/qcom/sdm429-lenovo-tbx505x.dtb /boot/initramfs /boot/extlinux/extlinux.conf /boot/vmlinuz
echo INSTALL_OK
