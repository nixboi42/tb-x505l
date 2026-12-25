# Exhaustive dormant support inventory

## drivers/gpu/drm/msm/tbx_probe06.h

Every line of this retained file is DEAD/UNREFERENCED in the current build: no active translation unit includes it, and no compiled dependency or symbol references it. All helper bodies, nested local variables, fields, counters, locks, timer/work structures and buffers below consequently have no initialization/read/write/acquisition/runtime layout in the module.

```c
/* SPDX-License-Identifier: GPL-2.0-only */
#ifndef TBX_PROBE06_H
#define TBX_PROBE06_H
#include <linux/atomic.h>
#include <linux/ktime.h>
#include <linux/of.h>
#include <linux/printk.h>
#include <linux/sched.h>

/* Diagnostic counters only; never modify a driver/hardware state field. */
static inline int tbx06_event(atomic_t *counter, int limit)
{
	if (atomic_read(counter) >= limit ||
	    !of_machine_is_compatible("lenovo,tbx505x"))
		return 0;
	return atomic_inc_return(counter);
}
static inline bool tbx06_take(atomic_t *counter, int limit)
{
	int n = tbx06_event(counter, limit);
	return n > 0 && n <= limit;
}
/* Same backend as vprintk_deferred(), using the exported vprintk_emit().
 * Avoid synchronous legacy-console/fbcon recursion from imageblit/IRQ traces.
 */
static __printf(1, 2) void tbx06_log_deferred(const char *fmt, ...)
{
	va_list args;
	va_start(args, fmt);
	vprintk_emit(0, LOGLEVEL_SCHED, NULL, fmt, args);
	va_end(args);
}
#define TBX06_LOG(fmt, ...) tbx06_log_deferred(KERN_INFO "TBX505X_TRACE: probe=06 " fmt \
	" ns=%llu cpu=%u pid=%d\n", ##__VA_ARGS__, \
	(unsigned long long)ktime_get_ns(), raw_smp_processor_id(), current->pid)
#endif
```

## drivers/gpu/drm/msm/tbx_probe07.h

Every line of this retained file is DEAD/UNREFERENCED in the current build: no active translation unit includes it, and no compiled dependency or symbol references it. All helper bodies, nested local variables, fields, counters, locks, timer/work structures and buffers below consequently have no initialization/read/write/acquisition/runtime layout in the module.

```c
/* SPDX-License-Identifier: GPL-2.0-only */
#ifndef TBX_PROBE07_H
#define TBX_PROBE07_H
#include "tbx_probe06.h"
struct mipi_dsi_host;
struct drm_framebuffer;
struct tbx07_dsi_sample {
	u64 f1_ns, t1_ns, f2_ns, t2_ns;
	u32 valid, fifo1, timeout1, fifo2, timeout2, status, intr, mask;
	u32 ctrl, vid0, vid1, lanes, lane_ctrl, lane_swap, phyerr, ack, clk;
	u32 hs_timer, lp_timer, eot, clkout, esc_rate, clear_ops;
	u32 pll_stat, loop0, loop1, vco_ctrl, pll_ctrl, pixel_div, ssc0;
	u32 pixel_cmd, pixel_cfg, byte_cmd, byte_cfg;
	u32 phy_sys, hstx_clk, hstx0, hstx1, hstx2, hstx3;
};
#define TBX07_LOG(fmt, ...) tbx06_log_deferred(KERN_INFO "TBX505X_TRACE: probe=07 " fmt "\n", ##__VA_ARGS__)
void msm_dsi_host_tbx07_read(struct mipi_dsi_host *host, struct tbx07_dsi_sample *r);
#if IS_ENABLED(CONFIG_DRM_MSM_DPU)
void msm_tbx07_video_stop(void);
#else
static inline void msm_tbx07_video_stop(void) { }
#endif
#if IS_ENABLED(CONFIG_DRM_FBDEV_EMULATION)
void msm_tbx07_fb_sample(struct drm_framebuffer *fb, const char *where, u64 known_iova);
#else
static inline void msm_tbx07_fb_sample(struct drm_framebuffer *fb, const char *where, u64 known_iova) { }
#endif
#endif
```

