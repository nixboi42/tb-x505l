#!/bin/sh
set -eu
HERE=$(CDPATH= cd "$(dirname "$0")" && pwd -P)
printf 'Post-probe capture; no module unload or reboot.\n'
"$HERE/90-capture-everything.sh"
printf 'Preserve/copy the entire state/logs directory before rebooting.\n'
