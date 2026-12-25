# Probe-06 DSI video investigation — decision A

2026-10-01. Offline analysis only. No tablet access, source changes, rebuild, transfer, reboot, unload, register write, test pattern or new probe. Existing Probe-04/05/06 artifacts preserved.

Result: **DSI_VIDEO remains the leading domain, MEDIUM confidence; exact root cause unproven. Next experiment: A — DSI VIDEO INSTRUMENTATION ONLY**, with a small read-only FB-content control. No rate, packetization or state-machine fix selected.

## Findings

- FIFO0x55551000 adds bits18/22/26/30: four HS transmit-lane overflow events, alongside empty indications. No lane FULL/UNDERFLOW or VIDEO_MDP overflow/underflow bits are set. Latched events do not establish present occupancy or continuing overflow.
- Timeout bit0 is HS forward-transmit timeout; primary mapping and scope are in STATUS_DECODE. Causal order versus overflow is unknown. Actual HS timer settings, exact start/reset edges and timer duration were not captured. Local host does not program HS/LP timers; generic Qualcomm downstream does.
- STATUS0=8 is video engine busy, not proof of a stall. INTR change adds VIDEO_DONE, not ERROR. Video completion does not prove panel receipt.
- DSI and MDP timing readbacks correctly encode800x1280, HSA/BP/FP12/46/46, VSA/BP/FP2/14/20, totals904x1316. There is no software timing-coordinate mismatch; independent stock porch verification is still absent.
- Four-lane RGB888 burst flags0xc03 match current panel initializer. LPM applies to commands, EoT is enabled by absence of NO_EOT_PACKET, and clock is noncontinuous. BLLP/EOF stops are enabled; actual HS duty cycle is unknown.
- No uncompressed-video WC/null/chunk programming occurs in the local host branch. Payload expectation2400bytes/active line is sound; actual automatic packet scheduling/WC/blanking traffic is unmeasured. No executed-software truncation or bpp divide error found.
- Available ideal line capacity2712aggregatebytes. Conditional one-RGB/HSS/EoT/alignment requirement2416 leaves296bytes:10.9145% of available, or12.2517% capacity above that requirement. It leaves1.381886us for transitions/additional traffic. Actual effective required/available margin remains UNKNOWN; the active window alone fits only2400payloadbytes. Do not claim a proven rate shortage or sufficiency.
- Raw loop-divider357/4 of19.2MHz supports nominal VCO1713.6MHz; programmed topology gives pixel71.4MHz, byte53.55MHz and428.4Mbps/lane. RCGs select the matching PHY parents with no extra fractional ratio. Rounding rises identically0.0294204%, therefore **zero ratio-induced drift per line/frame**. Some fixed-divider/SSC readbacks are missing; nominal register-derived rates are not a measured waveform.
- XRGB8888 memory unpack/stride and interface0x213f (8bits/R/G/B) agree with RGB888 wire output. This is valid32-to24bit component handling, not a format contradiction.
- `fetch=0` is disabled optional programmable vertical prefetch start. VBP+VSA16 exceeds catalog requirement14lines. It is not evidence SSPP is stopped.
- FB contents remain unverified. Black FB can explain a black image and coexist with transport errors but cannot itself explain lane-overflow/HS-timeout flags. Verify bounded samples before selecting a behavioral display fix; include that control in A.
- Green point: **NEUTRAL, MEDIUM confidence** as a partial-video discriminator. No content/time correlation proves a real pixel fragment.

## Revised hypothesis confidence

| Domain | Root-cause confidence | Reason |
|---|---|---|
| DSI_VIDEO | MEDIUM, leading | New shared forward-transmit latches arise after input starts; timer/packet/transition ordering unknown |
| SSPP_FETCH | LOW | Correct address/stride/routing/flush, running interface and no sampled underrun; actual memory transactions still not directly proven |
| PANEL_TIMING | LOW–MEDIUM | Current timing conversion correct, but independently captured stock porches/transport and actual PHY/HS transitions unavailable |
| FRAMEBUFFER | LOW–MEDIUM for explaining blank appearance; LOW for transport errors | Contents not sampled; black data cannot remove packet load |

Confidence in bit decoding and current-mode conversion is HIGH; confidence in the specific failure cause is not. Do not promote observed upstream configuration into proof of actual pixel contents or electrical lane delivery.

## Provenance and reproducibility

Evidence boot<UUID>. MSM SHA2566d151001f3726d4e80ca1d5a291b0a7cc2e5c77bd3104d567b001d258843c853; this_module0x500. Accepted source HEAD57ea9b913b941efb86215f9997e13c8ad7172986, RELATED_SOURCE relative to stock kernel. No ABI reinvestigation or alteration.

Preserved Probe-06 bundle `../native-stage-b-05-evidence-reviewed.tar.gz` rehashed successfully: **bef45499491cbf735e64a4544b0665924c85d0f583acf28e89182d4e814de669**. Folder sequence is native-stage-b-05 but report/probe number is06. Authoritative log is `../native-stage-b-05/kernel-live.log`; late dmesg lost early ring data. Input hashes are in INPUT_SHA256.json, eight video snapshots/numeric budgets/onset bounds in CALCULATIONS.json, and selected raw traces in DECISIVE_TRACE_LINES.txt. analyze.py rerun verifies preserved input integrity.

Last clean video sample ns5002634752187, first sampled error ns5002651426859: onset interval**16.674672ms**. Frame8 merely demonstrates persistence. No sample tells whether HS timeout or FIFO event happened first.

Detailed topics are split into the requested reports; STATUS_DECODE has the supplemental primary-source citations. NEXT_EXPERIMENT is design only. Stop here pending review.
