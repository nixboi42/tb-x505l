# Broader platform state

SSH remained usable through final00:07:10; same boot and custom module topology. No logged RCU stall, lockup, panic, corruption warning, IOMMU fault, RPM/RPMh error, regulator failure, power-domain failure, thermal shutdown or network disconnect coincides with touch onset. No system-suspend-entry message was preserved; display runtime suspension is different from system suspend.

QUP and Goodix IRQs remain active. The repeated error/ack loop is a local sustained interrupt/log load (~24 touch IRQ/s in sampled five seconds), not proof of a system-wide IRQ storm. Captured IOMMU-fault counters are zero. Snapshot load0.10/0.09/0.17, MemAvailable898416kB, no swap consumption; temperatures31.39–37C, no pressure signal suggesting a lockup. Battery power_supply telemetry was not exposed in this capture: UNKNOWN. wlan0 error counters0 with45 receive drops; no disconnect is logged. usb0 had15 transmit drops with no traffic, insufficient evidence of a new USB fault.

Earlier warnings: Venus probe-22 at12.247999; sensor firmware missing-2 explicitly followed by successful/ignore message; PDM platform support message; remoteproc handover informational notices; pending GCC sync_state dependencies; GPU vdd/vddcx dummy regulators; GPU devfreq transition-accounting warnings430–433; fb sys_imageblit warning431.208756; duplicate GPU debugfs names. Comparable Probe-12 logs contain the same classes. No new fatal platform warning marks516.746662.

A transient physical power/clock/bus defect is not ruled out by later healthy snapshots. Evidence argues against demonstrated *broad* collapse, not against every unlogged platform failure. GPU work was not started; GPU accounting noise is recorded only as a control comparison.
