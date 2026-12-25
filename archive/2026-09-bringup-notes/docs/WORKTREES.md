# Git repositories and worktrees

All five active paths use the canonical repository object store and HEAD `57ea9b913b941efb86215f9997e13c8ad7172986` at audit time. The shared origin is `https://github.com/msm89x7-mainline/linux.git`; no upstream tracking branch was reported. `git fsck --full --no-reflogs` emitted a dangling commit (`9dbc4f0c514e782baa06c733f4e7de0e724185ce`) but no corruption diagnostic in the observed output. Do not infer cleanliness from a common HEAD.

## /work/tbx505x/src/msm89x7-linux

- Branch: `tbx505x-display`; HEAD: `57ea9b913b941efb86215f9997e13c8ad7172986`; upstream: `NONE`.
- State: **DIRTY**. Canonical display integration; includes unrelated apparent deletions/untracked debris requiring review, not cleanup.
- Exact modified/deleted/untracked paths at audit start:

```text
 M arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts
 M drivers/gpu/drm/msm/Kconfig
 M drivers/gpu/drm/msm/Makefile
 M drivers/gpu/drm/msm/disp/dpu1/dpu_kms.c
 M drivers/gpu/drm/msm/dsi/dsi.c
 M drivers/gpu/drm/msm/dsi/dsi_host.c
 M drivers/gpu/drm/msm/dsi/phy/dsi_phy.c
 M drivers/gpu/drm/msm/dsi/phy/dsi_phy.h
 M drivers/gpu/drm/msm/msm_kms.c
 M drivers/gpu/drm/msm/msm_mdss.c
 M drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c
 M drivers/soc/qcom/ubwc_config.c
 D include/uapi/linux/netfilter/xt_CONNMARK.h
 D include/uapi/linux/netfilter/xt_DSCP.h
 D include/uapi/linux/netfilter/xt_MARK.h
 D include/uapi/linux/netfilter/xt_RATEEST.h
 D include/uapi/linux/netfilter/xt_TCPMSS.h
 D include/uapi/linux/netfilter_ipv4/ipt_ECN.h
 D include/uapi/linux/netfilter_ipv4/ipt_TTL.h
 D include/uapi/linux/netfilter_ipv6/ip6t_HL.h
 D net/netfilter/xt_DSCP.c
 D net/netfilter/xt_HL.c
 D net/netfilter/xt_RATEEST.c
 D net/netfilter/xt_TCPMSS.c
 D tools/memory-model/litmus-tests/Z6.0+pooncelock+poonceLock+pombonce.litmus
?? arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts.orig
?? catalog-
?? dev
?? drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c
?? drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c.old-experimental
?? drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c.pre-handoff
?? drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c.pre-pll
?? drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c.pre-relock
?? drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c.pre-handoff
?? hw_mdp
?? hw_vbif
?? mdp,
?? mmio,
?? mode_config.cursor_height
?? mode_config.cursor_width
?? vbif
```

Tracked diff summary (untracked file contents are absent from this stat):

```text
 arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts |  21 +-
 drivers/gpu/drm/msm/Kconfig                        |   7 +
 drivers/gpu/drm/msm/Makefile                       |   1 +
 drivers/gpu/drm/msm/disp/dpu1/dpu_kms.c            |  46 ++-
 drivers/gpu/drm/msm/dsi/dsi.c                      |  16 +-
 drivers/gpu/drm/msm/dsi/dsi_host.c                 |  52 ++++
 drivers/gpu/drm/msm/dsi/phy/dsi_phy.c              |   4 +
 drivers/gpu/drm/msm/dsi/phy/dsi_phy.h              |   1 +
 drivers/gpu/drm/msm/msm_kms.c                      |  21 ++
 drivers/gpu/drm/msm/msm_mdss.c                     |  34 +-
 .../msm89x7-generated/panel-inx-ili9881c-800p.c    |  32 +-
 drivers/soc/qcom/ubwc_config.c                     |   1 +
 include/uapi/linux/netfilter/xt_CONNMARK.h         |   7 -
 include/uapi/linux/netfilter/xt_DSCP.h             |  27 --
 include/uapi/linux/netfilter/xt_MARK.h             |   7 -
 include/uapi/linux/netfilter/xt_RATEEST.h          |  17 -
 include/uapi/linux/netfilter/xt_TCPMSS.h           |  13 -
 include/uapi/linux/netfilter_ipv4/ipt_ECN.h        |  34 --
 include/uapi/linux/netfilter_ipv4/ipt_TTL.h        |  24 --
 include/uapi/linux/netfilter_ipv6/ip6t_HL.h        |  25 --
 net/netfilter/xt_DSCP.c                            | 161 ----------
 net/netfilter/xt_HL.c                              | 159 ----------
 net/netfilter/xt_RATEEST.c                         | 248 ---------------
 net/netfilter/xt_TCPMSS.c                          | 346 ---------------------
 .../Z6.0+pooncelock+poonceLock+pombonce.litmus     |  42 ---
 25 files changed, 221 insertions(+), 1125 deletions(-)
```

## /work/tbx505x/worktrees/battery

- Branch: `tbx505x-battery`; HEAD: `57ea9b913b941efb86215f9997e13c8ad7172986`; upstream: `NONE`.
- State: **DIRTY**. Passive PMI632 QG/SMB5 monitoring work.
- Exact modified/deleted/untracked paths at audit start:

