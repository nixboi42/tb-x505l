# C1_NOT_CAUSAL_AS_A_GROUP

User: “Image, brightness/backlight and smoothness all work as before.” New working subtraction baseline preserved. One reboot/one MSM insertion; no retry/unload/reload/C2 experiment/GPU work.

## Exact subtraction

- Deleted dsi/tbx_probe04_trace.h:192-slot buffered command/RCG/branch/DSI/PHY collector, four IRQ records, MMIO/nofault reads, timestamps, counters, atomic reservation/release-acquire publication, deferred flush, diagnostic GCC mapping/setup/cleanup, DMA-byte capture and buffered PLL callback.
- dsi/dsi_host.c: removed collector include/helper/calls/windows, command sequence and host collector-only fields, IRQ timestamp/sequence/recording, DMA diagnostic block, pre/post-kick/timeout snapshots and setup/PHY alias. Functional DMA writes/wmb/completion/200ms timeout, interrupt clear/mask/locks and command mutex unchanged.
- dsi/phy/dsi_phy_12nm.c: removed two buffered PLL callback calls only.
- dsi/phy/dsi_phy.h: removed callback prototype only.

Final delta c1-only_V2.patch:299 deletions/two blank-line additions in four files. Shared vco_hw field/assignment retained: first build exposed its use by compiled28nm PHY; corrected before any tablet access and failed build resumed after corrected static gates. Initial patch/receipts/build.log are preserved but superseded, not the deployment recipe.

C2 retained unchanged: sparse VCCA enabled/voltage log, direct PLL-lock/VCO log, power PM/rate/enable logs and their existing clock getters/timestamps, host-enable TBX06 snapshot/helper/counters. Conservative legacy error-clear bookkeeping/original OPP return assignment remain. No stock05/09/07 timing, functional VCCA/PM/OPP/error behavior, panel commands/waits, clock/DSI/packetization/regulator/DT change. No new delay/readback/barrier/retry/instrumentation.

Corrected exact-source/C1-only/C2/functional-call sequence/strict whitespace/diff-check gates PASS; binary collector absent/C2 present PASS; module-only Clang22.1.8/pahole1.31; AArch64/release7.1.3-msm89x7/this_module0x500/vermagic/KCFI/MODVERSIONS PASS locally and on tablet. Config unchanged. Source RELATED_SOURCE, not exact proven stock identity. Known-good UBWC/panel/DTB unchanged; complete package paths/count/modes/hashes verified, no Image/boot.img.

MSM SHA256 `c9dfab4435bbba089301a3df2d570089e3246fc9bcb0e093f7a00bd1e4326071`.

Package SHA256 `736f4e8f2599cbcae7ef4f67df37f66bc84210820abfc02ee49aeea8ef58a98e`.

## Single hardware result

Previous working boot evidence verified off-tablet before one guarded reboot. Fresh Stage-B baseline PASS before transfer and after deployment: reviewed DTB/blacklist/boot files/module-tree unchanged, MSM/UBWC/panel absent, simpledrm/card0 healthy, no stock probe. Kernel stream confirmed locally before loading.

Fresh boot `<UUID>`.

All five ordinary support operations rc0, exact-path UBWC rc0, panel rc0, MSM rc0. MSM start/end2026-10-05T19:31:54+03:00, uptime398.46..398.55. One attempted flag/insertion only. Native DRM initialized minor1; SSH remained usable. User confirms fully working image/brightness/backlight/smoothness.

13 retained C2 trace lines. VCCA enable ret0/enabled1/1,140,000uV. PLL lock ret0/STAT0x3, display VCO1,713,600,000Hz (earlier setup lock at1,003,200,000Hz is a separate initial phase). Power PM/rate/enable ret0; logged pixel71,400,000Hz and byte53,550,000Hz. Sparse host-enable powered1/enabled1, clocks0x47cf, lanes0x1f1f, PHYerr0x88888. These are retained sparse observations, not continuous validation.

Command RCG UPDATE, DMA/IRQ/DONE, full209 runtime packet count and removed FIFO/frame/MDP measurements UNKNOWN. No lost measurement recreated. No HS-timeout investigation. Full raw kernel/module/DRM/passive evidence and stream preserved locally.

Classification `C1_NOT_CAUSAL_AS_A_GROUP`: high confidence for this one tested boot. The buffered collector is not collectively required while C2 remains. Remaining primary causal set: C2 sparse VCCA/PLL/PHY/power observations and required shared support, with conservatively retained error-clear bookkeeping explicitly accounted for. No claim of an isolated mechanism or universal independence.

Working reconstruction: frozen independent Probe-12 source archive plus preserved post-PHY/SET_A/B1/provider subtractions plus c1-only_V2.patch. No additional experiment or fix designed. Stopped after evidence preservation.
