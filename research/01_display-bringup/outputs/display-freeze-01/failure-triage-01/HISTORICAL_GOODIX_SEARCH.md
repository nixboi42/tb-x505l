# Historical touch evidence

Offline recursive text/log search and read-only tar-member search covered native Probe-05..10 and Probe-12 bundles. Probe-11 was a static STOP, not a hardware boot. Coverage and matching paths/counts/hashes are preserved in raw/historical-search-coverage.json, historical-archive-goodix-hits.json and historical-goodix-index.json. Lack of a hit means only absence in captured window, not a proven healthy touchscreen.

| Probe/evidence | Result |
|---|---|
| Probe-05 native-stage-b-04 |24 text/members searched; no error found|
| Probe-06 native-stage-b-05 |175 searched; no error found|
| Probe-07 native-stage-b-06 |176 searched; no error found|
| Probe-08 native-stage-b-07 |175 searched; kernel-live.log starts touch errors412.730227, read10/814e,-5|
| Probe-09 native-stage-b-08 |176 searched; immediate bundle no error; same prior boot's later capture before Probe-10 has repeated-5 (visible wrapped tail5280.862349)|
| Probe-10 native-stage-b-09 |177 searched; errors in pre-reboot-current refer previous Probe-09 boot, not proof of Probe-10 onset|
| Probe-12 immediate bundle |170 searched; no error within early captured window|
| Probe-12 same boot late journal before clean reboot |first530.829992; repeated-5 and one-110; proves pre-clean recurrence|
| Earlier Probe-03 boot, instrumentation-build-04 pre-reboot |boot5aa94afb…; read10/write1 errors around1927–1930; additional pre-clean history, outside requested05..12 range|

No observed device removal/rebind/reset accounts for these faults. Reports had focused display behavior; historical touch failure was not a controlled touch test. Errno/register/operation recurrence strongly argues against touchscreen failure being introduced by cleanup, while not identifying touch root cause. Controller timeout, remote-I/O, reset, PM and generic transfer-error terms were also inspected in preserved logs/source; no positively logged shared-resource collapse was recovered.
