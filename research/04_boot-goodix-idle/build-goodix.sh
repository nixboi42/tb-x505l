set -eu
b=/home/user/tbx505x/session-2026-09-27/build/display-probe-02-resume1
d=$PWD
m=$(mktemp -d)

cd "$m"
cp "$b"/source/drivers/input/touchscreen/goodix{.c,.h,_fwupload.c} .
printf 'obj-m := goodix_ts.o\ngoodix_ts-y := goodix.o goodix_fwupload.o\n' > Makefile
sed -i '/^#include <linux\/gpio\/consumer.h>/a #include <drm/drm_panel.h>' goodix.h
sed -i '/^struct goodix_ts_data {$/a\	struct drm_panel_follower panel_follower;\n	bool panel_irq_off;' goodix.h
python3 - <<'PY'
from pathlib import Path
p=Path('goodix.c')
s=p.read_text()
i=s.index('static int goodix_configure_dev(')
i=s.rindex('/**',0,i)
s=s[:i]+'''static int goodix_panel_off(struct drm_panel_follower *f)
{
	struct goodix_ts_data *ts = container_of(f, struct goodix_ts_data, panel_follower);

	if (!ts->panel_irq_off) {
		goodix_disable_irq(ts);
		ts->panel_irq_off = true;
		input_mt_sync_frame(ts->input_dev);
		input_sync(ts->input_dev);
	}
	return 0;
}

static int goodix_panel_on(struct drm_panel_follower *f)
{
	struct goodix_ts_data *ts = container_of(f, struct goodix_ts_data, panel_follower);

	if (ts->panel_irq_off) {
		ts->panel_irq_off = false;
		goodix_enable_irq(ts);
	}
	return 0;
}

static const struct drm_panel_follower_funcs goodix_panel_ops = {
	.panel_prepared = goodix_panel_on,
	.panel_unpreparing = goodix_panel_off,
};

'''+s[i:]
i=s.index('	return 0;',s.index('request IRQ failed:',s.index('static int goodix_configure_dev(')))
s=s[:i]+'''	if (ts->client->irq && ts->irq_pin_access_method == IRQ_PIN_ACCESS_NONE &&
	    device_property_present(&ts->client->dev, "panel")) {
		ts->panel_follower.funcs = &goodix_panel_ops;
		goodix_panel_off(&ts->panel_follower);
		error = devm_drm_panel_add_follower(&ts->client->dev, &ts->panel_follower);
		if (error)
			return dev_err_probe(&ts->client->dev, error, "panel follower failed");
		dev_info(&ts->client->dev, "Goodix IRQ follows panel power\\n");
	}

'''+s[i:]
p.write_text(s)
PY
make -s -C "$b" M="$m" ARCH=arm64 LLVM=/usr/lib/llvm-22/bin/ modules
for f in goodix.c goodix.h; do diff -u --label a/$f --label b/$f "$b/source/drivers/input/touchscreen/$f" "$f" || test $? = 1; done > "$d/goodix.patch"
/usr/lib/llvm-22/bin/llvm-strip -g goodix_ts.ko
strings goodix_ts.ko | grep -E 'vermagic=|srcversion=|Goodix IRQ'
zstd -qf goodix_ts.ko -o "$d/goodix_ts.ko.zst"
cd "$d"
cp idle.dtb goodix.dtb
fdtput -tx goodix.dtb /soc@0/display-subsystem@1a00000/dsi@1a94000/panel@0 phandle 505
fdtput -tx goodix.dtb /soc@0/i2c@78b7000/touchscreen@5d panel 505
diff -u <(dtc -qqq -I dtb -O dts idle.dtb) <(dtc -qqq -I dtb -O dts goodix.dtb) || test $? = 1
