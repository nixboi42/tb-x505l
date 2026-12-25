# Probe-09 independent instrumentation review

Verdict: **PASS — TRACE_ONLY; no build-blocking defect found in the staged delta.** Build/ABI/package validation are separate requirements and are not implied by this review.

This reviewer read all three staged files, compared both existing files against the preserved Probe-08 staged source using `git diff --no-index`, and inspected the retained DSI read accessor and deferred logger in the accepted Probe-08 source. No source, build, tablet or hardware action was performed by this reviewer. Only this assigned report was written.

## Reviewed exact files

Root: `C:/Users/user/Documents/Codex/2026-09-27/files-pasted-by-the-user-we/outputs/dsi-video-build-09/source-files/`

| File | SHA256 |
|---|---|
| `dsi/dsi_host.c` | `9609cbd2d00e12d3ec67f6317715a9583e1f5f84bd86beaa251e3e03ddd735e0` |
| `tbx_probe07_video.h` | `f7e7668e32f740c140e5ab1b02e3186ae4056de4fc522e099f268a60d5ead12b` |
| `tbx_probe09.h` | `17fbf9ab71b30b337ad075fb46550134f2d8bd58ba4887421efb17b5c8968c9b` |

Parent files: `C:/Users/user/Documents/Codex/2026-09-27/files-pasted-by-the-user-we/outputs/dsi-video-build-08/source-files/`.

This verdict applies to these exact staged bytes. Any later source modification requires a refreshed review. The main-agent static audit must also verify that staged files match the disposable build tree and that the complete unchanged functional baseline/companions remain intact.

## Hunk audit

| Changed area | Classification | Review result |
|---|---|---|
| `dsi_host.c:27` include | TRACE_ONLY | Adds the new diagnostic declaration. All original host lines are preserved; no host functional code is removed/replaced. |
| `dsi_host.c:235`–`:246` FIFO-only helper | TRACE_ONLY | Power/base guard, exactly one existing normal FIFO-status MMIO read, monotonic timestamp and diagnostic clear-operation counter read. Writes only caller-owned fixed diagnostic memory. No configuration, event acknowledgment or clock operation. |
| New `tbx_probe09.h` | TRACE_ONLY | Fixed diagnostic structure, prototype, deferred-log prefix. No hardware access, allocation or policy. |
| Sampler include/constants/record storage | TRACE_ONLY | Changes only diagnostic wakeup/window/budget and fixed-buffer layout. Driver DSI timeout/timing/rates are untouched. |
| Four-read fine capture | TRACE_ONLY | Frame, line, FIFO and ending line only. Repeated samples on the same line are retained. No catch-up loop or printk. |
| At-most-two clean controls | TRACE_ONLY | Mini source/stride/CTL/underrun observations only at candidate clean lines15/16; independent timestamps plus a post-control FIFO read. No writes to source, CTL or status. |
| One fine first-overflow expansion | TRACE_ONLY | Disables only fine diagnostic capture, then takes retained audited DSI/PHY/clock-control reads and narrow upstream controls. Own expanded frame/line bracket. No event clearing. |
| Deferred emission/labels | TRACE_ONLY | Emits the closed fixed buffer using retained deferred logger. No MMIO is performed in emission. |
| Diagnostic timer routing/rearm | TRACE_ONLY | Selects new fine callback/9us diagnostic period, otherwise retained coarse sampler. Original encoder hooks/start-order are not edited. |
| Diagnostic init failure label/start arm | TRACE_ONLY | Only diagnostic log label and diagnostic timer's initial130us arm change. Driver construction result unchanged. |

No changed hunk introduces clock/rate/OPP operations, mode-flag/packet-data changes, lane forcing, FIFO/IRQ/status clearing, timeout changes, framebuffer writes, sleeps, retries, or altered driver return values. Existing VCCA, DSI error propagation and Probe-05 clock workaround remain outside this delta.

## Bounds and concurrency

