# display-probe-12-stock-phy

Authorized COPY_STOCK_PHY_TIMING_TEST. Single native MSM attempt after one clean reboot. No full kernel payload. Do not retry, unload, reboot again or stack another fix after the experiment.

Behavioral delta: THREE STOCK PHY DATA-LANE TIMING VALUES. Retains accepted Probe-10 VCCA, PM/error handling, Probe-05 OPP workaround and all prior diagnostics. Companion DTB, UBWC and panel are byte-identical to Probe-10.

Requires pre-video PHY readback HS0=0x85, TRAIL=0x49, REQ=0x07. A mismatch invalidates causal interpretation.
