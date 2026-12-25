# Probe-06: one scanout instrumentation probe

Leading failure domain: **DSI_VIDEO — medium confidence**. Native framebuffer programming, routing, interface start and raw/delivered VSYNC progressed. DSI video starts, but four-lane HS FIFO overflow flags and TIMEOUT_STATUS=1 appear by frame2 and remain at frame8. This identifies the strongest next investigative domain, NOT an exact root cause or authorized behavioral fix. Framebuffer contents remain unverified, so FRAMEBUFFER and downstream panel/link/timing alternatives are not eliminated.

## Identity and execution

- Fresh boot ID: <UUID>. Same manually rebooted boot as baseline; no agent reboot.
- MSM SHA256: 6d151001f3726d4e80ca1d5a291b0a7cc2e5c77bd3104d567b001d258843c853.
- Package archive SHA256: dc6bafb06edb89a5b8f8721eba518bc39ee28c377a0412ec4a62a09d9e2fa3c3.
- Deployment archive SHA256: cc5ff408b257b267b277c443ea92e86f45a74ee3352aecd5c02e68bbe1e66d15.
- Manifest SHA256: 0fedce5301560bb89ccc0022d3a09648379b22fbbb26470138399a73a6cc1e1d; twelve package files, eleven checksums, four payloads. No Image/boot.img; executable tool modes checked.
- Reviewed DTB SHA256: 4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d.
- AArch64; kernel/vermagic 7.1.3-msm89x7 SMP preempt mod_unload aarch64; this_module0x500; KCFI init0x6fbb3035 and241 type-id symbols; MODVERSIONS disabled on both sides; CONFIG_DEBUG_INFO_BTF_MODULES retained, deployment BTF sections absent as previously accepted. Source identity RELATED_SOURCE, not exact live source identity.
- Static audit, build, actual ELF ABI and package gates passed before tablet access. Deployed semantic preflight PASS before loading.
- Ordinary support: drm_exec, drm_gpuvm, gpu-sched, drm_display_helper operations rc0; mdt_loader already loaded (rc0). MSM and UBWC absent after each.
- UBWC exact-path insmod: 2026-10-01T22:49:11+03:00, uptime4946.14->4946.15, rc0.
- Panel exact-path insmod: 2026-10-01T22:49:19+03:00, uptime4953.22->4953.23, rc0.
- ONE MSM exact-path insmod: 2026-10-01T22:50:07+03:00 uptime5002.21 ->22:50:08 uptime5002.30, rc0. MODULE_LOADER ACCEPTED; module-init and native DRM reached. No retry.
- Preserved off-tablet continuous stream828 TBX505X_TRACE lines, including35 new probe=06 scanout lines. Later dmesg764 lines because early records left the ring. Full early state is in kernel-live.log.

## Result questions

| Domain | Result | Evidence and limitation |
|---|---|---|
| A. Framebuffer object/address | YES | FB63, fbcon-owned GEM ffff000003b53c00, 4,096,000bytes; CPU map ffff80008572d000; display IOVA0x2000 equals programmed SSPP SRC0_ADDR0x2000. Format XR24/XRGB8888, linear modifier0, 800x1280, pitch3200/0xc80, offset0. Address/mapping/programming consistency, not proof of fetched nonblack contents. |
| B. SSPP enabled/fetching | INCONCLUSIVE for actual memory fetching | DMA0 enum9/catalog0x24000 (debugfs sspp_8), visible plane38, correct programmed address/stride/rectangles/format. Routed active source is established; no actual fetch completion/content measurement was added. |
| C. LM/CTL routing/flush | YES for captured route/flush | LM0 enum1/base0x44000, CTL0 enum1/base0x1000. LM_OUT0x05000320=800x1280, LM_OP2; CTL_LAYER0x01080000, EXT0. DMA0 field[20:18]=2 matches stage1 (+1 encoding); bit24 is original BORDER_OUT. CTL_TOP transitions old0x1f00 to0x20 (DSI0 interface); submitted FLUSH0x40020840->0 at natural first frame. No forced flush. |
| D. Interface timing engine | YES | Actual DSI0 interface INTF1 enum2/base0x6a800; TIMING_EN0->1, CONFIG0x40000, COUNT_EN3. |
| E. Frame counter | YES | Frame0 before enable ->1 after enable ->2 ->8. Embedded first-to-second VSYNC interval16.763426ms, consistent with ~60Hz; frame1-to8~116.912ms. |
| F. Vblank raw / handler | YES / YES | MDSS parent raw1 child0; top raw0x08000000 then0x08000100, mask0x0c000000, VSYNC27=1, underrun26=0. Natural handler vsync_count1,2,8; pending1->0; original flush wait succeeded. Final /proc/interrupts display child IRQ64 count3436, DSI child IRQ65 count213; immediate snapshot preceded display child registration. |
| G. Continuous DSI video engine | YES for digital activity, NOT certified healthy output | CTRL0x1f3 video enabled with four lanes, STATUS0=8 video busy, CLK_STATUS0x47cf VID_PCLK_ACTIVE14=1, and VIDEO_DONE16 appears in INTR_CTRL0xa221aa00. At frame2/8 FIFO0x55551000, TIMEOUT_STATUS1; see transition below. |
| H. Mode | CORRECT versus reviewed mode | 800/846/858/904 x1280/1300/1302/1316, 71,379kHz nominal/60Hz, adjusted mode identical; actual pixel71.4MHz, byte53.55MHz, PLL VCO1.7136GHz. Four-lane RGB888 burst, flags0xc03. Panel reception/timing not independently proven. |
| I. Fbdev CPU rendering | INCONCLUSIVE | Valid allocated CPU vmap and FB geometry captured. Zero imageblit_before/after trace lines; no sampled glyph content. No FBINFO_VIRTFB fix, synthetic rendering or extra buffer writes. |
| J. LCD | BACKLIGHT ONLY + COLORED POINT | User: same one green pixel in same place, a few millimetres from edge/corner (not2cm); normal image absent; button reportedly cannot turn backlight off. Observation only, not proof of functional scanout or diagnosed button/power defect. |

