# PHY divider audit

Accepted basis: `dsi-video-build-10/source/drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c`, SHA256 `dbf49b51c35fdf7e041744a1972f3a8ceae5f05edcab15b2e727c6045ec3b113`. Both exported outputs are fixed-factor `CLK_SET_RATE_PARENT` clocks: VCO/32 byte and VCO/24 pixel. The setter independently hard-codes the corresponding registers, so changing CCF factors alone would misrepresent hardware.

| Element | Hardware/reference representation | Accepted policy | Qualification |
|---|---|---|---|
| VCO | 19.2 MHz reference; loop multiplier plus SSC fractional fields | 4.8 MHz quantizer; 1–2 GHz range | 4.8 MHz is this driver's supported grid, not a proven universal silicon minimum step |
| Byte post divider | `DSIPHY_PLL_VCO_CTRL` 0x048 bits 5:4 plus `DSIPHY_PLL_CHAR_PUMP_BIAS_CTRL` 0x070 bit 6; analog range also involved | `/8`, VCO_CTRL 0x61, bias 0x10 | Not a simple low-three-bit register selector |
| Byte final divider | Fixed `/4` in Qualcomm clock model | Fixed `/4` | Not the GP mux |
| Pixel GP divider | `DSIPHY_PLL_CTRL` 0x3f8 bits 7:5; selectors 0..5 map `/1,/2,/4,/8,/16,/32` | Selector 2: `/4`, register 0x45 | Selectors 6/7 unsupported; selector 3 means `/8`, NOT `/3` |
| Pixel divider | `DSIPHY_SSC9` 0x3b8; reference CCF width=3, raw+1 | Raw 5 => `/6` | Source-supported programmed divisors 1..8; stale wider diagram is not a legality certificate |
| GCC byte HID | byte0 CMD 0x0184d044, CFG low five bits; M/N width zero | HID 1, divide-one | Raw 0 also bypass; nonzero raw gives `(raw+1)/2` divisor |
| GCC pixel RCG | pclk0 CMD 0x0184d000; permitted fraction table | HID bypass, 1/1 | Shared-parent set-rate return can be hidden at public CCF layer; prior clock workaround retained |

Reference byte post encoding:

| Post divisor | Logical selector | VCO_CTRL high nibble | Charge-pump bias bit 6 |
|---|---:|---:|---:|
| 1 | 0 | 0x00 | 0 |
| 2 | 1 | 0x30 | 1 |
| 4 | 2 | 0x10 | 0 |
| 8 | 3 | 0x20 | 0 |
| 16 | 4 | 0x30 | 0 |
| 32 | 5 | 0x00 | 1 |

VCO_CTRL additionally contains enable/range bits. The reference getter for high nibble 0x30 with bias=1 returns selector 2, conflicting with its setter/table's selector 1 for `/2`. `/2` rows are advertised arithmetic only until this inconsistency is resolved; do not copy that getter blindly.

Reference setters/readers can access live registers with power resources held. This is not proof of glitchless runtime switching. Prepare restores cached post/GP/pixel/SSC state and participates in lock sequencing. A topology change must account for suspend, handoff and reset restoration.

Physical lane clock in this model is `2 * VCO/post`; byte PLL output is `VCO/post/4`. Consequently lane = 8×byte PLL output. **Lane is not automatically 8×a subsequently GCC-divided host byte clock**.

Changing post `/8` to `/4` at VCO 1713.6 MHz doubles physical lane rate to 856.8 Mbps and changes analog target frequency, HSFREQRANGE and VCO_CTRL. The accepted lookup maps 856.8 Mbps to code 0x19 (not 0x29). This is not an analog-neutral one-register test. A lookup domain of roughly 80–2500 Mbps is not a panel/silicon maximum rating.

Stock integration: original firmware confirms the PLL family/base and programmable post/GP clock names. It does not recover the selected `/8 /4 /6`, PLL analog state, or runtime rates. More importantly, stock raw data-lane timing bytes are `05/09/07` versus accepted `50/90/70`. This is independent of the divider arithmetic and overrides the prior timing-match audit. The smallest next test is the stock timing array, not a topology change. See [stock PHY](stock-firmware/STOCK_PHY.md).
