# Probe-10 HS-window result

NEXT_DECISION: MORE_INSTRUMENTATION_REQUIRED. No byte/lane-rate fix justified by this evidence. High confidence in sampled second-active-line FIFO overflow before timeout and stable compact controls; actual drain window/completion remain unknown. No behavioral fix implemented.

## Build, identity, baseline and one attempt

MSM SHA256 af9ab17a5b926031b51de637747c9b7b559c729cfda0fb28b0cb747bbe4832a7.
Package SHA256 ef70a99f5abe49d2a550f2885d713ed891a3156005cfbe513e33f37e14c9fe25.
Deployment SHA256 6d9584d518387b93fab4b138acb0efb2352e78ef03489caec6d9b299d5bc2516.
Fresh boot <UUID>.

AArch64,7.1.3-msm89x7 vermagic,KCFI module-init6fbb3035/241type IDs,this_module0x500,MODVERSIONS disabled; actual deployed ABI/live-config checks passed before transfer preflight and immediately before insertion. Accepted BTF layout config retained; deployed module BTF absent. Exact source relation remains RELATED_SOURCE.

All15 new diff hunks TRACE_ONLY; accepted VCCA/error handling/Probe05 workaround and functional source unchanged. No packet/PHY/timing/rate/IRQ/FB/timeout/refcount change. Primary agent audited exact diff twice; no claim of independent-agent review. Self-contained shallow clone of exactHEAD resolved old alternate-object nesting/missing-history problems without modifying accepted parent trees. Module-only build passed without warnings/errors; no Image/boot.img in package.

Prior Probe09 evidence checksum verified, all84 current state files additionally preserved before reboot, full current dmesg streamed locally. Sole reboot requested2026-10-04T18:30:58+03:00. IP changed27->28 (user supplied); ECDSA fingerprint matched prior trust, strict host checking retained. Fresh baseline PASS: reviewedDTB4eeb...,exact modprobe blacklist,customMSM/UBWC/panel absent,simpledrm/card0 healthy,bootfiles andmodule tree baseline unchanged. SSH stability passed; wholepackage/path/mode/hash/actualABI/semanticpreflight passed. No extlinux/kernel/initramfs/DTB/module-tree modifications.

Continuous off-tablet log marker confirmed before support/custom loads. Ordinary dependencies loaded one-by-one withMSM/UBWC absence checked. UBWC RC0,panel RC0,MSM RC0. One exact-path MSM start and end at2026-10-04T18:39:57+03:00,uptime529.82->529.90. No modprobeMSM/retry/unload/reload.

## Physical line model and conditional capacity

Actual post-probe CCF nominal pixel71.4MHz,byte53.55MHz/lane,four lanes428.4Mbps/lane. INTF programmed hsync0x388000c (period904,pulse12), HCTL0x359003a (start58,end857 inclusive). DSI activeH0x35a003a (58..858 end convention), total904. These are geometry/configuration, not live horizontal/serializer counters.

| Interval, chronological sync origin | Clocks | Duration_us | Aggregate byte slots | Cumulative slots |
|---|---:|---:|---:|---:|
| HSA |12|0.168067227|36|36|
| HBP |46|0.644257703|138|174|
| ACTIVE |800|11.204481793|2400|2574|
| HFP |46|0.644257703|138|2712|
| Full line |904|12.661064426|2712|2712|

RGB payload2400bytes; minimum one longpacket2406wirebytes (4byteheader INCLUDINGECC+2CRC),602max-lane bytecycles/2408slot-equivalent (not asserted padding). Ideal2406 needs2 extra pixelclocks/28.011ns;2408slots need2.666667/37.348ns beyond active. Optional one EoTp2412slots needs4clocks/56.022ns. Unknown additional sync/null/PHY overhead remains excluded from lower bounds.

Conditional active-only requirement429.828Mbps/lane for2408slots, available428.4, margin-0.332226%; ideal2406requirement429.471,margin-0.249377%. Active+HFP2408model406.456738,margin+5.398671%;wholeline380.378761,margin+12.624585%, before unknown overhead. Actual window not established; rate sufficiency UNKNOWN, not a negative conditional margin promoted to root cause. Shared VCO pixel/byte ratio retained unchanged.

HS_WINDOW_MODEL=UNKNOWN. Source proves commanded burst/RGB888, geometry, EOT policy and clear HSA/HBP/HFP stop bits; it does not prove where active-line serialization launches or finishes. Related Qualcomm definitions confirm independent HS/LP blanking policy, not the exact device schedule. See probe10-analysis/HS_WINDOW_MODEL.md for PROVEN_FROM_SOURCE/INFERRED/UNKNOWN distinctions and primary links. HS_WINDOW_DIRECTLY_UNOBSERVABLE using established definitions. Unknown debug/test registers were excluded.

## Horizontal observations and FIFO event

