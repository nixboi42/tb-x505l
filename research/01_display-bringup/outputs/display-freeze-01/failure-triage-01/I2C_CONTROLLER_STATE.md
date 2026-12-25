# QUP controller and bus

Live binding:78b7000.i2c→i2c_qup; compatibleqcom,i2c-qup-v2.2.1; i2c-0 remains registered. Boot log says default100kHz clock-frequency. Sysfs-known bus0 client is Goodix0-005d only; no second client exists to provide a same-adapter control comparison. No scan/transaction was issued.

| Passive observation at uptime1391–1397 | Value |
|---|---|
| Controller runtime_status |active|
| control / autosuspend_delay_ms |auto /1000|
| active / suspended accounting |923190 /467717 ms|
| GCC_BLSP1_QUP3_I2C_APPS core |19.2MHz, prepare/enable1/1, enabledY|
| GCC_BLSP1_AHB iface |prepare/enable2/1, enabledY; summary rate0 is not a measured dead clock|
| I2C pin mux |GPIO10/11, blsp_i2c3, function3|
| QUP IRQ33 |+240 over5s|

Goodix's own runtime_status is unsupported; its automatic power-control attribute does not establish a working runtime suspend implementation. Optional autosuspend sysfs reads returning I/O error are not bus transactions or proof of controller failure.

No controller-specific raw bus_err/qup_err is exposed in the passive capture; no arbitrary MMIO read was attempted. The only fault evidence is returned I2C status. Active controller and enabled clocks refute a permanently suspended snapshot, not an earlier autosuspend race. Both I2C pads read low during repeated transactions; a single snapshot does NOT establish a stuck-low bus. QUP runtime callbacks enable/disable clocks; transition timing was not captured. No logged separate controller PM error accompanies onset.
