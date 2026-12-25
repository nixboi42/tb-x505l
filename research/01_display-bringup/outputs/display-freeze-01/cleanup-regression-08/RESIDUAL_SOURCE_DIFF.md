# Complete residual source comparison

Working: cleanup-regression-build-07/source, MSM `7f991c4092d7283920bf48e71b21e74501178d887b06b6a55b2a7963e6e8eb73`. Clean: worktrees/display-clean-src, commit `5df0eb7858c4afbffad0c00b0735eb75c42ea22b`, MSM `03e6215e182195bf99d67ed5c34471b08796f45c1a9423e875bb058d09c8473a`.

All 93,928 source paths (including 100 symlinks) compared. Exactly 11 paths differ: six common files and five working-only, uncompiled headers. COMPLETE_WORKING_TO_CLEAN.diff preserves every differing line; SOURCE_DIFF_INDEX.json preserves exact content hashes. No source edits, compiler invocation, tablet access or hardware action occurred.

## Every common-file difference

Paths below are relative to drivers/gpu/drm/msm. No additional source differences were found outside this directory.

| File / function / variable | Exact difference | Executable / invocation classification | Functional vs support | Control flow | Data layout | Synchronization | Initialization |
|---|---|---|---|---|---|---|---|
| Kconfig / DRM_MSM_DSI_12NM_PHY help | Clean describes board-scoped support instead of generic platform text | Non-executable, DATA_ONLY help | Documentation | None; option/default/dependencies unchanged | None | None | None |
| dsi/dsi_host.c / includes | Working retains clk-provider.h and ktime.h | Non-executable declarations | Residual includes | No resulting new instruction paths | No additional object | None | None |
| dsi/dsi_host.c / msm_dsi_host.tbx07_clear_ops | Working retains u32 field after dma_cmd_ctrl_restore | DATA_ONLY declaration, allocated on startup | Diagnostic state | Does not influence a branch: no reads remain | Host 0x238 vs 0x230; four tail fields shifted +4 | Plain u32; no additional lock/atomic | Zeroed by existing devm_kzalloc |
| dsi/dsi_host.c / dsi_timeout_status | Working increments tbx07_clear_ops after existing timeout-status register write, when status is nonzero | Executable, EXECUTED_LATER conditional error path; inlined into dsi_host_irq | Diagnostic write | Adds load/add/store, no branch-condition change | Writes host offset 0x228 | No new synchronization | Increments zero-initialized field |
| dsi/dsi_host.c / dsi_fifo_status | Working increments same field after existing FIFO-status register write, when status is nonzero | Executable, EXECUTED_LATER conditional error path; inlined into dsi_host_irq | Diagnostic write | Adds load/add/store, no branch-condition change | Same field | No new synchronization | Same |
| dsi/dsi_host.c / tbx05_link_clk_disable_6g vs dsi_link_clk_disable_6g_internal | Helper renamed; unused tbx_drop_ret removed; empty true branch / else becomes if (!retain_opp); comments changed | EXECUTED_ON_STARTUP_PATH and EXECUTED_LATER through callers; helper inlined | Required functional OPP retention, equivalent | Same rate-drop call only on false; same four disables/order | No host-field change | Same clock/PM semantics | None |
| dsi/dsi_host.c / dsi_link_clk_disable_6g | Calls renamed helper with false; comment added | Invoked shutdown/error path | Functional, equivalent | Same vote-removing path | None | Same | None |
| dsi/dsi_host.c / msm_dsi_host_xfer_restore | Same condition, renamed helper with true; explanation added | EXECUTED_ON_STARTUP_PATH for panel commands, then later transfers | Functional, equivalent | Same powered host0/compatible/ops guard; same clock release and runtime put | power_on operand offset changes with struct | Same | None |
| dsi/dsi_host.c / dsi_cmd_dma_tx | Braces removed around unchanged ret=0 timeout / ret=len branches | EXECUTED_ON_STARTUP_PATH, inlined in transfer path | Functional, equivalent | Identical timeout/return logic | None | Same completion wait, 200ms | None |
| dsi/dsi_host.c / msm_dsi_host_power_on | Braces removed around unchanged if (!ret) clock enable | EXECUTED_ON_STARTUP_PATH | Functional, equivalent | Same condition, call and unwind | power_on field offset only | Same PM/regulator/clock calls | None |
| dsi/dsi_host.c / whitespace/comments | Blank lines differ around dsi_write, dsi_cmd_dma_add, dsi_host_irq, msm_dsi_host_xfer_prepare; obsolete reader comment removed in power_off | Non-executable | Formatting | None | None | None | None |
| dsi/phy/dsi_phy.c / includes | Working retains linux/of.h | Non-executable declarations | Residual include | Generic PHY enable machine code matches after relocation masking | No new field | Same | Same |
| dsi/phy/dsi_phy.h | One blank line | Non-executable | Formatting | None | Same msm_dsi_phy layout, including functional vco_hw | Same | Same |
| dsi/phy/dsi_phy_12nm.c / dsi_pll_12nm_init | Clean adds machine-compatible/phy-id guard returning -ENODEV on non-target boards/PHYs; adds of.h | EXECUTED_ON_STARTUP_PATH in clean | Functional board scoping, previously documented (not a newly overlooked change) | New check, passes known TB-X505X host0; same subsequent registrations | Same PLL/PHY objects; different stack allocation | No new lock/barrier | Same on validated target; non-target init rejected |
| dsi/phy/dsi_phy_12nm.c / file comment and dsi_12nm_phy_enable comment | Descriptions expanded, same stock timing values | Non-executable | Documentation | None | None | No write/wait/order change | Same |
| msm_fbdev.c / msm_fbdev_ops | Explicit fillrect/copyarea/imageblit entries vs __FB_DEFAULT_DEFERRED_OPS_DRAW(msm_fbdev) | DATA_ONLY table, callbacks invoked on rendering | Functional, exactly equivalent macro expansion | Same three callbacks | Same initializer sequence | Same deferred-I/O behavior | Same |

