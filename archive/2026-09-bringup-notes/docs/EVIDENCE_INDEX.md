# Evidence index and claim levels

`VERIFIED_LOCAL`: direct source, Git, file, ELF, config, hash or preserved log inspected on this VM. `HANDOFF_FACT`: supplied by the task handoff, not independently verified here. `INFERRED`: reasoned from local evidence without direct observation. `UNKNOWN`: not established. `CONFLICT`: evidence sources disagree. A local **historical analysis** proves that someone wrote the analysis; it is secondary evidence of hardware events when raw tablet captures are absent.

| Claim | Level | Primary/current evidence and limit |
|---|---|---|
| VM identity is Debian ARM64; project root exists | VERIFIED_LOCAL | `state-snapshot/{hostname,uname,timestamp}.txt`; SSH connectivity check returned `debian-13-6`, aarch64, root present. |
| All active worktrees share HEAD `57ea9b913b941efb86215f9997e13c8ad7172986`, each dirty | VERIFIED_LOCAL | `state-snapshot/git-heads.txt`, `git-status/`, `git-worktrees.txt`; `git -C` commands. |
| Board source declares `lenovo,tbx505x`, `qcom,sdm429`, Lenovo Tab M10 HD | VERIFIED_LOCAL (source) | `worktrees/display-cold/arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts:17`; preserved `artifacts/recovery/lk2nd-log.txt` corroborates historical compatible. |
| Display DTS reserves `0x90000000`/`0x01400000`, simplefb at `0x90001000` | VERIFIED_LOCAL (source) | same DTS lines 31 and 85; lk2nd log records continuous splash base. |
| Reviewed DTB SHA is `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d` | VERIFIED_LOCAL (identity) | `artifacts/test-bundles/tbx505x-test-bundles/display-cold-01/artifacts/dtb/sdm429-lenovo-tbx505x.dtb`; `state-snapshot/key-artifact-sha256.txt`; TSV. No Stage A hardware proof. |
| Reference no-BTF module hashes `af8baf...`, `785c643...`, `397959...` | VERIFIED_LOCAL (identity/static ABI) | `.../final-clang22-nobtf/{msm,panel-inx-ili9881c-800p,ubwc_config}.ko`; SHA256, `readelf -p .modinfo`, `readelf -SW`; full values in TSV. |
| c62ef... Image is present twice, including under `known-good` | VERIFIED_LOCAL (identity/path); HANDOFF_FACT (failed boot) | Both absolute paths in TSV; SHA256 equal. Failure/blinking cursor/lost SSH supplied in handoff; no raw failure journal located. |
| Instrumented `msm.ko` is `7d87a32c...` | VERIFIED_LOCAL (identity) | `.../instrumented-clock-probe-01/msm.ko`, SHA256 and BUILD_INFO. Hardware use uncertain. |
| BTF mismatch caused the failed Image boot | INFERRED working diagnosis | Handoff reports validator “Invalid name”; no matching raw BPF/BTF validator log in audited artifact/analysis text. Same release/vermagic cannot settle BTF base. |
| Prior native probe reached DPU/DSI/PLL then DMA timeout | HANDOFF_FACT, supported by secondary local analysis | `analysis/tbx505x-display-analysis/{PROBE_TIMELINE,PANEL_TIMEOUT_ANALYSIS}.md`; raw tablet `/tmp/...` capture absent. Do not promote to new VERIFIED_LOCAL hardware observation. |
| First timed-out command was `01 00` | CONFLICT | Current panel source lines 56–57 sends `ff 98 81 03` then `01 00`; handoff says second failed; older analysis calls `data0=0x1` first. Raw packet capture needed. |
| RCG warning caused DSI timeout | CONFLICT / UNKNOWN cause | Historical analysis makes strong claim; later handoff rejects causal certainty. Source instrumentation exists, but register/IRQ evidence missing. |
| Fresh PMOS tablet booted with SSH/simpledrm and unloaded msm | HANDOFF_FACT | No tablet access during audit. VM chroot config/boot files corroborate possible build family, not live state. |
| Current PMOS chroot lacks custom 12 nm PHY/panel module | VERIFIED_LOCAL (VM chroot only) | `/home/parallels/.local/var/pmbootstrap/chroot_rootfs_qcom-msm89x7/boot/config`; module directory; `PMOS.md`. |
| Battery monitors exist but work on hardware | VERIFIED_LOCAL source existence; UNKNOWN hardware | Battery worktree source and DTS; no runtime log. |
| Venus 8 MiB DT edit and 2022 firmware set exist | VERIFIED_LOCAL | Venus worktree diff; `analysis/tbx505x-venus-forensics/firmware-extracted/2022/linux/`; TSV hashes. Decode UNKNOWN. |
| Original userdata image exists in this VM | VERIFIED_LOCAL negative within expected recovery tree | `find /work/tbx505x/artifacts/recovery`; image absent. Expected hash/size are HANDOFF_FACT only. |

For the complete artifact inventory, see [ARTIFACT_MANIFEST.tsv](ARTIFACT_MANIFEST.tsv). For unresolved conflicts, see [CONFLICTS](CONFLICTS.md).
