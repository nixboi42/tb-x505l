# TB-X505X handoff — 26 September 2026

This is a Linux mainlining/postmarketOS port for the Lenovo Tab M10 HD whose live identity was reported as `lenovo,tbx505x`, `qcom,sdm429`. The authoritative workspace is this Debian ARM64 VM. Read [evidence levels](EVIDENCE_INDEX.md) before treating an artifact name as proof.

**Current baseline (HANDOFF_FACT):** fresh postmarketOS boots kernel `7.1.3-msm89x7`; SSH and a smooth UI via `simpledrm`/`card0` were observed. Native `msm` DRM is unloaded. The tablet is unavailable for this audit, so that live state was not rechecked. The VM's PMOS rootfs chroot and boot files exist, but they are not a live tablet capture.

**Display blocker:** a prior native module probe reached DPU, DSI, IOMMU, `msmdrmfb`, render node, and 12 nm PLL clocks, then a DSI command-DMA transfer timed out (`-110`). A prior analysis recorded a preceding `pclk0_clk_src` RCG update warning, but causality remains unproven without raw register/packet/IRQ evidence. See [DISPLAY](DISPLAY.md) and [CONFLICTS](CONFLICTS.md).

**Reviewed reference identities (VERIFIED_LOCAL hashes, not proof of complete panel operation):** DTB `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`; no-BTF `msm.ko` `af8baf374627c388484ced7e52833580d8861edb2d08c6bfc44586e9e556b4b6`; panel module `785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6`; UBWC module `397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953`. Exact paths and ABI observations are in [ARTIFACT_MANIFEST](ARTIFACT_MANIFEST.md).

**DO NOT DEPLOY:** Image SHA256 `c62ef2a9c5787e8b14f645bc0ab174b460892e2bbc45190bbd76ca485f76db4b`. It is associated by handoff with a failed boot/blinking cursor/loss of SSH, and a byte-identical copy sits under `artifacts/known-good/clang22-critical/symbols/Image`. That directory name is misleading. The associated instrumented `msm.ko` is `7d87a32cb6533f59ae14ea423885d65922fbdaad720493d5edcb759060d15d81`. See [KNOWN_GOOD_BAD](KNOWN_GOOD_BAD.md).

**Next hardware experiment — NOT YET DONE:** (A) preserve stock tablet DTB, blacklist `msm`, deploy only reviewed `4eeb...` DTB while retaining the working kernel Image, reboot, verify SSH/simpledrm/card0, `msm` unloaded, and live DSI/panel/12 nm PHY nodes. (B) only after A succeeds, deploy the coherent three reference modules, update module dependencies if appropriate, load manually in a controlled sequence, and capture complete dmesg. Do not deploy the failed Image. Details and rollback preconditions: [NEXT_STEPS](NEXT_STEPS.md).

Read [PROJECT_STATE](PROJECT_STATE.md) for subsystem status, [WORKTREES](WORKTREES.md) for source locations, [BUILD_REPRODUCTION](BUILD_REPRODUCTION.md) before building, and [OPEN_QUESTIONS](OPEN_QUESTIONS.md) before interpreting incomplete evidence.
