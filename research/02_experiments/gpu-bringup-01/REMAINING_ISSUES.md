# Remaining issues and stop decision

First-pass classification GPU_ALREADY_WORKING; no concrete blocker identified. Stop further modification/testing, preserve known-good baseline. No patch proposed.

Nonblocking limits:

- Goodix touchscreen I/O errors appeared between initial inventory and the render test (uptime 1021–1024 s), before the workload began at 1075.88 s. Touch was outside this GPU/display validation scope; no touchscreen fix attempted.

- Physical silicon identity is not independently measured. Operational identity is configured 505/0x05000500/FD505; stock collection includes both 504 and 505, and selected board variant remains unresolved. Do not alter working DT based on marketing name alone.
- Exact IOMMU provider/context bank/SID for phandle 0x5a was not fully resolved; translated mapped GPU workload passed without logged faults.
- Historical full A5xx catalog entry and full exact module source were not recovered; related source snapshots retained. Runtime required firmware and GMEM are directly established.
- Stock source filename/path/hash for PM4/PFP remains unknown; installed blob hashes/load success verified. No copying needed.
- Four startup devfreq statistics warnings; dummy GPU regulators; no long-duration load/power validation. Devfreq perfection is secondary.
- Standalone kmscube not run. Already-running native Phoc/Phosh hardware GLES and active KMS provide equivalent integration evidence, with user confirmation. This is a short correctness pass, not exhaustive stress validation.
- Raw collection retains nonfatal missing modinfo/sysfs parameters, absent development headers, unsupported actual_brightness read, and unavailable tools. No hidden claim that every optional query succeeded.
- Display cleanup/layout mystery remains deferred. No DSI/panel/PHY investigation or edit performed.

Recommended next action: retain this exact working package/module. If desired later, define a bounded extended compositor/GPU stability test without changing the baseline; identity provenance and devfreq statistics can be separate investigations.

Evidence: raw/01-live-inventory.txt (baseline/inventory), raw/02-live-details.txt (compositor/identity), raw/03-render-test.txt (concurrent kernel monitor and hardware test).
