# GPU devfreq independently assessed

Exact device: `devfreq 1c00000.gpu`, reviewed DT compatible `qcom,adreno-505.0`, `qcom,adreno`. It is **not** the display controller at1a01000. A530-named PM4/PFP firmware files are used by the A5xx support path and do not make this hardware an Adreno530.

Raw warning at506.033412,508.706982,508.853359 and509.436657:

```text
devfreq 1c00000.gpu: Couldn't update frequency transition information.
```

First warning precedes the framebuffer warning507.127054 and the journal's final command records. Its embedded source time was not logged, so do not merge it into the precise packet nanosecond sequence.

## Matching source meaning

drivers/devfreq/devfreq.c:344–387, devfreq_set_target:

- Calls profile->target; an error here returns **before** this warning.
- After callback success, updates transition notification, then calls devfreq_update_status.
- devfreq_update_status looks up previous_freq and new_freq in the exact freq_table; either missing level returns-EINVAL through devfreq_get_freq_level (165–174).
- Failure of this statistics update emits the warning; previous_freq/resume_freq are still updated, and the function returns target's prior result, not the statistics error.

Thus this warning strongly indicates a frequency-table/statistics mismatch, not an OPP hardware failure assertion. Which old/new frequency failed membership was not logged; rounded current/initial frequency versus OPP entries is a candidate, not a measured root cause. Reviewed DT entries include19.2,216,300,375,400,450 MHz; live filtered table/previous/new values are absent.

Important caveat: msm_gpu_devfreq.c's target itself can stash idle_freq or call gpu_set_freq/dev_pm_opp_set_rate and return0 without reporting every underlying hardware result. Therefore target-callback success does **not** prove successful clock/regulator programming either. Record its actual operation/return/rate separately before attributing hardware failure.

## How far GPU initialization reached

Component binding505.777246, firmware loading505.851160/505.852569 and SECVID_TRUST fallback505.854277 establish substantial A5xx setup; active devfreq warnings establish a registered devfreq instance. They do not prove successful rendering, GPU job completion or exact post-init power state. Duplicate debugfs names are not reported kernel memory faults.

vdd/vddcx dummy-regulator messages mean dedicated supplies were not obtained from this DT path. They precede the warnings and warrant future capture of actual power-domain/OPP status; they are not measured rail collapse. GPU clocks and display clocks are distinct consumers. No trace links this warning to DSI pixel-clock loss, GPU reset, IOMMU fault, job timeout, panic or networking failure.

## Causal conclusions

The statistics warning site itself logs and continues; it is not a deliberate hang/network teardown path. It may impair frequency accounting, and an independent GPU power/clock problem could affect acceleration or stability, but neither is proven here. CPU fbcon rendering does not require a successful Adreno render. Confidence high in source-correlated statistics interpretation, low in GPU as the visible-display cause, very low in a proven SSH-loss mechanism.

Next run can stream old/new/table membership, actual clock/OPP target return, GPU runtime PM and reset/job-error counters at existing operations, bounded to first failure. No devfreq policy, GPU enable, regulator or OPP change is proposed. Built-in devfreq source identity remains RELATED_SOURCE.
