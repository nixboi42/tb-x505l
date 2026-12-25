# Native Stage B07 — Probe-08 result

Decision: **MORE_INSTRUMENTATION_REQUIRED**. High confidence in the sampled overflow-before-timeout ordering and much narrower onset bracket; insufficient evidence to select a packetizer, lane-state, rate or FIFO behavioral fix.

## Identity and gates

- Fresh boot: `<UUID>`.
- Probe-08 MSM SHA256: `8ed1e924b6816899facae9e434ba66277801716314ab277776bb7df8f491cf17`.
- Package SHA256: `47cc9c8cf811f68a5649f8d69d5dde1ca3a313304acbaa3f1122a142cb57d1bb`.
- Actual on-tablet AArch64 ELF: `.gnu.linkonce.this_module=0x500`; vermagic `7.1.3-msm89x7 SMP preempt mod_unload aarch64`; KCFI init type `0x6fbb3035`, 241 IDs; MODVERSIONS disabled. Deployment BTF absent, build BTF-module configuration retained. Source correspondence remains RELATED_SOURCE, not exact/proven stock source identity.
- Three-file Probe-08 diagnostic delta audited TRACE_ONLY. Existing VCCA fix, DSI error propagation, Probe-05 workaround and functional packet/clock/PHY/MDP code preserved. No additional hardware writes, waits, behavior fixes or framebuffer writes.
- Previous Probe-07 evidence and current tablet logs preserved before exactly one reboot. Fresh baseline and semantic preflight passed: reviewed DTB `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`, expected modprobe blacklist, custom modules absent, simpledrm/card0 healthy, boot files and module tree unchanged.
- Stock support operations each RC0 (mdt_loader already loaded). Exact-path UBWC/panel/MSM insertions each RC0. Exactly one MSM start/end at `2026-10-02T01:00:54+03:00`, uptime370.30/370.40. Loader accepted and native initialization reached; panel commands1–209 all have successful result records.

## First overflow, frame1

| Measurement | Last clean | First overflow |
|---|---|---|
| Record | 5 | 6 |
| Frame/line brackets | 1 / 15–16 | 1 / 17–17 |
| FIFO read-completion ns | 370751986373 | 370752009239 |
| FIFO | 0x11111000 | 0x44441000 |
| Timeout | 0 | 0 |
| Lane status | 0x1f1f | 0x1f00 |
| MDP address / stride | 0x2000 / 0xc80 | 0x2000 / 0xc80 |
| Timing / flush / pending / underrun | 1 / 0 / 0 / 0 | 1 / 0 / 0 / 0 |

Onset bracket `(370751986373, 370752009239] ns`, width22.866µs. Timestamps are completion timestamps of sequential MMIO reads; register-read and frame-counter skew remain visible in begin/end fields. The last clean record spans lines15–16. Programmed active V starts at16; first overflow observation is early active line17. The exact transition could lie across that boundary: do not assert first-active-line causation or an exactly identified onset line.

Fine positions10,13,15,17; actual gaps3,2,2 lines, not uniformly1–2. Four fine samples, max compact cost6.876µs below8µs guard. Fine sampling stopped immediately on record6; expanded read began after fine_end at370752013510ns, so later PLL/config readback is not simultaneous with the first FIFO read. The fixed buffer contains75 records, one reported timer-forward overrun, no missing record order1–75. Later coarse spacing478.674–525.186µs (median500.446µs); no >750µs coarse gap observed. The overrun counter does not localize a missing stored record and must not be hidden or treated as dropped=0.

HS timeout first observed at frame1 lines294–295, read370755520168ns; preceding clear timeout read370755022275ns at lines254–256. Overflow therefore precedes timeout by at least3.013036ms. Unchanged HS timer0xffff (threshold65535/resolution0/STOP0), LP timer0xffffffff; actual timeout duration units/arming semantics remain unproven. No timer fix is justified.

## Lane and packetizer interpretation

At the fault, clock lane and all data lanes0–3 have STOP=0 and ULPS_ACTIVE_NOT=1; last clean STOP=1 on all five. Earlier clean line10 also had STOP=0, followed by STOP=1 at13/15: STOP transitions alone are not a newly established fault.

Lane0 direction bit=0; HS_REQ_SEL_PHY/FORCE clock request configuration=0 from lane_ctrl. HSTX configuration0x0c on clock and each data lane, PHY system0xc9, PHYERR0x88888 unchanged; its set bits are not the five defined lane0 error bits. None of these proves electrical HS transmission, escape activity or actual individual HS requests. **HS_LANE_STATE_AT_OVERFLOW=UNKNOWN** for every lane.

All four overflow bits18/22/26/30 first appear in the same0x44441000 sampled word. No partial lane overflow mask was observed. **FIRST_OVERFLOW_LANE=UNKNOWN**; same sampled word is not proof of physical simultaneity. EMPTY/FULL bit masks for all four HS lanes read0 at the fault, versus EMPTY=all/FULL=0 when clean. The local model does not establish exclusively live occupancy semantics. Numeric HS FIFO occupancy/depth/HS watermark counter is not exposed in the audited model: **FIFO_LEVEL=UNAVAILABLE**, not “full” or “rising”.

