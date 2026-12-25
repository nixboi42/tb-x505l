# Open technical questions

| Question | Why it matters | Evidence now | Needed evidence / experiment |
|---|---|---|---|
| Did first `ff 98 81 03` DCS write complete, or was `01 00` the first failure? | Determines panel vs host sequencing. | Source order favors second; old analysis calls logged `data0=0x1` first. | Raw packet/ordinal/IRQ log from controlled Stage B. |
| Did `pclk0_clk_src` RCG update failure cause DMA timeout? | Fix location. | Warning precedes timeout in historical analysis; rate summaries do not prove hardware commit. | Raw RCG CMD/CFG register, error propagation, DSI IRQ state. |
| Which source snapshot exactly produced each reviewed module and DTB? | Rebuild trust. | BUILD_INFO names dirty paths, HEAD and config hashes; current worktrees share HEAD. | Compare normalized tracked diff plus untracked hashes to historical aggregate; preserve build IDs/path metadata. |
| Is BTF-base mismatch the direct cause of c62ef failed boot? | Safe future Image testing. | HANDOFF_FACT reports validator “Invalid name”; failed hash exists twice; no raw validator journal found. | Recover tablet/serial journal or repeat only with coherent Image+matching module tree and rescue path. |
| Where is original userdata image? | Recovery completeness. | Expected SHA/size supplied; absent under VM recovery tree. | Locate on original archive media without altering VM evidence, then verify SHA there. |
| Which TB-X505L stock DTB/DTBO entry corresponds to this TB-X505X unit? | Correct overlay/rollback. | Stock package has multiple extracted entries; live compatible/lk2nd reported TB-X505X. | Board-ID and live DT comparison on hardware, plus stock extraction provenance. |
| Is current PMOS rootfs chroot byte-identical to tablet? | Avoid false deployment assumptions. | Chroot exists and has config/boot files; tablet inaccessible. | Hash actual tablet kernel/DTB/modules after connecting. |
| Do passive PMI632 QG/SMB5 monitors bind and report accurate values? | Battery status and safety. | Dirty source/bindings only. | Isolated build and read-only hardware logs with known measurements. |
| Which Venus SMMU topology and firmware name does the tablet require? | DMA safety and decode. | Stock-vs-upstream IOMMU/firmware-name conflict; 2022 split blobs present. | Match live mapping/DT, firmware load log, non-secure H.264 test. |
| Can archive worktree files be trusted individually? | Avoid importing unrelated changes. | Broken old `.git` pointers; prior recovery warning on mode/type/deletions. | Compare each needed file against canonical base and active worktree, not wholesale diff. |
