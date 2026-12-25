#!/bin/sh
# TB-X505X: let the volume keys wake the tablet from s2idle.
# The new DTB = live d19a11a0 + one boolean property `wakeup-source` in
# /gpio-keys/key-volup (Volume Up, TLMM 91) and in the PM8953 resin node (Volume Down).
# Nothing else differs (dtc diff in NOTES.md). Takes effect after a reboot.
#
#   sh ~/suspend-test/wake-dtb.sh             read-only check
#   sudo sh ~/suspend-test/wake-dtb.sh install
#   sudo sh ~/suspend-test/wake-dtb.sh rollback   (back to d19a11a0)
set -eu
cd /home/user/suspend-test
old=d19a11a0e5965b0cb00ee2761d38a95bbb7bb2c115e2ed2745760c7a98385403
new=088cb322b015ebd2a854c8713823de429517df567ebcc020b399f040254bfe8c
name=sdm429-lenovo-tbx505x.dtb
ref=/usr/local/share/tbx505x-display/$name
guard=/usr/local/sbin/tbx505x-display-dtb-guard
backup=$ref.pre-wake
check() { echo "$1  $2" | sha256sum -c - >/dev/null || { echo "FAIL hash $2"; exit 1; }; }
[ "$(uname -r)" = 7.1.3-msm89x7 ]
case ${1:-check} in
 rollback) src=$backup; from=$new; to=$old;;
 install|check) src=wake.dtb; from=$old; to=$new;;
 *) echo "usage: $0 [check|install|rollback]"; exit 2;;
esac
[ "${1:-check}" = check ] && { check "$new" wake.dtb; check "$old" /boot/$name; check "$old" "$ref"; grep -qx "WANT=$old" "$guard"; echo "check ok: live is d19a11a0, wake.dtb is 088cb322; nothing changed"; exit 0; }
[ "$(id -u)" = 0 ]
check "$to" "$src"
for f in "$ref" /boot/$name /boot/dtbs/qcom/$name; do [ -e "$f" ] && check "$from" "$f"; done
grep -qx "WANT=$from" "$guard"
if [ "$1" = install ]; then
 cp -n "$ref" "$backup"; check "$old" "$backup"
 cp -pn "$guard" "$guard.pre-wake"
fi
cp "$src" "$ref.tmp"; check "$to" "$ref.tmp"; mv "$ref.tmp" "$ref"
sed -i "s/^WANT=$from$/WANT=$to/" "$guard"
"$guard"
sync
for f in "$ref" /boot/$name; do check "$to" "$f"; done
echo "$1 done: /boot DTB is now ${to%${to#????????}}. Reboot to use it."
