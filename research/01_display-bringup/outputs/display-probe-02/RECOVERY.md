# Recovery gate

The package's booted rollback script can restore the exact DTB saved by Stage A and remove only `/etc/modprobe.d/tbx505x-display-probe-02.conf`. That path requires Linux and SSH to remain available.

If the reviewed DTB prevents normal userspace or SSH boot, the required offline objective is to restore the saved `state/stage-a/stock.dtb` to `/boot/sdm429-lenovo-tbx505x.dtb`. The verified handoff documents historical lk2nd and `pmbootstrap flasher flash_rootfs` use, but it does **not** establish a precise current offline command, partition target, or tested rescue workflow for this tablet. TB-X505L-labeled stock images are not proven substitutes for the live TB-X505X DTB. The expected large original userdata image is absent.

Therefore Stage A is forbidden until an applicable offline route is tested and written down using the physically available tablet and current equipment. Never use the failed `c62ef...` full Image as recovery media, and never guess fastboot commands or partition names.
