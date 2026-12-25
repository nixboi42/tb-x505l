# BISECTION_WORKING

User observation: “all works just as before”, in response to the explicit image/brightness/backlight-off-on/smoothness question. Thus SET_A is unnecessary as a whole in this tested boot. SET_B is the retained leading causal search half, subject to interactions and nondeterminism; this does not prove each A operation is universally harmless.

## Baseline and exact subtraction

Canonical incoming working baseline: Probe-12 minus post-PHY-enable readback/logging, MSM SHA256 `283bd8194f407cd1cd0f5d54e67b952ec98579f0af0907bd508fc993080ca268`, package `6bd2f514857df9c11d1808f833afba8376085a82223d4fce47efdb30609ca928`, verified prior evidence `df332eb5975e70ea454d666fb3575a77f62b8b4b88f9e94e8435c818ea26b52e`, working boot `<UUID>`.

Before subtraction, full-source gate verified 93,829 regular files and 100 symlink targets against the preserved working source identity. Only nine implementation files differ afterward; no post-PHY operation was restored. Exact diff: 383 deleted lines, two inserted lines. Insertions preserve the same PM get and original generated imageblit callback without diagnostic wrapper. Panel, DT, UBWC, PHY, VCCA, OPP retention, PM/clock error handling, timeouts, packetization, DMA/IRQ functional behavior and all SET_B source remain unchanged.

Complete remaining group audit and weighting: `REMAINING_BEHAVIOR_GROUPS.md`. Actual current-working-versus-failed-clean comparison: `WORKING_SUBTRACT02_VS_CLEAN.patch` (20 differing paths, including non-executable headers/comments/prototypes and target-equivalent board guard difference). This experiment did not import the clean PHY guard or helper rename.

SET_A removed: pre-interface/DPU/INTF/CTL/SSPP readback and deferred logging; video sampler prepare/start/vsync/stop/release, hrtimer/IRQ/raw-spinlock/workqueue activity; four host sampler readers; atomic state/GEM/FB sampling and reservation locks; imageblit memory sampling; sparse DPU/MDSS IRQ and commit-PM logging. Functional timing-enable, locks, IRQ clears/masks/traversal, routing and rendering callbacks are retained. Dormant uncompiled sampling headers remain on disk without executable consumers.

SET_B retained: high-frequency synchronous per-command transfer/packet/IRQ/DMA/clock logs; first-two-command provider snapshots and eight kretprobe registration/window/synchronization operations; diagnostic GCC mapping; sparse power/host-enable/VCCA/PLL observations; shared deferred logger/counters. No diagnostic-held PM/clock vote was found. This is an execution-phase/impact partition, not a measured exact 50% CPU-time split.

## Build / ABI / deployment

- New MSM SHA256: `0b15bb6567a51f622f28dc2cf0a65cb1d87d19010746fd31230d5838e0ea9541`.
- New package SHA256: `62a40e3812716d58b66a9dbd5bcde3117a868bf104d6c544ad4df4aa23421144`.
- Exact SET_A patch SHA256: `fb72ae239a948bf9cd989cab137496f8cc57a239e0bf4bd400c031c685d6d594`.
- Module-only build: Clang 22.1.8, pahole 1.31; unchanged frozen config SHA256 `64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803`.
- AArch64; kernelrelease/vermagic `7.1.3-msm89x7`; this_module `0x500`; KCFI init `0x6fbb3035`, 241 KCFI type IDs; MODVERSIONS disabled; deployment BTF absent as before (vmlinux unavailable). Source relationship remains RELATED_SOURCE.
- Frozen UBWC/panel/reviewed DTB reused byte-identically; no unrelated component rebuilt or deployed.
- Static, diff, package, built and deployed ABI gates passed. Binary symbol check confirms SET_A runtime helpers absent, SET_B providers and original drawing callbacks present. An inline shell quoting error in the first auxiliary binary-check command was preserved and superseded by `BINARY_REVIEW_CORRECTED.txt` from the explicit script, before any hardware action. No failed gate was bypassed.

