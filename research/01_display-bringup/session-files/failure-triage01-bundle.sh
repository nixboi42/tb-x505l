#!/bin/bash
set -eu
cd /mnt/c/Users/user/Documents/Codex/2026-09-27/files-pasted-by-the-user-we/outputs/display-freeze-01
triage=failure-triage-01
bundle=FAILURE_TRIAGE_01_EVIDENCE.tar.gz
[ ! -e "$bundle" ] && [ ! -e "$bundle.sha256" ]
[ ! -e "$triage/SHA256SUMS" ]
for name in 00-SUMMARY FAILURE_TIMELINE GOODIX_ERRORS I2C_CONTROLLER_STATE TOUCH_DISPLAY_RESOURCE_MAP REGULATORS GPIO_PINCTRL BRIGHTNESS_FAILURE DSI_TIMEOUT_RELATION COMMAND_PATH_STATE SYSTEM_HEALTH PROBE12_VS_CLEAN_RUNTIME HISTORICAL_GOODIX_SEARCH ROOT_CAUSE_RANKING NEXT_ACTION METHODOLOGY; do
    test -s "$triage/$name.md"
done
test -s "$triage/raw/final-journal-goodix-errors.tsv"
test -s "$triage/raw/final-capture-verification.json"
(
    cd "$triage"
    find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS
    sha256sum -c SHA256SUMS
)
tar -czf "$bundle" "$triage"
sha256sum "$bundle" > "$bundle.sha256"
sha256sum -c "$bundle.sha256"
tar -tzf "$bundle" | wc -l
cat "$bundle.sha256"
