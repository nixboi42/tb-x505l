# PROVIDER_PROBES_NOT_CAUSAL_AS_A_GROUP

The single authorized provider-probe subtraction test reproduced the working display. User reported “Fully functional”, then “exactly as before” when asked to confirm brightness/backlight control and smoothness. Touch is not a criterion. No new frame-time measurement was performed; previous16.67ms was a user observation.

New canonical working baseline: frozen Probe-12 minus post-PHY group minus SET_A minus B1 minus B2-PROBE. B2-SNAPSHOT and shared support remain. Previous artifacts/source/result archives are untouched. NEW_WORKING_SUBTRACTION_BASELINE.json preserves reconstruction and exact identities.

## Removed targets and probe-only support

Eight targets removed:

1. update_config
2. clk_pixel_set_rate
3. clk_byte2_set_rate
4. clk_byte2_determine_rate
5. clk_pixel_determine_rate
6. clk_rcg2_configure
7. regmap_read
8. regmap_mmio_write

Removed kprobes include and probe-only constants/ABI assertions; tbx04_call instance data and update pointer; kind enum/probe type/constructor/eight global objects; tbx04_entry/return; registration/unregistration; tbx04_arm and begin/end enable/disable calls; provider-record flush branch; registration/window/missed/success-ready logs and probe-only locals. Provider handler RCG reads, bounded core/name/request reads, timestamps/counters and return records disappear with those callbacks. No snapshot-only read is removed.

Exact diff is provider-probes-only.patch: one header,177 deletions/3 insertions. Additions only replace probe-only locals with int ret and replace the removed provider alternative with an unconditional scope brace; no new call/read/write/barrier/delay. Functional provider source unchanged. PROVIDER_PROBE_AUDIT.md records all eight targets, handlers, frequency limits, buffer/field use, framework synchronization and complete split.

The group is not “just observation”: matching local arm64 kprobe source shows breakpoint text patching/stop_machine_cpuslocked, kprobe_mutex, per-CPU trap state, exception/return-hook execution and additional provider callback latency/reads. Removal includes those framework execution effects. They were not individually isolated, and this successful subtraction does not measure their delay or prove they never matter.

## Exact retained B2-SNAPSHOT behavior

Byte-identical tbx04_word/on/reserve/core/rcg/snapshot/irq, PLL callback and DMA capture bodies. First-two transfer begin/end gating and boundary snapshots remain, except removed probe arm calls. Same source callsites/windows, GCC mapping/resource/node validation, host publication/devm cleanup, rates/parent/count nofault reads and PM counter. Same event/IRQ layouts,192-slot process buffer/four-slot IRQ buffer, owner/window/order/drop state, snapshot and IRQ log statements, packet2/error flush trigger and summary.

Synchronous reads retained: pixel CMD/CFG/M/N/D at GCC4d000..010; byte CMD/CFG4d044/048; six CBCRs4d084/094/098/07c/080/088; seven PHY registers3e0/3f0/3f8/3e8/060/2e8/048;11 DSI registers; cached CCF pixel/byte/escape/parent/VCO rates, prepare/enable counts, PM count. Existing bounded DMA-byte copy and post-ack IRQ DSI/PLL reads remain. Sparse VCCA enabled/voltage observations, PLL lock/VCO logs, power PM/rate/enable logs and host-enable TBX06 state remain.

Shared support retained: host layout, sequence/IRQ timestamps, DMA/GCC/PHY fields, owner READ_ONCE/WRITE_ONCE, existing cmd_mutex/intr_lock, atomic IRQ reservation and PM count, release/acquire publication, functional DMA barrier/completion. Event fields that were also provider telemetry are preserved because DMA/PLL use parts of them and layout cleanup is not the experiment. Legacy error-clear counters remain unchanged. No replacement provider/B1/SET_A telemetry added.

No change to stock PHY timings05/09/07, VCCA fix, functional PM/error handling, Probe-05 OPP retention and shutdown vote removal, panel commands/waits, video mode, packetization, clocks or DT.

## Static/build/package gates

93,829 regular source files and100 symlinks/modes checked against independently frozen source plus all prior subtractions. Before: exact canonical working source and MSM match. After: only tracing header changed; host/PHY/all other files identical. Independent allowed-block reconstruction and retained-function/body/structure equality pass; git diff --check and strict patch whitespace check pass. Local WSL startup failure occurred before copy began; checked no new directory, then resumed once successfully. No tablet action during static/build gates.

Clang22.1.8/pahole1.31, separate source/build/objects-subtract05, module-only, unchanged config, no stripping. ABI PASS locally and on tablet: AArch64, release7.1.3-msm89x7, this_module0x500, vermagic `7.1.3-msm89x7 SMP preempt mod_unload aarch64`, KCFI init0x6fbb3035 and241 type IDs, MODVERSIONS disabled both sides. Deployment BTF absent as in successful baseline; configured BTF_MODULES preserves layout. Source relationship RELATED_SOURCE, not exact proven live-stock source identity.

- MSM SHA256: `80c8db455ddb8f2f94ad6d5c90076835a59d73e50baf5c35b2daeae11276bb81`
- Package SHA256: `410f15ac6029e535cbda990a0401084291e0405c35a59bd3e3d3df6bec1809d7`
- Config SHA256: `64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803`
- Header SHA256: `d5eceb8f93038a98533e826f76dfe925666695e1e80d67446889b10e47d6a6f4`

