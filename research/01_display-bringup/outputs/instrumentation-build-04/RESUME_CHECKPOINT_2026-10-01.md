# Probe-04 resume checkpoint — 2026-10-01

Decision remains A: INSTRUMENT ONLY FIRST. No behavioral fix. No new tablet connection/action on this resumed turn, no transfer, reboot, module operation, build, or package creation.

## Verified host-side work

- Staged `source-files/dsi_host.c` is still the accepted Probe-03 source, SHA256 `e51843728ba479c359a74b49a090cbccf6a36edb920e78e5171a978e773dc87e`. It matches the pre-edit canonical-source hash. The last multi-hunk integration patch failed verification at dsi_link_clk_disable_6g, before applying; do not assume it was installed.
- New draft `source-files/tbx_probe04_trace.h` exists, SHA256 `39767f8a3b22ec9f52b71d670f3947716e26a29a8d350746a07cd0aa2b4d9b6d`. Preserve this work; it needs safety refinements and integration, not recreation of the clock investigation.
- Disposable WSL root recorded by successful bootstrap: `/home/user/tbx505x/session-2026-09-27/instrumentation-build-04`, with `source/`, `build/`, `objects/`. Bootstrap cloned the source, applied the preserved accepted baseline diff, copied the 12nm PHY, and copied build/object inputs. The raw directly captured live config was copied to build/.config; olddefconfig/build have not yet run.
- Config basis: live SHA256 `72c151f1bcb983224c604646719f313274e0b52b0be46196e5d666fe02d6e74e`; prior accepted normalized config `64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803`. Preserve BTF module ABI options and the minimal custom 12nm delta; use the isolated pahole1.31, not system pahole1.20.
- Probe-03 MSM rehashed successfully: `003a271d8d827b4b33027281b5805e509250a53099531bdba9b88e73baee59e7`.
- Stage B02 evidence bundle rehashed successfully: `0c7e13d13ab6b1262d2107fec018706c15f705848ef529400a841a198185b1ac`.

## Git status/diff

Current WSL Git state cannot be inspected because WSL no longer starts. Do not represent the saved status as current verification. Saved canonical `canonical-status-before.txt` lists expected existing edits in board DTS, MSM Kconfig/Makefile, dsi_host.c, dsi_phy.c/h, panel, UBWC, plus untracked dsi_phy_12nm.c. `baseline-source.patch` contains these pre-existing accepted-baseline changes, not new Probe-04 instrumentation. Saved clone log confirms checkout completed. The new helper currently exists in Windows staging only, not yet installed into the disposable WSL source. No valid edits have been discarded.

## Eight already confirmed live hooks

Saved read-only check at 2026-09-30T23:14:41+03:00, boot `<UUID>`, kernel7.1.3-msm89x7:

1. update_config
2. clk_pixel_set_rate
3. clk_byte2_set_rate
4. clk_byte2_determine_rate
5. clk_pixel_determine_rate
6. clk_rcg2_configure
7. regmap_read
8. regmap_mmio_write

No symbol/BTF research needs repeating merely because the session ended. Their preserved files exist. Check current runtime hook capability only at the appropriate future gate.

## New environment blocker

`wsl.exe -d Debian -- bash ...` now fails before shell execution, reporting Virtual Machine Platform / BIOS virtualization requirements. Read-only Windows diagnostics report `VirtualizationFirmwareEnabled=False`, `HypervisorPresent=False`, Debian default WSL2, kernel5.10.16. LxssManager and vmcompute services are running. VirtualMachinePlatform feature query requires administrative elevation and did not return a state; do not claim it is disabled. No feature/service/firmware settings were changed, no WSL update attempted, no PC reboot requested or executed.

Need a working WSL environment before verifying current disposable source/diff/config and building. Do not substitute a new historical config or alter the tablet to work around this host failure.

## Unfinished TODOs in order

1. Restore access to the existing WSL environment; inspect current disposable/canonical status, diff and config against saved hashes. Stop on unexpected source divergence.
2. Refine instrumentation safety: defer provider-context printk into a preallocated bounded buffer flushed in safe MSM process context; add overflow/missed-hook accounting. Review/cap the overhead of poll hooks. No driver behavior changes.
3. Verify added kretprobe/public structure layouts against live BTF and compiled output, beyond the five already decoded clock layouts. Validate argument interpretation and safe memory-read validity reporting. Do not infer uncaptured values from zeros.
4. Finish integration into dsi_host.c: first-two-packet/window ownership, individual rate/enable and OPP-drop observations, pre/post-kick, IRQ/completion, DMA bytes and PHY pointer. The previous integration patch was not applied.
5. Complete the side-effect audit and classify every new hunk TRACE_ONLY. Gate building on PASS.
6. Build module-only with the accepted live ABI basis; validate ELF/vermagic/KCFI/MODVERSIONS/BTF/this_module0x500 and new imports. No Image/boot.img.
7. Create and verify new display-probe-04 package and full provenance. No transfer before static PASS.
8. Only then preserve current tablet-only evidence, one clean reboot, fresh baseline PASS, deployment/preflight/logging, one native insertion, capture/report/stop.

See INSTRUMENTATION_SIDE_EFFECT_AUDIT.md for the current draft's non-passing preliminary review. No hardware result exists for Probe-04.