## drivers/gpu/drm/msm/tbx_probe07_video.h

Every line of this retained file is DEAD/UNREFERENCED in the current build: no active translation unit includes it, and no compiled dependency or symbol references it. All helper bodies, nested local variables, fields, counters, locks, timer/work structures and buffers below consequently have no initialization/read/write/acquisition/runtime layout in the module.

```c
/* SPDX-License-Identifier: GPL-2.0-only */
/* Included once by dpu_encoder_phys_vid.c; all added state is diagnostic. */
#include <linux/hrtimer.h>
#include <linux/workqueue.h>
#include "tbx_probe07.h"
#include "tbx_probe09.h"

#define TBX07_MAX_RECORDS 128
#define TBX07_MAX_TICKS 72
#define TBX07_PERIOD_NS 500000ULL
#define TBX07_WINDOW_NS 36000000ULL
#define TBX09_FINE_PERIOD_NS 9000ULL
#define TBX09_FINE_ARM_NS 130000ULL
#define TBX09_FINE_WINDOW_NS 400000ULL
#define TBX09_FINE_READ_BUDGET_NS 4000ULL
#define TBX09_FINE_MAX_TICKS 32
struct tbx09_control {
	u64 begin_ns, end_ns;
	u32 line, frame_end, line_end, src_addr, src_stride, ctl_top, ctl_flush;
	u32 underruns, pending, valid;
	struct tbx09_edge_sample after;
};
struct tbx07_video_record {
	u64 begin_ns, end_ns;
	u32 order, trigger, change, frame, line, frame_end, line_end;
	u32 timing, cfg, irq_raw, irq_mask, underruns, ctl_top, ctl_flush;
	u32 control, src_addr, src_stride, src_format, src_size;
	u32 fine, pending;
	u64 fine_end_ns, expanded_begin_ns;
	u64 line_begin_ns, line_read_ns, line_end_begin_ns, line_end_read_ns;
	struct tbx09_edge_sample edge;
	struct tbx09_control clean;
	u64 detected_ns;
	u32 detected_fifo, detect_source;
	u32 expanded_frame, expanded_line, expanded_frame_end, expanded_line_end;
	struct tbx07_dsi_sample dsi;
};
static struct {
	struct hrtimer timer;
	struct work_struct emit;
	struct dpu_encoder_phys *owner;
	void __iomem *src;
	bool initialized, consumed, capturing, ready;
	u32 count, ticks, dropped, first_fault, first_frame, last_fifo, last_timeout, last_status;
	u64 start_ns;
	bool fine_active;
	u32 fine_ticks, fine_records, fine_last_line, fine_stop_reason;
	u32 first_overflow, coarse_ticks;
	u64 fine_max_read_ns, fine_min_read_ns, fine_sum_read_ns;
	u64 fine_max_total_ns, gate_max_read_ns;
	u32 clean_line_mask, expanded_count;
	struct tbx07_video_record record[TBX07_MAX_RECORDS];
} tbx07_video;
static DEFINE_RAW_SPINLOCK(tbx07_video_lock);

/* Diagnostic stop reasons: 1 overflow (legacy), 2 line>18, 3 frame changed,
 * 4 tick ceiling, 5 time ceiling, 6 compact-read budget, 7 unavailable.
 * No reason changes hardware or any driver return value.
 */
static void tbx09_fine_locked(void)
{
	struct dpu_encoder_phys *p = tbx07_video.owner;
	struct dpu_hw_intf *intf = p->hw_intf;
	struct tbx07_video_record *r;
	u32 frame, line;
	u64 cost, gate_ns = ktime_get_ns();

	tbx07_video.fine_ticks++;
	frame = DPU_REG_READ(&intf->hw, 0xac);
	/* Bracket the actual line read, not callback dispatch or deferred print. */
	cost = ktime_get_ns();
	line = DPU_REG_READ(&intf->hw, 0xb0);
	if (frame && !tbx07_video.first_frame)
		tbx07_video.first_frame = frame;
	if ((frame != tbx07_video.first_frame && frame) || frame > 1) {
		tbx07_video.fine_stop_reason = 3;
		goto stop;
	}
	if (line > 18) {
		tbx07_video.fine_stop_reason = 2;
		goto stop;
	}
	if (tbx07_video.fine_ticks > TBX09_FINE_MAX_TICKS) {
		tbx07_video.fine_stop_reason = 4;
		goto stop;
	}
	if (ktime_get_ns() - tbx07_video.start_ns >= TBX09_FINE_WINDOW_NS) {
		tbx07_video.fine_stop_reason = 5;
		goto stop;
	}
	/* Actual frame/line progress gates storage; timer is only a wakeup.
	 * No polling loop, wall-clock sleep, repeated reads to catch up or printk.
	 */
	if (!frame || line < 15) {
		cost = ktime_get_ns() - gate_ns;
		if (cost > tbx07_video.gate_max_read_ns)
			tbx07_video.gate_max_read_ns = cost;
		return;
	}
	if (tbx07_video.count == TBX07_MAX_RECORDS) {
		tbx07_video.dropped++;
		tbx07_video.fine_stop_reason = 4;
		goto stop;
	}
	r = &tbx07_video.record[tbx07_video.count];
	r->order = ++tbx07_video.count;
	r->trigger = 5;
	r->fine = 1;
	r->begin_ns = gate_ns;
	r->line_begin_ns = cost;
	/* Upper bound includes bookkeeping after the line read: conservative. */
	r->line_read_ns = ktime_get_ns();
	r->frame = frame;
	r->line = line;
	msm_dsi_host_tbx09_fifo(p->dpu_kms->base.dsi[0]->host, &r->edge);
	/* Fourth MMIO read brackets FIFO completion without a second frame read.
	 * Only frame1/lines14..19 are eligible; a line rollover cannot be called
	 * an exact line observation. Repeated same-line samples are retained.
	 */
	r->frame_end = frame;
	r->line_end_begin_ns = ktime_get_ns();
	r->line_end = DPU_REG_READ(&intf->hw, 0xb0);
	r->line_end_read_ns = ktime_get_ns();
	r->fine_end_ns = ktime_get_ns();
	r->end_ns = r->fine_end_ns;
	cost = r->fine_end_ns - r->begin_ns;
	if (cost > tbx07_video.fine_max_read_ns)
		tbx07_video.fine_max_read_ns = cost;
	if (!tbx07_video.fine_records || cost < tbx07_video.fine_min_read_ns)
		tbx07_video.fine_min_read_ns = cost;
	tbx07_video.fine_sum_read_ns += cost;
	tbx07_video.fine_records++;
	tbx07_video.fine_last_line = line;
	if (!r->edge.valid) {
		tbx07_video.fine_stop_reason = 7;
		goto stop;
	}
	r->detected_fifo = r->edge.fifo;
	r->detected_ns = r->edge.fifo_ns;
	r->detect_source = 1;
	/* No legacy clean-control MMIO sweep in the horizontal-phase window. */
	if (ktime_get_ns() - gate_ns > tbx07_video.fine_max_total_ns)
		tbx07_video.fine_max_total_ns = ktime_get_ns() - gate_ns;
	if ((r->detected_fifo & 0x44440000) && !tbx07_video.first_overflow) {
		tbx07_video.first_overflow = r->order;
		if (!tbx07_video.first_fault)
			tbx07_video.first_fault = r->order;
		/* Continue bounded phase observations through line18 after this edge.
		 * The latched overflow is never cleared by this instrumentation. */
		r->control = 1;
		r->expanded_begin_ns = ktime_get_ns();
		tbx07_video.expanded_count++;
		r->expanded_frame = DPU_REG_READ(&intf->hw, 0xac);
		r->expanded_line = DPU_REG_READ(&intf->hw, 0xb0);
		msm_dsi_host_tbx10_control(p->dpu_kms->base.dsi[0]->host, &r->dsi);
		r->timing = DPU_REG_READ(&intf->hw, 0);
		r->cfg = DPU_REG_READ(&intf->hw, 4);
		r->ctl_top = DPU_REG_READ(&p->hw_ctl->hw, 0x14);
		r->ctl_flush = DPU_REG_READ(&p->hw_ctl->hw, 0x18);
		r->underruns = atomic_read(&p->underrun_cnt);
		r->pending = atomic_read(&p->pending_kickoff_cnt);
		if (tbx07_video.src) {
			r->src_addr = readl_relaxed(tbx07_video.src + 0x14);
			r->src_stride = readl_relaxed(tbx07_video.src + 0x24);
		}
		r->expanded_frame_end = DPU_REG_READ(&intf->hw, 0xac);
		r->expanded_line_end = DPU_REG_READ(&intf->hw, 0xb0);
	}
	if (cost > TBX09_FINE_READ_BUDGET_NS) {
		tbx07_video.fine_stop_reason = 6;
		tbx07_video.fine_active = false;
	}
	r->end_ns = ktime_get_ns();
	return;
stop:
	tbx07_video.fine_active = false;
}

/* Caller owns the diagnostic lock; no existing driver lock/order changes. */
static void tbx07_collect_locked(u32 trigger)
{
	struct dpu_encoder_phys *p = tbx07_video.owner;
	struct tbx07_video_record *r;
	struct dpu_hw_intf *intf;
	struct dpu_hw_ctl *ctl;
	u32 fifo, timeout, fault;

	if (!tbx07_video.capturing || !p || !p->hw_intf || !p->hw_ctl ||
	    !p->dpu_kms->base.dsi[0])
		return;
	if (tbx07_video.count == TBX07_MAX_RECORDS) {
		tbx07_video.dropped++;
		return;
	}
	r = &tbx07_video.record[tbx07_video.count];
	r->order = ++tbx07_video.count;
	r->trigger = trigger;
	r->begin_ns = ktime_get_ns();
	intf = p->hw_intf;
	ctl = p->hw_ctl;
	r->frame = DPU_REG_READ(&intf->hw, 0xac);
	r->line = DPU_REG_READ(&intf->hw, 0xb0);
	msm_dsi_host_tbx07_read(p->dpu_kms->base.dsi[0]->host, &r->dsi);
	r->timing = DPU_REG_READ(&intf->hw, 0);
	if (r->timing && r->frame && !tbx07_video.first_frame)
		tbx07_video.first_frame = r->frame;
	r->cfg = DPU_REG_READ(&intf->hw, 4);
	r->irq_raw = readl_relaxed(p->dpu_kms->mmio + 0x14);
	r->irq_mask = readl_relaxed(p->dpu_kms->mmio + 0x10);
	r->underruns = atomic_read(&p->underrun_cnt);
	r->ctl_top = DPU_REG_READ(&ctl->hw, 0x14);
	r->ctl_flush = DPU_REG_READ(&ctl->hw, 0x18);
	fifo = r->dsi.fifo1 | r->dsi.fifo2;
	timeout = r->dsi.timeout1 | r->dsi.timeout2;
	r->change = ((fifo & ~tbx07_video.last_fifo & 0x44440000) ? 1 : 0) |
		((timeout & ~tbx07_video.last_timeout & 1) ? 2 : 0) |
		((r->dsi.status != tbx07_video.last_status) ? 4 : 0);
	fault = (fifo & 0xcccc4409) || timeout ||
		(r->dsi.status & BIT(31)) || (r->dsi.clk & BIT(16));
	if (r->dsi.valid && fault && !tbx07_video.first_fault) {
		tbx07_video.first_fault = r->order;
		r->control = 1;
		if (tbx07_video.src) {
			r->src_addr = readl_relaxed(tbx07_video.src + 0x14);
			r->src_stride = readl_relaxed(tbx07_video.src + 0x24);
			r->src_format = readl_relaxed(tbx07_video.src + 0x30);
			r->src_size = readl_relaxed(tbx07_video.src);
		}
	}
	tbx07_video.last_fifo = fifo;
	tbx07_video.last_timeout = timeout;
	tbx07_video.last_status = r->dsi.status;
	r->frame_end = DPU_REG_READ(&intf->hw, 0xac);
	r->line_end = DPU_REG_READ(&intf->hw, 0xb0);
	r->end_ns = ktime_get_ns();
}

/* Only the closed, immutable buffer is emitted; no hardware is read here. */
static void tbx07_emit_work(struct work_struct *work)
{
	u32 i;

	TBX09_LOG("stage=video_buffer_begin records=%u ticks=%u dropped=%u first_fault=%u first_frame=%u period_ns=%llu start_ns=%llu packetizer_counters=NOT_EXPOSED",
		tbx07_video.count, tbx07_video.ticks, tbx07_video.dropped,
		tbx07_video.first_fault, tbx07_video.first_frame, TBX07_PERIOD_NS, tbx07_video.start_ns);
	TBX09_LOG("stage=fine_summary records=%u ticks=%u period_ns=%llu arm_ns=%llu window_ns=%llu read_budget_ns=%llu min_read_ns=%llu sum_read_ns=%llu max_read_ns=%llu max_pre_expand_ns=%llu max_gate_ns=%llu stop_reason=%u first_overflow=%u expanded_count=%u requested_lines=15..18 repeated_lines=1 occupancy_counter=NOT_EXPOSED electrical_hs_active=NOT_EXPOSED",
		tbx07_video.fine_records, tbx07_video.fine_ticks, TBX09_FINE_PERIOD_NS,
		TBX09_FINE_ARM_NS, TBX09_FINE_WINDOW_NS, TBX09_FINE_READ_BUDGET_NS,
		tbx07_video.fine_min_read_ns, tbx07_video.fine_sum_read_ns,
		tbx07_video.fine_max_read_ns, tbx07_video.fine_max_total_ns,
		tbx07_video.gate_max_read_ns, tbx07_video.fine_stop_reason,
		tbx07_video.first_overflow, tbx07_video.expanded_count);
	for (i = 0; i < tbx07_video.count; i++) {
		const struct tbx07_video_record *r = &tbx07_video.record[i];
		const struct tbx07_dsi_sample *s = &r->dsi;
		if (r->fine) {
			const struct tbx09_edge_sample *e = &r->edge;
			const struct tbx09_control *c = &r->clean;
			TBX09_LOG("stage=horizontal_observation order=%u frame=%u line=%u line_begin_ns=%llu line_read_ns=%llu line_end=%u line_end_begin_ns=%llu line_end_read_ns=%llu fifo=%x fifo_begin_ns=%llu fifo_end_ns=%llu lanes=%x lane_begin_ns=%llu lane_end_ns=%llu valid=%u clear_ops=%u physical_phase=NOT_EXPOSED",
				r->order, r->frame, r->line, r->line_begin_ns, r->line_read_ns,
				r->line_end, r->line_end_begin_ns, r->line_end_read_ns,
				e->fifo, e->fifo_begin_ns, e->fifo_ns, e->lanes,
				e->lane_begin_ns, e->lane_end_ns, e->valid, e->clear_ops);
			TBX09_LOG("stage=fine_sample order=%u valid=%u begin_ns=%llu fine_end_ns=%llu end_ns=%llu frame=%u line=%u frame_cached=%u line_end=%u fifo=%08x fifo_ns=%llu clear_ops=%u detected_fifo=%x detected_ns=%llu detect_source=%u expanded=%u expanded_begin_ns=%llu",
				r->order, e->valid, r->begin_ns, r->fine_end_ns, r->end_ns,
				r->frame, r->line, r->frame_end, r->line_end, e->fifo, e->fifo_ns,
				e->clear_ops, r->detected_fifo, r->detected_ns, r->detect_source,
				r->control, r->expanded_begin_ns);
			if (c->valid)
				TBX09_LOG("stage=clean_control order=%u begin_ns=%llu end_ns=%llu line=%u frame_end=%u line_end=%u src_addr=%x src_stride=%x ctl_top=%x ctl_flush=%x underruns=%u pending=%u fifo_after=%x fifo_after_ns=%llu fifo_valid=%u clear_ops_after=%u",
					r->order, c->begin_ns, c->end_ns, c->line, c->frame_end,
					c->line_end, c->src_addr, c->src_stride, c->ctl_top,
					c->ctl_flush, c->underruns, c->pending, c->after.fifo,
					c->after.fifo_ns, c->after.valid, c->after.clear_ops);
			if (!r->control)
				continue;
			TBX09_LOG("stage=expanded_window order=%u begin_ns=%llu end_ns=%llu frame=%u line=%u frame_end=%u line_end=%u",
				r->order, r->expanded_begin_ns, r->end_ns, r->expanded_frame,
				r->expanded_line, r->expanded_frame_end, r->expanded_line_end);
			TBX09_LOG("stage=first_overflow_control order=%u valid=%u status=%x pll_stat=%x pixel_cmd=%x byte_cmd=%x timing=%x intf_cfg=%x ctl_top=%x ctl_flush=%x src_addr=%x src_stride=%x underruns=%u pending=%u",
				r->order, s->valid, s->status, s->pll_stat, s->pixel_cmd,
				s->byte_cmd, r->timing, r->cfg, r->ctl_top, r->ctl_flush,
				r->src_addr, r->src_stride, r->underruns, r->pending);
			continue; /* compact fields only: do not print unacquired full state */
		}
		TBX09_LOG("stage=video_sample order=%u trigger=%u change=%x valid=%u begin_ns=%llu end_ns=%llu frame=%u line=%u frame_end=%u line_end=%u fifo1=%08x timeout1=%x fifo2=%08x timeout2=%x f1_ns=%llu t1_ns=%llu f2_ns=%llu t2_ns=%llu status=%x intr=%x mask=%x ctrl=%x vid0=%x vid1=%x lane_status=%x lane_ctrl=%x lane_swap=%x phyerr=%x ack=%x clk=%x clear_ops=%u",
			r->order, r->trigger, r->change, s->valid, r->begin_ns, r->end_ns,
			r->frame, r->line, r->frame_end, r->line_end,
			s->fifo1, s->timeout1, s->fifo2, s->timeout2,
			s->f1_ns, s->t1_ns, s->f2_ns, s->t2_ns, s->status,
			s->intr, s->mask, s->ctrl, s->vid0, s->vid1, s->lanes,
			s->lane_ctrl, s->lane_swap, s->phyerr, s->ack, s->clk, s->clear_ops);
		TBX09_LOG("stage=video_control order=%u hs_timer=%x lp_timer=%x eot=%x clkout=%x esc_rate_cached=%u pll_stat=%x loop0=%x loop1=%x vco_ctrl=%x pll_ctrl=%x pixel_div=%x ssc0=%x pixel_cmd=%x pixel_cfg=%x byte_cmd=%x byte_cfg=%x timing=%x intf_cfg=%x irq_raw=%x irq_mask=%x ctl_top=%x ctl_flush=%x fault_control=%u src_addr=%x src_stride=%x src_format=%x src_size=%x",
			r->order, s->hs_timer, s->lp_timer, s->eot, s->clkout, s->esc_rate,
			s->pll_stat, s->loop0, s->loop1, s->vco_ctrl, s->pll_ctrl,
			s->pixel_div, s->ssc0, s->pixel_cmd, s->pixel_cfg,
			s->byte_cmd, s->byte_cfg, r->timing, r->cfg,
			r->irq_raw, r->irq_mask, r->ctl_top, r->ctl_flush, r->control,
			r->src_addr, r->src_stride, r->src_format, r->src_size);
		if (r->trigger != 3 || r->change || r->control)
			TBX09_LOG("stage=video_lane order=%u phy_sys=%x hstx_clk=%x hstx0=%x hstx1=%x hstx2=%x hstx3=%x underruns=%u",
				r->order, s->phy_sys, s->hstx_clk, s->hstx0, s->hstx1,
				s->hstx2, s->hstx3, r->underruns);
	}
	TBX09_LOG("stage=video_buffer_end records=%u dropped=%u first_fault=%u ns=%llu",
		tbx07_video.count, tbx07_video.dropped, tbx07_video.first_fault,
		(unsigned long long)ktime_get_ns());
}

static enum hrtimer_restart tbx07_timer(struct hrtimer *timer)
{
	bool finish;
	u64 overruns;

	/* Natural-boundary holders disable local IRQs and perform bounded MMIO
	 * only, so this cannot recurse on the interrupted CPU or sleep.
	 */
	raw_spin_lock(&tbx07_video_lock);
	if (!tbx07_video.capturing) {
		raw_spin_unlock(&tbx07_video_lock);
		return HRTIMER_NORESTART;
	}
	if (tbx07_video.fine_active)
		tbx09_fine_locked();
	else {
		tbx07_collect_locked(3);
		tbx07_video.coarse_ticks++;
	}
	tbx07_video.ticks++;
	finish = tbx07_video.coarse_ticks >= TBX07_MAX_TICKS ||
		ktime_get_ns() - tbx07_video.start_ns >= TBX07_WINDOW_NS ||
		(tbx07_video.first_frame && tbx07_video.count &&
		 tbx07_video.record[tbx07_video.count - 1].frame >= tbx07_video.first_frame + 2);
	if (finish) {
		tbx07_video.capturing = false;
		tbx07_video.ready = true;
	}
	overruns = finish ? 0 : hrtimer_forward_now(timer,
		ns_to_ktime(tbx07_video.fine_active ? TBX09_FINE_PERIOD_NS : TBX07_PERIOD_NS));
	if (overruns > 1)
		tbx07_video.dropped += overruns - 1;
	raw_spin_unlock(&tbx07_video_lock);
	if (finish) {
		schedule_work(&tbx07_video.emit);
		return HRTIMER_NORESTART;
	}
	return HRTIMER_RESTART;
}

/* Lifecycle join for diagnostic work only; no hardware/driver state write. */
void msm_tbx07_video_stop(void)
{
	unsigned long flags;
	bool emit = false;

	if (!READ_ONCE(tbx07_video.initialized))
		return;
	raw_spin_lock_irqsave(&tbx07_video_lock, flags);
	if (tbx07_video.capturing) {
		tbx07_video.capturing = false;
		tbx07_video.ready = true;
		emit = tbx07_video.count != 0;
	}
	raw_spin_unlock_irqrestore(&tbx07_video_lock, flags);
	hrtimer_cancel(&tbx07_video.timer);
	if (emit)
		schedule_work(&tbx07_video.emit);
}

static void tbx07_video_release(struct drm_device *dev, void *data)
{
	msm_tbx07_video_stop();
	cancel_work_sync(&tbx07_video.emit);
	tbx07_video.initialized = false;
	tbx07_video.owner = NULL;
}

static void tbx07_video_init(struct drm_device *dev, struct dpu_encoder_phys *p)
{
	if (tbx07_video.initialized || !of_machine_is_compatible("lenovo,tbx505x"))
		return;
	hrtimer_setup(&tbx07_video.timer, tbx07_timer, CLOCK_MONOTONIC, HRTIMER_MODE_REL);
	INIT_WORK(&tbx07_video.emit, tbx07_emit_work);
	if (drmm_add_action(dev, tbx07_video_release, NULL)) {
		TBX09_LOG("stage=video_sampler_disabled reason=trace_cleanup_registration ns=%llu",
			(unsigned long long)ktime_get_ns());
		return; /* Original encoder construction result is unchanged. */
	}
	tbx07_video.owner = p;
	tbx07_video.initialized = true;
}

static void tbx07_video_prepare(struct dpu_encoder_phys *p)
{
	unsigned long flags;
	u32 i;

	if (!tbx07_video.initialized || tbx07_video.consumed ||
	    tbx07_video.owner != p || !p->hw_intf || !p->hw_ctl ||
	    !p->dpu_kms->base.dsi[0])
		return;
	for (i = 0; i < p->dpu_kms->catalog->sspp_count; i++)
		if (p->dpu_kms->catalog->sspp[i].id == SSPP_DMA0)
			tbx07_video.src = p->dpu_kms->mmio + p->dpu_kms->catalog->sspp[i].base;
	raw_spin_lock_irqsave(&tbx07_video_lock, flags);
	tbx07_video.consumed = true;
	tbx07_video.capturing = true;
	tbx07_collect_locked(1); /* Pre-input baseline; timer not armed yet. */
	raw_spin_unlock_irqrestore(&tbx07_video_lock, flags);
}

static void tbx07_video_start(struct dpu_encoder_phys *p)
{
	unsigned long flags;
	bool arm = false;

	if (!tbx07_video.initialized || tbx07_video.owner != p)
		return;
	raw_spin_lock_irqsave(&tbx07_video_lock, flags);
	if (tbx07_video.capturing && !tbx07_video.start_ns) {
		tbx07_video.start_ns = ktime_get_ns();
		tbx07_collect_locked(2);
		tbx07_video.fine_active = !(tbx07_video.last_fifo & 0x44440000);
		if (!tbx07_video.fine_active) {
			tbx07_video.first_overflow = tbx07_video.first_fault;
			tbx07_video.fine_stop_reason = 1;
		}
		arm = true;
	}
	raw_spin_unlock_irqrestore(&tbx07_video_lock, flags);
	if (arm)
		hrtimer_start(&tbx07_video.timer, ns_to_ktime(TBX09_FINE_ARM_NS), HRTIMER_MODE_REL);
}

static void tbx07_video_vsync(struct dpu_encoder_phys *p)
{
	unsigned long flags;
	if (!tbx07_video.initialized || tbx07_video.owner != p)
		return;
	/* Do not compete with compact first-frame reads using a full IRQ snapshot. */
	if (READ_ONCE(tbx07_video.fine_active))
		return;
	raw_spin_lock_irqsave(&tbx07_video_lock, flags);
	tbx07_collect_locked(4);
	raw_spin_unlock_irqrestore(&tbx07_video_lock, flags);
}
```