Four eligible fine records: frame 1, lines 15, 16, 17, 17. Line 15: FIFO11111000/lane1f1f; line 16: FIFO11111000/lane1f00; early line 17: FIFO1000/lane1f00; later line 17: FIFO44441000/lane1f00. Lane STOP drops no later than the line-16 sample, before overflow; this still does not prove HS-active or byte progress. HS_EMPTY flags disappear before overflow. Both empty/full flags clear is nonnumeric status, not completion evidence.

LAST_CLEAN FIFO read bracket[530258661359,530258661775]ns,frame1line17..17,FIFO0x1000,clear_ops0.
FIRST_OVERFLOW read bracket[530258667295,530258667712]ns,frame1line17..17,FIFO0x44441000,clear_ops0.
Read-completion difference5.937us; conservative physical event interval(530258661359,530258667712]ns,width6.353us. Allfour overflow flags firstvisible in one sampledword; electrical simultaneity/firstlane order unknown. Vertically this is sampled second active line (active start16), not an exact horizontal phase.

FIRST_OVERFLOW_HORIZONTAL_PHASE=UNKNOWN. Nominal constant-period fitting yields a line-15-origin uncertainty of 5.683064 us. At the first-fault READ, the modelled pixel range ~434.969..870.513 crosses ACTIVE/HFP. The EVENT could precede that read: its conservative modelled phase ~156..12192.064 ns spans HSA/HBP/ACTIVE/HFP. Counter update phase, SSC and DSI/INTF alignment remain unverified assumptions. No direct horizontal readback or false exact-phase label. Detailed per-observation conditional bounds are in HS_WINDOW_METRICS.json.

No line-18 fine record: after the one compact expansion, the next eligibility check was past line 18 (stop_reason=2). Thus active-end, early-HFP and later blanking cannot all be resolved. No busy wait, sleep, catch-up loop or second experiment was used to compensate.

PACKET_COMPLETION=UNKNOWN; HS_AFTER_ACTIVE=UNKNOWN; RATE_SUFFICIENCY=UNKNOWN. Video-busy status8 and CTRL1f3 show the engine commanded/active, not ordinary line-packet completion or electrical HS activity. Neither FIFO_EMPTY nor STOP proves that a complete 2406-byte packet drained. Cannot directly prove or disprove blanking borrowing or failure to finish before the next line.

## Costs and controls

Fast cost min/median/max: 2.499/2.552/2.760 us. Maximum is 17.80% above Probe-09's 2.343 us, below the 4 us budget, and 59.86% below Probe-08's 6.876 us. The separate compact first-fault expansion costs 5.728 us at [530258668858,530258674586] ns, frame 1 lines 17..18; validity7 confirms status/PHY/GCC acquired. Maximum pre-expansion prefix: 3.177 us; gate: 1.458 us. Fine cost excludes whole callback/lock acquisition. 75 buffer records and two dropped/overrun records retained; the nominal 9 us timer does not guarantee uniform samples.

MDP_CONTROL=HEALTHY during the compact expansion: status8, PLLSTAT3 (lock bit1), pixelCMD0/byteCMD0 (UPDATE clear), timing1, INTF_CFG40000, CTL top20/flush0, source IOVA2000/stridec80, underruns0/pending0. This is later than the edge, with its own bracket, not simultaneous with the FIFO event. Initial/coarse video CFG9230, noncontinuous lane control0, EOT1 and PHY error88888 unchanged. The post-probe CCF clock/regulator summary is not mislabelled instantaneous on-wire rates.

HS timeout last clean: 530261695374 ns; first seen: 530262196755 ns. It begins at least 3027.662 us after overflow detection. FIFO_OVERFLOW_FIRST retained. All 209 unique initialization commands succeeded; no reopening of command transport.

Screen: user reported "single pixel near corner, lost backlgiht control". No color, exact corner or button chronology invented. No additional screen/button test requested. Framebuffer remained secondary; no additional sampling effort, framebuffer write or test pattern.

## Preservation and stop

Tablet archive SHA256: 0ab903f2a486b44582a31d5c99312746137bd756cab423731055b22002e3ac74, independently verified off-tablet. Continuous kernel stream closed; bounded health stream closed naturally. 1029 total TBX505X_TRACE lines, 161 Probe-10 lines. Raw logs, dmesg, modules, DRM, sysfs, package ABI, timestamps/RCs, context, phase bounds, costs, screen and analysis preserved. Legacy parser limitations are documented in ANALYSIS_LIMITATIONS.md; the final compact-control verdict comes from HS_WINDOW_METRICS and manual raw review.

Final bundle ../native-stage-b-09-evidence.tar.gz and .sha256 are created by the reviewed one-shot finalizer. Full hash in FINAL_ARCHIVE_VERIFICATION.json; all members rehashed and earlier artifact identities rechecked. This report is embedded without a circular self-hash. Decisive raw traces in RESULT_DECISIVE_TRACE_LINES.txt.

STOP after this one hardware probe. No behavioral patch, rebuild, retry, unload/reload, clock manipulation, DT change, rollback or second reboot. No rate fix justified until the actual drain window or equivalent direct capacity evidence is available.