Binary gate confirms no provider-probe callback/object/update/arm symbols or kprobe API imports, and no provider/hook/B1 log strings; snapshot buffers/helper/exported PLL callback, IRQ log and sparse power/PHY/VCCA strings remain. Known-good UBWC/panel/reviewed DTB reused byte-identically. Complete manifest/path/count/mode/hash checks passed; no Image/boot.img.

## One fresh boot and one MSM insertion

Prior successful boot <UUID> and complete existing journal/dmesg/state preserved off-tablet before reboot; PRE_REBOOT_GATE.md records hashes. Early host verification occurred while capture was still in flight; no reboot until completed rc0/end-marker and tar/boot/RC checks passed.

Exactly one clean reboot. Fresh boot `<UUID>`. Stage-B baseline PASS before transfer and again after deployment: expected kernel/architecture, reviewed DTB, exact modprobe blacklist/no kernel blacklist, MSM/UBWC/panel absent, simpledrm/card0 active, no stock MSM probe, boot files and module-tree hashes unchanged.

Host continuous journal stream confirmed by marker before any custom insertion. Stock support operations drm_exec/drm_gpuvm/gpu-sched/mdt_loader/drm_display_helper all rc0, with MSM/UBWC absence guards. Exact-path known-good UBWC rc0, panel rc0, new MSM rc0. MSM start/end18:58:14+03:00 on2026-10-05; uptime249.12..249.21. One attempted flag/one insertion only. Native DRM initialized on minor1. No unload/reload/retry or second reboot; SSH remains usable.

## Retained observations and limits

108 TBX505X_TRACE lines; no removed provider/hook/B1/SET_A/post-PHY telemetry.46 snapshot records, dropped0, two IRQ records. All48 retained lock fields are1. VCCA enable ret0, enabled1, voltage1,140,000uV. Power PM/rate/enable ret0. Pixel71.4MHz, byte53.55MHz, VCO CCF1.7136GHz, escape19.2MHz during captured command phases. Rates are CCF-visible/cached plus raw register context, not a new frequency-counter measurement.

All46 pixel UPDATE and46 byte UPDATE samples are0. Pixel CMD0/CFG0x100/M1/N0xff/D0xff; byte CMD0/CFG0x101. Pixel/byte/escape CBCR0x1, enable1/off0 in command snapshots. No new provider execution returns/poll/write counts exist: UNKNOWN, intentionally removed. Do not infer zero provider failures from absent telemetry.

First two transfer exits ret8/ret4. Both IRQ records raw0xa220aa03, DONE1/mask1, post-ack0xa220aa02, CMD_PCLK_ACTIVE1, PLLSTAT0x13/lock1. Full209-command runtime count UNKNOWN because B1 logs were removed; verified sequence remains unchanged in source. Working image is user evidence, not a regenerated packet audit.

FIFO early-video overflow, MDP underrun sampled state and frame progression UNKNOWN after SET_A removal. Existing normal kernel logs preserved with no explicit BUG/Oops/panic/overflow/underrun/DMA-failure report found; absence of a warning is not a hardware-counter proof. Sparse host-enable timeout fields0; no later-HS-timeout investigation/fix. PHY error0x88888 remains comparison context only.

Final passive state cached brightness325/4095, bl_power4, zero active clock references with cached rate tree still71.4/53.55/1713.6MHz. This follows normal off/on/off power transitions in retained traces and user-confirmed functioning backlight controls; it is not asserted to be an active-on measurement or a new startup failure. Agent did not write brightness/blank state or read actual_brightness/DCS getters. No extra control tests requested.

## Informational GPU snapshot only

After user's working-display report, captured only ls -l /dev/dri and existing dmesg matches. card1 and renderD128 present. Logs include GPU IOMMU group1, Adreno dummy vdd/vddcx regulators, loaded qcom/a530_pm4.fw and a530_pfp.fw, and devfreq transition-information warnings. This does not validate GPU workloads/rendering. No workload, install, compositor/source/DT change or GPU bring-up. GPU_SNAPSHOT.txt preserves raw output.

## Decision and proposed next split only

`PROVIDER_PROBES_NOT_CAUSAL_AS_A_GROUP`: high confidence for this audited group subtraction in one fresh tested boot. All eight provider probes and required framework effects are not collectively required for successful display while B2-SNAPSHOT remains. Cross-group interactions and specific cause remain unresolved; do not conclude any isolated race/fix.

Primary search set now B2-SNAPSHOT, sparse power/PHY observations and shared support. New working baseline preserved independently as frozen source archive plus prior post-PHY/SET_A/B1 patches plus provider-probes-only.patch.

Proposed next split: buffered first-two-command synchronous RCG/CBCR/DSI/DMA/IRQ snapshots and collector support (including its PLL snapshot callback) versus sparse VCCA/PLL/PHY/power direct observations. Audit shared support first; no chosen fix, arbitrary delay, new patch or next experiment implemented here.

Stopped after evidence preservation. No B2-SNAPSHOT removal, complementary test, retry/reboot/unload/reload, delay/barrier/readback addition, production-tree change or GPU bring-up.
