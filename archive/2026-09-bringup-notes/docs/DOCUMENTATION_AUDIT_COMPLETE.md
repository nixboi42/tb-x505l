# Documentation audit complete

- Start: `2026-09-26T16:31:37+03:00` (VM clock).
- End: `2026-09-26T16:41:20+03:00` (VM clock).
- Execution controller: macOS Codex client over SSH.
- Authoritative host: Debian 13 ARM64 VM, `parallels@10.211.55.10`, hostname `debian-13-6`.
- Documentation destination: `/work/tbx505x/docs`.
- Tablet access: none.

## Files created

Created top-level handoff files: `00-START-HERE.md`, `PROJECT_STATE.md`, `DIRECTORY_MAP.md`, `HARDWARE.md`, `BOOT_CHAIN.md`, `DISPLAY.md`, `BATTERY.md`, `VENUS.md`, `PMOS.md`, `BUILD_REPRODUCTION.md`, `WORKTREES.md`, `ARTIFACT_MANIFEST.md`, `ARTIFACT_MANIFEST.tsv`, `KNOWN_GOOD_BAD.md`, `RECOVERY.md`, `HISTORY.md`, `NEXT_STEPS.md`, `OPEN_QUESTIONS.md`, `CONFLICTS.md`, `EVIDENCE_INDEX.md`, `DOCUMENTATION_AUDIT_COMPLETE.md`. Existing `FINAL_TREE.md`, `lk2nd-vars.txt`, `recovered-state/` and `recovery-reports/` were read but not created by this audit.

State snapshot files: `state-snapshot/artifact-file-types.txt`, `state-snapshot/disk-usage.txt`, `state-snapshot/git-diff-stats/battery-name-status.txt`, `state-snapshot/git-diff-stats/battery.txt`, `state-snapshot/git-diff-stats/display-clang22-src-name-status.txt`, `state-snapshot/git-diff-stats/display-clang22-src.txt`, `state-snapshot/git-diff-stats/display-cold-name-status.txt`, `state-snapshot/git-diff-stats/display-cold.txt`, `state-snapshot/git-diff-stats/msm89x7-linux-name-status.txt`, `state-snapshot/git-diff-stats/msm89x7-linux.txt`, `state-snapshot/git-diff-stats/venus-dt-name-status.txt`, `state-snapshot/git-diff-stats/venus-dt.txt`, `state-snapshot/git-heads.txt`, `state-snapshot/git-remotes.txt`, `state-snapshot/git-status/battery-final.txt`, `state-snapshot/git-status/battery.txt`, `state-snapshot/git-status/display-clang22-src-final.txt`, `state-snapshot/git-status/display-clang22-src.txt`, `state-snapshot/git-status/display-cold-final.txt`, `state-snapshot/git-status/display-cold.txt`, `state-snapshot/git-status/msm89x7-linux-final.txt`, `state-snapshot/git-status/msm89x7-linux.txt`, `state-snapshot/git-status/venus-dt-final.txt`, `state-snapshot/git-status/venus-dt.txt`, `state-snapshot/git-worktrees.txt`, `state-snapshot/hostname.txt`, `state-snapshot/key-artifact-sha256-final.txt`, `state-snapshot/key-artifact-sha256.txt`, `state-snapshot/make-manifest.py`, `state-snapshot/package-versions.txt`, `state-snapshot/pmbootstrap-config.txt`, `state-snapshot/pre-audit-file-metadata.tsv`, `state-snapshot/project-tree.txt`, `state-snapshot/source-mutation-check.txt`, `state-snapshot/stale-path-references.txt`, `state-snapshot/symlink-audit.txt`, `state-snapshot/timestamp.txt`, `state-snapshot/toolchain.txt`, `state-snapshot/uname.txt`.

## Scope inspected

Project directory layout; five active Git worktrees and four archival copies; canonical commit history/status/diff summaries; display DTS, panel source, 12 nm PHY and instrumentation; historical display analyses; Clang 22 and GCC build records; artifact hashes, ELF modinfo and BTF sections; PMOS config/chroot/boot files; lk2nd logs; battery monitor source/DT; Venus DT, firmware and IOMMU analyses; stock-image and recovery artifact presence. `ARTIFACT_MANIFEST.tsv` has 141 rows. No build, flash, package install, Git checkout/reset/commit or tablet operation was run.

## Main conflicts

The `c62ef2a9...` failed Image is present under a `known-good` path; historical display analysis conflicts with panel source/handoff on DCS command ordinal and with later verdict on clock causality; Clang22, GCC and older native-handoff module families differ; inherited Venus `0x16` IOMMU path does not establish equivalence with stock QSMMU v500 stream groups; old `/home/parallels/...` paths are stale; TB-X505L stock labels differ from live TB-X505X identity; expected large userdata image is absent from the VM.

## Unresolved areas and confidence

High confidence: current VM paths, Git status/HEAD, source declarations, config values, selected file presence, SHA256 identities, ELF vermagic/section observations. Medium confidence: artifact provenance recorded in BUILD_INFO, because historical dirty-source aggregate was not reconstructed byte-for-byte. Lower confidence: exact prior tablet probe progression, failed-boot BTF diagnosis and fresh tablet baseline because they rely on handoff or historical analysis rather than raw live captures. No hardware operation of battery or Venus is established. Raw tablet journal, current tablet hashes, exact failed DCS ordinal and causal clock register evidence remain outstanding.

## Mutation check

`state-snapshot/pre-audit-file-metadata.tsv` recorded path, size and mtime for 1,080,379 non-doc files under the project and build trees at audit start. A final repeat comparison reported `OUTSIDE_DOCS_FILE_METADATA_UNCHANGED`. All five active worktree `git status --porcelain=v1` outputs matched their start snapshots byte-for-byte. Important DTB/module/Image hashes were rechecked in `state-snapshot/key-artifact-sha256-final.txt`. These checks, combined with documentation-only commands, support **source/build/artifact modification: NONE**. The comparison is metadata-based for the full tree and cryptographic for the key artifacts; it is not a full content rehash of every source file.
