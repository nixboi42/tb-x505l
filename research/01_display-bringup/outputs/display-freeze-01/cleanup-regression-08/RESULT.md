# RESIDUAL_EXECUTED_BEHAVIOR_FOUND

High confidence in the remaining differences; causal relevance UNKNOWN.

Complete comparison: 93,928 paths, 11 differing paths. Only live residual diagnostic state: msm_dsi_host.tbx07_clear_ops and its two conditional timeout/FIFO increments. It has no reader, but remains in IRQ machine code: six extra instructions. Host allocation/layout differs, 0x238 vs0x230. Clean additionally has a known target-board/PHY-id init guard, with changed init codegen/stack; it accepts the validated board/host. Other differences are equivalent syntax/macro expansion, comments/includes/whitespace and five never-compiled headers. No overlooked panel/PHY/PLL/clock/PM/OPP functional change was found on successful target startup.

Final classification is not a causal verdict and is not CODE_LAYOUT_TIMING_DEPENDENCY_SUSPECTED: executable residuals have not been exhausted.

ONE smallest next experiment: **A — REMOVE_ONE_EXECUTED_RESIDUAL_GROUP**. Starting from cleanup-regression-07, remove ONLY the two tbx07_clear_ops++ statements in dsi_timeout_status/dsi_fifo_status. Keep the field, host layout/allocation, includes, dormant files, PLL target guard state and all functional code unchanged. This separates executed bookkeeping from the eight-byte allocation/layout difference. Do not remove the field simultaneously and do not introduce a delay. This is a design only: no patch, build, transfer or hardware test was performed or authorized by this static task.

Evidence: RESIDUAL_SOURCE_DIFF.md; COMPLETE_WORKING_TO_CLEAN.diff; DEAD_SUPPORT_COMPLETE.md; BINARY_DIFF.md; binary-focused inventories/disassembly; FUNCTION_CODEGEN_DIFFS_V2.md; DWARF member dumps; COMPILE_COMMAND_CONTEXT.json; STOCK_DELAY_CROSSCHECK.md. Working and failing modules remain untouched. No tablet access, reboot, load/unload, source modification, instrumentation, build or GPU work occurred. Stop here.
