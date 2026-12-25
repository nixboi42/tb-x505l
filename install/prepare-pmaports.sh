#!/bin/sh
# Add the TB-X505L patches to a pmaports checkout, so pmbootstrap builds a kernel for the tablet.
# Usage: ./prepare-pmaports.sh /path/to/pmaports
set -eu
here=$(cd "$(dirname "$0")" && pwd)
ports=${1:?usage: $0 /path/to/pmaports}
kernel=$ports/device/testing/linux-postmarketos-qcom-msm89x7
device=$ports/device/testing/device-qcom-msm89x7
config=$kernel/config-postmarketos-qcom-msm89x7.aarch64

for f in "$kernel/APKBUILD" "$config" "$device/modules-initfs"; do
	[ -f "$f" ] || { echo "not found: $f" >&2; exit 1; }
done
if grep -q tbx505l "$kernel/APKBUILD"; then
	echo "already prepared: $ports" >&2
	exit 1
fi
if ! grep -qx 'pkgver=7.1.3' "$kernel/APKBUILD"; then
	echo "these patches are for kernel 7.1.3, but pmaports has $(grep '^pkgver=' "$kernel/APKBUILD")" >&2
	exit 1
fi

names=
for p in "$here"/patches/tbx505l-*.patch; do
	cp "$p" "$kernel/"
	names="$names $(basename "$p")"
done

# A high pkgrel makes the local build win over the binary package of the same version.
sed -i -e 's/^pkgrel=.*/pkgrel=100/' "$kernel/APKBUILD"
awk -v names="$names" '
	/^source="/ { insrc = 1 }
	insrc && /^"$/ { n = split(names, a, " "); for (i = 1; i <= n; i++) print "\t" a[i]; insrc = 0 }
	{ print }
' "$kernel/APKBUILD" > "$kernel/APKBUILD.new"
cat "$kernel/APKBUILD.new" > "$kernel/APKBUILD"
rm "$kernel/APKBUILD.new"

cat >> "$config" <<'EOF'
CONFIG_DRM_MSM_DSI_12NM_PHY=y
CONFIG_DRM_PANEL_INX_ILI9881C_800P=m
CONFIG_BATTERY_TBX505X_QG_RO=m
EOF

# The panel module has to be in the initramfs, next to msm.
echo panel_inx_ili9881c_800p >> "$device/modules-initfs"
sed -i -e 's/^pkgrel=.*/pkgrel=100/' "$device/APKBUILD"

echo "Prepared. Now run:"
echo "  pmbootstrap checksum linux-postmarketos-qcom-msm89x7"
echo "  pmbootstrap checksum device-qcom-msm89x7"
