# fetch=0 is not memory-fetch status

The Probe-06 trace reads `INTF_PROG_FETCH_START`, offset0x170 in the interface register block. It is a **programmable vertical fetch-start counter**, not an SSPP read-enable, IOMMU activity count, or live FIFO occupancy flag.

Accepted `dpu_hw_intf.c:enable_prog_fetch()` sets INTF_CONFIG bit31 only when programmable prefetch is enabled and then writes that counter. Otherwise it clears bit31. Captured CFG0x40000 has bit31 clear; captured fetch0 is consistent with optional early prefetch disabled.

`dpu_encoder_phys_vid.c:programmable_fetch_get_num_lines()` compares vertical back porch plus VSYNC pulse against the catalog worst-case prefetch requirement. The actual MSM8937 catalog (`dpu_1_14_msm8937.h`) uses**14lines**; current mode has14+2=**16lines** before active video. Hence no additional VFP prefetch is required, no fetch-start value is programmed, and the normal vertical sequence can fetch the frame. This resolves the zero without a behavioral change.

Normal SSPP fetch is configured separately by source address/format/stride and plane routing. Frame counters, VSYNC, CTL flush and no sampled underrun support a functioning pipeline, but do not prove actual memory content or every transaction. `fetch=0` supplies no positive evidence of a stopped source pipe. Keep SSPP_FETCH a low-confidence control hypothesis unless a new read/content/underrun observation contradicts this.
