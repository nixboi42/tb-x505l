# POST_PHY_GROUP_NOT_CAUSAL

Exactly one subtraction experiment, on fresh boot `<UUID>`. The user reports: “all seems functional”, then “yes, exactly as before removal. backlight fully working, as well as smooth display 60hz”. The perceived smoothness/60 Hz is a user observation; the configured mode also reports 60 Hz. The agent did not inject brightness or blank/unblank tests.

## Isolation and identities

The working frozen Probe-12 source was compared before copying: 93,829 regular files and 100 symlink targets matched. After subtraction exactly one file differs, with only two complete post-PHY `dev_info` statements deleted. See `post-phy-only.patch`, `POST_PHY_GROUP.md`, and both full-source comparison receipts. All other Probe-12 instrumentation and functional behavior remain intact; no clean-tree behavior was imported.

- Baseline independent full-source archive: `a5b0d624e5d37f493f7099980997f81124b6fe63fef2dfb3deb20f4771bb84e2`.
- Baseline MSM: `fcd2837c7a01ccfbb4b1f246b486ea1ed05652b48dc13726cfedb9fc46da18ba`.
- Baseline package: `d34987185c6aca20595d0945c10fbee766d723374b465a3867ed3a266587773e`.
- New MSM: `283bd8194f407cd1cd0f5d54e67b952ec98579f0af0907bd508fc993080ca268`.
- New package: `6bd2f514857df9c11d1808f833afba8376085a82223d4fce47efdb30609ca928`.
- New PHY source: `083915a335a44b33dabea2354cc07315a00bcb23daac7170ce4fb76e6a38ae38`.

Removed from `dsi_12nm_phy_enable`, original lines 623–632 in `drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c`: two logging calls and six MMIO reads (`DSIPHY_STAT0`, `DSIPHY_CTRL0`, `DSIPHY_SYS_CTRL`, `HSTX_DATALANE_HS0STATE_TIM_CTRL`, `HSTX_DATALANE_TRAILSTATE_TIM_CTRL`, `HSTX_DATALANE_REQSTATE_TIM_CTRL`). No explicit timestamp, barrier, write, wait, delay, or helper snapshot was removed. The preceding `wmb()` remains. Execution-time reduction is UNKNOWN: existing instrumentation does not bracket the removed group, and differences in whole-startup durations cannot isolate its cost.

## Gates and operations

Static review/diff checks, build, package and deployed ABI gates passed. Clang 22.1.8, pahole 1.31, unchanged frozen config. AArch64; kernelrelease/vermagic 7.1.3-msm89x7; `.gnu.linkonce.this_module=0x500`; KCFI init type `0x6fbb3035`, 241 KCFI type IDs; MODVERSIONS disabled. Deployment BTF absent because vmlinux was unavailable, matching Probe-12. Source identity remains RELATED_SOURCE.

The working boot `<UUID>` was preserved off-tablet first. One clean reboot was performed. Reviewed DTB, kernel/initramfs/extlinux and installed module-tree invariants passed; custom/stock MSM, UBWC and panel absent; simpledrm/card0 healthy. No boot configuration or installed module was changed.

Continuous off-tablet kernel logging was confirmed by a locally received pre-probe marker. Ordinary dependencies loaded individually with MSM/UBWC absence checked after each. Dependency RCs all 0. Frozen UBWC RC=0; frozen panel RC=0; modified MSM RC=0, exactly one exact-path insertion. MSM insertion started and ended at `2026-10-05T17:23:27+03:00`; precise uptime is in `msm-once.txt` and tablet state archive.

A CRLF formatting error in newly generated shell helpers was detected before any module load, normalized only in those disposable helpers, then the deployed gates passed. Payload/source/config were unaffected. Original helper transfer archive and failure/pass receipts are preserved. No gate was bypassed.

## Hardware evidence

- 209/209 stock panel initialization commands matched and succeeded. Ordinary brightness transactions interleaved during initialization were separated from the panel-command subsequence.
- Continuous log contains 1,162 TBX505X_TRACE lines, including later ordinary brightness and panel-off activity. Both removed log strings are absent from the deployed binary and trace.
- FIFO overflow: absent in 142 coarse samples. Fine sampler captured zero records; absence at the exact frame-1/line-17 boundary is NOT directly demonstrated.
- MDP underruns: maximum sampled count 0.
- PLL locked in all 71 video-control samples; VCO 1,713.6 MHz, pixel 71.4 MHz, byte 53.55 MHz in initial active clock summary. Escape 19.2 MHz.
- Pixel CMD/byte CMD both 0, UPDATE clear in all 71 samples; CFG pixel `0x100`, byte `0x101`. Existing PHY-error state `0x88888` retained, not treated as a failure diagnosis.
- Known later HS timeout flag was present, non-blocking and not investigated or fixed.
- Retained embedded timestamps: power-enable completion `333798370711 ns`; host-enable `333798410659 ns`; interface start `334025205694 ns`. Sleep-out completion `333950569922 ns`; display-on completion `334013663303 ns`. Display-on to interface-start = 11.542391 ms; host-enable to interface-start = 226.795035 ms. These are whole-boundary intervals, not the removed group's latency.
- Initial cached brightness 534/4095, `bl_power=0`. This is a cached value, not a claim about visual percent. No `actual_brightness` getter was read. User confirms image, brightness and backlight control reproduce the prior working state.
- SSH remained usable through immediate and final passive captures. Later ordinary panel-off activity is preserved, not attributed to a loader failure or counted as another MSM attempt.

## Interpretation and stop

The post-PHY readback/logging group is not necessary for a working display under this tested frozen Probe-12 stack. Confidence HIGH for this run; MODERATE for general exclusion across boots/interactions, since this is one controlled subtraction rather than a reproducibility matrix. It does not prove every individual read has no effect in every combination.

Preserve this module/package, exact patch, configuration and source receipt as the new working subtraction baseline, reconstructed against the independently frozen full-source archive. Frozen Probe-12/clean-production artifacts remain untouched.

Revised next candidate: pre-interface readback/ordering group, MEDIUM priority, to be identified and subtracted from this newly working baseline in a separately authorized experiment. NOT RUN. Per-command logging/kprobe synchronization remains another medium candidate; timer/IRQ and framebuffer sampling remain lower-ranked. No arbitrary delay or barrier is proposed from this negative result.

After the one insertion: preservation and analysis only. No retry, reboot, unload/reload, source change, second subtraction, clean-production edit or GPU work was performed. Evidence bundle identity is in `EVIDENCE_SHA256.txt` outside the bundle.