## Working-only files: DEAD/UNREFERENCED

These are not merely registered callbacks waiting to run. No active C file includes them, and existing compiled dependency files contain no tbx_probe references. Neither binary has named tbx04–12 probe symbols. Their source-only variables have no storage or synchronization effects in these modules. DEAD_SUPPORT_COMPLETE.md includes all their declarations, fields and bodies for an exhaustive inventory without re-auditing already-subtracted diagnostic groups.

| File | Helpers/state covered | Classification / effects |
|---|---|---|
| tbx_probe06.h | tbx06_event, tbx06_take, tbx06_log_deferred, TBX06_LOG | DEAD/UNREFERENCED; no counter/atomic/logger calls emitted |
| tbx_probe07.h | tbx07_dsi_sample and all fields; msm_dsi_host_tbx07_read, msm_tbx07_video_stop, msm_tbx07_fb_sample declarations/no-op branches; TBX07_LOG | DEAD/UNREFERENCED; no structure instantiated or helper registered |
| tbx_probe07_video.h | tbx09_control, tbx07_video_record; tbx07_video global containing timer/work/owner/src/flags/counters/timestamps/record[128]; tbx07_video_lock; tbx09_fine_locked, tbx07_collect_locked, tbx07_emit_work, tbx07_timer, msm_tbx07_video_stop, tbx07_video_release/init/prepare/start/vsync; all timing/limit macros | DEAD/UNREFERENCED; lock not initialized/acquired, timer/work not set up, buffer not allocated, callbacks not registered |
| tbx_probe08.h | tbx08_edge_sample/all fields; msm_dsi_host_tbx08_edge; TBX08_LOG | DEAD/UNREFERENCED |
| tbx_probe09.h | tbx09_edge_sample/all fields; msm_dsi_host_tbx09_fifo, msm_dsi_host_tbx10_control; TBX09_LOG | DEAD/UNREFERENCED |

## Live shared state

The only extra compiled shared state is tbx07_clear_ops. Reference search finds its declaration and two ++ operations, no read. Its storage exists from host allocation; only nonzero timeout/FIFO status writes it. Existing intr_lock, dev_mutex, cmd_mutex, completions, err_work/err_work_state, PM references and functional vco_hw are identical. No residual extra atomic, timer, timestamp, work item, buffer, lock, static key or static global is emitted.

DWARF offsets (working / clean): counter 0x228 / absent; registered 0x22c /0x228; power_on 0x22d /0x229; enabled 0x22e /0x22a; irq 0x230 /0x22c. Every earlier member offset is unchanged. Host allocation 568 /560 bytes; allocator size-class/cache effects are possible but not demonstrated. No external driver shares the private host layout.

Counter execution is source-reachable, not newly measured: preserved cleanup-07 capture does not establish a timeout/FIFO event. Causality remains unknown. Successful target startup retains the same hardware call ordering, register writes, panel bytes/waits, PHY/PLL programming, PM/OPP behavior and IRQ clearing; allocation/layout differs, while conditional error-path bookkeeping and clean board guard are genuinely non-equivalent source operations.
