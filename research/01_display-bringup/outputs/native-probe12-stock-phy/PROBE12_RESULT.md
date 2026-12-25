# Probe-12 stock PHY timing test

Primary classification: **STOCK_PHY_TIMING_CAUSAL_CONFIRMED**. High confidence: corrected PHY readback, previous early FIFO-overflow signature absent, and user-reported working LCD establish materially successful display delivery. HS timeout is still sampled and remains an unresolved diagnostic observation; this is not claimed to be a fully error-free display stack. No additional experiment performed.

## Identity and single attempt

Behavioral source delta exactly HS0STATE 0x50->0x05, TRAILSTATE 0x90->0x09, REQSTATE 0x70->0x07, retaining existing OR masks. Mapped writes become 0x85/0x49/0x07 at PHY offsets 0x1c8/0x1cc/0x1c0. Clock-lane/exit timings, PLL/rates, clock workaround, modes/flags, packetization, panel commands, porches, timeout, video ordering, FIFO/IRQ/framebuffer behavior untouched. One new bounded read-only pre-video readback trace; no other source changes among 93,917 compared files. Exact source relation remains RELATED_SOURCE.

MSM SHA256: fcd2837c7a01ccfbb4b1f246b486ea1ed05652b48dc13726cfedb9fc46da18ba.

Package SHA256: d34987185c6aca20595d0945c10fbee766d723374b465a3867ed3a266587773e.

Deployment SHA256: 11c83e453752030aa35c8fe9f7699b579cd5a9b4f7af10baaf55169da54448bf.

Fresh boot: <UUID>. Sole reboot requested 2026-10-04T22:42:06+03:00 from preserved Probe-10 boot <UUID>. Baseline and independent SSH stability passed. Reviewed DTB, expected modprobe blacklist, absent MSM/UBWC/panel, healthy simpledrm/card0, original boot files and module tree verified. No boot configuration change.

AArch64 ELF64, release/vermagic 7.1.3-msm89x7 SMP preempt mod_unload aarch64, this_module=0x500, KCFI module-init type=0x6fbb3035 and 241 type IDs, MODVERSIONS disabled on both sides. Live config and deployment ABI rechecked immediately before insertion. CONFIG_DEBUG_INFO_BTF_MODULES enabled; deployment BTF absent, matching accepted deployment state. No Image/full-kernel build/deployment.

Ordinary stock dependencies loaded/checked one-by-one, with MSM and UBWC absent after each. Exact-path insertion RCs UBWC=0, panel=0, MSM=0. One MSM START and END at 2026-10-04T22:45:40+03:00, uptime205.26->205.36. No retry/unload/reload/second reboot or stacked fix. Off-tablet journal stream and pre-probe marker confirmed before any load.

## Results

| Question | Result | Evidence / limitation |
|---|---|---|
| PHY_READBACK | MATCH | Explicit pre-video readback HS0=0x85 TRAIL=0x49 REQ=0x7. |
| FIRST_FIFO_OVERFLOW | ABSENT in retained window | Six fine records lines15..19 and 71 expanded video records through frame3 line29: no 0x44440000 overflow bits. Fine-summary first_overflow=0. Later DSI snapshots also show no overflow. Not a claim of indefinite absence. |
| HS_TX_TIMEOUT | PRESENT | Last clear sample frame1 lines260..261, timeout reads205685179506/205685180391ns. First set sample frame1 lines296..297, reads205685637885/205685638666ns. Event bracket (205685179506,205685638666]ns, width459.160us; first set read +3.748804ms from timing-start capture. Not exact timeout assertion line. |
| FRAME_PROGRESS | Counters through frame3 line29, working LCD reported | Bounded capture continues; vsync8 also observed. Counters/MDP vblank alone do not prove HS delivery, but user independently reports the LCD working. |
| MDP_CONTROL | HEALTHY in sampled controls | Underruns=0 at all four lane/control boundaries. Fault control src_addr=0x2000,stride=0xc80,format=0x236ff,size=0x5000320. No sampled MDP underrun; not exhaustive health proof. |
| CLOCK_STATE | PLL locked, UPDATE clear | All expanded control PLL STAT0=0x3/0x13 (lock bit1); pixel_cmd=0,byte_cmd=0. Final CCF rates VCO1713.6MHz,pixel71.4MHz,byte53.55MHz,escape19.2MHz unchanged. These are registers/CCF nominal rates, not external electrical measurements. |
| PHY status | 0x88888 unchanged | Present in both earlier working command transfers and this video sequence; not elevated to primary error. |
| Commands | Initial transfer ordinals all succeed | All ordinals1..209 have successful result records, including an auxiliary max-return-packet record sharing an ordinal. Existing panel sequence untouched; no reinterpretation of 01 00. |
| SCREEN | FULLY USABLE, user-reported | Verbatim replies: WORKINGGGG; fully usuable, can adjust brightness as well. Exact interface name not supplied. |
| BACKLIGHT_CONTROL | RETAINED, user-reported | User independently reports brightness adjustment works; no additional agent-requested button tests. |

## Comparison and causality

Probe-10 sampled FIFO0x44441000 at frame1 line17, then timeout roughly3ms later. Probe-12 samples that same early region without overflow; FIFO0x1000 at line17 and18, no sampled overflow through frame3. It still sets HS timeout around +3.75ms. The corrected data-lane timing materially changes the observed FIFO failure signature at unchanged clocks/mode/porches/commands.

Bandwidth insufficiency is sharply downgraded as the explanation for the **early FIFO overflow**, because only three PHY values changed while that signature vanished and the user reports a fully usable LCD with working brightness adjustment. Correct readback + eliminated early overflow + usable display satisfy the authorized causal-confirmation criteria. This confirms the three-value PHY correction as causal for the prior visible failure, not every fault in the driver. The retained HS-timeout status needs separate future interpretation; no claim that it was fixed or safe to suppress. Exact interface name not invented.

## Preservation

Before reboot, full current dmesg/kernel journal and all84 previous state files preserved and checksum compared off-tablet. Probe-10 package/evidence unchanged. Complete post-probe tablet state SHA256 47f15e7fed5317a45fefae7faf678d80c5d860855ced1f2fc856b2de22db851d copied and verified locally. Early PHY/clock/command messages rotated out of tablet dmesg; continuous-kernel.log retains them. All1075 TBX505X_TRACE lines from the host stream extracted; 21 decisive full trace lines in DECISIVE_TRACES_FINAL.txt. Original dmesg snapshots preserved separately, not represented as complete early-log history.

Final reviewed evidence archive checksum is in FINAL_ARCHIVE_REVIEWED_VERIFICATION.json and the external reviewed-archive SHA256 sidecar. The first archive is retained untouched; the reviewed bundle adds the user's clarification of fully usable LCD/brightness control. No hardware action after the one probe beyond observation/preservation. Stop here for result review.
