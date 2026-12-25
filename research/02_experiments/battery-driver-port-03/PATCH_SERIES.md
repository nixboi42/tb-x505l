# Patch series

Phase-B patch count: **0**, because required safety semantics blocked production edits. Existing Phase-A patch is preserved separately as patches/0001-qcom-battery-phase-a-common.patch, SHA2563a15c5d367a6410a15af3a26d944dd6efa6081d95bacb784461cd93aa70adad5. It was checked/applied against accepted baseline and committed only in the new worktree. The Phase-A worktree/index were not modified.

No empty or diagnostic-only patch is presented as a charger port. staging/ contains unchanged selected donor diagnostic inputs, not a patch. source/ is the reproduced Phase-A baseline, not new SMB5 source. No active or disabled DTS change was prepared.

Future architectural split remains provisional: scoped master/private provider support; SMB5 common/JEITA/flash/storm adaptation; PMI632 top-level driver and board safety guard. Keep existing Phase A separate and exclude active DT enablement. Exact split must follow the resolved ownership and thermal/USB event contracts.
