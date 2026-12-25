# Probe09 exact new hunk audit

All hunks classified TRACE_ONLY. Host functional lines conserved byte-for-byte; sampler replacements affect only diagnostic reads/storage/scheduling/printing. No production driver line or return altered.

- TRACE_ONLY `dsi/dsi_host.c` `@@ -24,6 +24,7 @@`
- TRACE_ONLY `dsi/dsi_host.c` `@@ -228,6 +229,19 @@`
- TRACE_ONLY `tbx_probe07_video.h` `@@ -3,17 +3,23 @@`
- TRACE_ONLY `tbx_probe07_video.h` `@@ -21,7 +27,11 @@`
- TRACE_ONLY `tbx_probe07_video.h` `@@ -35,16 +45,18 @@`
- TRACE_ONLY `tbx_probe07_video.h` `@@ -55,28 +67,33 @@`
- TRACE_ONLY `tbx_probe07_video.h` `@@ -89,31 +106,63 @@`
- TRACE_ONLY `tbx_probe07_video.h` `@@ -121,15 +170,27 @@`
- TRACE_ONLY `tbx_probe07_video.h` `@@ -203,35 +264,47 @@`
- TRACE_ONLY `tbx_probe07_video.h` `@@ -239,11 +312,11 @@`
- TRACE_ONLY `tbx_probe07_video.h` `@@ -262,7 +335,7 @@`
- TRACE_ONLY `tbx_probe07_video.h` `@@ -277,7 +350,7 @@`
- TRACE_ONLY `tbx_probe07_video.h` `@@ -323,7 +396,7 @@`
- TRACE_ONLY `tbx_probe07_video.h` `@@ -370,7 +443,7 @@`
- TRACE_ONLY `tbx_probe09.h` `@@ -0,0 +1,11 @@`

Regex forbidden-operation checks, unchanged functional/control/PHY/clock/DT/panel files, parent patch and unchanged accepted config: PASS. Full three-file delta is probe09-only.patch. Read-order adds FIFO observer only; flags/refcounts/packet-data/IRQ-clearing unchanged. Time perturbation cannot be eliminated; measured fast/mini/expanded costs and overruns must be reported. Independent human-readable review is separate.
