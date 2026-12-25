# Probe-09 active-video-entry instrumentation

INSTRUMENTATION-ONLY BEHAVIORAL DELTA. Accepted Probe-08 source/live ABI/config basis, VCCA/error-handling fixes, Probe-05 clock workaround and essential tracing retained unchanged. New disposable source/build/package; no accepted parent overwritten.

Two tiers: four-MMIO edge detector only in frame1/lines14..19, then exactly one first-overflow expansion. Fixed storage; deferred printing; no diagnostic writes, event clears, sleeps, clock/packet/PHY/timeout/FB behavior changes. Separate bounded clean upstream observations are timed explicitly.

Static audit plus independent review must pass, then actual module ELF ABI and full package validation. Fresh hardware baseline, continuous off-tablet logging and one exact-path MSM insertion only. After evidence preservation, report and STOP: no behavioral fix/rebuild/retry/unload/second reboot.

Unobservables remain explicit: electrical HS-active, ordinary packetizer progress and exact drain deadline. Conditional active-only negative bandwidth margin is not proof of actual insufficient rate.
