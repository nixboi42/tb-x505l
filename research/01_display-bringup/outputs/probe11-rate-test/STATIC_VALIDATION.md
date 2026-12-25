# Probe-11 static validation receipt

Offline `rate-model.py` execution: exit 0, all assertions passed.
Enumerated all 208 representable VCO multipliers (209..416), all seven
currently supported GCC pixel fractions and all 32 HID encodings.
The only exact 71.4 MHz configurations use VCO 1713.6 MHz, ratio 1/1,
HID 0 or 1 (both undivided). Neither raises the baseline lane rate.
The exhaustive result is an arithmetic model, not hardware evidence.

Post-review `git diff --binary` SHA256 still matches saved Probe-10 patch:
`cd17e65860ef45baf9b5e5cf2592aae1a24bb6bf6bac6106cb75f60ea925f6e2`.
PHY, host and both GCC clock source file hashes were rechecked unchanged.

Probe-10 MSM, package and evidence archive rehashes exactly matched the
identities in RATE_SELECTION.md. Probe-04/05 and other prior artifacts were
not modified. No file under any prior probe directory was written.

Validation scope: current accepted source architecture. Not a claim that
all possible future divider/provider architectures have been exhausted.
No arbitrary M/N ratio, unvalidated PHY divider, VCO-limit increase or
independent PLL deployment was attempted.

Hardware operations: 0. Source behavioral changes: 0. Builds: 0.
Probe-11 result: INCONCLUSIVE / NOT_RUN, mandatory static STOP honored.
