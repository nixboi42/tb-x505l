# Venus hardware video decode on TB-X505X (2026-12-06)

## Change
- Cause: msm8937.dtsi has `venus_mem` (4 MB, dynamic in 0x86800000+0x8000000) `status = "disabled"`; board DTS never enabled it,
  so qcom-venus probe failed with "failed to lookup reserved memory-region".
- New DTB = reviewed display DTB 4eeb4cce... with only `/reserved-memory/venus status = "okay"` (fdtput; decompiled diff is one line).
  sha256 4e77ed68924908f157c5d17725f8abfb3803e48d3f296b0c20453b91533e38e5.
- Installed with tbx505x-venus-dtb-install.sh: guard reference (/usr/local/share/tbx505x-display/), guard WANT hash,
  /boot and /boot/dtbs/qcom copies. Backups on tablet: `...dtb.4eeb4cce-display-only`, `/usr/local/sbin/tbx505x-display-dtb-guard.bak-pre-venus`.
- Rollback: `doas sh /home/user/tbx505x-venus-dtb-rollback.sh`, then reboot.
- Source tree NOT changed. To carry this into future DTS builds add `&venus_mem { status = "okay"; };` to sdm429-lenovo-tbx505x.dts.

## Result after reboot
- venus region at 0x8c500000 (4 MB); adsp (0x8d000000) and wcnss (0x8c900000) unchanged; Wi-Fi, ADSP and display fine.
- /dev/video0 = encoder (NV12 in), /dev/video1 = decoder: H.264, VP8, HEVC.
- ffmpeg `-c:v h264_v4l2m2m`, 1080p30 10 s H.264: 2.3 s wall, 23% CPU (software: 2.0 s, 260% CPU). framemd5 identical to software decode.
  ffmpeg logs "capture POLLERR" and aborts at end of stream (kernel: session error 1001 on drain); frames are all correct. Cosmetic.
- mpv `--hwdec=v4l2m2m-copy`: "Using hardware decoding (v4l2m2m-copy)", plays to the end.
- GStreamer: libgstvideo4linux2.so (v4l2h264dec) is installed; not tested (gstreamer-tools not installed).
- Encoder: ffmpeg h264_v4l2m2m fails at REQBUFS (EINVAL). Not investigated.
- gcc "sync_state() pending due to 1d00000.venus" is gone.