- Fine capture is restricted to actual first-frame lines14–19; frame>1, changed nonzero frame, line>19, 32 eligible callback ceiling, 400us elapsed ceiling, fixed-record ceiling or invalid host read terminate fine sampling.
- A fast four-read cost above4us disables further fine capture. If that same record first observes overflow, the one diagnostic expanded snapshot is still captured before fine sampling ends; hardware behavior is unaffected.
- Fixed128 records; no new allocation in fast/expanded sampling. `hrtimer_forward_now()` counts overruns without catch-up polling.
- `clean_line_mask` permits at most one mini-control for original line15 and one for original line16. These are separately timed. FIFO-after detects an edge that occurs during the mini-control; `detect_source=2` preserves its correct timestamp rather than incorrectly calling the original sample faulty.
- Fine first-overflow expansion occurs at most once because fine_active becomes false before expansion. `expanded_count` measures that fine-path expansion specifically; retained coarse snapshots are not counted as fine expansions.
- The raw diagnostic lock and existing lifecycle remain in place. Existing natural-boundary holders disable local IRQs; no new locking of functional driver state/clock refs is introduced. The timer retains non-sleeping accesses and stops diagnostic capture before power/clock teardown via the existing stop hook.
- `capturing=false` under the diagnostic lock closes record mutation before emission. Stop cancels the hrtimer; managed release also cancels emission work. Consumed one-shot state prevents a second diagnostic first-input experiment in the same module lifetime.
- A trace adds unavoidable MMIO and diagnostic-lock latency. Static boundedness is not a measurement of achieved latency; report real hardware costs/overruns instead of claiming zero perturbation.

## Parser/report requirements — avoid misleading coordinates

These are interpretation constraints, not build blockers:

1. `fine_sample.frame_cached` is explicitly copied from the first frame read, **not a second hardware frame read**. FIFO lies between line and line_end reads. If they differ, use a line bracket; do not claim an exact line. A delayed callback/rollover must not be relabeled as a precise first-frame edge merely from cached frame.
2. If `detect_source=1`, edge identity uses the ultra-light sample's `fifo_ns` and line..line_end.
3. If `detect_source=2`, edge identity uses `clean_control.fifo_after_ns`, its separately captured line..line_end and frame_end. The original fine sample was still clean; it must not be rewritten into a first-fault observation at its earlier timestamp.
4. A fine record's generic `video_sample` line/frame fields still refer to the earlier fine observation, while its full DSI register values come from the later expansion. Use `expanded_window`'s independent frame/line/end fields when discussing that expanded register snapshot. Do not attach all expanded values to the exact earlier FIFO-edge line/time.
5. A `clean_control` may cross the overflow edge. Only call it clean throughout if FIFO-after is valid and clean, relevant clear-operation counters show no intervening clear, and its brackets support the claimed frame/line. Otherwise label the control as spanning the edge.
6. If source pointer is unavailable, its zero-initialized address/stride must not be interpreted as a real zero address. Current known DMA0 catalog resolves this pointer, but the main-agent baseline/static checks remain necessary.
7. If no clean sample is captured before an initial fault, call it first observed fault, not a demonstrated clean-to-fault transition. If fine sampling stops due to cost/window/frame/buffer limits, report the limit and fall back only to actual preserved coarse evidence.

## Capture-cost scopes

- `max_read_ns` (and min/sum) covers the four-read fast capture starting at gate_ns, including its frame/line gate checks and FIFO helper; it is the direct comparison against Probe-08's6.876us compact capture.
- `max_gate_ns` covers early frame/line gating samples that do not store a FIFO record. It is not included in fine_records.
- `max_pre_expand_ns` covers the capture prefix including any mini-control and local bookkeeping before expansion. It is **not the complete timer callback or complete IRQ-disabled duration**: it excludes subsequent branch/end bookkeeping, timer-forward/lock overhead and the expansion.
- Per-record `end_ns-begin_ns` covers the fine record's capture interval and, when present, its expanded snapshot. It still excludes parts of the enclosing timer callback/lock. `expanded_window` and `clean_control` provide separate duration fields.
- A 4us fast-path self-disable guard does not impose a4us ceiling on the at-most-two mini-controls or the one expansion. Report their separate/full-record costs and any timer overrun honestly.
- Hardware measurement must establish actual minimum/maximum and timing gaps. The source alone does not prove the new maximum is below6.876us or guarantee line16 coverage.

## Capability limits retained

The retained snapshot records CTRL/VID_CFG/LANE_CTRL/LANE_STATUS, FIFO/timeout/interrupt/status, PLL/RCG state and narrow DPU controls. These are observed hardware words/configuration; the patch does not create a true ordinary-video byte/chunk progress counter or electrical HS-active vector. `PROGRESS_UNOBSERVABLE`, clock/data HS `UNKNOWN`, and same-sample overflow rather than electrical simultaneity remain necessary where no independently verified counter/status exists.

Existing host-enable readback proves VID_MODE_EN/ENABLE were commanded before DPU timing enable; no new start-order behavior or readiness wait is added. The full source sequence is recorded separately in `outputs/probe09-analysis/VIDEO_START_SEQUENCE.md`.

**Proceed only to module-only build/ABI/package checks. This review does not authorize bypassing any hardware preflight or one-probe-per-boot constraint.**
