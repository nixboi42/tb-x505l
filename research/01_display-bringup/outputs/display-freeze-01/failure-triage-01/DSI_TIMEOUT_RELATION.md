# Historical HS-timeout relationship

Current production module intentionally contains no temporary DSI register reader. No permitted passive snapshot exposed timeout_status; devmem was unavailable in the clean validation. There is no logged current HS-timeout assertion. Therefore first assertion time, persistence, and ordering versus Goodix/brightness are **UNKNOWN**. “No timeout message” is not “timeout bit never asserted.”

Frozen Probe-12 video sample order15 has timeout1=timeout2=1 at frame1/line296, event begin_ns205685635177 (journal receipt205.722695). Earlier active sample order14/line260 had0. Usable native output persisted. That boot's first Goodix error530.829992 is much later; later DCS51/zero/display-off/sleep commands and IRQ-DONE succeeded (e.g.278.777081 and535.075250). The latched flag alone therefore does not demonstrate command path broken or touch causal coupling.

The failed clean brightness write is not sufficient evidence of the historical timeout gaining command-path consequences: errno/DMA/host power were not captured and host-off rejection is plausible. No timeout fix/investigation experiment was undertaken. Exact relationship remains unresolved rather than causally assigned.
