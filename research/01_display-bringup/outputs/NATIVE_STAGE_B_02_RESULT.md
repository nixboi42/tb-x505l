# Native Stage B 02 — display-probe-03

## Verdict

**MODULE_LOADER=ACCEPTED. MSM initialization was reached. Primary classification: CLOCK, medium confidence.** The module-header ABI problem is resolved for this hardware attempt. Native DRM registered and replaced simpledrm, but panel initialization stalled on the second command. Pixel-clock RCG update warnings occurred between the successful first DMA transaction and the stalled second one. This strongly localizes the failure to clock/update or subsequent DMA/PHY state; it does not prove that the clock warning alone caused the stall.

Exactly one clean reboot and one exact-path MSM insertion occurred. No module unload, second insertion, rollback, subsequent reboot, source patch/build, DT edit, clock manipulation, depmod, or module-tree change was performed. Automatic kernel/userspace modeset and backlight work after insertion is recorded, not a second agent experiment.

## Identity and preparation

- Fresh boot ID: `<UUID>`; previous boot: `<UUID>`.
- Kernel: `7.1.3-msm89x7`, AArch64. Reviewed DTB: `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`.
- Deployed MSM: `003a271d8d827b4b33027281b5805e509250a53099531bdba9b88e73baee59e7`. Actual deployed ELF parsing, twice at the final gate: `.gnu.linkonce.this_module=0x500`, expected vermagic, KCFI init type `0x6fbb3035`, 241 KCFI type symbols, no `__versions`. Live config identity and disabled MODVERSIONS verified on-tablet.
- Source relationship remains **RELATED_SOURCE**, not exact/proven identity with the live stock kernel.
- Immutable original probe-03 archive: `293f586eaa6c4f2736628e048884c79b2b7dc3bfa33720f1674ec03993159351`; all eight checksummed files and the nine-file path set verified locally and on-tablet. No Image, boot.img, old/rejected MSM, or symlink payload.
- Separate self-contained deployment overlay: `f90593550f72a08ec43df8ce1086d48dfa11eaeacbf45d5d4825d3a8fe0e769e`. Original package is unchanged under `package/`; independent `TOOLS.sha256` covers nine session tools. Tablet root: `/root/tbx505x-display-probe-03-native-02`.
- Windows-mounted WSL staging produced broad file modes; the first deployment permission verifier stopped before preflight/module changes. Modes in the new directory were normalized to package 0644/tools 0755, then the unmodified hash/ABI/path checks and semantic preflight passed. Both failed and final validation outputs are preserved. No failed preflight was bypassed.
- All 209 first-probe tablet evidence files matched the preserved local first-probe bundle. Its actual SHA256 is `338f88ca23b1b1fa3008a18b1a18fc63973644bfcb0b92593db30aa1a0c9e262`; earlier prose had omitted `b1a18`. Old archives/results were not altered. Current pre-reboot dmesg/journal were also captured off-tablet.
- `FRESH_STAGE_B_BASELINE_PASS`: exact one kmod blacklist token, no kernel blacklist token, MSM/UBWC/panel absent, simpledrm/card0 active, enabled reviewed live display nodes, no stock MDSS/-22 probe. Extlinux/kernel/initramfs/DTB hashes unchanged. Full 780-file module-tree manifest SHA256 `b1ae9d9a9e3aca2cbe627e8e9fac5a3432c81da1a0d490696e8561f6669acdab` matched before and after the probe.
- `PROBE_03_SEMANTIC_PREFLIGHT_PASS`. Continuous host journal stream received the unique boundary before any module load and remained active throughout insertion and evidence capture.

## Insertions

