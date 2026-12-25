# Isolated accepted source baseline

Original checkout: `/home/user/tbx505x/src/msm89x7-linux`. Original HEAD `57ea9b913b941efb86215f9997e13c8ad7172986`, tree `242ba7dde5328d877c793695bccd7fa043cefd31`. Branch `hw/display-probe-02` was not changed. Its accepted working display changes were frozen, copied into the isolated checkout and committed there as a baseline; no battery change was made to the original checkout.

New genuine Git worktree: `/home/user/tbx505x/worktrees/battery-phase-a-src`. Windows access: `\\wsl$\Debian\home\kerem\tbx505x\worktrees\battery-phase-a-src`. New branch `codex/battery-phase-a`. Initial worktree status at original HEAD: clean. Accepted baseline commit `01f7dc33ca2bf17ac10bcff47a21b64ee50a8d41`, tree `d7ac6fb327a2e2b7b51e1aed14dbb50a64146a5f`. Status after baseline commit: clean. Phase-A edits remain uncommitted and reviewable there.

Full accepted tree identity: SHA256 of `git archive --format=tar 01f7dc33ca2bf17ac10bcff47a21b64ee50a8d41` = `fa49998b85102268308c1502b6003e2ccd9e1a296e28bb47459b4cef5fc04f1b`. Git's object/tree IDs and the archive SHA identify the full kernel, not the old partial API snapshot. `raw/accepted-baseline-reconstruction.patch` records the accepted working delta, including the pre-existing untracked PHY source. This is a baseline reconstruction artifact, separate from the one battery Phase-A patch.

Initial original status, original tracked binary diff SHA `a63ca58696eed5542774d82122e4b650be630267b6f78e1e885f0cbe2730311e`, untracked content hash and final checks are retained in raw/base-identity.json and permanent-*-status.txt. Final checks found identical original status, tracked diff and untracked bytes. Only Git worktree/branch metadata was added to the shared repository.

Separate build directory: `/home/user/tbx505x/worktrees/battery-phase-a-build`. No original build object, source, display artifact or tablet file was changed. Reviewable Windows source copies are in this output's source/ directory, with exact correspondence checked through SOURCE_SHA256SUMS.

Local Debian initially returned RPC failure and then became available. The explicit Windows service-start attempt failed due to OS service permissions; no service configuration was changed. Tools were already installed. No tablet transport or password was used.
