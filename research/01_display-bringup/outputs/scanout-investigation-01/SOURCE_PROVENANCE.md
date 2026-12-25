# Offline source provenance

Snapshot source: `/home/user/tbx505x/session-2026-09-27/clock-fix-build-05/source` in Debian WSL. It is the disposable Probe-05 custom-module build basis, not a new build or the stock kernel's proven exact source.

Git HEAD: `57ea9b913b941efb86215f9997e13c8ad7172986`.

Tracked diff SHA256 before/after read-only source collection: `831b2121f2d6a9de20ffc85ccf275929492bad3bdd65f9332a2c184baced2880`.

Recorded tracked status:8 existing modified files,248 insertions/21 deletions. The custom PHY and tracing sources already present in this build are not new investigation changes. No source edit or rebuild occurred.

The collection script only copies existing selected source files into this investigation's snapshot, without overwriting existing snapshot files. The adjacent SOURCE_SHA256SUMS identifies every copied file. Kernel source macros/function names are the primary anchors; line numbers refer to these snapshots. Reports mark source-derived behavior separately from live measurements.

Built-in fbdev, DRM core and devfreq code remains RELATED_SOURCE to the live stock kernel. Live warning strings correlate with inspected source, but full build/source-revision identity is not claimed. The custom MSM and custom panel code are tied to the previously preserved Probe-05 build/package provenance.

Input bundle and104-file manifest were verified without changing original evidence. The latest user request was read from attachment `<UUID>/Pasted text.txt`. No network or tablet command was used during this task.
