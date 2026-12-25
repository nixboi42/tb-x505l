# First clean hardware validation

Overall result: **FAILED after initial display success**

- Pre-reboot Probe-12 boot: `<UUID>`
- Fresh clean-test boot: `<UUID>`
- Fresh Stage-B baseline: PASS
- On-tablet package/ABI/preflight: PASS
- Clean UBWC insertion: rc 0
- Clean panel insertion: rc 0
- Clean MSM insertion: rc 0 at uptime 429.93--430.01 s
- Native DRM: initialized on card1 with `msmdrmfb`
- SSH: remained usable
- User insertion observation: “all fine”

Before the functional tests, standard kernel logs contained no FIFO overflow,
FIFO underflow, MDP underrun, PLL-unlock, RCG-busy, or timeout message. Clock
summary reported the expected stable rates: VCO 1,713,600,000 Hz, pixel
71,400,000 Hz, and byte 53,550,000 Hz. `devmem` was unavailable, so this is a
log/clock validation rather than a raw post-clean DSI FIFO-register read.

The bounded framebuffer blank and unblank commands completed. The user
confirmed the image returned cleanly. The subsequent direct brightness change
from 40 to 20 returned nonzero before any value-change confirmation, so it was
not retried. The later restore write was never reached.

The user then reported that touch was not working. The first preserved Goodix
failure was:

`[ 639.564331] Goodix-TS 0-005d: Error writing 1 bytes to 0x814e: -5`

Based on the boot uptime/wall-clock correlation, Goodix errors began about 16
seconds before the blank/unblank test. No touch operation was performed by the
test. Therefore blank/unblank did not initiate the touchscreen failure.

The known later DSI HS-timeout flag was not investigated or modified. The
clean binary contains no temporary reader, and `devmem` was unavailable, so
that raw flag was not independently sampled in this run.

Failure handling complied with the requested rule: evidence was preserved and
there was no brightness retry, module unload/reload, source change, new trace,
or subsequent reboot.