| Operation | Start/end (+03:00, 2026-09-30) | RC |
| --- | --- | ---: |
| drm_exec stock support | 21:17:00 / 21:17:00 | 0 |
| drm_gpuvm stock support | 21:17:00 / 21:17:00 | 0 |
| gpu-sched stock support | 21:17:00 / 21:17:00 | 0 |
| mdt_loader | Already loaded; no insertion | — |
| drm_display_helper stock support | 21:17:00 / 21:17:00 | 0 |
| Exact-path custom UBWC | 21:17:25 / 21:17:25 | 0 |
| Exact-path custom panel | 21:17:43 / 21:17:43 | 0 |
| **One exact-path repaired MSM** | **21:18:50 / 21:18:50** | **0** |

The precise MSM uptime boundaries were 787.62 and 787.71 seconds. MSM and UBWC were absent after every ordinary support operation. Custom companion hashes matched and MSM remained absent until its sole insertion. The final gate found custom UBWC/panel loaded and simpledrm/card0 healthy. The successful loader result preceded asynchronous panel preparation, which subsequently failed.

**Physical screen observation: UNREPORTED.** No appearance was inferred from kernel evidence; see `SCREEN_OBSERVATION.md`.

## Required classifications

| Field | Classification | Evidence/limit |
| --- | --- | --- |
| MODULE_LOADER | ACCEPTED | RC0, MSM present, PHY/DSI traces, native DRM registration; module-init reached |
| VCCA | SUCCESS | regulator acquisition necessarily completed; enable RC0, enabled=1, voltage=1,140,000 µV; l3 consumer in summary |
| RUNTIME_PM | SUCCESS | host power_pm=0 and xfer_pm=0 for traced packets 1–3; not a claim of uninstrumented PM return values |
| CLOCKS | FAILURE | hardware RCG update acknowledgment failed despite public rate/enable RC0; 28 pclk0 update warnings |
| RCG_EBUSY | PRESENT | Source-inferred: exact warning branch returns -EBUSY; numeric -16 was **not** exposed in live DSI traces |
| DMA_KICK | REACHED | pre/post-kick records for packets 1–3, trigger write and changed first-packet status |
| CMD_DMA_DONE_RAW | SEEN | packet1 raw 0xa220aa03, bit0 set; **packet2 NOT_SEEN** at post-kick/timeout |
| IRQ_HANDLER | SAW_DONE | packet1 handler dma_done=1, dma_mask=1; no packet2 handler/DONE observed; no evidence of missed asserted DONE |
| PLL | LOCKED | enable poll RC0, STAT0=0x3, VCO=1,713,600,000 Hz; not an at-timeout PLL measurement |
| NATIVE_DRM | PARTIAL | MSM registered, card1/renderD128, connected/enabled 800x1280 DSI connector and active CRTC, but panel -110 and DPU vblank/commit timeouts |
| SIMPLEDRM | REPLACED | card0 disappeared; fb0 became msmdrmfb; card1 bound to native MSM |

## Causal evidence and limits

VCCA was acquired and enabled successfully; debugfs has enabled l3 at 1140 mV and its `1a94400.phy-vcca` consumer. The summary also displays a 1150 mV minimum constraint, so software success is not an external electrical-voltage measurement. No regulator change was attempted. PHY analog-on reported STAT0=0, CTRL0=1, SYSCTRL=9 before the subsequent successful PLL lock.

Power and first three traced transfer PM calls returned 0. Power/transfer clock setup returned 0, with escape/byte/pixel enabled. Requested pixel/byte rates were 71,379,000/53,534,250 Hz; clock APIs reported 71,400,000/53,550,000 Hz, and pixel parent 71,400,000. These are software-reported rates, not measured waveforms. Clock debugfs likewise reports both link clocks enabled at those rounded rates.

Packet1 was DCS long write `type=0x39`, TX length4, DMA length8, flags0x2, bytes `ff 98 81 03`. It advanced status0 0→3, interrupt 0xa220aa02→0xa220aa03, FIFO 0x11111000→0x11110000; the IRQ handler observed and completed CMD_DMA_DONE. The sequence proceeded to packet2, establishing packet1 as the last successful initialization packet.

