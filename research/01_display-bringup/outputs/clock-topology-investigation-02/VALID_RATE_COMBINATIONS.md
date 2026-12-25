# Source-supported independent-rate plans

The retained `enumerate-rates.py`, `PIXEL_PLANS.tsv`, `RATE_COMBINATIONS.tsv`, `GCC_HID_RATES.tsv` and `RATE_METRICS.json` are reproducible offline arithmetic evidence. They are not hardware test packages.

Scope: all 208 current-driver VCO steps 1003.2–1996.8 MHz; post and GP powers 1/2/4/8/16/32; pixel divisor 1..8; all seven exact GCC pixel fractions; all 32 raw byte HID encodings. Pixel HID stays bypass. Acceptance uses the actual GCC **parent** tolerance of 100 kHz for the DRM nominal 71,379,000 Hz, not an invented global ±100 kHz output tolerance. Current DRM truncation differs from stock's exact nominal 71,379,840 Hz.

Result: 19 pixel plans, 3040 combined rows, 30 byte parents, 960 HID rows. The physical-lane filter is the primary HSFREQRANGE lookup domain, not a safety certification. Post `/2` rows have the getter inconsistency caveat. Pixel divisors above eight are excluded because the active primary CCF representation does not certify them, despite the stale wide diagram. Tables are exhaustive only within these stated source constraints.

| Plan | VCO MHz | Byte post/final | GP/pixel divisor | GCC pixel | Pixel MHz | Byte MHz | Physical lane Mbps | Headroom | Status |
|---|---:|---|---|---|---:|---:|---:|---:|---|
| Accepted | 1713.6 | 8/4 | 4/6 | 1/1 | 71.4 | 53.55 | 428.4 | 0% | Historical Probe-10 |
| Smallest exact-pixel increase on accepted grid | 1142.4 | 4/4 | 2/8 | 1/1 | 71.4 | 71.4 | 571.2 | 33.33% | Source/arithmetic only |
| Equivalent exact-pixel plan | 1142.4 | 4/4 | 4/4 | 1/1 | 71.4 | 71.4 | 571.2 | 33.33% | Source/arithmetic only |
| Closest under 500 on accepted grid | 1996.8 | 8/4 | 4/7 | 1/1 | 71.314285 | 62.4 | 499.2 | 16.53% | Slight pixel/refresh change; not exact control |
| Same VCO/pixel path | 1713.6 | 4/4 | 4/6 | 1/1 | 71.4 | 107.1 | 856.8 | 100% | Large analog/panel change |
| Off-grid reference candidate | 1999.2 | 8/4 | 4/7 | 1/1 | 71.4 | 62.475 | 499.8 | 16.67% | Accepted quantizer rejects; SSC fraction/recalc unvalidated |

Thus no +2–5% independent physical lane increase preserving exact 71.4 MHz emerges from the bounded accepted-grid model. Higher arithmetic options exist but cannot be called safe. Panel maximum, measured stock serial rate and shared-parent programming coherence remain unknown. Off-grid 1999.2 MHz is not a valid accepted-driver plan today.

Stock integration: the nominal DT-derived serial request is approximately the accepted rate, not 500 Mbps. No authoritative stock clock value justifies selecting higher rows. A direct data-lane timing transcription defect now takes priority; final decision is COPY_STOCK_PHY_TIMING_TEST. The rate enumeration is retained as correct bounded arithmetic, not discarded or deployed.
