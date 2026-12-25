# Complete working-delta audit versus 57ea9b913b941efb86215f9997e13c8ad7172986

All17 tracked changed paths and seven untracked paths are preserved before removal. Categories below apply to individual logical modifications, not an entire mixed file. No UNKNOWN_REQUIRES_REVIEW item is silently deleted. Full original patch/status/file hashes in known-good. Existing device/panel/SoC support already in base is retained, not falsely claimed as newly introduced upstream code.

| Logical modification / path | Exact category | Disposition and evidence |
|---|---|---|
| DTS framebuffer carveout ->20MiB stock splash reservation | REQUIRED_DEVICE_SUPPORT | Retain accepted reviewed layout. Prevent reuse of bootloader display memory; reviewed DTB/Stage-A baseline and all native runs. |
| DTS duplicate experimental &mdss block removal | EXPERIMENTAL_OBSOLETE | Retain deletion of redundant block; remaining enabled node preserved. |
| DTS rotation180 | REQUIRED_DEVICE_SUPPORT | Retain working panel orientation; hardware geometry metadata. |
| Panel orientation member/get_orientation/probe parsing | REQUIRED_DEVICE_SUPPORT | Retain all14 added lines; commands/mode already in base, unchanged209/209 stock sequence. |
| UBWC qcom,sdm429 ->msm8937_data | REQUIRED_DEVICE_SUPPORT | Retain one match; custom UBWC required for successful native MSM binding. |
| Kconfig/Makefile 12nm PHY build wiring | REQUIRED_DEVICE_SUPPORT | Retain; base has no12nm implementation. |
| PHY dt_match and extern cfg declaration | REQUIRED_DEVICE_SUPPORT | Retain; generic binding selects implementation, runtime board scope documented below. |
| Entire custom dsi_phy_12nm.c PLL/PHY implementation except traces/timing fix | REQUIRED_DEVICE_SUPPORT | Retain working register ordering, rates, divisors, SSC, PLL prepare/enable/disable/unprepare; no topology redesign. |
| Custom PHY required vcca regulator table/config | REQUIRED_FUNCTIONAL_FIX | Retain; prior VCCA failure resolved. Generic base bulk acquisition/enable/unwind/disable already balances references. |
| Custom PHY data-lane05/09/07 | REQUIRED_FUNCTIONAL_FIX | Retain; all63 stock candidates/raw parser mapping and Probe12 causal success/readback85/49/07. |
| Custom PHY PLL-before/after callback, lock/analog/readback prints | DIAGNOSTIC_ONLY | Remove prints/callbacks, not actual lock poll or error reporting. Probe04/12 measurement only. |
| dsi_phy.c vcca trace and trace-only of include | DIAGNOSTIC_ONLY | Remove; regulator operations/error unwind untouched. |
| dsi_phy.h temporary PLL trace declaration | DIAGNOSTIC_ONLY | Remove; functional cfg declaration retained. |
| DSI xfer_prepare resume_and_get, rate/enable return checks and PM unwind | REQUIRED_FUNCTIONAL_FIX | Retain accepted error paths; public API checks only, not a new global CCF return fix. |
| DSI power_on PM check and sfpb/reg/clock/OPP unwind | REQUIRED_FUNCTIONAL_FIX | Retain accepted order and cleanup paths; no new power sequencing. |
| DSI active-host command restore retains OPP, public disable drops vote | REQUIRED_FUNCTIONAL_FIX | Retain narrow TB-X505X host0/6G callback condition, helper renamed without probe number. Probe05 causal result. Runtime puts and branch disables unchanged. |
| DSI includes/trace fields/GCC alias/PHY pointer/DMA trace pointer/error-clear counter | DIAGNOSTIC_ONLY | Remove along with all callers/definitions. No other user of these fields. |
| DSI rate/enable/restore/PM/packet/IRQ/DMA-kick snapshots and setup/stop hooks | DIAGNOSTIC_ONLY | Remove; original IRQ acknowledgment/completion, DMA writes/timeouts/data preserved. |
| dsi.h host snapshot declaration | DIAGNOSTIC_ONLY | Restore exact base file. |
| dpu_crtc.c LM/CTL snapshot | DIAGNOSTIC_ONLY | Restore exact base file; blend setup unchanged. |
| dpu_encoder_phys_vid.c state snapshots, sampler lifecycle/vblank/enable hooks | DIAGNOSTIC_ONLY | Restore exact base file; native timing-enable ordering unchanged. Timer/work only read and store diagnostic state. |
| dpu_hw_interrupts.c IRQ preclear snapshot | DIAGNOSTIC_ONLY | Restore exact base file; hardware clearing untouched. |
| dpu_kms.c PM result capture/log | DIAGNOSTIC_ONLY | Restore exact base file; same original pm_runtime_get_sync call, no added return handling to preserve. |
| dpu_plane.c source-pipe snapshot | DIAGNOSTIC_ONLY | Restore exact base file; no source programming alteration. |
| msm_atomic.c includes/helpers/commit snapshots/FB sampling | DIAGNOSTIC_ONLY | Restore exact base file; no atomic behavior change. |
| msm_fbdev.c FB samples/imageblit wrapper/allocation trace | DIAGNOSTIC_ONLY | Restore base draw callbacks exactly; wrapper called original imageblit, no independent rendering fix. Preserve ordinary existing fbdev warning as remaining issue. |
| msm_mdss.c IRQ snapshot | DIAGNOSTIC_ONLY | Restore exact base file; interrupt traversal unchanged. |
| dsi/tbx_probe04_trace.h | DIAGNOSTIC_ONLY | Remove entire header: read-only GCC/PHY/DMA/provider snapshots, eight kretprobe observers, diagnostic mappings/counters and lifetime cleanup. No provider return/register behavior modification. |
| tbx_probe06.h | DIAGNOSTIC_ONLY | Remove counters and deferred printk wrapper; no real clock/PM behavior. |
| tbx_probe07.h | DIAGNOSTIC_ONLY | Remove sampling data structs/prototypes only. |
| tbx_probe07_video.h | DIAGNOSTIC_ONLY | Remove timer/raw spinlock/records/deferred work/sampler lifecycle. No register writes or original functional scheduling embedded. |
| tbx_probe08.h, tbx_probe09.h | DIAGNOSTIC_ONLY | Remove fine edge sample record definitions/constants/prototypes; all consumers removed. |

## Narrow production scopes

The custom12nm implementation contains fixed board clocks/timings, not a complete generic Qualcomm12nm driver. Its initialization will explicitly accept only lenovo,tbx505x host0; no writes for unrelated boards. Existing DT-compatible and TB-X505X working path unchanged. There is no supported generic DT timing-array parser in this recovered upstream PHY layer; inventing one during freeze would add untested ABI/data flow. Keep proven literals with register/stock provenance documented in board-scoped implementation.

OPP retention is selected only when powered host0 is on lenovo,tbx505x and uses the exact6G callback. Public disable always passes retain=false; power-off/power-on failure cleanup uses that callback. It does not globally pin clocks, skip branch disables or suppress runtime-PM puts. Failure handling is preserved, not redesigned. Residual CCF provider-return limitation/HS timeout remain separate.
