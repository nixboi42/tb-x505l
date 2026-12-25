# Ordered engineering plan

## 1. Stage A — DTB-only isolation test, **NOT YET DONE**

On the tablet when available, first record actual `uname`, loaded modules, `/dev/dri`, live DT compatible/model and current boot/DTB source. Preserve an exact stock tablet DTB with SHA256 and a verified restoration route. Blacklist `msm` so native DRM cannot probe. Deploy **only** reviewed DTB SHA `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`; leave the known working Image and module tree untouched. Reboot once. Record SSH reachability, simpledrm/card0, `msm` unloaded, and decompile/inspect live expected DSI/panel/12 nm PHY nodes. If SSH or simpledrm fails, restore the saved stock DTB through the verified recovery route and stop. Do not infer Stage A success merely from a boot logo.

## 2. Stage B — module-only native probe, conditional on Stage A success

Use only the three reference module identities: `msm.ko` `af8baf...`, panel `785c643...`, UBWC `397959...` from `final-clang22-nobtf/`. Check target kernel release/vermagic, KCFI policy, dependencies and BTF assumptions against the *actual* installed tree before placement; save originals and document rollback. Regenerate module dependency metadata if appropriate. Load in a controlled order and capture complete pre/post dmesg, `/proc/modules`, DRM state, clocks, DSI IRQ/packet traces and pstore. Verify whether `ff 98 81 03` completed and whether `01 00` timed out. Observe actual panel image before calling display working. Do not deploy the failed c62ef full Image or associated instrumented msm module.

## 3. Resolve display failure

Correlate pclk RCG raw command/register state, `clk_set_rate` return handling, DSI DMA descriptor and `CMD_DMA_DONE` interrupt with the first failed transfer. Establish command ordinal from raw logs. If a source change is needed, build a coherent artifact family; a new Image requires matching modules/BTF base or an instrumentation design that leaves the Image untouched. Repeat controlled probe with a rollback plan.

## 4. Battery, then Venus

After stable boot/display, separately review and test the passive PMI632 monitor with read-only telemetry and charger policy untouched. For Venus, validate actual SMMU stream mapping and firmware request path, then test non-secure H.264 decode with captured V4L2/HFI logs. Do not describe either as working before those tests.
