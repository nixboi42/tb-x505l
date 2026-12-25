# First blocker: CHARGER_DT_MISSING

Confidence: high for current Linux DT diagnosis. The reviewed boot and live DT have PM8953/PMI632 SPMI parents and ADCs, but no charger node/compatible anywhere. No charger platform child exists; power_supply is empty; no charger probe failure/deferred dependency was reported. Thus the first hardware-description layer is missing before a charger can be probed.

The current tree also lacks QG and battery profiles, and audited older-family drivers do not match stock PMI632 SMB5/QG. These observations constrain the future design; no speculative fix chain was undertaken. Final classification remains CHARGER_DT_MISSING, not KERNEL_CONFIG_MISSING or a claimed successful DT-only remedy.

Stock X505L SDM429 evidence supports SMB5/QG at PMI632 USID2, but exact X505X GPIOs, profile, safety policy and pack ID remain unvalidated. No X505L-only data can be applied on the strength of shared SoC/board tuples.

Stop condition reached. No patch created, build, deployment, reboot or charging-policy change.
