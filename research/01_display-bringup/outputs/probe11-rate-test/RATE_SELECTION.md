# Probe-11 rate selection — static STOP

Decision: STOP_CURRENT_CLOCK_ARCHITECTURE. No rate selected, no source patch,
build, package, tablet access, reboot, or module insertion performed.
The requested causal A/B result remains INCONCLUSIVE / NOT_RUN.

This is the explicit pre-source-change stop condition in the latest prompt:
the accepted driver cannot increase serial capacity independently while
preserving the existing pixel timing. This is a conclusion about the current
driver/clock architecture, not a claim that the silicon is incapable of it.

## Accepted baseline and exact source

Examined the separate Probe-10 source at
`/home/user/tbx505x/session-2026-09-27/dsi-video-build-10/source`.
HEAD: `57ea9b913b941efb86215f9997e13c8ad7172986`.
Current `git diff --binary` SHA256 matches the preserved Probe-10
`full-tracked.patch`: `cd17e65860ef45baf9b5e5cf2592aae1a24bb6bf6bac6106cb75f60ea925f6e2`.
Existing modified and untracked PHY/instrumentation files were not changed.
Source identity remains RELATED_SOURCE, not exact/proven live stock identity.

Probe-10 MSM SHA256:
`af9ab17a5b926031b51de637747c9b7b559c729cfda0fb28b0cb747bbe4832a7`.
Probe-10 package SHA256:
`ef70a99f5abe49d2a550f2885d713ed891a3156005cfbe513e33f37e14c9fe25`.
Preserved Probe-10 evidence archive was rehashed and matches:
`500ec1b9ffa411bab90c62ddfe89bb84caaae978cff1f9642b5d6a0bd9c51714`.
Its saved final verification records 188 files and embedded checksum PASS.
No previous evidence file was modified.

The prior boot ID `<UUID>` is historical,
not a freshly verified current tablet state. There is no Probe-11 boot ID.
Historical CCF rates are in
`../native-stage-b-09/tablet-state-unpacked/state/native-stage-b-09/final-clock-regulator.txt:101-108`.

## Actual topology

`drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c:113-129,310-410,548-563`:

- Reference: 19.2 MHz; quarter-multiplier VCO steps: 4.8 MHz.
- Accepted VCO range: 1–2 GHz; representable extrema: 1003.2–1996.8 MHz.
- Byte PLL output: VCO / 8 / 4 = VCO / 32.
- Pixel PLL output: VCO / 4 / 6 = VCO / 24.
- Both exported clocks are fixed-factor clocks with CLK_SET_RATE_PARENT.
- VCO programming hardcodes post-divider /8, GP divider /4 and pixel
  divider /6 (SSC9 raw 5). No independently programmable divider clock is
  exported by this provider.

`drivers/clk/qcom/gcc-msm8917.c:587-616,1170-1200,2828-2846,2918-2936`:
byte0 and pclk0 sources and their branch clocks propagate rate changes to
their parents. Byte RCG HID division can reduce its parent rate, not increase
it. The historical baseline already runs byte0 at the undivided parent rate.

`arch/arm64/boot/dts/qcom/msm8917.dtsi:1047-1060,1143-1146` provides and assigns
DSI0 PLL byte/pixel parents. Although GCC's generic tables include DSI1
selectors, this reviewed tree does not supply an independent DSI1 PLL parent.
XO is 19.2 MHz and cannot supply the required pixel/byte rates. No alternate
independent supported parent was found.

## GCC fractional pixel path was checked, not overlooked

`drivers/clk/qcom/clk-rcg2.c:1114-1188` supports only these pixel ratios:
3/8, 2/9, 4/9, 1/1, 2/3, 16/35, 4/15.
The 8-bit M/N hardware width does not mean that arbitrary fractions are
accepted by the existing clk_pixel_ops. Its selection is table-driven and
uses a 100 kHz parent-rate tolerance. set_rate preserves the existing HID
divider rather than independently choosing one.

Required VCO for exactly 71.4 MHz pixel, with the accepted PHY /24 output:

| GCC ratio | Required VCO MHz | Existing range permits it? |
| --- | ---: | --- |
| 3/8 | 4569.6 | No |
| 2/9 | 7711.2 | No |
| 4/9 | 3855.6 | No |
| 1/1 | 1713.6 | Yes, current baseline only |
| 2/3 | 2570.4 | No |
| 16/35 | 3748.5 | No |
| 4/15 | 6426.0 | No |

