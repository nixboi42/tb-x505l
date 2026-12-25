# Install postmarketOS with these patches

**Builds, but not yet tested on a tablet.** On 25 December 2026, steps 1 and 2 produced a complete install image. It
contains the patched kernel and drivers, and its device tree matches the last one that ran on my tablet. Nothing from
step 3 on has been tried with this image. Read the whole page before you start.

postmarketOS was renamed Nura in 2026. The build tool is still called `pmbootstrap`.

## Before you start

- **This erases Android and everything on the tablet.** A mistake can leave it unbootable.
- The tablet must be a TB-X505L or TB-X505X with an unlocked bootloader and a charged battery.
- You need an x86-64 Linux computer or virtual machine with `git`, Python 3.10 or newer, `fastboot` and 25 GB free.
- Back up these partitions and keep the copies off the tablet: `boot`, `dtbo`, `modemst1`, `modemst2`, `fsg` and
  `persist`. The last four are unique to your tablet, and no download can replace them. Reading them needs root on Android.
- Download the [stock firmware](FIRMWARE_SOURCES.md) for your exact model. It is your way back.

| Keys, held while powering on | Opens |
|---|---|
| Power + Volume Down | Lenovo's fastboot |
| Volume Down, just after the screen lights up | lk2nd's fastboot, once lk2nd is installed |

## 1. Set up the build tool

```sh
git clone --depth 1 https://gitlab.nura.eco/nura/pmbootstrap.git
mkdir -p ~/.local/bin
ln -s "$PWD/pmbootstrap/pmbootstrap.py" ~/.local/bin/pmbootstrap
export PATH="$HOME/.local/bin:$PATH"
pmbootstrap init
```

In `pmbootstrap init`, choose channel `edge`, vendor `qcom` and device `msm89x7`. Phosh is the interface this was used with.

## 2. Add the patches and build

```sh
git clone https://github.com/nixboi42/tb-x505l.git
./tb-x505l/install/prepare-pmaports.sh "$(pmbootstrap config aports)"
pmbootstrap checksum linux-postmarketos-qcom-msm89x7
pmbootstrap checksum device-qcom-msm89x7
pmbootstrap build --arch aarch64 linux-postmarketos-qcom-msm89x7
pmbootstrap build --arch aarch64 device-qcom-msm89x7
pmbootstrap install
```

The script stops if postmarketOS has moved past kernel 7.1.3. The patches would then need porting first.

Use an x86-64 computer if you can. My test ran on an ARM machine, where the kernel's own `resolve_btfids` tool failed with
`unknown type name '__u128'`. It needed that type added to `tools/include/linux/types.h` before it would build.

## 3. Flash the bootloader parts

Download `dtbo-lenovo-tbx505x.img` from [dtbo-lk2nd v2025.12.21](https://github.com/barni2000/dtbo-lk2nd/releases/tag/v2025.12.21).
Without this small replacement, lk2nd and the kernel do not get the device tree they expect.

Start the tablet in Lenovo's fastboot and connect it over USB:

```sh
fastboot devices
fastboot flash dtbo dtbo-lenovo-tbx505x.img
pmbootstrap flasher flash_lk2nd
fastboot reboot
```

## 4. Flash the system

Enter lk2nd's fastboot with Volume Down, then check that you are really in lk2nd:

```sh
fastboot getvar product
```

It must say `lk2nd-msm8952`. **If it does not, stop.** Flashing the system from Lenovo's fastboot can soft-brick the tablet.

```sh
pmbootstrap flasher flash_rootfs
fastboot reboot
```

## 5. Finish on the tablet

Load the battery driver now and at every boot:

```sh
echo tbx505x_qg_ro | sudo tee /etc/modules-load.d/tbx505x-qg-ro.conf
sudo modprobe tbx505x_qg_ro
```

Pin the kernel, so an update does not replace it with one that lacks these patches:

```sh
sudo apk add 'linux-postmarketos-qcom-msm89x7=7.1.3-r100'
```

Then check the result:

| Command | Expected |
|---|---|
| `uname -r` | `7.1.3-msm89x7` |
| `ls /sys/class/drm` | A `DSI-1` connector |
| `ls /sys/class/backlight` | One backlight |
| `cat /sys/class/power_supply/battery/capacity` | The battery percentage |

## If something goes wrong

- **Black screen, but the tablet answers over USB or SSH:** run `lsmod | grep panel_inx`. If it prints nothing, the panel module did not load.
- **The display breaks after an update:** the kernel or device tree was replaced. Reinstall the pinned kernel.
- **Emergency mode after a large update:** a systemd 263 update once lost `/usr/bin/udevadm` here. `apk fix` restored it. Avoid partial upgrades.
- **Screen goes black after rotating:** start the compositor with `WLR_DRM_NO_ATOMIC=1`.
- **It does not boot at all:** lk2nd's fastboot still works, so you can flash again from step 4.

## Back to Android

From Lenovo's fastboot, flash your own `boot` and `dtbo` backups, or the ones from the stock firmware for your model.
Then erase the user data, because postmarketOS was stored there:

```sh
fastboot flash dtbo stock-dtbo.img
fastboot flash boot stock-boot.img
fastboot -w
```
