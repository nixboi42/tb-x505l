# TB-X505X Probe-04 result

## Verdict

**CLOCK_CAUSAL_STRONGLY_SUPPORTED**

Probe-04 reproduced the packet boundary exactly and exposed a coherent provider-level failure chain:

1. Packet 1 completed normally. CMD DMA was kicked, raw `CMD_DMA_DONE` was asserted, and the IRQ handler saw and acknowledged it.
2. Between packet 1 and packet 2, the predicted rate transition really occurred: pixel/byte/VCO moved from 71.4 MHz / 53.55 MHz / 1.7136 GHz to 47.6 MHz / 35.7 MHz / 1.1424 GHz, then CCF-visible rates returned to 71.4 MHz / 53.55 MHz / 1.7136 GHz.
3. During the down-transition, `pclk0_clk_src` `update_config` wrote `0x11` to `CMD_RCGR`. UPDATE never cleared in 500 polls, and the provider returned `-16` (`-EBUSY`).
4. The public OPP/rate path nevertheless returned 0. During restoration the pixel provider found `CMD_RCGR=0x11`, performed no new update write because UPDATE was already asserted, polled 500 more times, and returned `-16` again.
5. The pixel RCG remained `CMD=0x11`, UPDATE=1 through packet 2 preparation and DMA kick. Its `CFG/M/N/D` stayed `0x100/0x1/0xff/0xff`.
6. Pixel, byte, and escape branch CBCRs remained `0x1` (enabled, not halted) throughout. PLL `STAT0=0x13`, lock=1 throughout. Thus neither GCC branch gating nor PLL unlock explains the failure.
7. Packet 2's command DMA bytes were correct and unchanged (`01 00 15 80`), and its DMA kick was reached, but no second IRQ/DONE occurred and the wait expired with `-110`.

This is much stronger than timing correlation: the expected transition was measured; the exact pixel provider operation that failed was captured; its stuck hardware state persisted through the failing kick; and the principal competing controls—branch gating, PLL loss, and malformed DMA—were excluded. It remains evidence rather than a behavioral intervention, so the deeper hardware reason that the pixel UPDATE handshake is not acknowledged is still unknown.

## Run identity

- Fresh boot ID: `<UUID>`
- Stage B baseline: PASS
- Probe-04 semantic preflight: PASS
- MSM SHA256: `b44b3db568d5b3df729822d0ca6cfa6fc92c6e65400138f9535b2be9db4ebec2`
- `.gnu.linkonce.this_module`: `0x500`
- MSM exact-path `insmod`: rc=0
- Custom UBWC exact-path `insmod`: rc=0
- Custom panel exact-path `insmod`: rc=0
- TBX505X_TRACE lines in continuous host log: 192
- Buffered capture: 70 records, 0 dropped, 1 IRQ record; all eight hook missed counts were zero
- Screen observation: **UNREPORTED**; no observation was inferred

## Packet results

### Packet 1

- Type/length/payload: `0x39`, 4 bytes, `ff 98 81 03`
- Encoded DMA bytes: `04 00 39 c0 ff 98 81 03`; read rc=0
- Pre-kick pixel RCG: CMD/CFG/M/N/D = `0x0/0x100/0x1/0xff/0xff`; UPDATE=0
- Pre-kick `CMD_PCLK_ACTIVE=1`
- DMA kick: reached
- IRQ raw status: `0xa220aa03`; DONE=1, mask=1
- IRQ handler: saw DONE and acknowledged it to `0xa220aa02`
- Completion wait: 60 jiffies remained, therefore success
- Result: **SUCCESS**

### Packet 2

- Type/length/payload: `0x15`, 2 bytes, `01 00`
- Encoded DMA bytes: `01 00 15 80`; read rc=0
- Pre-kick pixel RCG: CMD/CFG/M/N/D = `0x11/0x100/0x1/0xff/0xff`; UPDATE=1
- Pre-kick `CMD_PCLK_ACTIVE=0`
- DMA kick: reached
- Completion wait: 0; timeout `-110`
- CMD_DMA_DONE: absent
- IRQ handler: no packet-2 IRQ record
- Result: **FAILURE**

