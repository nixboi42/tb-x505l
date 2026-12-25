# Probe-04 build provenance

- Base source Git HEAD: `57ea9b913b941efb86215f9997e13c8ad7172986`.
- Accepted Probe-03 behavioral baseline diff SHA256: `a63ca58696eed5542774d82122e4b650be630267b6f78e1e885f0cbe2730311e`.
- Final complete disposable source diff SHA256: `2fdb7f54b4c338cca0afd73fc58237e95b80e9ec4ed1257f6541287bcb1289c2`.
- Probe-04-only diff SHA256: `6d88474875f76ab13f7b455378139c32383d1ce3c0cfe2aba180cfb40f395a3c`.
- Source correspondence to live stock kernel remains `RELATED_SOURCE`.
- Config seed: directly captured live config SHA256 `72c151f1bcb983224c604646719f313274e0b52b0be46196e5d666fe02d6e74e`.
- Only required config delta: `CONFIG_DRM_MSM_DSI_12NM_PHY=y`; normalized config SHA256 `64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803`.
- Toolchain: Debian Clang/LLD 22.1.8, `ARCH=arm64`, isolated pahole 1.31 (`v1.31`, commit `1f2805b6eef104df3125143c949b391f6122e5b9`). `LOCALVERSION=` was explicit to preserve exact live vermagic.
- Modpost symbols: same-patched-source `Module.symvers` SHA256 `d689498361153cb241ef03e56f858ab759a3c5a3f891721b02959f9ef84b8821`; live `CONFIG_MODVERSIONS=n`.
- Build flow: live config seed, 12nm enablement, `olddefconfig`, `modules_prepare`, then module-only MSM build with a separate `MO=` object directory. No kernel Image or boot image was built.
- The first candidate was correctly rejected because dirty-checkout vermagic had a `+` suffix. It was never packaged or deployed. The final artifact was rebuilt with exact release `7.1.3-msm89x7` and passed all ABI checks.
- Final MSM SHA256: `b44b3db568d5b3df729822d0ca6cfa6fc92c6e65400138f9535b2be9db4ebec2`.
