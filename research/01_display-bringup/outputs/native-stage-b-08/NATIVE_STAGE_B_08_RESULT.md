# Probe-09 / native-stage-b-08 result

Decision: MORE_INSTRUMENTATION_REQUIRED. High confidence in sampled FIFO_OVERFLOW_FIRST and the narrower onset bracket; insufficient evidence to select a behavioral rate, packetization, lane or start-order fix.

## Identities and execution

- Fresh boot: <UUID>.
- MSM SHA256: ab0dc96aee2c9b9c722a0fec1d24d03d0e9112a64577d0996b9a8121816a8b29.
- Package SHA256: e0180c0392c2f72cc903759ea2a9e61eb7333ee2ecb11a7404f2078cf2302c2f.
- Deployment archive SHA256: 522bcd721460c400b7b6e99ae23d56dfc16a5d26cedfd1e2153b19a747ce8a96.
- Actual deployed AArch64 ABI passed: kernelrelease/vermagic 7.1.3-msm89x7, this_module 0x500, expected KCFI init 6fbb3035, MODVERSIONS disabled; BTF layout configuration retained. Source identity remains RELATED_SOURCE, not exact stock identity.
- Static instrumentation-only audit passed; Probe-05 workaround and accepted functional code retained unchanged.
- UBWC RC=0, panel RC=0, MSM RC=0. Exactly one exact-path MSM attempt, at 2026-10-04T17:08:24+03:00. Kernel streaming was confirmed by the unique pre-probe marker before any dependency/custom loads.
- Fresh baseline and SSH stability passed; reviewed DTB, correct modprobe blacklist, absent custom modules and healthy simpledrm/card0 before loading. One clean reboot only. Final module tree matched the preserved baseline; final boot identities captured. No extlinux/kernel/initramfs/DTB/module-tree edits.
- Prior Probe-08 state preserved off-tablet before reboot. Finalizer independently checks prior artifacts and source identities.

## Edge, timing and active video

LAST_CLEAN: frame 1, line 16..16, FIFO=0x11111000, read-completion timestamp 440438824999 ns.

FIRST_OVERFLOW: frame 1, line 17..17, FIFO=0x44441000, read-completion timestamp 440438834686 ns. All four overflow flags first become visible in the same sampled word.

Onset bracket: (440438824999, 440438834686] ns, width 9.687 us. Existing FIFO-clear operation counter is zero at both observations. Fine frame is read once; frame_cached is NOT a second frame read. Line reads bracket each FIFO read.

Programmed active start is line 16. The first observed overflow is line 17; the event may have arisen after the last clean point on line 16 or before the first fault point on line 17. FAULT_LOCATION=UNKNOWN between those possibilities, not an exact proof of line-16 or line-17 onset. It is after a clean active-start-line sample, but physical first-payload timing/serialization is not measured. Coincidence with first active-pixel payload is NOT proven.

FAST_TRACE_COST: six captures; min 1.770 us, median 1.771 us, max 2.343 us (65.93% below Probe-08 max 6.876 us). Fast costs include four minimal MMIO reads and gate checks, not lock acquisition/full callback time. Separate mini upstream controls cost 3.073..3.281 us; max pre-expansion prefix 5.312 us. Single expanded capture cost 18.437 us, spans its own frame-1 line-17..19 bracket, and is later than the first detection. No full heavy snapshot was taken at every fine sample. Fine stop_reason=1, expanded_count=1; retained coarse capture ends with 77 records, one dropped/overrun record. No hidden claim of perfectly uniform sampling or zero perturbation.

HS timeout first observed at 440442349150 ns, frame-1 coarse bracket lines 294..295. Last timeout-clean read 440441848222 ns. This establishes timeout onset at least 3013.536 us after first overflow detection. Expanded first-fault timeout=0. FIFO_OVERFLOW_FIRST remains established.

## Packetizer, lanes and upstream

PACKETIZER=ACTIVE_BUT_PROGRESS_UNKNOWN; PROGRESS_UNOBSERVABLE. DSI CTRL=0x1f3 and status video-busy=0x8 demonstrate video commanded/enabled/busy, not successful serialization. Ordinary video packet/chunk/null/byte-progress counters were not exposed by the audited definitions. No numeric FIFO occupancy claim.

Programmed mode: four lanes, RGB888, flags 0xc03, video control 0x9230/0, burst traffic mode. EOT register=1, lane control/swap=0. Ordinary-video packet size/chunk/null independent hardware readback is unavailable. Software width 800 is not misrepresented as packet progress or packet-size readback. HSA/HBP/HFP stop bits are clear; BLLP/EOF-BLLP stop bits are set. Noncontinuous clock policy is unchanged.

CLOCK_LANE=UNKNOWN; DATA_LANES=UNKNOWN electrically. Lane status transitions from 0x1f1f in early blanking to 0x1f00 at the expanded fault snapshot: STOP=0, ULPS_ACTIVE_NOT=1. Neither proves electrical HS transmission. HSTX fields all 0xc are configuration, not per-lane live FSM status. OVERFLOW_ORDER=same-sample-within-resolution; no electrical simultaneity or first-lane ordering established.

