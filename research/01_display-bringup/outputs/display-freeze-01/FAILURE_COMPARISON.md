# Clean stack versus exact frozen Probe-12 source

The mandated post-failure static comparison found no production change in the
touchscreen stack and no direct clean-source explanation for the Goodix I²C
failure.

- Clean changed-path list contains no Goodix, input, touchscreen, or I²C
  driver path.
- DTS is byte-identical to frozen Probe-12:
  `58edf1e22ff4a5aab8af0ffd1145e7edcfa19613ffce4081e27bbb918496da8d`.
- Panel source is byte-identical to frozen Probe-12:
  `f3aa574966e9b8f9b689085a62fcc5ed53c5ece6dd9c044f4722a10f29111961`.
- UBWC source is byte-identical to frozen Probe-12:
  `a378c48b8da649eb3e402b3880aa9ef23d7569486b165381fff0d1e5cf578968`.
- Makefile is byte-identical. The Kconfig difference is explanatory text that
  documents the TB-X505X-only scope.
- DSI host differences remove diagnostic reads/logging/probe state and retain
  the production OPP behavior. The PHY differences remove diagnostics and add
  the target-board/host0 guard, which is true on this device.
- Previous static receipts prove the retained PHY write/wait ordering is
  token-identical and the accepted functional rate/PM/unwind behavior is
  preserved.

This comparison does not prove that removing timing-heavy instrumentation is
behaviorally irrelevant under every runtime condition, but it finds no touch
control, regulator, GPIO, reset, DTS, panel, or I²C delta to identify as the
cause. The hardware failure is therefore real but not statically attributable
to a specific cleanup change.
