#!/bin/sh
set -eu
cd /home/user/idle-test
test "$(uname -r)" = 7.1.3-msm89x7
name=sdm429-lenovo-tbx505x.dtb
ref=/usr/local/share/tbx505x-display/$name
guard=/usr/local/sbin/tbx505x-display-dtb-guard
mod=/lib/modules/7.1.3-msm89x7/kernel/drivers/input/touchscreen/goodix_ts.ko.zst
img=/boot/initramfs
bak=/var/backups/tbx505x-before-goodix
old=48d1d15cf256d1f2cbe70a74a766fe89f66d7233bf9c80e7ef8320bcf94f2961
new=d19a11a0e5965b0cb00ee2761d38a95bbb7bb2c115e2ed2745760c7a98385403
om=17b967deb139731919402608d3693bef6f89d4daf64593cc481d7e222ab80e8c
nm=917f433fb1d986b235c1d29b0efa402797e62c3f57655382da8c7b8f0cd42443
oi=b1fbca7da1df0826c5f4c1f6c6d9fd54f6d226a915f65eae061883fb147f43ca
ni=030e17b0cb6e6914932fa38ec7a3157235dbc431b01c64742c0ac45a4aa06de6
check() { echo "$1  $2" | sha256sum -c -; }
state() {
 for f in "$ref" /boot/$name /boot/dtbs/qcom/$name; do check "$1" "$f"; done
 grep -qx "WANT=$1" "$guard"
 check "$2" "$mod"
 check "$3" "$img"
}
replace_file() {
 cp "$1" "$2.goodix-next"
 chmod 644 "$2.goodix-next"
 check "$3" "$2.goodix-next"
 mv -f "$2.goodix-next" "$2"
}
restore() {
 set -e
 check "$old" "$bak/base.dtb"
 check "$om" "$bak/module"
 check "$oi" "$bak/image"
 grep -qx "WANT=$old" "$bak/guard"
 replace_file "$bak/base.dtb" "$ref" "$old"
 cp -p "$bak/guard" "$guard.next"
 mv "$guard.next" "$guard"
 "$guard"
 replace_file "$bak/module" "$mod" "$om"
 replace_file "$bak/image" "$img" "$oi"
 sync
 state "$old" "$om" "$oi"
}
case ${1:-install} in
 rollback) test "$(id -u)" = 0; state "$new" "$nm" "$ni"; restore; exit;;
 check|install) ;;
 *) exit 2;;
esac
state "$old" "$om" "$oi"
check "$new" goodix.dtb
check "$nm" goodix_ts.ko.zst
check "$ni" initramfs.goodix
zstd -qt initramfs.goodix
test "${1:-install}" != check || exit 0
test "$(id -u)" = 0
mkdir -p /var/backups
mkdir -m 700 "$bak"
cp -p "$guard" "$bak/guard"
cp "$ref" "$bak/base.dtb"
cp "$mod" "$bak/module"
cp "$img" "$bak/image"
check "$old" "$bak/base.dtb"
check "$om" "$bak/module"
check "$oi" "$bak/image"
sync
trap 'trap - EXIT; restore; exit 1' EXIT
trap 'exit 1' HUP INT TERM
replace_file goodix_ts.ko.zst "$mod" "$nm"
replace_file initramfs.goodix "$img" "$ni"
replace_file goodix.dtb "$ref" "$new"
sed -i "s/^WANT=$old$/WANT=$new/" "$guard"
"$guard"
sync
state "$new" "$nm" "$ni"
trap - EXIT HUP INT TERM
echo "Goodix installed. Reboot to activate."