## drivers/gpu/drm/msm/tbx_probe08.h

Every line of this retained file is DEAD/UNREFERENCED in the current build: no active translation unit includes it, and no compiled dependency or symbol references it. All helper bodies, nested local variables, fields, counters, locks, timer/work structures and buffers below consequently have no initialization/read/write/acquisition/runtime layout in the module.

```c
/* SPDX-License-Identifier: GPL-2.0-only */
#ifndef TBX_PROBE08_H
#define TBX_PROBE08_H
#include "tbx_probe07.h"
struct tbx08_edge_sample {
	u64 fifo_ns, timeout_ns;
	u32 valid, fifo, timeout, status, intr, lanes, clear_ops;
};
#define TBX08_LOG(fmt, ...) tbx06_log_deferred(KERN_INFO "TBX505X_TRACE: probe=08 " fmt "\n", ##__VA_ARGS__)
void msm_dsi_host_tbx08_edge(struct mipi_dsi_host *host, struct tbx08_edge_sample *r);
#endif
```

## drivers/gpu/drm/msm/tbx_probe09.h

Every line of this retained file is DEAD/UNREFERENCED in the current build: no active translation unit includes it, and no compiled dependency or symbol references it. All helper bodies, nested local variables, fields, counters, locks, timer/work structures and buffers below consequently have no initialization/read/write/acquisition/runtime layout in the module.

```c
/* SPDX-License-Identifier: GPL-2.0-only */
#ifndef TBX_PROBE09_H
#define TBX_PROBE09_H
#include "tbx_probe07.h"
struct tbx09_edge_sample {
	u64 fifo_ns;
	u32 valid, fifo, clear_ops;
	u64 fifo_begin_ns, lane_begin_ns, lane_end_ns;
	u32 lanes;
};
#define TBX09_LOG(fmt, ...) tbx06_log_deferred(KERN_INFO "TBX505X_TRACE: probe=10 " fmt "\n", ##__VA_ARGS__)
void msm_dsi_host_tbx09_fifo(struct mipi_dsi_host *host, struct tbx09_edge_sample *r);
void msm_dsi_host_tbx10_control(struct mipi_dsi_host *host, struct tbx07_dsi_sample *r);
#endif
```

