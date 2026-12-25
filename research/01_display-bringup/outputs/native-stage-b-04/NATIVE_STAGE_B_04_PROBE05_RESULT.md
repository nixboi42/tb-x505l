# Probe-05: first behavioral clock experiment

## Verdict

**CLOCK_CAUSAL_CONFIRMED** for the established packet-2 command-DMA failure. Confidence: high.

The single intervention retained the OPP vote during powered TB-X505X host0 command cleanup. The measured 47.6/35.7 MHz, VCO1.1424 GHz excursion disappeared, pixel UPDATE stayed clear, and packet 2 completed with raw DONE and IRQ acknowledgment. The panel then naturally completed all209 initialization commands plus two brightness transfers: 211 consecutive successful DMA transfers, including209 successes after packet2. No failing packet was observed in the available capture.

The visible display is **backlight only**, as reported by the operator after initially reporting unchanged. Native MSM DRM and its framebuffer initialized, but a working visible image is not established. SSH was lost after the primary experiment and panel continuation were already streamed to the host. Later DRM/sysfs snapshots remain unretrieved on the tablet. This evidence limitation does not alter the observed packet2 causal result; it limits conclusions about the later display/network state.

## Exact source intervention

File: `drivers/gpu/drm/msm/dsi/dsi_host.c`.

`msm_dsi_manager_cmd_xfer()` in dsi_manager.c calls prepare, command TX/RX, and restore for each message. The ordinary 6G restore callback dropped the OPP vote with `dev_pm_opp_set_rate(dev,0)`. This sets the OPP table disabled, making the following byte-rate request reconfigure its rate instead of taking the same-enabled-OPP early return. The shared PLL and sibling pixel RCG are consequently retuned during that byte request.

The Probe05 helper `tbx05_link_clk_disable_6g()` at line593 takes `retain_opp`. The per-command restore condition at lines2363–2368 selects true only for powered host0 on `lenovo,tbx505x`, with the exact6G disable callback. Only the zero-rate OPP call is suppressed. The existing escape/pixel/byte-interface/byte disable-unprepare calls and runtime-PM put remain unchanged. The public callback at line614 passes false, so normal host power-off and power-on failure unwind retain ordinary vote cleanup.

All prepare/rate/enable calls remain present. There is no GCC write, UPDATE clearing, rate rounding fix, sleep/retry, timeout change, or packet/IRQ/PHY change. Probe04 instrumentation is retained byte-identically. A bounded process-context packet_result trace records natural continuation. Static review classified all4 incremental hunks; only the single OPP retention experiment changes behavior. Normal power-off cleanup was verified statically, not exercised after this probe.

## Build/package and run identities

- MSM SHA256: `4dcaf1372f4a61b536324534298b1691e9c3a0af03df911f4b07a0ab7bfeeb24`
- Package archive SHA256: `76a71539de15679a5fc42c871e45f02a62841d4939420c5f25e9bac475caeb19`
- `.gnu.linkonce.this_module`: `0x500`
- ELF AArch64; exact vermagic `7.1.3-msm89x7 SMP preempt mod_unload aarch64`
- KCFI init type `0x6fbb3035`, 241 type symbols; MODVERSIONS disabled
- Same live config basis and custom12nm PHY delta; same deployment BTF state
- Source identity remains RELATED_SOURCE
- Fresh boot ID: `<UUID>`
- Fresh Stage B baseline and final semantic preflight: PASS
- UBWC rc0; panel rc0; MSM rc0
- MSM insertion start2026-10-01T20:24:35+03:00, uptime505.67; end same second, uptime505.76
- Continuous kernel stream: 778 TBX505X_TRACE lines
- Detailed first2 capture: 50 records, 0 dropped, 2 IRQ records, all8 hooks attached, zero hook misses

Exactly one clean reboot and one exact-path MSM insertion were performed. No post-probe reboot, unload/reload, retry, behavioral patch, or second build was performed.

## Measured state comparison

| Boundary | Pixel/byte/VCO | Pixel CMD/CFG/M/N/D | Pixel UPDATE | Pixel/byte/escape CBCR | CMD_PCLK_ACTIVE |
|---|---|---|---:|---|---:|
| Packet1 transfer entry | 71.4/53.55MHz/1.7136GHz | `0/100/1/ff/ff` hex | 0 | `1/1/1` hex | 0 |
| Packet1 kick and DONE | unchanged | unchanged | 0 | unchanged | 1 |
| Packet1 OPP vote retained | unchanged | unchanged | 0 | unchanged | 0 |
| Packet2 transfer entry | unchanged | unchanged | 0 | unchanged | 0 |
| Packet2 after byte OPP call | unchanged | unchanged | 0 | unchanged | 0 |
| Packet2 after pixel API call | unchanged | unchanged | 0 | unchanged | 0 |
| Packet2 kick and DONE | unchanged | unchanged | 0 | unchanged | 1 |

