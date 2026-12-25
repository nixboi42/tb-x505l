# USB / APSD audit

Status: donor logic preserved and tested in a host harness; native USB policy and hardware driver UNPORTED.

USB presence comes from USBIN status plus board GPIO interpretation; VBUS is read through the charger ADC path, not a guessed voltage. APSD_STATUS done and APSD_RESULT select UNKNOWN/SDP/CDP/DCP/OCP/FLOAT/QC types. SDP100mA/500mA and CDP1.5A retain capability-aware selection. DCP2A is a policy target subject to lower capability/AICL/thermal votes, not a universal input limit. QC/HVDCP and Type-C source-high constants include3A generic values; exact stock qcom,hvdcp-disable is present and PMI632 sets pd_not_supported. Preserve capability gating; no fast-charge feature was enabled.

Pogo overrides APSD on active-low board state; Y-cable/THUB can override that result. This changes ICL override and AICL restart behavior. Host tests exercised UNKNOWN/read-error, SDP/CDP/DCP/OCP/FLOAT/HVDCP2/HVDCP3, QC override, POGO and THUB precedence. They do not establish physical charger capability.

Extcon emits USB/USB_HOST and properties; native extcon-provider exists. It is a notification boundary, not a replacement for USB-ID ADC/support-strap/off-mode input. Current drivers/usb has no read_otg_id_adc, ycable_need_support or off_mode provider (raw/native-api-audit.json). Donor provider in phy-msm-usb.c reads VADC_AMUX1_GPIO, compares physical microvolts against60000 and 600000 and samples board GPIO 127. Its ADC read error becomes0 in one path, which can misclassify an unpowered hub; the port must propagate an invalid state and inhibit affected source/input transitions, not repeat that error coercion.

Native IIO processed voltages generally use IIO channel units; explicitly verify the selected VADC channel and scale to donor microvolts once. USB role/OTG/board-route ownership must prevent simultaneous source/sink/backfeed. No Android PHY directory or CONFIG_KERNEL_CUSTOM_P407 bypass was imported.

Future conservative fast-charge design can keep stock HVDCP-disable/PD unsupported and stock 2A ceiling while preserving APSD/AICL/fault handlers. It cannot delete unknown pogo/Y-cable states or pretend every input is DCP.
