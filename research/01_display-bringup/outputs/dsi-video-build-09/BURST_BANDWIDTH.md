# Probe-09 Phase 2 — exact first-line burst budget

Status: STATIC AUDIT COMPLETE; no behavioral fix, build, tablet access or source change performed by this audit. Decision before hardware: **the active-only budget is insufficient for a complete packet, but the actual Qualcomm serial drain deadline is unproven. CURRENT_RATE remains INCONCLUSIVE, not demonstrably insufficient.**

## Prominent finding

At the retained nominal live pair pixel **71.4 MHz**, byte **53.55 MHz/lane**, four lanes supply exactly **2400 aggregate byte slots during 800 active pixel clocks**. RGB888 payload alone uses all of them. A single 2400-byte RGB long packet has six additional protocol bytes: four header bytes **including** ECC, plus two CRC bytes. It cannot fit entirely inside that active interval at the current rate. The ideal aggregate lower bound is **429.471 Mbps/lane**; allowing the most-loaded lane its integer byte cycles gives **429.828 Mbps/lane**, before EoTp, sync or PHY transitions. Available is **428.4 Mbps/lane**; corresponding rate margins are **−0.249377%** and **−0.332226%**.

This is a conditional deadline result. It does **not** show that the actual host requires header, payload and CRC all to fit inside those 800 clocks. Headers may begin before pixel delivery, or buffered payload/footer may drain into horizontal blanking. The exact local source does not specify the automatic uncompressed-video packetizer's start/end deadlines or FIFO depth. No packet progress or electrical HS-active counter was measured in Probe-08.

## Evidence and source paths

Accepted source root: `/home/user/tbx505x/session-2026-09-27/dsi-video-build-08/source`.

- `drivers/gpu/drm/msm/dsi/dsi_host.c:759–824`: `dsi_get_pclk_rate()` takes `mode->clock * 1000`; `dsi_byte_clk_get_rate()` uses `mult_frac(pclk_rate, bpp, 8 * lanes)` for D-PHY. No burst-specific rate multiplier, packet-header/footer term, transition term or mode-flag-dependent adjustment appears. Uncompressed, unbonded, four-lane RGB888 requests **53,534,250 Hz** for nominal pixel **71,379,000 Hz**.
- `dsi_host.c:890–1067`: `dsi_get_traffic_mode()` selects BURST_MODE; `dsi_ctrl_enable()` selects RGB888, four enabled data lanes, noncontinuous clock policy and EoT append policy.
- `dsi_host.c:1132–1240`: the executed uncompressed-video timing branch programs ACTIVE_H/V, TOTAL and sync coordinates. It does **not** program ordinary-video WC, chunk count or null/blanking packet sizes. The later command-mode `wc = hdisplay * bpp / 8 + 1` is NOT this video path; DSC packet/chunk calculations are likewise NOT active.
- `dsi_host.c:2647–2667`: D-PHY bit-clock request is byte rate times eight.
- `drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c:309–385,535–569`: existing fixed factors are byte = VCO/32, pixel = VCO/24. Retained VCO **1.7136 GHz** gives the nominal pair **53.55/71.4 MHz**. Both share the PLL; equal rounding/SSC changes preserve their ratio. Increasing common VCO alone would not increase available bytes per pixel/line. No such change is authorized here.
- `include/drm/drm_mipi_dsi.h:55–60` defines a four-byte packet header. `drivers/gpu/drm/drm_mipi_dsi.c:469–580` treats EoT and sync events as short packets, and constructs the header with Data ID and two word-count bytes; ECC belongs within the header. Software packet size there does not include a controller-generated CRC, so it must not be mistaken for total serial wire size.
- Preserved hardware evidence: `outputs/native-stage-b-07/kernel-live.log`, `NATIVE_STAGE_B_07_RESULT.md`, `DECISIVE_TRACE_LINES-final.txt`. Probe-08 module SHA256 `8ed1e924b6816899facae9e434ba66277801716314ab277776bb7df8f491cf17`; evidence archive SHA256 `f941acf2164fe7d61882f94a378810539ab8390f24a617d76445696f81819eb7`.

