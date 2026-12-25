# Failure timeline

Kernel/journal monotonic times are preferred. Journal short-monotonic is journal receipt time; deferred Probe-12 traces also embed their true event `ns`. Early boot journal receipt is not the original printk time. Wall-clock correlation uses uptime600.50 at23:40:27 and is approximate (about one second), not a new hardware marker.

| Event | Current boot monotonic seconds | Evidence |
|---|---:|---|
| Goodix identified / input registered |7.782529 /7.782673 journal receipt|ID9111 version4011; input4|
| MSM exact-path attempt starts |429.933380|continuous marker|
| MSM insertion ends rc0 |430.01 approx|saved insertion receipt|
| Native DRM initialized |430.122492|minor1|
| msmdrmfb registered |430.147768|framebuffer log|
| Correct image seen |after insertion; exact time UNKNOWN|user “all fine”|
| GPU devfreq accounting warnings |430.183376,432.813511,432.963363,433.550075|before Goodix; also historical|
| First Goodix failure |**516.746662**|read10/0x814e, -110|
| First failed status acknowledgment |516.748679|write1/0x814e, -5|
| Further read/write errors |516.750058 onward|all records in raw TSV/journal|
| Display already idle/off snapshot |600.50|bl_power4, pixel/byte enable0|
| Blank write |~654.5;23:41:21|functional BEGIN then write1|
| Blank completed / unblank write |~656.5;23:41:23|BLANKED, write0|
| Unblank completed / brightness20 write |~659.5;23:41:26|UNBLANKED; next statement writes20|
| Brightness failure |immediately after preceding record; exact syscall time UNKNOWN|script exit1, no BRIGHTNESS_DOWN/restore|
| Triage state capture |1391.71–1397.23|I2C active, display suspended, touch IRQ continuing|
| Final preservation |starts2197.21|same boot; capture completes00:07:10|

Goodix onset precedes blank by~137.8s and brightness by~142.8s. It follows DRM init by~86.6s. Chronology establishes ordering, NOT display causation.

Clean HS-timeout first assertion is **UNKNOWN** (not instrumented/read). Therefore its order relative to Goodix/brightness cannot be established in this boot. Probe-12's corresponding latched flag appeared around true sample uptime205.685635, before that boot's530.829992 Goodix onset, while usable display persisted.

The canonical initial journal has43,874 Goodix error records through1323.827608: one-110 and43,873-5. Final journal/TSV contains87,458 records through2202.987479: one-110 and87,457-5. Every subsequent logged error within these capture windows is preserved, not summarized away. Final boot verification found module names and MSM/UBWC/panel/Goodix addresses unchanged (MSM references may vary normally). No removal/rebind is logged. No regulator, RCG, runtime-PM, IOMMU-fault or system-suspend failure appears at current onset. See SYSTEM_HEALTH for earlier warnings.
