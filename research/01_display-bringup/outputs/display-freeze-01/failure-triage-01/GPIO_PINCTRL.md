# Passive GPIO/pinctrl observations

Existing TLMM debug output was read; no GPIO export, direction change, request, toggle or reset was made.

| Pin | Role | Captured direction/value/function | Conclusion |
|---|---|---|---|
|64|Goodix reset active-low|input/high, function0,2mA pull-down; GPIO requested|Not observed held low/reset. Input direction agrees ASIS request; reset sequence not established|
|65|Goodix IRQ|input/high,function0,2mA pull-down; pinmux UNCLAIMED|IRQ47 registered and incrementing. UNCLAIMED pinmux is not proof IRQ absent; static high level is not edge-history|
|16|Touch power enable|output/high,function0,2mA pull-down|Enable asserted; actual rail voltage UNKNOWN|
|10/11|QUP3 pads|input/low,function3,2mA no pull; owned78b7000.i2c|Correct blsp_i2c3 mux. Simultaneous low samples during transfers cannot diagnose stuck bus|
|60|Panel reset active-low|output/low,function0,8mA no pull|Asserted physical reset in display-off snapshot; distinct from touch64|
|4|Panel backlight enable|output/high,function0,8mA no pull|GPIO hog remains enabled; separate from DCS brightness|

No passive evidence proves touch held in reset. Electrical integrity/pull-ups, startup edge ordering and transient pin state are UNKNOWN. Stock shares the touch pin numbers and has explicit INT-direction states; that distinction is static, not a new mutation or proof of root cause.
