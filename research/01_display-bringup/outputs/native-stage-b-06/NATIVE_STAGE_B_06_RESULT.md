# Probe-07 / NATIVE_STAGE_B_06 result

Completed one authorized Probe-07 MSM insertion. **FIFO_OVERFLOW_FIRST** is established with HIGH confidence. The next decision is **MORE_DSI_INSTRUMENTATION_REQUIRED**; no behavioral fix is authorized or implemented. Backlight only / same green point, reported directly by the user.

## Identity and controlled run

- Fresh boot: `<UUID>`, after exactly one clean reboot from Probe-06 boot `<UUID>`.
- MSM SHA256: `d0e8a53e4c7523b8f4c69ebe798c521ab78657efd2ca70c2912d3658eae2a5cd`.
- Package archive SHA256: `7ba23c76da712496b03c538b63cdf3e99f44293082725394ecceb82ac91bedd6`.
- Deployment archive SHA256: `be60cafa3129513333ed7aca7231a94c08963d58a070901bdf1d913c27c25d94`.
- `.gnu.linkonce.this_module=0x500`; AArch64; vermagic `7.1.3-msm89x7 SMP preempt mod_unload aarch64`; KCFI init `0x6fbb3035`; MODVERSIONS disabled both sides. BTF_MODULES build layout retained; deployment module BTF absent as in accepted baseline. Source identity remains **RELATED_SOURCE**, not exact/proven live source.
- Static TRACE_ONLY review, register-read review, build, ABI, complete package hashes/path/mode checks, on-tablet ABI and semantic preflight PASS before loading. Existing Probe-05 clock workaround, PHY, panel, timing, flags, timeouts, DMA, IRQ and routing behavior preserved.
- Fresh kernel `7.1.3-msm89x7/aarch64`, reviewed DTB `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`, exactly one `modprobe.blacklist=msm,ubwc_config`, no kernel blacklist; MSM/UBWC/panel absent, simpledrm/card0 healthy. Two independent subsequent SSH read-only connections passed. Initial reconnect timeout did not trigger a second reboot.
- Off-tablet `journalctl -kf` output and the pre-probe marker were observed before support/custom loads. Stock support order drm_exec, drm_gpuvm, gpu-sched, mdt_loader (already loaded), drm_display_helper; no stock MSM/UBWC loaded.
- UBWC RC=0; panel RC=0; MSM RC=0. Exactly one exact-path MSM insertion, 2026-10-02 00:16:20 +03:00, uptime start530.96/end531.04. MSM initialized DRM and native fbdev asynchronously; final `/dev/dri/card1`, `renderD128`, connector `card1-DSI-1`, `/dev/fb0=msmdrmfb`. Simpledrm/card0 was replaced.
- No module unload/reload, second insertion, extra reboot, clock manipulation, boot/DT/module-tree edit or post-run source/build change. Final boot hashes and module-tree inventory match the validated baseline.

## Result classifications

| Question | Result |
|---|---|
| FRAMEBUFFER_CONTENT | ZERO/BLACK **in sampled windows**; non-black UI not demonstrated; whole-frame contents remain unproved |
| VIDEO_START | PROVEN for host busy + timing/input/frame progression, NOT proof of successful on-glass output |
| FIRST_ABNORMAL_EVENT | FIFO_OVERFLOW |
| ORDERING | FIFO_OVERFLOW_FIRST, HIGH confidence |
| EVENT_LOCATION | UNKNOWN exact onset; first observation early active frame1 lines42–44; onset interval straddles active-start boundary |
| FIFO_LANES | All four first observed together; individual ordering/electrical simultaneity unresolved |
| PACKETIZER | UNKNOWN; live packet/byte counters and transmit/stall sub-states not exposed by verified register model |
| LANE_STATE | UNKNOWN electrical HS progress; defined stop/ULPS/direction/config readbacks captured below |
| MDP_CONTROL | YES, healthy at sampled first DSI failure; bounded control, not end-to-end pixel delivery proof |
| TIMEOUT | HS TX threshold65535/resolution0/stop-enable0; exact configured duration UNKNOWN |
| NEXT_DECISION | MORE_DSI_INSTRUMENTATION_REQUIRED |

## Decisive event chronology

Use captured monotonic `*_ns`, not journal/dmesg prefixes: buffer output is deferred until after the two running frames. Four FIFO/TIMEOUT sandwich reads each have their own completion timestamp. Original event-clear count remains0 throughout all72 records.

| Record | Captured time | Frame/line | FIFO / HS timeout |
|---|---|---|---|
| 1, before input | 531.351772740s FIFO read | 0/0 | 0x11111000 /0 |
| 2, normal input enabled | begin531.351790136s | 1/1–2 | 0x11111000 /0; STATUS0 becomes8 (normal video busy) |
| 3, last clean | FIFO2 at531.351845345s | 1/5–6 | 0x11111000 /0 |
| 4, first abnormal | FIFO1 at531.352322386s | 1/42–44 | 0x44441000 /0 in BOTH sandwich reads |
| 10, still no timeout | TIMEOUT2 at531.355326769s | 1/279–280 | 0x44441000 /0 |
| 11, first HS timeout | TIMEOUT1 at531.355821831s | 1/318–319 | 0x44441000 /1 in BOTH sandwich reads |
| 37, second frame | begin531.368582296s | 2/8–9 | 0x55551000 /1; VIDEO_DONE bit16 present |
| 71, terminal boundary | begin531.385262943s | 3/6–7 | 0x55551000 /1; two prior running frames captured |

