# Touch/display resources: clean DT and stock comparison

Clean DT is byte-identical to frozen Probe-12 (58edf1e2…da8d). Stock conclusions use existing extracted TB-X505L ROW candidates, not a new firmware audit. All six recovered Goodix overlay candidates agree on bus/address and GPIO numbers. The exact overlay selected by Lenovo's bootloader remains unproven; board8/2 overlay19 is the closest board candidate.

| Resource | Touch | Display/backlight | Relationship |
|---|---|---|---|
| Transport |BLSP1 QUP3 i2c@78b7000,0x5d|DSI0, not I2C|INDEPENDENT|
| Reset pins |TLMM64|TLMM60|INDEPENDENT leaf pins|
| IRQ pins |TLMM65|DSI/MDP GIC IRQs|INDEPENDENT|
| Power enables |TLMM16 fixed vddio_ts|TLMM4 panel-backlight-enable hog|INDEPENDENT pins; physical rails UNKNOWN|
| GPIO bank / pinctrl |1000000.pinctrl TLMM|same TLMM|SHARED controller; not same pins|
| Bus pads |TLMM10/11 blsp_i2c3|DSI PHY lanes|INDEPENDENT|
| Core/branch clocks |GCC QUP3 apps +BLSP1 AHB|GCC MDSS pixel/byte/esc/bus/iface +DSI PLL|INDEPENDENT leaf clocks|
| Clock-controller provider |1800000.clock-controller GCC|same GCC|SHARED provider; no shared failing branch shown|
| Known supplies |VDDIO→vddio_ts, AVDD28→dummy|DSI vdda→s3, vddio→l6, PHY vcca→l3|INDEPENDENT identified consumers; AVDD28 physical rail UNKNOWN|
| PM domain |QUP runtime PM, no display-domain DT link|MDSS display domain/runtime PM|INDEPENDENT modeled domains; hidden hardware ancestry UNKNOWN|
| PMIC/board source |GPIO-powered touch physical feed unresolved|PM8953 display rails; panel node lacks supply|UNKNOWN physical sharing|

Stock overlays:goodix,gt9xx,address5d; reset64, power_ldo16, irq65; int-output-low/high/input/default pinctrl states; ESD protection/configuration/INT-sync options enabled; power-off-sleep0. Base symboli2c_3 resolves/soc/i2c@78b7000. No explicit AVDD28/VDDIO regulator phandle on those stock touch nodes. Legacy stock GPIO flags0 cannot be interpreted as an electrical polarity discrepancy without its driver sequencing.

Current node provides interrupt65 falling-edge and reset-gpios64 active-low, VDDIO fixed GPIO16; it lacks irq-gpios and AVDD28-supply. Matching Goodix source requires both optional GPIO descriptors to use reset/INT synchronization and configuration loading. Without the IRQ descriptor it takes IRQ_PIN_ACCESS_NONE: system sleep only disables/enables IRQ; normal reset descriptor is requested ASIS. This is a concrete static integration limitation and useful isolated-touch hypothesis, NOT a proven cause or cleanup delta. The vendor ESD monitor is not established in the mainline stack.

Panel reset60 is active-low, backlight-enable4 output-high; brightness uses panel DCS, not GPIO16. Stock host has separate supply descriptors and panel supply entries on some candidates, but no recovered property proves a shared touch/display physical rail. Full selected properties/fixups are preserved in raw stock-resource JSON; no DT was changed.