## Decisive DSI transition

Use embedded event ns, not receive/prefix timestamp, to compare snapshots:

| Boundary | Frame / line | STATUS0 | FIFO_STATUS | INTR_CTRL | TIMEOUT | PHYERR |
|---|---|---|---|---|---|---|
| Before INTF enable | 0/0 | 0 | 0x11111000 | 0xa220aa00 | 0 | 0x88888 |
| After INTF enable | 1/8 | 8 | 0x11111000 | 0xa220aa00 | 0 | 0x88888 |
| Original flush wait succeeds | 1/12 | 8 | 0x11111000 | 0xa220aa00 | 0 | 0x88888 |
| Second natural VSYNC | 2/9 | 8 | 0x55551000 | 0xa221aa00 | 1 | 0x88888 |
| Eighth natural VSYNC | 8/3 | 8 | 0x55551000 | 0xa221aa00 | 1 | 0x88888 |

FIFO difference0x44440000 sets bits18/22/26/30, named DLN0/1/2/3_HS_FIFO_OVERFLOW in the reviewed source dsi.xml. HS_EMPTY bits16/20/24/28 also remain set, consistent with state plus latched flags; this is not an instantaneous occupancy or waveform measurement. VIDEO_MDP overflow0 and underflow3 are not set. INTR_CTRL difference0x10000 is VIDEO_DONE, **not ERROR**; error bit24 is not set. TIMEOUT_STATUS bit0 is raw evidence: this source XML does not define its sub-bit meaning, and no software -110 command failure occurred. Do not label it a specific HS/LP timeout without additional authoritative hardware information.

DSI video busy/VID_PCLK/VIDEO_DONE establish digital video progress, while the new FIFO/timeout observations prevent certifying a healthy transmitted/recovered pixel stream. The exact origin (video packetization/consumption, link/PHY behavior, timing, catalog/register interpretation, or downstream panel) is not established. No PHYERR0x88888 theory is resurrected; it is unchanged through successful command and video-start snapshots.

## Controls and system state

Probe-05 clock workaround retained unchanged; first-command traces show opp_drop_retained, pixel71.4MHz/byte53.55MHz/VCO1.7136GHz, PLL STAT0=0x13 lock1, UPDATE0. Final clock_summary retains these rates/enables; no recurrence of prior RCG-EBUSY path or command DMA timeout. PLL lock was captured at existing command boundaries, not continuously at every video frame.

214 natural transfer entries captured,217 successful packet_result records, zero failures; extra set-max-return-size packets account for more packet results than transfer calls. Seq211 display-on29 00 succeeds, seq212 brightness51 0f ff succeeds, seq213/214 later read52 and associated max-return-size packets succeed. No probe retry is implied by normal driver brightness/read traffic. Panel sequence unchanged.

Native DRM initialized on card1 with renderD128; simpledrm/card0 removed. Final native debugfs state confirms connector36 DSI-1 ->encoder35 ->active/enabled CRTC62 ->plane38 ->FB63, stage1, DMA0, LM0/CTL0; no other active planes. Initial immediate debugfs snapshot preceded asynchronous native initialization and still showed simpledrm. Native IDs/mode/programmed state were nevertheless streamed at the first commit before ring overwrite.

Health stream60 samples completed; same boot ID, temperatures preserved (maximum observed52C), no captured panic/Oops/SSH collapse. One GPU devfreq transition-statistics warning is not assigned causality. Battery readings were unavailable. Final boot-file hashes and /lib/modules inventory unchanged; complete deployed package reverified. Signature taint is expected for unsigned custom modules, not a loader rejection.

## Preservation / absolute stop

All evidence is off-tablet under outputs/native-stage-b-05. Raw continuous stream, complete final dmesg, traces/context, immediate/final DRM and module/sysfs state, health, package identities, ABI receipts, insertion flags/timestamps/RCs, user observation and analysis are retained. Verified tablet-state archive SHA25638fa1bc8c3bfcba1dbd04d9d3897374db0b44982b9fe23a6650ee3fef825bdf1. The final host evidence archive SHA256 is provided by its adjacent .sha256 receipt to avoid a circular self-hash.

The23 most decisive raw trace lines are in DECISIVE_TRACE_LINES_LIVE.txt. They include early FB/GEM/SSPP/LM data that final dmesg no longer contains.

STOP: one native hardware attempt complete. No fix, rebuild, retry, unload/reload, clock manipulation, DT change, extra reboot or rollback after the probe. The tablet remains with custom modules loaded. Probe-04/05 artifacts and accepted source trees are preserved untouched.