Overflow onset is bounded to `(531351845345,531352322386]ns`, a477.041us interval. First observation is532.250us after the after-enable sample began. Last clean lines5–6 and first faulty lines42–44 straddle programmed active start16 (active16..1295); exact onset cannot honestly be classified BEFORE_ACTIVE versus ACTIVE_START. The first observed faulty snapshot is early active, not mid/end-frame.

Timeout onset is bounded to `(531355326769,531355821831]ns`; first observation is4.031695ms after the after-enable sample began. Timeout onset is3.536633..4.031695ms after that enable observation; this is **not** the timer's configured duration. It was observed during active frame1 lines318–319; last timeout-clear lines279–280 were also active.

There is at least **3.004383ms** of witnessed overflow-before-timeout interval. Overflow is already set before later timeout-zero reads; pre-input latches were clear and no original FIFO/timeout clear intervened. This rules out HS_TX_TIMEOUT_FIRST and SAME_SAMPLE for this run. It does NOT prove the overflow itself causes timeout: a shared drain/state problem could produce both.

Per-lane HS overflow bits18/22/26/30 (mask0x44440000) were all set in the first abnormal sample. No partial-lane mask was sampled. Individual lane ordering and electrical simultaneity remain UNKNOWN within the sampling gap. Sticky overflow events do not prove continuously full FIFOs; empty flags later return by the frame boundary while overflow remains latched.

## Framebuffer content

The new runtime object was resolved dynamically, and happened to be FB63 again: GEM `ffff00003a50b000`, CPU map `ffff800087981000`, IOVA0x2000, linear XRGB8888,800x1280, pitch3200, size4096000. All four checkpoints—fbdev_setup, before_native_input, post_modeset_setup, post_first_commit—had nine64-byte windows (576bytes) all zero: nonzero_bytes=0/nonblack_pixels=0, FNV1a32=`20e0d2c5`.

Later, at monotonic654.822301249..654.823710422s, a read-only `/dev/fb0` sample identified msmdrmfb from `/proc/fb`, checked800x1280/32bpp/pitch3200, matched sole active native FB63 against DRM inventory, and checked the same active ID before/after.24*64bytes at edges/center and additional top/UI-region locations were zero: nonzero_bytes=0/nonblack_pixels=0, FNV1a32=`f5ebd5c5`, concatenated-window SHA256=`80422bc3d307b4a25bdafcc84ac7fb01cb55a09810e8b0f37bb12e0edb5c48ca`.

All-zero samples are positive evidence of black content at those positions, not proof all4096000bytes are black. No test pattern, mmap/pin, fence wait/cache operation or framebuffer write was performed. CPU samples are point observations, not a synchronized DMA-content proof. This run does not demonstrate non-black UI, and a healthy scanout of these black windows would also look black. A FRAMEBUFFER_CONTENT_PROBLEM behavioral decision is not justified from expected initial blank fbcon samples alone; the independent real DSI overflow still requires explanation.

## Timer configuration

The shifted local controller register definitions give physical HS_TIMER_CTRL0x1a940bc, LP_TIMER_CTRL0x1a940b8, TIMEOUT_STATUS0x1a940c0. All72 samples read HS_TIMER=`0x0000ffff`: HS_TX_TO bits0..15=65535, TIMER_RESOLUTION bits16..19=0, HS_TX_TO_STOP_EN bit28=0. LP_TIMER=`0xffffffff`: LP_RX_TO=65535 and BTA_TO=65535. Cached escape rate19.2MHz, EOT=1, CLKOUT_TIMING=0.

The verified local model does not establish the resolution scaling or precise arm/reload/reset edges. Generic vendor comparisons are not exact captured source identity. Therefore effective HS/LP/BTA durations remain UNKNOWN; no guessed conversion of65535/19.2MHz is asserted as the actual timer. Only HS timeout bit0 latched here; LP RX bit4 and BTA bit8 were clear. No separate verified video watchdog/current countdown counter was exposed or fabricated.

## Packetizer, lanes, PLL and MDP control

