# Linux on the Lenovo Tab M10 HD (TB-X505L)

This project gets the tablet's real display, GPU, video decoder and battery readings working on a
near-mainline Linux kernel (7.1.3), running postmarketOS. The chip is a Qualcomm SDM429.

**[Install it on your tablet](docs/INSTALL.md)** · [Kernel patches](patches/README.md) · [Hardware notes](docs/DEVICE.md)

## What I added on top of mainline

The starting point was the community [msm89x7 kernel](https://github.com/msm89x7-mainline/linux), a fork of
mainline that already booted this tablet with touch and Wi-Fi. The screen was only a fixed framebuffer left
behind by the bootloader, with no brightness control or GPU.

| Added | Before | Now |
|---|---|---|
| Display: 12 nm DSI PHY driver, panel driver, three fixes | Bootloader framebuffer | Native 800x1280 at 60 Hz, with brightness |
| GPU: enabled in the device tree | Off | Hardware rendering with freedreno |
| Battery: new read-only driver | No battery information | Level, charging status, voltage, current |
| Video: decoder memory enabled | Off | H.264 hardware decoding through V4L2 |
| Touch: follows the panel's power state | Interrupts stayed on with the screen off | No touch interrupts while the screen is off |
| Suspend: volume keys marked as wake sources | Power key, clock and cover only | Volume keys added |

Not working: speakers and cameras were never set up, video encoding fails, there is no battery temperature,
and Firefox does not use the video decoder. Charging works, but the hardware runs it on its own. The
[charger driver](patches/04-charger-port-unfinished) is unfinished and unsafe to use.

## How it works

**Boot.** Lenovo's bootloader starts [lk2nd](https://github.com/msm8916-mainline/lk2nd), a second bootloader.
lk2nd recognizes the tablet, then loads the kernel, initramfs and device tree from the postmarketOS boot partition.

**Display.** Pixels go from the display controller through the DSI block and its PHY to an INX ILI9881C panel.
The kernel had no driver for the SDM429's 12 nm PHY, so I ported one from Qualcomm's Android code. Getting a picture took three fixes:

1. Modules were built with a mismatched `struct module` layout. A newer `pahole` fixed that.
2. The driver dropped its clock vote between panel commands, which left the pixel clock stuck. It now keeps the vote while the panel is on.
3. Three PHY timing values had been copied wrong: `50/90/70` instead of `05/09/07`. Correcting them gave a stable image.

**Battery.** The PMI632 power chip counts charge in hardware. The driver reads that counter, adds it up over
time, and corrects drift using the battery voltage. It never writes to the chip, so it cannot affect charging.

**Video, touch and suspend** are small changes: a few device tree lines, plus a Goodix touch patch that turns
its interrupt off with the panel.

## Get it working on your device

You need an unlocked bootloader, a Linux computer and about an hour. Installing erases the tablet.

1. Back up the tablet, including its stock `boot` and `dtbo` partitions.
2. Run [`install/prepare-pmaports.sh`](install/prepare-pmaports.sh) to add these patches to the postmarketOS build.
3. Build and flash with `pmbootstrap`.

Follow the [full guide](docs/INSTALL.md) for the commands, checks and way back to Android.

**Builds, but not yet tested on a tablet.** The patches ran on mine, and this packaged version builds a complete install
image. I no longer have the tablet at hand, so nobody has flashed that image yet.

## Also in this repository

- [android/](android/): CPU overclock and 75 Hz tooling for Android, plus fastboot rescue tools
- [hardware/power-button/](hardware/power-button/): 3D-printable power key
- [research/](research/) and [archive/](archive/): experiment records and older drafts. Their commands describe the original machines
- [docs/FIRMWARE_SOURCES.md](docs/FIRMWARE_SOURCES.md): where to get firmware, which is not included here

The Linux work ended in December 2026, and my tablet now runs LineageOS. Older files say TB-X505X. That is the
sister model, whose power device tree and configuration are identical.

## License

[GPL-2.0-only](LICENSE), like the Linux kernel. The one exception is Google's
[`mkdtboimg`](archive/2026-09-bringup-notes/scripts/mkdtboimg), which stays under Apache 2.0.
