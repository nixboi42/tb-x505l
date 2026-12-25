# Firmware

| Kernel request / installed path | SHA256 | Current load | Stock filename/path |
|---|---|---|---|
| qcom/a530_pm4.fw / /lib/firmware/qcom/a530_pm4.fw | 6419f35956ec7307af83723fedfba752520bacd8389eda0d0120e185e4cb1d3f | PASS at boot time 171.508465 | UNKNOWN; no PM4 blob found in inspected extracted filesystem |
| qcom/a530_pfp.fw / /lib/firmware/qcom/a530_pfp.fw | 7ab3cd917e1f875f6a8387f8bc5efcf11ce9c88542ef2fc3cbda7d4b7b163286 | PASS at boot time 171.509547 | UNKNOWN; no PFP blob found in inspected extracted filesystem |

Zap shader is not enabled; kernel explicitly uses SECVID_TRUST_CNTL instead. Related A5xx source shows the -ENODEV fallback, and hardware rendering succeeds. No missing Zap firmware blocker is established; no Zap filename was requested in logs. Do not stage speculative blobs.

a530v3_gpmu.fw2 exists but no current request or need is established. Venus video firmware failure and sensor fallback messages concern other devices and do not block this GPU test. No firmware changes were made.

Evidence: raw/01-live-inventory.txt (baseline/inventory), raw/02-live-details.txt (compositor/identity), raw/03-render-test.txt (concurrent kernel monitor and hardware test).
