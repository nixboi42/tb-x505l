# Single revised decision

**COPY_STOCK_PHY_TIMING_TEST** — high confidence in the DIRECT configuration mismatch; medium confidence that correcting it will address the FIFO failure.

This completes the current static investigation and integrates the stock comparison. It does not authorize or create a hardware experiment. `UNAPPLIED-stock-phy-timings.patch` is a design artifact only. No canonical source was modified, and no build or test package was produced.

## Why this decision

Stock directly confirms existing burst mode, porches, lane map, RGB format and 209 command packets. It directly **contradicts three current PHY timing bytes**: raw stock `1b 0b 0c 07 05 09 07 0b`, current `1b 0b 0c 07 50 90 70 0b`. All 63 stock candidates agree. The Qualcomm 12nm parser consumes exactly eight raw bytes; it does not nibble-shift them. Its write mapping yields data-lane registers 0x85/0x49/0x07 where current source writes 0xd0/0xd0/0x70.

The next designed A/B changes only this one configuration domain: the panel-specific PHY timing array, using the directly recovered stock values. It leaves VCO/dividers, clocks/OPP/workaround, mode flags, packet sequence, analog PLL programming, timeouts, DMA and IRQ behavior unchanged. It is three byte substitutions, not a rate experiment.

Stock's derived nominal rate model is approximately the existing link, not a known higher rate. Actual stock VCO/divider/GCC values remain unknown. Thus a confirmed transcription defect takes priority over a speculative clock change.

The following candidate differences are **not** yet valid “copy stock” tests:

- DT clock pre/post 0x04/0x12 versus current clockout=0: closest 12nm host explicitly skips the legacy CLKOUT write, so the property difference alone does not identify incorrect hardware state.
- Reference HS timer 0x3fd08 versus current sampled 0xffff: different controller/source generation and unverified exact stock path; timer affects the later timeout, not necessarily the first overflow.
- Newer 12nm reference clock-lane EXIT programming at 0x190: not proven present in the exact 2022 Lenovo binary. Copying it as “stock” would overclaim.

## Designed change and review gates

Change only data-lane HS0 literal 0x50→0x05, trail 0x90→0x09 and request 0x70→0x07 in the existing PHY enable routine, plus correct its misleading timing comment. Do not touch the unrelated PLL analog-lock literal 0x50. Patch applies cleanly in `git apply --check` only; it has NOT been applied.

The side-effect audit is in `stock-firmware/STOCK_PHY.md`: no new write addresses, no added delay, no clock-order change, no packet or IRQ change. This is intentionally a behavioral timing delta, not instrumentation-only. Its future outcome could falsify or support the HS-entry timing hypothesis; static evidence alone does not prove causality. Firmware identity is TB-X505L; cross-variant applicability is supported by the exact panel/209-command match, not assumed from filenames.

This request explicitly forbids creating/running a hardware test. Stop after this design/report; future execution requires a separate instruction and its own review/ABI/package/baseline gates.

## Secondary bounded static evidence target

Recover the exact Lenovo built-in 12nm PLL/host function/data identities and handoff/rounding policy from matching published source or symbol-backed binary evidence. Establish selected-rate consequences rather than inferring runtime selection from option names. In particular verify pixel divider width/raw semantics, shared-VCO negotiation, byte post encoding, and whether video-start sequencing touches the decisive HS/PHY/FIFO state differently. If no attributable evidence is obtainable, explicitly retain UNKNOWN instead of deploying a speculative configuration.

## Driver architecture design (unimplemented)

If an independent physical-rate test is later chosen, replace misleading final fixed-factor exports with the real branches: common VCO; byte post selector plus fixed /4; pixel GP selector plus raw+1 divider. Add paired readback/programming, coherent prepare/cache restoration and one coordinated rate-plan owner for sibling constraints. Keep public exports compatible with GCC parents. Do not allow a byte vote to silently disturb pixel or a pixel restore to reset the selected post divider. Determine-rate must respect reference legality, analog target/ranges, panel bounds and stock rate evidence. Propagate actual provider failures in diagnostics without silently rewriting global CCF behavior.

The smallest exact-pixel arithmetic plan (+33.33% physical serial rate) is not modest or certified safe. There is no basis for a `/3` byte GP or a pure GCC-HID “lane-rate” patch. The selected next design uses the direct stock timing correction instead. No implementation/build/deployment follows this report.
