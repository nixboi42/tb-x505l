#!/bin/bash
set -euo pipefail
task_logger_pid=$(pgrep -f '^python3 session-files/host-display-recheck.py --host <LAN-IP> --command-file outputs/display-freeze-01/cleanup-regression-03/hardware-scripts/kernel-follow.sh --output outputs/display-freeze-01/cleanup-regression-03/kernel-live.txt$')
[[ "$task_logger_pid" =~ ^[0-9]+$ ]]
task_sshpass_pid=$(pgrep -P "$task_logger_pid" -x sshpass)
[[ "$task_sshpass_pid" =~ ^[0-9]+$ ]]
task_ssh_pid=$(pgrep -P "$task_sshpass_pid" -x ssh)
[[ "$task_ssh_pid" =~ ^[0-9]+$ ]]
printf 'FINALIZE_HOST_LOGGER python=%s sshpass=%s ssh=%s\n' "$task_logger_pid" "$task_sshpass_pid" "$task_ssh_pid"
kill -TERM "$task_ssh_pid"
