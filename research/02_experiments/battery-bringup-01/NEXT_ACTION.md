# One next action: VARIANT_IDENTIFICATION_REQUIRED

Recover exact TB-X505X Android stock power DT/DTBO and battery-ID/profile-selection evidence, then compare only the PMI632 SMB5/QG, GPIO/USB path and battery-data subtrees with the preserved X505L candidates. This is the smallest evidence step needed before adopting any charger setting/profile or planning a port. Prefer existing exact-device artifacts or an exact X505X firmware/source package whose product/SKU identity can be verified; do not reboot/flash the tablet to obtain it in this first pass.

Completion criterion: exact target identifiers plus validated PMI632 charger/gauge topology, stock battery selector/profile applicability, and safety-policy provenance. Shared Qualcomm SoC ID0x162 and board8/2 alone are insufficient. A future implementation also needs a proper PMI632-compatible driver design; renaming the compatible to an enabled SMB2/PMI8994 driver is invalid.

Patch prepared: none. There is no safe simple enable-node patch because the charger/QG nodes are absent, enabled nearby drivers use incompatible hardware layouts, and target battery parameters remain unvalidated. Any later patch must stay within power-management scope and retain the working display/GPU stack. Deployment/reboot require separate authorization after review.
