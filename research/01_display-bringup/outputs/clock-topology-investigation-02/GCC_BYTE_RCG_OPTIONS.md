# GCC byte RCG options

The reviewed tree uses `qcom,gcc-msm8937` implemented by **gcc-msm8917.c**'s descriptor, not a presumed msm8953 descriptor. Byte0 CMD_RCGR offset 0x4d044, CFG low five-bit HID, MND width zero; parent is PHY byte PLL output. There is no arbitrary byte M/N fraction.

Arithmetic: HID raw 0 bypass; raw 1 also divide-one; raw 2..31 divide by 1.5, 2, 2.5, ...16. Nonzero effective rate is floor(parent×2/(raw+1)). All 32 encodings for each of the 30 pixel-compatible byte parents are in `GCC_HID_RATES.tsv`.

| Parent MHz | HID raw | Divisor | Effective host byte MHz |
|---:|---:|---:|---:|
| 89.1 | 2 | 1.5 | 59.4 |
| 142.8 | 4 | 2.5 | 57.12 |
| 178.2 | 5 | 3 | 59.4 |
| 214.2 | 6 | 3.5 | 61.2 |
| 249.6 | 8 | 4.5 | 55.466666 |
| 267.6 | 8 | 4.5 | 59.466666 |
| 285.6 | 9 | 5 | 57.12 |

These are arithmetic options, not panel-safe serial rates. In particular **8×effective GCC byte is not the physical lane clock** once HID divides the PHY output. An elevated parent can represent a much higher physical link. Do not report a modest 57 MHz host byte result as a verified 456 Mbps serial configuration.

`clk_byte2` determine_rate first rounds/negotiates the parent; SET_RATE_PARENT can retune the shared VCO. Set-rate uses ceil(2×parent/request)−1. A requested 55/56/57/60 MHz does not imply that a preselected VCO, pixel path or arbitrary fractional rate will remain fixed. Parent ownership, valid HID and sibling preservation must be proven as one clock plan.

Stock GCC nodes select the clock providers but do not store active byte HID or pixel M/N register values. Those fields remain UNKNOWN. No GCC register writes were made.
