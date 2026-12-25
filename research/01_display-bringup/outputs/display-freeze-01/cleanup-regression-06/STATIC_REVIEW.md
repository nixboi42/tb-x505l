# C1-only subtraction

Starting point: canonical subtract05 MSM80c8db455ddb8f2f94ad6d5c90076835a59d73e50baf5c35b2daeae11276bb81. Use existing05 audit; no repartition or historical analysis.

C1: remaining tbx04 buffered first-two-command collector: synchronous RCG/CBCR/CCF/DSI/PHY reads, timestamps,192-event/four-IRQ records/counters, atomic IRQ reservation/release-acquire publication, deferred flush, DMA-byte capture, command boundary/window/sequence support, GCC diagnostic mapping, buffered PLL callback and its prototype/VCO-pointer support. Remove its header consumption/header, host calls/fields, IRQ timestamp/recording, and two PHY callback calls. The callback is part of the buffered collector, not the retained direct PLL lock observation.

C2 stays: sparse regulator VCCA enabled/voltage log; direct PLL-lock log; power PM/rate/enable logs with their original timestamp/clock getters; sparse host-enable TBX06 snapshot/logger. No C2 helper/counter or synchronization removed. Ambiguous legacy error-clear counters are retained beside functional error clearing. Functional command mutex, interrupt spinlock, DMA writes/barrier/completion/200ms wait, PM/OPP/clock ordering/error paths, panel and stock PHY timing unchanged.

Mandatory gates: exact baseline file identity; only the stated four-file delta (collector header deleted, host and PHY12nm/header changed); functional call sequence equality; C2 log/helper equality; strict patch whitespace/git diff --check; binary collector absence and C2 presence; ABI/package PASS. Gate receipts and exact patch record results. No tablet access before all gates pass.

Source/static gates PASS: exact baseline93,829 files/100 symlinks verified; after93828 files with only stated three modified files and one deleted header. Functional call sequences and C2 logging/helper sequences match; strict patch whitespace and diff-check pass. Diff301 deletions/2 blank-line additions. No executable code added. Empty retain_opp branch and original functional OPP result assignment retained conservatively; no behavioral rewrite. Build/binary/ABI/package results recorded separately.
