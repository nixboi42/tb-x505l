#!/bin/sh
set -eu
old=f453ed32f7379876c0c5a183d6603faf3cff90beab5913d3729510948999568d
new=b1fbca7da1df0826c5f4c1f6c6d9fd54f6d226a915f65eae061883fb147f43ca
candidate=/home/user/.local/share/tablet-native/initramfs.fast
backup=/boot/initramfs.before-tablet-fast
verify() {
    printf '%s  %s\n' "$1" "$2" | sha256sum -c -
}
cd /boot
mountpoint -q /boot
verify a9bdef0b8aeb80231576b4859bd80d2fb7a7e0387bb594111309b4cfa5f7022d vmlinuz
verify d7c10e0534548af23d1c9b237b8b46137834793d1148d709c7a798de01faaa5f extlinux/extlinux.conf
case ${1:-check} in
check|install)
    grep -qx CONFIG_RD_ZSTD=y config
    test "$(cat /sys/block/loop0/loop/backing_file)" = /dev/mmcblk0p58
    verify "$old" initramfs
    verify "$new" "$candidate"
    if [ "${1:-check}" = check ]; then exit 0; fi
    test "$(id -u)" = 0
    if [ ! -e "$backup" ]; then cp -p initramfs "$backup"; fi
    verify "$old" "$backup"
    sync
    source=$candidate
    want=$new ;;
restore)
    test "$(id -u)" = 0
    verify "$new" initramfs
    verify "$old" "$backup"
    source=$backup
    want=$old ;;
*) exit 2 ;;
esac
tmp=$(mktemp /boot/.initramfs.XXXXXX)
trap 'rm -f "$tmp"' EXIT
cat "$source" > "$tmp"
chmod 644 "$tmp"
verify "$want" "$tmp"
sync
mv -f "$tmp" /boot/initramfs
sync
verify "$want" /boot/initramfs
echo "Boot archive updated. Current session unchanged."
