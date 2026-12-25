#!/bin/bash
# Rescue initramfs v2: same control initramfs, but init_2nd.sh starts a
# telnet root shell on 172.16.42.1:23 right after USB networking and then
# waits forever (never mounts or boots the root filesystem by itself).
set -euo pipefail
T=$(cd "$(dirname "$0")" && pwd)
W=${RESCUE_WORK:-$HOME/rescue-boot}
cd "$W"
rm -rf x2; mkdir x2; cd x2
zstd -dc ../initramfs | cpio -idm --quiet
python3 - <<'EOF'
p = "init_2nd.sh"
s = open(p).read()
needle = "start_unudhcpd\n"
assert s.count(needle) >= 1
inject = needle + """
# --- rescue: telnet root shell, then wait forever ---
echo "RESCUE: telnet root shell on ${HOST_IP:-172.16.42.1}:23" > /dev/kmsg
printf '#!/bin/sh\\nexec /bin/sh -l\\n' > /sbin/rescue_sh; chmod +x /sbin/rescue_sh
mkdir -p /dev/pts; mount -t devpts devpts /dev/pts 2>/dev/null || true
telnetd -b "${HOST_IP:-172.16.42.1}:23" -l /sbin/rescue_sh
echo "RESCUE: telnetd started" > /dev/kmsg
while :; do sleep 3600; done
"""
s = s.replace(needle, inject, 1)
open(p, "w").write(s)
EOF
grep -n -A3 "rescue: telnet" init_2nd.sh
find . | LC_ALL=C sort | cpio -o -H newc --quiet | zstd -q -19 -T0 > ../initramfs-rescue2
cd ..; ls -la initramfs-rescue2
cp initramfs-rescue2 "$T/"
