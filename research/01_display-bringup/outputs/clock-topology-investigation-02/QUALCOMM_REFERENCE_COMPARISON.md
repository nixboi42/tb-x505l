# Qualcomm reference comparison

Primary snapshot: Android Qualcomm kernel commit `1193ebd53743e861d25b6ae6a716aba7d9a96c6c`. Downloaded sources are preserved in `reference-source/`; checksums in the investigation manifest.

| Evidence | Relationship | What it establishes | What it does not establish |
|---|---|---|---|
| Supplied Lenovo kernel/DT, `qcom,mdss_dsi_pll_sdm439`, 12nm driver names | Device-specific TB-X505L stock | Correct hardware family and stock panel data | Exact TB-X505X selection, live rates, source revision |
| [Qualcomm 12nm clock driver](https://android.googlesource.com/kernel/msm/+/1193ebd53743e861d25b6ae6a716aba7d9a96c6c/drivers/clk/qcom/mdss/mdss-dsi-pll-12nm.c) and companion util/header | SAME_HARDWARE_FAMILY; different CCF generation | Separate post/byte and GP/pixel branches, source-advertised mux/divider options | Exact Lenovo 2022 binary identity or stable on-panel rates |
| [SDM439 DT](https://android.googlesource.com/kernel/msm-extra/devicetree/+/refs/tags/android-s-v2-beta-1_r0.5/qcom/sdm439.dtsi) | Same SDM429/439 12nm register family | PLL base 0x1a94400, GDSC 0x184d074, SSC policy | Panel limit |
| Qualcomm MDSS fbdev DSI host/panel/rate implementation | CLOSE_DEVICE_DRIVER_REFERENCE, not exact stock source | DT decoding, nominal clock formula, 12nm clockout exception | Actual Lenovo runtime path/rounding |
| 14nm/unrelated upstream PLLs | GENERIC_ANALOGY | Not used to certify numeric divisors | No transplant of unrelated constraints |

Stock's kernel strings include legacy `pll_vco_handoff_12nm` and `dsi0pll_vco_clk_12nm`; downloaded reference uses newer regmap CCF. Exact source revision remains unproven. Legacy-source URL probes returned NOT_FOUND; no empty downloaded source is retained and no claim is based on those failed requests.

Important version traps: the reference diagram says raw 0..127 while active pixel CCF width is three. The callback masks seven bits but returns raw; generic divider adds one. An older callback that subtracts/adds one again would double-convert. Use paired CCF/callback semantics, not a diagram in isolation. The post `/2` getter discrepancy is also recorded in the divider audit.

Reference VCO round_rate clamps but does not impose the accepted custom 4.8 MHz quantizer. Its SSC fractional state potentially admits off-grid rates. This has not been validated against accepted recalc/prepare logic or panel limits and is not an authorized fix.

Saved 12nm PHY source includes a newer clock-lane EXIT write. Its presence in a 2021 reference is **not** proof that Lenovo's 4.9 binary uses it. Do not elevate it to a DIRECT stock mismatch without binary/source confirmation.
