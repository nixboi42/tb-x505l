# Startup timing comparison

Use embedded monotonic `ns` values in Probe-12 records, not printk/journal emission timestamps. Some records are deferred; mixing the clocks would even produce misleading apparent reordering. STARTUP_TIMING_DATA.json preserves raw lines and arithmetic.

| Boundary/interval | Successful Probe-12 | Blank clean #1 | Blank clean #2 |
|---|---|---|---|
| Panel prepare/reset edges | No direct event timestamps; source reset waits 1–2/1–2/10–11 ms | UNKNOWN | UNKNOWN |
| PHY VCCA enable | journal205.451277, rc0; true event nanoseconds not embedded | UNKNOWN | UNKNOWN |
| Analog-on/stock readback | journal205.455072/205.456234; readback85/49/07 | UNKNOWN | UNKNOWN |
| Operational PLL lock | journal205.461226, STAT0=3,VCO1713.6MHz; true event ns UNKNOWN | UNKNOWN | UNKNOWN |
| DSI host enabled | embedded205.444780154 s, before panel init completes | UNKNOWN | UNKNOWN |
| Real page0 sleep-out completed | seq208 `11 00`,205.608696564 s | UNKNOWN | UNKNOWN |
| Next panel command entry | seq210 `36 00`,205.670088612 s | UNKNOWN | UNKNOWN |
| Display-on completed | seq211 `29 00`,205.670364130 s | UNKNOWN | UNKNOWN |
| Backlight command completed | seq212 `51 00 a0`,205.681668094 s | UNKNOWN | UNKNOWN |
| DPU interface-start capture |205.681889081 s; bracketed by timing=0 and timing=1 records|UNKNOWN|UNKNOWN|
| First VSYNC sampled |205.681947413 s,frame1 line5|UNKNOWN|UNKNOWN|
| Sleep-out completion → next panel command |61.392048 ms; auxiliary brightness read occurs within this wait|UNKNOWN|UNKNOWN|
| Sleep-out → display-on completion |61.667566 ms|UNKNOWN|UNKNOWN|
| Last pre-display-on init command completed → display-on completed |0.073489 ms (seq210→211)|UNKNOWN|UNKNOWN|
| Display-on → backlight completion |11.303964 ms|UNKNOWN|UNKNOWN|
| Display-on → interface-start capture |11.524951 ms|UNKNOWN|UNKNOWN|
| Host enable → interface-start capture |237.108927 ms, includes panel initialization/waits|UNKNOWN|UNKNOWN|
| Interface-start capture → first VSYNC sample |0.058332 ms; sample, not exact IRQ assertion|UNKNOWN|UNKNOWN|
| DRM registered / msmdrmfb journal timestamps |205.433528 /205.445768|424.445013 /424.461749|211.305650 /211.316990|
| First visible-image confirmation |User WORKINGGGG / fully usable; no precise frame timestamp|Later dark, onset UNKNOWN|Boot logo beforehand, watched native interval “blank”; exact loss edge UNKNOWN|

The earlier vendor-page `11 00` at seq18 is NOT the page0 sleep-out event; it is not used for this timing calculation. Likewise the vendor `29 03` is not display-on. The original command sequence remains209/209 stock-matched.

Both clean builds retain the exact panel sleeps and all PHY waits; neither log proves their actual elapsed timing. Successful msmdrmfb registration occurs before eventual modeset/panel initialization and cannot substitute for a visible image or first frame. Clean clock summaries are later state snapshots, not startup timing evidence. A missing undocumented settling delay is a hypothesis, not measured causality.

## Positive exact frozen control

Boot<UUID> reproduced a fully functional display. Embedded page0 sleep-out completion173.533719182s, next panel-command entry173.596822895s, display-on completion173.596979723s, interface-start capture173.608515452s. Sleep-out→next63.103713ms; display-on→interface11.535729ms; host-enable→interface235.731150ms. These broadly reproduce the known-good startup intervals, but cannot measure a difference from the blank clean builds. Ordinary brightness51 00 28 interleaved during the120ms wait; it was not an agent-injected operation or an extra init command.
