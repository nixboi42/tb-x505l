# Corrected C1 gate — shared field retained

Initial build failed because vco_hw is shared functional PHY state used by the compiled28nm implementation. That field and the original12nm assignment were restored byte-for-byte under the user's conservative retention rule. No tablet access occurred. Initial patch/receipts/build.log preserved as superseded pre-hardware evidence, not the deployment source.

Final deployment delta uses c1-only_V2.patch and SOURCE_AFTER_RECEIPT_V2.json: buffered collector header deleted; host collector calls/state/IRQ timestamp removed; two buffered PLL callback calls and prototype removed. vco_hw field/assignment retained. C2 sparse VCCA/PLL/PHY/power/host-enable observations unchanged. Legacy error-clear counters and original OPP result assignment retained conservatively. Functional writes, waits, IRQ completion/clearing/masking, panel/clock/PM/OPP behavior unchanged. No delay/readback/barrier/retry/replacement added.

Final baseline/source/diff/C2/functional sequence gates and binary/ABI/package results are recorded in receipts. Failed build resumed only after corrected static gates pass. Hardware is forbidden until all final gates PASS.
