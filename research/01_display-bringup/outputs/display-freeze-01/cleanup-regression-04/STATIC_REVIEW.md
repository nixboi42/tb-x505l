# B1-only subtraction static gate: PASS

The full working source was checked against the independently frozen Probe-12 source plus preserved post-PHY and SET_A subtractions: 93,829 regular files and 100 symlinks verified. Incoming source is the canonical successful subtract03 tree. No earlier artifacts were modified.

The new tree differs only in `drivers/gpu/drm/msm/dsi/dsi_host.c`: nine ordinary direct logging statements and their logging-only guards, 64 deletions. Reconstructing the new host by deleting exactly the nine recorded blocks from the incoming host produces byte-identical output. The patch applies cleanly to the incoming source; git diff --check passes.

Removed evaluation: nine pr_info sites, eight explicit ktime_get_ns arguments, twelve direct DSI register-read callsites, logging-only bounded payload formatting, three clock-rate queries plus parent lookup, and three enable-state queries. No new calls were introduced. See B1_B2_AUDIT.md for frequencies and shared-state exceptions.

Ordered functional call sequences match: register writes, DMA barriers, waits/completions, delays, runtime-PM, OPP/rate/enable/disable and command/DMA submission. Return paths, command data, timeout, IRQ acknowledge/mask and functional locking are unchanged. Stock timing correction, Probe-05 OPP behavior and shutdown vote removal remain identical to the working baseline.

All tbx04 callsites remain in the same relative functional boundaries. Provider header hash remains `323cf9a7e83057a298d8e8630fc479f1e1a101c81ca2b16201c903ec21cab42f`. Eight kprobes, records, first-two windows, MMIO mappings/readbacks, DMA context, sparse PHY/VCCA/PLL/power observations and all shared fields/counters remain unchanged. Host layout is unchanged. No replacement B1/SET_A measurement was added.

Configuration remains `64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803`. No build, source or configuration change other than the approved subtraction is authorized. Runtime timing changes from removal are the experiment's independent variable, not asserted behavior neutrality.

Source after host hash: `32c132702eb2a910df0c42e5ba89441956368b16d5d6a562c788dd1083cc6b8a`.
