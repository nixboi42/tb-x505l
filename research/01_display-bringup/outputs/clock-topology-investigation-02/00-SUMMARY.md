# Clock-topology investigation 02 — stock-integrated result

Decision: **COPY_STOCK_PHY_TIMING_TEST**. This is the single final decision under the additive stock-firmware request; it supersedes selecting an experimental rate from arithmetic alone. It is a design recommendation only, not permission to build or run it in this task.

No tablet contact, reboot, kernel/module build, deployment or accepted-source modification was performed. A three-byte **UNAPPLIED** patch was designed in this output area only. Probe-11 remains a static STOP. Earlier Probe-04/05/10 and Probe-11 evidence is retained untouched.

## Highest-value new evidence

The supplied firmware identifies itself as Lenovo **TB-X505L**, Android 10, `TB-X505L_S001149_221018_ROW`, stock kernel `4.9.205-perf+`. It is not an independently verified TB-X505X firmware release. Its INX ILI9881C panel data matches 800×1280, four lanes, RGB888, burst video, identical porches and **209/209 init packet types/payloads**. But the PHY timing bytes **DO NOT MATCH** the accepted Linux driver. All 63 recovered INX candidates agree on the stock mode/command/timing properties; candidate differences are linkage/supply references. See [stock comparison](stock-firmware/STOCK_VS_CURRENT_DSI.md).

**Decisive DIRECT mismatch:** stock raw bytes are `1b 0b 0c 07 05 09 07 0b`, not the previously claimed `1b 0b 0c 07 50 90 70 0b`. Current data-lane HS0/trail/request writes use `50/90/70` instead of `05/09/07`. Stock cell `0x0509070b` was treated as though it meant `50 90 70 0b`: that is an erroneous byte transcription, not endianness. Independent `fdtget -t bx` and the FDT parser agree. The previous timing-match conclusion is corrected here; old artifacts remain untouched.

No explicit INX panel-clockrate/link-frequency or selected runtime PLL/divider values were recovered. From the stock DT, the nominal pixel request is **71,379,840 Hz**. Combining that mode with the closest Qualcomm rate formula predicts byte **53,534,880 Hz** and lane **428,279,040 bit/s**. These are DERIVED requests, **not measured stock clocks**. They do not substantiate a higher Lenovo link rate or a different traffic mode. Current Linux rounds the pixel to 71.4 MHz and consequently byte to 53.55 MHz / lane to 428.4 Mbps.

## Topology conclusions

- `/8 /4 /6` is accepted-driver policy, not a hardware-mandated fixed relationship. Its **selected-stock provenance is NOT_RECOVERABLE_FROM_STOCK_FW** from the preserved static evidence; neither confirmed nor contradicted as Lenovo's actual selection.
- Stock kernel binary contains post-divider and GP-divider clock names for `/1,/2,/4,/8,/16,/32`, corroborating the same 12nm programmable family. Names are not a runtime register dump.
- The decisive correction is that **byte `/4` is a fixed stage; GP belongs to the pixel branch**. GP `/3` has no supported encoding and is rejected.
- The current primary reference exposes pixel divisors 1–8 through a three-bit CCF divider. Its old 0–127 diagram and wider callback mask do not prove larger silicon divisors legal. Enumeration is exhaustive within this explicit source-supported subset, not all imaginable silicon states.
- Independent physical rates are mathematically possible. Safe panel operation, analog reconfiguration, accurate rate readback, and shared-VCO CCF coordination are not yet proven. GCC-dividing byte alone does not prove a corresponding physical serial-rate change.

## Rate-plan outcome

Retained tables enumerate 208 accepted VCO steps, 19 pixel plans, 3,040 combined rows, and 960 HID rows. An exact 71.4 MHz pixel example is VCO 1,142.4 MHz, byte post `/4`, fixed `/4`, pixel GP `/2`, pixel `/8`: byte 71.4 MHz and lane 571.2 Mbps (+33.33%). This is an **arithmetic/source plan, not a safe experiment**. The near-500 Mbps quantized example changes pixel slightly; see [valid plans](VALID_RATE_COMBINATIONS.md).

The stock mode/rate-model match reduces the priority of a speculative burst multiplier or non-burst switch. It does not exonerate the clock hardware because actual stock programmed rates remain UNKNOWN. The directly wrong data-lane timing configuration is now the leading stock-vs-current discrepancy: plausible contributor to the HS-entry/video FIFO failure, **medium confidence in causality**, high confidence in the configuration mismatch. It does not prove the PLL or packetization are otherwise correct.

The focused continuation's final byte/field correspondence proof is [PHY_MAPPING_PROOF.md](stock-firmware/PHY_MAPPING_PROOF.md). It confirms direct-field inputs plus explicit OR masks in both legacy and newer12nm paths; no nibble scaling is required. Next design is specified in [NEXT_EXPERIMENT.md](NEXT_EXPERIMENT.md). No hardware test has been created or authorized by this report.
