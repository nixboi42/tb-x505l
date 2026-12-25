# Most likely source for reference modules

The historical bundle `final-clang22-nobtf/BUILD_INFO.txt` names a detached Clang 22 build worktree, HEAD `57ea9b913b941efb86215f9997e13c8ad7172986`, the same dirty paths now present in `/work/tbx505x/worktrees/display-clang22-src`, config SHA `72c151...`→`0c5b...`, Clang 22.1.8, and exact KCFI/build IDs. Reference debug strings retain `/home/parallels/msm89x7-display-clang22-src/...` source paths from before VM project migration; these are historical and cannot be run as current paths. Local source tree, historical bundle source record and module feature strings line up. Current `display-cold` has the same panel and custom PHY file bytes but its DSI host has later instrumentation; canonical source has different panel/PHY bytes. Therefore `display-clang22-src` is the strongest candidate for all three, especially `msm.ko`.

| Module | Confidence | Evidence and limit |
|---|---|---|
| MSM | HIGH for source family, pending binary comparison for exact code | Historical record and debug paths; unique 12 nm PHY code in detached worktree; DSI host differs in later trees; 241 KCFI types. Dirty worktree state could have changed after historical build, so exact provenance still needs structured repro comparison. |
| Panel | HIGH | Debug source path and identical 209 stock-derived packet type/payload sequence; current detached and cold panel bytes equal SHA `f3aa5749...`; canonical differs. Exact build correspondence pending repro. |
| UBWC | HIGH | `qcom,sdm429` entry, exported symbol and debug/module metadata; source bytes equal across detached/cold/canonical, so directory identity alone is not unique. Repro can identify code equivalence. |

The 12 nm file in bundle `source-record/dsi_phy_12nm.c` is byte-identical to current detached tree (SHA `26f80fea...`). No claim is made that compiler output was deployed to this specific tablet; prior native probe attribution is historical secondary evidence. Confidence distinguishes intended source correspondence from hardware correctness.
