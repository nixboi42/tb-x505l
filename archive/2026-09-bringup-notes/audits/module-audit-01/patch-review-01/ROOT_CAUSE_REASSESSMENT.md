# Historical timeout hypotheses after patch design

Confidence is **relevance to the historical CMD_DMA_DONE timeout**, not probability or proof. The two HIGH code defects are established statically; their contribution to that particular event is still unproven.

| Hypothesis | Relevance confidence | Evidence now | Next evidence that raises / lowers it |
|---|---|---|---|
| Ignored clock/RCG failure | **MODERATE** | Exact historical RCG warning returns `-EBUSY`; old transfer path discarded rate errors and still triggered DMA. The 6G restore path also drops the OPP vote between commands, even while the host bridge remains on; its effect is unknown. The warning's packet/time context is absent. | Raises: patched `xfer_rate=-EBUSY` at the would-be failing ordinal with no DMA kick, or raw CMD_UPDATE stuck and DSI CLK_STATUS abnormal. Lowers: all PM/rate/enable returns zero through a repeat timeout with stable live clocks/RCG state. |
| Command DMA status / IRQ lifecycle | **MODERATE** | Wait is specifically for controller-local CMD_DMA_DONE; 0x39 long → 0x15 short changes descriptor length, but both use the same engine and source reinitializes completion/mask. | Raises: DMA armed with valid clocks/rail while INTR_CTRL bit0 never asserts, or bit0 asserts without handler/completion. Lowers: prompt bit0 and handler completion followed by a different panel/video error. |
| Unvoted/unstable VCCA, PLL or lane state | **MODERATE** | Definite DT-to-driver regulator gap; PM8953 L3 not declared always-on/boot-on. Historical initial PLL lock/possible first success limits attribution to a later timeout. | Raises: old/new rail vote difference, regulator enable/defer error, lock loss, PHY/CLK_STATUS or lane error concurrent with failure. Lowers: stable voted rail, lock and lane status through a reproduced timeout. |

The panel `01 00` write remains stock-matching; all 209 init packet type/payload pairs match. No panel patch is supported. UBWC and the reviewed MDP5 path remain lower-priority for a missing CMD_DMA_DONE. Runtime evidence should determine the next change; static patch design does not establish a hardware root cause.
