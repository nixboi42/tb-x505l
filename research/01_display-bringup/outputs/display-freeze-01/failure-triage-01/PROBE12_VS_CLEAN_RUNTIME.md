# Frozen Probe-12 versus clean runtime

Reference boot<UUID>, exact preserved pre-clean capture plus frozen immediate/native evidence. Clean boot<UUID>. Compare lifecycle state and observation coverage, not only source.

| Observation | Probe-12 | Clean | Assessment |
|---|---|---|---|
| Goodix boot binding |ID9111/version4011; input4; dummy AVDD28|same|RELEVANT: pre-existing integration|
| QUP adapter |78b7000/default100kHz|same|RELEVANT; no changed bus|
| First Goodix error |530.829992, read10/814e,-5; later one-110|516.746662, read10/814e,-110 then-5|RELEVANT: same persistent fault before cleanup; onset/first errno variation POSSIBLY_RELEVANT|
| Correct display |user fully usable/brightness works|user all fine, blank/unblank returned image|RELEVANT successful initial reproduction|
| DCS while touch failing |535.075188 brightness51; IRQ-DONE535.075250;536.646648/537.281641 DONE|failed write with no per-command trace|RELEVANT: historical display command path works despite touch errors|
| Display idle state |pre-clean bl_power4; clock enables0|pre-test600.50 and triage bl_power4/enables0, DSI/DPU suspended|RELEVANT: idle state not exclusive to clean|
| Active PM/VCCA/PLL |ret0,1.14V, lock1 including after touch failure|initial image works; later off-state rails|POSSIBLY_RELEVANT; different sampled states, not proven rail regression|
| Expected CCF rates |VCO1713.6/pixel71.4/byte53.55MHz|same cached rates|RELEVANT; does not prove transient live rates|
| HS timeout |sampled flag1 in frame1, usable image; later commands DONE|not sampled/logged|POSSIBLY_RELEVANT observational gap, not proven difference|
| Detailed tracing |bounded Probe-12 readers/timers/buffers|removed as planned|RELEVANT observability/timing difference; not proof of cleanup causation|
| Missing GPU supplies, devfreq accounting, duplicate debugfs, sys_imageblit, Venus/sensor warnings |present class|present class|LIKELY_NOISE for current touch onset; no new collapse|
| Full touch regulator/IRQ matched snapshot |not preserved at onset|captured long after onset|UNKNOWN; cannot manufacture direct voltage comparison|

Probe-12 failure TSV contains91,950 journal error records through2860.350925 (91,949 EIO, one ETIMEDOUT). Its immediate post-insertion bundle alone lacked errors because it ended early; late same-boot journal establishes the contrary. Broad display source review was not repeated. Prior comparison found no Goodix/I2C/input/panel/DT/regulator cleanup delta and panel/DTS byte identity; timing effects of removed traces cannot be absolutely excluded without a separately authorized experiment.
