# Current topology provenance

Verdict for Lenovo's selected `/8 /4 /6`: **NOT_RECOVERABLE_FROM_STOCK_FW** from this static evidence. This classification means no selected-value proof was recovered, not that the firmware cannot ever be reverse-engineered further.

The accepted implementation explicitly calls the topology “TB-X505X fixed topology” and hard-codes post `/8`, GP `/4`, pixel raw 5 (`/6`). The preserved early module audit treated it as device-specific recovered policy but contained no stock PLL register dump or reproducible derivation of those selected divisors. Do not describe an unproven origin as either STOCK_CONFIRMED or definitely invented.

Panel porches and command sequence have direct stock provenance, independently revalidated using the supplied Lenovo firmware. The claimed eight-byte PHY timing match was **incorrect**: stock has `05/09/07` at indexes 4/5/6 while accepted source writes `50/90/70`. The new raw-property verification supersedes the old timing audit. Neither those matches nor the transcription defect prove selected PLL dividers.

The stock binary names post1/2/4/8/16/32 and GP1/2/4/8/16/32 clocks. The closest primary source has independent byte/pixel paths. Thus the fixed relationship is not a hardware requirement. The stock selected VCO and GCC HID/MND values remain UNKNOWN.

Accepted readbacks from Probe-10: VCO_CTRL=0x61, PLL_CTRL=0x45, SSC9=5, LOOP0=0x25, LOOP1=5, PLL_STAT0=3, byte CFG=0x101, pixel CFG=0x100. These corroborate **current Linux**, not stock Android.

Accepted tree HEAD `57ea9b913b941efb86215f9997e13c8ad7172986`; tracked patch SHA256 `cd17e65860ef45baf9b5e5cf2592aae1a24bb6bf6bac6106cb75f60ea925f6e2`. Kernel/source relationship remains RELATED_SOURCE, not exact live-stock identity. No git cleanup/reset was performed.
