# Probe-06 stopped before baseline verification

Status: FRESH_SCANOUT_BASELINE_NOT_VERIFIED. This is not a verified tablet invariant failure; the tablet could not be reached to inspect its state. No baseline PASS is recorded.

The authorized read-only SSH baseline command to kerem@<LAN-IP> failed before executing remotely:

```text
ssh: connect to host <LAN-IP> port 22: No route to host
SSH_EXIT=255
```

fresh-baseline.txt is zero bytes, not evidence of tablet state. Fresh boot ID, kernel, active DTB, blacklist, modules, simpledrm and boot-file/module-tree invariants remain unknown.

Host diagnostics: Windows Wi-Fi has <LAN-IP>/24; WSL has172.22.214.103 with default route via172.22.208.1. The previous tablet address is <LAN-IP>. Initial local diagnostics were read without changing networking or scanning addresses. Supplemental Windows neighbor/route queries returned Access denied and provided no usable additional state. Network unreachability does not establish tablet hang, power loss or a display failure.

No kernel source modification, Probe-06 build/package/deployment, tablet file write, module load/unload, reboot, framebuffer write or hardware experiment occurred. The prior tiny colored-point observation is separately preserved in SCREEN_OBSERVATION_PREVIOUS_BOOT.md.

Next required input: restore tablet SSH connectivity and confirm its current IP. Resume at the fresh-baseline gate; do not skip it. The previous Probe-05 source/module/evidence remains unchanged.
