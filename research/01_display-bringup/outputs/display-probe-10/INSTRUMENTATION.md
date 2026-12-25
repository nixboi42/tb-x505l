# Probe-10 HS-window instrumentation

TRACE ONLY; no byte/lane/pixel/timing/packet/flag/FIFO/lane-force/timeout/FB changes. Base accepted Probe09, including VCCA/error handling/Probe05 workaround.

Frame1 lines15..18: fixed-buffer observations,9us nominal wakeups,5 MMIO reads; line/FIFO/lane read intervals timestamped. horizontal_observation is direct raw vertical-line/FIFO/STOP-ULPS readback, NOT physical horizontal-position readback. Offline nominal-period intersections can provide conditional phase bounds; counter origin/skew/SSC unproven. No packet-done/HS-active counter exposed. FIFO-empty and STOP edges remain indirect, not packet completion.

Continue after first overflow until bounded end so earliest-faulting horizontal line is not automatically suppressed. One compact first_overflow_control snapshot, separate expanded_window bracket, status/PLL/pixel-byte UPDATE/source-stride/CTL/timing/underrun. Five fine reads are measured separately; expanded/callback cost and overruns must remain visible. No legacy clean mini sweep; retained pre/post coarse capture for context outside the fine window. Output prefix TBX505X_TRACE: probe=10; older necessary trace prefixes retained for essential controls.
