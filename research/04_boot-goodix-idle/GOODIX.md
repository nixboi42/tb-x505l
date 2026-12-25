# TB-X505X touchscreen, 14 December 2026

The installed v2 driver is for Linux 7.1.3-msm89x7. The first build was rejected due to a module structure size mismatch. Do not reinstall v1. Use the display-clean build tree in build-goodix-v2.sh. The original and v2 module sections for struct module both measure 0x500 bytes.

The panel phandle in goodix.dtb lets the Goodix driver register a DRM panel follower. It synchronously disables the IRQ before panel shutdown and releases outstanding multitouch contacts. It enables the IRQ after panel preparation. The tablet uses its power key to wake. This addresses screen-off I²C access and does not assign an unverified AVDD28 regulator.

The fast-boot archive was preserved except for the module. The installed initramfs SHA-256 is 98b44cf90753ea7b840034dd8f35a4f59ef57712014a32242f15de8d535afd2d. The installed compressed module SHA-256 is b815bd3f63ef7f25dbed2b2ec2067aacb21e1e49c0e8d41bda2ba9a0ae1676ab. The kernel and module package may replace this change on upgrade. Rebuild for any new kernel and check the device tree before deploying.

After reboot the kernel identified ID 9111 and logged “Goodix IRQ follows panel power”. Three 10-second screen-off checks recorded unchanged IRQ counts of 400, 406 and 408 respectively. No Goodix I²C errors occurred.

After 30 seconds settling on battery, three consecutive runs of measure.sh averaged 0.285960, 0.273087 and 0.304193 W, or 0.287747 W overall. Each run sampled 30 times at two-second intervals. The Goodix interrupt count stayed at 765. Wi-Fi and SSH stayed connected, all four CPUs were online and the ceiling was 2016000 kHz.

To retest from a logged-in Wayland session over SSH, run `sh ~/idle-test/verify-goodix.sh`. It cycles the screen three times and restores the original display state.

The root-owned backup in /var/backups/tbx505x-before-goodix contains the pre-change fast-boot image, module, DTB and guard. To restore while the installed hashes still match, save work and run from PowerShell

    ssh -t kerem@<LAN-IP> 'sudo sh ~/idle-test/install-goodix-v2.sh rollback && sudo reboot'
