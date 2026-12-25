# Directory map

All paths below are on the Debian VM.

| Path | Role |
|---|---|
| `/work/tbx505x/src/msm89x7-linux` | Canonical Git repository and dirty `tbx505x-display` worktree; shared object store. |
| `/work/tbx505x/worktrees/{display-cold,display-clang22-src,battery,venus-dt}` | Active linked worktrees at common base commit; purpose and dirty files in [WORKTREES](WORKTREES.md). |
| `/work/tbx505x/archive-worktrees` | Historical copies with broken old `/home/parallels/.../.git` pointers; never apply wholesale. |
| `/work/tbx505x/standalone-source` | Recovered standalone source snapshot, not canonical Git state. |
| `/work/tbx505x/firmware` | Stock TB-X505L firmware package and extracted DTB/DTBO material. TB-X505L package identity is distinct from live TB-X505X identity. |
| `/work/tbx505x/reference` | Reference kernel config, downstream source and DTBO DTS; evidence, not active source. |
| `/work/tbx505x/analysis` | Historical display and Venus analyses. Conclusions may conflict with primary source. |
| `/work/tbx505x/artifacts` | Build bundles, modules, DTBs and recovery captures. `known-good` is an unsafe semantic label for at least one Image. |
| `/work/tbx505x/stock-images` | TB-X505L stock `boot-stock.img`, `dtbo-stock.img`, `dtbobak-stock.img`, lk2nd log. |
| `/work/tbx505x/scripts` | Existing support scripts; inspect before execution. |
| `/work/tbx505x/docs` | This handoff, prior recovery reports and new state snapshot. Only write destination for this audit. |
| `/work/builds/tbx505x` | Existing generated build output, read-only for this audit. |
| `/home/parallels/.local/var/pmbootstrap` | Disposable PMOS runtime/chroots/caches, read-only for this audit. |

Old `/home/parallels/msm89x7-display-*` and `/home/parallels/tbx505x-test-bundles` paths in manifests are historical paths from the earlier VM layout. Current equivalents must be identified by hash/content, not string replacement. The old recovery reports describe a prior Mac-side archive/import; they do not turn that archive into current project evidence.
