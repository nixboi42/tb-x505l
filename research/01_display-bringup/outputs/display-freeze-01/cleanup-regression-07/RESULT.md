# C2_NOT_CAUSAL_AS_A_GROUP

C2 removed: VCCA diagnostic getters/logging, PLL lock log, three host PM/rate/enable logs with diagnostic timestamps/rate getters, sparse host-enable DSI register snapshot and diagnostic counter/logger consumption/prototype. Four files, 40 deletions; functional calls and shared support retained. Static/build/ABI/package gates PASS; this_module=0x500.

MSM SHA256: 7f991c4092d7283920bf48e71b21e74501178d887b06b6a55b2a7963e6e8eb73

Package SHA256: 1a1acc2bac9ebe6a24393def85939cf864d043ec5a7e9ed443fe61b353e9c5e4

Boot: <UUID>. Interrupted transfer was complete and hashes matched. No additional reboot. Dependencies, UBWC, panel and single MSM insertion rc=0.

User: “Image, brightness/backlight and smoothness all work as before”. LCD, brightness/backlight and smoothness PASS. Touch excluded. Removed observability not replaced; unmeasured internal behavior remains UNKNOWN.

Remaining causal set: residual shared support / another remaining Probe-12-vs-clean behavioral difference. No further bisection, retry, unload, reboot, source fix or GPU work performed. Complete logs and passive state preserved; evidence SHA256 in EVIDENCE_SHA256.txt.