Even the largest non-bypass ratio, 2/3, gives at most 55.466667 MHz pixel
at the representable maximum VCO. HID division can only reduce that further.
The 100 kHz selection tolerance cannot bridge the gap. Using nominal
71.379 MHz rather than measured 71.4 MHz does not change this conclusion.

## Rate comparison — rejected candidate, not deployed

| Quantity | Accepted Probe-10 | Next shared-VCO step (REJECTED) | Selected Probe-11 |
| --- | ---: | ---: | --- |
| Quarter multiplier | 357 | 358 | None |
| VCO MHz | 1713.6 | 1718.4 | None |
| Byte MHz | 53.55 | 53.70 | None |
| Lane Mbps | 428.4 | 429.6 | None |
| Actual pixel MHz | 71.4 | 71.6 | Not preserved by candidate |
| Refresh Hz, 904 x 1316 totals | 60.016946 | 60.185061 | Not run |
| Divider changes | None | None | None |
| Conditional active-only margin | -0.332226% | -0.332226% | Not applicable |

The rejected step raises both clocks by 0.280112%. It does not improve the
serial-capacity/pixel-production ratio: byte/pixel remains 3/4 and lane/pixel
remains 6. At four lanes, the active 800-pixel interval still contains only
2400 lane-byte slots versus the conditional 2408 lane-slot-equivalent need.
The margin is a conditional arithmetic model, not measured HS drain time.

A +2–5% VCO increase has the same coupling and is likewise not a valid
single-variable experiment. Pixel restoration through the current parent
path selects the baseline shared VCO, undoing the desired independent increase.
DSI host link setup requests byte through OPP before pixel restoration
(`dsi_host.c:536-575`); existing Probe-05 OPP retention remains untouched.

## Unvalidated hardware divider changes are not selected

Changing SSC9 and the corresponding CCF fixed-factor registration would
change the accepted PHY topology rather than select another rate through
its current exported clocks. A hypothetical pixel /7 with GP /4 would need
1999.2 MHz VCO to retain exactly 71.4 MHz. That is not representable within
the current limit: the maximum is 1996.8 MHz. Moreover, it implies roughly
+16.7% lane capacity, not the requested modest headroom. Raw 6 meaning a
safe /7 operating configuration, analog requirements and panel compatibility
are not validated here. This is NOT a proposed or authorized deployment.

Adding an arbitrary GCC fractional ratio, introducing a new divider provider,
using another PLL, or changing the accepted VCO limit requires a separately
reviewed clock-topology/rate-support task. No such behavior is silently added
to this A/B experiment. No conclusion about a rate-caused display fault can
be drawn without a valid independently controlled hardware test.

## Stop and artifact status

- Probe-11 MSM/package hashes, ABI results and fresh baseline: NOT_CREATED / NOT_RUN.
- Insertion return code, FIFO/timeout/MDP/frame/screen results: NOT_RUN.
- New TBX505X_TRACE lines: 0; no historical lines relabeled as Probe-11 evidence.
- Causal classification: INCONCLUSIVE (experiment not performed).
- Tablet untouched; no SSH, module operation, reboot, rollback or manual clock action.
- Build, configuration, DT, panel commands, packetization, PLL/PHY analog code,
  clock workaround and all prior artifacts unchanged.

## Inspected file SHA256 identities

| File | SHA256 |
| --- | --- |
| dsi/phy/dsi_phy_12nm.c | dbf49b51c35fdf7e041744a1972f3a8ceae5f05edcab15b2e727c6045ec3b113 |
| drivers/clk/qcom/clk-rcg2.c | 4a1c8f29e2d4a80ef14f5c58f14de7a3576ea591c84f091b59cf5257e303f947 |
| drivers/clk/qcom/gcc-msm8917.c | e2677d46cb829d4e49d8b21e120e6ed96a8d55b5f5ce10c0e6fbaf447d778164 |
| dsi/dsi_host.c | 8119d81c232d7109c2b90aa26a0fd7a289d86b9807244af8bd4c4ab2cf318179 |
| arch/arm64/boot/dts/qcom/msm8917.dtsi | eb08b1c06d63a58e8b2cb01ad9444384f6a9519aee05303d6e3e88a9350f6d17 |
| arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts | 58edf1e22ff4a5aab8af0ffd1145e7edcfa19613ffce4081e27bbb918496da8d |
