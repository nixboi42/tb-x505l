# Probe-05 build provenance

Same live-ABI source basis as Probe-04, Git HEAD 57ea9b913b941efb86215f9997e13c8ad7172986. Source identity remains RELATED_SOURCE.

Probe-04 module baseline SHA256 b44b3db568d5b3df729822d0ca6cfa6fc92c6e65400138f9535b2be9db4ebec2.

Live config SHA256 72c151f1bcb983224c604646719f313274e0b52b0be46196e5d666fe02d6e74e. Only config delta is custom 12nm PHY; normalized config SHA256 64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803.

Clang/LLD22.1.8, isolated pahole1.31, ARCH=arm64 LLVM=-22 LOCALVERSION=. Module-only MO=objects-probe05 in /home/user/tbx505x/session-2026-09-27/clock-fix-build-05. Same preserved Module.symvers, MODVERSIONS disabled.

New MSM SHA256 4dcaf1372f4a61b536324534298b1691e9c3a0af03df911f4b07a0ab7bfeeb24.

Complete tracked source diff SHA256 831b2121f2d6a9de20ffc85ccf275929492bad3bdd65f9332a2c184baced2880.

Probe-05-only diff SHA256 488bf2136e62e7020d81e1eced1795f3cd755ee6039d1b5669407fb7557503d6.

Behavioral delta: retain existing OPP vote only in powered TB-X505X host0 per-command restore; all normal host power-off/error cleanup remains. Existing VCCA, DSI error handling, custom PHY and bounded Probe-04 instrumentation retained.
