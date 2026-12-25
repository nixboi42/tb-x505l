# Six logical production patches

Base57ea9b913b941efb86215f9997e13c8ad7172986; clean commit5df0eb7858c4afbffad0c00b0735eb75c42ea22b. Local detached worktree /home/user/tbx505x/session-2026-09-27/worktrees/display-clean-src. No push/publication. Local commit identity DisplayFreeze <display-freeze@localhost>, not a claim of upstream authorship.

1. arm64: dts: qcom: retain TB-X505X display memory and orientation
2. drm/panel: honor Lenovo INX ILI9881C panel orientation
3. soc: qcom: select SDM429 UBWC configuration
4. drm/msm/dsi: add board-scoped TB-X505X 12nm PHY and PLL support
5. drm/msm/dsi: preserve checked runtime PM and link-clock error unwind
6. drm/msm/dsi: retain TB-X505X active OPP across command transfers

The base already contains board display/INX panel support and exact209-packet commands. Patch4 groups the previously absent PHY implementation, regulator requirement and correct timings as one coherent board-support change, rather than introducing bad values in an intermediate patch. Runtime board/host guard precedes PLL registration; no new generic DT timing parser or changed working DT compatible. Patch6 preserves the exact tested scope and vote/shutdown behavior with production names. Series hashes in patches/SHA256SUMS; replay into a clean Git index produces exact final tree27ecaa447ad0c63f767b4fe8d53be9663b4a5667.
