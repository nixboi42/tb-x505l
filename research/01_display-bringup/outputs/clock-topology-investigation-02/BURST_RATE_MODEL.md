# Burst-rate model — stock-integrated

Accepted uncompressed byte formula is pixel×24/(4×8); it has no automatic VIDEO_BURST multiplier. Traffic flags independently select the host's burst mode. Closest Qualcomm MDSS rate code also derives bit clock from htotal×vtotal×fps×bytes-per-pixel×8/lanes unless an explicit panel clock overrides it. The recovered stock INX node has no override and directly specifies **burst_mode**.

Therefore the new stock evidence does **not** justify a burst-factor formula fix. Lenovo's nominal model is consistent with the same raw lane/pixel ratio. Actual PLL rounding and scheduling remain UNKNOWN; this is not proof of successful hardware operation at an exactly equal measured ratio.

At current rates, four lanes carry 214.2 MB/s and active RGB888 production is 214.2 MB/s. Active payload has zero instantaneous headroom before headers/CRC/EoT. Full line time includes 104 blank pixels: 904 pixels supply capacity for 2712 bytes versus 2400 active bytes, leaving 312 byte-times before HS entry/exit and other overhead. Thus equality during active pixels alone does not prove sustained line insufficiency. FIFO depth, emission start, LP gaps and packet scheduling decide whether blanking is usable.

Eight aggregate extra wire bytes would require roughly 37.35 ns at aggregate throughput (a simplified continuous-drain bound). This model does not establish a controller-specific overhead total. The claimed >429.828 Mbps target is a conditional active-window budget, not recovered stock requirement.

Probe-10 fails essentially at active-video entry (first frame, line 17), not only after many lines. That supports inspecting initial FIFO/HS activation and packet scheduling alongside actual clock state. Nominal clock similarity now weighs against treating an invented serial multiplier as the first fix.

Do not confuse the command engine's `BURST_MODE` bit or downstream horizontal-idle DMA arbitration feature with video traffic burst mode. No rate formula was changed.
