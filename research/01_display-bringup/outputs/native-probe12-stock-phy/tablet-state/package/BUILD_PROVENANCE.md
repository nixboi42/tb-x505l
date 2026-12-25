# Probe-12 provenance

Separate WSL source/build: /home/user/tbx505x/session-2026-09-27/stock-phy-build-12.

Accepted baseline: dsi-video-build-10/source at HEAD 57ea9b913b941efb86215f9997e13c8ad7172986, with tracked diff SHA256 cd17e65860ef45baf9b5e5cf2592aae1a24bb6bf6bac6106cb75f60ea925f6e2 and untracked custom PHY SHA256 dbf49b51c35fdf7e041744a1972f3a8ceae5f05edcab15b2e727c6045ec3b113. Whole source copied, including untracked tracing headers. Accepted source not edited.

Kernel-source identity relative to running stock kernel remains RELATED_SOURCE, not exact/proven identity.

Live-ABI-compatible config SHA256 64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803. Captured live config SHA256 72c151f1bcb983224c604646719f313274e0b52b0be46196e5d666fe02d6e74e. Established minimal 12nm PHY config delta preserved.

Build: ARCH=arm64 LLVM=-22 PAHOLE=abi-repair-01/tooling/dwarves-build/pahole (1.31), LOCALVERSION empty; modules_prepare then M=drivers/gpu/drm/msm, MO=objects-probe12, -j4 modules. No Image, install, depmod or tablet access during build. See build.log, abi-validation.txt, source-audit.json and probe12-only.patch for exact results.