## Exactly one hardware test

Working boot logs/full state preserved off-tablet before one reboot. Fresh boot ID `<UUID>`. Fresh Stage-B baseline passed before transfer and again after deployment: reviewed DTB, blacklist and boot/kernel/initramfs/module-tree invariants unchanged; MSM/UBWC/panel absent; simpledrm/card0 active. Host kernel logging confirmed with marker before loading.

Five ordinary support dependency operations RC=0 each. Exact-path known-good UBWC RC=0, panel RC=0, modified MSM RC=0. Exactly one MSM attempt; start/end `2026-10-05T17:55:37+03:00`, with uptime and one-shot flag in preserved state. No module unload/reload, second reboot, complementary subtraction or retry occurred.

User confirms full prior functionality, brightness/backlight control and smooth output. Initial passive cached brightness 482/4095 with bl_power=0; final cached 1188/4095 with bl_power=4 after user control activity. These are software values, not inferred visual percentages. Ordinary brightness packets and panel-off/re-enable events are captured; no agent-injected brightness/blanking operation or actual_brightness getter was used. Panel power cycling from requested user control observations is not a second module insertion.

## Available evidence and deliberate measurement gaps

- Continuous retained trace count: 1,317. All 209 stock initialization commands matched/succeeded; no traced packet failure. Extra ordinary brightness transactions are separated from the stock subsequence.
- Native MSM DRM initialized on minor1; initial standard DRM state has CRTC active=1/enable=1, configured 800x1280 mode. Image success is established by the user, not inferred solely from DRM state.
- No FIFO overflow in 54 retained command/power snapshots. No early-video/line17 FIFO measurement survives: UNKNOWN, not claimed absent.
- MDP underrun count/frame progression/interface-enable timestamp: UNKNOWN after SET_A removal. No normal kernel underrun/FIFO-overflow/vblank-timeout/fatal warning was found in the continuous stream; this is not equivalent to a sampled zero counter.
- PLL locked in 48 retained detailed samples and later re-enable lock log. Initial active CCF rates: VCO1713.6 MHz, pixel71.4 MHz, byte53.55 MHz, escape19.2 MHz. Pixel/byte RCG UPDATE clear in 46 retained samples each. These are command-phase measurements, not replacement active-video sampling.
- HS timeout flag absent in retained command/power snapshots; later early-video HS status UNKNOWN because its sampler was removed. No investigation/fix of the known non-blocking HS flag was performed.
- Standard framebuffer sys_imageblit and devfreq notices are retained in raw evidence; no display/GPU fix inferred from them. SSH remained usable through final capture.

## New working baseline and next split — NOT RUN

Preserve Probe-12 minus post-PHY group minus SET_A as the new working subtraction baseline, reconstructed from the independent frozen full-source archive plus the two preserved exact subtraction patches. Preserve configuration, source receipts, built MSM, deployment package, observations and all evidence. Original/frozen/clean/previous-working artifacts are untouched.

Under the bisection model, focus next on SET_B. Proposed next approximately balanced phase split: ordinary high-frequency per-command/packet/IRQ printing and extra first-three-command DSI log-argument readbacks versus first-two provider kprobes/buffered provider snapshots plus sparse PHY/power observations. Preserve shared sequence bookkeeping required by surviving probes and functional OPP/PM operations. Invocation count alone cannot quantify exact impact; review dependencies before a new test. This is a proposal only; no patch/build/hardware action for it was performed.

Confidence HIGH that SET_A was not required in this tested boot, MODERATE that the clean-build masking mechanism is confined to SET_B across all boots/combinations. No claim that every removed member is harmless or that interactions are excluded. Stop after evidence preservation; no GPU workloads, GPU-specific module loading, compositor changes or GPU bring-up.

Evidence archive SHA256 is in `EVIDENCE_SHA256.txt`, outside the bundled manifest to avoid a circular hash.
