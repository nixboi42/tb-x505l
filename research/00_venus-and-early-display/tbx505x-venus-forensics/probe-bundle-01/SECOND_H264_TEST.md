# Second test: one local H.264 baseline/main clip

Run this only after every PASS criterion in `FIRST_PROBE.md` is met.

Use one short, local, low-resolution H.264 clip. Prefer a known baseline or
main-profile sample with an ordinary frame rate. Do not use network input,
4K, long playback, concurrency, seeking loops, or stress testing.

First inspect what is already installed:

```sh
command -v ffmpeg
command -v gst-launch-1.0
ls -l /dev/video* /dev/media* 2>/dev/null
```

Use an already-installed userspace path only. Candidate paths are FFmpeg's
V4L2 M2M decoder (`h264_v4l2m2m`) or an existing GStreamer V4L2 decoder
pipeline. Do not install packages and do not assume either framework exists.
If neither is present, record “userspace tooling required” and stop; that is
not a kernel or firmware failure.

Capture the exact command, input file hash, output format, selected device,
exit status, elapsed time, and dmesg before/after. A successful test means
the clip decodes to a small local raw or image output with no new Venus/HFI,
IOMMU, power, clock, or kernel errors. A device node alone is not decode
success.

On any crash, timeout, kernel fault, or new firmware error, stop immediately,
save logs, and return to the failure matrix. Do not broaden the workload until
this single baseline test is repeatable.
