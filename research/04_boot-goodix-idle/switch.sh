#!/bin/sh
set -eu
cd /home/user/idle-test
old=4e77ed68924908f157c5d17725f8abfb3803e48d3f296b0c20453b91533e38e5
new=48d1d15cf256d1f2cbe70a74a766fe89f66d7233bf9c80e7ef8320bcf94f2961
name=sdm429-lenovo-tbx505x.dtb
ref=/usr/local/share/tbx505x-display/$name
guard=/usr/local/sbin/tbx505x-display-dtb-guard
backup=$ref.pre-idle
check() { echo "$1  $2" | sha256sum -c -; }
[ "$(uname -r)" = 7.1.3-msm89x7 ]
case ${1:-check} in
 rollback) src=$backup; from=$new; to=$old;;
 install|check) src=idle.dtb; from=$old; to=$new;;
 *) exit 2;;
esac
check "$to" "$src"
for f in "$ref" /boot/$name /boot/dtbs/qcom/$name; do check "$from" "$f"; done
grep -qx "WANT=$from" "$guard"
[ "${1:-check}" != check ] || exit 0
[ "$(id -u)" = 0 ]
if [ "$1" = install ]; then
 cp -n "$ref" "$backup"
 check "$old" "$backup"
 cp -pn "$guard" "$guard.pre-idle"
fi
cp "$src" "$ref.tmp"
check "$to" "$ref.tmp"
mv "$ref.tmp" "$ref"
sed -i "s/^WANT=$from$/WANT=$to/" "$guard"
"$guard"
sync
for f in "$ref" /boot/$name /boot/dtbs/qcom/$name; do check "$to" "$f"; done
