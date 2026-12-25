# GP /3 analysis

**Reject GP `/3`: unsupported.** The premise that byte `/4` is GP is incorrect for this 12nm topology. Byte uses post mux then a fixed `/4`. GP mux is on pixel.

Primary GP selector mapping is 0→1, 1→2, 2→4, 3→8, 4→16, 5→32. Actual register callback writes `(selector << 5) | 0x05` to PLL_CTRL. Selector 3 produces `/8` / register 0x65, not `/3`. There is no valid `/3` raw encoding established; spare encodings are not permission to invent one.

Stock binary independently contains these six GP names and no GP3 name. This corroborates the supported family but is not a complete silicon datasheet.

Pixel divisor `/3` is a different downstream stage and is source-supported (raw 2). GCC byte HID `/3` (raw 5) is also different: it changes the host byte clock after the PHY output, not the analog post-divider serial rate. Neither creates a byte GP `/3`.

No patch or hardware operation was produced.