STATUS=0x8 shows video_busy; frame/line counters advance. Packetizer chunk/current packet/byte-consumed/long-packet/null-progress counters were not exposed by audited normal registers. **PACKETIZER_STATE_AT_OVERFLOW=UNKNOWN**: video busy and MDP progression do not prove FIFO consumption or packets on the wire. No guessed test-bus/debug/compression/command-DMA register was substituted.

## Actual programmed video / clock state

Readback: CTRL0x1f3, VIDCFG0=0x9230, VIDCFG1=0, lane_ctrl/swap=0, EOT=1, CLKOUT=0; retained start flags0xc03, four lanes, RGB888/burst with blanking low-power configuration.

ACTIVE_H=0x035a003a (58..858, width800), ACTIVE_V=0x05100010 (16..1296, height1280); TOTAL=0x05230387 (904x1316 after encoded minus-one), HSYNC=0x000c0000, VSYNC_V=0x00020000. HSA/HBP/HFP12/46/46, VSA/VBP/VFP2/14/20 match programmed timing. Ordinary RGB888 packet-size/chunk/null-size independent readback is not exposed; do not present software expected2400-byte line payload as a measured encoded packet or infer packet contents from configuration alone.

Pixel CMD/CFG=0/0x100; byte CMD/CFG=0/0x101; UPDATE clear. Retained CCF-visible pixel71.4MHz, byte53.55MHz, escape19.2MHz, VCO1.7136GHz; these and divider readback are not physical frequency measurements. Expanded edge PLL_STAT=3, lock asserted; PLL loop0/1=0x25/5, VCO_CTRL0x61, PLL_CTRL0x45, pixel_div5, SSC0x67. No sampled clock/PLL regression establishes a rate fix.

## MDP and framebuffer controls

**MDP_AT_OVERFLOW=HEALTHY (bounded sampled control)**: address0x2000, stride3200, source format0x236ff and size0x05000320, interface timing1, CTL top0x20, flush0, pending0, raw IRQ0, underruns0. The actual DPU driver/catalog operates this MDP5-family hardware; no unrelated register map used. This does not prove that all source pixels reached the panel.

Retained early nine-window samples576bytes each were zero, including post-first-commit. Later active-FB guard found no active plane and stopped without sampling. A separate strict read-only supplement identified sole fbcon FB63, XR24/800x1280/pitch3200, and read64 distributed64-byte cachelines (4096bytes; top/center/bottom included) via O_RDONLY/pread, with inventory stable before/after. All sampled bytes0, non-black RGB pixels0, sample RGB0x000000; SHA256 `ad7facb2586fc6e966c004d7d1d16b024f5805ff7cb47c7a85dabd8b48892ca7`.

Late CRTC inactive, native fbdev blank=4. Therefore **FRAMEBUFFER_CONTENT=SAMPLED_BLACK_ONLY** for the retained allocation; current active UI, whole-frame blackness and green-line correspondence remain inconclusive. No known UI region or screen coordinates beyond “on top” established; no buffer writes, forced rendering or unblanking performed.

## Visible result and decision

User saw a line of green pixels at the top before pressing the button, then observed backlight control. See SCREEN_OBSERVATION.md for exact statements. The subsequent inactive display state is compatible with blanking after that press, but no exact event timestamp/exclusive attribution is available. The functional behavior was unchanged: this observation alone is not a fix verdict and instrumentation-induced timing differences are not ruled out.

Select **MORE_INSTRUMENTATION_REQUIRED**. The earliest observed abnormal video condition remains FIFO overflow, now bracketed close to active start, followed much later by timeout. There is no measured packetizer consumption, electrical lane activity or numeric occupancy to distinguish the competing causes. Consequently no packetizer/lane/rate/FIFO behavioral fix is justified by these data. This report proposes no new hardware operation.

## Preservation and stop

Continuous log5,005 trace lines; Probe-08 complete158 lines, all retained in final dmesg. Final ring retains611 total trace lines and wrapped early panel evidence; continuous off-tablet log is authoritative for those. Full raw, surrounding context,23 decisive lines, parsed metrics, module/DRM/sysfs snapshots, all operation receipts, source/build/ABI/hunk audits, provenance, package and scripts are preserved locally.

Tablet archive SHA256 `34749ffae0e476ed0bd83a5a821a810a415c5f92a5c54a2539b70943b1fdaf5d`. Final evidence archive is `../native-stage-b-07-evidence.tar.gz`; exact hash is in its `.sha256` sidecar and FINAL_ARCHIVE_VERIFICATION.json (not self-embedded in this report). Embedded inventory and every archived member are reread/verified. Prior artifacts and source identities are independently rechecked by the finalizer.

After the sole MSM attempt: no behavior patch, rebuild, retry, module unload/reload, clock manipulation, DT change or second reboot. Modules remain loaded. Only bounded read-only collection and offline analysis followed. **STOP.**
