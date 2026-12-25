# Exactly one recommended next action

**GOODIX_ISOLATED_PROBE — NOT EXECUTED.**

Recommend a separately reviewed/authorized controlled touch-only experiment to isolate Goodix/QUP/power/IRQ lifecycle, record the first transfer failure and controller/PM state, and establish whether it recurs independent of custom display insertion. The next task must define its allowed reset/reboot/writes and recovery plan explicitly; this recommendation grants none of those actions now. Existing source and display stack should remain fixed while isolating touch.

Rationale: identical touch failure predates cleanup and appears during a usable Probe-12 display, with subsequent brightness DMA-DONE. A touch-only control is more discriminating than repeating the entire display matrix or assuming a shared regulator. Brightness needs a later independently authorized controlled on-host test with exact syscall errno, but that is not a second selected action here.

Current failed boot and module state were left running. No reboot/unload/rebind/reset/brightness retry, patch, rebuild, clock/rail manipulation or GPU work was performed. No new hardware test was created or started. Stop after preservation/reporting.
