# Exact frozen Probe-12 cleanup-regression control result

**CLEANUP_REGRESSION_CONFIRMED** under the requested classification rule. Exact frozen Probe-12 reproduced a fully functional display after two blank clean boots. Display freeze/production reproducibility remains incomplete; no fix is implemented.

## Preservation and unchanged identities

Current failed clean boot<UUID> was confirmed/preserved read-only twice before reboot, including full dmesg/kernel journal, DRM/FB/KMS, cached backlight/PM, regulators/clocks, module/DTB hashes, boot ID/uptime. No actual_brightness getter, new DSI command, brightness retry, blank/unblank or unload occurred. Final pre-reboot snapshot SHA2568b10fb3ab11e56629399adb8b148e80d2b91025dea7ed2365af154801bf31008; earlier snapshot2a5dc718504f0e3139f8f762e7a800b08f0a0c3cabd3d48cd2e1d3fd68380748. The original two-boot failure bundle remains unchanged and reverified766ee963bc669d0187753e816c9eb5a82d586ce645ac7786bed9350daaeb7a30.

|Frozen artifact|Verified exact SHA256|
|---|---|
|Probe-12 package archive|d34987185c6aca20595d0945c10fbee766d723374b465a3867ed3a266587773e|
|MSM|fcd2837c7a01ccfbb4b1f246b486ea1ed05652b48dc13726cfedb9fc46da18ba|
|Panel|785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6|
|UBWC|397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953|
|DTB|4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d|

Archive members/manifest11/11/path count12/modes verified locally against frozen copies. Existing tablet frozen package/tools were reused **unchanged**, not mixed with clean modules, and manifest/live ABI repeated before reboot, after baseline and immediately before insertion. All modules AArch64/this_module0x500/vermagic7.1.3-msm89x7 SMP preempt mod_unload aarch64. MSM/panel init KCFI0x6fbb3035; UBWC library has no init entry. MSM241 KCFI IDs, MODVERSIONS disabled, deployment BTF absent with live CONFIG_DEBUG_INFO_BTF_MODULES enabled. Source identity remains RELATED_SOURCE. No rebuild occurred.

## Exact static comparison

Full frozen archive93,829 regular source files checked against preserved Git base: exactly17 tracked modifications and7 untracked files. Exact nine saved clean source blobs plus base reproduce recorded clean tree27ecaa447ad0c63f767b4fe8d53be9663b4a5667; this was not merely review of intended patches. Full source/header/untracked unified diffs and semantic classifications are preserved. WSL unavailable: no new inspection of the live WSL checkout is claimed. Prior exact clean tree/build provenance and independently checked preserved files are the comparison basis.

Functional panel/DTS/UBWC, PHY register writes/waits/barriers, OPP retention, runtime-PM and clock ordering/error handling remain unchanged on target. Removed diagnostic code nevertheless performs execution delays, ordered MMIO, kprobe synchronization, IRQ-side observations, hrtimer/workqueue activity and FB reservation locking. The new production board guard changes other-board errors, not this target. No missing intended functional clock/PHY/panel fix was identified.

## Single control boot and results

Fresh control boot `<UUID>`. Exactly one authorized reboot and one MSM insertion. Reviewed DTB/blacklist/simpledrm/card0/absent modules/unchanged boot files/module tree PASS; independent SSH stability PASS. Off-tablet kernel-follow marker was seen before any module loading. Ordinary support dependencies individually checked; exact frozen UBWC→panel→MSM insertion return codes all0. MSM start/end2026-10-05T16:49:30+03:00, uptime173.14→173.25. Native DRM/card1 and msmdrmfb initialize.

- LCD: user confirms **fully functional display and brightness, can turn off backlight as well**. Initially **brightness visibly lowered, smoother display**; no claim of normal initial brightness or exact percentage. See SCREEN_OBSERVATION.md.
- Panel initialization: all209 stock type/payload commands observed successful. Ordinary brightness `51 00 28` interleaves at seq202; final analyzer separates this from the209 init commands. The initial strict first209-record comparison was false because of that extra transaction, not altered panel data. Initial analysis retained unchanged; corrected complete extraction in CONTROL_PANEL_INIT_209.json.
- Final continuous trace lines1170. All logged packet results succeed in the retained stream.
- Early FIFO: no logged/sampled overflow in142 coarse FIFO observations; fine sampler had0 records and stopped after line18 before acquiring its requested window. Therefore absence **at exact line17** is not directly resampled/proven on this boot. No whole-boot/indefinite absence claim.
- MDP: maximum sampled underruns0; no logged MDP underrun. Interface counters progress through first frames and user independently confirms visible image.
- PLL: locked in all71 video-control samples; operational lock traceSTAT0=3 atVCO1713.6MHz. Pixel/byte RCG UPDATE clear in all acquired controls. PHY readback85/49/07 correct; phyerr88888 remains a comparison observation.
- Clocks: enabled VCO1713.6MHz,pixel71.4MHz,byte53.55MHz in exposed CCF summaries; DSI/DPU/PHY runtime active; SSH usable. These are nominal/readback rates, not electrical measurements.
- HS timeout: PRESENT in later bounded video samples, unchanged known residual and non-blocking for this visible success. No investigation/fix performed.
- Agent-injected display operations after insertion: NONE. User reports ordinary brightness/backlight control; no agent reproducibility/blanking matrix. Goodix and GPU work not started.

## Startup timing and stock evidence

Original Probe-12 embedded event intervals: sleep-out→next panel command61.392ms; display-on→interface-start11.525ms; host-enable→interface-start237.109ms. Positive control intervals63.104ms,11.536ms,235.731ms respectively. Clean equivalents UNKNOWN because traces were absent; DRM initialization timestamps cannot substitute. Exact prepare/reset/VCCA/PLL event intervals are not inferable by mixing deferred journal timestamps with embedded nanoseconds.

Stock120/60/10ms init waits and physical reset1/1/10ms remain in identical panel source. No missing command wait proven. Stock separately encodes1ms post-init delay; closest code parses it, but complete execution phase is not proven and Linux already waits10–11ms after display-on. This shared implementation discrepancy is not a proven clean-only missing delay. PHY explicit waits/polls/barriers remain identical; no new05/09/07 change is permitted or made.

## Ranking, next experiment and stop

Top five: (1) post-PHY readback/latency, (2) pre-interface readback/ordering, (3) per-command logging/kprobe synchronization, (4) early timer/IRQ/deferred work, (5) FB locking/sampling. Individual strengths MEDIUM/MEDIUM/MEDIUM/WEAK-to-MEDIUM/WEAK; none individually proven. Initial source/function equivalence does not imply timing equivalence. Nondeterministic/environmental startup is not exhaustively ruled out by one positive control.

ONE recommended future experiment: exact-Probe-12-based reduction of only the post-PHY-enable analog/status/timing readback/logging group, retaining every functional write/wait and other diagnostic behavior. Not implemented/built/deployed here; requires review/new authorization. No speculative delay is added.

All evidence saved off-tablet and logger sealed. Current working control boot left untouched with frozen modules loaded. No second experiment/reboot/unload/reload, source patch, rebuild, clock/DT manipulation or GPU work. See REMOVED_BEHAVIOR_RANKING.md and STOP checkpoint. Bundle checksum is in the external archive SHA256 sidecar/receipt; reports avoid a self-referential bundle hash.
