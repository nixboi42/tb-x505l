# display-probe-06

INSTRUMENTATION-ONLY BEHAVIORAL DELTA relative to accepted Probe-05. Retains its clock workaround, VCCA fix, DSI error handling and previous useful tracing. Adds bounded scanout observations on the actual DPU driver for MDP5-family MSM8937 hardware. See STATIC_SAFETY_REVIEW.md and INSTRUMENTATION.md.

Same reviewed DTB, custom UBWC and custom panel; new MSM only. No Image or boot.img. Nothing installs to /boot or /lib/modules. Require fresh baseline, complete package/ABI preflight and off-tablet kernel stream before controlled support -> UBWC -> panel -> one exact-path MSM insertion. No reboot, second probe, unload/reload, behavioral fix or synthetic framebuffer content is included.
