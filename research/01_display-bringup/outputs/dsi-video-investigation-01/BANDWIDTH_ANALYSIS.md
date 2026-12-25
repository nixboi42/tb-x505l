# Line-level bandwidth: conditional headroom, not a proven rate defect

Reproducible arithmetic: analyze.py / CALCULATIONS.json. Rates below are the programmed divider-derived nominal pair, not independent frequency-counter measurements. Four lanes, byte53.55MHz/lane, bit428.4Mbps/lane, aggregate1.7136Gbps. Full line904/71.4MHz=12.661064us; active800/71.4MHz=11.204482us.

Available ideal aggregate bytes/line =4*53.55MHz*904/71.4MHz=**2712**. Per lane:678byte-clock slots. Active payload2400bytes,600slots/lane. Horizontal blanking104pixel clocks represents312aggregatebytes or78byte-clock slots/lane.

| Conditional active-line packet model | Required aggregate bytes | Spare of2712 | Spare / available | Available above requirement |
|---|---:|---:|---:|---:|
| RGB payload2400 + header4 + CRC2 only | 2406 | 306 | 11.2832% | 12.7182% |
| Above + one HSS short packet4 + one EoT4 | 2414 | 298 | 10.9882% | 12.3447% |
| Conservatively align RGB2406 to2408, HSS4, EoT4 | **2416** | **296** | **10.9145%** | **12.2517%** |
| Above + one extra sync4 + three empty long packets aligned8 each | 2444 | 268 | 9.8820% | 10.9656% |

Models are explicit assumptions, not captured packets. Empty long packets cost header+CRC6 rounded8 under the conservative alignment model. Real blank/null payloads or more bursts add cost. HSE/sync-pulse flags are clear; the extra-sync row is sensitivity analysis, not an assertion they are transmitted every active line. VSS/VSE overhead applies on vertical-event lines; vertical blanking has its own schedule.

For the2416model, packet transfer consumes604byte cycles/lane, leaving74cycles or**1.381886us/line** for all non-packet overhead. Let T be lane-unavailable HS entry/exit/clock transitions and P extra aggregate packet bytes beyond2416. Then:

`effective available = 2712 - 214.2 * T_us`

`required = 2416 + P`

`margin = (2712 - 214.2*T_us - 2416 - P) / 2712`

T=1us,P=0 leaves81.8bytes=3.0162% headroom; T>1.381886us exhausts this model's line budget. T=0,P=296 exactly exhausts it. The narrow active window supplies2400bytes, so RGB header+CRC already require blanking carry/buffering. A burst window shorter than the full line can fail despite the nominal10.9% full-line headroom.

BLLP/EOF_BLLP stops are enabled, horizontal HSA/HBP/HFP stops are not, and clock is noncontinuous. **This does not identify how often lanes/clock actually enter/leave HS.** The 12nm PHY programs timing bytes1b0b0c075090700b; their values alone are not a measured microsecond overhead or proof of one transition per line. Do not sum them as byte clocks without the encoding definition and actual transition count. Packetizer duty cycle, timer state and PHY handshake must be measured before claiming sufficient effective bandwidth.

Frame envelope3,568,992aggregatebytes versus3,072,000active payloadbytes. This average cannot excuse an overflowing active line. Rounded pixel and byte both rise0.0294204%, leaving the exact same2712bytes/line; common PLL spread-spectrum also preserves the ratio if both paths follow the shared VCO.

Conclusion: minimum packet traffic fits the full-line envelope with about10.9% spare capacity, but **actual required traffic, effective available time and actual margin are not determined**. No independently preserved stock bit-clock value was located. Increasing lane rate is therefore not yet evidence-supported. Changing the common VCO alone scales producer and consumer together and does not automatically increase bytes/line.
