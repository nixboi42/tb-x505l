# Linux and custom Android on the Lenovo Tab M10 HD (TB-X505L)

Mainline Linux (postmarketOS) bring-up, kernel patches, a battery driver, an Android kernel overclock and
rescue tools for the Lenovo Tab M10 HD, 1st gen. SoC: Qualcomm SDM429. Older files call the tablet
TB-X505X; it is a TB-X505L, and the power device tree and config of the two models are byte-identical.

Linux work ran from September to 15 December 2026 and has ended. The tablet now runs LineageOS 17.1 with
an overclocked community kernel.

## What works on Linux 7.1.3-msm89x7

| Part | State |
|---|---|
| Display (MSM DRM, 12 nm DSI PHY, INX ILI9881C) | Works, installed permanently, three software reboots verified |
| GPU | Works with freedreno, about 364 MHz measured maximum |
| Battery level, charging status, current | Works: `tbx505x_qg_ro` v4, a read-only module |
| Charging | Works on the PMI632 hardware defaults. No Linux driver controls it |
| Video decode (Venus) | Works for H.264 through V4L2. Encoding does not |
| Touch (Goodix), Wi-Fi | Work |
| Suspend (s2idle) | RTC wake test passed |
| Full SMB5 charger driver | **Unfinished and unsafe to run.** Stopped without a board schematic |
| Battery temperature | Not implemented |

## Where things are

| Path | Contents |
|---|---|
| [docs/DEVICE.md](docs/DEVICE.md) | Hardware, root causes, Android setup, recovery |
| [docs/FIRMWARE_SOURCES.md](docs/FIRMWARE_SOURCES.md) | Where to get the files that are not included here |
| [patches/](patches/README.md) | Kernel patches, with the base commit and order |
| [drivers/battery-qg-readonly/](drivers/battery-qg-readonly/README.md) | Source of the final battery driver |
| [android/cpu-oc-tooling/](android/cpu-oc-tooling/) | Builds the 2304 MHz / 75 Hz boot image from the community r8 image |
| [android/fastboot-rescue-tools/](android/fastboot-rescue-tools/) | Python fastboot client, sparse unpacker, RAM-boot rescue images |
| [hardware/power-button/](hardware/power-button/) | 3D-printable power key. Dimensions are estimates |
| [research/](research/) | Reports, scripts and results of each experiment |
| [archive/](archive/) | September notes and battery drafts, superseded |

## Before you use anything here

- Flashing can brick the tablet. Back up `modemst1`, `modemst2`, `fsg` and `persist` first; they are unique to each unit.
- The overclock runs close to the vendor voltage limit and was tested on one tablet only.
- Research files are records. Their paths, hashes and commands describe the original machines.

LAN addresses, MAC addresses, UUIDs, home paths and the serial number were replaced with placeholders, so
checksums listed in a report may not match the copy of a text file stored here.

Not included: Lenovo and Qualcomm firmware, boot images, built modules, raw logs and device backups.

## License

Kernel patches and the battery module are GPL-2.0-only, like the kernel. No license has been chosen for the rest yet.