Before packet2's kick, live warnings reported `pclk0_clk_src: rcg didn't update its configuration` twice. The local related-source `update_config()` warning branch returns -EBUSY after an update poll fails. Clock-core `clk_change_rate()` is void and does not propagate provider set_rate return values, explaining how the DSI public API can still log ret0. This explanation is source-correlated, not proof of exact stock source identity, and no numeric -16 appears in the live trace.

Packet2, first failed initialization command, was DCS short write with parameter `type=0x15`, TX length2, DMA length4, flags0x2, bytes `01 00`. Kick was reached, but status0 remained0 and interrupt remained0xa220aa02 through timeout; mask bit1 stayed set and DONE bit0 stayed clear. DMA base0x1000, trigger1, FIFO0x11111000, ACK0, hardware timeout status0, PHY error snapshot0x88888. The software wait expired with -ETIMEDOUT/-110. No packet2 raw DONE/IRQ was observed. The PHY-error value is preserved without inventing a lane-fault interpretation.

The panel aborted initialization with -110. Later automatic backlight transactions (seq3–15, `51 ...`) also timed out; these are not later successful panel init commands and not agent reload/retry experiments. Only packet1 produced an IRQ trace. All 209/209 reviewed panel commands already match stock; the observed bytes do **not** establish a new Software Reset theory, especially after the vendor-page-selection command. There was no source/sequence change.

The DMA engine worked for packet1 and did not generate observable completion for packet2. A generally broken IRQ handler is disfavored by the first transaction's successful interrupt and the absence of raw DONE on the failed transaction. VCCA acquisition/enable failure and initial PLL lock failure are disfavored. The leading domain is **CLOCK (medium confidence)** because the RCG update failure immediately precedes the transition to stalled DMA; DMA-engine/PHY-state sequencing remains an unresolved alternative. Native DRM registration is successful but not proof of working display output.

## Evidence

- Raw continuous stream: `kernel-continuous.log`, SHA256 `a6b8bbb8063833de9ef736d918847724e01cd5f17d333003514cc761f5426352`, containing **69 TBX505X_TRACE lines** and 28 RCG update warnings. The stream retains early traces lost from later dmesg rings under warning traffic. Journal receive timestamps can lag the in-driver `ns` timestamps; use packet ordinal and `ns` for close ordering.
- Original tablet state archive: `tablet-state.tar.gz`, SHA256 `16724693d85296e66ccc8d04dbea59e3d50803de4ea3e761c775637b58e1d290`, verified against tablet output. Expanded snapshots include immediate modules/dmesg, +3s and stable dmesg/journal, DRM nodes/connectors/atomic state/clients, sysfs, IRQ counters, clock/regulator summaries, hashes, and insertion records.
- `trace-all.txt`, `trace-context.txt`, `kernel-focus.txt`, `analysis-stats.json`, and `trace-most-informative.txt` preserve every trace and surrounding context/required topics. Source interpretation excerpts are in `source-semantics-excerpts.txt`.
- Package identity/provenance, both deployment validation attempts, fresh baseline, prior preservation capture, host logger confirmation/end, and all session tools are included.
- Final bundle: sibling `native-stage-b-02-evidence.tar.gz`; exact SHA256 in sibling `native-stage-b-02-evidence.sha256` (outside the archive to avoid a circular self-hash).

## Stop state

Evidence is off-tablet. MSM, custom UBWC, and custom panel remain loaded in the fresh boot; no recovery action has been taken. The log follower alone was closed after preservation. **STOP after this verdict.**

## Most informative trace lines (18)

```text
[  787.815377] goon kernel: msm_dsi_phy 1a94400.phy: TBX505X_TRACE: phy0 stage=vcca_enable ret=0 enabled=1 voltage_uv=1140000
[  787.816322] goon kernel: msm_dsi_phy 1a94400.phy: TBX505X_TRACE: phy0 stage=analog_on stat0=0x0 ctrl0=0x1 sysctrl=0x9
[  787.817456] goon kernel: TBX505X_TRACE: dsi0 stage=power_pm ret=0 ns=787809999021
[  787.817599] goon kernel: TBX505X_TRACE: dsi0 stage=power_rate ret=0 req_pixel=71379000 got_pixel=71400000 req_byte=53534250 got_byte=53550000 ns=787810523401
[  787.817712] goon kernel: msm_dsi_phy 1a94400.phy: TBX505X_TRACE: phy0 stage=pll_lock ret=0 stat0=0x3 vco=1713600000
[  787.818678] goon kernel: TBX505X_TRACE: dsi0 stage=power_enable ret=0 ns=787810909707
[  787.832436] goon kernel: TBX505X_TRACE: dsi0 seq=1 stage=xfer type=0x39 tx_len=4 flags=0x2 bytes=ff 98 81 03 ns=787826170281
[  787.833100] goon kernel: TBX505X_TRACE: dsi0 seq=1 stage=post_kick ns=787826300126 ctrl=0x1f7 status0=0x3 clk_status=0x77cf intr=0xa220aa03 dma_ctrl=0x14000000 dma_base=0x1000 dma_len=0x8 trig=0x1 fifo=0x11110000 ack=0x0 timeout=0x0 phyerr=0x88888
[  787.833181] goon kernel: TBX505X_TRACE: dsi0 seq=1 stage=irq raw=0xa220aa03 dma_done=1 dma_mask=1 ns=787826312418
[  787.840005] goon kernel: TBX505X_TRACE: dsi0 seq=2 stage=xfer type=0x15 tx_len=2 flags=0x2 bytes=01 00 ns=787826687682
[  787.840278] goon kernel: TBX505X_TRACE: dsi0 seq=2 stage=xfer_pm ret=0 ns=787826719036
[  787.896034] goon kernel: TBX505X_TRACE: dsi0 seq=2 stage=xfer_rate ret=0 req_pixel=71379000 got_pixel=71400000 req_byte=53534250 got_byte=53550000 parent=71400000 ns=787832286802
[  787.896146] goon kernel: TBX505X_TRACE: dsi0 seq=2 stage=xfer_enable ret=0 esc_on=1 byte_on=1 pixel_on=1 ns=787832305812
[  787.896313] goon kernel: TBX505X_TRACE: dsi0 seq=2 stage=pre_kick ns=787832344511 ctrl=0x1f7 status0=0x0 clk_status=0x47cf intr=0xa220aa02 dma_ctrl=0x14000000 dma_base=0x1000 dma_len=0x4 trig=0x1 fifo=0x11111000 ack=0x0 timeout=0x0 phyerr=0x88888
[  787.896395] goon kernel: TBX505X_TRACE: dsi0 seq=2 stage=post_kick ns=787832359875 ctrl=0x1f7 status0=0x0 clk_status=0x47cf intr=0xa220aa02 dma_ctrl=0x14000000 dma_base=0x1000 dma_len=0x4 trig=0x1 fifo=0x11111000 ack=0x0 timeout=0x0 phyerr=0x88888
[  788.037057] goon kernel: TBX505X_TRACE: dsi0 seq=2 stage=timeout ns=788033540904 ctrl=0x1f7 status0=0x0 clk_status=0x47cf intr=0xa220aa02 dma_ctrl=0x14000000 dma_base=0x1000 dma_len=0x4 trig=0x1 fifo=0x11111000 ack=0x0 timeout=0x0 phyerr=0x88888
[  788.037352] goon kernel: TBX505X_TRACE: dsi0 seq=2 stage=packet_timeout type=0x15 tx_len=2 dma_len=4 flags=0x2 bytes=01 00 ns=788033588300
[  788.243542] goon kernel: TBX505X_TRACE: dsi0 seq=3 stage=packet_timeout type=0x39 tx_len=3 dma_len=8 flags=0x0 bytes=51 0f ff ns=788240048551
```
