# Next action (proposed, needs Kerem's go-ahead)

Compile-only: a small read-only PMI632 QG telemetry driver in a new worktree (~/tbx505x/worktrees/battery-telemetry-src),
binding only to QG 0x4800 with regmap reads of STATUS1, LAST_ADC_V, LAST_ADC_I (double-read for coherency). Expose
a power_supply "battery" with PRESENT, VOLTAGE_NOW, CURRENT_NOW (and STATUS derived read-only from CHGR_STATUS1), and no
CAPACITY. No writes anywhere, no SMB5 binding, no SDAM writes. Host unit tests for conversions. No deployment until a
separate approved live step.
