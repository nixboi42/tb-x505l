# MDP5-family scanout through the actual DPU implementation

Hardware revision1.14 matches reviewed msm8937-mdp5 compatible and dpu_msm8937_cfg. The legacy MDP5 driver is not the runtime path. This report intentionally retains the requested filename while identifying the actual callbacks/register layout.

## First commit requirements

Plane update should map/pin the BO into display VM and program an assigned SSPP's address/stride/format/source/destination. CRTC composition routes it into selected LM/CTL. dpu_encoder_phys_vid configures INTF timing/panel format and pending flush. MSM's flush calls dpu_crtc_commit_kickoff; encoder flush is followed by handle_post_kickoff enabling INTF timing. Frame/line counters and top0 VSYNC27 should then progress for DSI0.

Every item after allocation/registration is currently **unmeasured**. Register programming intent alone does not prove DDR fetch or transmission.

## Catalog-specific compact set

Resource MDP base=`0x01a01000`. Select blocks from **live atomic/resource assignment**, log their IDs and resolved catalog bases. Do not assume CTL0/LM0/RGB0 solely because this is the first connector. Source: catalog/dpu_1_14_msm8937.h; dpu_hw_sspp.c, dpu_hw_lm.c, dpu_hw_ctl.c, dpu_hw_intf.c, dpu_hw_interrupts.c and dpu_hwio.h.

| Block | Catalog base relative to MDP | Minimal reads relative to selected block |
|---|---|---|
| SSPP VIG0/RGB0/RGB1/DMA0 | 0x4000 /0x14000 /0x16000 /0x24000 | SRC_SIZE0x00, SRC_XY0x08, OUT_SIZE0x0c, OUT_XY0x10, SRC0_ADDR0x14, YSTRIDE0x24, FORMAT0x30, UNPACK0x34, OP_MODE0x38; optional existing fetch/error values |
| LM0/LM1 | 0x44000 /0x45000 | OP_MODE0, OUT_SIZE4, chosen-stage blend/alpha registers from selected sblk; CTL_LAYER establishes routing |
| CTL0/1/2 | 0x1000 /0x1200 /0x1400 | selected LM's LAYER (`4*(lm-LM0)`), TOP0x14, FLUSH0x18, existing kickoff's START value; optional LAYER_EXT0x40+4*LM index |
| INTF1, DSI0 | 0x6a800 | TIMING_ENGINE_EN0, CONFIG4, HSYNC_CTL8, VSYNC_PERIOD_F0c, PULSE_WIDTH_F014, DISPLAY_V_START1c/END24, DISPLAY_HCTL3c, POLARITY50, PANEL_FORMAT90, COUNT_ENa8, FRAME_COUNTac, LINE_COUNTb0, PROG_FETCH_START170 |
| Display top0 IRQ | 0 | INTR_EN0x10, INTR_STATUS0x14; bits27 VSYNC and26 underrun |

SSPP listed offsets are the source sub-block offsets used in dpu_hw_sspp; resolve any sblk base through the active object rather than blind absolute MMIO. RGB/VIG/DMA selection is missing, not inferred. MSM8937 catalog has no modern CTL_ACTIVE_CFG capability: do **not** read/program newer CTL_INTF_ACTIVE/FETCH_PIPE_ACTIVE registers absent from its0x64 control block.

INTF1 absolute base from the selected catalog is0x01a6b800. INTF2 is0x6b000 relative and belongs to DSI1, not this panel. dpu_hw_intf_get_status uses TIMING_ENGINE_EN for core major1; the >=5 INTF_STATUS interpretation does not apply. COUNT_EN is normally programmed3 in setup; instrumentation must read it, never turn it on. Two counters from existing natural events establish progression without sleeps.

CTL_FLUSH can self-clear; record submitted software flush mask and immediate/follow-up readback. A late0 does not prove whether the requested mask was correct. START may be a trigger rather than a persistent running-status register: record existing write intent without adding a write, and use frame/count evidence for activity.

Also log DPU runtime-PM return/status and core/iface/bus/vsync clock rates from normal commit paths, plus IOMMU fault records. A valid fetch configuration/address and advancing frame count do not independently prove nonblack framebuffer content or panel reception. Keep a bounded CPU/GEM content sample as the other half of that comparison.

No whole-block dump, devmem access, forced PM resume, register write, CTL reset, test pattern or driver-selection change is part of this design.
