# Focused stock delay cross-check

Scope: residual init/PHY-ready/panel-on boundaries only, using already preserved local stock DT and closest Qualcomm source. No broad stock timing/rate investigation repeated. Firmware is TB-X505L; exact Lenovo kernel source identity remains unproven.

* Closest legacy mdss_dsi_12nm_phy_config writes timing/lane registers then wmb(), without a new sleep after PHY configuration. Current working and clean dsi_12nm_phy_enable perform the same existing programming; no difference in wait requirements was recovered here.
* Closest 12nm PLL util prepare sequence SYS_CTRL=0x49, wmb(), udelay(5), SYS_CTRL=0xc9, wmb(), udelay(50), lock check is retained in BOTH current modules. These explicit stock/reference delays are not missing.
* Raw stock INX command waits: ordinal201 payload0700 120ms; ordinal207 payload1100 60ms; ordinal209 payload2900 10ms. The common panel source retains msleep(120), msleep(60), usleep_range(10000,11000). The panel is byte-identical between compared trees. Reset 1/1/10ms waits also remain.
* Stock DT explicitly contains qcom,mdss-dsi-post-init-delay=<1>; saved parser assigns post_init_delay. The recovered reference files have no runtime consumer for this field. Consequently the exact unit/use/boundary of an additional applied stock wait is UNKNOWN here, not proof of a missing clean delay. This property and panel implementation are also unchanged between working and failed stacks. The known post-command 10ms wait must not be conflated with this property.

No proven stock settle delay absent ONLY from the clean startup path was found. A device-specific extra wait may exist outside the recovered closest reference; do not claim complete Lenovo runtime equivalence. No delay is added or proposed as the immediate next experiment while an explicit live residual remains.
