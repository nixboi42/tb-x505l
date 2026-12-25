# Existing working vs failed clean MSM

Exact hashes validated by the inspector. Full section/symbol inventories and disassembly are in binary-focused/. BINARY_INDEX.json records every function and its relocations; FUNCTION_DIFFERENCES.json records address/size/relocation changes. FUNCTION_CODEGEN_DIFFS_V2.md is the bounded, symbol-size-correct comparison; the earlier unbounded rendering is superseded. Relocation-masked bytes alone are not a semantic proof; source, member offsets and named call targets were cross-checked.

| Metric | Working | Clean |
|---|---:|---:|
| Full unstripped ELF bytes | 27,973,464 | 27,985,136 |
| .text | 537,744 | 537,740 |
| .rodata | 275,612 | 275,596 |
| .data | 35,456 | 35,456 |
| .bss | 216 | 216 |
| .init.text | 508 | 508 |
| this_module | 1,280 | 1,280 |
| Symbols | 11,227 | 11,227 |
| Nonzero-size function symbols | 1,757 | 1,757 |
| Relocations, including debug | 570,425 | 570,433 |
| .rela.text entries | 16,047 | 16,050 |

Most full-file size difference is DWARF/source-path metadata, notably .debug_line_str 36,163 /48,324. All section size differences are enumerated in BINARY_SUMMARY_V2.json. .text alignment is 4 in both. Address/order and relocation differences affect 799 function records; only 14 functions have unequal relocation-masked instruction bytes. No probe functions/global objects were emitted.

## Decisive generated-code differences

| Function/group | Working /clean bytes; instructions | Difference |
|---|---|---|
| dsi_host_irq | 736 /712; 184 /178 | Two inlined counter increments add six instructions total, with local register/branch-label changes; counter operand offset 0x228. Existing MMIO writes/barriers/error bits/interrupt operations unchanged. |
| dsi_pll_12nm_init | 500 /520; 125 /130 | Clean target guard adds of_machine_compatible_match and phy-id check. Stack 0x100 /0xf0; saved x23 in working, changed x21/x22 allocation in clean; distinct branch layout. Both register same clocks on target. |
| msm_dsi_host_init | 2668 /2668; 667 /667 | Allocation immediate 0x238 /0x230 and irq offset 0x230 /0x22c; no new startup delay/call. |
| msm_dsi_host_enable | 72 /72; 18 /18 | enabled store offset 0x22e /0x22a only. |
| msm_dsi_host_power_on | 3008 /3008; 752 /752 | power_on load/store offset 0x22d /0x229; hardware call set/order and code topology unchanged. Displayed adrp labels differ because ET_REL unresolved relocation sites are annotated with nearby text symbols; those labels are not actual calls to dsi_sw_reset. |
| msm_dsi_host_xfer_restore | 496 /496; 124 /124 | power_on offset; OPP helper rename/syntax did not generate a new functional operation. |
| dsi_cmds2buf_tx | 1252 /1252; 313 /313 | power_on/enabled offsets only outside relocated operands; command formatting, DMA kick/completion wait unchanged. |
| Other changed host functions | disable, enable_irq, disable_irq, power_off, register, unregister, dsi_host_transfer | Same sizes; tail-field offsets explain nonrelocated differences. Detailed byte/relocation inventories retained. |

The other 1,743 functions have equal relocation-masked instruction bytes. Selected unchanged bodies: xfer_prepare 568 bytes; dsi_link_clk_disable_6g 140; dsi_link_clk_enable_6g 404; msm_dsi_phy_enable 616 (includes functional VCCA bulk-enable path); dsi_12nm_phy_enable 268; VCO prepare 304; VCO set_rate 1440; dpu_encoder_phys_vid_enable 2956. Interface/video implementations have no source difference. Standard fbdev callbacks are identical; drawing initializer macro expands to the exact same pointers.

## Compiler/synchronization assessment

Saved host/12nm-PHY/video object command flags normalize identically after source/build path removal (COMPILE_COMMAND_CONTEXT.json). Same configuration/toolchain. OPP helper remains inlined; discarding its unused return variable introduced no different public-disable body. Counter error helpers remain inlined into IRQ, not separately registered. No extra calls, barriers, locks or atomics arise from dormant headers. Hardware-path barrier/delay/poll operations match. Field-offset changes do not add instruction count or change startup stack frames. The clear codegen/stack/register-allocation change is the explicit clean board guard, not unexplained optimizer behavior.

There are real residual operations and layout differences, so the prerequisite for declaring ONLY code-layout timing dependence has not been met. Static comparison does not establish which remaining difference caused blanking.

## Inspection provenance

The initial full llvm-readelf debug-relocation text dump was stopped because unbuffered Windows-mounted output was slow; its partial working-relocations.txt is not authoritative. The completed focused inspector parsed all relocations directly, retained function-level relocation records, and buffered both full disassemblies. No module was built or altered.
