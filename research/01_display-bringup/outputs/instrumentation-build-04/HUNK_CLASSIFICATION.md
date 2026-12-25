# Probe-04 hunk classification

Comparison basis: accepted Probe-03 source versus final disposable Probe-04 source. Full diff: `instrumentation-only.patch`.

All 25 changed hunk groups are `TRACE_ONLY`:

1. DSI host diagnostic pointers/counters.
2. Include temporary observer and append buffered snapshot to prior trace helper.
3. Observe byte OPP and pixel/byte-interface rate boundaries.
4. Observe each existing link-clock enable result.
5. Observe the existing ignored OPP-drop return and post-release state; original operation/order unchanged.
6. Save/copy up to eight already-formatted DMA bytes while the existing vmap is held.
7. Observe completion wait result; timeout remains 200 ms.
8–10. Cache IRQ sequence and append post-ack/post-completion bounded IRQ record.
11–12. Begin/end the sequence-owned observation window around the unchanged manager transfer.
13. Set up disabled hooks after successful host initialization.
14–18. Observe prepare entry, PM result, aggregate rate result and aggregate enable result.
19–20. Observe restore boundaries, ending before runtime-PM release.
21. Mark the existing pre-kick boundary; no DMA write changes.
22. Retain the already supplied PHY pointer for read-only snapshots.
23. Declare the temporary internal PLL observer.
24–25. Observe requested/quantized VCO state before and after the existing programming sequence.

The new `tbx_probe04_trace.h` is entirely observational infrastructure: fixed buffers, read-only snapshots, hook lifecycle and deferred trace formatting.

`NOT_TRACE_ONLY` hunks: **none**.