PLL locked: first-fault STAT0=0x3, lock bit 1 set. PHY error remains 0x88888, not reclassified as leading cause. Pixel/byte CMD_RCGR=0/0 (UPDATE clear), CFG=0x100/0x101. Post-probe CCF readback: VCO 1713600000 Hz, pixel 71400000 Hz, byte 53550000 Hz. Post-probe rates are not instantaneous expanded-capture frequency measurements.

MDP=YES (sampled healthy at expansion): line-16 clean upstream control and expanded first-fault control match source IOVA 0x2000, stride 0xc80 (3200), CTL top 0x20, flush 0; no sampled underruns or pending underrun. Expanded timing=1, interface configuration 0x40000, source format 0x236ff, source size 0x5000320. No upstream route re-investigation. This is sampled state during lines 17..19, not simultaneous proof at the FIFO latch edge. Whether FIFO feeding precedes serial drain readiness remains unproven.

All 209 unique initialization commands observed successful; no missing/failed command among 1..209. No reopening of solved command transport.

## Conditional instantaneous bandwidth

At measured CCF pixel 71.4 MHz and byte 53.55 MHz, four-lane capacity is 428.4 Mbps/lane. Active 800-pixel interval=11.204481793 us, capacity exactly 2400 aggregate payload bytes; whole 904-pixel line=12.661064426 us, capacity 2712 bytes.

800 RGB888 pixels require 2400 payload bytes. Long-packet minimum = 2406 bytes (four-byte header INCLUDING ECC, plus two-byte CRC). Ideal active-only requirement 429.471 Mbps/lane, margin -0.249377%. Four-lane longest-lane integer scheduling requires 602 lane-byte cycles (2408 slot-equivalent bytes, NOT asserted padding bytes): 429.828 Mbps/lane, margin -0.332226%. A conditional additional four-byte EoTp raises slot requirement to 2412, 430.542 Mbps/lane, margin -0.497512%. Further packet/sync/PHY overhead is not measured. Thus active-only granularity has negative margin, prominently, not merely a whole-line average.

However actual host burst drain window is UNMEASURED. HSA/HBP/HFP stop policy does not prohibit horizontal blanking borrowing. Only 2.666667 extra pixel clocks (37.348 ns) cover the minimum 2408-slot overhead. Active+HFP 846 clocks would yield 406.456738 Mbps/lane and +5.398671% margin; whole-line minimum would yield 380.378761 Mbps/lane and +12.624585%, before additional unknown overhead. Actual null/sync packet count, EoTp presence and PHY transitions are not established. Detailed audited assumptions are in probe09-analysis/BURST_BANDWIDTH.md.

CURRENT_RATE=INCONCLUSIVE, not demonstrably insufficient/sufficient. Active-only conditional budget is insufficient; actual serial window is not proven active-only. Overflow near active entry supports serial drain/packetization/window suspicion but does not by itself distinguish rate from packetizer/lane readiness. Shared VCO changes alone preserve pixel/byte ratio. No rate change justified by this run alone.

Video was commanded before MDP timing start (host trace ns 440209530756, pre-interface trace ns 440438588493), not a demonstrated software inversion. No true per-lane HS-ready handshake readback or physical drain start was observed. No start-order fix justified.

## Framebuffer and visible result

Retained essential early instrumentation sampled 576 distributed bytes per observation, all zero, including post-first-commit. This concerns the traced fbcon object, not whole-frame/UI content. Optional later 4096-byte distributed read was SKIPPED: ambiguity guard found framebuffer IDs 64, 65, 63 and stopped before opening the device. Its raw partial inventory/failure is preserved; no retry/write/test pattern/unblank.

SCREEN_OBSERVATION=NOT_REPORTED at finalization. Asked at insertion; prior Probe-08 green line/backlight behavior is not substituted. Natural userspace modesets after insertion are visible in preserved logs, not a second manual experiment.

## Preservation and stop

Tablet archive SHA256: 1da64fcbb714fd09d737dbab485302d2c4d67a2168f73328f93d92c0535b7a58, verified independently after off-tablet download. Continuous raw kernel stream, complete dmesg, module/DRM/sysfs/clock state, ABI/package identities, timestamps/RCs, trace/context extraction, metrics, read-only FB guard failure and health log are preserved in this directory. 1074 total TBX505X_TRACE lines in continuous stream; 163 Probe-09 lines, all present in captured dmesg. 25 decisive raw lines are in DECISIVE_TRACE_LINES-final.txt.

Final evidence bundle and its full SHA256 are produced externally to this report by the reviewed one-shot finalizer, with all member checksums reread and prior artifact hashes revalidated. See ../native-stage-b-08-evidence.tar.gz.sha256 and FINAL_ARCHIVE_VERIFICATION.json; the report is itself embedded, avoiding a circular self-hash.

STOP: no behavioral patch, rebuild, retry, clock manipulation, unload/reload, rollback or second reboot. Further instrumentation/experiment requires a reviewed next decision. No behavioral fix implemented.
