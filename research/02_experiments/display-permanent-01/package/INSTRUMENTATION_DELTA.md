# Counter-execution subtraction

Remove only tbx07_clear_ops++ in dsi_timeout_status and dsi_fifo_status. Retain field at its exact declaration/position, zero-initialization through unchanged devm_kzalloc, and every other source byte. Require full incoming cleanup-07 identity, exact two-line subtraction and git diff --check. Build-time DWARF must retain host size0x238 and all member offsets; binary instruction changes must be confined to counter removal in dsi_host_irq. No field/guard/delay/functional change authorized.
