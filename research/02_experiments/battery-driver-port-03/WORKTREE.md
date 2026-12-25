# Isolated Phase-B worktree

Worktree: `/home/user/tbx505x/worktrees/battery-phase-b-smb5-src`; Windows access `\\wsl$\Debian\home\kerem\tbx505x\worktrees\battery-phase-b-smb5-src`. Branch `codex/battery-phase-b-smb5`.

Accepted source baseline `01f7dc33ca2bf17ac10bcff47a21b64ee50a8d41`. Verified Phase-A patch copied/applied here, then committed as `30570021083af89e2deb4803f2d8d7eff1ca71cd`; tree `f184cb6c6ad58e675fbb89ddd95efbf0c9da0356`. Initial worktree and post-Phase-A commit status were clean. Final status is clean; zero Phase-B production edits. Phase-A's original uncommitted source/index status and binary diff remain identical. Shared Git worktree/branch metadata was necessarily added; no Phase-A commit/reset/stash was performed.

All 12 Phase-A source files matched authoritative SOURCE_SHA256SUMS before worktree creation and again before diagnostics; manifest SHA25618c4dac15328d89a6669e2b3793d2fcab16761a5f179782d384fd4c31e910f84. Donor12 staged file identities remain pinned to related commit115aa7f0b35f16fda3c7f3b9b08715471849cc25; not claimed exact production source.

Separate kernel build inputs: `/home/user/tbx505x/worktrees/battery-phase-b-smb5-build`, copied config/accepted symvers/BTF-bearing vmlinux with hashes in raw/worktree-identity.json. Reproduced common compilation used fresh clean objects, current same12 source bytes and exact same config; all four C objects, modpost and BTF passed with zero warnings. Rebuilt common module SHA256 `88fb7459544ef3301e454495fa025133d5d999dd810d7377ff5fabfbcb260104`; this is NOT an SMB5 module. Different debug/build paths produce different ELF bytes from the preserved Phase-A artifact SHA256433ac6bf074a2198d95c0a455b3c88fde04552aae057243f2e4a85ec9bd014ed. No bit-for-bit reproducibility across those changed paths is claimed.

External M= common-module artifacts are emitted into the new source module directory by native Kbuild; O= retains generated target kernel state. Diagnostic outputs stay under this output's staging/tests directories. No original build object or deployment file changed. scripts/bootstrap.py and raw/worktree-identity.json preserve exact preparation checks.
