# Probe-09 capture contract

`TBX505X_TRACE: probe=09` labels new sampler output. Retained Probe04/06/07 labels remain their original values.

Tier1: four MMIO reads (MDP frame, line, DSI FIFO, end-line), powered-host validity guard, monotonic begin/FIFO-completion/end times, original-clear count. No timeout/lane/PLL/RCG/control sweep per edge. Repeated samples inside one line are retained. Timer wakeup9us, initial arm130us; actual frame/line gates14..19. <=32 callbacks/400us, stop at frame change/line>19/4us observed capture-budget breach/unavailable/buffer cap. Actual scheduling and min/median/max costs are measured, not promised by timer period.

Fast `frame_cached` copies the initial frame and is NOT a second MMIO read. A line rollover or long interrupted read cannot be treated as a point observation. `fine_end_ns-begin_ns` measures four-read capture plus gate/bookkeeping, excluding IRQ lock acquisition and later controls/expansion.

Upstream controls: at most once on eligible clean line15 and once16; record their own begin/end/frame/line, source address/stride, CTL top/flush, atomic pending/underrun, and FIFO-after/time/clear count. If FIFO-after first observes overflow, detect_source=2 and the fault bracket is this control's line range/timestamp, not the original clean Tier1 line. If later last-clean is a different record, do not retimestamp earlier controls. max_pre_expand_ns includes the bounded control/capture prefix, not the whole timer callback.

Tier2: one first-overflow expansion, after fine sampling is disabled. Existing audited DSI/IRQ/CTRL/VID/lane/clock/PLL/PHY/RCG words and compact source/CTL/INTF/underrun controls. `expanded_window` independently brackets actual expanded frame/line and timestamps. Generic video_sample carries detecting record coordinates on a fine expanded record; expanded_window is authoritative for expansion position. Never claim expanded values were simultaneous with the detecting FIFO read.

Fixed128-record deferred buffer; existing500us coarse/<=72ticks/36ms/two-frame observation and natural-boundary cleanup remain. No emission/MMIO at deferred buffer printing, no retry or diagnostic event clear. First_overflow and expanded_count expose one-shot behavior; overrun count retained.

Unknowns: PACKETIZER_PROGRESS=PROGRESS_UNOBSERVABLE; true clock/data electrical HS-active UNKNOWN; numeric FIFO occupancy NOT_EXPOSED; ordinary-video WC/chunk/null/current-packet readback unavailable. Video commanded/busy/internal pixel clock, STOP/ULPS and per-lane FIFO event flags are distinct observations. VID0 horizontal LP-stop bits are clear, not an active-only drain-deadline proof.