Byte RCG CMD/CFG stayed `0x0/0x101`. Pixel source selector1/HID0, byte source selector1/HID1 stayed unchanged. CBCR enable1, off0, FSM0 for pixel/byte/escape throughout. Nested clock counts were2 during each command and returned to1 between commands.

The byte determine-rate function still calculates35.7MHz from the nominal53,534,250Hz request, returning0. OPP vote retention allows the public OPP API to return0 without reprogramming hardware. Pixel determine-rate returns0 with calculated71.4MHz. No pixel/byte provider set-rate, configure, or update_config invocation occurred in the traced first2 windows. Therefore there is no signed update_config failure to suppress; the failing operation was avoided. No `-EBUSY` appeared in the captured log.

PLL VCO stayed CCF-visible1,713,600,000Hz. PLL programming registers remained loop0/loop1/VCOctrl=`0x25/0x5/0x61`; no VCO programming event occurred in the traced interval. STAT0 was usually0x13, momentarily0x3 after packet2 kick; lock bit stayed1. PHYERR stayed0x88888 and lane state stayed0x1f1f.

## DMA, DONE, and IRQ

Packet1: type0x39, payloadff988103, mapped command bytes `04 00 39 c0 ff 98 81 03`. DMA return8, success1. IRQ raw0xa220aa03, DONE1/mask1, post_ack0xa220aa02. Completion wait retained60 jiffies.

Packet2: type0x15, payload0100, mapped command bytes `01 00 15 80`. DMA return4, success1. IRQ raw0xa220aa03, DONE1/mask1, post_ack0xa220aa02. Completion wait retained60 jiffies. DMA formatting is unchanged from the failed Probe04 control.

CMD_PCLK_ACTIVE still clears during inter-command restore, but now reasserts before packet2 kick and stays active through DONE. This is the key difference from Probe04. The retained OPP vote prevents stale pixel-RCG state without changing branch clocks or command-engine control behavior.

## Natural panel continuation and display outcome

All transfer sequences1–211 had success1 and DMA return equal to encoded length. The unchanged panel source has209 initialization write commands. Two additional brightness writes were interleaved/issued naturally (sequence202 and211); excluding those leaves the complete209-command sequence. Sequence208 is sleep-out1100; sequence209 is3600; sequence210 is display-on2900; sequence211 is brightness510fff. Thus207 remaining initialization commands after packet2 plus two brightness writes succeeded. Last observed successful transfer211; first failing packet: none observed.

Kernel log confirms `[drm] Initialized msm ... on minor1`, framebuffer-console handover, and `fb0: msmdrmfb frame buffer device`. The previous early command timeout sequence was eliminated. The operator reported backlight only afterward.

The first later display-related warning in the host stream was `fb0: sys_imageblit: framebuffer is not in virtual address space` at507.127054. GPU devfreq transition-information warnings followed at508.706982,508.853359,509.436657. Their causal relationship to the backlight-only or SSH loss is not established. No second fix or broad new investigation was undertaken.

## Evidence preservation and limitations

Before reboot, the original Probe04 evidence bundle was rehashed and matched `3374baed7f19b23d7c1d2f5af66ecce700cdea36e5f06df4c0945247c1c7e8e3`. Current Probe04 logs and tablet state were separately preserved. Boot files/module tree remained unchanged after the single fresh reboot.

An initial tools checksum verification stopped before module operations because Windows line endings remained in the host-generated TOOLS.sha256. That failed deployment is preserved. A separate v2 directory was reconstructed using every package checksum plus its exact manifest hash and a corrected tools-only archive. Its complete package, modes, tools, ABI, baseline and semantic preflight all passed before loading. No source/module rebuild or additional reboot was involved.

MSM rc0 and immediate snapshot completion are recorded in msm-once.txt. The continuous host log preserved the entire decisive first2 trace and natural continuation through211. SSH then ceased responding; subsequent TCP/ARP checks found <LAN-IP> unreachable and no attached USB network adapter. Read-only SSH/state-archive retrieval attempts failed. The post-MSM immediate snapshot exists on the tablet but has not been copied to the host; the15-second/final snapshots cannot be confirmed complete.

The final evidence bundle includes all available host logs, baseline/preflight, insertion records, package/tools archives, source/design/audit and screen observation. Its adjacent SHA256 file identifies the immutable bundle. It does not claim to contain the unreachable tablet-only snapshots. Additional retrieval requires restored connectivity; no recovery action was attempted.

See trace-most-informative.txt for24 exact raw trace lines and kernel-live.log for the complete stream.
