#!/bin/bash
set -euo pipefail
src=/home/user/tbx505x/session-2026-09-27/abi-repair-01/source
out=outputs/clock-rcg-investigation-01
bundle=outputs/clock-rcg-investigation-01-analysis.tar.gz
test ! -e "$bundle"
(cd "$src"; sha256sum -c "/mnt/c/Users/user/Documents/Codex/2026-09-27/files-pasted-by-the-user-we/$out/canonical-source-before.sha256") > "$out/canonical-source-after-verification.txt"
git -C "$src" status --short > "$out/canonical-git-status-after.txt"
cmp "$out/canonical-git-status-before.txt" "$out/canonical-git-status-after.txt"
cp session-files/clock-rcg-audit.py session-files/clock-rate-model.py session-files/clock-rcg-snapshot.sh session-files/clock-rcg-finalize.sh "$out/"
cp outputs/abi-repair-01/evidence/live-config "$out/preserved-live-config"
sha256sum outputs/display-probe-03/payload/modules/msm.ko outputs/display-probe-03/payload/dtb/sdm429-lenovo-tbx505x.dtb outputs/native-stage-b-02-evidence.tar.gz outputs/native-stage-b-02/kernel-continuous.log > "$out/rechecked-input-identities.sha256"
python3 session-files/clock-rcg-audit.py > "$out/final-evidence-verification.txt"
(cd "$out"; find . -type f ! -name analysis-manifest.sha256 -print0 | sort -z | xargs -0 sha256sum) > "$out/analysis-manifest.sha256"
(cd "$out"; sha256sum -c analysis-manifest.sha256) >/dev/null
tar -czf "$bundle" -C outputs clock-rcg-investigation-01
sha256sum "$bundle"
find "$out" -maxdepth 1 -name '*.md' -printf '%f\n' | sort
