#!/bin/bash
set -eu
cd /mnt/c/Users/user/Documents/Codex/2026-09-27/files-pasted-by-the-user-we/outputs/display-freeze-01
area=validation/display-only-recheck-01
bundle=DISPLAY_ONLY_RECHECK_01_EVIDENCE.tar.gz
[ ! -e "$bundle" ] && [ ! -e "$bundle.sha256" ] && [ ! -e "$area/SHA256SUMS" ]
for f in RESULT.md BOOT1_RESULT.md BOOT2_RESULT.md SCREEN_OBSERVATION.md REMAINING_ISSUES.md VERIFICATION.json boot1-tablet-state.tar.gz boot2-tablet-state.tar.gz boot1-kernel-live.txt boot2-kernel-live.txt; do test -s "$area/$f"; done
(
    cd "$area"
    find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS
    sha256sum -c SHA256SUMS
)
tar -czf "$bundle" "$area"
sha256sum "$bundle" > "$bundle.sha256"
sha256sum -c "$bundle.sha256"
cat "$bundle.sha256"
