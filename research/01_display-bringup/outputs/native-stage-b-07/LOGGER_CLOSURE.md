# Off-tablet log preservation and closure

The `journalctl -kf -o short-monotonic --no-pager` stream was confirmed locally before loading modules. It preserves 5,005 TBX505X_TRACE lines, including all 158 Probe-08 lines and early panel transfers lost from the bounded final dmesg ring.

The tablet state archive was downloaded and its exact SHA256 verified: `34749ffae0e476ed0bd83a5a821a810a415c5f92a5c54a2539b70943b1fdaf5d`. The read-only retained-framebuffer supplement was then saved locally.

Only the host-side SSH journal reader PID16 was terminated after verifying `/proc/16/cmdline` contained the exact journal command. Its parent transport completed with SSH_EXIT=0. The bounded health reader also completed with SSH_EXIT=0. No tablet module, driver or clock process was terminated. Both evidence files are closed before final bundling.
