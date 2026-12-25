#!/bin/sh
# Remove the boot-time install of tbx505x_qg_ro. Run as root.
set -eu
KREL=7.1.3-msm89x7
rm -f /etc/modules-load.d/tbx505x-qg-ro.conf "/lib/modules/$KREL/extra/tbx505x_qg_ro.ko"
rmdir "/lib/modules/$KREL/extra" 2>/dev/null || true
depmod -a "$KREL"
rmmod tbx505x_qg_ro 2>/dev/null || true
echo "removed; depmod index backups remain under /root/tbx505x-qg-ro-backup-*"