```text
 M arch/arm64/boot/dts/qcom/pmi632.dtsi
 M arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts
 M drivers/power/supply/Kconfig
 M drivers/power/supply/Makefile
?? Documentation/devicetree/bindings/power/supply/qcom,pmi632-qg-monitor.yaml
?? Documentation/devicetree/bindings/power/supply/qcom,pmi632-smb5-monitor.yaml
?? drivers/power/supply/pmi632-qg-monitor.c
?? drivers/power/supply/pmi632-smb5-monitor.c
```

Tracked diff summary (untracked file contents are absent from this stat):

```text
 arch/arm64/boot/dts/qcom/pmi632.dtsi               |  1 +
 arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts | 37 ++++++++++++++++++++++
 drivers/power/supply/Kconfig                       | 12 +++++++
 drivers/power/supply/Makefile                      |  2 ++
 4 files changed, 52 insertions(+)
```

## /work/tbx505x/worktrees/display-clang22-src

- Branch: `detached HEAD`; HEAD: `57ea9b913b941efb86215f9997e13c8ad7172986`; upstream: `NONE`.
- State: **DIRTY**. Detached build-source worktree for earlier Clang 22 module reproduction.
- Exact modified/deleted/untracked paths at audit start:

```text
 M arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts
 M drivers/gpu/drm/msm/Kconfig
 M drivers/gpu/drm/msm/Makefile
 M drivers/gpu/drm/msm/dsi/phy/dsi_phy.c
 M drivers/gpu/drm/msm/dsi/phy/dsi_phy.h
 M drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c
 M drivers/soc/qcom/ubwc_config.c
?? drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c
```

Tracked diff summary (untracked file contents are absent from this stat):

```text
 arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts         | 10 +++-------
 drivers/gpu/drm/msm/Kconfig                                |  7 +++++++
 drivers/gpu/drm/msm/Makefile                               |  1 +
 drivers/gpu/drm/msm/dsi/phy/dsi_phy.c                      |  4 ++++
 drivers/gpu/drm/msm/dsi/phy/dsi_phy.h                      |  1 +
 .../drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c  | 14 ++++++++++++++
 drivers/soc/qcom/ubwc_config.c                             |  1 +
 7 files changed, 31 insertions(+), 7 deletions(-)
```

## /work/tbx505x/worktrees/display-cold

- Branch: `tbx505x-display-cold`; HEAD: `57ea9b913b941efb86215f9997e13c8ad7172986`; upstream: `NONE`.
- State: **DIRTY**. Cold/blank display takeover and current clock/DSI instrumentation.
- Exact modified/deleted/untracked paths at audit start:

```text
 M arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts
 M drivers/clk/qcom/clk-rcg.h
 M drivers/clk/qcom/clk-rcg2.c
 M drivers/gpu/drm/msm/Kconfig
 M drivers/gpu/drm/msm/Makefile
 M drivers/gpu/drm/msm/dsi/dsi_host.c
 M drivers/gpu/drm/msm/dsi/phy/dsi_phy.c
 M drivers/gpu/drm/msm/dsi/phy/dsi_phy.h
 M drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c
 M drivers/soc/qcom/ubwc_config.c
?? drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c
```

Tracked diff summary (untracked file contents are absent from this stat):

```text
 arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts | 10 +--
 drivers/clk/qcom/clk-rcg.h                         |  3 +
 drivers/clk/qcom/clk-rcg2.c                        | 34 ++++++++++
 drivers/gpu/drm/msm/Kconfig                        |  7 ++
 drivers/gpu/drm/msm/Makefile                       |  1 +
 drivers/gpu/drm/msm/dsi/dsi_host.c                 | 74 +++++++++++++++++++++-
 drivers/gpu/drm/msm/dsi/phy/dsi_phy.c              |  4 ++
 drivers/gpu/drm/msm/dsi/phy/dsi_phy.h              |  1 +
 .../msm89x7-generated/panel-inx-ili9881c-800p.c    | 14 ++++
 drivers/soc/qcom/ubwc_config.c                     |  1 +
 10 files changed, 140 insertions(+), 9 deletions(-)
```

## /work/tbx505x/worktrees/venus-dt

- Branch: `tbx505x-venus-dt`; HEAD: `57ea9b913b941efb86215f9997e13c8ad7172986`; upstream: `NONE`.
- State: **DIRTY**. Minimal Venus memory-region DT change.
- Exact modified/deleted/untracked paths at audit start:

```text
 M arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts
```

Tracked diff summary (untracked file contents are absent from this stat):

```text
 arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts | 5 +++++
 1 file changed, 5 insertions(+)
```

## Archived copies

The four directories under `/work/tbx505x/archive-worktrees/` have `.git` pointer files that still name old `/home/parallels/msm89x7-linux/.git/worktrees/...` locations. `git -C` fails for each, so their present contents are historical file copies rather than active linked worktrees. Prior recovery reports warn of unrelated mode/type/deletion changes in archived trees. Never apply an archive-wide patch; compare individual files to canonical base and live worktrees first.

See `state-snapshot/git-worktrees.txt`, `git-heads.txt`, `git-status/`, `git-diff-stats/`, and `git-remotes.txt` for raw command output.
