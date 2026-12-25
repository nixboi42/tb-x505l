# Stock rate evidence — revised with supplied firmware

Priority evidence is now the extracted Lenovo TB-X505L firmware, not old recovered comments. See `stock-firmware/STOCK_CLOCKS.md`, DT artifacts, panel candidate JSON and all-file scan.

- DIRECT: 800×1280; HFP/HBP/HSA 46/46/12; VFP/VBP/VSA 20/14/2; nominal refresh 60; four RGB888 lanes; burst video.
- DERIVED from those DIRECT timings: total 904×1316; pixel **71,379,840 Hz**.
- DERIVED combining stock DT with closest Qualcomm rate formula: lane **428,279,040 bit/s**, byte **53,534,880 Hz**, lane/pixel=6, byte/pixel=3/4. Confidence medium for intended stock request; not actual clock measurement.
- UNKNOWN: actual stock rate rounding, selected VCO, post/GP/pixel dividers, GCC HID/M/N, exact panel maximum. No explicit panel-clockrate property was found in any INX candidate.
- DIRECT: stock SDM429 DT PLL compatible `qcom,mdss_dsi_pll_sdm439`, actual reg base 0x1a94400 (node-name suffix is misleading), SSC enabled, down-spread 5000 ppm at 31.5 kHz.

The bootloader independently names/selects the INX panel and has a 12nm PLL error string; no attributable numeric link rate or decoded PLL table was recovered. A bounded ELF data-reference audit is preserved rather than guessing fields in unidentified structures.

Stock does not provide evidence for a 500 Mbps known-working rate, nor a panel ceiling to certify 571.2/856.8 Mbps. It also does not prove stock runs exactly 428.4 Mbps. The direct-vs-derived distinction is essential.

Selected `/8 /4 /6`: **NOT_RECOVERABLE_FROM_STOCK_FW**. The existence of divider option names is not selection evidence. Simple lane-bandwidth insufficiency is weakened at the nominal-request level but remains unresolved at actual-hardware and packet-scheduling levels.
