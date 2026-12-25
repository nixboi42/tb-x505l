# Horizontal blanking fallback

At fixed 71.4 MHz pixel and 428.4 Mbps lane, increasing HFP adds 3 aggregate byte-times per extra pixel. Three extra pixels add 42.017 ns / nine byte-times. This can test whether line scheduling can drain a small overhead deficit into extra blanking, assuming the panel accepts the timing.

It does not change instantaneous active RGB888 production or cure a disabled/stale HS clock at the first active pixel. A failure at line 17 of frame 1 may be entry/activation dominated. A blanking test would be useful only after that distinction is clarified.

Single-porch HFP changes htotal and refresh: `refresh=71.4e6/((904+delta)*1316)`. Pixel/lane can remain fixed, but refresh cannot simultaneously remain exactly fixed. Stock directly specifies HFP=46; no alternate porch tolerance was recovered.

No timing patch was created. The new stock match reduces priority of this fallback. It is not the final selected decision.
