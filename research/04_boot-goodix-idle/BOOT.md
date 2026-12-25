# Lenovo Tab M10 HD boot changes

The tablet uses kernel 7.1.3-msm89x7. Its original boot archive is saved locally as boot-baseline.cpio.gz. The kernel starts /init at 0.967 s. The root filesystem mounts at 5.846 s. systemd-analyze reports 6.033 s before systemd and 11.567 s of userspace.

## Next login

Labwc now uses /run/user/10000 for the ready file. The former /run/omarchy-handover directory was absent. An isolated compositor timed out after 6011 ms with a missing directory. The same test with a writable directory reported readiness at 339 ms. The installed configuration and UI produced Wayland frame callbacks at 120, 118 and 121 ms on a headless output. Physical panel presentation requires a real login to verify.

To restore the prior desktop files from a tablet terminal, run

    cd ~/.local/share/tablet-native
    cp before-fastboot/rc.xml ~/.config/labwc/rc.xml
    cp before-fastboot/ui.c .
    cp -p before-fastboot/tablet-ui tablet-ui.restore
    mv tablet-ui.restore tablet-ui

## Boot archive

On the tablet, ~/tablet-boot.sh defaults to a read-only preflight. Install with sudo sh ~/tablet-boot.sh install. Restore before reboot with sudo sh ~/tablet-boot.sh restore. Neither command reboots. If startup fails, mount the first partition of the nested userdata disk from recovery and copy initramfs.before-tablet-fast over initramfs on that filesystem. The original SHA-256 is f453ed32f7379876c0c5a183d6603faf3cff90beab5913d3729510948999568d.

The build script checks the original archive hash, changes only init_functions.sh and recompresses with Zstandard. It verifies both nested UUIDs before using the fast path. The normal discovery logic remains available on mismatch. It preserves filesystem checks, display modules and the kernel. Package updates may regenerate the stock archive. Re-evaluate changes against a new baseline before reapplying.

After a normal reboot, compare systemd-analyze time, systemd-analyze critical-chain greetd.service, journalctl -b -k -g 'Verified TB-X505X' and head "$XDG_RUNTIME_DIR/tablet-ui.log". The first-frame callback measures compositor scheduling. The 0.25 s Zstandard and 1.05 s gzip results are userspace decompression measurements only.