## Exact RCG and rate transition

| Boundary | Pixel CMD | CFG | M | N | D | UPDATE | Pixel | Byte | VCO |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Packet 1 entry/kick | `0x0` | `0x100` | `0x1` | `0xff` | `0xff` | 0 | 71.4 MHz | 53.55 MHz | 1.7136 GHz |
| Packet 1 completion | `0x0` | `0x100` | `0x1` | `0xff` | `0xff` | 0 | 71.4 MHz | 53.55 MHz | 1.7136 GHz |
| Packet 2 entry | `0x0` | `0x100` | `0x1` | `0xff` | `0xff` | 0 | 71.4 MHz | 53.55 MHz | 1.7136 GHz |
| Failed pixel OPP update | `0x10` before, `0x1` after | `0x100` | `0x1` | `0xff` | `0xff` | 1 | 47.6 MHz visible | 35.7 MHz visible | 1.1424 GHz |
| Failed pixel restore | `0x11` before/after | `0x100` | `0x1` | `0xff` | `0xff` | 1 | 71.4 MHz visible | 53.55 MHz visible | 1.7136 GHz |
| Packet 2 kick/timeout | `0x11` | `0x100` | `0x1` | `0xff` | `0xff` | 1 | 71.4 MHz visible | 53.55 MHz visible | 1.7136 GHz |

The down-transition pixel update recorded one MMIO write of `0x11`, 500 `regmap_read` entries, first/second/final UPDATE values all asserted, and provider rc `-16`. The byte RCG transition succeeded with one poll and rc=0. Pixel restoration recorded no MMIO update write, because `CMD_RCGR` was already `0x11`; it again saw UPDATE asserted for 500 polls and returned `-16`. The public OPP and pixel-rate calls returned 0 despite these provider failures.

## Branch and CMD_PCLK_ACTIVE state

Pixel, byte, and escape CBCRs were consistently `0x1`: enable=1, off/halt=0, FSM=0. AHB/AXI/MDP branch snapshots were also stable (`0x20008001/0x6ff1/0x6ff1`). Refcounts dropped from 2 to 1 between transfers and returned to 2 before packet 2; the branches never gated.

`CMD_PCLK_ACTIVE` was 1 at packet 1 completion/restore entry, then became 0 before the OPP drop. Therefore the initial disappearance precedes and is not caused by the failed RCG rate programming. It is also not explained by GCC branch gating. What correlates with the failed provider transition is that command-pixel active never reasserted during packet 2 preparation even after successful enable operations, while pixel UPDATE remained stuck.

## PLL, PHY, DMA, IRQ, and DRM

- PLL: `STAT0=0x13`, lock=1 before/after both VCO programs and through packet 2 timeout. **LOCKED**.
- PHY error: `0x88888` remained unchanged and was present during the successful packet, so it is not the leading indicator.
- DMA: both packet encodings were read directly from the mapped command buffer and were correct. Packet 2 reached the kick.
- IRQ/DONE: packet 1 DONE was seen by the handler; packet 2 produced neither DONE nor a handler record.
- DRM: MSM was accepted and replaced simpledrm's card0 with `card1`, `renderD128`, and `card1-DSI-1`. Native takeover therefore occurred, but subsequent DPU vblank/commit and command timeouts make the operational result **PARTIAL/FAILED OUTPUT**, not working display initialization.

## Controls and limitations

- The probe was instrumentation-only; no clock, OPP, timeout, panel, PHY, DMA, IRQ, or DT behavior was changed.
- Every one of the eight live tracing hooks registered successfully; buffers did not overflow and hook missed counts were zero.
- The deeper reason for the missing pixel RCG UPDATE acknowledgment is not established.
- The screen observation is unavailable because the operator did not supply one before finalization.
- No retry, unload/reload, clock manipulation, behavior patch, second rebuild, rollback, or post-probe reboot was performed.

The 24 selected raw lines are in `trace-most-informative.txt`; the complete 192-line source is `kernel-live.log`.
