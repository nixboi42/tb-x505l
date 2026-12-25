# Failed clean-validation boot: read-only triage

Classification: **INSUFFICIENT_EVIDENCE** for the combined touch/brightness causal diagnosis. The touch fault demonstrably predates cleanup. Independent failures are the best-supported model, not a proven final causal attribution. Recommended next action, NOT executed: **GOODIX_ISOLATED_PROBE**.

Current boot: `<UUID>`. Initial preservation at 2026-10-04 23:52:27 +03, uptime1320.84; state snapshot1391.71–1397.23. Final preservation at 2026-10-05 00:07:04–00:07:10 +03, same boot, starting uptime2197.21. Clean MSM remains loaded, native card1/renderD128 and Goodix input4/event4 remain present. No recovery or next experiment was performed.

## Decisive corrections and results

- First current Goodix failure: journal uptime **516.746662**, `Error reading 10 bytes from 0x814e: -110` (ETIMEDOUT); next write1 at516.748679 returns-5 (EIO). Repeated contact-status reads and acknowledgment writes continue failing.
- This is approximately **138 seconds before blank**, not16 seconds. The earlier639.564331 observation came from the wrapped dmesg tail, not failure onset. Earlier reports remain untouched; this report supersedes their onset estimate.
- First brightness write requested20, previous40. Shell exits1 before the down-confirmation and before restore. Historical syscall errno was NOT preserved. Cached brightness20 does not prove successful DCS transmission. EINVAL from the powered-off host guard is a supported hypothesis, not a measured historical errno.
- QUP I2C controller is active with its core/iface clocks enabled; Goodix remains bound and interrupts continue. VDDIO enable is high; AVDD28 is a dummy consumer and its physical supply voltage is UNKNOWN.
- Same failure exists in successful Probe-12 boot<UUID>, starting530.829992 (-5), and in older Probe-08/Probe-09-era evidence. Probe-12 even records DCS brightness IRQ-DONE after touch errors start.
- Touch/display share TLMM and the GCC controller globally, not identified leaf GPIOs/branches/I2C transport. A hidden physical supply relationship remains UNKNOWN. No positive shared-resource failure was found.
- Clean HS-timeout assertion time, live RCG UPDATE, and the historical brightness DMA outcome are UNKNOWN: production tracing was removed and no raw-register reader was used. No old RCG-busy/DMA-timeout recurrence is logged; this does not prove absence.

Read `METHODOLOGY.md` for the actual_brightness callback collection mistake and state-fidelity limitation. No sysfs control write, arbitrary I2C operation, hardware reset, module mutation, patch/build or reboot occurred in this task. Source and original freeze/Probe-12 artifacts remain untouched.

Raw journal, every extracted Goodix error, runtime/sysfs snapshots, source excerpts, historical references, and all requested reports are preserved here. Package/MSM identities remain the established f69a228e…98ff /03e6215e…473a.
