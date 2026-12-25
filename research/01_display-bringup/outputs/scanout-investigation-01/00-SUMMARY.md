# Probe-05 pixel-scanout investigation

Decision: **A — INSTRUMENT SCANOUT ONLY**. No behavioral fix is justified yet. Keep the Probe-05 DSI OPP-retention workaround unchanged for the next separately authorized diagnostic run.

## Findings

- Original command-DMA failure remains solved: 211 successful transfers, including all 209 unchanged panel-init commands, display-on and brightness. Do not reopen packet-2/Software Reset, PHYERR 0x88888, or module-header theories.
- `sys_imageblit` tests the **FBINFO_VIRTFB metadata flag**, not virtual-address validity. It calls `pr_warn_once`, then still renders. Matching MSM fbdev source obtains a write-combined GEM vmap but does not set this flag. This explains the warning, not the black screen or SSH loss.
- Actual hardware is MDP5-family, revision 1.14 (`0x100e0000`), described by reviewed DT as `qcom,msm8937-mdp5`, `qcom,mdp5`. Actual Probe-05 implementation is **msm_dpu**, intentionally selected by this kernel's MDP5-to-DPU migration policy. It uses `dpu_msm8937_cfg`; do not instrument the unused legacy `mdp5_*` path or newer-generation DPU registers.
- Panel transport is four-lane RGB888 **burst video**, with non-continuous clock and low-power initialization commands. CTRL `0x1f7` proves VID_MODE_EN was set during early commands. It does **not** prove sustained pixel transmission. Post-panel DSI video activity and MDP fetch/scanout are unproven.
- There is **no Probe-05 vblank/frame timeout in the preserved host stream**. The bundled pre-reboot timeout records belong to Probe-04 boot `<UUID>`. They cannot be attributed to the fresh Probe-05 boot. Unretrieved later tablet logs may contain additional evidence, but their contents are unknown.
- GPU devfreq warnings concern frequency-transition statistics, not a demonstrated target-clock failure. They are independent of the display controller. First warning was already logged at 506.033412, before the framebuffer warning, not only afterward.
- SSH loss: **UNKNOWN**. No preserved panic/Oops/watchdog/stall, Wi-Fi failure or power-loss evidence explains it. An unreachable IP does not establish a whole-system hang.

Leading unresolved domains are MDP scanout through the DPU implementation, DSI video/pixel path, and DRM atomic/routing state. Framebuffer contents and vblank delivery remain plausible alternatives. No exact defect is proven.

## Evidence scope and provenance

Probe-05 boot: `<UUID>`.

Deployed MSM SHA256: `4dcaf1372f4a61b536324534298b1691e9c3a0af03df911f4b07a0ab7bfeeb24`; this_module `0x500`.

Reviewed DTB SHA256: `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`.

Immutable input bundle: `../native-stage-b-04-evidence.tar.gz`, SHA256 `12ae6d22008847239f3a65294af0d2ec3634529be52ce29004f92237255fd9fc`. Rehashed successfully; all **104/104** entries in the extracted input's EVIDENCE_SHA256SUMS verified. Original result files were not altered.

Main raw input: `../native-stage-b-04/kernel-live.log`, SHA256 `e4291add74c1bd0f9cdfd02e0606291dd8e58631b7d5a2cf67914997b93a3b88`: 822 lines, 778 TBX505X_TRACE lines, ending at 509.436657. Baseline/preflight contain pre-insertion dmesg; **full post-panel dmesg and DRM/sysfs snapshots were not retrieved**. Immediate tablet capture completion is recorded, but its contents are not available locally. A zero-byte failed tar retrieval is not evidence.

Read-only source snapshots are under `source-snapshot/`, copied from the actual Probe-05 disposable source. Git HEAD `57ea9b913b941efb86215f9997e13c8ad7172986`; tracked source-diff SHA256 remained `831b2121f2d6a9de20ffc85ccf275929492bad3bdd65f9332a2c184baced2880`. Custom MSM source is its build basis. Built-in fbdev/devfreq/DRM helpers remain **RELATED_SOURCE** to the live stock kernel, not instruction-exact proven identity. Their unique warning strings and observed behavior support the source correlation; the reports do not upgrade source identity.

This task performed offline reads and created investigation artifacts only. No tablet access, reboot, module operation, kernel-source edit, build, clock manipulation, DT edit or behavioral change occurred.

## Report map

See POST_PANEL_TIMELINE, SYS_IMAGEBLIT_ANALYSIS, DISPLAY_PIPELINE, PANEL_DSI_MODE, MODE_TIMING, DRM_STATE, VBLANK_ANALYSIS, DSI_VIDEO_STATE, MDP5_SCANOUT, FBDEV_ANALYSIS, GPU_DEVFREQ_ANALYSIS, SSH_LOSS_ANALYSIS and NEXT_EXPERIMENT. The last report ranks all requested failure domains and specifies the bounded next trace set. This is a design, not authorization to execute it.
