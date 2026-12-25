# Required new probe package contents

The existing `/work/tbx505x/artifacts/prepared/display-probe-01` was **not edited**. It expects old MSM SHA256 `af8baf374627c388484ced7e52833580d8861edb2d08c6bfc44586e9e556b4b6`; its `tablet/common.sh` `EXPECTED_MSM`, `SHA256SUMS`, `SOURCE_MANIFEST.tsv`, and evidence describe that binary. It must not be reused silently with a patched `msm.ko`. The disposable build hashes in `BUILD_VALIDATION.md` are validation identities, **not** final deployment hashes; hash the actual packaged, possibly BTF-stripped binary later.

For a separately prepared new package:

1. Replace only `payload/modules/msm.ko` with the coherent 0001+0002+temporary-0003 build. Record its exact final SHA256, size, vermagic, dependencies, modversion/ABI comparison, source baseline, patch hashes and build log in `SOURCE_MANIFEST.tsv` and evidence. If patch 0003 is deliberately omitted in a later production package, use its distinct hash and state that choice explicitly.
2. Update `tablet/common.sh` `EXPECTED_MSM`, the `payload/modules/msm.ko` entry of `SHA256SUMS`, any module identity/provenance/section evidence, package validation report/tests, and all self-hashes for changed scripts/instructions/manifests. Re-run `sha256sum -c SHA256SUMS` and negative preflight tests on the **new** package. Do not bypass hash gates.
3. Update `README.md` and safety/decision text to say the original reference MSM is obsolete for Stage B, the new binary includes two correctness fixes and temporary tracing, it remains untested on hardware, and the failed full Image remains prohibited. Retain explicit clean-reboot, first-failure capture and rollback instructions.
4. `payload/modules/panel-inx-ili9881c-800p.ko` and `payload/modules/ubwc_config.ko` can retain old verified hashes `785c6430...` and `397959eb...` if their exact bytes and ABI still match; `payload/dtb/sdm429-lenovo-tbx505x.dtb` can retain `4eeb4cce...`. Validate all three, do not assume.
5. Stage A DTB-only install/verify and current working Image can remain unchanged, subject to its live preflight. Stage B changes its MSM payload identity and the hash/manifest checks; the exact-path stock dependencies → UBWC → panel → MSM load order does **not** change. No Image or boot.img belongs in the new module-only package.

Filename `payload/modules/msm.ko` stays the same *inside the new package* so existing Stage B exact-path loader logic remains applicable after auditing and regeneration. Do not modify the current `display-probe-01` directory in place.