The primary [TI DSI receiver datasheet](https://www.ti.com/lit/gpn/sn65dsi86-q1), section 8.4.4.4/Figure 14/Table 5, independently confirms RGB888 Data ID 0x3e, one byte per color component, a four-byte header containing ECC, a two-byte CRC and round-robin byte distribution over four lanes. It is protocol-format evidence, **not** a timing specification for this Qualcomm host or INX panel.

## Programmed facts versus unknown schedule

Probe-08 readback: CTRL `0x1f3`, VID_CFG0 `0x9230`, VID_CFG1 `0`, ACTIVE_H `0x035a003a` (start58/end858), ACTIVE_V `0x05100010` (start16/end1296), TOTAL `0x05230387` (904×1316), EOT_PACKET_CTRL `1`. Mode flags `0xc03`: VIDEO, VIDEO_BURST, CLOCK_NON_CONTINUOUS, LPM.

**Important correction / guard against a false active-only assumption:** VID_CFG0 enables BLLP_POWER_STOP and EOF_BLLP_POWER_STOP. **HSA_POWER_STOP, HBP_POWER_STOP and HFP_POWER_STOP are all clear.** The corresponding NO_HSA/NO_HBP/NO_HFP mode flags are clear. Horizontal porch HS use is therefore not prohibited by those policy bits. This makes some blanking borrowing credible, but proves neither actual HS readiness nor the amount of blanking available to RGB packets.

Programmed geometry: HSA12, HBP46, active800, HFP46, total904; VSA2, VBP14, active1280, VFP20, total1316. The pixel-stream active coordinate range is known. Actual RGB long-packet count, WC, HS burst launch/deadline, serial payload start/end, per-line sync/blank/null counts, EoTp count, lane tail policy and HS transition duration remain UNKNOWN.

## Exact arithmetic

Let `f` be pixel clock in MHz; current aggregate lane byte capacity `C = 4 * 53.55 = 214.2 bytes/us` (214.2 MB/s, decimal). Let `W` be usable window in pixel clocks and `T` lane-unavailable time in microseconds. For `B` aggregate bytes, optimistic capacity is `C * (W/f − T)` and ideal required per-lane bitrate is `2*B/(W/f − T)` Mbps. These are lower bounds until lane-slot quantization and all transmitted overhead are included.

Margin throughout this report means `(available rate / required rate − 1) * 100`, not spare divided by available capacity. Both definitions are valid but differ; this one is used consistently.

| Pixel MHz | Whole-line time µs | Active time µs | Blanking time µs | Whole-line bytes available | Active bytes available |
|---:|---:|---:|---:|---:|---:|
| 71.379 with current byte53.55 | 12.664789364 | 11.207778198 | 1.457011166 | 2712.797882 | 2400.706090 |
| 71.4 with current byte53.55 | 12.661064426 | 11.204481793 | 1.456582633 | 2712 | 2400 |

The first row intentionally holds the current rounded byte rate fixed while using nominal mode pixel clock. It is not a simultaneously measured live pair. With the correctly paired unrounded byte53.53425/pixel71.379 source requests, capacities are exactly2712/2400 as in the second row. Rounding therefore does not supply meaningful additional ratio headroom.

### One active-line packet: bytes and lane slots

| Component | Exact format bytes | What is verified |
|---|---:|---|
| RGB888 payload800×3 | 2400 | Format/geometry; actual on-wire WC unmeasured |
| Data ID + WC low/high | 3 | Protocol header |
| ECC | 1 | Fourth header byte, NOT an additional fifth byte |
| Payload CRC | 2 | Protocol footer |
| Minimum single long packet | **2406** | Conditional on one ordinary RGB packet for the line |
| EoTp | 4 per appended short packet | Append commanded; count/schedule unmeasured |
| Sync short packet | 4 each | Actual count/schedule unmeasured |
| Null/blanking long packet | 6 + its payload each | No local ordinary-video count/WC readback verified |

No implementation-required padding bytes are proven. Four-lane striping still means a 2406-byte packet occupies at least `ceil(2406/4)=602` byte cycles on the most-loaded lane (versus the ideal601.5). **2408 below is slot-equivalent capacity, not a claim that the controller inserts two wire padding bytes.** Header/CRC can share a continuous HS stream with other packets; exact stream alignment and tail treatment remain unmeasured. Physical SoT/HS prepare/zero/trail/exit and clock readiness are additional time costs, not invented packet payload bytes.

| Conditional model | B/slot equivalent | Required aggregate MB/s in active interval,71.4MHz | Required lane Mbps,71.4MHz | Current lane-rate margin | Required lane Mbps,71.379MHz/current byte53.55 | Margin |
|---|---:|---:|---:|---:|---:|---:|
| Payload only | 2400 | 214.2 | 428.4 | 0% | 428.274 | +0.029420% |
| Long packet ideal byte lower bound | 2406 | 214.7355 | 429.471 | −0.249377% | 429.344685 | −0.220030% |
| Long packet most-loaded lane slot bound | 2408 | 214.914 | 429.828 | −0.332226% | 429.701580 | −0.302903% |
| Long packet + one EoTp, ideal | 2410 | 215.0925 | 430.185 | −0.414938% | 430.058475 | −0.385639% |
| Same, integer lane-slot bound | 2412 | 215.271 | 430.542 | −0.497512% | 430.415370 | −0.468238% |
| RGB + one HSS + one EoTp, integer lane-slot bound | 2416 | 215.628 | 431.256 | −0.662252% | 431.129160 | −0.633026% |

These active-only rows exclude all non-byte PHY-transition time and additional packets. They are already borderline/negative. They do not establish the real deadline. EoTp and HSS rows are sensitivity models, not claimed captured packet counts.

### Window sensitivity: how little blanking changes the conclusion

For the2408 slot-bound model at71.4MHz, serial time is **11.241830065µs**, requiring only **37.348273ns** beyond the800-pixel interval, equivalent to **2.666667 pixel clocks**. For2412 with one EoTp, it is11.260504202µs, needing56.022409ns/4pixel clocks. This demonstrates why assuming no blanking borrowing would be decisive but cannot be silently imposed.

| Conditional window at71.4MHz | Capacity byte slots | Required lane Mbps for2408 | Margin | Required lane Mbps for2412 | Margin |
|---|---:|---:|---:|---:|---:|
| Active800 clocks only | 2400 | 429.828 | −0.332226% | 430.542 | −0.497512% |
| Active + HFP46 =846 clocks | 2538 | 406.456738 | +5.398671% | 407.131915 | +5.223881% |
| Entire904-clock line | 2712 | 380.378761 | +12.624585% | 381.010619 | +12.437811% |

Neither the846 nor904 window is claimed to be the actual Qualcomm window. Whole-line use is an optimistic upper envelope; active-only use is a restrictive hypothesis. For2408, the full-line model tolerates at most **1.419234µs** of all additional unavailable time; for2412 it tolerates1.400560µs. Extra blank/null/sync bytes reduce those allowances by `extra_bytes/214.2`µs. PHY transition count and duration are unmeasured, so no actual positive margin can be reported from this table alone.

For one long packet2406, the whole-line ideal lower-bound rate is **380.062832Mbps/lane**, margin **+12.718204%**; maximum spare306aggregatebytes,11.283186% ofavailable. Active-only lower-bound deficit is6bytes. The entire-frame payload average is also not a FIFO-safe instantaneous test and is not used for the decision.

## Qualcomm assumptions and downstream comparison

The exact accepted upstream path derives serial rate from pixel production, while programming burst timing separately. Thus its clock equation implicitly permits some controller scheduling/buffering outside the literal payload interval to absorb framing and transitions; it contains no explicit software proof of sufficient burst drain time. Treat that as an inference, not a hardware guarantee.

Preserved investigation reports cite generic Qualcomm downstream sources, but a complete cached downstream host/clock source was not found in this workspace or portable handoff. Primary indexed [Qualcomm msm_mdss_io_8974.c](https://android.googlesource.com/kernel/msm/%2B/ddc71b24ab0b8cb5bc73f6e9a89bdb48da052cd8/drivers/video/fbdev/msm/msm_mdss_io_8974.c) derives default RGB888 lane rate from horizontal total×vertical total×fps×3×8/lanes, unless an explicit panel rate is retained. That supports the same pixel-production-rate model; it does not establish the TB-X505X stock rate or exact hardware packet window. Direct full-page retrieval failed; no claim about unseen adjacent code is made.

The generic [downstream mdss_dsi_host.c](https://android.googlesource.com/kernel/msm/%2B/android-7.1.0_r0.2/drivers/video/msm/mdss/mdss_dsi_host.c) also contains a function named `mdss_dsi_set_burst_mode()` touching command-mode stream configuration. Its name must not be imported as proof of ordinary burst-video chunking/window behavior. The accepted local VIDEO branch remains the authority for this run.

## What the next evidence can and cannot decide

Probe-08 established early-active FIFO overflow before timeout, while producer controls, PLL and RCG state were healthy. It did not establish when serial-side transmission actually became ready or whether bytes were being consumed. Probe-09 must correlate minimal edge timing with the best safe commanded/live state. STOP=0 and ULPS_ACTIVE_NOT=1 still do not prove electrical HS transmission.

If hardware/source evidence proves the complete required byte stream is constrained to the800-clock active window, current428.4Mbps is demonstrably insufficient even before physical transitions, supporting BYTE_LANE_RATE_FIX_JUSTIFIED as a later reviewed decision. If blanking borrowing/serial progress is unobservable, early overflow plus a negative **conditional** active-only model is not enough; MORE_INSTRUMENTATION_REQUIRED remains valid. No rate, packetization, FIFO, start-order, timeout or PHY change is made by this report.