- STATUS0 stays8: video engine busy. INTR `0xa220aa00` becomes`0xa221aa00` by second frame (VIDEO_DONE), mask`0x13ff3be0`. This proves host/frame activity, not packet-by-packet progression, electrical HS delivery or glass output. Verified local definitions expose no ordinary video long-packet/WC/null/chunk/progress counter; accepting/constructing/transmitting/stalled sub-state stays UNKNOWN.
- CTRL0x1f3: host/video plus four data lanes and clock lane configured enabled. LANE_CTRL=0, SWAP=0. LANE_STATUS0x1f1f initially ->0x1f00 at first overflow ->0x1f1f at terminal boundary. Defined STOPSTATE bits0..4 clear during the observed active interval; ULPS_ACTIVE_NOT bits8..12 remain all set, direction bit16 clear. Leaving stop state is not itself a fault, nor proof serializer transmits correctly. The second-frame blanking sample retains0x1f00; do not claim an invariant blanking stop transition.
- PHY_SYS_CTRL0xc9 and clock/lane0..3 HSTX driver controls0xc remain unchanged (enable configuration readbacks). No exact live electrical HS-active monitor is exposed. PHYERR remains0x88888, the prior non-leading state; none of the locally defined lane0 error bits0/4/8/12/16 were set. ACK=0 in first-two-frame buffer.
- PLL_STAT=0x3 or0x13, lockbit1 remains set. Loop registers0x25/0x5 give divider357 and nominal VCO1.7136GHz. Final CCF summary reports pixel71.4MHz, byte53.55MHz, escape19.2MHz. RCG CMD remains0 (UPDATE clear), pixel CFG0x100, byte CFG0x101 throughout. No recurrence of the previously corrected command-clock transition is shown.
- Exact first-fault control: DMA0 source addr0x2000, stride0xc80=3200, format0x236ff, geometry0x05000320=800x1280. INTF timing1/config0x40000; CTL_TOP0x20/FLUSH0; MDP IRQ_RAW0/mask0x0c000000 and existing underrun count0. These reads follow the fault latch reads within the same19.427us record; they are not literally simultaneous. Continuing frame1->2->3 and prior VSYNC/flush traces independently corroborate MDP progress. No sampled VIDEO_MDP FIFO overflow/underflow or MDP underrun.
- Existing command path: unique sequences1..209 have successful DMA packet-result records; seq202 also emits its existing max-return-packet0x37, so210 result records are not210 initialization commands. Packet1 and packet2 succeed. Ordinary later brightness readbacks can emit invalid response/error work after the immutable first-two-frame buffer; these were not extra probes, and were not used to reorder the early video events.

## Interpretation and limitations

HIGH confidence first-event ordering; MEDIUM confidence continuing upstream MDP health; LOW confidence distinguishing effective lane drain, packetizer scheduling, lane state-machine stall, or an undocumented controller constraint. An overflow-first timeline weakens timeout-expiration-as-the-first-trigger, but does not eliminate configuration contributing indirectly. The nominal clock/bandwidth calculation alone still does not justify increasing byte/lane rate, changing packetization, changing timeout, or manipulating lanes.

The justified next decision is **MORE_DSI_INSTRUMENTATION_REQUIRED**, pending review of this result. No next experiment was run or built. Any future proposal must target documented drain/transition observability and distinguish lack of visible non-black content separately; undocumented registers or guessed timer semantics are not substitutes for evidence.

## Evidence and stop

- Raw continuous stream: `kernel-live.log`,1021 TBX505X_TRACE lines, including all193 Probe-07 lines. Final bounded dmesg contains671 traces/173 Probe-07 lines: its early history wrapped, so continuous off-tablet stream is authoritative for startup content and early commands. All remaining dmesg Probe-07 records are present in the stream; no first-frame data lost.
-72 diagnostic records,67 timer callbacks, dropped=0; read windows16.355..21.302us; timer spacing470.739..527.250us, median499.6715us. Sampling gap is not exact event time. CPU diagnostic locking/reads can perturb timing; no timing-neutral claim is made. Deferred print times must never replace captured timestamps.
- Prior Probe-06 evidence independently verified and current state backed up before reboot. Previous Probe-06 reviewed bundle SHA256`bef45499491cbf735e64a4544b0665924c85d0f583acf28e89182d4e814de669`; current pre-reboot archive SHA256`38fa1bc8c3bfcba1dbd04d9d3897374db0b44982b9fe23a6650ee3fef825bdf1` with84 state-file hashes matched.
- New off-tablet tablet-state archive SHA256`2c5d2cbdab0552deda493618f7cacc6e9d23f55c5ae672f540283d2106d92cd1`, verified before safe extraction. Later read-only FB output was already streamed directly to host. Live health stream remained on the same boot; no panic was captured. Kernel logger reader closed deliberately after preservation; no tablet/module changes made on close.
- `metrics-final.json` is the authoritative reproducible analysis, superseding the earlier dmesg-only offline metrics. `DECISIVE_TRACE_LINES-final.txt` contains23 full unmodified decisive trace lines. Full records/context/module/DRM/sysfs/clock/tree evidence and complete build/source/ABI/package provenance are included in the final host bundle.
- Final host bundle SHA256 is stored in `../native-stage-b-06-evidence.tar.gz.sha256` and its archive verification receipt. The hash is external to this report to avoid self-reference.

**STOP: leave the one-probe boot/modules untouched. No fix, rebuild, retry, unload/reload, clock operation, rollback or further reboot until reviewed.**
