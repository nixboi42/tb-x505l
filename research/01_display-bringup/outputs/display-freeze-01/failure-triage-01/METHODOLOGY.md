# Scope, provenance and collection caveat

All original freeze, source/archive, package, prior evidence and Probe-12 reports were preserved untouched. New files are confined to this triage area and local analysis/collection scripts. Static source reads use existing clean worktree commit5df0eb7858c4afbffad0c00b0735eb75c42ea22b/tree27ecaa447ad0c63f767b4fe8d53be9663b4a5667; no git/source mutation/build occurred. Source relation to live stock support drivers remains RELATED_SOURCE, not exact stock source proof.

Raw capture first preceded extensive queries. Logs were not cleared. SSH command-file transport pipes a script through sudo/sh, does not install it on tablet and has no command retries. Reads enumerated existing sysfs clients; no I2C scan or arbitrary register transaction. Final capture repeated only log/topology/boot/module/interrupt reads.

## Actual-brightness collection mistake

The state collector inadvertently included reading backlight `actual_brightness`. This attribute is NOT safely passive in this panel driver: get_brightness clears MIPI_DSI_MODE_LPM and invokes DCS_GET_DISPLAY_BRIGHTNESS, restoring the flag only on success. It returned `Invalid argument` (-EINVAL). Prior validation collectors had also read this attribute; those earlier calls are distinct from the historical failed brightness write.

Matching DSI source returns-EINVAL when host power_on is false before command preparation/PM/DMA. The captured DSI/DPU suspended/disabled state supports that rejection path, and no wire transfer was established by available evidence. However the instantaneous host flag was not read and there is no transfer trace in production: do NOT claim independently proved absence of an attempted hardware command. The callback can alter the software LPM flag even on error, so exact software-state fidelity cannot be guaranteed. No corrective write/restore was attempted. This read was not repeated once its active semantics were identified. The raw capture's automated READONLY_STATE_CAPTURE_PASS label is overbroad and does not override this caveat.

No control write, deliberate DSI command, brightness retry, reset, recovery, unload/reload, reboot or arbitrary I2C/MMIO access was performed in this task. Reports explicitly disclose the getter API invocation rather than falsely claiming every query was side-effect-free.

## Derived evidence and timestamps

Initial union-based all-current/probe12 error TSVs include both dmesg and journal; they are retained for reproducibility but should NOT be used for event counts. Canonical journal-only TSVs/metrics eliminate that cross-source duplication. Journal times are receipt timestamps; use embedded ns where available for true deferred trace sampling. Wall conversion is approximate; exact failed write errno/time are missing.

Final capture and final journal-error extraction close the reporting window; persistent future errors after capture cannot be included in a finite report. Reference file identities and generated raw/report hashes are recorded in the bundle manifest. No claim of a matched Probe-12 electrical regulator measurement, live UPDATE read or unlogged DMA outcome is made.
