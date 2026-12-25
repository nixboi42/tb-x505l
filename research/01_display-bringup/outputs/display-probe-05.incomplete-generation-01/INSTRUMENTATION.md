# Probe-04 instrumentation

Probe-04 observes DSI0 packets 1 and 2 with deterministic sequence/window/order markers.

Direct snapshots cover transfer, prepare/PM, byte OPP, pixel restore, individual enables, encoded DMA bytes, pre/post kick, completion/timeout, restore/OPP drop, branch CBCRs, pixel and byte RCG state, DSI command state, PLL/PHY state, cached CCF rates and refcounts.

Eight disabled-at-registration kretprobes observe `update_config`, pixel/byte set-rate and determine-rate providers, `clk_rcg2_configure`, matching `regmap_read`, and matching `regmap_mmio_write`. They are armed only during each transfer and disabled between packets. Provider return codes and records are deferred to a fixed buffer and printed after the experiment window.

`update_config` records pre/post CMD/CFG/M/N/D, signed return, total matching `regmap_read` entries, first/second read returns and final CMD state. It does not print individual polls. The regmap write hook records whether the matching UPDATE write callback was reached.

Limitations: kprobe/MMIO observation has bounded timing cost; raw snapshots are not atomic; software cached counts/rates are observational; failure/overflow/missed counters invalidate completeness. See `INSTRUMENTATION_SIDE_EFFECT_AUDIT.md`.
