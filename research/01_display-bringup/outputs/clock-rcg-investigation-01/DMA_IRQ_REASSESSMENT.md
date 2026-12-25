# DMA / IRQ as control hypothesis

Packet1 demonstrates DMA can consume an8-byte buffer, set engine/DMA busy, affect lane0 LP FIFO, assert DONE, reach the handler with mask set, and complete the software wait. This substantially reduces a globally broken DMA engine, address mapping, IRQ number, or completion implementation hypothesis. It does not prove all subsequent short-packet or re-arm transitions work.

## Existing re-arm sequence

`dsi_cmd_dma_tx`: obtain/pin IOVA → reinit_completion → wait for video engine boundary if relevant → manager trigger/commit → wait200ms. `msm_dsi_host_cmd_xfer_commit`: write DMA_BASE, DMA_LEN, pre-kick reads, write TRIG_DMA=1, wmb, post-kick reads. IRQ reads INTR_CTRL, writes sampled value back to acknowledge, then completes dma_comp if DONE was in sample. Restore removes DONE mask and restores CTRL; next prepare re-enables mask. Lock serializes INTR read/modify/write.

No normal per-command TRIG_DMA=0, DMA status clear, or engine reset is in inspected successful-transfer flow. STATUS0 busy bits are observed, not explicitly cleared between normal commands. Source expects repeated write1 triggers with fresh buffer/length/completion and acknowledged interrupt. Packet2 pre INTR DONE is clear, so packet1's DONE does not appear stale at that point. `TRIG_DMA=1` readback is not evidence that a zero write is required.

Related local v2/6G paths share command commit/completion logic but use different coherent-buffer versus GEM/IOVA helpers. Related [Qualcomm MDSS host implementation](https://android.googlesource.com/kernel/msm/+/ddc71b24ab0b8cb5bc73f6e9a89bdb48da052cd8/drivers/video/fbdev/msm/mdss_dsi_host.c) also uses DMA base/length and a write1 trigger, with interrupt acknowledgment/completion. Generation-specific FIFO resets/error recovery must not be imported as an unconditional between-command reset. Such recovery is not evidence that a successful first transfer requires reset.

## What remains open

Packet2 post-kick/timeout STATUS0=0 and unchanged empty LP FIFO suggest execution never visibly starts; not a captured busy/stuck engine. Need TRIG_CTRL, including software-trigger selector and BLOCK_DMA_WITHIN_FRAME, plus CLK_CTRL, lane stop/ULPS state. Stale internal video/cmd-MDP arbitration, an unobserved transient busy, or command-clock re-arm dependency can still prevent launch. CTRL includes video enable even during prepare; source video-boundary wait and frame-blocking state need compact capture before trigger. No evidence supports changing these bits yet.

Packet types differ: long39 len4 versus short15 len2. Source encodes MSM buffer header and long/last/read flags; expected channel0 DMA memory is `04 00 39 c0 ff 98 81 03` versus `01 00 15 80`. These bytes are **derived expectations**, not captured DMA contents. Current trace prints message bytes, not final DMA buffer. Capture first8 DMA bytes, format flags, builder result, IOVA pin result and tx object/VM identity next time. GEM get_vaddr/put_vaddr is used; no explicit extra cache-flush call in this helper. Do not invent a missing cache flush without inspecting GEM mapping/coherency and actual bytes.

Packet2 DONE bit is clear at two samples and there is no packet2 handler trace. Pure IRQ delivery failure usually leaves DONE raw set unless cleared by another path; that signature is not present. A brief DONE pulse or another actor clearing it remains possible. Next IRQ trace must record entry timestamp, pre-ack raw, actual ack write and post-ack raw, mask and relevant MDSS route status. Do not change acknowledgment while instrumenting. Read back only documented safe MMIO registers; no new status clears or resets.

Ranking: DMA/command-control medium, pure IRQ-handling low. They remain controls against a clock-driven failure, not eliminated or selected for a behavioral patch. Panel209/209 match stands; do not relabel01 00 as a Software Reset defect.
