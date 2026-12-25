#!/bin/bash
set -euo pipefail
out=outputs/native-stage-b-02
python3 session-files/probe03-check-prior.py > "$out/prior-preservation-verdict.txt"
cp outputs/abi-repair-01/ABI_REPAIR_RESULT.md "$out/ABI_REPAIR_RESULT.md"
cp outputs/abi-repair-01/MODULE_ABI_COMPARISON.md "$out/MODULE_ABI_COMPARISON.md"
cp outputs/display-probe-03.tar.gz "$out/display-probe-03-original.tar.gz"
cp outputs/SESSION_REPORT.md "$out/SESSION_REPORT-at-verdict.md"
mkdir "$out/host-session-tools"
cp session-files/host-probe03.py session-files/probe03-*.sh session-files/probe03-*.py "$out/host-session-tools/"
printf '\n## Most informative trace lines (18)\n\n```text\n' >> "$out/NATIVE_STAGE_B_02_RESULT.md"
cat "$out/trace-most-informative.txt" >> "$out/NATIVE_STAGE_B_02_RESULT.md"
printf '```\n' >> "$out/NATIVE_STAGE_B_02_RESULT.md"
cp "$out/NATIVE_STAGE_B_02_RESULT.md" outputs/NATIVE_STAGE_B_02_RESULT.md
cd "$out"
find . -type f ! -name evidence-manifest.sha256 -exec sha256sum {} + | sort > evidence-manifest.sha256
sha256sum -c evidence-manifest.sha256 > ../native-stage-b-02-manifest-verification.txt
cd ..
tar -czf native-stage-b-02-evidence.tar.gz native-stage-b-02
sha256sum native-stage-b-02-evidence.tar.gz > native-stage-b-02-evidence.sha256
gzip -t native-stage-b-02-evidence.tar.gz
cat native-stage-b-02-evidence.sha256
