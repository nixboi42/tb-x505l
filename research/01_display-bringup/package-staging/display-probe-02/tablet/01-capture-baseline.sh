#!/bin/sh
set -eu
HERE=$(CDPATH= cd "$(dirname "$0")" && pwd -P)
printf 'Baseline capture; no system configuration changes.\n'
"$HERE/90-capture-everything.sh"
