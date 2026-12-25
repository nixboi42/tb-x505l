# Probe-07 trace contract

INSTRUMENTATION-ONLY BEHAVIORAL DELTA. Trigger1=pre-input baseline,2=immediately after normal INTF enable,3=500us timer,4=natural VSYNC. At most96records/72timer callbacks/36ms; two observed running frames plus terminal boundary. No tight-path printk. `video_buffer_begin/end` frame logs enclose deferred records; timestamps inside records are the observation times, not printk times.

`video_sample`: order, trigger, frame/line before/after sequential reads, FIFO1/TIMEOUT1/FIFO2/TIMEOUT2 and their completion timestamps, DSI status/mask/video/lane/clock/errors, original clear count. `change` bit0=new lane-overflow bits, bit1=new HS-timeout flag, bit2=STATUS0 change (normal video-busy entry is not itself abnormal). `first_fault` is the first sampled abnormal register set, not a causal verdict.

`video_control`: timeout raw config, EoT/clock timing/cached escape rate, PHY PLL/SSC/divider readbacks, pixel/byte RCG, MDP timing/IRQ/CTL. First-fault record adds catalog DMA0 source address/stride/format/size. SOURCE reads happen after the fault status reads; their later skew must be reported.

`fb_sample/fb_window`: dynamic FB/GEM/CPU map/IOVA metadata, nine64-byte windows, FNV1a32 checksum over copied bytes in emitted window order, nonzero bytes and nonblack B/G/R pixel count ignoring X. At most6checkpoints; SKIP is inconclusive. Black sampled windows do not prove whole-frame black or lack of actual DMA fetch. Existing CPU mapping may race normal writers; this is a point sample, not a fence-synchronized rendered-frame capture.

Ordering rule: a witnessed overflow with a subsequent timeout-zero read supports FIFO_OVERFLOW_FIRST; a witnessed HS-timeout with a subsequent all-lanes-no-overflow read supports HS_TIMEOUT_FIRST. If both flags first appear together without such a single-event state, classify SAME_SAMPLE / ORDER_UNRESOLVED. Require valid pre-input baseline and no intervening original clear count change before making a sticky-event ordering claim. Partial per-lane masks can demonstrate sampled staggered onset; one44440000 sample cannot prove electrical simultaneity.

Timer thresholds/units are decoded from actual captured raw values, with effective durations only where source establishes the relevant scaling. No register is read as a current watchdog counter unless it is actually documented as such. Packetizer sub-states/counters and electrical lane HS progression may remain unknown even with VIDEO_DONE and a busy engine.
