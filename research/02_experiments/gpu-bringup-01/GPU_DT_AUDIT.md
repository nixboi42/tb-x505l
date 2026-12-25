# GPU DT audit

NOT REQUIRED in this first pass: kernel GPU operation and hardware GLES work. Per requested phase 7 condition, no full current-versus-stock GPU DT audit or display DT re-audit was performed.

Identity-only observation: current compatible qcom,adreno-505.0 corresponds to configured chip ID 0x05000500. Stock collection includes both 504 and 505 variants; selected stock board mapping UNKNOWN. Audit classification UNKNOWN until that board match is established. This is not a concrete rendering blocker and does not justify a DT edit.

Live GPU properties and OPP bytes are preserved. reg=1c00000+40000, interrupt SPI 33 level-high; clock names and iommus tuple documented in other reports. No claim of MATCH across stock/current clocks, regulators, SID, firmware, memory regions or interconnects is made.

Evidence: raw/01-live-inventory.txt (baseline/inventory), raw/02-live-details.txt (compositor/identity), raw/03-render-test.txt (concurrent kernel monitor and hardware test).
