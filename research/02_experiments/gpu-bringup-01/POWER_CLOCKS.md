# GPU power and clocks

GPU DT clocks: core, iface, mem_iface, alt_mem_iface, rbbmtimer, alwayson; power-domains <0x14 0x3>. GPU runtime PM uses auto with autosuspend 66 ms. At initial idle inventory it was suspended, with 89929 ms active and 677589 ms suspended. OXILI CX/GX domains were off at that idle snapshot. Clock summaries and regulator/domain summaries are preserved raw; an idle snapshot is not a loaded-frequency measurement.

| Message | Classification | Evidence/implication |
|---|---|---|
| GPU vdd/vddcx missing, dummy regulators | RELEVANT | Supply modeling remains worth documenting; not a rendering blocker, since hardware test and compositor work. No rail-voltage measurement. |
| Zap disabled, SECVID_TRUST fallback | BENIGN for first pass | Supported fallback used and rendering passed; no firmware failure established. |
| devfreq transition information warning | RELEVANT, secondary | Statistics warning described in DEVFREQ.md; did not block render completion. |
| Clock sync_state pending GPU before module insertion | BENIGN in observed bring-up | Pre-bind notice; GPU subsequently bound/rendered. |
| Venus firmware/reserved-memory failure | BENIGN with respect to GPU | Separate video block, no Adreno failure. |
| Startup duplicate debugfs names | UNKNOWN | Existing diagnostic naming issue; no measured GPU fault. |

No clock, regulator, power-domain, OPP, voltage or performance setting was changed. Long-term power correctness is outside this first-pass result.

Evidence: raw/01-live-inventory.txt (baseline/inventory), raw/02-live-details.txt (compositor/identity), raw/03-render-test.txt (concurrent kernel monitor and hardware test).
