#!/bin/bash
set -euo pipefail
host=outputs/native-stage-b-02
stage=$host/deployment
mkdir "$stage"
cp -a outputs/display-probe-03 "$stage/package"
mkdir "$stage/tools"
for pair in baseline:probe03-baseline.sh abi:probe03-abi.py package:probe03-package.py common:probe03-common.sh capture:probe03-capture.sh preflight:probe03-preflight.sh support:probe03-support.sh companion:probe03-companion.sh msm-once:probe03-msm-once.sh; do
    name=${pair%%:*}; src=${pair#*:}; ext=${src##*.}
    cp "session-files/$src" "$stage/tools/$name.$ext"
    sed -i 's/\r$//' "$stage/tools/$name.$ext"
    chmod 755 "$stage/tools/$name.$ext"
done
find "$stage/package" -type f -exec chmod 644 {} +
for f in "$stage"/tools/*.sh; do sh -n "$f"; done
python3 -m py_compile "$stage/tools/abi.py" "$stage/tools/package.py"
# Bytecode is only host validation, not deployment payload.
find "$stage/tools/__pycache__" -type f -exec unlink {} \;
rmdir "$stage/tools/__pycache__"
(cd "$stage"; find tools -type f -exec sha256sum {} + | sort > TOOLS.sha256)
(cd "$stage/package"; sha256sum -c SHA256SUMS)
tar -czf "$host/probe03-deployment.tar.gz" -C "$stage" package tools TOOLS.sha256
sha256sum "$host/probe03-deployment.tar.gz"
