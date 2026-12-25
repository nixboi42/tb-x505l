#!/bin/sh
# Run manually as kerem. The panel will light briefly during recovery.
set -eu
export WAYLAND_DISPLAY=${WAYLAND_DISPLAY:-wayland-0}
errors() {
    journalctl -k -q --since '5 seconds ago' -g 'Goodix-TS 0-005d: Error .*0x814e: -5' | wc -l
}
off() { [ "$(wlopm)" = 'DSI-1 off' ]; }
off || { echo 'Expected only DSI-1, powered off'; exit 1; }
if [ "$(errors)" -lt 20 ]; then
    echo 'No sustained Goodix error burst detected'
    exit 0
fi
off || exit 1
trap 'wlopm --off DSI-1' EXIT
trap 'exit 1' INT TERM HUP
wlopm --on DSI-1
sleep 9
wlopm --off DSI-1
trap - EXIT INT TERM HUP
sleep 10
off && [ "$(errors)" -eq 0 ] || { echo 'Recovery failed'; exit 1; }
echo 'Panel off, no Goodix errors in the last five seconds'
