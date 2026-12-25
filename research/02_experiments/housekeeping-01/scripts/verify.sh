#!/bin/sh
# Read-only check of everything the housekeeping must keep. Run as kerem.
# Usage: sh ~/housekeeping/verify.sh > ~/housekeeping/out/verify-<label>.txt
k=7.1.3-msm89x7
s() { echo; echo "== $*"; }
s kernel; uname -r; cat /proc/cmdline
s pins; grep -nE '^(linux-postmarketos|tablet-shell|omarchy-a|labwc-omarchy|quickshell|!gnome)' /etc/apk/world
s versions
for p in linux-postmarketos-qcom-msm89x7 tablet-shell omarchy-a labwc-omarchy quickshell systemd linux-pam greetd greetd-phrog postmarketos-mkinitfs boot-deploy networkmanager flatpak; do
  apk list -I "$p" 2>/dev/null | cut -d' ' -f1
done
s dtb
sha256sum /boot/sdm429-lenovo-tbx505x.dtb /boot/dtbs/qcom/sdm429-lenovo-tbx505x.dtb /usr/local/share/tbx505x-display/sdm429-lenovo-tbx505x.dtb
grep '^WANT=' /usr/local/sbin/tbx505x-display-dtb-guard
systemctl is-enabled tbx505x-display-dtb-guard.path tbx505x-display-dtb-guard.service
systemctl is-active tbx505x-display-dtb-guard.path
ls -l /boot/initramfs /boot/vmlinuz; sha256sum /boot/initramfs /boot/vmlinuz
cat /etc/mkinitfs/modules/*
s extra modules; sha256sum /lib/modules/$k/extra/*.ko; cat /etc/modules-load.d/*.conf
lsmod | grep -E '^(tbx505x_qg_ro|nfnetlink_queue|nft_queue|venus_core|venus_dec|panel_inx)' | cut -d' ' -f1
s battery
for f in status capacity voltage_now current_now; do printf '%s=' $f; cat /sys/class/power_supply/battery/$f 2>&1; done
s zapret; systemctl is-active zapret; systemctl is-enabled zapret; ps | grep '[n]fqws' | head -2
s dns; resolvectl status 2>&1 | grep -E 'Link|Current DNS|DNS Servers|DNSOverTLS'
getent hosts example.com
s pam; sha256sum /etc/pam.d/systemd-user /usr/lib/pam.d/systemd-user; grep -c pam_selinux /usr/lib/pam.d/systemd-user; ls /lib/security/pam_selinux.so /usr/lib/security/pam_selinux.so 2>&1
s session
systemctl is-active greetd user@10000.service
sha256sum /usr/lib/systemd/system/greetd.service.d/* /etc/tablet-session/greetd-autologin.toml /etc/phrog/greetd-config.toml
ps -o pid,args | grep -E '[t]ablet-(session|shell|lock)|[l]abwc' | head
s venus; cat /sys/class/video4linux/*/name
s flatpak; flatpak list --user --app --columns=application,version 2>&1 | grep -i mcpi
s config hashes
sha256sum /etc/NetworkManager/conf.d/* /etc/systemd/resolved.conf.d/* /etc/tuned/ppd.conf /etc/doas.conf 2>&1
ls /etc/NetworkManager/conf.d /etc/systemd/resolved.conf.d
s apk-new files; find /etc -name '*.apk-new' 2>/dev/null
s failed units; systemctl --failed --no-legend --no-pager
s free; df -h / /boot
