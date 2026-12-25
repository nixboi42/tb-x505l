# Offline rollback — prepared before boot configuration changes

Current successful boot: <UUID>.
Backup on tablet: /root/tbx505x-display-permanent-01/pre-install.tar.gz.
Off-tablet: PRE_INSTALL.tar.gz beside this file.
SHA256: fc296481492b5f617b349a606c2e197749f4c4dd53dcb249cff4fca2bb1ff804.
Contains prior full lib/modules/7.1.3-msm89x7 tree, boot/extlinux/extlinux.conf, boot/initramfs, reviewed DTB, etc/modprobe.d and etc/mkinitfs. Kernel and bootloader are not modified.

Storage is a nested MBR image on userdata /dev/mmcblk0p58 (PARTNAME=userdata, PARTUUID=<UUID>), not an Android filesystem. Normal Linux loop0p1 is ext2 boot UUID <UUID>, loop0p2 ext4 root UUID <UUID>.

Offline recovery uses the installed postmarketOS initramfs USB ACM debug shell, not an assumed TWRP installation. Audited init_functions.sh check_keys() recognizes Volume Down/Left Ctrl; debug_shell() configures USB ACM, starts root getty on ttyGS0 and remains in initramfs before switching root. This is independent of Wi-Fi and SSH. User states files are not important; backup remains preserved nonetheless. This recovery path is verified in the installed code, not hardware-tested in this task. A kernel/USB failure before the debug shell would still require external recovery; the kernel and USB stack are unchanged here.

To recover without networking: let lk2nd pass its own key-selection window, then hold Volume Down during the postmarketOS startup splash to invoke check_keys() (do not hold it early or lk2nd enters fastboot). Connect USB, open the new USB serial COM port with a serial terminal, and use the root initramfs shell. Verify filesystem UUIDs and mount loop0p2 at /mnt/tbx505x-rollback, then loop0p1 at /mnt/tbx505x-rollback/boot. If loop names differ, use blkid to select the exact recorded UUIDs. Run the offline restore script kept inside root's backup directory. It verifies mounted UUIDs and backup checksum before restoring. After sync/unmount, reboot to the restored blacklist baseline. USB serial uses no Wi-Fi, DHCP or SSH.

Alternative, if a working USB ADB recovery is available:

In a confirmed recovery with USB ADB (no Wi-Fi/SSH required): identify userdata by PARTNAME/PARTUUID, inspect its nested partition table, attach a loop device with partition scanning (or map the verified offsets with available recovery tools), verify both filesystem UUIDs before mounting. Mount root and its boot partition at an isolated /mnt/tbx505x-rollback root. Push this archive by USB ADB, verify its SHA256, restore the prior archive paths under that mount. Remove ONLY newly-added INX module and 50-tbx505x-display.modules override if installed (they were absent before); preserve unrelated files. Restore prior module-index files from full-tree archive. Verify old extlinux/initramfs/DTB hashes in ARTIFACT_MANIFEST.md; sync, unmount, detach only the recovery loop device, and reboot normally. This restores the Stage-B blacklist/manual workflow, not automatic native display.

Do not execute recovery against unverified block paths or format/erase any partition. Recovery commands must be adapted to actual available tools; USB recovery capability is not yet confirmed.

lk2nd documentation: https://github.com/msm8916-mainline/lk2nd/blob/main/README.md (Volume Down fastboot, Volume Up recovery). mkinitfs configuration layout: https://postmarketos.org/edge/2023/03/09/mkinitfs-2.0/.
