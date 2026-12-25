# Proposed logical series (design only)

No patch files were applied or generated as an implementation. This split keeps infrastructure, policy boundaries, drivers and DT/profile changes separately reviewable:

1. `0001-power-supply-qcom-add-smb5-qg-common-support.patch` — namespaced stock voter elections, used profile selector, explicit device peer/profile ownership and typed private data/control; current lifecycle APIs and module exports.
2. `0002-iio-adc-qcom-add-required-battery-raw-and-30k-support.patch` — narrowly scoped ADC5 provider capability and supplier conversion contract, retaining fault raw-code semantics; no forced modes or global battery supplier state.
3. `0003-power-supply-qcom-add-pmi632-smb5.patch` — SMB5/lib/master battery/JEITA/storm/required flash integration; current revid/IRQ/regulator/extcon/thermal and board routing adapters, validated limits and charge-enable gating. Large driver adaptation can be split further into import versus API/error-handling patches.
4. `0004-power-supply-qcom-add-qg-support.patch` — QG/SDAM/profile/interpolation/fg-alg adapters and standard reporting; separate optional observer contract from write-capable production path. UAPI/algorithm consumer prerequisites explicitly documented.
5. `0005-dt-bindings-power-supply-document-pmi632-smb5-qg.patch` — current typed resources/legacy property mapping, supplies/IO channels, immutable profiles and safety requirements; no invented fallback defaults.
6. `0006-arm64-dts-qcom-add-disabled-pmi632-charger-qg-nodes.patch` — exact resources/IRQ names with target labels, revid/IIO/NVMEM association; consumers disabled.
7. `0007-arm64-dts-lenovo-tbx505x-add-both-battery-profiles.patch` — both exact profiles/full LUTs,15%ID selector metadata and validated stock limits; no forced supplier/no enablement.

Driver logic remains separate from all profile-value additions. Common support precedes both modules; topology remains disabled through compilation and property/schema audit. Do not combine charger enablement, tuning or display/GPU changes with this series. Any future enablement is its own authorized, gated task.
