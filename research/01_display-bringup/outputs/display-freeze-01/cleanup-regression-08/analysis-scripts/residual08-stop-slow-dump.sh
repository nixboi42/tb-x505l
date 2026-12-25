#!/bin/bash
set -euo pipefail
test "$(tr '\0' ' ' </proc/13/cmdline)" = 'python3 session-files/residual08-binary.py '
test "$(tr '\0' ' ' </proc/20/cmdline)" = "llvm-readelf-22 -rW $PWD/outputs/display-freeze-01/cleanup-regression-07/msm.unstripped.ko "
kill -TERM 13 20
