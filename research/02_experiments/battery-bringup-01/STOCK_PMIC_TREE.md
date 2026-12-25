# Stock PMIC tree

Source: stock SDM429 base candidate-001. SAME_FAMILY_LIKELY topology; SKU-specific settings are VARIANT_SPECIFIC/UNKNOWN for TB-X505X. Not an applied base+overlay tree.

Every property below retains exact bytes as hexadecimal. Missing status means enabled by the usual OF availability rule; inherited interrupt-parent is recorded in its ancestor. Numeric phandles are original stock-local IDs and cannot be pasted into the live tree. Complete profile tables are also available in BATTERY_PROFILE.md and selected-power-tree.json.

## `/soc/pinctrl@1000000/pmx-uartconsole`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/pinctrl@1000000/pmx-uartconsole/uart_console_active`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| phandle | `<0x177>` | `00000177` | — |

## `/soc/pinctrl@1000000/pmx-uartconsole/uart_console_active/mux`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"gpio4", "gpio5"` | `6770696f34006770696f3500` | — |
| function | `"blsp_uart2"` | `626c73705f756172743200` | — |

## `/soc/pinctrl@1000000/pmx-uartconsole/uart_console_active/config`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"gpio4", "gpio5"` | `6770696f34006770696f3500` | — |
| drive-strength | `<0x2>` | `00000002` | — |
| bias-disable | `(boolean/empty)` | `` | — |

## `/soc/pinctrl@1000000/pmx-uartconsole/uart_console_sleep`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| phandle | `<0x178>` | `00000178` | — |

## `/soc/pinctrl@1000000/pmx-uartconsole/uart_console_sleep/mux`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"gpio4", "gpio5"` | `6770696f34006770696f3500` | — |
| function | `"blsp_uart2"` | `626c73705f756172743200` | — |

## `/soc/pinctrl@1000000/pmx-uartconsole/uart_console_sleep/config`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"gpio4", "gpio5"` | `6770696f34006770696f3500` | — |
| drive-strength | `<0x2>` | `00000002` | — |
| bias-pull-down | `(boolean/empty)` | `` | — |

## `/soc/pinctrl@1000000/usbc_int_default`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| phandle | `<0x194>` | `00000194` | — |

## `/soc/pinctrl@1000000/usbc_int_default/mux`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"gpio97", "gpio131"` | `6770696f3937006770696f31333100` | — |
| function | `"gpio"` | `6770696f00` | — |

## `/soc/pinctrl@1000000/usbc_int_default/config`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"gpio97", "gpio131"` | `6770696f3937006770696f31333100` | — |
| drive-strength | `<0x2>` | `00000002` | — |
| bias-pull-up | `(boolean/empty)` | `` | — |

## `/soc/pinctrl@1000000/pmx_qdsd_clk/clk_spmi`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| phandle | `<0x1a3>` | `000001a3` | — |

## `/soc/pinctrl@1000000/pmx_qdsd_clk/clk_spmi/config`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"qdsd_clk"` | `716473645f636c6b00` | — |
| bias-pull-down | `(boolean/empty)` | `` | — |
| drive-strength | `<0x2>` | `00000002` | — |

## `/soc/pinctrl@1000000/pmx_qdsd_cmd/cmd_spmi`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| phandle | `<0x1a9>` | `000001a9` | — |

## `/soc/pinctrl@1000000/pmx_qdsd_cmd/cmd_spmi/config`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"qdsd_cmd"` | `716473645f636d6400` | — |
| bias-pull-down | `(boolean/empty)` | `` | — |
| drive-strength | `<0xa>` | `0000000a` | — |

## `/soc/pinctrl@1000000/pmx_qdsd_data0/data0_spmi`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| phandle | `<0x1af>` | `000001af` | — |

## `/soc/pinctrl@1000000/pmx_qdsd_data0/data0_spmi/config`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"qdsd_data0"` | `716473645f646174613000` | — |
| bias-pull-down | `(boolean/empty)` | `` | — |
| drive-strength | `<0x2>` | `00000002` | — |

## `/soc/pinctrl@1000000/pmx_qdsd_data3/data3_spmi`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| phandle | `<0x1bf>` | `000001bf` | — |

## `/soc/pinctrl@1000000/pmx_qdsd_data3/data3_spmi/config`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"qdsd_data3"` | `716473645f646174613300` | — |
| bias-pull-down | `(boolean/empty)` | `` | — |
| drive-strength | `<0x8>` | `00000008` | — |

## `/soc/pinctrl@1000000/usb_int_pin`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/pinctrl@1000000/usb_int_pin/usb_int_active`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| phandle | `<0x1eb>` | `000001eb` | — |

## `/soc/pinctrl@1000000/usb_int_pin/usb_int_active/mux`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"gpio86"` | `6770696f383600` | — |
| function | `"gpio"` | `6770696f00` | — |

## `/soc/pinctrl@1000000/usb_int_pin/usb_int_active/config`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"gpio86"` | `6770696f383600` | — |
| drive-strength | `<0x6>` | `00000006` | — |
| bias-pull-up | `(boolean/empty)` | `` | — |

## `/soc/pinctrl@1000000/usb_int_pin/usb_int_suspend`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| phandle | `<0x1ec>` | `000001ec` | — |

## `/soc/pinctrl@1000000/usb_int_pin/usb_int_suspend/mux`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"gpio86"` | `6770696f383600` | — |
| function | `"gpio"` | `6770696f00` | — |

## `/soc/pinctrl@1000000/usb_int_pin/usb_int_suspend/config`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"gpio86"` | `6770696f383600` | — |
| drive-strength | `<0x6>` | `00000006` | — |
| bias-pull-up | `(boolean/empty)` | `` | — |

## `/soc/ad-hoc-bus@580000/mas-usb-hs1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| cell-id | `<0x57>` | `00000057` | — |
| label | `"mas-usb-hs1"` | `6d61732d7573622d68733100` | — |
| qcom,buswidth | `<0x4>` | `00000004` | — |
| qcom,agg-ports | `<0x1>` | `00000001` | — |
| qcom,ap-owned | `(boolean/empty)` | `` | — |
| qcom,qport | `<0xc>` | `0000000c` | — |
| qcom,qos-mode | `"fixed"` | `666978656400` | — |
| qcom,prio1 | `<0x1>` | `00000001` | — |
| qcom,prio0 | `<0x1>` | `00000001` | — |
| qcom,connections | `<0x27>` | `00000027` | — |
| qcom,bus-dev | `<0x25>` | `00000025` | — |
| qcom,mas-rpm-id | `<0x2a>` | `0000002a` | — |
| phandle | `<0x1f4>` | `000001f4` | — |

## `/soc/ad-hoc-bus@580000/mas-xi-usb-hs1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| cell-id | `<0x6e>` | `0000006e` | — |
| label | `"mas-xi-usb-hs1"` | `6d61732d78692d7573622d68733100` | — |
| qcom,buswidth | `<0x8>` | `00000008` | — |
| qcom,agg-ports | `<0x1>` | `00000001` | — |
| qcom,qport | `<0xb>` | `0000000b` | — |
| qcom,qos-mode | `"fixed"` | `666978656400` | — |
| qcom,connections | `<0x27>` | `00000027` | — |
| qcom,bus-dev | `<0x25>` | `00000025` | — |
| qcom,mas-rpm-id | `<0x8a>` | `0000008a` | — |
| phandle | `<0x1f5>` | `000001f5` | — |

## `/soc/ad-hoc-bus@580000/slv-usb-hs`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| cell-id | `<0x266>` | `00000266` | — |
| label | `"slv-usb-hs"` | `736c762d7573622d687300` | — |
| qcom,buswidth | `<0x4>` | `00000004` | — |
| qcom,agg-ports | `<0x1>` | `00000001` | — |
| qcom,bus-dev | `<0x25>` | `00000025` | — |
| qcom,slv-rpm-id | `<0x28>` | `00000028` | — |
| phandle | `<0x4e>` | `0000004e` | — |

## `/soc/thermal-zones`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| phandle | `<0x20b>` | `0000020b` | — |

## `/soc/thermal-zones/xo-therm-adc`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x6f 0x32>` | `0000006f00000032` | — |
| thermal-governor | `"user_space"` | `757365725f737061636500` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/xo-therm-adc/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/xo-therm-adc/trips/active-config0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xfde8>` | `0000fde8` | — |
| hysteresis | `<0x3e8>` | `000003e8` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/thermal-zones/xo-therm-buf-adc`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x70 0x3c>` | `000000700000003c` | — |
| thermal-governor | `"user_space"` | `757365725f737061636500` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/xo-therm-buf-adc/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/xo-therm-buf-adc/trips/active-config0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xfde8>` | `0000fde8` | — |
| hysteresis | `<0x3e8>` | `000003e8` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/thermal-zones/aoss0-usr`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"user_space"` | `757365725f737061636500` | — |
| thermal-sensors | `<0x71 0x0>` | `0000007100000000` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/aoss0-usr/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/aoss0-usr/trips/active-config0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1e848>` | `0001e848` | — |
| hysteresis | `<0x3e8>` | `000003e8` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/thermal-zones/mdm-core-usr`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"user_space"` | `757365725f737061636500` | — |
| thermal-sensors | `<0x71 0x1>` | `0000007100000001` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/mdm-core-usr/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/mdm-core-usr/trips/active-config0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1e848>` | `0001e848` | — |
| hysteresis | `<0x3e8>` | `000003e8` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/thermal-zones/lpass-usr`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"user_space"` | `757365725f737061636500` | — |
| thermal-sensors | `<0x71 0x2>` | `0000007100000002` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/lpass-usr/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/lpass-usr/trips/active-config0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1e848>` | `0001e848` | — |
| hysteresis | `<0x3e8>` | `000003e8` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/thermal-zones/camera-usr`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"user_space"` | `757365725f737061636500` | — |
| thermal-sensors | `<0x71 0x3>` | `0000007100000003` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/camera-usr/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/camera-usr/trips/active-config0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1e848>` | `0001e848` | — |
| hysteresis | `<0x3e8>` | `000003e8` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/thermal-zones/cpuss1-usr`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x71 0x4>` | `0000007100000004` | — |
| thermal-governor | `"user_space"` | `757365725f737061636500` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/cpuss1-usr/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/cpuss1-usr/trips/active-config0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1e848>` | `0001e848` | — |
| hysteresis | `<0x3e8>` | `000003e8` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/thermal-zones/apc1-cpu0-usr`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x71 0x5>` | `0000007100000005` | — |
| thermal-governor | `"user_space"` | `757365725f737061636500` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/apc1-cpu0-usr/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu0-usr/trips/active-config0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1e848>` | `0001e848` | — |
| hysteresis | `<0x3e8>` | `000003e8` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/thermal-zones/apc1-cpu1-usr`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x71 0x6>` | `0000007100000006` | — |
| thermal-governor | `"user_space"` | `757365725f737061636500` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/apc1-cpu1-usr/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu1-usr/trips/active-config0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1e848>` | `0001e848` | — |
| hysteresis | `<0x3e8>` | `000003e8` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/thermal-zones/apc1-cpu2-usr`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x71 0x7>` | `0000007100000007` | — |
| thermal-governor | `"user_space"` | `757365725f737061636500` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/apc1-cpu2-usr/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu2-usr/trips/active-config0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1e848>` | `0001e848` | — |
| hysteresis | `<0x3e8>` | `000003e8` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/thermal-zones/apc1-cpu3-usr`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x71 0x8>` | `0000007100000008` | — |
| thermal-governor | `"user_space"` | `757365725f737061636500` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/apc1-cpu3-usr/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu3-usr/trips/active-config0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1e848>` | `0001e848` | — |
| hysteresis | `<0x3e8>` | `000003e8` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/thermal-zones/cpuss0-usr`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x71 0x9>` | `0000007100000009` | — |
| thermal-governor | `"user_space"` | `757365725f737061636500` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/cpuss0-usr/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/cpuss0-usr/trips/active-config0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1e848>` | `0001e848` | — |
| hysteresis | `<0x3e8>` | `000003e8` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/thermal-zones/gpu-usr`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x71 0xa>` | `000000710000000a` | — |
| thermal-governor | `"user_space"` | `757365725f737061636500` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/gpu-usr/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/gpu-usr/trips/active-config0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1e848>` | `0001e848` | — |
| hysteresis | `<0x3e8>` | `000003e8` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/thermal-zones/gpu-step`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0xfa>` | `000000fa` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x71 0xa>` | `000000710000000a` | — |
| thermal-governor | `"step_wise"` | `737465705f7769736500` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/gpu-step/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/gpu-step/trips/gpu-step-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x17318>` | `00017318` | — |
| hysteresis | `<0x0>` | `00000000` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x72>` | `00000072` | — |

## `/soc/thermal-zones/gpu-step/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/gpu-step/cooling-maps/gpu_cdev0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x72>` | `00000072` | — |
| cooling-device | `<0x73 0xffffffff 0xffffffff>` | `00000073ffffffffffffffff` | — |

## `/soc/thermal-zones/hexa-cpu-max-step`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x32>` | `00000032` | — |
| polling-delay | `<0x64>` | `00000064` | — |
| thermal-governor | `"step_wise"` | `737465705f7769736500` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/hexa-cpu-max-step/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/hexa-cpu-max-step/trips/cpu-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x17318>` | `00017318` | — |
| hysteresis | `<0x0>` | `00000000` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x74>` | `00000074` | — |

## `/soc/thermal-zones/hexa-cpu-max-step/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/hexa-cpu-max-step/cooling-maps/cpu0_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x74>` | `00000074` | — |
| cooling-device | `<0x2 0xffffffff 0xfffffffd>` | `00000002fffffffffffffffd` | — |

## `/soc/thermal-zones/hexa-cpu-max-step/cooling-maps/cpu1_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x74>` | `00000074` | — |
| cooling-device | `<0x3 0xffffffff 0xfffffffd>` | `00000003fffffffffffffffd` | — |

## `/soc/thermal-zones/hexa-cpu-max-step/cooling-maps/cpu2_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x74>` | `00000074` | — |
| cooling-device | `<0x4 0xffffffff 0xfffffffd>` | `00000004fffffffffffffffd` | — |

## `/soc/thermal-zones/hexa-cpu-max-step/cooling-maps/cpu3_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x74>` | `00000074` | — |
| cooling-device | `<0x5 0xffffffff 0xfffffffd>` | `00000005fffffffffffffffd` | — |

## `/soc/thermal-zones/apc1-cpu0-step`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x71 0x5>` | `0000007100000005` | — |
| thermal-governor | `"step_wise"` | `737465705f7769736500` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/apc1-cpu0-step/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu0-step/trips/apc1-cpu0-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x19a28>` | `00019a28` | — |
| hysteresis | `<0x3a98>` | `00003a98` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x75>` | `00000075` | — |

## `/soc/thermal-zones/apc1-cpu0-step/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu0-step/cooling-maps/cpu0_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x75>` | `00000075` | — |
| cooling-device | `<0x2 0xfffffffe 0xfffffffe>` | `00000002fffffffefffffffe` | — |

## `/soc/thermal-zones/apc1-cpu1-step`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x71 0x6>` | `0000007100000006` | — |
| thermal-governor | `"step_wise"` | `737465705f7769736500` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/apc1-cpu1-step/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu1-step/trips/apc1-cpu1-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x19a28>` | `00019a28` | — |
| hysteresis | `<0x3a98>` | `00003a98` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x76>` | `00000076` | — |

## `/soc/thermal-zones/apc1-cpu1-step/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu1-step/cooling-maps/cpu1_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x76>` | `00000076` | — |
| cooling-device | `<0x3 0xfffffffe 0xfffffffe>` | `00000003fffffffefffffffe` | — |

## `/soc/thermal-zones/apc1-cpu2-step`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x71 0x7>` | `0000007100000007` | — |
| thermal-governor | `"step_wise"` | `737465705f7769736500` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/apc1-cpu2-step/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu2-step/trips/apc1-cpu2-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x19a28>` | `00019a28` | — |
| hysteresis | `<0x3a98>` | `00003a98` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x77>` | `00000077` | — |

## `/soc/thermal-zones/apc1-cpu2-step/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu2-step/cooling-maps/cpu2_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x77>` | `00000077` | — |
| cooling-device | `<0x4 0xfffffffe 0xfffffffe>` | `00000004fffffffefffffffe` | — |

## `/soc/thermal-zones/apc1-cpu3-step`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x71 0x8>` | `0000007100000008` | — |
| thermal-governor | `"step_wise"` | `737465705f7769736500` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/apc1-cpu3-step/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu3-step/trips/apc1-cpu3-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x19a28>` | `00019a28` | — |
| hysteresis | `<0x3a98>` | `00003a98` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x78>` | `00000078` | — |

## `/soc/thermal-zones/apc1-cpu3-step/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu3-step/cooling-maps/cpu3_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x78>` | `00000078` | — |
| cooling-device | `<0x5 0xfffffffe 0xfffffffe>` | `00000005fffffffefffffffe` | — |

## `/soc/thermal-zones/aoss0-lowf`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"low_limits_floor"` | `6c6f775f6c696d6974735f666c6f6f7200` | — |
| thermal-sensors | `<0x71 0x0>` | `0000007100000000` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |
| tracks-low | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/aoss0-lowf/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/aoss0-lowf/trips/aoss-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1388>` | `00001388` | — |
| hysteresis | `<0x1388>` | `00001388` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x79>` | `00000079` | — |

## `/soc/thermal-zones/aoss0-lowf/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/aoss0-lowf/cooling-maps/cpu0_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x79>` | `00000079` | — |
| cooling-device | `<0x2 0xfffffffc 0xfffffffc>` | `00000002fffffffcfffffffc` | — |

## `/soc/thermal-zones/aoss0-lowf/cooling-maps/cx_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x79>` | `00000079` | — |
| cooling-device | `<0x7a 0x0 0x0>` | `0000007a0000000000000000` | — |

## `/soc/thermal-zones/aoss0-lowf/cooling-maps/modem_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x79>` | `00000079` | — |
| cooling-device | `<0x7b 0x0 0x0>` | `0000007b0000000000000000` | — |

## `/soc/thermal-zones/mdm-core-lowf`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"low_limits_floor"` | `6c6f775f6c696d6974735f666c6f6f7200` | — |
| thermal-sensors | `<0x71 0x1>` | `0000007100000001` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |
| tracks-low | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/mdm-core-lowf/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/mdm-core-lowf/trips/mdm-core-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1388>` | `00001388` | — |
| hysteresis | `<0x1388>` | `00001388` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x7c>` | `0000007c` | — |

## `/soc/thermal-zones/mdm-core-lowf/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/mdm-core-lowf/cooling-maps/cpu0_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x7c>` | `0000007c` | — |
| cooling-device | `<0x2 0xfffffffc 0xfffffffc>` | `00000002fffffffcfffffffc` | — |

## `/soc/thermal-zones/mdm-core-lowf/cooling-maps/cx_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x7c>` | `0000007c` | — |
| cooling-device | `<0x7a 0x0 0x0>` | `0000007a0000000000000000` | — |

## `/soc/thermal-zones/mdm-core-lowf/cooling-maps/modem_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x7c>` | `0000007c` | — |
| cooling-device | `<0x7b 0x0 0x0>` | `0000007b0000000000000000` | — |

## `/soc/thermal-zones/lpass-lowf`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"low_limits_floor"` | `6c6f775f6c696d6974735f666c6f6f7200` | — |
| thermal-sensors | `<0x71 0x2>` | `0000007100000002` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |
| tracks-low | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/lpass-lowf/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/lpass-lowf/trips/qdsp-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1388>` | `00001388` | — |
| hysteresis | `<0x1388>` | `00001388` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x7d>` | `0000007d` | — |

## `/soc/thermal-zones/lpass-lowf/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/lpass-lowf/cooling-maps/cpu0_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x7d>` | `0000007d` | — |
| cooling-device | `<0x2 0xfffffffc 0xfffffffc>` | `00000002fffffffcfffffffc` | — |

## `/soc/thermal-zones/lpass-lowf/cooling-maps/cx_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x7d>` | `0000007d` | — |
| cooling-device | `<0x7a 0x0 0x0>` | `0000007a0000000000000000` | — |

## `/soc/thermal-zones/lpass-lowf/cooling-maps/modem_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x7d>` | `0000007d` | — |
| cooling-device | `<0x7b 0x0 0x0>` | `0000007b0000000000000000` | — |

## `/soc/thermal-zones/camera-lowf`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"low_limits_floor"` | `6c6f775f6c696d6974735f666c6f6f7200` | — |
| thermal-sensors | `<0x71 0x3>` | `0000007100000003` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |
| tracks-low | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/camera-lowf/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/camera-lowf/trips/camera-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1388>` | `00001388` | — |
| hysteresis | `<0x1388>` | `00001388` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x7e>` | `0000007e` | — |

## `/soc/thermal-zones/camera-lowf/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/camera-lowf/cooling-maps/cpu0_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x7e>` | `0000007e` | — |
| cooling-device | `<0x2 0xfffffffc 0xfffffffc>` | `00000002fffffffcfffffffc` | — |

## `/soc/thermal-zones/camera-lowf/cooling-maps/cx_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x7e>` | `0000007e` | — |
| cooling-device | `<0x7a 0x0 0x0>` | `0000007a0000000000000000` | — |

## `/soc/thermal-zones/camera-lowf/cooling-maps/modem_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x7e>` | `0000007e` | — |
| cooling-device | `<0x7b 0x0 0x0>` | `0000007b0000000000000000` | — |

## `/soc/thermal-zones/cpuss1-lowf`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"low_limits_floor"` | `6c6f775f6c696d6974735f666c6f6f7200` | — |
| thermal-sensors | `<0x71 0x4>` | `0000007100000004` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |
| tracks-low | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/cpuss1-lowf/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/cpuss1-lowf/trips/cpuss1-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1388>` | `00001388` | — |
| hysteresis | `<0x1388>` | `00001388` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x7f>` | `0000007f` | — |

## `/soc/thermal-zones/cpuss1-lowf/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/cpuss1-lowf/cooling-maps/cpu0_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x7f>` | `0000007f` | — |
| cooling-device | `<0x2 0xfffffffc 0xfffffffc>` | `00000002fffffffcfffffffc` | — |

## `/soc/thermal-zones/cpuss1-lowf/cooling-maps/cx_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x7f>` | `0000007f` | — |
| cooling-device | `<0x7a 0x0 0x0>` | `0000007a0000000000000000` | — |

## `/soc/thermal-zones/cpuss1-lowf/cooling-maps/modem_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x7f>` | `0000007f` | — |
| cooling-device | `<0x7b 0x0 0x0>` | `0000007b0000000000000000` | — |

## `/soc/thermal-zones/apc1-cpu0-lowf`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"low_limits_floor"` | `6c6f775f6c696d6974735f666c6f6f7200` | — |
| thermal-sensors | `<0x71 0x5>` | `0000007100000005` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |
| tracks-low | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/apc1-cpu0-lowf/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu0-lowf/trips/apc1-cpu0-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1388>` | `00001388` | — |
| hysteresis | `<0x1388>` | `00001388` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x80>` | `00000080` | — |

## `/soc/thermal-zones/apc1-cpu0-lowf/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu0-lowf/cooling-maps/cpu0_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x80>` | `00000080` | — |
| cooling-device | `<0x2 0xfffffffc 0xfffffffc>` | `00000002fffffffcfffffffc` | — |

## `/soc/thermal-zones/apc1-cpu0-lowf/cooling-maps/cx_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x80>` | `00000080` | — |
| cooling-device | `<0x7a 0x0 0x0>` | `0000007a0000000000000000` | — |

## `/soc/thermal-zones/apc1-cpu0-lowf/cooling-maps/modem_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x80>` | `00000080` | — |
| cooling-device | `<0x7b 0x0 0x0>` | `0000007b0000000000000000` | — |

## `/soc/thermal-zones/apc1-cpu1-lowf`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"low_limits_floor"` | `6c6f775f6c696d6974735f666c6f6f7200` | — |
| thermal-sensors | `<0x71 0x6>` | `0000007100000006` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |
| tracks-low | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/apc1-cpu1-lowf/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu1-lowf/trips/apc1-cpu1-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1388>` | `00001388` | — |
| hysteresis | `<0x1388>` | `00001388` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x81>` | `00000081` | — |

## `/soc/thermal-zones/apc1-cpu1-lowf/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu1-lowf/cooling-maps/cpu0_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x81>` | `00000081` | — |
| cooling-device | `<0x2 0xfffffffc 0xfffffffc>` | `00000002fffffffcfffffffc` | — |

## `/soc/thermal-zones/apc1-cpu1-lowf/cooling-maps/cx_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x81>` | `00000081` | — |
| cooling-device | `<0x7a 0x0 0x0>` | `0000007a0000000000000000` | — |

## `/soc/thermal-zones/apc1-cpu1-lowf/cooling-maps/modem_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x81>` | `00000081` | — |
| cooling-device | `<0x7b 0x0 0x0>` | `0000007b0000000000000000` | — |

## `/soc/thermal-zones/apc1-cpu2-lowf`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"low_limits_floor"` | `6c6f775f6c696d6974735f666c6f6f7200` | — |
| thermal-sensors | `<0x71 0x7>` | `0000007100000007` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |
| tracks-low | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/apc1-cpu2-lowf/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu2-lowf/trips/apc1-cpu2-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1388>` | `00001388` | — |
| hysteresis | `<0x1388>` | `00001388` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x82>` | `00000082` | — |

## `/soc/thermal-zones/apc1-cpu2-lowf/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu2-lowf/cooling-maps/cpu0_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x82>` | `00000082` | — |
| cooling-device | `<0x2 0xfffffffc 0xfffffffc>` | `00000002fffffffcfffffffc` | — |

## `/soc/thermal-zones/apc1-cpu2-lowf/cooling-maps/cx_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x82>` | `00000082` | — |
| cooling-device | `<0x7a 0x0 0x0>` | `0000007a0000000000000000` | — |

## `/soc/thermal-zones/apc1-cpu2-lowf/cooling-maps/modem_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x82>` | `00000082` | — |
| cooling-device | `<0x7b 0x0 0x0>` | `0000007b0000000000000000` | — |

## `/soc/thermal-zones/apc1-cpu3-lowf`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"low_limits_floor"` | `6c6f775f6c696d6974735f666c6f6f7200` | — |
| thermal-sensors | `<0x71 0x8>` | `0000007100000008` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |
| tracks-low | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/apc1-cpu3-lowf/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu3-lowf/trips/apc1-cpu3-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1388>` | `00001388` | — |
| hysteresis | `<0x1388>` | `00001388` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x83>` | `00000083` | — |

## `/soc/thermal-zones/apc1-cpu3-lowf/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/apc1-cpu3-lowf/cooling-maps/cpu0_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x83>` | `00000083` | — |
| cooling-device | `<0x2 0xfffffffc 0xfffffffc>` | `00000002fffffffcfffffffc` | — |

## `/soc/thermal-zones/apc1-cpu3-lowf/cooling-maps/cx_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x83>` | `00000083` | — |
| cooling-device | `<0x7a 0x0 0x0>` | `0000007a0000000000000000` | — |

## `/soc/thermal-zones/apc1-cpu3-lowf/cooling-maps/modem_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x83>` | `00000083` | — |
| cooling-device | `<0x7b 0x0 0x0>` | `0000007b0000000000000000` | — |

## `/soc/thermal-zones/cpuss0-lowf`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"low_limits_floor"` | `6c6f775f6c696d6974735f666c6f6f7200` | — |
| thermal-sensors | `<0x71 0x9>` | `0000007100000009` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |
| tracks-low | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/cpuss0-lowf/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/cpuss0-lowf/trips/cpuss0-lowf-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1388>` | `00001388` | — |
| hysteresis | `<0x1388>` | `00001388` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x84>` | `00000084` | — |

## `/soc/thermal-zones/cpuss0-lowf/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/cpuss0-lowf/cooling-maps/cpu0_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x84>` | `00000084` | — |
| cooling-device | `<0x2 0xfffffffc 0xfffffffc>` | `00000002fffffffcfffffffc` | — |

## `/soc/thermal-zones/cpuss0-lowf/cooling-maps/cx_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x84>` | `00000084` | — |
| cooling-device | `<0x7a 0x0 0x0>` | `0000007a0000000000000000` | — |

## `/soc/thermal-zones/cpuss0-lowf/cooling-maps/modem_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x84>` | `00000084` | — |
| cooling-device | `<0x7b 0x0 0x0>` | `0000007b0000000000000000` | — |

## `/soc/thermal-zones/gpu-lowf`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"low_limits_floor"` | `6c6f775f6c696d6974735f666c6f6f7200` | — |
| thermal-sensors | `<0x71 0xa>` | `000000710000000a` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |
| tracks-low | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/gpu-lowf/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/gpu-lowf/trips/gpu-lowf-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1388>` | `00001388` | — |
| hysteresis | `<0x1388>` | `00001388` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x85>` | `00000085` | — |

## `/soc/thermal-zones/gpu-lowf/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/gpu-lowf/cooling-maps/cpu0_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x85>` | `00000085` | — |
| cooling-device | `<0x2 0xfffffffc 0xfffffffc>` | `00000002fffffffcfffffffc` | — |

## `/soc/thermal-zones/gpu-lowf/cooling-maps/cx_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x85>` | `00000085` | — |
| cooling-device | `<0x7a 0x0 0x0>` | `0000007a0000000000000000` | — |

## `/soc/thermal-zones/gpu-lowf/cooling-maps/modem_vdd_cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x85>` | `00000085` | — |
| cooling-device | `<0x7b 0x0 0x0>` | `0000007b0000000000000000` | — |

## `/soc/thermal-zones/pm8953_tz`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x86>` | `00000086` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/pm8953_tz/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/pm8953_tz/trips/pm8953-trip0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x19a28>` | `00019a28` | — |
| hysteresis | `<0x0>` | `00000000` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x20c>` | `0000020c` | — |

## `/soc/thermal-zones/pm8953_tz/trips/pm8953-trip1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1e848>` | `0001e848` | — |
| hysteresis | `<0x0>` | `00000000` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x20d>` | `0000020d` | — |

## `/soc/thermal-zones/pm8953_tz/trips/pm8953-trip2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x23668>` | `00023668` | — |
| hysteresis | `<0x0>` | `00000000` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x20e>` | `0000020e` | — |

## `/soc/thermal-zones/pa-therm0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x6f 0x36>` | `0000006f00000036` | — |
| thermal-governor | `"user_space"` | `757365725f737061636500` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/pa-therm0/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/pa-therm0/trips/active-config0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xfde8>` | `0000fde8` | — |
| hysteresis | `<0x1388>` | `00001388` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/thermal-zones/pmi-ibat-lvl0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x64>` | `00000064` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"step_wise"` | `737465705f7769736500` | — |
| thermal-sensors | `<0x87 0x0>` | `0000008700000000` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/pmi-ibat-lvl0/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/pmi-ibat-lvl0/trips/ibat-lvl0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xfa0>` | `00000fa0` | — |
| hysteresis | `<0xc8>` | `000000c8` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x20f>` | `0000020f` | — |

## `/soc/thermal-zones/pmi-ibat-lvl1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"step_wise"` | `737465705f7769736500` | — |
| thermal-sensors | `<0x87 0x1>` | `0000008700000001` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/pmi-ibat-lvl1/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/pmi-ibat-lvl1/trips/ibat-lvl1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1068>` | `00001068` | — |
| hysteresis | `<0xc8>` | `000000c8` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/thermal-zones/pmi-vbat-lvl0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x64>` | `00000064` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"low_limits_cap"` | `6c6f775f6c696d6974735f63617000` | — |
| thermal-sensors | `<0x87 0x2>` | `0000008700000002` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |
| tracks-low | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/pmi-vbat-lvl0/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/pmi-vbat-lvl0/trips/vbat-lvl0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xbb8>` | `00000bb8` | — |
| hysteresis | `<0x64>` | `00000064` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x88>` | `00000088` | — |

## `/soc/thermal-zones/pmi-vbat-lvl0/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/pmi-vbat-lvl0/cooling-maps/vbat_map0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x88>` | `00000088` | — |
| cooling-device | `<0x2 0xfffffffe 0xfffffffe>` | `00000002fffffffefffffffe` | — |

## `/soc/thermal-zones/pmi-vbat-lvl0/cooling-maps/vbat_map1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x88>` | `00000088` | — |
| cooling-device | `<0x3 0xfffffffe 0xfffffffe>` | `00000003fffffffefffffffe` | — |

## `/soc/thermal-zones/pmi-vbat-lvl0/cooling-maps/vbat_map2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x88>` | `00000088` | — |
| cooling-device | `<0x4 0xfffffffe 0xfffffffe>` | `00000004fffffffefffffffe` | — |

## `/soc/thermal-zones/pmi-vbat-lvl0/cooling-maps/vbat_map3`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x88>` | `00000088` | — |
| cooling-device | `<0x5 0xfffffffe 0xfffffffe>` | `00000005fffffffefffffffe` | — |

## `/soc/thermal-zones/pmi-vbat-lvl1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"low_limits_cap"` | `6c6f775f6c696d6974735f63617000` | — |
| thermal-sensors | `<0x87 0x3>` | `0000008700000003` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |
| tracks-low | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/pmi-vbat-lvl1/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/pmi-vbat-lvl1/trips/vbat-lvl1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xaf0>` | `00000af0` | — |
| hysteresis | `<0x64>` | `00000064` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/thermal-zones/pmi-vbat-lvl2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"low_limits_cap"` | `6c6f775f6c696d6974735f63617000` | — |
| thermal-sensors | `<0x87 0x4>` | `0000008700000004` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |
| tracks-low | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/pmi-vbat-lvl2/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/pmi-vbat-lvl2/trips/vbat-lvl1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xa28>` | `00000a28` | — |
| hysteresis | `<0x64>` | `00000064` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/thermal-zones/soc`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x64>` | `00000064` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"low_limits_cap"` | `6c6f775f6c696d6974735f63617000` | — |
| thermal-sensors | `<0x89>` | `00000089` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |
| tracks-low | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/soc/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/soc/trips/low-soc`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xa>` | `0000000a` | — |
| hysteresis | `<0x0>` | `00000000` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x8a>` | `0000008a` | — |

## `/soc/thermal-zones/soc/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/soc/cooling-maps/soc_map0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x8a>` | `0000008a` | — |
| cooling-device | `<0x2 0xfffffffe 0xfffffffe>` | `00000002fffffffefffffffe` | — |

## `/soc/thermal-zones/soc/cooling-maps/soc_map1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x8a>` | `0000008a` | — |
| cooling-device | `<0x3 0xfffffffe 0xfffffffe>` | `00000003fffffffefffffffe` | — |

## `/soc/thermal-zones/soc/cooling-maps/soc_map2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x8a>` | `0000008a` | — |
| cooling-device | `<0x4 0xfffffffe 0xfffffffe>` | `00000004fffffffefffffffe` | — |

## `/soc/thermal-zones/soc/cooling-maps/soc_map3`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x8a>` | `0000008a` | — |
| cooling-device | `<0x5 0xfffffffe 0xfffffffe>` | `00000005fffffffefffffffe` | — |

## `/soc/thermal-zones/pmi632_tz`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-governor | `"step_wise"` | `737465705f7769736500` | — |
| thermal-sensors | `<0x8b>` | `0000008b` | — |
| wake-capable-sensor | `(boolean/empty)` | `` | — |

## `/soc/thermal-zones/pmi632_tz/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/pmi632_tz/trips/pmi632-trip0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x19a28>` | `00019a28` | — |
| hysteresis | `<0x0>` | `00000000` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x210>` | `00000210` | — |

## `/soc/thermal-zones/pmi632_tz/trips/pmi632-trip1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x1e848>` | `0001e848` | — |
| hysteresis | `<0x0>` | `00000000` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x211>` | `00000211` | — |

## `/soc/thermal-zones/pmi632_tz/trips/pmi632-trip2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0x23668>` | `00023668` | — |
| hysteresis | `<0x0>` | `00000000` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x212>` | `00000212` | — |

## `/soc/thermal-zones/quiet-therm-step`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x3e8>` | `000003e8` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x8c 0x53>` | `0000008c00000053` | — |
| thermal-governor | `"step_wise"` | `737465705f7769736500` | — |

## `/soc/thermal-zones/quiet-therm-step/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/quiet-therm-step/trips/quiet-modem-trip0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xabe0>` | `0000abe0` | — |
| hysteresis | `<0xfa0>` | `00000fa0` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x8f>` | `0000008f` | — |

## `/soc/thermal-zones/quiet-therm-step/trips/quiet-modem-trip1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xb3b0>` | `0000b3b0` | — |
| hysteresis | `<0xfa0>` | `00000fa0` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x92>` | `00000092` | — |

## `/soc/thermal-zones/quiet-therm-step/trips/quiet-cpus-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xbb80>` | `0000bb80` | — |
| hysteresis | `<0x0>` | `00000000` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x8d>` | `0000008d` | — |

## `/soc/thermal-zones/quiet-therm-step/trips/quiet-modem-trip2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xbb80>` | `0000bb80` | — |
| hysteresis | `<0x7d0>` | `000007d0` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x94>` | `00000094` | — |

## `/soc/thermal-zones/quiet-therm-step/trips/quiet-batt-trip1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xbb80>` | `0000bb80` | — |
| hysteresis | `<0xfa0>` | `00000fa0` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x95>` | `00000095` | — |

## `/soc/thermal-zones/quiet-therm-step/trips/quiet-gpu-trip`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xc350>` | `0000c350` | — |
| hysteresis | `<0x0>` | `00000000` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x8e>` | `0000008e` | — |

## `/soc/thermal-zones/quiet-therm-step/trips/quiet-batt-trip2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xc350>` | `0000c350` | — |
| hysteresis | `<0x7d0>` | `000007d0` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x97>` | `00000097` | — |

## `/soc/thermal-zones/quiet-therm-step/trips/quiet-batt-trip3`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xcb20>` | `0000cb20` | — |
| hysteresis | `<0x7d0>` | `000007d0` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x98>` | `00000098` | — |

## `/soc/thermal-zones/quiet-therm-step/trips/quiet-batt-trip4`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xd2f0>` | `0000d2f0` | — |
| hysteresis | `<0x7d0>` | `000007d0` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x99>` | `00000099` | — |

## `/soc/thermal-zones/quiet-therm-step/trips/quiet-modem-trip3`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xd6d8>` | `0000d6d8` | — |
| hysteresis | `<0x1388>` | `00001388` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x91>` | `00000091` | — |

## `/soc/thermal-zones/quiet-therm-step/trips/quiet-batt-trip5`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xdac0>` | `0000dac0` | — |
| hysteresis | `<0x7d0>` | `000007d0` | — |
| type | `"passive"` | `7061737369766500` | — |
| phandle | `<0x9a>` | `0000009a` | — |

## `/soc/thermal-zones/quiet-therm-step/cooling-maps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/quiet-therm-step/cooling-maps/skin_cpu0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x8d>` | `0000008d` | — |
| cooling-device | `<0x2 0xffffffff 0xfffffffb>` | `00000002fffffffffffffffb` | — |

## `/soc/thermal-zones/quiet-therm-step/cooling-maps/skin_cpu1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x8d>` | `0000008d` | — |
| cooling-device | `<0x3 0xffffffff 0xfffffffb>` | `00000003fffffffffffffffb` | — |

## `/soc/thermal-zones/quiet-therm-step/cooling-maps/skin_cpu2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x8d>` | `0000008d` | — |
| cooling-device | `<0x4 0xffffffff 0xfffffffb>` | `00000004fffffffffffffffb` | — |

## `/soc/thermal-zones/quiet-therm-step/cooling-maps/skin_cpu3`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x8d>` | `0000008d` | — |
| cooling-device | `<0x5 0xffffffff 0xfffffffb>` | `00000005fffffffffffffffb` | — |

## `/soc/thermal-zones/quiet-therm-step/cooling-maps/skin_gpu`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x8e>` | `0000008e` | — |
| cooling-device | `<0x73 0xffffffff 0xfffffffc>` | `00000073fffffffffffffffc` | — |

## `/soc/thermal-zones/quiet-therm-step/cooling-maps/modem_proc_lvl1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x8f>` | `0000008f` | — |
| cooling-device | `<0x90 0x1 0x1>` | `000000900000000100000001` | — |

## `/soc/thermal-zones/quiet-therm-step/cooling-maps/modem_proc_lvl2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x91>` | `00000091` | — |
| cooling-device | `<0x90 0x3 0x3>` | `000000900000000300000003` | — |

## `/soc/thermal-zones/quiet-therm-step/cooling-maps/modem_lvl1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x92>` | `00000092` | — |
| cooling-device | `<0x93 0x1 0x1>` | `000000930000000100000001` | — |

## `/soc/thermal-zones/quiet-therm-step/cooling-maps/modem_lvl2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x94>` | `00000094` | — |
| cooling-device | `<0x93 0x2 0x2>` | `000000930000000200000002` | — |

## `/soc/thermal-zones/quiet-therm-step/cooling-maps/modem_lvl3`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x91>` | `00000091` | — |
| cooling-device | `<0x93 0x3 0x3>` | `000000930000000300000003` | — |

## `/soc/thermal-zones/quiet-therm-step/cooling-maps/battery_lvl1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x95>` | `00000095` | — |
| cooling-device | `<0x96 0x1 0x1>` | `000000960000000100000001` | — |

## `/soc/thermal-zones/quiet-therm-step/cooling-maps/battery_lvl2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x97>` | `00000097` | — |
| cooling-device | `<0x96 0x2 0x2>` | `000000960000000200000002` | — |

## `/soc/thermal-zones/quiet-therm-step/cooling-maps/battery_lvl3`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x98>` | `00000098` | — |
| cooling-device | `<0x96 0x3 0x3>` | `000000960000000300000003` | — |

## `/soc/thermal-zones/quiet-therm-step/cooling-maps/battery_lvl4`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x99>` | `00000099` | — |
| cooling-device | `<0x96 0x4 0x4>` | `000000960000000400000004` | — |

## `/soc/thermal-zones/quiet-therm-step/cooling-maps/battery_lvl5`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| trip | `<0x9a>` | `0000009a` | — |
| cooling-device | `<0x96 0x5 0x5>` | `000000960000000500000005` | — |

## `/soc/thermal-zones/quiet-therm-adc`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| polling-delay-passive | `<0x0>` | `00000000` | — |
| polling-delay | `<0x0>` | `00000000` | — |
| thermal-sensors | `<0x8c 0x53>` | `0000008c00000053` | — |
| thermal-governor | `"user_space"` | `757365725f737061636500` | — |

## `/soc/thermal-zones/quiet-therm-adc/trips`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/thermal-zones/quiet-therm-adc/trips/active-config0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| temperature | `<0xfde8>` | `0000fde8` | — |
| hysteresis | `<0x3e8>` | `000003e8` | — |
| type | `"passive"` | `7061737369766500` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-smpa1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"smpa"` | `736d706100` | — |
| qcom,resource-id | `<0x1>` | `00000001` | — |
| qcom,regulator-type | `<0x1>` | `00000001` | — |
| qcom,hpm-min-load | `<0x186a0>` | `000186a0` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-smpa1/regulator-s1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_s1"` | `706d383935335f733100` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x10>` | `00000010` | — |
| regulator-max-microvolt | `<0x200>` | `00000200` | — |
| qcom,use-voltage-level | `(boolean/empty)` | `` | — |
| phandle | `<0xd3>` | `000000d3` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-smpa2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"smpa"` | `736d706100` | — |
| qcom,resource-id | `<0x2>` | `00000002` | — |
| qcom,regulator-type | `<0x1>` | `00000001` | — |
| qcom,hpm-min-load | `<0x186a0>` | `000186a0` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-smpa2/regulator-s2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_s2"` | `706d383935335f733200` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"disabled"` | `64697361626c656400` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-smpa2/regulator-s2-level`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_s2_level"` | `706d383935335f73325f6c6576656c00` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| regulator-min-microvolt | `<0x10>` | `00000010` | — |
| regulator-max-microvolt | `<0x200>` | `00000200` | — |
| qcom,use-voltage-level | `(boolean/empty)` | `` | — |
| phandle | `<0xa1>` | `000000a1` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-smpa2/regulator-s2-floor-level`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_s2_floor_level"` | `706d383935335f73325f666c6f6f725f6c6576656c00` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| regulator-min-microvolt | `<0x10>` | `00000010` | — |
| regulator-max-microvolt | `<0x200>` | `00000200` | — |
| qcom,use-voltage-floor-level | `(boolean/empty)` | `` | — |
| qcom,always-send-voltage | `(boolean/empty)` | `` | — |
| phandle | `<0xbe>` | `000000be` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-smpa2/regulator-s2-level-ao`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_s2_level_ao"` | `706d383935335f73325f6c6576656c5f616f00` | — |
| qcom,set | `<0x1>` | `00000001` | — |
| regulator-min-microvolt | `<0x10>` | `00000010` | — |
| regulator-max-microvolt | `<0x200>` | `00000200` | — |
| qcom,use-voltage-level | `(boolean/empty)` | `` | — |
| phandle | `<0xa2>` | `000000a2` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-smpa2/regulator-cx-cdev`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,regulator-cooling-device"` | `71636f6d2c726567756c61746f722d636f6f6c696e672d64657669636500` | — |
| regulator-cdev-supply | `<0xbe>` | `000000be` | /soc/qcom,rpm-smd/rpm-regulator-smpa2/regulator-s2-floor-level |
| regulator-levels | `<0x140 0x10>` | `0000014000000010` | — |
| #cooling-cells | `<0x2>` | `00000002` | — |
| phandle | `<0x7a>` | `0000007a` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-smpa3`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"smpa"` | `736d706100` | — |
| qcom,resource-id | `<0x3>` | `00000003` | — |
| qcom,regulator-type | `<0x1>` | `00000001` | — |
| qcom,hpm-min-load | `<0x186a0>` | `000186a0` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-smpa3/regulator-s3`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_s3"` | `706d383935335f733300` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0xd0fc0>` | `000d0fc0` | — |
| regulator-max-microvolt | `<0x138800>` | `00138800` | — |
| qcom,init-voltage | `<0xd0fc0>` | `000d0fc0` | — |
| phandle | `<0x220>` | `00000220` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-smpa4`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"smpa"` | `736d706100` | — |
| qcom,resource-id | `<0x4>` | `00000004` | — |
| qcom,regulator-type | `<0x1>` | `00000001` | — |
| qcom,hpm-min-load | `<0x186a0>` | `000186a0` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-smpa4/regulator-s4`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_s4"` | `706d383935335f733400` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x1cfde0>` | `001cfde0` | — |
| regulator-max-microvolt | `<0x1f20c0>` | `001f20c0` | — |
| qcom,init-voltage | `<0x1cfde0>` | `001cfde0` | — |
| phandle | `<0xc7>` | `000000c7` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0x2>` | `00000002` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x2710>` | `00002710` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa2/regulator-l2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l2"` | `706d383935335f6c3200` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x124f80>` | `00124f80` | — |
| regulator-max-microvolt | `<0x124f80>` | `00124f80` | — |
| qcom,init-voltage | `<0x124f80>` | `00124f80` | — |
| phandle | `<0x221>` | `00000221` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa3`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0x3>` | `00000003` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x2710>` | `00002710` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa3/regulator-l3`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l3"` | `706d383935335f6c3300` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x116520>` | `00116520` | — |
| regulator-max-microvolt | `<0x124f80>` | `00124f80` | — |
| qcom,init-voltage | `<0x116520>` | `00116520` | — |
| regulator-always-on | `(boolean/empty)` | `` | — |
| phandle | `<0x222>` | `00000222` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa5`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0x5>` | `00000005` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x2710>` | `00002710` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa5/regulator-l5`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l5"` | `706d383935335f6c3500` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x1b7740>` | `001b7740` | — |
| regulator-max-microvolt | `<0x1b7740>` | `001b7740` | — |
| qcom,init-voltage | `<0x1b7740>` | `001b7740` | — |
| phandle | `<0x68>` | `00000068` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa6`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0x6>` | `00000006` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x2710>` | `00002710` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa6/regulator-l6`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l6"` | `706d383935335f6c3600` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x1b7740>` | `001b7740` | — |
| regulator-max-microvolt | `<0x1b7740>` | `001b7740` | — |
| qcom,init-voltage | `<0x1b7740>` | `001b7740` | — |
| regulator-always-on | `(boolean/empty)` | `` | — |
| phandle | `<0x6c>` | `0000006c` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa7`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0x7>` | `00000007` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x2710>` | `00002710` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa7/regulator-l7`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l7"` | `706d383935335f6c3700` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x1b7740>` | `001b7740` | — |
| regulator-max-microvolt | `<0x1b7740>` | `001b7740` | — |
| qcom,init-voltage | `<0x1b7740>` | `001b7740` | — |
| phandle | `<0xbf>` | `000000bf` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa7/regulator-l7-ao`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l7_ao"` | `706d383935335f6c375f616f00` | — |
| qcom,set | `<0x1>` | `00000001` | — |
| regulator-min-microvolt | `<0x1b7740>` | `001b7740` | — |
| regulator-max-microvolt | `<0x1b7740>` | `001b7740` | — |
| qcom,init-voltage | `<0x1b7740>` | `001b7740` | — |
| phandle | `<0xa3>` | `000000a3` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa8`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0x8>` | `00000008` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x2710>` | `00002710` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa8/regulator-l8`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l8"` | `706d383935335f6c3800` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x2c4020>` | `002c4020` | — |
| regulator-max-microvolt | `<0x2c4020>` | `002c4020` | — |
| qcom,init-voltage | `<0x2c4020>` | `002c4020` | — |
| phandle | `<0x223>` | `00000223` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa9`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0x9>` | `00000009` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x2710>` | `00002710` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa9/regulator-l9`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l9"` | `706d383935335f6c3900` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x2dc6c0>` | `002dc6c0` | — |
| regulator-max-microvolt | `<0x325aa0>` | `00325aa0` | — |
| qcom,init-voltage | `<0x2dc6c0>` | `002dc6c0` | — |
| phandle | `<0xe1>` | `000000e1` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa10`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0xa>` | `0000000a` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x2710>` | `00002710` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa10/regulator-l10`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l10"` | `706d383935335f6c313000` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x2cfba0>` | `002cfba0` | — |
| regulator-max-microvolt | `<0x325aa0>` | `00325aa0` | — |
| qcom,init-voltage | `<0x2cfba0>` | `002cfba0` | — |
| regulator-always-on | `(boolean/empty)` | `` | — |
| phandle | `<0x224>` | `00000224` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa11`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0xb>` | `0000000b` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x2710>` | `00002710` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa11/regulator-l11`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l11"` | `706d383935335f6c313100` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x2932e0>` | `002932e0` | — |
| regulator-max-microvolt | `<0x325aa0>` | `00325aa0` | — |
| qcom,init-voltage | `<0x2932e0>` | `002932e0` | — |
| phandle | `<0x225>` | `00000225` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa12`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0xc>` | `0000000c` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x2710>` | `00002710` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa12/regulator-l12`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l12"` | `706d383935335f6c313200` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x192580>` | `00192580` | — |
| regulator-max-microvolt | `<0x2f4d60>` | `002f4d60` | — |
| qcom,init-voltage | `<0x192580>` | `00192580` | — |
| phandle | `<0x226>` | `00000226` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa13`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0xd>` | `0000000d` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x1388>` | `00001388` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa13/regulator-l13`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l13"` | `706d383935335f6c313300` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x2e8a10>` | `002e8a10` | — |
| regulator-max-microvolt | `<0x2f4d60>` | `002f4d60` | — |
| qcom,init-voltage | `<0x2e8a10>` | `002e8a10` | — |
| phandle | `<0xa0>` | `000000a0` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa14`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0xe>` | `0000000e` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x1388>` | `00001388` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa14/regulator-l14`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l14"` | `706d383935335f6c313400` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x1b7740>` | `001b7740` | — |
| regulator-max-microvolt | `<0x2e91e0>` | `002e91e0` | — |
| qcom,init-voltage | `<0x1b7740>` | `001b7740` | — |
| phandle | `<0x227>` | `00000227` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa15`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0xf>` | `0000000f` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x1388>` | `00001388` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa15/regulator-l15`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l15"` | `706d383935335f6c313500` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x1b7740>` | `001b7740` | — |
| regulator-max-microvolt | `<0x2e91e0>` | `002e91e0` | — |
| qcom,init-voltage | `<0x1b7740>` | `001b7740` | — |
| phandle | `<0x228>` | `00000228` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa16`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0x10>` | `00000010` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x1388>` | `00001388` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa16/regulator-l16`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l16"` | `706d383935335f6c313600` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x1b7740>` | `001b7740` | — |
| regulator-max-microvolt | `<0x1b7740>` | `001b7740` | — |
| qcom,init-voltage | `<0x1b7740>` | `001b7740` | — |
| phandle | `<0xc1>` | `000000c1` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa17`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0x11>` | `00000011` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x2710>` | `00002710` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa17/regulator-l17`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l17"` | `706d383935335f6c313700` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x2ab980>` | `002ab980` | — |
| regulator-max-microvolt | `<0x2c4020>` | `002c4020` | — |
| qcom,init-voltage | `<0x2ab980>` | `002ab980` | — |
| phandle | `<0x229>` | `00000229` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa19`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0x13>` | `00000013` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x2710>` | `00002710` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa19/regulator-l19`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l19"` | `706d383935335f6c313900` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x12ad40>` | `0012ad40` | — |
| regulator-max-microvolt | `<0x14b0e0>` | `0014b0e0` | — |
| qcom,init-voltage | `<0x12ad40>` | `0012ad40` | — |
| phandle | `<0xe0>` | `000000e0` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa22`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0x16>` | `00000016` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x2710>` | `00002710` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa22/regulator-l22`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l22"` | `706d383935335f6c323200` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0x271000>` | `00271000` | — |
| regulator-max-microvolt | `<0x2dc6c0>` | `002dc6c0` | — |
| qcom,init-voltage | `<0x271000>` | `00271000` | — |
| regulator-always-on | `(boolean/empty)` | `` | — |
| phandle | `<0x22a>` | `0000022a` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa23`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0x17>` | `00000017` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x2710>` | `00002710` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa23/regulator-l23`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l23"` | `706d383935335f6c323300` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0xc3500>` | `000c3500` | — |
| regulator-max-microvolt | `<0xf4240>` | `000f4240` | — |
| qcom,init-voltage | `<0xc3500>` | `000c3500` | — |
| phandle | `<0x67>` | `00000067` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-smpa7`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"smpa"` | `736d706100` | — |
| qcom,resource-id | `<0x7>` | `00000007` | — |
| qcom,regulator-type | `<0x1>` | `00000001` | — |
| qcom,hpm-min-load | `<0x186a0>` | `000186a0` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-smpa7/regulator-s7`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_s7"` | `706d383935335f733700` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"disabled"` | `64697361626c656400` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-smpa7/regulator-s7-level`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_s7_level"` | `706d383935335f73375f6c6576656c00` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| regulator-min-microvolt | `<0x10>` | `00000010` | — |
| regulator-max-microvolt | `<0x200>` | `00000200` | — |
| qcom,init-voltage-level | `<0x10>` | `00000010` | — |
| qcom,use-voltage-level | `(boolean/empty)` | `` | — |
| qcom,always-send-voltage | `(boolean/empty)` | `` | — |
| phandle | `<0x22b>` | `0000022b` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-smpa7/regulator-s7-level-ao`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_s7_level_ao"` | `706d383935335f73375f6c6576656c5f616f00` | — |
| qcom,set | `<0x1>` | `00000001` | — |
| regulator-min-microvolt | `<0x10>` | `00000010` | — |
| regulator-max-microvolt | `<0x200>` | `00000200` | — |
| qcom,use-voltage-level | `(boolean/empty)` | `` | — |
| qcom,always-send-voltage | `(boolean/empty)` | `` | — |
| phandle | `<0xd4>` | `000000d4` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-smpa7/regulator-s7-level-so`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_s7_level_so"` | `706d383935335f73375f6c6576656c5f736f00` | — |
| qcom,set | `<0x2>` | `00000002` | — |
| regulator-min-microvolt | `<0x10>` | `00000010` | — |
| regulator-max-microvolt | `<0x200>` | `00000200` | — |
| qcom,init-voltage-level | `<0x10>` | `00000010` | — |
| qcom,use-voltage-level | `(boolean/empty)` | `` | — |
| phandle | `<0x22c>` | `0000022c` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0x1>` | `00000001` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x2710>` | `00002710` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa1/regulator-l1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l1"` | `706d383935335f6c3100` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"okay"` | `6f6b617900` | — |
| regulator-min-microvolt | `<0xec540>` | `000ec540` | — |
| regulator-max-microvolt | `<0x119400>` | `00119400` | — |
| qcom,init-voltage | `<0xec540>` | `000ec540` | — |
| phandle | `<0x22d>` | `0000022d` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-clk0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"clk0"` | `636c6b3000` | — |
| qcom,resource-id | `<0x3>` | `00000003` | — |
| qcom,regulator-type | `<0x1>` | `00000001` | — |
| status | `"disabled"` | `64697361626c656400` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-clk0/regulator-clk0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"rpm_apc"` | `72706d5f61706300` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| status | `"disabled"` | `64697361626c656400` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa4`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator-resource"` | `71636f6d2c72706d2d736d642d726567756c61746f722d7265736f7572636500` | — |
| qcom,resource-name | `"ldoa"` | `6c646f6100` | — |
| qcom,resource-id | `<0x4>` | `00000004` | — |
| qcom,regulator-type | `<0x0>` | `00000000` | — |
| qcom,hpm-min-load | `<0x2710>` | `00002710` | — |
| status | `"okay"` | `6f6b617900` | — |

## `/soc/qcom,rpm-smd/rpm-regulator-ldoa4/regulator-l4`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,rpm-smd-regulator"` | `71636f6d2c72706d2d736d642d726567756c61746f7200` | — |
| regulator-name | `"pm8953_l4"` | `706d383935335f6c3400` | — |
| qcom,set | `<0x3>` | `00000003` | — |
| regulator-min-microvolt | `<0x1b7740>` | `001b7740` | — |
| regulator-max-microvolt | `<0x1b7740>` | `001b7740` | — |
| qcom,init-voltage | `<0x1b7740>` | `001b7740` | — |
| status | `"okay"` | `6f6b617900` | — |
| phandle | `<0x22e>` | `0000022e` | — |

## `/soc/usb@78db000`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,hsusb-otg"` | `71636f6d2c68737573622d6f746700` | — |
| reg | `<0x78db000 0x400 0x6c000 0x200>` | `078db000000004000006c00000000200` | — |
| reg-names | `"core", "phy_csr"` | `636f7265007068795f63737200` | — |
| #address-cells | `<0x1>` | `00000001` | — |
| #size-cells | `<0x1>` | `00000001` | — |
| ranges | `(boolean/empty)` | `` | — |
| interrupts | `<0x0 0x86 0x0 0x0 0x8c 0x0>` | `000000000000008600000000000000000000008c00000000` | — |
| interrupt-names | `"core_irq", "async_irq"` | `636f72655f697271006173796e635f69727100` | — |
| hsusb_vdd_dig-supply | `<0x67>` | `00000067` | /soc/qcom,rpm-smd/rpm-regulator-ldoa23/regulator-l23 |
| HSUSB_1p8-supply | `<0xbf>` | `000000bf` | /soc/qcom,rpm-smd/rpm-regulator-ldoa7/regulator-l7 |
| HSUSB_3p3-supply | `<0xa0>` | `000000a0` | /soc/qcom,rpm-smd/rpm-regulator-ldoa13/regulator-l13 |
| qcom,vdd-voltage-level | `<0x0 0xc3500 0xc3500>` | `00000000000c3500000c3500` | — |
| vbus_otg-supply | `<0xc0>` | `000000c0` | /soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,qpnp-smb5/qcom,smb5-vbus |
| qcom,hsusb-otg-phy-type | `<0x3>` | `00000003` | — |
| qcom,hsusb-otg-mode | `<0x3>` | `00000003` | — |
| qcom,hsusb-otg-otg-control | `<0x2>` | `00000002` | — |
| qcom,dp-manual-pullup | `(boolean/empty)` | `` | — |
| qcom,phy-dvdd-always-on | `(boolean/empty)` | `` | — |
| qcom,boost-sysclk-with-streaming | `(boolean/empty)` | `` | — |
| qcom,axi-prefetch-enable | `(boolean/empty)` | `` | — |
| qcom,hsusb-otg-delay-lpm | `(boolean/empty)` | `` | — |
| qcom,msm-bus,name | `"usb2"` | `7573623200` | — |
| qcom,msm-bus,num-cases | `<0x3>` | `00000003` | — |
| qcom,msm-bus,num-paths | `<0x1>` | `00000001` | — |
| qcom,msm-bus,vectors-KBps | `<0x57 0x200 0x0 0x0 0x57 0x200 0x13880 0x0 0x57 0x200 0x1770 0x1770>` | `000000570000020000000000000000000000005700000200000138800000000000000057000002000000177000001770` | — |
| clocks | `<0x16 0x72ce8032 0x16 0xa11972e5 0x16 0x6caa736f 0x16 0xea410834 0x16 0x34b7821b 0x16 0x11d6a74e 0x16 0x996884d5 0x16 0x47179d 0x16 0xe13808fd 0x16 0x79bca5cc>` | `0000001672ce803200000016a11972e5000000166caa736f00000016ea4108340000001634b7821b0000001611d6a74e00000016996884d5000000160047179d00000016e13808fd0000001679bca5cc` | — |
| clock-names | `"iface_clk", "core_clk", "sleep_clk", "bimc_clk", "snoc_clk", "pcnoc_clk", "phy_reset_clk", "phy_por_clk", "phy_csr_clk", "xo"` | `69666163655f636c6b00636f72655f636c6b00736c6565705f636c6b0062696d635f636c6b00736e6f635f636c6b0070636e6f635f636c6b007068795f72657365745f636c6b007068795f706f725f636c6b007068795f6373725f636c6b00786f00` | — |
| qcom,bus-clk-rate | `<0x2ca1c800 0xbebc200 0x5f5e100>` | `2ca1c8000bebc20005f5e100` | — |
| qcom,max-nominal-sysclk-rate | `<0x7f27450>` | `07f27450` | — |
| resets | `<0x16 0x2 0x16 0x4 0x16 0x3>` | `000000160000000200000016000000040000001600000003` | — |
| reset-names | `"core_reset", "phy_reset", "phy_por_reset"` | `636f72655f7265736574007068795f7265736574007068795f706f725f726573657400` | — |
| extcon | `<0x96>` | `00000096` | — |
| HSUSB_gpiopull-supply | `<0xc1>` | `000000c1` | /soc/qcom,rpm-smd/rpm-regulator-ldoa16/regulator-l16 |
| qcom,usbid-vadc | `<0xc2>` | `000000c2` | — |
| qcom,usbid-gpio | `<0xa 0x7c 0x0>` | `0000000a0000007c00000000` | — |
| pinctrl-names | `"default"` | `64656661756c7400` | — |
| pinctrl-0 | `<0xc3 0xc4>` | `000000c3000000c4` | /soc/qcom,spmi@200f000/qcom,pmi632@2/pinctrl@c000/gpio1_adc/gpio1_adc_default, /soc/pinctrl@1000000/otgid_int_default |
| qcom,hsusb-otg-phy-init-seq | `<0x39 0x81 0x37 0x82 0xffffffff>` | `00000039000000810000003700000082ffffffff` | — |
| phandle | `<0xcb>` | `000000cb` | — |

## `/soc/usb@78db000/qcom,usbbam@78c4000`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,usb-bam-msm"` | `71636f6d2c7573622d62616d2d6d736d00` | — |
| reg | `<0x78c4000 0x17000>` | `078c400000017000` | — |
| interrupt-parent | `<0x6e>` | `0000006e` | /soc/interrupt-controller@b000000 |
| interrupts | `<0x0 0x87 0x0>` | `000000000000008700000000` | — |
| qcom,bam-type | `<0x1>` | `00000001` | — |
| qcom,usb-bam-num-pipes | `<0x4>` | `00000004` | — |
| qcom,usb-bam-fifo-baseaddr | `<0x8605000>` | `08605000` | — |
| qcom,ignore-core-reset-ack | `(boolean/empty)` | `` | — |
| qcom,disable-clk-gating | `(boolean/empty)` | `` | — |
| qcom,usb-bam-max-mbps-highspeed | `<0x190>` | `00000190` | — |
| qcom,reset-bam-on-disconnect | `(boolean/empty)` | `` | — |

## `/soc/usb@78db000/qcom,usbbam@78c4000/qcom,pipe0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"hsusb-qdss-in-0"` | `68737573622d716473732d696e2d3000` | — |
| qcom,usb-bam-mem-type | `<0x2>` | `00000002` | — |
| qcom,dir | `<0x1>` | `00000001` | — |
| qcom,pipe-num | `<0x0>` | `00000000` | — |
| qcom,peer-bam | `<0x0>` | `00000000` | — |
| qcom,peer-bam-physical-address | `<0x6044000>` | `06044000` | — |
| qcom,src-bam-pipe-index | `<0x0>` | `00000000` | — |
| qcom,dst-bam-pipe-index | `<0x0>` | `00000000` | — |
| qcom,data-fifo-offset | `<0x0>` | `00000000` | — |
| qcom,data-fifo-size | `<0xe00>` | `00000e00` | — |
| qcom,descriptor-fifo-offset | `<0xe00>` | `00000e00` | — |
| qcom,descriptor-fifo-size | `<0x200>` | `00000200` | — |

## `/soc/qcom,spmi@200f000`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,spmi-pmic-arb"` | `71636f6d2c73706d692d706d69632d61726200` | — |
| reg | `<0x200f000 0x1000 0x2400000 0x800000 0x2c00000 0x800000 0x3800000 0x200000 0x200a000 0x2100>` | `0200f00000001000024000000080000002c000000080000003800000002000000200a00000002100` | — |
| reg-names | `"core", "chnls", "obsrvr", "intr", "cnfg"` | `636f72650063686e6c73006f627372767200696e747200636e666700` | — |
| interrupt-names | `"periph_irq"` | `7065726970685f69727100` | — |
| interrupts | `<0x0 0xbe 0x0>` | `00000000000000be00000000` | — |
| qcom,ee | `<0x0>` | `00000000` | — |
| qcom,channel | `<0x0>` | `00000000` | — |
| #address-cells | `<0x1>` | `00000001` | — |
| #size-cells | `<0x1>` | `00000001` | — |
| interrupt-controller | `(boolean/empty)` | `` | — |
| #interrupt-cells | `<0x4>` | `00000004` | — |
| cell-index | `<0x0>` | `00000000` | — |
| phandle | `<0xc6>` | `000000c6` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,spmi-pmic"` | `71636f6d2c73706d692d706d696300` | — |
| reg | `<0x0 0x0>` | `0000000000000000` | — |
| #address-cells | `<0x1>` | `00000001` | — |
| #size-cells | `<0x1>` | `00000001` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/qcom,revid@100`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-revid"` | `71636f6d2c71706e702d726576696400` | — |
| reg | `<0x100 0x100>` | `0000010000000100` | — |
| phandle | `<0x22f>` | `0000022f` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/qcom,power-on@800`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-power-on"` | `71636f6d2c71706e702d706f7765722d6f6e00` | — |
| reg | `<0x800 0x100>` | `0000080000000100` | — |
| interrupts | `<0x0 0x8 0x0 0x0 0x0 0x8 0x1 0x0 0x0 0x8 0x4 0x0 0x0 0x8 0x5 0x0>` | `00000000000000080000000000000000000000000000000800000001000000000000000000000008000000040000000000000000000000080000000500000000` | — |
| interrupt-names | `"kpdpwr", "resin", "resin-bark", "kpdpwr-resin-bark"` | `6b706470777200726573696e00726573696e2d6261726b006b70647077722d726573696e2d6261726b00` | — |
| qcom,pon-dbc-delay | `<0x3d09>` | `00003d09` | — |
| qcom,system-reset | `(boolean/empty)` | `` | — |
| qcom,store-hard-reset-reason | `(boolean/empty)` | `` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/qcom,power-on@800/qcom,pon_1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,pon-type | `<0x0>` | `00000000` | — |
| qcom,pull-up | `<0x1>` | `00000001` | — |
| linux,code | `<0x74>` | `00000074` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/qcom,power-on@800/qcom,pon_2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,pon-type | `<0x1>` | `00000001` | — |
| qcom,pull-up | `<0x1>` | `00000001` | — |
| linux,code | `<0x72>` | `00000072` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/qcom,temp-alarm@2400`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-temp-alarm"` | `71636f6d2c71706e702d74656d702d616c61726d00` | — |
| reg | `<0x2400 0x100>` | `0000240000000100` | — |
| interrupts | `<0x0 0x24 0x0 0x1>` | `00000000000000240000000000000001` | — |
| label | `"pm8953_tz"` | `706d383935335f747a00` | — |
| qcom,channel-num | `<0x8>` | `00000008` | — |
| qcom,threshold-set | `<0x0>` | `00000000` | — |
| qcom,temp_alarm-vadc | `<0x70>` | `00000070` | — |
| #thermal-sensor-cells | `<0x0>` | `00000000` | — |
| phandle | `<0x86>` | `00000086` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/qcom,coincell@2800`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-coincell"` | `71636f6d2c71706e702d636f696e63656c6c00` | — |
| reg | `<0x2800 0x100>` | `0000280000000100` | — |
| phandle | `<0x230>` | `00000230` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/mpps`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,spmi-mpp"` | `71636f6d2c73706d692d6d707000` | — |
| reg | `<0xa000 0x400>` | `0000a00000000400` | — |
| interrupts | `<0x0 0xa0 0x0 0x0 0x0 0xa1 0x0 0x0 0x0 0xa2 0x0 0x0 0x0 0xa3 0x0 0x0>` | `00000000000000a0000000000000000000000000000000a1000000000000000000000000000000a2000000000000000000000000000000a30000000000000000` | — |
| interrupt-names | `"pm8953_mpp1", "pm8953_mpp2", "pm8953_mpp3", "pm8953_mpp4"` | `706d383935335f6d70703100706d383935335f6d70703200706d383935335f6d70703300706d383935335f6d70703400` | — |
| gpio-controller | `(boolean/empty)` | `` | — |
| #gpio-cells | `<0x2>` | `00000002` | — |
| phandle | `<0x231>` | `00000231` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/mpps/pa_therm1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/mpps/pa_therm1/pa_therm1_default`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"mpp2"` | `6d70703200` | — |
| function | `"analog"` | `616e616c6f6700` | — |
| input-enable | `(boolean/empty)` | `` | — |
| qcom,amux-route | `<0x1>` | `00000001` | — |
| phandle | `<0xc5>` | `000000c5` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/gpios`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,spmi-gpio"` | `71636f6d2c73706d692d6770696f00` | — |
| reg | `<0xc000 0x800>` | `0000c00000000800` | — |
| interrupts | `<0x0 0xc0 0x0 0x0 0x0 0xc1 0x0 0x0 0x0 0xc3 0x0 0x0 0x0 0xc4 0x0 0x0 0x0 0xc6 0x0 0x0 0x0 0xc7 0x0 0x0>` | `00000000000000c0000000000000000000000000000000c1000000000000000000000000000000c3000000000000000000000000000000c4000000000000000000000000000000c6000000000000000000000000000000c70000000000000000` | — |
| interrupt-names | `"pm8953_gpio1", "pm8953_gpio2", "pm8953_gpio4", "pm8953_gpio5", "pm8953_gpio7", "pm8953_gpio8"` | `706d383935335f6770696f3100706d383935335f6770696f3200706d383935335f6770696f3400706d383935335f6770696f3500706d383935335f6770696f3700706d383935335f6770696f3800` | — |
| gpio-controller | `(boolean/empty)` | `` | — |
| #gpio-cells | `<0x2>` | `00000002` | — |
| qcom,gpios-disallowed | `<0x3 0x6>` | `0000000300000006` | — |
| phandle | `<0x137>` | `00000137` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/gpios/tasha_mclk`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/gpios/tasha_mclk/tasha_mclk_default`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"gpio1"` | `6770696f3100` | — |
| function | `"func1"` | `66756e633100` | — |
| qcom,drive-strength | `<0x2>` | `00000002` | — |
| power-source | `<0x0>` | `00000000` | — |
| bias-disable | `(boolean/empty)` | `` | — |
| output-low | `(boolean/empty)` | `` | — |
| phandle | `<0x138>` | `00000138` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/vadc@3100`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-vadc"` | `71636f6d2c71706e702d7661646300` | — |
| reg | `<0x3100 0x100>` | `0000310000000100` | — |
| #address-cells | `<0x1>` | `00000001` | — |
| #size-cells | `<0x0>` | `00000000` | — |
| interrupts | `<0x0 0x31 0x0 0x1>` | `00000000000000310000000000000001` | — |
| interrupt-names | `"eoc-int-en-set"` | `656f632d696e742d656e2d73657400` | — |
| qcom,adc-bit-resolution | `<0xf>` | `0000000f` | — |
| qcom,adc-vdd-reference | `<0x708>` | `00000708` | — |
| qcom,vadc-poll-eoc | `(boolean/empty)` | `` | — |
| #thermal-sensor-cells | `<0x1>` | `00000001` | — |
| pinctrl-names | `"default"` | `64656661756c7400` | — |
| pinctrl-0 | `<0xc5>` | `000000c5` | /soc/qcom,spmi@200f000/qcom,pm8953@0/mpps/pa_therm1/pa_therm1_default |
| phandle | `<0x70>` | `00000070` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/vadc@3100/chan@5`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"vcoin"` | `76636f696e00` | — |
| reg | `<0x5>` | `00000005` | — |
| qcom,decimation | `<0x0>` | `00000000` | — |
| qcom,pre-div-channel-scaling | `<0x1>` | `00000001` | — |
| qcom,calibration-type | `"absolute"` | `6162736f6c75746500` | — |
| qcom,scale-function | `<0x0>` | `00000000` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/vadc@3100/chan@7`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"vph_pwr"` | `7670685f70777200` | — |
| reg | `<0x7>` | `00000007` | — |
| qcom,decimation | `<0x0>` | `00000000` | — |
| qcom,pre-div-channel-scaling | `<0x1>` | `00000001` | — |
| qcom,calibration-type | `"absolute"` | `6162736f6c75746500` | — |
| qcom,scale-function | `<0x0>` | `00000000` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/vadc@3100/chan@8`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"die_temp"` | `6469655f74656d7000` | — |
| reg | `<0x8>` | `00000008` | — |
| qcom,decimation | `<0x0>` | `00000000` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"absolute"` | `6162736f6c75746500` | — |
| qcom,scale-function | `<0x3>` | `00000003` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/vadc@3100/chan@9`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"ref_625mv"` | `7265665f3632356d7600` | — |
| reg | `<0x9>` | `00000009` | — |
| qcom,decimation | `<0x0>` | `00000000` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"absolute"` | `6162736f6c75746500` | — |
| qcom,scale-function | `<0x0>` | `00000000` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/vadc@3100/chan@a`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"ref_1250v"` | `7265665f313235307600` | — |
| reg | `<0xa>` | `0000000a` | — |
| qcom,decimation | `<0x0>` | `00000000` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"absolute"` | `6162736f6c75746500` | — |
| qcom,scale-function | `<0x0>` | `00000000` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/vadc@3100/chan@c`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"ref_buf_625mv"` | `7265665f6275665f3632356d7600` | — |
| reg | `<0xc>` | `0000000c` | — |
| qcom,decimation | `<0x0>` | `00000000` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"absolute"` | `6162736f6c75746500` | — |
| qcom,scale-function | `<0x0>` | `00000000` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/vadc@3100/chan@36`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"pa_therm0"` | `70615f746865726d3000` | — |
| reg | `<0x36>` | `00000036` | — |
| qcom,decimation | `<0x0>` | `00000000` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"ratiometric"` | `726174696f6d657472696300` | — |
| qcom,scale-function | `<0x2>` | `00000002` | — |
| qcom,hw-settle-time | `<0x2>` | `00000002` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/vadc@3100/chan@11`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"pa_therm1"` | `70615f746865726d3100` | — |
| reg | `<0x11>` | `00000011` | — |
| qcom,decimation | `<0x0>` | `00000000` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"ratiometric"` | `726174696f6d657472696300` | — |
| qcom,scale-function | `<0x2>` | `00000002` | — |
| qcom,hw-settle-time | `<0x2>` | `00000002` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/vadc@3100/chan@32`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"xo_therm"` | `786f5f746865726d00` | — |
| reg | `<0x32>` | `00000032` | — |
| qcom,decimation | `<0x0>` | `00000000` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"ratiometric"` | `726174696f6d657472696300` | — |
| qcom,scale-function | `<0x4>` | `00000004` | — |
| qcom,hw-settle-time | `<0x2>` | `00000002` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/vadc@3100/chan@3c`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"xo_therm_buf"` | `786f5f746865726d5f62756600` | — |
| reg | `<0x3c>` | `0000003c` | — |
| qcom,decimation | `<0x0>` | `00000000` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"ratiometric"` | `726174696f6d657472696300` | — |
| qcom,scale-function | `<0x4>` | `00000004` | — |
| qcom,hw-settle-time | `<0x2>` | `00000002` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,vadc-thermal-node | `(boolean/empty)` | `` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/vadc@3400`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-adc-tm"` | `71636f6d2c71706e702d6164632d746d00` | — |
| reg | `<0x3400 0x100>` | `0000340000000100` | — |
| #address-cells | `<0x1>` | `00000001` | — |
| #size-cells | `<0x0>` | `00000000` | — |
| interrupts | `<0x0 0x34 0x0 0x1 0x0 0x34 0x3 0x1 0x0 0x34 0x4 0x1>` | `000000000000003400000000000000010000000000000034000000030000000100000000000000340000000400000001` | — |
| interrupt-names | `"eoc-int-en-set", "high-thr-en-set", "low-thr-en-set"` | `656f632d696e742d656e2d73657400686967682d7468722d656e2d736574006c6f772d7468722d656e2d73657400` | — |
| qcom,adc-bit-resolution | `<0xf>` | `0000000f` | — |
| qcom,adc-vdd-reference | `<0x708>` | `00000708` | — |
| qcom,adc_tm-vadc | `<0x70>` | `00000070` | — |
| #thermal-sensor-cells | `<0x1>` | `00000001` | — |
| phandle | `<0x6f>` | `0000006f` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/vadc@3400/chan@36`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"pa_therm0"` | `70615f746865726d3000` | — |
| reg | `<0x36>` | `00000036` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,decimation | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"ratiometric"` | `726174696f6d657472696300` | — |
| qcom,scale-function | `<0x2>` | `00000002` | — |
| qcom,hw-settle-time | `<0x2>` | `00000002` | — |
| qcom,btm-channel-number | `<0x48>` | `00000048` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,thermal-node | `(boolean/empty)` | `` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/vadc@3400/chan@32`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"xo_therm"` | `786f5f746865726d00` | — |
| reg | `<0x32>` | `00000032` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,decimation | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"ratiometric"` | `726174696f6d657472696300` | — |
| qcom,scale-function | `<0x4>` | `00000004` | — |
| qcom,hw-settle-time | `<0x2>` | `00000002` | — |
| qcom,btm-channel-number | `<0x68>` | `00000068` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,thermal-node | `(boolean/empty)` | `` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/qcom,pm8953_rtc`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| spmi-dev-container | `(boolean/empty)` | `` | — |
| compatible | `"qcom,qpnp-rtc"` | `71636f6d2c71706e702d72746300` | — |
| #address-cells | `<0x1>` | `00000001` | — |
| #size-cells | `<0x1>` | `00000001` | — |
| qcom,qpnp-rtc-write | `<0x0>` | `00000000` | — |
| qcom,qpnp-rtc-alarm-pwrup | `<0x0>` | `00000000` | — |
| phandle | `<0x232>` | `00000232` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/qcom,pm8953_rtc/qcom,pm8953_rtc_rw@6000`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| reg | `<0x6000 0x100>` | `0000600000000100` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/qcom,pm8953_rtc/qcom,pm8953_rtc_alarm@6100`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| reg | `<0x6100 0x100>` | `0000610000000100` | — |
| interrupts | `<0x0 0x61 0x1 0x0>` | `00000000000000610000000100000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@0/qcom,pm8953_typec@bf00`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-typec"` | `71636f6d2c71706e702d747970656300` | — |
| reg | `<0xbf00 0x100>` | `0000bf0000000100` | — |
| interrupts | `<0x0 0xbf 0x0 0x1 0x0 0xbf 0x1 0x1 0x0 0xbf 0x2 0x1 0x0 0xbf 0x3 0x1 0x0 0xbf 0x4 0x1 0x0 0xbf 0x6 0x1 0x0 0xbf 0x7 0x1>` | `00000000000000bf000000000000000100000000000000bf000000010000000100000000000000bf000000020000000100000000000000bf000000030000000100000000000000bf000000040000000100000000000000bf000000060000000100000000000000bf0000000700000001` | — |
| interrupt-names | `"vrd-change", "ufp-detect", "ufp-detach", "dfp-detect", "dfp-detach", "vbus-err", "vconn-oc"` | `7672642d6368616e6765007566702d646574656374007566702d646574616368006466702d646574656374006466702d64657461636800766275732d6572720076636f6e6e2d6f6300` | — |
| status | `"disabled"` | `64697361626c656400` | — |
| phandle | `<0x233>` | `00000233` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,spmi-pmic"` | `71636f6d2c73706d692d706d696300` | — |
| reg | `<0x1 0x0>` | `0000000100000000` | — |
| #address-cells | `<0x1>` | `00000001` | — |
| #size-cells | `<0x1>` | `00000001` | — |
| phandle | `<0x234>` | `00000234` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@1/qcom,pwms@bc00`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| status | `"disabled"` | `64697361626c656400` | — |
| compatible | `"qcom,pwm-lpg"` | `71636f6d2c70776d2d6c706700` | — |
| reg | `<0xbc00 0x100>` | `0000bc0000000100` | — |
| reg-names | `"lpg-base"` | `6c70672d6261736500` | — |
| #pwm-cells | `<0x2>` | `00000002` | — |
| phandle | `<0x235>` | `00000235` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@1/spm-regulator@2000`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,spm-regulator"` | `71636f6d2c73706d2d726567756c61746f7200` | — |
| reg | `<0x2000 0x100>` | `0000200000000100` | — |
| regulator-name | `"pm8953_s5"` | `706d383935335f733500` | — |
| regulator-min-microvolt | `<0x77a10>` | `00077a10` | — |
| regulator-max-microvolt | `<0xef420>` | `000ef420` | — |
| phandle | `<0xe6>` | `000000e6` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@1/spm-regulator@2000/avs-limit-regulator`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| regulator-name | `"pm8953_s5_avs_limit"` | `706d383935335f73355f6176735f6c696d697400` | — |
| regulator-min-microvolt | `<0x77a10>` | `00077a10` | — |
| regulator-max-microvolt | `<0xef420>` | `000ef420` | — |
| phandle | `<0x236>` | `00000236` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@1/analog-codec@f000`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| status | `"okay"` | `6f6b617900` | — |
| compatible | `"qcom,pmic-analog-codec"` | `71636f6d2c706d69632d616e616c6f672d636f64656300` | — |
| reg | `<0xf000 0x200>` | `0000f00000000200` | — |
| #address-cells | `<0x2>` | `00000002` | — |
| #size-cells | `<0x0>` | `00000000` | — |
| interrupt-parent | `<0xc6>` | `000000c6` | /soc/qcom,spmi@200f000 |
| interrupts | `<0x1 0xf0 0x0 0x0 0x1 0xf0 0x1 0x0 0x1 0xf0 0x2 0x0 0x1 0xf0 0x3 0x0 0x1 0xf0 0x4 0x0 0x1 0xf0 0x5 0x0 0x1 0xf0 0x6 0x0 0x1 0xf0 0x7 0x0 0x1 0xf1 0x0 0x0 0x1 0xf1 0x1 0x0 0x1 0xf1 0x2 0x0 0x1 0xf1 0x3 0x0 0x1 0xf1 0x4 0x0 0x1 0xf1 0x5 0x0>` | `00000001000000f0000000000000000000000001000000f0000000010000000000000001000000f0000000020000000000000001000000f0000000030000000000000001000000f0000000040000000000000001000000f0000000050000000000000001000000f0000000060000000000000001000000f0000000070000000000000001000000f1000000000000000000000001000000f1000000010000000000000001000000f1000000020000000000000001000000f1000000030000000000000001000000f1000000040000000000000001000000f10000000500000000` | — |
| interrupt-names | `"spk_cnp_int", "spk_clip_int", "spk_ocp_int", "ins_rem_det1", "but_rel_det", "but_press_det", "ins_rem_det", "mbhc_int", "ear_ocp_int", "hphr_ocp_int", "hphl_ocp_det", "ear_cnp_int", "hphr_cnp_int", "hphl_cnp_int"` | `73706b5f636e705f696e740073706b5f636c69705f696e740073706b5f6f63705f696e7400696e735f72656d5f64657431006275745f72656c5f646574006275745f70726573735f64657400696e735f72656d5f646574006d6268635f696e74006561725f6f63705f696e7400687068725f6f63705f696e74006870686c5f6f63705f646574006561725f636e705f696e7400687068725f636e705f696e74006870686c5f636e705f696e7400` | — |
| cdc-vdda-cp-supply | `<0xc7>` | `000000c7` | /soc/qcom,rpm-smd/rpm-regulator-smpa4/regulator-s4 |
| qcom,cdc-vdda-cp-voltage | `<0x1cfde0 0x1f47d0>` | `001cfde0001f47d0` | — |
| qcom,cdc-vdda-cp-current | `<0x7a120>` | `0007a120` | — |
| cdc-vdd-io-supply | `<0x68>` | `00000068` | /soc/qcom,rpm-smd/rpm-regulator-ldoa5/regulator-l5 |
| qcom,cdc-vdd-io-voltage | `<0x1b7740 0x1b7740>` | `001b7740001b7740` | — |
| qcom,cdc-vdd-io-current | `<0x1388>` | `00001388` | — |
| cdc-vdd-pa-supply | `<0xc7>` | `000000c7` | /soc/qcom,rpm-smd/rpm-regulator-smpa4/regulator-s4 |
| qcom,cdc-vdd-pa-voltage | `<0x1cfde0 0x1f47d0>` | `001cfde0001f47d0` | — |
| qcom,cdc-vdd-pa-current | `<0x3f7a0>` | `0003f7a0` | — |
| cdc-vdd-mic-bias-supply | `<0xa0>` | `000000a0` | /soc/qcom,rpm-smd/rpm-regulator-ldoa13/regulator-l13 |
| qcom,cdc-vdd-mic-bias-voltage | `<0x2eebb8 0x2eebb8>` | `002eebb8002eebb8` | — |
| qcom,cdc-vdd-mic-bias-current | `<0x1388>` | `00001388` | — |
| qcom,cdc-mclk-clk-rate | `<0x927c00>` | `00927c00` | — |
| qcom,cdc-static-supplies | `"cdc-vdd-io", "cdc-vdd-pa", "cdc-vdda-cp"` | `6364632d7664642d696f006364632d7664642d7061006364632d766464612d637000` | — |
| qcom,cdc-on-demand-supplies | `"cdc-vdd-mic-bias"` | `6364632d7664642d6d69632d6269617300` | — |
| phandle | `<0x115>` | `00000115` | — |

## `/soc/qcom,spmi@200f000/qcom,pm8953@1/analog-codec@f000/msm-dig-codec`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,msm-digital-codec"` | `71636f6d2c6d736d2d6469676974616c2d636f64656300` | — |
| reg | `<0xc0f0000 0x0>` | `0c0f000000000000` | — |
| phandle | `<0x114>` | `00000114` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,spmi-pmic"` | `71636f6d2c73706d692d706d696300` | — |
| reg | `<0x2 0x0>` | `0000000200000000` | — |
| #address-cells | `<0x1>` | `00000001` | — |
| #size-cells | `<0x1>` | `00000001` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,revid@100`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-revid"` | `71636f6d2c71706e702d726576696400` | — |
| reg | `<0x100 0x100>` | `0000010000000100` | — |
| phandle | `<0xc8>` | `000000c8` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,power-on@800`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-power-on"` | `71636f6d2c71706e702d706f7765722d6f6e00` | — |
| reg | `<0x800 0x100>` | `0000080000000100` | — |
| qcom,secondary-pon-reset | `(boolean/empty)` | `` | — |
| qcom,ps-hold-hard-reset-disable | `(boolean/empty)` | `` | — |
| qcom,ps-hold-shutdown-disable | `(boolean/empty)` | `` | — |
| phandle | `<0x237>` | `00000237` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-vadc-hc", "qcom,qpnp-adc-hc-pm5"` | `71636f6d2c71706e702d766164632d68630071636f6d2c71706e702d6164632d68632d706d3500` | — |
| reg | `<0x3100 0x100>` | `0000310000000100` | — |
| #address-cells | `<0x1>` | `00000001` | — |
| #size-cells | `<0x0>` | `00000000` | — |
| interrupts | `<0x2 0x31 0x0 0x1>` | `00000002000000310000000000000001` | — |
| interrupt-names | `"eoc-int-en-set"` | `656f632d696e742d656e2d73657400` | — |
| qcom,adc-vdd-reference | `<0x753>` | `00000753` | — |
| qcom,adc-full-scale-code | `<0x70e4>` | `000070e4` | — |
| qcom,pmic-revid | `<0xc8>` | `000000c8` | /soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,revid@100 |
| pinctrl-names | `"default"` | `64656661756c7400` | — |
| pinctrl-0 | `<0xc9 0xca>` | `000000c9000000ca` | /soc/qcom,spmi@200f000/qcom,pmi632@2/pinctrl@c000/quiet_therm/quiet_therm_default, /soc/qcom,spmi@200f000/qcom,pmi632@2/pinctrl@c000/smb_therm/smb_therm_default |
| phandle | `<0xc2>` | `000000c2` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100/chan@0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"ref_gnd"` | `7265665f676e6400` | — |
| reg | `<0x0>` | `00000000` | — |
| qcom,decimation | `<0x2>` | `00000002` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"absolute"` | `6162736f6c75746500` | — |
| qcom,scale-function | `<0x0>` | `00000000` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,cal-val | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100/chan@1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"ref_1250v"` | `7265665f313235307600` | — |
| reg | `<0x1>` | `00000001` | — |
| qcom,decimation | `<0x2>` | `00000002` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"absolute"` | `6162736f6c75746500` | — |
| qcom,scale-function | `<0x0>` | `00000000` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,cal-val | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100/chan@83`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"vph_pwr"` | `7670685f70777200` | — |
| reg | `<0x83>` | `00000083` | — |
| qcom,decimation | `<0x2>` | `00000002` | — |
| qcom,pre-div-channel-scaling | `<0x1>` | `00000001` | — |
| qcom,calibration-type | `"absolute"` | `6162736f6c75746500` | — |
| qcom,scale-function | `<0x0>` | `00000000` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,cal-val | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100/chan@84`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"vbat_sns"` | `766261745f736e7300` | — |
| reg | `<0x84>` | `00000084` | — |
| qcom,decimation | `<0x2>` | `00000002` | — |
| qcom,pre-div-channel-scaling | `<0x1>` | `00000001` | — |
| qcom,calibration-type | `"absolute"` | `6162736f6c75746500` | — |
| qcom,scale-function | `<0x0>` | `00000000` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,cal-val | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100/chan@6`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"die_temp"` | `6469655f74656d7000` | — |
| reg | `<0x6>` | `00000006` | — |
| qcom,decimation | `<0x2>` | `00000002` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"absolute"` | `6162736f6c75746500` | — |
| qcom,scale-function | `<0x13>` | `00000013` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,cal-val | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100/chan@7`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"usb_in_i"` | `7573625f696e5f6900` | — |
| reg | `<0x7>` | `00000007` | — |
| qcom,decimation | `<0x2>` | `00000002` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"absolute"` | `6162736f6c75746500` | — |
| qcom,scale-function | `<0x15>` | `00000015` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,cal-val | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100/chan@8`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"usb_in_v"` | `7573625f696e5f7600` | — |
| reg | `<0x8>` | `00000008` | — |
| qcom,decimation | `<0x2>` | `00000002` | — |
| qcom,pre-div-channel-scaling | `<0x8>` | `00000008` | — |
| qcom,calibration-type | `"absolute"` | `6162736f6c75746500` | — |
| qcom,scale-function | `<0x0>` | `00000000` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,cal-val | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100/chan@9`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"chg_temp"` | `6368675f74656d7000` | — |
| reg | `<0x9>` | `00000009` | — |
| qcom,decimation | `<0x2>` | `00000002` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"absolute"` | `6162736f6c75746500` | — |
| qcom,scale-function | `<0x12>` | `00000012` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,cal-val | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100/chan@4a`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"bat_therm"` | `6261745f746865726d00` | — |
| reg | `<0x4a>` | `0000004a` | — |
| qcom,decimation | `<0x2>` | `00000002` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"ratiometric"` | `726174696f6d657472696300` | — |
| qcom,scale-function | `<0x11>` | `00000011` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,cal-val | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100/chan@2a`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"bat_therm_PU30"` | `6261745f746865726d5f5055333000` | — |
| reg | `<0x2a>` | `0000002a` | — |
| qcom,decimation | `<0x2>` | `00000002` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"ratiometric"` | `726174696f6d657472696300` | — |
| qcom,scale-function | `<0x18>` | `00000018` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,cal-val | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100/chan@6a`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"bat_therm_PU400"` | `6261745f746865726d5f505534303000` | — |
| reg | `<0x6a>` | `0000006a` | — |
| qcom,decimation | `<0x2>` | `00000002` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"ratiometric"` | `726174696f6d657472696300` | — |
| qcom,scale-function | `<0x19>` | `00000019` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,cal-val | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100/chan@4b`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"bat_id"` | `6261745f696400` | — |
| reg | `<0x4b>` | `0000004b` | — |
| qcom,decimation | `<0x2>` | `00000002` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"ratiometric"` | `726174696f6d657472696300` | — |
| qcom,scale-function | `<0x0>` | `00000000` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,cal-val | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100/chan@4c`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"xo_therm"` | `786f5f746865726d00` | — |
| reg | `<0x4c>` | `0000004c` | — |
| qcom,decimation | `<0x2>` | `00000002` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"ratiometric"` | `726174696f6d657472696300` | — |
| qcom,scale-function | `<0x4>` | `00000004` | — |
| qcom,hw-settle-time | `<0x8>` | `00000008` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100/chan@1e`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"mid_chg"` | `6d69645f63686700` | — |
| reg | `<0x1e>` | `0000001e` | — |
| qcom,decimation | `<0x2>` | `00000002` | — |
| qcom,pre-div-channel-scaling | `<0x3>` | `00000003` | — |
| qcom,calibration-type | `"absolute"` | `6162736f6c75746500` | — |
| qcom,scale-function | `<0x0>` | `00000000` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,cal-val | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100/chan@53`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"quiet_therm"` | `71756965745f746865726d00` | — |
| reg | `<0x53>` | `00000053` | — |
| qcom,decimation | `<0x2>` | `00000002` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"ratiometric"` | `726174696f6d657472696300` | — |
| qcom,scale-function | `<0x2>` | `00000002` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,cal-val | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100/chan@54`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"smb_therm"` | `736d625f746865726d00` | — |
| reg | `<0x54>` | `00000054` | — |
| qcom,decimation | `<0x2>` | `00000002` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"ratiometric"` | `726174696f6d657472696300` | — |
| qcom,scale-function | `<0x2>` | `00000002` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| qcom,cal-val | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100/chan@12`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"usbid"` | `757362696400` | — |
| reg | `<0x12>` | `00000012` | — |
| qcom,decimation | `<0x0>` | `00000000` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"absolute"` | `6162736f6c75746500` | — |
| qcom,scale-function | `<0x0>` | `00000000` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3500`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-adc-tm-hc", "qcom,qpnp-adc-tm-hc-pm5"` | `71636f6d2c71706e702d6164632d746d2d68630071636f6d2c71706e702d6164632d746d2d68632d706d3500` | — |
| reg | `<0x3500 0x100>` | `0000350000000100` | — |
| #address-cells | `<0x1>` | `00000001` | — |
| #size-cells | `<0x0>` | `00000000` | — |
| interrupts | `<0x2 0x35 0x0 0x1>` | `00000002000000350000000000000001` | — |
| interrupt-names | `"eoc-int-en-set"` | `656f632d696e742d656e2d73657400` | — |
| qcom,adc-vdd-reference | `<0x753>` | `00000753` | — |
| qcom,adc-full-scale-code | `<0x70e4>` | `000070e4` | — |
| qcom,adc_tm-vadc | `<0xc2>` | `000000c2` | — |
| qcom,decimation | `<0x0>` | `00000000` | — |
| qcom,fast-avg-setup | `<0x0>` | `00000000` | — |
| #thermal-sensor-cells | `<0x1>` | `00000001` | — |
| phandle | `<0x8c>` | `0000008c` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3500/chan@53`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"quiet_therm"` | `71756965745f746865726d00` | — |
| reg | `<0x53>` | `00000053` | — |
| qcom,pre-div-channel-scaling | `<0x0>` | `00000000` | — |
| qcom,calibration-type | `"ratiometric"` | `726174696f6d657472696300` | — |
| qcom,scale-function | `<0x2>` | `00000002` | — |
| qcom,hw-settle-time | `<0x0>` | `00000000` | — |
| qcom,btm-channel-number | `<0x60>` | `00000060` | — |
| qcom,thermal-node | `(boolean/empty)` | `` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,temp-alarm@2400`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-temp-alarm"` | `71636f6d2c71706e702d74656d702d616c61726d00` | — |
| reg | `<0x2400 0x100>` | `0000240000000100` | — |
| interrupts | `<0x2 0x24 0x0 0x1>` | `00000002000000240000000000000001` | — |
| label | `"pmi632_tz"` | `706d693633325f747a00` | — |
| #thermal-sensor-cells | `<0x0>` | `00000000` | — |
| phandle | `<0x8b>` | `0000008b` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/pinctrl@c000`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,spmi-gpio"` | `71636f6d2c73706d692d6770696f00` | — |
| reg | `<0xc000 0x800>` | `0000c00000000800` | — |
| interrupts | `<0x2 0xc0 0x0 0x0 0x2 0xc1 0x0 0x0 0x2 0xc2 0x0 0x0 0x2 0xc3 0x0 0x0 0x2 0xc4 0x0 0x0 0x2 0xc5 0x0 0x0 0x2 0xc6 0x0 0x0 0x2 0xc7 0x0 0x0>` | `00000002000000c0000000000000000000000002000000c1000000000000000000000002000000c2000000000000000000000002000000c3000000000000000000000002000000c4000000000000000000000002000000c5000000000000000000000002000000c6000000000000000000000002000000c70000000000000000` | — |
| interrupt-names | `"pmi632_gpio1", "pmi632_gpio2", "pmi632_gpio3", "pmi632_gpio4", "pmi632_gpio5", "pmi632_gpio6", "pmi632_gpio7", "pmi632_gpio8"` | `706d693633325f6770696f3100706d693633325f6770696f3200706d693633325f6770696f3300706d693633325f6770696f3400706d693633325f6770696f3500706d693633325f6770696f3600706d693633325f6770696f3700706d693633325f6770696f3800` | — |
| gpio-controller | `(boolean/empty)` | `` | — |
| #gpio-cells | `<0x2>` | `00000002` | — |
| phandle | `<0x238>` | `00000238` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/pinctrl@c000/quiet_therm`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/pinctrl@c000/quiet_therm/quiet_therm_default`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"gpio3"` | `6770696f3300` | — |
| bias-high-impedance | `(boolean/empty)` | `` | — |
| phandle | `<0xc9>` | `000000c9` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/pinctrl@c000/smb_therm`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/pinctrl@c000/smb_therm/smb_therm_default`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"gpio4"` | `6770696f3400` | — |
| bias-high-impedance | `(boolean/empty)` | `` | — |
| phandle | `<0xca>` | `000000ca` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/pinctrl@c000/gpio1_adc`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/pinctrl@c000/gpio1_adc/gpio1_adc_default`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| pins | `"gpio1"` | `6770696f3100` | — |
| function | `"normal"` | `6e6f726d616c00` | — |
| bias-high-impedance | `(boolean/empty)` | `` | — |
| bias-disable | `(boolean/empty)` | `` | — |
| phandle | `<0xc3>` | `000000c3` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,qpnp-smb5`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-smb5"` | `71636f6d2c71706e702d736d623500` | — |
| #address-cells | `<0x1>` | `00000001` | — |
| #size-cells | `<0x1>` | `00000001` | — |
| #cooling-cells | `<0x2>` | `00000002` | — |
| qcom,pmic-revid | `<0xc8>` | `000000c8` | /soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,revid@100 |
| dpdm-supply | `<0xcb>` | `000000cb` | /soc/usb@78db000 |
| qcom,auto-recharge-soc | `<0x63>` | `00000063` | — |
| qcom,chg-vadc | `<0xc2>` | `000000c2` | /soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100 |
| qcom,flash-disable-soc | `<0xa>` | `0000000a` | — |
| qcom,sw-jeita-enable | `(boolean/empty)` | `` | — |
| qcom,step-charging-enable | `(boolean/empty)` | `` | — |
| qcom,hw-die-temp-mitigation | `(boolean/empty)` | `` | — |
| qcom,connector-internal-pull-kohm | `<0x64>` | `00000064` | — |
| qcom,usbin-ovp-irq | `<0xa 0x19 0x0>` | `0000000a0000001900000000` | — |
| pinctrl-names | `"ovp-irq"` | `6f76702d69727100` | — |
| pinctrl-0 | `<0xcc>` | `000000cc` | /soc/pinctrl@1000000/ovp-id-pin/ovp-irq |
| qcom,thermal-mitigation | `<0x1e8480 0x16e360 0xf4240 0xc3500 0x7a120 0x30d40>` | `001e84800016e360000f4240000c35000007a12000030d40` | — |
| qcom,float-option | `<0x1>` | `00000001` | — |
| qcom,fv-max-uv | `<0x432380>` | `00432380` | — |
| qcom,usb-icl-ua | `<0x1e8480>` | `001e8480` | — |
| qcom,fcc-max-ua | `<0x1e8480>` | `001e8480` | — |
| qcom,otg-cl-ua | `<0xf4240>` | `000f4240` | — |
| qcom,auto-recharge-vbat-mv | `<0x10fe>` | `000010fe` | — |
| qcom,chg-term-src | `<0x1>` | `00000001` | — |
| qcom,chg-term-current-ma | `<0xffffff56>` | `ffffff56` | — |
| qcom,hvdcp-disable | `(boolean/empty)` | `` | — |
| qcom,usb-state-gpio | `<0xa 0x56 0x0>` | `0000000a0000005600000000` | — |
| qcom,pogo-state-gpio | `<0xa 0x5a 0x0>` | `0000000a0000005a00000000` | — |
| qcom,otg-enable-gpio | `<0xa 0x5e 0x0>` | `0000000a0000005e00000000` | — |
| qcom,pogo-enable-gpio | `<0xa 0x82 0x0>` | `0000000a0000008200000000` | — |
| qcom,battery-data | `<0xcd>` | `000000cd` | /qcom,battery-data |
| phandle | `<0x96>` | `00000096` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,qpnp-smb5/qcom,chgr@1000`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| reg | `<0x1000 0x100>` | `0000100000000100` | — |
| interrupts | `<0x2 0x10 0x0 0x1 0x2 0x10 0x1 0x1 0x2 0x10 0x2 0x1 0x2 0x10 0x3 0x1 0x2 0x10 0x4 0x1 0x2 0x10 0x5 0x1 0x2 0x10 0x6 0x1 0x2 0x10 0x7 0x1>` | `0000000200000010000000000000000100000002000000100000000100000001000000020000001000000002000000010000000200000010000000030000000100000002000000100000000400000001000000020000001000000005000000010000000200000010000000060000000100000002000000100000000700000001` | — |
| interrupt-names | `"chgr-error", "chg-state-change", "step-chg-state-change", "step-chg-soc-update-fail", "step-chg-soc-update-req", "fg-fvcal-qualified", "vph-alarm", "vph-drop-prechg"` | `636867722d6572726f72006368672d73746174652d6368616e676500737465702d6368672d73746174652d6368616e676500737465702d6368672d736f632d7570646174652d6661696c00737465702d6368672d736f632d7570646174652d7265710066672d667663616c2d7175616c6966696564007670682d616c61726d007670682d64726f702d70726563686700` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,qpnp-smb5/qcom,dcdc@1100`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| reg | `<0x1100 0x100>` | `0000110000000100` | — |
| interrupts | `<0x2 0x11 0x0 0x1 0x2 0x11 0x1 0x1 0x2 0x11 0x2 0x1 0x2 0x11 0x3 0x3 0x2 0x11 0x4 0x3 0x2 0x11 0x5 0x3 0x2 0x11 0x6 0x1 0x2 0x11 0x7 0x3>` | `0000000200000011000000000000000100000002000000110000000100000001000000020000001100000002000000010000000200000011000000030000000300000002000000110000000400000003000000020000001100000005000000030000000200000011000000060000000100000002000000110000000700000003` | — |
| interrupt-names | `"otg-fail", "otg-oc-disable-sw", "otg-oc-hiccup", "bsm-active", "high-duty-cycle", "input-current-limiting", "concurrent-mode-disable", "switcher-power-ok"` | `6f74672d6661696c006f74672d6f632d64697361626c652d7377006f74672d6f632d6869636375700062736d2d61637469766500686967682d647574792d6379636c6500696e7075742d63757272656e742d6c696d6974696e6700636f6e63757272656e742d6d6f64652d64697361626c650073776974636865722d706f7765722d6f6b00` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,qpnp-smb5/qcom,batif@1200`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| reg | `<0x1200 0x100>` | `0000120000000100` | — |
| interrupts | `<0x2 0x12 0x0 0x1 0x2 0x12 0x1 0x1 0x2 0x12 0x2 0x3 0x2 0x12 0x3 0x3 0x2 0x12 0x4 0x3 0x2 0x12 0x5 0x3 0x2 0x12 0x6 0x3 0x2 0x12 0x7 0x3>` | `0000000200000012000000000000000100000002000000120000000100000001000000020000001200000002000000030000000200000012000000030000000300000002000000120000000400000003000000020000001200000005000000030000000200000012000000060000000300000002000000120000000700000003` | — |
| interrupt-names | `"bat-temp", "all-chnl-conv-done", "bat-ov", "bat-low", "bat-therm-or-id-missing", "bat-terminal-missing", "buck-oc", "vph-ov"` | `6261742d74656d7000616c6c2d63686e6c2d636f6e762d646f6e65006261742d6f76006261742d6c6f77006261742d746865726d2d6f722d69642d6d697373696e67006261742d7465726d696e616c2d6d697373696e67006275636b2d6f63007670682d6f7600` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,qpnp-smb5/qcom,usb@1300`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| reg | `<0x1300 0x100>` | `0000130000000100` | — |
| interrupts | `<0x2 0x13 0x0 0x3 0x2 0x13 0x1 0x3 0x2 0x13 0x2 0x1 0x2 0x13 0x3 0x3 0x2 0x13 0x4 0x3 0x2 0x13 0x5 0x3 0x2 0x13 0x6 0x1 0x2 0x13 0x7 0x1>` | `0000000200000013000000000000000300000002000000130000000100000003000000020000001300000002000000010000000200000013000000030000000300000002000000130000000400000003000000020000001300000005000000030000000200000013000000060000000100000002000000130000000700000001` | — |
| interrupt-names | `"usbin-collapse", "usbin-vashdn", "usbin-uv", "usbin-ov", "usbin-plugin", "usbin-revi-change", "usbin-src-change", "usbin-icl-change"` | `757362696e2d636f6c6c6170736500757362696e2d76617368646e00757362696e2d757600757362696e2d6f7600757362696e2d706c7567696e00757362696e2d726576692d6368616e676500757362696e2d7372632d6368616e676500757362696e2d69636c2d6368616e676500` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,qpnp-smb5/qcom,typec@1500`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| reg | `<0x1500 0x100>` | `0000150000000100` | — |
| interrupts | `<0x2 0x15 0x0 0x3 0x2 0x15 0x1 0x3 0x2 0x15 0x2 0x1 0x2 0x15 0x3 0x1 0x2 0x15 0x4 0x3 0x2 0x15 0x5 0x1 0x2 0x15 0x6 0x1 0x2 0x15 0x7 0x1>` | `0000000200000015000000000000000300000002000000150000000100000003000000020000001500000002000000010000000200000015000000030000000100000002000000150000000400000003000000020000001500000005000000010000000200000015000000060000000100000002000000150000000700000001` | — |
| interrupt-names | `"typec-or-rid-detect-change", "typec-vpd-detect", "typec-cc-state-change", "typec-vconn-oc", "typec-vbus-change", "typec-attach-detach", "typec-legacy-cable-detect", "typec-try-snk-src-detect"` | `74797065632d6f722d7269642d6465746563742d6368616e67650074797065632d7670642d6465746563740074797065632d63632d73746174652d6368616e67650074797065632d76636f6e6e2d6f630074797065632d766275732d6368616e67650074797065632d6174746163682d6465746163680074797065632d6c65676163792d6361626c652d6465746563740074797065632d7472792d736e6b2d7372632d64657465637400` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,qpnp-smb5/qcom,misc@1600`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| reg | `<0x1600 0x100>` | `0000160000000100` | — |
| interrupts | `<0x2 0x16 0x0 0x1 0x2 0x16 0x1 0x1 0x2 0x16 0x2 0x1 0x2 0x16 0x3 0x1 0x2 0x16 0x4 0x3 0x2 0x16 0x5 0x1 0x2 0x16 0x6 0x1 0x2 0x16 0x7 0x1>` | `0000000200000016000000000000000100000002000000160000000100000001000000020000001600000002000000010000000200000016000000030000000100000002000000160000000400000003000000020000001600000005000000010000000200000016000000060000000100000002000000160000000700000001` | — |
| interrupt-names | `"wdog-snarl", "wdog-bark", "aicl-fail", "aicl-done", "smb-en", "imp-trigger", "temp-change", "temp-change-smb"` | `77646f672d736e61726c0077646f672d6261726b006169636c2d6661696c006169636c2d646f6e6500736d622d656e00696d702d747269676765720074656d702d6368616e67650074656d702d6368616e67652d736d6200` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,qpnp-smb5/qcom,schgm-flash@a600`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| reg | `<0xa600 0x100>` | `0000a60000000100` | — |
| interrupts | `<0x2 0xa6 0x2 0x1 0x2 0xa6 0x5 0x1 0x2 0xa6 0x6 0x1 0x2 0xa6 0x7 0x3>` | `00000002000000a6000000020000000100000002000000a6000000050000000100000002000000a6000000060000000100000002000000a60000000700000003` | — |
| interrupt-names | `"flash-state-change", "ilim1-s1", "ilim2-s2", "vreg-ok"` | `666c6173682d73746174652d6368616e676500696c696d312d733100696c696d322d733200767265672d6f6b00` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,qpnp-smb5/qcom,smb5-vbus`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| regulator-name | `"smb5-vbus"` | `736d62352d7662757300` | — |
| phandle | `<0xc0>` | `000000c0` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/qpnp,qg`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-qg"` | `71636f6d2c71706e702d716700` | — |
| #address-cells | `<0x1>` | `00000001` | — |
| #size-cells | `<0x1>` | `00000001` | — |
| qcom,qg-iterm-ma | `<0x10e>` | `0000010e` | — |
| qcom,hold-soc-while-full | `(boolean/empty)` | `` | — |
| qcom,linearize-soc | `(boolean/empty)` | `` | — |
| qcom,qg-vadc | `<0xc2>` | `000000c2` | /soc/qcom,spmi@200f000/qcom,pmi632@2/vadc@3100 |
| qcom,pmic-revid | `<0xc8>` | `000000c8` | /soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,revid@100 |
| qcom,battery-data | `<0xcd>` | `000000cd` | /qcom,battery-data |
| qcom,battery-atl | `"ATL_4850mAH_FG_averaged_MasterSlave_Jan3th2019"` | `41544c5f343835306d41485f46475f61766572616765645f4d6173746572536c6176655f4a616e3374683230313900` | — |
| qcom,battery-lwn | `"LWN_Sunwoda_4850mAH_FG_averaged_MasterSlave_Jan3th2019"` | `4c574e5f53756e776f64615f343835306d41485f46475f61766572616765645f4d6173746572536c6176655f4a616e3374683230313900` | — |
| qcom,esr-disable | `(boolean/empty)` | `` | — |
| phandle | `<0x239>` | `00000239` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/qpnp,qg/qcom,qgauge@4800`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| status | `"okay"` | `6f6b617900` | — |
| reg | `<0x4800 0x100>` | `0000480000000100` | — |
| interrupts | `<0x2 0x48 0x0 0x3 0x2 0x48 0x1 0x3 0x2 0x48 0x2 0x1 0x2 0x48 0x3 0x1 0x2 0x48 0x4 0x1>` | `0000000200000048000000000000000300000002000000480000000100000003000000020000004800000002000000010000000200000048000000030000000100000002000000480000000400000001` | — |
| interrupt-names | `"qg-batt-missing", "qg-vbat-low", "qg-vbat-empty", "qg-fifo-done", "qg-good-ocv"` | `71672d626174742d6d697373696e670071672d766261742d6c6f770071672d766261742d656d7074790071672d6669666f2d646f6e650071672d676f6f642d6f637600` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/qpnp,qg/qcom,qg-sdam@b100`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| status | `"okay"` | `6f6b617900` | — |
| reg | `<0xb100 0x100>` | `0000b10000000100` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/bcl@3d00`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,bcl-v5"` | `71636f6d2c62636c2d763500` | — |
| reg | `<0x3d00 0x100>` | `00003d0000000100` | — |
| interrupts | `<0x2 0x3d 0x0 0x0 0x2 0x3d 0x1 0x0 0x2 0x3d 0x0 0x0 0x2 0x3d 0x1 0x0 0x2 0x3d 0x2 0x0>` | `000000020000003d0000000000000000000000020000003d0000000100000000000000020000003d0000000000000000000000020000003d0000000100000000000000020000003d0000000200000000` | — |
| interrupt-names | `"bcl-ibat-lvl0", "bcl-ibat-lvl1", "bcl-vbat-lvl0", "bcl-vbat-lvl1", "bcl-vbat-lvl2"` | `62636c2d696261742d6c766c300062636c2d696261742d6c766c310062636c2d766261742d6c766c300062636c2d766261742d6c766c310062636c2d766261742d6c766c3200` | — |
| #thermal-sensor-cells | `<0x1>` | `00000001` | — |
| phandle | `<0x87>` | `00000087` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/bcl-soc`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,msm-bcl-soc"` | `71636f6d2c6d736d2d62636c2d736f6300` | — |
| #thermal-sensor-cells | `<0x0>` | `00000000` | — |
| phandle | `<0x89>` | `00000089` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,pbs@7400`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-pbs"` | `71636f6d2c71706e702d70627300` | — |
| reg | `<0x7400 0x100>` | `0000740000000100` | — |
| phandle | `<0xcf>` | `000000cf` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,sdam@b600`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,spmi-sdam"` | `71636f6d2c73706d692d7364616d00` | — |
| reg | `<0xb600 0x100>` | `0000b60000000100` | — |
| phandle | `<0xce>` | `000000ce` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,spmi-pmic"` | `71636f6d2c73706d692d706d696300` | — |
| reg | `<0x3 0x0>` | `0000000300000000` | — |
| #address-cells | `<0x1>` | `00000001` | — |
| #size-cells | `<0x1>` | `00000001` | — |
| phandle | `<0x23a>` | `0000023a` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qcom,vibrator@5700`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-vibrator-ldo"` | `71636f6d2c71706e702d7669627261746f722d6c646f00` | — |
| reg | `<0x5700 0x100>` | `0000570000000100` | — |
| qcom,vib-ldo-volt-uv | `<0x2dc6c0>` | `002dc6c0` | — |
| qcom,disable-overdrive | `(boolean/empty)` | `` | — |
| phandle | `<0x23b>` | `0000023b` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qcom,pwms@b300`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,pwm-lpg"` | `71636f6d2c70776d2d6c706700` | — |
| reg | `<0xb300 0x500>` | `0000b30000000500` | — |
| reg-names | `"lpg-base"` | `6c70672d6261736500` | — |
| #pwm-cells | `<0x2>` | `00000002` | — |
| nvmem-names | `"ppg_sdam"` | `7070675f7364616d00` | — |
| nvmem | `<0xce>` | `000000ce` | — |
| qcom,pbs-client | `<0xcf>` | `000000cf` | — |
| qcom,lut-sdam-base | `<0x80>` | `00000080` | — |
| qcom,lut-patterns | `<0x0 0x0 0x0 0xe 0x1c 0x2a 0x38 0x46 0x54 0x64 0x64 0x54 0x46 0x38 0x2a 0x1c 0xe 0x0 0x0 0x0>` | `0000000000000000000000000000000e0000001c0000002a00000038000000460000005400000064000000640000005400000046000000380000002a0000001c0000000e000000000000000000000000` | — |
| phandle | `<0xd0>` | `000000d0` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qcom,pwms@b300/lpg@1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lpg-chan-id | `<0x1>` | `00000001` | — |
| qcom,ramp-step-ms | `<0xc8>` | `000000c8` | — |
| qcom,ramp-low-index | `<0x0>` | `00000000` | — |
| qcom,ramp-high-index | `<0x13>` | `00000013` | — |
| qcom,ramp-pattern-repeat | `(boolean/empty)` | `` | — |
| qcom,lpg-sdam-base | `<0x48>` | `00000048` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qcom,pwms@b300/lpg@2`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lpg-chan-id | `<0x2>` | `00000002` | — |
| qcom,ramp-step-ms | `<0xc8>` | `000000c8` | — |
| qcom,ramp-low-index | `<0x0>` | `00000000` | — |
| qcom,ramp-high-index | `<0x13>` | `00000013` | — |
| qcom,ramp-pattern-repeat | `(boolean/empty)` | `` | — |
| qcom,lpg-sdam-base | `<0x56>` | `00000056` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qcom,pwms@b300/lpg@3`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lpg-chan-id | `<0x3>` | `00000003` | — |
| qcom,ramp-step-ms | `<0xc8>` | `000000c8` | — |
| qcom,ramp-low-index | `<0x0>` | `00000000` | — |
| qcom,ramp-high-index | `<0x13>` | `00000013` | — |
| qcom,ramp-pattern-repeat | `(boolean/empty)` | `` | — |
| qcom,lpg-sdam-base | `<0x64>` | `00000064` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qcom,leds@d000`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,tri-led"` | `71636f6d2c7472692d6c656400` | — |
| reg | `<0xd000 0x100>` | `0000d00000000100` | — |
| phandle | `<0x23c>` | `0000023c` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qcom,leds@d000/red`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"red"` | `72656400` | — |
| pwms | `<0xd0 0x0 0xf4240>` | `000000d000000000000f4240` | — |
| led-sources | `<0x0>` | `00000000` | — |
| linux,default-trigger | `"timer"` | `74696d657200` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qcom,leds@d000/green`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"green"` | `677265656e00` | — |
| pwms | `<0xd0 0x1 0xf4240>` | `000000d000000001000f4240` | — |
| led-sources | `<0x1>` | `00000001` | — |
| linux,default-trigger | `"timer"` | `74696d657200` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qcom,leds@d000/blue`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"blue"` | `626c756500` | — |
| pwms | `<0xd0 0x2 0xf4240>` | `000000d000000002000f4240` | — |
| led-sources | `<0x2>` | `00000002` | — |
| linux,default-trigger | `"timer"` | `74696d657200` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qpnp-lcdb@ec00`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-lcdb-regulator"` | `71636f6d2c71706e702d6c6364622d726567756c61746f7200` | — |
| #address-cells | `<0x1>` | `00000001` | — |
| #size-cells | `<0x1>` | `00000001` | — |
| reg | `<0xec00 0x100>` | `0000ec0000000100` | — |
| interrupts | `<0x3 0xec 0x1 0x1>` | `00000003000000ec0000000100000001` | — |
| interrupt-names | `"sc-irq"` | `73632d69727100` | — |
| qcom,pmic-revid | `<0xc8>` | `000000c8` | /soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,revid@100 |
| qcom,voltage-step-ramp | `(boolean/empty)` | `` | — |
| phandle | `<0x23d>` | `0000023d` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qpnp-lcdb@ec00/ldo`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"ldo"` | `6c646f00` | — |
| regulator-name | `"lcdb_ldo"` | `6c6364625f6c646f00` | — |
| regulator-min-microvolt | `<0x3d0900>` | `003d0900` | — |
| regulator-max-microvolt | `<0x5b8d80>` | `005b8d80` | — |
| phandle | `<0x23e>` | `0000023e` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qpnp-lcdb@ec00/ncp`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"ncp"` | `6e637000` | — |
| regulator-name | `"lcdb_ncp"` | `6c6364625f6e637000` | — |
| regulator-min-microvolt | `<0x3d0900>` | `003d0900` | — |
| regulator-max-microvolt | `<0x5b8d80>` | `005b8d80` | — |
| phandle | `<0x23f>` | `0000023f` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qpnp-lcdb@ec00/bst`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"bst"` | `62737400` | — |
| regulator-name | `"lcdb_bst"` | `6c6364625f62737400` | — |
| regulator-min-microvolt | `<0x47b760>` | `0047b760` | — |
| regulator-max-microvolt | `<0x5fbfb8>` | `005fbfb8` | — |
| phandle | `<0x240>` | `00000240` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qcom,leds@d300`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,qpnp-flash-led-v2"` | `71636f6d2c71706e702d666c6173682d6c65642d763200` | — |
| status | `"okay"` | `6f6b617900` | — |
| reg | `<0xd300 0x100>` | `0000d30000000100` | — |
| label | `"flash"` | `666c61736800` | — |
| interrupts | `<0x3 0xd3 0x0 0x1 0x3 0xd3 0x3 0x1 0x3 0xd3 0x4 0x1>` | `00000003000000d3000000000000000100000003000000d3000000030000000100000003000000d30000000400000001` | — |
| interrupt-names | `"led-fault-irq", "all-ramp-down-done-irq", "all-ramp-up-done-irq"` | `6c65642d6661756c742d69727100616c6c2d72616d702d646f776e2d646f6e652d69727100616c6c2d72616d702d75702d646f6e652d69727100` | — |
| qcom,short-circuit-det | `(boolean/empty)` | `` | — |
| qcom,open-circuit-det | `(boolean/empty)` | `` | — |
| qcom,vph-droop-det | `(boolean/empty)` | `` | — |
| qcom,thermal-derate-en | `(boolean/empty)` | `` | — |
| qcom,thermal-derate-current | `<0xc8 0x1f4 0x3e8>` | `000000c8000001f4000003e8` | — |
| qcom,isc-delay | `<0xc0>` | `000000c0` | — |
| qcom,pmic-revid | `<0xc8>` | `000000c8` | /soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,revid@100 |
| phandle | `<0x241>` | `00000241` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qcom,leds@d300/qcom,flash_0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"flash"` | `666c61736800` | — |
| qcom,led-name | `"led:flash_0"` | `6c65643a666c6173685f3000` | — |
| qcom,max-current | `<0x5dc>` | `000005dc` | — |
| qcom,default-led-trigger | `"flash0_trigger"` | `666c617368305f7472696767657200` | — |
| qcom,id | `<0x0>` | `00000000` | — |
| qcom,current-ma | `<0x3e8>` | `000003e8` | — |
| qcom,duration-ms | `<0x500>` | `00000500` | — |
| qcom,ires-ua | `<0x30d4>` | `000030d4` | — |
| qcom,hdrm-voltage-mv | `<0x190>` | `00000190` | — |
| qcom,hdrm-vol-hi-lo-win-mv | `<0x64>` | `00000064` | — |
| phandle | `<0x16f>` | `0000016f` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qcom,leds@d300/qcom,flash_1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"flash"` | `666c61736800` | — |
| qcom,led-name | `"led:flash_1"` | `6c65643a666c6173685f3100` | — |
| qcom,max-current | `<0x5dc>` | `000005dc` | — |
| qcom,default-led-trigger | `"flash1_trigger"` | `666c617368315f7472696767657200` | — |
| qcom,id | `<0x1>` | `00000001` | — |
| qcom,current-ma | `<0x3e8>` | `000003e8` | — |
| qcom,duration-ms | `<0x500>` | `00000500` | — |
| qcom,ires-ua | `<0x30d4>` | `000030d4` | — |
| qcom,hdrm-voltage-mv | `<0x190>` | `00000190` | — |
| qcom,hdrm-vol-hi-lo-win-mv | `<0x64>` | `00000064` | — |
| phandle | `<0x170>` | `00000170` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qcom,leds@d300/qcom,torch_0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"torch"` | `746f72636800` | — |
| qcom,led-name | `"led:torch_0"` | `6c65643a746f7263685f3000` | — |
| qcom,max-current | `<0x1f4>` | `000001f4` | — |
| qcom,default-led-trigger | `"torch0_trigger"` | `746f726368305f7472696767657200` | — |
| qcom,id | `<0x0>` | `00000000` | — |
| qcom,current-ma | `<0x12c>` | `0000012c` | — |
| qcom,ires-ua | `<0x30d4>` | `000030d4` | — |
| qcom,hdrm-voltage-mv | `<0x190>` | `00000190` | — |
| qcom,hdrm-vol-hi-lo-win-mv | `<0x64>` | `00000064` | — |
| phandle | `<0x171>` | `00000171` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qcom,leds@d300/qcom,torch_1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"torch"` | `746f72636800` | — |
| qcom,led-name | `"led:torch_1"` | `6c65643a746f7263685f3100` | — |
| qcom,max-current | `<0x1f4>` | `000001f4` | — |
| qcom,default-led-trigger | `"torch1_trigger"` | `746f726368315f7472696767657200` | — |
| qcom,id | `<0x1>` | `00000001` | — |
| qcom,current-ma | `<0x12c>` | `0000012c` | — |
| qcom,ires-ua | `<0x30d4>` | `000030d4` | — |
| qcom,hdrm-voltage-mv | `<0x190>` | `00000190` | — |
| qcom,hdrm-vol-hi-lo-win-mv | `<0x64>` | `00000064` | — |
| phandle | `<0x172>` | `00000172` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qcom,leds@d300/qcom,led_switch_0`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"switch"` | `73776974636800` | — |
| qcom,led-name | `"led:switch_0"` | `6c65643a7377697463685f3000` | — |
| qcom,led-mask | `<0x3>` | `00000003` | — |
| qcom,default-led-trigger | `"switch0_trigger"` | `737769746368305f7472696767657200` | — |
| phandle | `<0x173>` | `00000173` | — |

## `/soc/qcom,spmi@200f000/qcom,pmi632@3/qcom,leds@d300/qcom,led_switch_1`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| label | `"switch"` | `73776974636800` | — |
| qcom,led-name | `"led:switch_1"` | `6c65643a7377697463685f3100` | — |
| qcom,led-mask | `<0x2>` | `00000002` | — |
| qcom,default-led-trigger | `"switch1_trigger"` | `737769746368315f7472696767657200` | — |
| phandle | `<0x242>` | `00000242` | — |

## `/soc/regulator@b018000`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,cpr-regulator"` | `71636f6d2c6370722d726567756c61746f7200` | — |
| reg | `<0xb018000 0x1000 0xb011064 0x4 0xa4000 0x1000>` | `0b018000000010000b01106400000004000a400000001000` | — |
| reg-names | `"rbcpr", "rbcpr_clk", "efuse_addr"` | `72626370720072626370725f636c6b0065667573655f6164647200` | — |
| interrupts | `<0x0 0xf 0x0>` | `000000000000000f00000000` | — |
| regulator-name | `"apc_corner"` | `6170635f636f726e657200` | — |
| regulator-min-microvolt | `<0x1>` | `00000001` | — |
| regulator-max-microvolt | `<0x6>` | `00000006` | — |
| qcom,cpr-fuse-corners | `<0x3>` | `00000003` | — |
| qcom,cpr-voltage-ceiling | `<0xc5c10 0xce4c8 0xef420>` | `000c5c10000ce4c8000ef420` | — |
| qcom,cpr-voltage-floor | `<0xaae60 0xaae60 0xc0df0>` | `000aae60000aae60000c0df0` | — |
| vdd-apc-supply | `<0xe6>` | `000000e6` | /soc/qcom,spmi@200f000/qcom,pm8953@1/spm-regulator@2000 |
| mem-acc-supply | `<0xe7>` | `000000e7` | /soc/apc-mem-acc-regulator |
| qcom,cpr-ref-clk | `<0x4b00>` | `00004b00` | — |
| qcom,cpr-timer-delay | `<0x1388>` | `00001388` | — |
| qcom,cpr-timer-cons-up | `<0x0>` | `00000000` | — |
| qcom,cpr-timer-cons-down | `<0x2>` | `00000002` | — |
| qcom,cpr-irq-line | `<0x0>` | `00000000` | — |
| qcom,cpr-step-quotient | `<0xa>` | `0000000a` | — |
| qcom,cpr-up-threshold | `<0x2>` | `00000002` | — |
| qcom,cpr-down-threshold | `<0x4>` | `00000004` | — |
| qcom,cpr-idle-clocks | `<0xf>` | `0000000f` | — |
| qcom,cpr-gcnt-time | `<0x1>` | `00000001` | — |
| qcom,vdd-apc-step-up-limit | `<0x1>` | `00000001` | — |
| qcom,vdd-apc-step-down-limit | `<0x1>` | `00000001` | — |
| qcom,cpr-apc-volt-step | `<0x1388>` | `00001388` | — |
| qcom,cpr-fuse-row | `<0x43 0x0>` | `0000004300000000` | — |
| qcom,cpr-fuse-target-quot | `<0x2a 0x18 0x6>` | `0000002a0000001800000006` | — |
| qcom,cpr-fuse-ro-sel | `<0x3c 0x39 0x36>` | `0000003c0000003900000036` | — |
| qcom,cpr-init-voltage-ref | `<0xb98c0 0xc2178 0xde2b0>` | `000b98c0000c2178000de2b0` | — |
| qcom,cpr-fuse-init-voltage | `<0x43 0x24 0x6 0x0 0x43 0x12 0x6 0x0 0x43 0x0 0x6 0x0>` | `000000430000002400000006000000000000004300000012000000060000000000000043000000000000000600000000` | — |
| qcom,cpr-fuse-quot-offset | `<0x47 0x1a 0x6 0x0 0x47 0x14 0x6 0x0 0x46 0x36 0x7 0x0>` | `000000470000001a00000006000000000000004700000014000000060000000000000046000000360000000700000000` | — |
| qcom,cpr-fuse-quot-offset-scale | `<0x5 0x5 0x5>` | `000000050000000500000005` | — |
| qcom,cpr-init-voltage-step | `<0x2710>` | `00002710` | — |
| qcom,cpr-corner-map | `<0x1 0x2 0x3 0x3 0x3 0x3>` | `000000010000000200000003000000030000000300000003` | — |
| qcom,cpr-corner-frequency-map | `<0x1 0x4dd1e000 0x2 0x59439000 0x3 0x65da3800 0x4 0x6b931000 0x5 0x74bad000 0x6 0x7829b800>` | `000000014dd1e00000000002594390000000000365da3800000000046b9310000000000574bad000000000067829b800` | — |
| qcom,speed-bin-fuse-sel | `<0x25 0x22 0x3 0x0>` | `00000025000000220000000300000000` | — |
| qcom,cpr-speed-bin-max-corners | `<0x0 0xffffffff 0x1 0x2 0x5 0x1 0xffffffff 0x1 0x2 0x5 0x4 0xffffffff 0x1 0x2 0x6 0x5 0xffffffff 0x1 0x2 0x6>` | `00000000ffffffff00000001000000020000000500000001ffffffff00000001000000020000000500000004ffffffff00000001000000020000000600000005ffffffff000000010000000200000006` | — |
| qcom,cpr-fuse-revision | `<0x45 0x27 0x3 0x0>` | `00000045000000270000000300000000` | — |
| qcom,cpr-quot-adjust-scaling-factor-max | `<0x0 0x578 0x578>` | `000000000000057800000578` | — |
| qcom,cpr-voltage-scaling-factor-max | `<0x0 0x7d0 0x7d0>` | `00000000000007d0000007d0` | — |
| qcom,cpr-scaled-init-voltage-as-ceiling | `(boolean/empty)` | `` | — |
| qcom,cpr-fuse-version-map | `<0xffffffff 0xffffffff 0x0 0xffffffff 0xffffffff 0xffffffff 0xffffffff 0xffffffff 0x1 0xffffffff 0xffffffff 0xffffffff 0xffffffff 0xffffffff 0xffffffff 0xffffffff 0xffffffff 0xffffffff>` | `ffffffffffffffff00000000ffffffffffffffffffffffffffffffffffffffff00000001ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff` | — |
| qcom,cpr-quotient-adjustment | `<0x42 0x4d 0x42 0xffffffb6 0x0 0xffffffe2 0x0 0x0 0x0>` | `000000420000004d00000042ffffffb600000000ffffffe2000000000000000000000000` | — |
| qcom,cpr-enable | `(boolean/empty)` | `` | — |
| qcom,mem-acc-corner-map | `<0x1 0x1 0x1 0x1 0x2 0x2>` | `000000010000000100000001000000010000000200000002` | — |
| qcom,cpr-floor-to-ceiling-max-range | `<0xc350 0xc350 0xfde8 0xfde8 0xfde8 0xfde8 0xc350 0xc350 0xfde8 0xfde8 0xfde8 0xfde8 0xc350 0xc350 0xfde8 0xfde8 0xfde8 0xfde8>` | `0000c3500000c3500000fde80000fde80000fde80000fde80000c3500000c3500000fde80000fde80000fde80000fde80000c3500000c3500000fde80000fde80000fde80000fde8` | — |
| qcom,cpr-voltage-ceiling-override | `<0xffffffff 0xffffffff 0xc5c10 0xce4c8 0xd8108 0xef420 0xef420 0xef420>` | `ffffffffffffffff000c5c10000ce4c8000d8108000ef420000ef420000ef420` | — |
| qcom,cpr-virtual-corner-quotient-adjustment | `<0x0 0x0 0x0 0x0 0x0 0x0 0x0 0x0 0xffffffea 0x0 0x0 0x0 0x0 0x0 0x0 0x0 0x0 0x0>` | `0000000000000000000000000000000000000000000000000000000000000000ffffffea000000000000000000000000000000000000000000000000000000000000000000000000` | — |
| phandle | `<0xa6>` | `000000a6` | — |

## `/soc/qcom,msm-dai-q6/qcom,msm-dai-q6-usb-audio-rx`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,msm-dai-q6-dev"` | `71636f6d2c6d736d2d6461692d71362d64657600` | — |
| qcom,msm-dai-q6-dev-id | `<0x7000>` | `00007000` | — |
| phandle | `<0x266>` | `00000266` | — |

## `/soc/qcom,msm-dai-q6/qcom,msm-dai-q6-usb-audio-tx`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,msm-dai-q6-dev"` | `71636f6d2c6d736d2d6461692d71362d64657600` | — |
| qcom,msm-dai-q6-dev-id | `<0x7001>` | `00007001` | — |
| phandle | `<0x267>` | `00000267` | — |

## `/soc/apc-mem-acc-regulator`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| compatible | `"qcom,mem-acc-regulator"` | `71636f6d2c6d656d2d6163632d726567756c61746f7200` | — |
| regulator-name | `"apc_mem_acc_corner"` | `6170635f6d656d5f6163635f636f726e657200` | — |
| regulator-min-microvolt | `<0x1>` | `00000001` | — |
| regulator-max-microvolt | `<0x2>` | `00000002` | — |
| qcom,acc-reg-addr-list | `<0x1942138 0x1942130 0x1946004>` | `019421380194213001946004` | — |
| qcom,acc-init-reg-config | `<0x1 0xff>` | `00000001000000ff` | — |
| qcom,num-acc-corners | `<0x2>` | `00000002` | — |
| qcom,boot-acc-corner | `<0x1>` | `00000001` | — |
| qcom,corner1-reg-config | `<0xffffffff 0xffffffff 0xffffffff 0xffffffff 0x2 0xffff 0x3 0xff>` | `ffffffffffffffffffffffffffffffff000000020000ffff00000003000000ff` | — |
| qcom,corner2-reg-config | `<0x2 0x5555 0x3 0x55 0xffffffff 0xffffffff 0xffffffff 0xffffffff>` | `00000002000055550000000300000055ffffffffffffffffffffffffffffffff` | — |
| phandle | `<0xe7>` | `000000e7` | — |

## `/qcom,battery-data`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,batt-id-range-pct | `<0xf>` | `0000000f` | — |
| phandle | `<0xcd>` | `000000cd` | — |

## `/qcom,battery-data/qcom,atl_4850mah`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,max-voltage-uv | `<0x432380>` | `00432380` | — |
| qcom,fg-cc-cv-threshold-uv | `<0x42fc70>` | `0042fc70` | — |
| qcom,fastchg-current-ma | `<0x7d0>` | `000007d0` | — |
| qcom,batt-id-kohm | `<0x38>` | `00000038` | — |
| qcom,battery-beta | `<0xd6b>` | `00000d6b` | — |
| qcom,battery-therm-kohm | `<0xa>` | `0000000a` | — |
| qcom,battery-type | `"ATL_4850mAH_FG_averaged_MasterSlave_Jan3th2019"` | `41544c5f343835306d41485f46475f61766572616765645f4d6173746572536c6176655f4a616e3374683230313900` | — |
| qcom,qg-batt-profile-ver | `<0x64>` | `00000064` | — |
| qcom,jeita-fcc-ranges | `<0x0 0x96 0xee098 0x97 0x1c2 0x1e8480 0x1c3 0x1f4 0x1e8480>` | `0000000000000096000ee09800000097000001c2001e8480000001c3000001f4001e8480` | — |
| qcom,jeita-fv-ranges | `<0x0 0x96 0x432380 0x97 0x1c2 0x432380 0x1c3 0x1f4 0x3f52f0>` | `00000000000000960043238000000097000001c200432380000001c3000001f4003f52f0` | — |
| qcom,jeita-soft-thresholds | `<0x257d 0xfb3>` | `0000257d00000fb3` | — |
| qcom,jeita-hard-thresholds | `<0x3733 0xd93>` | `0000373300000d93` | — |

## `/qcom,battery-data/qcom,atl_4850mah/qcom,fcc1-temp-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0x0 0xa 0x19 0x28 0x32>` | `000000000000000a000000190000002800000032` | — |
| qcom,lut-data | `<0x1279 0x12fe 0x1361 0x137b 0x138d>` | `00001279000012fe000013610000137b0000138d` | — |

## `/qcom,battery-data/qcom,atl_4850mah/qcom,fcc2-temp-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0xfffffff6 0x0 0xa 0x19 0x28 0x32>` | `fffffff6000000000000000a000000190000002800000032` | — |
| qcom,lut-data | `<0x134d 0x1351 0x136a 0x1351 0x1351 0x1351>` | `0000134d000013510000136a000013510000135100001351` | — |

## `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-v1-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0x0 0xa 0x19 0x28 0x32>` | `000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0xaa1a 0xaad4 0xab2a 0xab44 0xab51 0xa90e 0xaa01 0xaa5d 0xaa71 0xaa77 0xa816 0xa902 0xa97a 0xa99b 0xa9ae 0xa72a 0xa80b 0xa88d 0xa8bd 0xa8d1 0xa644 0xa71e 0xa7a0 0xa7da 0xa7ee 0xa55f 0xa632 0xa6b2 0xa6ee 0xa708 0xa47d 0xa548 0xa5c5 0xa601 0xa620 0xa3a0 0xa460 0xa4d9 0xa519 0xa539 0xa2c5 0xa37f 0xa3f1 0xa434 0xa452 0xa1f4 0xa2a1 0xa30d 0xa351 0xa36d 0xa139 0xa1cc 0xa22b 0xa26c 0xa289 0xa084 0xa107 0xa153 0xa18d 0xa1a9 0x9fb4 0xa04a 0xa089 0xa0b5 0xa0ce 0x9ebc 0x9f7b 0x9fc4 0x9fe4 0x9ff9 0x9dcb 0x9e8e 0x9ef2 0x9f16 0x9f2a 0x9cfa 0x9da9 0x9e16 0x9e4b 0x9e60 0x9c39 0x9ce7 0x9d4b 0x9d88 0x9d9d 0x9b96 0x9c36 0x9c94 0x9cd1 0x9ce6 0x9b10 0x9b98 0x9be8 0x9c23 0x9c36 0x9a94 0x9b12 0x9b4d 0x9b7e 0x9b8c 0x9a14 0x9a87 0x9abe 0x9ae5 0x9aee 0x9996 0x99df 0x9a07 0x9a32 0x9a3e 0x9917 0x9927 0x98f1 0x992c 0x994f 0x9896 0x986d 0x97f8 0x9830 0x985b 0x9817 0x97a2 0x9772 0x979e 0x97bc 0x979d 0x96ff 0x970e 0x9737 0x9748 0x9726 0x969f 0x96b3 0x96d5 0x96dd 0x96bd 0x9658 0x9660 0x9673 0x9673 0x965e 0x9619 0x9613 0x9618 0x9611 0x960b 0x95e2 0x95ca 0x95c2 0x95b6 0x95cf 0x95b2 0x9587 0x9572 0x9563 0x95a0 0x9584 0x954a 0x952c 0x951a 0x9579 0x9559 0x9512 0x94ee 0x94db 0x9556 0x9533 0x94e0 0x94b6 0x949e 0x9538 0x9511 0x94b7 0x9485 0x9464 0x9518 0x94ee 0x9490 0x9457 0x942b 0x94f8 0x94cc 0x9469 0x9425 0x93ed 0x94d2 0x94a6 0x9442 0x93f1 0x93ad 0x9498 0x946f 0x940c 0x93b1 0x9365 0x9448 0x9414 0x93b3 0x935b 0x9311 0x93e9 0x93a9 0x9345 0x92f6 0x92b1 0x9374 0x9331 0x92d3 0x9289 0x9245 0x92ed 0x92a8 0x9252 0x920d 0x91c7 0x9249 0x920b 0x91ba 0x9176 0x9131 0x91c5 0x9180 0x912d 0x90e6 0x90a2 0x9168 0x9122 0x90d0 0x9086 0x9048 0x914b 0x9107 0x90b7 0x906d 0x902f 0x913e 0x90f7 0x90a8 0x905c 0x901c 0x9122 0x90e1 0x9096 0x904a 0x900b 0x90f2 0x90b4 0x9066 0x9026 0x8fe0 0x901d 0x8fca 0x8f79 0x8f6b 0x8f07 0x8e6e 0x8e20 0x8dd2 0x8de8 0x8d79 0x8c41 0x8bed 0x8ba1 0x8be0 0x8b6b 0x894c 0x88ed 0x88a5 0x892c 0x88aa 0x84b4 0x8446 0x8416 0x8540 0x849d 0x7530 0x7530 0x7530 0x7530 0x7530>` | `0000aa1a0000aad40000ab2a0000ab440000ab510000a90e0000aa010000aa5d0000aa710000aa770000a8160000a9020000a97a0000a99b0000a9ae0000a72a0000a80b0000a88d0000a8bd0000a8d10000a6440000a71e0000a7a00000a7da0000a7ee0000a55f0000a6320000a6b20000a6ee0000a7080000a47d0000a5480000a5c50000a6010000a6200000a3a00000a4600000a4d90000a5190000a5390000a2c50000a37f0000a3f10000a4340000a4520000a1f40000a2a10000a30d0000a3510000a36d0000a1390000a1cc0000a22b0000a26c0000a2890000a0840000a1070000a1530000a18d0000a1a900009fb40000a04a0000a0890000a0b50000a0ce00009ebc00009f7b00009fc400009fe400009ff900009dcb00009e8e00009ef200009f1600009f2a00009cfa00009da900009e1600009e4b00009e6000009c3900009ce700009d4b00009d8800009d9d00009b9600009c3600009c9400009cd100009ce600009b1000009b9800009be800009c2300009c3600009a9400009b1200009b4d00009b7e00009b8c00009a1400009a8700009abe00009ae500009aee00009996000099df00009a0700009a3200009a3e0000991700009927000098f10000992c0000994f000098960000986d000097f8000098300000985b00009817000097a2000097720000979e000097bc0000979d000096ff0000970e0000973700009748000097260000969f000096b3000096d5000096dd000096bd000096580000966000009673000096730000965e000096190000961300009618000096110000960b000095e2000095ca000095c2000095b6000095cf000095b2000095870000957200009563000095a0000095840000954a0000952c0000951a000095790000955900009512000094ee000094db0000955600009533000094e0000094b60000949e0000953800009511000094b7000094850000946400009518000094ee00009490000094570000942b000094f8000094cc0000946900009425000093ed000094d2000094a600009442000093f1000093ad000094980000946f0000940c000093b1000093650000944800009414000093b30000935b00009311000093e9000093a900009345000092f6000092b10000937400009331000092d30000928900009245000092ed000092a8000092520000920d000091c7000092490000920b000091ba0000917600009131000091c5000091800000912d000090e6000090a20000916800009122000090d000009086000090480000914b00009107000090b70000906d0000902f0000913e000090f7000090a80000905c0000901c00009122000090e1000090960000904a0000900b000090f2000090b4000090660000902600008fe00000901d00008fca00008f7900008f6b00008f0700008e6e00008e2000008dd200008de800008d7900008c4100008bed00008ba100008be000008b6b0000894c000088ed000088a50000892c000088aa000084b40000844600008416000085400000849d0000753000007530000075300000753000007530` | — |

## `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-v2-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0xfffffff6 0x0 0xa 0x19 0x28 0x32>` | `fffffff6000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0xab72 0xab5e 0xab4a 0xab04 0xaaf0 0xaadc 0xaa05 0xaa1d 0xaa34 0xa9f2 0xa9f5 0xa9e7 0xa8b3 0xa8f1 0xa92a 0xa8eb 0xa8ff 0xa8f7 0xa77e 0xa7de 0xa82c 0xa7f1 0xa80f 0xa80a 0xa661 0xa6e3 0xa73b 0xa704 0xa726 0xa723 0xa564 0xa5ed 0xa64d 0xa619 0xa63d 0xa63b 0xa493 0xa4f4 0xa55f 0xa52f 0xa555 0xa553 0xa3cc 0xa403 0xa473 0xa446 0xa46d 0xa46b 0xa2d3 0xa326 0xa38d 0xa362 0xa389 0xa386 0xa1b2 0xa257 0xa2ab 0xa282 0xa2a6 0xa2a3 0xa0d8 0xa188 0xa1cd 0xa1a5 0xa1c6 0xa1c4 0xa061 0xa0b4 0xa0f4 0xa0ca 0xa0ea 0xa0ea 0x9fe9 0x9fe2 0xa020 0x9ff3 0xa012 0xa014 0x9ef3 0x9f25 0x9f5d 0x9f28 0x9f46 0x9f46 0x9d77 0x9e72 0x9ea2 0x9e64 0x9e80 0x9e7c 0x9c2c 0x9d8d 0x9dd0 0x9d9d 0x9dba 0x9db8 0x9b1b 0x9c3a 0x9cde 0x9cc9 0x9cee 0x9cf7 0x9a2f 0x9af7 0x9bec 0x9c02 0x9c2d 0x9c3e 0x9972 0x9a2d 0x9b0b 0x9b62 0x9b88 0x9b96 0x98d2 0x998d 0x9a34 0x9ad4 0x9af0 0x9af5 0x9833 0x98e9 0x996b 0x9a1a 0x9a35 0x9a37 0x9797 0x9841 0x98ad 0x9916 0x9944 0x994a 0x9702 0x97a3 0x9804 0x9827 0x9862 0x986b 0x966c 0x9715 0x9770 0x9780 0x97b4 0x97bb 0x95df 0x9691 0x96ea 0x96f5 0x971e 0x9721 0x9577 0x9608 0x966d 0x967b 0x969f 0x96a2 0x9527 0x9574 0x95f8 0x9610 0x9633 0x9636 0x94e4 0x94fe 0x9591 0x95af 0x95d0 0x95d3 0x94a9 0x94b1 0x9539 0x9555 0x9574 0x9576 0x9475 0x9474 0x94e7 0x9502 0x951f 0x951f 0x9442 0x9441 0x9492 0x94b8 0x94d3 0x94d1 0x9412 0x9418 0x943f 0x9473 0x948d 0x948a 0x93e1 0x93ef 0x93fc 0x9433 0x944b 0x9447 0x93ad 0x93c4 0x93c7 0x93f4 0x9410 0x940b 0x9377 0x9398 0x9399 0x93b8 0x93d3 0x93cd 0x9341 0x936b 0x9371 0x937a 0x9383 0x9373 0x9309 0x933e 0x934c 0x933a 0x9323 0x92fc 0x92cd 0x930a 0x9320 0x92f8 0x92c6 0x9290 0x928b 0x92cd 0x92ea 0x92b2 0x9272 0x9233 0x9244 0x9288 0x92a9 0x9268 0x9220 0x91dd 0x91f9 0x9239 0x925a 0x921c 0x91d4 0x918f 0x91a8 0x91db 0x91f8 0x91c7 0x9185 0x9142 0x9158 0x916e 0x917c 0x915b 0x911c 0x90d9 0x9109 0x90f8 0x90fc 0x90d5 0x909e 0x905a 0x90b7 0x9082 0x9066 0x9043 0x9010 0x8fd2 0x9051 0x9014 0x9024 0x9010 0x8fde 0x8fa6 0x901d 0x8fe9 0x9007 0x9005 0x8fd5 0x8f99 0x8fec 0x8fbd 0x8fef 0x8ff4 0x8fc5 0x8f8b 0x8fa5 0x8f8b 0x8fcd 0x8fd9 0x8fac 0x8f76 0x8f3a 0x8f3e 0x8f8b 0x8f9b 0x8f7f 0x8f41 0x8e72 0x8e9d 0x8ebf 0x8ec6 0x8ed0 0x8e6f 0x8d0d 0x8d35 0x8d08 0x8d0e 0x8d43 0x8cd4 0x8ae5 0x8b0d 0x8a9e 0x8ac4 0x8b25 0x8aac 0x87cc 0x87f0 0x8751 0x87ac 0x884d 0x87cf 0x82de 0x8324 0x8243 0x82ff 0x8429 0x8399 0x755d 0x7868 0x741c 0x75e6 0x7d58 0x7cec>` | `0000ab720000ab5e0000ab4a0000ab040000aaf00000aadc0000aa050000aa1d0000aa340000a9f20000a9f50000a9e70000a8b30000a8f10000a92a0000a8eb0000a8ff0000a8f70000a77e0000a7de0000a82c0000a7f10000a80f0000a80a0000a6610000a6e30000a73b0000a7040000a7260000a7230000a5640000a5ed0000a64d0000a6190000a63d0000a63b0000a4930000a4f40000a55f0000a52f0000a5550000a5530000a3cc0000a4030000a4730000a4460000a46d0000a46b0000a2d30000a3260000a38d0000a3620000a3890000a3860000a1b20000a2570000a2ab0000a2820000a2a60000a2a30000a0d80000a1880000a1cd0000a1a50000a1c60000a1c40000a0610000a0b40000a0f40000a0ca0000a0ea0000a0ea00009fe900009fe20000a02000009ff30000a0120000a01400009ef300009f2500009f5d00009f2800009f4600009f4600009d7700009e7200009ea200009e6400009e8000009e7c00009c2c00009d8d00009dd000009d9d00009dba00009db800009b1b00009c3a00009cde00009cc900009cee00009cf700009a2f00009af700009bec00009c0200009c2d00009c3e0000997200009a2d00009b0b00009b6200009b8800009b96000098d20000998d00009a3400009ad400009af000009af500009833000098e90000996b00009a1a00009a3500009a370000979700009841000098ad00009916000099440000994a00009702000097a30000980400009827000098620000986b0000966c000097150000977000009780000097b4000097bb000095df00009691000096ea000096f50000971e0000972100009577000096080000966d0000967b0000969f000096a20000952700009574000095f8000096100000963300009636000094e4000094fe00009591000095af000095d0000095d3000094a9000094b1000095390000955500009574000095760000947500009474000094e7000095020000951f0000951f000094420000944100009492000094b8000094d3000094d100009412000094180000943f000094730000948d0000948a000093e1000093ef000093fc000094330000944b00009447000093ad000093c4000093c7000093f4000094100000940b000093770000939800009399000093b8000093d3000093cd000093410000936b000093710000937a0000938300009373000093090000933e0000934c0000933a00009323000092fc000092cd0000930a00009320000092f8000092c6000092900000928b000092cd000092ea000092b200009272000092330000924400009288000092a90000926800009220000091dd000091f9000092390000925a0000921c000091d40000918f000091a8000091db000091f8000091c70000918500009142000091580000916e0000917c0000915b0000911c000090d900009109000090f8000090fc000090d50000909e0000905a000090b70000908200009066000090430000901000008fd20000905100009014000090240000901000008fde00008fa60000901d00008fe9000090070000900500008fd500008f9900008fec00008fbd00008fef00008ff400008fc500008f8b00008fa500008f8b00008fcd00008fd900008fac00008f7600008f3a00008f3e00008f8b00008f9b00008f7f00008f4100008e7200008e9d00008ebf00008ec600008ed000008e6f00008d0d00008d3500008d0800008d0e00008d4300008cd400008ae500008b0d00008a9e00008ac400008b2500008aac000087cc000087f000008751000087ac0000884d000087cf000082de0000832400008243000082ff00008429000083990000755d000078680000741c000075e600007d5800007cec` | — |

## `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-z1-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0x0 0xa 0x19 0x28 0x32>` | `000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x3367 0x30c3 0x2e87 0x2d98 0x2d53 0x338b 0x30b5 0x2e7c 0x2d7e 0x2d44 0x338b 0x30b1 0x2e6f 0x2d79 0x2d41 0x3382 0x30ac 0x2e5e 0x2d73 0x2d3d 0x337d 0x30a5 0x2e53 0x2d6e 0x2d3b 0x3383 0x309d 0x2e4c 0x2d6b 0x2d38 0x338b 0x308f 0x2e46 0x2d68 0x2d36 0x3389 0x307d 0x2e40 0x2d65 0x2d35 0x3379 0x3078 0x2e3a 0x2d63 0x2d35 0x336f 0x3078 0x2e38 0x2d62 0x2d35 0x3371 0x3077 0x2e37 0x2d63 0x2d35 0x3375 0x3070 0x2e37 0x2d63 0x2d36 0x3370 0x3060 0x2e37 0x2d63 0x2d37 0x3347 0x3050 0x2e38 0x2d63 0x2d38 0x331e 0x303c 0x2e37 0x2d63 0x2d38 0x330f 0x3030 0x2e36 0x2d63 0x2d38 0x3304 0x3032 0x2e35 0x2d62 0x2d37 0x3303 0x3038 0x2e36 0x2d62 0x2d37 0x3314 0x303f 0x2e36 0x2d62 0x2d38 0x3325 0x3049 0x2e38 0x2d62 0x2d38 0x331c 0x3050 0x2e3c 0x2d65 0x2d39 0x32ff 0x3051 0x2e3f 0x2d67 0x2d3a 0x32f3 0x3051 0x2e43 0x2d68 0x2d3a 0x3301 0x3053 0x2e47 0x2d69 0x2d3b 0x3312 0x3059 0x2e4a 0x2d6b 0x2d3d 0x3316 0x3060 0x2e4d 0x2d6e 0x2d3f 0x3316 0x3064 0x2e51 0x2d71 0x2d41 0x3317 0x3069 0x2e57 0x2d73 0x2d44 0x3324 0x306e 0x2e5c 0x2d75 0x2d46 0x3335 0x3074 0x2e62 0x2d78 0x2d49 0x3337 0x307b 0x2e67 0x2d7c 0x2d4b 0x3333 0x307e 0x2e6b 0x2d7f 0x2d4d 0x332f 0x3082 0x2e6e 0x2d82 0x2d4f 0x3333 0x3086 0x2e72 0x2d85 0x2d51 0x333a 0x308a 0x2e77 0x2d88 0x2d53 0x333f 0x308f 0x2e7c 0x2d8a 0x2d55 0x3342 0x3095 0x2e83 0x2d8d 0x2d57 0x3345 0x309b 0x2e8a 0x2d8f 0x2d5a 0x334a 0x30a3 0x2e8e 0x2d91 0x2d5b 0x3350 0x30ad 0x2e8f 0x2d94 0x2d5d 0x3351 0x30b4 0x2e91 0x2d96 0x2d5d 0x334a 0x30b7 0x2e95 0x2d99 0x2d5f 0x3348 0x30b8 0x2e9d 0x2d9c 0x2d60 0x335d 0x30b6 0x2ea1 0x2d9f 0x2d63 0x3339 0x30b9 0x2ea7 0x2da1 0x2d64 0x3372 0x30d0 0x2eab 0x2da5 0x2d65 0x3359 0x30c4 0x2eaf 0x2da6 0x2d66 0x3365 0x30c9 0x2eb0 0x2da8 0x2d67 0x3319 0x30d5 0x2eab 0x2da9 0x2d68 0x3325 0x30c6 0x2eb2 0x2da9 0x2d69 0x332d 0x30e9 0x2ec1 0x2dad 0x2d6c 0x3338 0x30f3 0x2ec4 0x2db2 0x2d71 0x334b 0x30fa 0x2ed5 0x2dbc 0x2d79 0x33a9 0x310a 0x2f28 0x2dcc 0x2d86 0x33a9 0x310a 0x2f28 0x2dcc 0x2d86 0x33a9 0x310a 0x2f28 0x2dcc 0x2d86>` | `00003367000030c300002e8700002d9800002d530000338b000030b500002e7c00002d7e00002d440000338b000030b100002e6f00002d7900002d4100003382000030ac00002e5e00002d7300002d3d0000337d000030a500002e5300002d6e00002d3b000033830000309d00002e4c00002d6b00002d380000338b0000308f00002e4600002d6800002d36000033890000307d00002e4000002d6500002d35000033790000307800002e3a00002d6300002d350000336f0000307800002e3800002d6200002d35000033710000307700002e3700002d6300002d35000033750000307000002e3700002d6300002d36000033700000306000002e3700002d6300002d37000033470000305000002e3800002d6300002d380000331e0000303c00002e3700002d6300002d380000330f0000303000002e3600002d6300002d38000033040000303200002e3500002d6200002d37000033030000303800002e3600002d6200002d37000033140000303f00002e3600002d6200002d38000033250000304900002e3800002d6200002d380000331c0000305000002e3c00002d6500002d39000032ff0000305100002e3f00002d6700002d3a000032f30000305100002e4300002d6800002d3a000033010000305300002e4700002d6900002d3b000033120000305900002e4a00002d6b00002d3d000033160000306000002e4d00002d6e00002d3f000033160000306400002e5100002d7100002d41000033170000306900002e5700002d7300002d44000033240000306e00002e5c00002d7500002d46000033350000307400002e6200002d7800002d49000033370000307b00002e6700002d7c00002d4b000033330000307e00002e6b00002d7f00002d4d0000332f0000308200002e6e00002d8200002d4f000033330000308600002e7200002d8500002d510000333a0000308a00002e7700002d8800002d530000333f0000308f00002e7c00002d8a00002d55000033420000309500002e8300002d8d00002d57000033450000309b00002e8a00002d8f00002d5a0000334a000030a300002e8e00002d9100002d5b00003350000030ad00002e8f00002d9400002d5d00003351000030b400002e9100002d9600002d5d0000334a000030b700002e9500002d9900002d5f00003348000030b800002e9d00002d9c00002d600000335d000030b600002ea100002d9f00002d6300003339000030b900002ea700002da100002d6400003372000030d000002eab00002da500002d6500003359000030c400002eaf00002da600002d6600003365000030c900002eb000002da800002d6700003319000030d500002eab00002da900002d6800003325000030c600002eb200002da900002d690000332d000030e900002ec100002dad00002d6c00003338000030f300002ec400002db200002d710000334b000030fa00002ed500002dbc00002d79000033a90000310a00002f2800002dcc00002d86000033a90000310a00002f2800002dcc00002d86000033a90000310a00002f2800002dcc00002d86` | — |

## `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-z2-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0x0 0xa 0x19 0x28 0x32>` | `000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x27dc 0x28d0 0x29c4 0x29a8 0x2a52 0x27ef 0x28ae 0x29e9 0x2987 0x2aad 0x2803 0x2892 0x29ea 0x2aa7 0x2a1e 0x2817 0x287e 0x29cc 0x2ab8 0x2aac 0x282c 0x2870 0x29b0 0x2abb 0x2b0d 0x2844 0x2863 0x2991 0x2aba 0x2af2 0x2859 0x2853 0x297e 0x2ab8 0x2abc 0x285a 0x2843 0x297b 0x2a94 0x2a8e 0x2854 0x283a 0x297a 0x2a38 0x2a63 0x284c 0x2834 0x297a 0x2a1a 0x2a2d 0x2842 0x2831 0x297f 0x2a3c 0x29cc 0x2836 0x2830 0x2987 0x2a58 0x297d 0x2822 0x2830 0x2998 0x2a55 0x2987 0x27f9 0x2831 0x29a9 0x2a47 0x29b2 0x27da 0x283b 0x29a7 0x2a29 0x29ce 0x27d6 0x284b 0x299c 0x29d4 0x29db 0x27d4 0x2861 0x2997 0x29a0 0x29e7 0x27d5 0x287f 0x29a8 0x29b7 0x29f3 0x27eb 0x289d 0x29c2 0x29e0 0x2a00 0x2800 0x28bf 0x29d8 0x29f6 0x2a1a 0x27fd 0x28d9 0x29ed 0x2a05 0x2a4d 0x27f2 0x28e5 0x29f3 0x2a16 0x2a69 0x27ec 0x28ed 0x29ea 0x2a32 0x2a31 0x27eb 0x28f4 0x29de 0x2a49 0x29e4 0x27ea 0x28fb 0x29d3 0x2a3f 0x29fa 0x27ec 0x28ff 0x29c7 0x2a1e 0x2a7a 0x27f5 0x2901 0x29c9 0x2a13 0x2aec 0x27fe 0x2903 0x29e6 0x2a22 0x2b4a 0x2807 0x2902 0x2a01 0x2a3d 0x2b86 0x2810 0x28fd 0x2a0e 0x2a70 0x2b48 0x2815 0x28f8 0x2a16 0x2ab3 0x2a9c 0x2818 0x28f9 0x2a17 0x2aba 0x2a29 0x281c 0x28fa 0x2a13 0x2a85 0x29db 0x2821 0x28ff 0x2a11 0x2a62 0x29b5 0x2828 0x290f 0x2a13 0x2a6f 0x29ca 0x2832 0x2920 0x2a18 0x2a8b 0x29fd 0x2840 0x2928 0x2a20 0x2aa9 0x2a42 0x2851 0x292f 0x2a31 0x2acf 0x2aae 0x2862 0x2937 0x2a45 0x2af4 0x2ae2 0x2873 0x2942 0x2a63 0x2b18 0x2ae1 0x2888 0x294b 0x2a7a 0x2b35 0x2ae1 0x289d 0x2951 0x2a7a 0x2b47 0x2ae4 0x28bb 0x2957 0x2a75 0x2b52 0x2aec 0x28ef 0x2965 0x2a70 0x2afc 0x2ad2 0x2a3f 0x29d9 0x2a7d 0x2acd 0x2ac9 0x2aaa 0x2a59 0x2adb 0x2b16 0x2aed 0x2a8d 0x2a4e 0x2ac6 0x2b1d 0x2af1 0x2a25 0x2ab7 0x2ae5 0x2af6 0x2aef 0x2a22 0x2acc 0x2ae1 0x2ae2 0x2ac1 0x2a0f 0x2b03 0x2b05 0x2b1c 0x2bab 0x2a31 0x2b1d 0x2b99 0x2bad 0x2ae7 0x29a1 0x2b2b 0x2b89 0x2afd 0x29d7 0x28da 0x2b05 0x2b98 0x2ad3 0x29fd 0x27b2 0x2a3f 0x2b82 0x2a52 0x29e0 0x27b2 0x2a3f 0x2b82 0x2a52 0x29e0 0x27b2 0x2a3f 0x2b82 0x2a52 0x29e0>` | `000027dc000028d0000029c4000029a800002a52000027ef000028ae000029e90000298700002aad0000280300002892000029ea00002aa700002a1e000028170000287e000029cc00002ab800002aac0000282c00002870000029b000002abb00002b0d00002844000028630000299100002aba00002af200002859000028530000297e00002ab800002abc0000285a000028430000297b00002a9400002a8e000028540000283a0000297a00002a3800002a630000284c000028340000297a00002a1a00002a2d00002842000028310000297f00002a3c000029cc00002836000028300000298700002a580000297d00002822000028300000299800002a5500002987000027f900002831000029a900002a47000029b2000027da0000283b000029a700002a29000029ce000027d60000284b0000299c000029d4000029db000027d40000286100002997000029a0000029e7000027d50000287f000029a8000029b7000029f3000027eb0000289d000029c2000029e000002a0000002800000028bf000029d8000029f600002a1a000027fd000028d9000029ed00002a0500002a4d000027f2000028e5000029f300002a1600002a69000027ec000028ed000029ea00002a3200002a31000027eb000028f4000029de00002a49000029e4000027ea000028fb000029d300002a3f000029fa000027ec000028ff000029c700002a1e00002a7a000027f500002901000029c900002a1300002aec000027fe00002903000029e600002a2200002b4a000028070000290200002a0100002a3d00002b8600002810000028fd00002a0e00002a7000002b4800002815000028f800002a1600002ab300002a9c00002818000028f900002a1700002aba00002a290000281c000028fa00002a1300002a85000029db00002821000028ff00002a1100002a62000029b5000028280000290f00002a1300002a6f000029ca000028320000292000002a1800002a8b000029fd000028400000292800002a2000002aa900002a42000028510000292f00002a3100002acf00002aae000028620000293700002a4500002af400002ae2000028730000294200002a6300002b1800002ae1000028880000294b00002a7a00002b3500002ae10000289d0000295100002a7a00002b4700002ae4000028bb0000295700002a7500002b5200002aec000028ef0000296500002a7000002afc00002ad200002a3f000029d900002a7d00002acd00002ac900002aaa00002a5900002adb00002b1600002aed00002a8d00002a4e00002ac600002b1d00002af100002a2500002ab700002ae500002af600002aef00002a2200002acc00002ae100002ae200002ac100002a0f00002b0300002b0500002b1c00002bab00002a3100002b1d00002b9900002bad00002ae7000029a100002b2b00002b8900002afd000029d7000028da00002b0500002b9800002ad3000029fd000027b200002a3f00002b8200002a52000029e0000027b200002a3f00002b8200002a52000029e0000027b200002a3f00002b8200002a52000029e0` | — |

## `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-z3-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0x0 0xa 0x19 0x28 0x32>` | `000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x4c64 0x4be9 0x4ba4 0x4b82 0x4b65 0x4d0e 0x4c4a 0x4bc6 0x4b8d 0x4b84 0x4d27 0x4c7c 0x4bdb 0x4ba6 0x4b84 0x4d2c 0x4c8b 0x4be7 0x4ba9 0x4b90 0x4d2d 0x4c8f 0x4beb 0x4bad 0x4b9a 0x4d16 0x4c91 0x4bec 0x4bb4 0x4b9d 0x4cf4 0x4c93 0x4bec 0x4bb8 0x4b9e 0x4ce8 0x4c94 0x4bed 0x4bb6 0x4b9e 0x4ce1 0x4c94 0x4bee 0x4baf 0x4b9d 0x4cde 0x4c89 0x4bed 0x4baa 0x4b9b 0x4cdd 0x4c7c 0x4be6 0x4ba8 0x4b97 0x4cdc 0x4c75 0x4bde 0x4ba6 0x4b92 0x4cde 0x4c6e 0x4bd5 0x4ba3 0x4b8d 0x4cf2 0x4c69 0x4bcd 0x4ba1 0x4b89 0x4d02 0x4c66 0x4bcd 0x4b9d 0x4b85 0x4cfc 0x4c63 0x4bd1 0x4b94 0x4b83 0x4ceb 0x4c56 0x4bd2 0x4b8f 0x4b82 0x4cd9 0x4c43 0x4bcd 0x4b8f 0x4b80 0x4cbf 0x4c37 0x4bc7 0x4b8f 0x4b7d 0x4cac 0x4c30 0x4bc6 0x4b8d 0x4b7b 0x4cb0 0x4c2c 0x4bc5 0x4b89 0x4b7a 0x4cc1 0x4c39 0x4bc6 0x4b87 0x4b78 0x4cd5 0x4c53 0x4bd2 0x4b8c 0x4b76 0x4ced 0x4c5d 0x4bdd 0x4b92 0x4b74 0x4d04 0x4c60 0x4bd9 0x4b8e 0x4b70 0x4d0d 0x4c61 0x4bd0 0x4b82 0x4b6c 0x4d12 0x4c60 0x4bca 0x4b7e 0x4b6b 0x4d14 0x4c5c 0x4bc7 0x4b83 0x4b81 0x4d13 0x4c59 0x4bc6 0x4b8a 0x4b97 0x4d11 0x4c54 0x4bc9 0x4b95 0x4b98 0x4d0d 0x4c4f 0x4bcf 0x4ba2 0x4b98 0x4d02 0x4c4b 0x4bd3 0x4ba5 0x4b96 0x4cf6 0x4c48 0x4bd7 0x4ba2 0x4b8e 0x4ceb 0x4c45 0x4bd8 0x4b9e 0x4b86 0x4ce0 0x4c43 0x4bd6 0x4b99 0x4b83 0x4cd4 0x4c40 0x4bd3 0x4b94 0x4b81 0x4cc8 0x4c3b 0x4bcf 0x4b92 0x4b81 0x4cbe 0x4c36 0x4bcb 0x4b91 0x4b80 0x4cb9 0x4c31 0x4bc8 0x4b90 0x4b80 0x4cb6 0x4c2d 0x4bc6 0x4b8e 0x4b7e 0x4cb1 0x4c2a 0x4bc5 0x4b8e 0x4b7b 0x4c9f 0x4c29 0x4bc3 0x4b8d 0x4b7b 0x4c8e 0x4c27 0x4bbf 0x4b8c 0x4b7a 0x4c85 0x4c20 0x4bba 0x4b8a 0x4b78 0x4c34 0x4c05 0x4bb0 0x4b83 0x4b77 0x4c0a 0x4bed 0x4ba9 0x4b80 0x4b71 0x4bf7 0x4be9 0x4ba7 0x4b7d 0x4b6f 0x4b75 0x4bcb 0x4b99 0x4b79 0x4b70 0x4b71 0x4bcb 0x4b97 0x4b79 0x4b6c 0x4b6d 0x4bc8 0x4b94 0x4b75 0x4b62 0x4b75 0x4bc8 0x4b89 0x4b6f 0x4b72 0x4b74 0x4bb7 0x4b7c 0x4b77 0x4b7d 0x4b7b 0x4b8a 0x4b7a 0x4b76 0x4b72 0x4b81 0x4b85 0x4b77 0x4b7c 0x4b70 0x4b81 0x4b85 0x4b77 0x4b7c 0x4b70 0x4b81 0x4b85 0x4b77 0x4b7c 0x4b70>` | `00004c6400004be900004ba400004b8200004b6500004d0e00004c4a00004bc600004b8d00004b8400004d2700004c7c00004bdb00004ba600004b8400004d2c00004c8b00004be700004ba900004b9000004d2d00004c8f00004beb00004bad00004b9a00004d1600004c9100004bec00004bb400004b9d00004cf400004c9300004bec00004bb800004b9e00004ce800004c9400004bed00004bb600004b9e00004ce100004c9400004bee00004baf00004b9d00004cde00004c8900004bed00004baa00004b9b00004cdd00004c7c00004be600004ba800004b9700004cdc00004c7500004bde00004ba600004b9200004cde00004c6e00004bd500004ba300004b8d00004cf200004c6900004bcd00004ba100004b8900004d0200004c6600004bcd00004b9d00004b8500004cfc00004c6300004bd100004b9400004b8300004ceb00004c5600004bd200004b8f00004b8200004cd900004c4300004bcd00004b8f00004b8000004cbf00004c3700004bc700004b8f00004b7d00004cac00004c3000004bc600004b8d00004b7b00004cb000004c2c00004bc500004b8900004b7a00004cc100004c3900004bc600004b8700004b7800004cd500004c5300004bd200004b8c00004b7600004ced00004c5d00004bdd00004b9200004b7400004d0400004c6000004bd900004b8e00004b7000004d0d00004c6100004bd000004b8200004b6c00004d1200004c6000004bca00004b7e00004b6b00004d1400004c5c00004bc700004b8300004b8100004d1300004c5900004bc600004b8a00004b9700004d1100004c5400004bc900004b9500004b9800004d0d00004c4f00004bcf00004ba200004b9800004d0200004c4b00004bd300004ba500004b9600004cf600004c4800004bd700004ba200004b8e00004ceb00004c4500004bd800004b9e00004b8600004ce000004c4300004bd600004b9900004b8300004cd400004c4000004bd300004b9400004b8100004cc800004c3b00004bcf00004b9200004b8100004cbe00004c3600004bcb00004b9100004b8000004cb900004c3100004bc800004b9000004b8000004cb600004c2d00004bc600004b8e00004b7e00004cb100004c2a00004bc500004b8e00004b7b00004c9f00004c2900004bc300004b8d00004b7b00004c8e00004c2700004bbf00004b8c00004b7a00004c8500004c2000004bba00004b8a00004b7800004c3400004c0500004bb000004b8300004b7700004c0a00004bed00004ba900004b8000004b7100004bf700004be900004ba700004b7d00004b6f00004b7500004bcb00004b9900004b7900004b7000004b7100004bcb00004b9700004b7900004b6c00004b6d00004bc800004b9400004b7500004b6200004b7500004bc800004b8900004b6f00004b7200004b7400004bb700004b7c00004b7700004b7d00004b7b00004b8a00004b7a00004b7600004b7200004b8100004b8500004b7700004b7c00004b7000004b8100004b8500004b7700004b7c00004b7000004b8100004b8500004b7700004b7c00004b70` | — |

## `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-z4-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0x0 0xa 0x19 0x28 0x32>` | `000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x3e9a 0x3b5f 0x3a44 0x39f0 0x39af 0x3eb9 0x3bea 0x3a9a 0x39f0 0x39bd 0x3e89 0x3ba0 0x3a92 0x3a07 0x39d7 0x3dd9 0x3b52 0x3a5a 0x39ed 0x39c8 0x3d3b 0x3af7 0x3a2d 0x39d2 0x39b7 0x3cd6 0x3aa3 0x3a07 0x39bb 0x39a7 0x3c7f 0x3a65 0x39e6 0x39a7 0x3997 0x3c31 0x3a31 0x39cb 0x3999 0x3989 0x3bed 0x3a0d 0x39b3 0x398f 0x397e 0x3baf 0x39f2 0x399f 0x3984 0x3974 0x3b76 0x39dd 0x398e 0x3977 0x396c 0x3b43 0x39c9 0x3982 0x396b 0x3966 0x3b18 0x39b7 0x397d 0x3962 0x3960 0x3af2 0x39ac 0x3979 0x395b 0x395c 0x3ad2 0x39a5 0x3975 0x3958 0x3957 0x3ab7 0x39a0 0x396f 0x3958 0x3950 0x3aa0 0x399c 0x3969 0x3957 0x394a 0x3a8d 0x399a 0x3960 0x394e 0x3943 0x3a7e 0x3994 0x3958 0x3942 0x393d 0x3a6e 0x3986 0x3952 0x3941 0x393c 0x3a50 0x397c 0x394e 0x3942 0x393d 0x3a23 0x397c 0x3952 0x3946 0x393e 0x39fc 0x397c 0x3990 0x397e 0x3970 0x39d7 0x3982 0x39c6 0x39bb 0x39b2 0x39bc 0x39ae 0x39c6 0x39c0 0x39ba 0x39b9 0x39d0 0x39c3 0x39bf 0x39b7 0x39b9 0x39cb 0x39be 0x39bd 0x39b1 0x39b9 0x39c0 0x39b3 0x39ad 0x3990 0x39bc 0x39b5 0x39a5 0x3997 0x396a 0x39c0 0x39ab 0x3995 0x397e 0x395a 0x39c0 0x39a0 0x3983 0x3964 0x3950 0x39bd 0x3996 0x3975 0x3957 0x394a 0x39ba 0x398c 0x3969 0x3950 0x3945 0x39b7 0x3983 0x3962 0x394c 0x3943 0x39b3 0x397b 0x395f 0x394b 0x3943 0x39b0 0x3975 0x395d 0x394a 0x3942 0x39ac 0x3970 0x395c 0x394b 0x3943 0x39a7 0x396b 0x395a 0x394f 0x394a 0x399e 0x396b 0x395a 0x3953 0x3950 0x3993 0x396e 0x395f 0x395a 0x3956 0x398f 0x3970 0x3964 0x395f 0x395b 0x3992 0x396c 0x3961 0x395c 0x3958 0x3993 0x3966 0x395b 0x3953 0x3951 0x3983 0x3964 0x395b 0x3956 0x3954 0x3984 0x395b 0x3956 0x3955 0x3953 0x398b 0x3950 0x393f 0x3944 0x3945 0x39a0 0x394e 0x393b 0x393f 0x3940 0x3a2c 0x3968 0x393e 0x3936 0x3930 0x3a29 0x3961 0x3938 0x3926 0x3924 0x3a25 0x3961 0x393a 0x3926 0x3927 0x3a1b 0x3965 0x3956 0x3942 0x392e 0x3a2f 0x3981 0x396a 0x3941 0x392c 0x3a35 0x39bc 0x396f 0x3943 0x3937 0x3a41 0x39ca 0x3973 0x393e 0x3938 0x3a41 0x39ca 0x3973 0x393e 0x3938 0x3a41 0x39ca 0x3973 0x393e 0x3938>` | `00003e9a00003b5f00003a44000039f0000039af00003eb900003bea00003a9a000039f0000039bd00003e8900003ba000003a9200003a07000039d700003dd900003b5200003a5a000039ed000039c800003d3b00003af700003a2d000039d2000039b700003cd600003aa300003a07000039bb000039a700003c7f00003a65000039e6000039a70000399700003c3100003a31000039cb000039990000398900003bed00003a0d000039b30000398f0000397e00003baf000039f20000399f000039840000397400003b76000039dd0000398e000039770000396c00003b43000039c9000039820000396b0000396600003b18000039b70000397d000039620000396000003af2000039ac000039790000395b0000395c00003ad2000039a500003975000039580000395700003ab7000039a00000396f000039580000395000003aa00000399c00003969000039570000394a00003a8d0000399a000039600000394e0000394300003a7e0000399400003958000039420000393d00003a6e0000398600003952000039410000393c00003a500000397c0000394e000039420000393d00003a230000397c00003952000039460000393e000039fc0000397c000039900000397e00003970000039d700003982000039c6000039bb000039b2000039bc000039ae000039c6000039c0000039ba000039b9000039d0000039c3000039bf000039b7000039b9000039cb000039be000039bd000039b1000039b9000039c0000039b3000039ad00003990000039bc000039b5000039a5000039970000396a000039c0000039ab000039950000397e0000395a000039c0000039a0000039830000396400003950000039bd0000399600003975000039570000394a000039ba0000398c000039690000395000003945000039b700003983000039620000394c00003943000039b30000397b0000395f0000394b00003943000039b0000039750000395d0000394a00003942000039ac000039700000395c0000394b00003943000039a70000396b0000395a0000394f0000394a0000399e0000396b0000395a0000395300003950000039930000396e0000395f0000395a000039560000398f00003970000039640000395f0000395b000039920000396c000039610000395c0000395800003993000039660000395b000039530000395100003983000039640000395b0000395600003954000039840000395b0000395600003955000039530000398b000039500000393f0000394400003945000039a00000394e0000393b0000393f0000394000003a2c000039680000393e000039360000393000003a290000396100003938000039260000392400003a25000039610000393a000039260000392700003a1b0000396500003956000039420000392e00003a2f000039810000396a000039410000392c00003a35000039bc0000396f000039430000393700003a41000039ca000039730000393e0000393800003a41000039ca000039730000393e0000393800003a41000039ca000039730000393e00003938` | — |

## `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-z5-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0x0 0xa 0x19 0x28 0x32>` | `000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x302e 0x3310 0x38c9 0x3f36 0x3a87 0x3587 0x3873 0x3efa 0x44e6 0x4a93 0x3706 0x3d87 0x4215 0x4a79 0x4644 0x37b3 0x40a1 0x4477 0x4ad4 0x4b3e 0x37e8 0x4244 0x463e 0x4b89 0x4f85 0x37ea 0x43e3 0x4776 0x4f62 0x50db 0x37ec 0x46eb 0x48d9 0x5327 0x51b5 0x380b 0x4a91 0x4b43 0x522c 0x521f 0x389f 0x4c33 0x4e33 0x4ecf 0x5258 0x394a 0x4cae 0x50a8 0x4de1 0x52a5 0x39ca 0x4d34 0x5306 0x510d 0x5365 0x3a56 0x4e6e 0x5406 0x551b 0x540b 0x3b5b 0x507d 0x523a 0x5861 0x53ba 0x3da8 0x5379 0x4fdd 0x5b3a 0x52c6 0x3f48 0x5935 0x5049 0x5ad0 0x5298 0x3f01 0x5d1f 0x5357 0x54a7 0x549d 0x3e2a 0x596d 0x56e3 0x509c 0x57c8 0x3d4d 0x51fa 0x5a6e 0x56d8 0x5c37 0x3c36 0x502d 0x5ef6 0x604d 0x6199 0x3b6e 0x52b8 0x6550 0x628a 0x64a6 0x3cc2 0x57bd 0x6ead 0x62f9 0x66b0 0x4203 0x7c72 0x7e5f 0x63f6 0x677e 0x498a 0xbb33 0xa66f 0x6c14 0x6211 0x58c4 0xcb2d 0xc486 0x749a 0x57ec 0x6c1a 0xca70 0xb170 0x6c0d 0x4e09 0x7cde 0xc8f8 0x85e0 0x5261 0x42f6 0x8d5f 0xbe1c 0x6f72 0x48c7 0x3f42 0x9888 0xa925 0x63a0 0x485a 0x47c6 0x9f19 0x9a6f 0x5e8d 0x482e 0x5448 0xa361 0x8eab 0x6113 0x4f07 0x5f44 0xa23f 0x8880 0x6752 0x5f8c 0x69cd 0x975e 0x8800 0x70cf 0x6c49 0x6c5b 0x8ada 0x87c2 0x81df 0x76c9 0x6bb5 0x8100 0x8820 0x8f3b 0x7e46 0x6b36 0x77d0 0x8abe 0x9753 0x8318 0x7363 0x715a 0x8ca5 0x9c6d 0x863f 0x810f 0x6c06 0x8bd9 0x9b59 0x867d 0x837a 0x6910 0x89e9 0x954e 0x85a4 0x82bc 0x6cbb 0x879c 0x8f33 0x83f8 0x8139 0x75c1 0x8429 0x89e4 0x7998 0x7313 0x7899 0x8229 0x8497 0x6d7b 0x6146 0x6ea5 0x83d3 0x7fc5 0x6a6b 0x5cf1 0x69ac 0x85b7 0x7aa0 0x68ea 0x5b31 0x7594 0x7ea0 0x6f4a 0x60c6 0x55b2 0x620e 0x7536 0x6a39 0x5b63 0x540d 0x50c9 0x6d18 0x7289 0x5f50 0x526e 0x4b96 0x67da 0x6e20 0x5aec 0x505b 0x30ad 0x49f3 0x5766 0x5a55 0x5a0d 0x306a 0x4b2d 0x562c 0x67bf 0x61d0 0x3068 0x4a84 0x54b1 0x6233 0x5069 0x3165 0x4bd8 0x4523 0x4623 0x519d 0x3091 0x3ff7 0x3bca 0x44cd 0x543c 0x3032 0x3492 0x3983 0x41be 0x4414 0x2f9d 0x32df 0x37b8 0x43d1 0x3fcc 0x2f9d 0x32df 0x37b8 0x43d1 0x3fcc 0x2f9d 0x32df 0x37b8 0x43d1 0x3fcc>` | `0000302e00003310000038c900003f3600003a87000035870000387300003efa000044e600004a930000370600003d870000421500004a7900004644000037b3000040a10000447700004ad400004b3e000037e8000042440000463e00004b8900004f85000037ea000043e30000477600004f62000050db000037ec000046eb000048d900005327000051b50000380b00004a9100004b430000522c0000521f0000389f00004c3300004e3300004ecf000052580000394a00004cae000050a800004de1000052a5000039ca00004d34000053060000510d0000536500003a5600004e6e000054060000551b0000540b00003b5b0000507d0000523a00005861000053ba00003da80000537900004fdd00005b3a000052c600003f48000059350000504900005ad00000529800003f0100005d1f00005357000054a70000549d00003e2a0000596d000056e30000509c000057c800003d4d000051fa00005a6e000056d800005c3700003c360000502d00005ef60000604d0000619900003b6e000052b8000065500000628a000064a600003cc2000057bd00006ead000062f9000066b00000420300007c7200007e5f000063f60000677e0000498a0000bb330000a66f00006c1400006211000058c40000cb2d0000c4860000749a000057ec00006c1a0000ca700000b17000006c0d00004e0900007cde0000c8f8000085e000005261000042f600008d5f0000be1c00006f72000048c700003f42000098880000a925000063a00000485a000047c600009f1900009a6f00005e8d0000482e000054480000a36100008eab0000611300004f0700005f440000a23f000088800000675200005f8c000069cd0000975e00008800000070cf00006c4900006c5b00008ada000087c2000081df000076c900006bb5000081000000882000008f3b00007e4600006b36000077d000008abe0000975300008318000073630000715a00008ca500009c6d0000863f0000810f00006c0600008bd900009b590000867d0000837a00006910000089e90000954e000085a4000082bc00006cbb0000879c00008f33000083f800008139000075c100008429000089e4000079980000731300007899000082290000849700006d7b0000614600006ea5000083d300007fc500006a6b00005cf1000069ac000085b700007aa0000068ea00005b310000759400007ea000006f4a000060c6000055b20000620e0000753600006a3900005b630000540d000050c900006d180000728900005f500000526e00004b96000067da00006e2000005aec0000505b000030ad000049f30000576600005a5500005a0d0000306a00004b2d0000562c000067bf000061d00000306800004a84000054b100006233000050690000316500004bd800004523000046230000519d0000309100003ff700003bca000044cd0000543c000030320000349200003983000041be0000441400002f9d000032df000037b8000043d100003fcc00002f9d000032df000037b8000043d100003fcc00002f9d000032df000037b8000043d100003fcc` | — |

## `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-z6-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0x0 0xa 0x19 0x28 0x32>` | `000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x3e11 0x3b0f 0x39ad 0x3941 0x390e 0x3e52 0x3b5d 0x39df 0x3945 0x3920 0x3e3d 0x3b4f 0x39df 0x395a 0x392c 0x3dde 0x3b3a 0x39cc 0x3951 0x392b 0x3d81 0x3b0c 0x39ba 0x3948 0x392a 0x3d3a 0x3adc 0x39a8 0x3941 0x3926 0x3cfa 0x3abc 0x3999 0x393a 0x391f 0x3cc8 0x3aa2 0x398d 0x3933 0x3919 0x3ca0 0x3a8a 0x3982 0x392b 0x3913 0x3c7e 0x3a75 0x3978 0x3923 0x390e 0x3c5f 0x3a63 0x396d 0x391c 0x3908 0x3c44 0x3a54 0x3963 0x3916 0x3903 0x3c2f 0x3a48 0x395c 0x3911 0x38fe 0x3c1e 0x3a3e 0x3956 0x390c 0x38f9 0x3c0d 0x3a34 0x3953 0x3908 0x38f5 0x3bf9 0x3a2b 0x3952 0x3904 0x38f1 0x3be3 0x3a21 0x3951 0x3900 0x38ed 0x3bce 0x3a17 0x394a 0x38fb 0x38e9 0x3bba 0x3a0e 0x3943 0x38f6 0x38e5 0x3ba9 0x3a06 0x3940 0x38f5 0x38e3 0x3b9c 0x3a02 0x393f 0x38f4 0x38e3 0x3b91 0x3a07 0x3941 0x38f4 0x38e2 0x3b8d 0x3a15 0x3963 0x390f 0x38f6 0x3b8e 0x3a25 0x3980 0x392d 0x3912 0x3b90 0x3a3a 0x397f 0x392e 0x3914 0x3b92 0x3a47 0x397a 0x3929 0x3912 0x3b94 0x3a45 0x3975 0x3924 0x390f 0x3b97 0x3a40 0x3970 0x3920 0x390c 0x3b9a 0x3a3b 0x396b 0x391c 0x3908 0x3b9c 0x3a36 0x3966 0x3918 0x3904 0x3b9b 0x3a31 0x3962 0x3914 0x3900 0x3b95 0x3a2b 0x395f 0x3910 0x38fb 0x3b8e 0x3a27 0x395d 0x390c 0x38f5 0x3b8a 0x3a23 0x395b 0x3908 0x38f0 0x3b85 0x3a21 0x3959 0x3905 0x38ee 0x3b81 0x3a1e 0x3958 0x3902 0x38ed 0x3b7c 0x3a1b 0x3956 0x3902 0x38ed 0x3b78 0x3a18 0x3954 0x3903 0x38f0 0x3b76 0x3a18 0x3953 0x3904 0x38f2 0x3b74 0x3a1a 0x3955 0x3907 0x38f3 0x3b70 0x3a1c 0x3957 0x3909 0x38f4 0x3b68 0x3a1d 0x3956 0x3907 0x38f3 0x3b60 0x3a1d 0x3953 0x3904 0x38f0 0x3b5c 0x3a1c 0x3951 0x3903 0x38f0 0x3b37 0x3a0e 0x394c 0x3901 0x38f0 0x3b28 0x3a01 0x3940 0x38f8 0x38e7 0x3b26 0x39fe 0x393d 0x38f5 0x38e3 0x3b1e 0x39fb 0x3938 0x38ef 0x38dd 0x3b1a 0x39f8 0x3934 0x38e8 0x38d6 0x3b1d 0x39fa 0x3935 0x38e6 0x38d2 0x3b25 0x3a00 0x393d 0x38ef 0x38de 0x3b34 0x3a08 0x3941 0x38f5 0x38e4 0x3b46 0x3a15 0x3946 0x38f8 0x38e6 0x3b64 0x3a26 0x394d 0x38fb 0x38e8 0x3b64 0x3a26 0x394d 0x38fb 0x38e8 0x3b64 0x3a26 0x394d 0x38fb 0x38e8>` | `00003e1100003b0f000039ad000039410000390e00003e5200003b5d000039df000039450000392000003e3d00003b4f000039df0000395a0000392c00003dde00003b3a000039cc000039510000392b00003d8100003b0c000039ba000039480000392a00003d3a00003adc000039a8000039410000392600003cfa00003abc000039990000393a0000391f00003cc800003aa20000398d000039330000391900003ca000003a8a000039820000392b0000391300003c7e00003a7500003978000039230000390e00003c5f00003a630000396d0000391c0000390800003c4400003a5400003963000039160000390300003c2f00003a480000395c00003911000038fe00003c1e00003a3e000039560000390c000038f900003c0d00003a340000395300003908000038f500003bf900003a2b0000395200003904000038f100003be300003a210000395100003900000038ed00003bce00003a170000394a000038fb000038e900003bba00003a0e00003943000038f6000038e500003ba900003a0600003940000038f5000038e300003b9c00003a020000393f000038f4000038e300003b9100003a0700003941000038f4000038e200003b8d00003a15000039630000390f000038f600003b8e00003a25000039800000392d0000391200003b9000003a3a0000397f0000392e0000391400003b9200003a470000397a000039290000391200003b9400003a4500003975000039240000390f00003b9700003a4000003970000039200000390c00003b9a00003a3b0000396b0000391c0000390800003b9c00003a3600003966000039180000390400003b9b00003a3100003962000039140000390000003b9500003a2b0000395f00003910000038fb00003b8e00003a270000395d0000390c000038f500003b8a00003a230000395b00003908000038f000003b8500003a210000395900003905000038ee00003b8100003a1e0000395800003902000038ed00003b7c00003a1b0000395600003902000038ed00003b7800003a180000395400003903000038f000003b7600003a180000395300003904000038f200003b7400003a1a0000395500003907000038f300003b7000003a1c0000395700003909000038f400003b6800003a1d0000395600003907000038f300003b6000003a1d0000395300003904000038f000003b5c00003a1c0000395100003903000038f000003b3700003a0e0000394c00003901000038f000003b2800003a0100003940000038f8000038e700003b26000039fe0000393d000038f5000038e300003b1e000039fb00003938000038ef000038dd00003b1a000039f800003934000038e8000038d600003b1d000039fa00003935000038e6000038d200003b2500003a000000393d000038ef000038de00003b3400003a0800003941000038f5000038e400003b4600003a1500003946000038f8000038e600003b6400003a260000394d000038fb000038e800003b6400003a260000394d000038fb000038e800003b6400003a260000394d000038fb000038e8` | — |

## `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-y1-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0xfffffff6 0x0 0xa 0x19 0x28 0x32>` | `fffffff6000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x18b6 0x178d 0x1674 0x14e5 0x144e 0x1429 0x1925 0x1795 0x1667 0x14e3 0x144e 0x1429 0x196b 0x1798 0x1653 0x14e0 0x144e 0x142a 0x1991 0x1798 0x163d 0x14de 0x144d 0x142a 0x19a2 0x1795 0x162c 0x14db 0x144c 0x142a 0x19a5 0x1791 0x1624 0x14d9 0x144b 0x142a 0x1983 0x1788 0x1622 0x14d6 0x1449 0x1429 0x1958 0x177f 0x1621 0x14d3 0x1447 0x1428 0x1954 0x1780 0x161f 0x14d2 0x1447 0x1427 0x1957 0x178a 0x161d 0x14d1 0x1447 0x1427 0x195b 0x178e 0x161a 0x14d0 0x1448 0x1427 0x1963 0x1783 0x1616 0x14cd 0x1447 0x1426 0x196b 0x1777 0x1612 0x14cb 0x1445 0x1425 0x196e 0x1777 0x160f 0x14ca 0x1444 0x1425 0x1971 0x177a 0x160d 0x14c9 0x1444 0x1425 0x1970 0x177f 0x160b 0x14c9 0x1444 0x1425 0x1964 0x178f 0x1608 0x14ca 0x1445 0x1426 0x1959 0x179b 0x1607 0x14cc 0x1445 0x1427 0x195f 0x1796 0x1608 0x14cc 0x1445 0x1427 0x196b 0x178c 0x160a 0x14cc 0x1445 0x1427 0x196c 0x1789 0x160b 0x14cd 0x1445 0x1427 0x195f 0x178f 0x160b 0x14d0 0x1445 0x1427 0x1955 0x1794 0x160b 0x14d3 0x1446 0x1426 0x195a 0x1792 0x160e 0x14d6 0x1447 0x1427 0x1964 0x178e 0x1613 0x14d9 0x1449 0x142a 0x1966 0x178e 0x1617 0x14dc 0x144b 0x142a 0x1963 0x1795 0x161a 0x14e0 0x144b 0x142b 0x1960 0x179a 0x161e 0x14e3 0x144c 0x142b 0x195e 0x179b 0x1629 0x14e7 0x144f 0x142d 0x195d 0x179b 0x1631 0x14ea 0x1453 0x1430 0x1958 0x17a0 0x1632 0x14ee 0x1455 0x1432 0x1949 0x17ae 0x1632 0x14f3 0x1456 0x1433 0x1941 0x17b4 0x1633 0x14f7 0x1458 0x1435 0x1949 0x179e 0x163a 0x14fa 0x145b 0x1436 0x1953 0x1785 0x163f 0x14fe 0x145f 0x1438 0x1954 0x1786 0x163d 0x1501 0x1461 0x143a 0x1953 0x1792 0x1639 0x1504 0x1464 0x143c 0x1952 0x1796 0x1638 0x1507 0x1466 0x143d 0x1944 0x1793 0x163a 0x150e 0x1467 0x143e 0x1934 0x178f 0x163d 0x1513 0x1468 0x143f 0x193b 0x1799 0x164b 0x1513 0x1469 0x1440 0x194a 0x17ab 0x1656 0x1512 0x1469 0x1441 0x194c 0x179a 0x164e 0x1519 0x146b 0x1441 0x195a 0x178e 0x164d 0x151f 0x146c 0x1442 0x1965 0x17a3 0x1653 0x1524 0x1470 0x1446 0x1940 0x178d 0x1654 0x1523 0x1471 0x1448 0x193a 0x17a5 0x1656 0x1531 0x1474 0x1447 0x197f 0x179a 0x1651 0x152a 0x1473 0x1447 0x194a 0x17bb 0x166c 0x1532 0x1475 0x1449 0x1984 0x17bd 0x1667 0x152f 0x1475 0x1449 0x1958 0x1790 0x165b 0x153b 0x1475 0x144a 0x1985 0x17bc 0x165c 0x153c 0x1479 0x144e 0x19e0 0x17c8 0x1662 0x1551 0x1481 0x1453 0x19da 0x17ee 0x167c 0x1560 0x148c 0x145b 0x19da 0x17ee 0x167c 0x1560 0x148c 0x145b 0x19da 0x17ee 0x167c 0x1560 0x148c 0x145b>` | `000018b60000178d00001674000014e50000144e00001429000019250000179500001667000014e30000144e000014290000196b0000179800001653000014e00000144e0000142a00001991000017980000163d000014de0000144d0000142a000019a2000017950000162c000014db0000144c0000142a000019a50000179100001624000014d90000144b0000142a000019830000178800001622000014d60000144900001429000019580000177f00001621000014d3000014470000142800001954000017800000161f000014d20000144700001427000019570000178a0000161d000014d100001447000014270000195b0000178e0000161a000014d00000144800001427000019630000178300001616000014cd00001447000014260000196b0000177700001612000014cb00001445000014250000196e000017770000160f000014ca0000144400001425000019710000177a0000160d000014c90000144400001425000019700000177f0000160b000014c90000144400001425000019640000178f00001608000014ca0000144500001426000019590000179b00001607000014cc00001445000014270000195f0000179600001608000014cc00001445000014270000196b0000178c0000160a000014cc00001445000014270000196c000017890000160b000014cd00001445000014270000195f0000178f0000160b000014d0000014450000142700001955000017940000160b000014d300001446000014260000195a000017920000160e000014d60000144700001427000019640000178e00001613000014d9000014490000142a000019660000178e00001617000014dc0000144b0000142a00001963000017950000161a000014e00000144b0000142b000019600000179a0000161e000014e30000144c0000142b0000195e0000179b00001629000014e70000144f0000142d0000195d0000179b00001631000014ea000014530000143000001958000017a000001632000014ee000014550000143200001949000017ae00001632000014f3000014560000143300001941000017b400001633000014f70000145800001435000019490000179e0000163a000014fa0000145b0000143600001953000017850000163f000014fe0000145f0000143800001954000017860000163d00001501000014610000143a00001953000017920000163900001504000014640000143c00001952000017960000163800001507000014660000143d00001944000017930000163a0000150e000014670000143e000019340000178f0000163d00001513000014680000143f0000193b000017990000164b0000151300001469000014400000194a000017ab000016560000151200001469000014410000194c0000179a0000164e000015190000146b000014410000195a0000178e0000164d0000151f0000146c0000144200001965000017a300001653000015240000147000001446000019400000178d000016540000152300001471000014480000193a000017a5000016560000153100001474000014470000197f0000179a000016510000152a00001473000014470000194a000017bb0000166c00001532000014750000144900001984000017bd000016670000152f000014750000144900001958000017900000165b0000153b000014750000144a00001985000017bc0000165c0000153c000014790000144e000019e0000017c800001662000015510000148100001453000019da000017ee0000167c000015600000148c0000145b000019da000017ee0000167c000015600000148c0000145b000019da000017ee0000167c000015600000148c0000145b` | — |

## `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-y2-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0xfffffff6 0x0 0xa 0x19 0x28 0x32>` | `fffffff6000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x2767 0x2876 0x2aec 0x2ce9 0x2ccb 0x2ce2 0x2742 0x2883 0x2ad0 0x2cc1 0x2cb4 0x2cc5 0x2738 0x2894 0x2ab5 0x2c90 0x2c9e 0x2ca2 0x2744 0x28a7 0x2a9b 0x2c5e 0x2c89 0x2c7f 0x275e 0x28bd 0x2a85 0x2c36 0x2c77 0x2c63 0x2782 0x28d5 0x2a76 0x2c20 0x2c69 0x2c53 0x27b1 0x28f7 0x2a69 0x2c18 0x2c5e 0x2c4d 0x27f4 0x2914 0x2a61 0x2c12 0x2c56 0x2c48 0x2876 0x2910 0x2a66 0x2c05 0x2c64 0x2c35 0x2954 0x28fa 0x2a77 0x2bf2 0x2c92 0x2c0f 0x29ab 0x28f8 0x2a7e 0x2beb 0x2ca6 0x2c02 0x2957 0x29b0 0x2a7c 0x2bf7 0x2c8e 0x2c3a 0x28fd 0x2a72 0x2a7a 0x2c03 0x2c69 0x2c75 0x2920 0x2a7e 0x2a98 0x2bfe 0x2c41 0x2c5d 0x29a2 0x2a7c 0x2aeb 0x2bf0 0x2c14 0x2c14 0x2a14 0x2a7a 0x2b33 0x2bf0 0x2c0e 0x2bfd 0x2a7d 0x2a79 0x2b79 0x2c34 0x2c80 0x2c21 0x2abe 0x2a79 0x2ba0 0x2c89 0x2d19 0x2c62 0x2992 0x2a8a 0x2b96 0x2cc4 0x2da3 0x2cef 0x26f4 0x2ab8 0x2b86 0x2cf5 0x2e26 0x2db6 0x2611 0x2aea 0x2b89 0x2cf8 0x2e3d 0x2ddc 0x25f3 0x2b28 0x2bac 0x2cc2 0x2dfb 0x2d75 0x25e4 0x2b5c 0x2bcd 0x2c99 0x2da9 0x2d1a 0x25db 0x2b7c 0x2bdd 0x2ca3 0x2d58 0x2d02 0x25d5 0x2b93 0x2bea 0x2cbc 0x2d0f 0x2cf3 0x25d1 0x2b94 0x2c01 0x2cd6 0x2d0a 0x2cf9 0x25ce 0x2b87 0x2c23 0x2cf3 0x2d36 0x2d28 0x25cc 0x2b7e 0x2c37 0x2d13 0x2d65 0x2d63 0x25ca 0x2b7d 0x2c3f 0x2d3b 0x2d83 0x2d9a 0x25c8 0x2b7d 0x2c44 0x2d5e 0x2da0 0x2dda 0x25c7 0x2b77 0x2c46 0x2d67 0x2dc6 0x2e37 0x25c5 0x2b59 0x2c47 0x2d6b 0x2df5 0x2ebc 0x25c3 0x2b1c 0x2c47 0x2d6c 0x2e1d 0x2ef6 0x25c2 0x2921 0x2c43 0x2d64 0x2e3f 0x2ede 0x25c1 0x26c6 0x2c3c 0x2d56 0x2e55 0x2eaf 0x25c0 0x2631 0x2c2c 0x2d3f 0x2e4b 0x2e53 0x25bf 0x25ef 0x2c11 0x2d1c 0x2e1d 0x2db4 0x25bf 0x25d7 0x2bf5 0x2d08 0x2de9 0x2d7a 0x25be 0x25d0 0x2bd8 0x2d01 0x2da1 0x2d9c 0x25bd 0x25cc 0x2bba 0x2cfc 0x2d6d 0x2dbd 0x25bd 0x25c8 0x2b9d 0x2cf8 0x2d85 0x2d97 0x25bd 0x25c4 0x2b78 0x2cf4 0x2db5 0x2d50 0x25bc 0x25c1 0x2b34 0x2ce3 0x2da0 0x2d61 0x25bc 0x25be 0x2af7 0x2cc8 0x2d9a 0x2db6 0x25bb 0x25be 0x2987 0x2c89 0x2daa 0x2dbb 0x25bb 0x25bc 0x2a46 0x2c82 0x2d01 0x2cfd 0x25ba 0x25bb 0x2a1b 0x2c87 0x2d31 0x2c9f 0x25ba 0x25ba 0x29ea 0x2c7b 0x2cd7 0x2c68 0x25ba 0x25ba 0x29c0 0x2c67 0x2d0a 0x2cc8 0x25ba 0x25b9 0x29a1 0x2c65 0x2cf7 0x2c73 0x25b8 0x25b9 0x2958 0x2c3d 0x2ccf 0x2c3b 0x25b6 0x25b8 0x27af 0x2be7 0x2c6a 0x2c08 0x25b5 0x25b7 0x25d3 0x2b9c 0x2c54 0x2bbc 0x25b3 0x25b5 0x25c6 0x2b38 0x2be9 0x2b22 0x25b3 0x25b5 0x25c6 0x2b38 0x2be9 0x2b22 0x25b3 0x25b5 0x25c6 0x2b38 0x2be9 0x2b22>` | `000027670000287600002aec00002ce900002ccb00002ce2000027420000288300002ad000002cc100002cb400002cc5000027380000289400002ab500002c9000002c9e00002ca200002744000028a700002a9b00002c5e00002c8900002c7f0000275e000028bd00002a8500002c3600002c7700002c6300002782000028d500002a7600002c2000002c6900002c53000027b1000028f700002a6900002c1800002c5e00002c4d000027f40000291400002a6100002c1200002c5600002c48000028760000291000002a6600002c0500002c6400002c3500002954000028fa00002a7700002bf200002c9200002c0f000029ab000028f800002a7e00002beb00002ca600002c0200002957000029b000002a7c00002bf700002c8e00002c3a000028fd00002a7200002a7a00002c0300002c6900002c750000292000002a7e00002a9800002bfe00002c4100002c5d000029a200002a7c00002aeb00002bf000002c1400002c1400002a1400002a7a00002b3300002bf000002c0e00002bfd00002a7d00002a7900002b7900002c3400002c8000002c2100002abe00002a7900002ba000002c8900002d1900002c620000299200002a8a00002b9600002cc400002da300002cef000026f400002ab800002b8600002cf500002e2600002db60000261100002aea00002b8900002cf800002e3d00002ddc000025f300002b2800002bac00002cc200002dfb00002d75000025e400002b5c00002bcd00002c9900002da900002d1a000025db00002b7c00002bdd00002ca300002d5800002d02000025d500002b9300002bea00002cbc00002d0f00002cf3000025d100002b9400002c0100002cd600002d0a00002cf9000025ce00002b8700002c2300002cf300002d3600002d28000025cc00002b7e00002c3700002d1300002d6500002d63000025ca00002b7d00002c3f00002d3b00002d8300002d9a000025c800002b7d00002c4400002d5e00002da000002dda000025c700002b7700002c4600002d6700002dc600002e37000025c500002b5900002c4700002d6b00002df500002ebc000025c300002b1c00002c4700002d6c00002e1d00002ef6000025c20000292100002c4300002d6400002e3f00002ede000025c1000026c600002c3c00002d5600002e5500002eaf000025c00000263100002c2c00002d3f00002e4b00002e53000025bf000025ef00002c1100002d1c00002e1d00002db4000025bf000025d700002bf500002d0800002de900002d7a000025be000025d000002bd800002d0100002da100002d9c000025bd000025cc00002bba00002cfc00002d6d00002dbd000025bd000025c800002b9d00002cf800002d8500002d97000025bd000025c400002b7800002cf400002db500002d50000025bc000025c100002b3400002ce300002da000002d61000025bc000025be00002af700002cc800002d9a00002db6000025bb000025be0000298700002c8900002daa00002dbb000025bb000025bc00002a4600002c8200002d0100002cfd000025ba000025bb00002a1b00002c8700002d3100002c9f000025ba000025ba000029ea00002c7b00002cd700002c68000025ba000025ba000029c000002c6700002d0a00002cc8000025ba000025b9000029a100002c6500002cf700002c73000025b8000025b90000295800002c3d00002ccf00002c3b000025b6000025b8000027af00002be700002c6a00002c08000025b5000025b7000025d300002b9c00002c5400002bbc000025b3000025b5000025c600002b3800002be900002b22000025b3000025b5000025c600002b3800002be900002b22000025b3000025b5000025c600002b3800002be900002b22` | — |

## `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-y3-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0xfffffff6 0x0 0xa 0x19 0x28 0x32>` | `fffffff6000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x366c 0x34a0 0x3415 0x33e9 0x33dc 0x33d6 0x3653 0x34a3 0x3418 0x33e8 0x33db 0x33d6 0x3621 0x34a5 0x341c 0x33e7 0x33da 0x33d7 0x35e7 0x34a5 0x341f 0x33e7 0x33da 0x33d8 0x35b9 0x34a4 0x3422 0x33e7 0x33db 0x33d8 0x35a8 0x34a2 0x3424 0x33e7 0x33db 0x33d9 0x35aa 0x349d 0x3425 0x33e7 0x33de 0x33da 0x35ac 0x3499 0x3425 0x33e8 0x33e1 0x33db 0x359d 0x349d 0x3426 0x33ea 0x33e2 0x33db 0x3562 0x34ae 0x3426 0x33ee 0x33e3 0x33db 0x3525 0x34b5 0x3426 0x33f0 0x33e3 0x33dc 0x34e4 0x34a0 0x3425 0x33f1 0x33e3 0x33de 0x34b6 0x3486 0x3423 0x33f1 0x33e3 0x33e0 0x34b9 0x347b 0x3425 0x33f3 0x33e3 0x33e1 0x34c9 0x3473 0x3428 0x33f6 0x33e3 0x33e1 0x34cc 0x346e 0x3428 0x33f6 0x33e3 0x33e1 0x34a8 0x346b 0x3426 0x33f4 0x33e4 0x33df 0x347f 0x3467 0x3422 0x33f2 0x33e5 0x33de 0x346c 0x345e 0x341e 0x33f4 0x33e5 0x33e0 0x345f 0x3450 0x341a 0x33f7 0x33e6 0x33e3 0x345d 0x3447 0x3415 0x33f7 0x33e6 0x33e4 0x3465 0x3441 0x3411 0x33f1 0x33e3 0x33e0 0x346b 0x343b 0x340d 0x33ec 0x33e0 0x33dc 0x3463 0x3434 0x340c 0x33e9 0x33de 0x33d9 0x3454 0x342c 0x340a 0x33e7 0x33dd 0x33d7 0x344d 0x3424 0x3408 0x33e7 0x33dc 0x33d7 0x3449 0x341d 0x3404 0x33e7 0x33dc 0x33d9 0x3448 0x3417 0x3402 0x33e8 0x33dc 0x33da 0x3455 0x3413 0x3404 0x33e9 0x33dc 0x33d9 0x346e 0x3410 0x3405 0x33ea 0x33dc 0x33d8 0x3484 0x3411 0x3405 0x33ea 0x33dc 0x33d8 0x3499 0x3416 0x3403 0x33ec 0x33dc 0x33d8 0x34af 0x341a 0x3402 0x33ec 0x33dd 0x33d9 0x34c6 0x341b 0x3401 0x33ec 0x33de 0x33d9 0x34df 0x341d 0x3401 0x33eb 0x33de 0x33da 0x34fd 0x341f 0x3402 0x33eb 0x33de 0x33da 0x351f 0x3420 0x3405 0x33ea 0x33dd 0x33d9 0x3544 0x3424 0x3407 0x33e9 0x33dc 0x33d8 0x356f 0x3432 0x3408 0x33e8 0x33dc 0x33d7 0x359c 0x344a 0x3409 0x33e7 0x33db 0x33d7 0x35c1 0x3468 0x340a 0x33e8 0x33dc 0x33d8 0x35e4 0x3490 0x340b 0x33e9 0x33dc 0x33d9 0x3616 0x34c4 0x3409 0x33ea 0x33dc 0x33da 0x364d 0x3503 0x340a 0x33e9 0x33dc 0x33d9 0x3637 0x34ff 0x33fb 0x33e4 0x33d9 0x33d7 0x3674 0x3558 0x340e 0x33e7 0x33db 0x33d9 0x36b7 0x359f 0x3410 0x33eb 0x33df 0x33da 0x36ff 0x35e5 0x3418 0x33ed 0x33df 0x33dd 0x3744 0x362b 0x3420 0x33f1 0x33e1 0x33e2 0x379f 0x366b 0x342a 0x33f4 0x33e6 0x33e3 0x385b 0x36aa 0x3430 0x33f3 0x33e2 0x33df 0x3996 0x36f8 0x342f 0x33f1 0x33e1 0x33dc 0x3bee 0x37c2 0x344a 0x33f7 0x33e4 0x33de 0x4022 0x3968 0x34d4 0x33fe 0x33e5 0x33e3 0x4022 0x3968 0x34d4 0x33fe 0x33e5 0x33e3 0x4022 0x3968 0x34d4 0x33fe 0x33e5 0x33e3>` | `0000366c000034a000003415000033e9000033dc000033d600003653000034a300003418000033e8000033db000033d600003621000034a50000341c000033e7000033da000033d7000035e7000034a50000341f000033e7000033da000033d8000035b9000034a400003422000033e7000033db000033d8000035a8000034a200003424000033e7000033db000033d9000035aa0000349d00003425000033e7000033de000033da000035ac0000349900003425000033e8000033e1000033db0000359d0000349d00003426000033ea000033e2000033db00003562000034ae00003426000033ee000033e3000033db00003525000034b500003426000033f0000033e3000033dc000034e4000034a000003425000033f1000033e3000033de000034b60000348600003423000033f1000033e3000033e0000034b90000347b00003425000033f3000033e3000033e1000034c90000347300003428000033f6000033e3000033e1000034cc0000346e00003428000033f6000033e3000033e1000034a80000346b00003426000033f4000033e4000033df0000347f0000346700003422000033f2000033e5000033de0000346c0000345e0000341e000033f4000033e5000033e00000345f000034500000341a000033f7000033e6000033e30000345d0000344700003415000033f7000033e6000033e4000034650000344100003411000033f1000033e3000033e00000346b0000343b0000340d000033ec000033e0000033dc00003463000034340000340c000033e9000033de000033d9000034540000342c0000340a000033e7000033dd000033d70000344d0000342400003408000033e7000033dc000033d7000034490000341d00003404000033e7000033dc000033d9000034480000341700003402000033e8000033dc000033da000034550000341300003404000033e9000033dc000033d90000346e0000341000003405000033ea000033dc000033d8000034840000341100003405000033ea000033dc000033d8000034990000341600003403000033ec000033dc000033d8000034af0000341a00003402000033ec000033dd000033d9000034c60000341b00003401000033ec000033de000033d9000034df0000341d00003401000033eb000033de000033da000034fd0000341f00003402000033eb000033de000033da0000351f0000342000003405000033ea000033dd000033d9000035440000342400003407000033e9000033dc000033d80000356f0000343200003408000033e8000033dc000033d70000359c0000344a00003409000033e7000033db000033d7000035c1000034680000340a000033e8000033dc000033d8000035e4000034900000340b000033e9000033dc000033d900003616000034c400003409000033ea000033dc000033da0000364d000035030000340a000033e9000033dc000033d900003637000034ff000033fb000033e4000033d9000033d700003674000035580000340e000033e7000033db000033d9000036b70000359f00003410000033eb000033df000033da000036ff000035e500003418000033ed000033df000033dd000037440000362b00003420000033f1000033e1000033e20000379f0000366b0000342a000033f4000033e6000033e30000385b000036aa00003430000033f3000033e2000033df00003996000036f80000342f000033f1000033e1000033dc00003bee000037c20000344a000033f7000033e4000033de0000402200003968000034d4000033fe000033e5000033e30000402200003968000034d4000033fe000033e5000033e30000402200003968000034d4000033fe000033e5000033e3` | — |

## `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-y4-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0xfffffff6 0x0 0xa 0x19 0x28 0x32>` | `fffffff6000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x426f 0x4180 0x40c9 0x405e 0x4035 0x403a 0x42fa 0x418b 0x40ca 0x405f 0x403b 0x403a 0x434e 0x419e 0x40ca 0x4060 0x403f 0x4039 0x4378 0x41b4 0x40ca 0x4061 0x4042 0x4039 0x4387 0x41c5 0x40ca 0x4063 0x4043 0x4039 0x4388 0x41cb 0x40ca 0x4065 0x4044 0x4039 0x434a 0x41cb 0x40c9 0x4068 0x4042 0x403a 0x42fd 0x41c9 0x40c7 0x406b 0x4040 0x403c 0x42f7 0x41c3 0x40c9 0x406b 0x4040 0x403e 0x4304 0x41b2 0x40d0 0x406b 0x4044 0x4042 0x4320 0x41ad 0x40d9 0x406c 0x4048 0x4044 0x43c8 0x41e9 0x40e1 0x4071 0x404e 0x4045 0x4472 0x4239 0x40ee 0x407a 0x4054 0x4046 0x4414 0x4269 0x4111 0x4084 0x405c 0x4049 0x42e7 0x4290 0x4147 0x4090 0x4064 0x4050 0x4243 0x428d 0x4155 0x409e 0x406c 0x4058 0x4206 0x41e4 0x414a 0x40b0 0x4074 0x4060 0x41e8 0x414d 0x4138 0x40c2 0x407d 0x406a 0x41f4 0x414b 0x4110 0x40d4 0x4090 0x4077 0x4211 0x414f 0x40d7 0x40e6 0x40a7 0x4084 0x4214 0x414e 0x40b6 0x40e1 0x40a9 0x4085 0x41e4 0x413a 0x40a0 0x409f 0x4084 0x406f 0x41ae 0x4122 0x4093 0x4067 0x405f 0x4058 0x418a 0x4115 0x408c 0x405b 0x404e 0x404a 0x416e 0x4108 0x4088 0x4055 0x4042 0x403f 0x416a 0x40f1 0x4088 0x4054 0x4040 0x403e 0x416f 0x40c5 0x4089 0x4055 0x4042 0x403e 0x4173 0x40ad 0x408a 0x4055 0x4045 0x403f 0x416d 0x40b1 0x408a 0x4058 0x404a 0x4044 0x4165 0x40b5 0x4089 0x405d 0x4052 0x404c 0x4162 0x40b6 0x4084 0x4063 0x4059 0x4054 0x4161 0x40b7 0x4079 0x406a 0x4062 0x405c 0x4160 0x40b8 0x4075 0x406f 0x406a 0x4063 0x4165 0x40ce 0x4078 0x4071 0x4071 0x406c 0x416c 0x40ef 0x407d 0x4073 0x4076 0x4072 0x416c 0x4105 0x4083 0x4071 0x4070 0x406b 0x4169 0x4116 0x408a 0x4068 0x405c 0x4054 0x4166 0x4120 0x4092 0x4061 0x404e 0x4046 0x4164 0x4124 0x409b 0x405a 0x4046 0x4041 0x4163 0x4127 0x40a0 0x4055 0x4042 0x403e 0x4164 0x4124 0x40a2 0x4058 0x4045 0x4041 0x4168 0x411c 0x40a3 0x405d 0x404b 0x4046 0x4175 0x4119 0x40a2 0x405f 0x404a 0x4045 0x417c 0x4115 0x409e 0x405f 0x4047 0x4041 0x4165 0x4105 0x40a3 0x4055 0x403a 0x4033 0x416e 0x410f 0x4098 0x4058 0x403e 0x4038 0x417d 0x411c 0x40a6 0x405f 0x4043 0x4040 0x418d 0x4133 0x40ba 0x4069 0x404e 0x4049 0x419f 0x4157 0x40d9 0x4079 0x4059 0x4058 0x41af 0x417e 0x4100 0x408a 0x406b 0x406b 0x41d7 0x4197 0x4106 0x407f 0x405c 0x404b 0x4222 0x4176 0x411f 0x4071 0x4045 0x403e 0x42d2 0x418d 0x4153 0x407b 0x4042 0x403d 0x4485 0x4233 0x4148 0x4091 0x4049 0x4040 0x4485 0x4233 0x4148 0x4091 0x4049 0x4040 0x4485 0x4233 0x4148 0x4091 0x4049 0x4040>` | `0000426f00004180000040c90000405e000040350000403a000042fa0000418b000040ca0000405f0000403b0000403a0000434e0000419e000040ca000040600000403f0000403900004378000041b4000040ca00004061000040420000403900004387000041c5000040ca00004063000040430000403900004388000041cb000040ca0000406500004044000040390000434a000041cb000040c900004068000040420000403a000042fd000041c9000040c70000406b000040400000403c000042f7000041c3000040c90000406b000040400000403e00004304000041b2000040d00000406b000040440000404200004320000041ad000040d90000406c0000404800004044000043c8000041e9000040e1000040710000404e000040450000447200004239000040ee0000407a0000405400004046000044140000426900004111000040840000405c00004049000042e70000429000004147000040900000406400004050000042430000428d000041550000409e0000406c0000405800004206000041e40000414a000040b00000407400004060000041e80000414d00004138000040c20000407d0000406a000041f40000414b00004110000040d40000409000004077000042110000414f000040d7000040e6000040a700004084000042140000414e000040b6000040e1000040a900004085000041e40000413a000040a00000409f000040840000406f000041ae0000412200004093000040670000405f000040580000418a000041150000408c0000405b0000404e0000404a0000416e000041080000408800004055000040420000403f0000416a000040f10000408800004054000040400000403e0000416f000040c50000408900004055000040420000403e00004173000040ad0000408a00004055000040450000403f0000416d000040b10000408a000040580000404a0000404400004165000040b5000040890000405d000040520000404c00004162000040b60000408400004063000040590000405400004161000040b7000040790000406a000040620000405c00004160000040b8000040750000406f0000406a0000406300004165000040ce0000407800004071000040710000406c0000416c000040ef0000407d0000407300004076000040720000416c000041050000408300004071000040700000406b00004169000041160000408a000040680000405c00004054000041660000412000004092000040610000404e0000404600004164000041240000409b0000405a00004046000040410000416300004127000040a000004055000040420000403e0000416400004124000040a2000040580000404500004041000041680000411c000040a30000405d0000404b000040460000417500004119000040a20000405f0000404a000040450000417c000041150000409e0000405f00004047000040410000416500004105000040a3000040550000403a000040330000416e0000410f00004098000040580000403e000040380000417d0000411c000040a60000405f00004043000040400000418d00004133000040ba000040690000404e000040490000419f00004157000040d9000040790000405900004058000041af0000417e000041000000408a0000406b0000406b000041d700004197000041060000407f0000405c0000404b00004222000041760000411f00004071000040450000403e000042d20000418d000041530000407b000040420000403d000044850000423300004148000040910000404900004040000044850000423300004148000040910000404900004040000044850000423300004148000040910000404900004040` | — |

## `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-y5-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0xfffffff6 0x0 0xa 0x19 0x28 0x32>` | `fffffff6000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x34e2 0x365f 0x3bce 0x43b0 0x4d6f 0x472e 0x3268 0x376a 0x3db5 0x41bf 0x46f1 0x4765 0x3150 0x392e 0x40bb 0x3fcc 0x430d 0x477e 0x3159 0x3b21 0x43f4 0x3dfa 0x4118 0x477d 0x3242 0x3cb6 0x4672 0x3c71 0x4068 0x4766 0x33db 0x3d64 0x474b 0x3b54 0x4065 0x473e 0x3b2b 0x3d7a 0x4725 0x3a6f 0x45f4 0x468b 0x435a 0x3d8d 0x46ce 0x39db 0x4ceb 0x4555 0x41f3 0x4058 0x45f3 0x3acc 0x4d0a 0x43a6 0x3a0b 0x4948 0x4401 0x3e21 0x4a62 0x4144 0x3688 0x4cd3 0x4210 0x3f8e 0x4771 0x4080 0x3849 0x432b 0x3fe2 0x3e67 0x445c 0x4444 0x3be8 0x38f3 0x3e71 0x3cd7 0x4130 0x483e 0x45a2 0x3e53 0x3ea3 0x3be2 0x3e07 0x4741 0x5778 0x4e4e 0x3f90 0x3b1c 0x3af6 0x435b 0x5ca2 0x5451 0x4266 0x3aea 0x3a1b 0x3fbb 0x4ed1 0x54b4 0x4fc8 0x3b2d 0x3a73 0x3c02 0x4011 0x54dd 0x5a77 0x3bbe 0x3b17 0x39b2 0x3b43 0x51bb 0x5bda 0x42d8 0x3c41 0x3aee 0x3848 0x4b22 0x5c94 0x50bb 0x3e8a 0x3eb2 0x37da 0x499c 0x5bc3 0x546c 0x432a 0x43c1 0x3963 0x4c09 0x56e1 0x53bf 0x5045 0x4cc2 0x3a95 0x4edd 0x53ec 0x528f 0x5930 0x526c 0x3846 0x5128 0x5409 0x4eb7 0x5727 0x4e6b 0x33c8 0x5311 0x5430 0x497e 0x52eb 0x4784 0x31bc 0x51f1 0x5286 0x48cf 0x502c 0x4713 0x30b5 0x497e 0x4c53 0x4af5 0x4e54 0x4c54 0x304d 0x4214 0x49ae 0x4d9d 0x4c99 0x4f8d 0x30f1 0x3e4e 0x5121 0x5024 0x4a64 0x4ae3 0x3225 0x3bd8 0x593e 0x5305 0x4899 0x4455 0x3318 0x3c89 0x5963 0x569c 0x489c 0x437f 0x3403 0x4062 0x57ec 0x5b1f 0x49d8 0x4409 0x3462 0x4239 0x560c 0x5e5d 0x4bbc 0x44f4 0x341e 0x3dda 0x52d1 0x6078 0x50b4 0x4847 0x33c9 0x3871 0x508a 0x61bf 0x55a6 0x4c46 0x3410 0x374d 0x5310 0x60d8 0x566d 0x4e26 0x3522 0x36d9 0x5842 0x5d0c 0x56a9 0x4f6a 0x35b6 0x36c2 0x596e 0x58a8 0x56a2 0x4fa9 0x35d7 0x3745 0x5839 0x526b 0x54da 0x4d75 0x35e7 0x37fb 0x56b1 0x4dd6 0x5228 0x4b44 0x3566 0x388f 0x558a 0x4e3f 0x4f80 0x4be1 0x341d 0x38fd 0x53c8 0x4f60 0x4cff 0x4d51 0x3343 0x37fc 0x4ba7 0x4e69 0x4c05 0x4dae 0x3352 0x3778 0x4b4b 0x4ba0 0x4b58 0x4c9a 0x3485 0x36d5 0x395d 0x436b 0x486f 0x4f47 0x338c 0x358c 0x4935 0x44da 0x46a8 0x480e 0x33ea 0x3678 0x4617 0x4ada 0x4b5b 0x426b 0x35fd 0x36c0 0x482b 0x4864 0x43bf 0x4756 0x36bd 0x37b7 0x4957 0x4770 0x448d 0x4f08 0x388a 0x38a6 0x4bb4 0x48f0 0x4a2a 0x4a68 0x3716 0x38ed 0x49c2 0x4883 0x4434 0x492d 0x325c 0x382d 0x4058 0x4766 0x4998 0x4451 0x2c97 0x3547 0x35e7 0x4d94 0x551a 0x47cb 0x28e1 0x2e6b 0x37fa 0x51fd 0x5276 0x5cc3 0x28e1 0x2e6b 0x37fa 0x51fd 0x5276 0x5cc3 0x28e1 0x2e6b 0x37fa 0x51fd 0x5276 0x5cc3>` | `000034e20000365f00003bce000043b000004d6f0000472e000032680000376a00003db5000041bf000046f100004765000031500000392e000040bb00003fcc0000430d0000477e0000315900003b21000043f400003dfa000041180000477d0000324200003cb60000467200003c710000406800004766000033db00003d640000474b00003b54000040650000473e00003b2b00003d7a0000472500003a6f000045f40000468b0000435a00003d8d000046ce000039db00004ceb00004555000041f300004058000045f300003acc00004d0a000043a600003a0b000049480000440100003e2100004a62000041440000368800004cd30000421000003f8e0000477100004080000038490000432b00003fe200003e670000445c0000444400003be8000038f300003e7100003cd7000041300000483e000045a200003e5300003ea300003be200003e07000047410000577800004e4e00003f9000003b1c00003af60000435b00005ca2000054510000426600003aea00003a1b00003fbb00004ed1000054b400004fc800003b2d00003a7300003c0200004011000054dd00005a7700003bbe00003b17000039b200003b43000051bb00005bda000042d800003c4100003aee0000384800004b2200005c94000050bb00003e8a00003eb2000037da0000499c00005bc30000546c0000432a000043c10000396300004c09000056e1000053bf0000504500004cc200003a9500004edd000053ec0000528f000059300000526c00003846000051280000540900004eb70000572700004e6b000033c800005311000054300000497e000052eb00004784000031bc000051f100005286000048cf0000502c00004713000030b50000497e00004c5300004af500004e5400004c540000304d00004214000049ae00004d9d00004c9900004f8d000030f100003e4e000051210000502400004a6400004ae30000322500003bd80000593e0000530500004899000044550000331800003c89000059630000569c0000489c0000437f0000340300004062000057ec00005b1f000049d80000440900003462000042390000560c00005e5d00004bbc000044f40000341e00003dda000052d100006078000050b400004847000033c9000038710000508a000061bf000055a600004c46000034100000374d00005310000060d80000566d00004e2600003522000036d90000584200005d0c000056a900004f6a000035b6000036c20000596e000058a8000056a200004fa9000035d700003745000058390000526b000054da00004d75000035e7000037fb000056b100004dd60000522800004b44000035660000388f0000558a00004e3f00004f8000004be10000341d000038fd000053c800004f6000004cff00004d5100003343000037fc00004ba700004e6900004c0500004dae000033520000377800004b4b00004ba000004b5800004c9a00003485000036d50000395d0000436b0000486f00004f470000338c0000358c00004935000044da000046a80000480e000033ea000036780000461700004ada00004b5b0000426b000035fd000036c00000482b00004864000043bf00004756000036bd000037b700004957000047700000448d00004f080000388a000038a600004bb4000048f000004a2a00004a6800003716000038ed000049c200004883000044340000492d0000325c0000382d0000405800004766000049980000445100002c9700003547000035e700004d940000551a000047cb000028e100002e6b000037fa000051fd0000527600005cc3000028e100002e6b000037fa000051fd0000527600005cc3000028e100002e6b000037fa000051fd0000527600005cc3` | — |

## `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-y6-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0xfffffff6 0x0 0xa 0x19 0x28 0x32>` | `fffffff6000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x1897 0x158e 0x1453 0x13b8 0x1393 0x138c 0x186c 0x1590 0x1452 0x13b8 0x1393 0x138c 0x1843 0x1590 0x1451 0x13b8 0x1393 0x138c 0x181c 0x158e 0x144f 0x13b8 0x1394 0x138c 0x17fa 0x158a 0x144d 0x13b8 0x1394 0x138d 0x17dc 0x1585 0x144b 0x13b8 0x1395 0x138d 0x17c4 0x157d 0x1448 0x13b8 0x1396 0x138e 0x17ad 0x1576 0x1445 0x13b9 0x1398 0x138f 0x178f 0x1575 0x1445 0x13bb 0x1399 0x1390 0x176b 0x1576 0x1445 0x13bd 0x139a 0x1391 0x175e 0x1576 0x1445 0x13bf 0x139c 0x1392 0x1762 0x1576 0x1445 0x13c1 0x139d 0x1394 0x1767 0x1576 0x1446 0x13c3 0x139f 0x1396 0x1753 0x1579 0x144d 0x13c7 0x13a1 0x1398 0x1717 0x1580 0x145d 0x13cc 0x13a4 0x139a 0x16e8 0x1580 0x1461 0x13d1 0x13a6 0x139b 0x16c6 0x1554 0x145d 0x13d5 0x13a9 0x139d 0x16b0 0x152a 0x1455 0x13d8 0x13ac 0x139f 0x16aa 0x1522 0x1447 0x13de 0x13b2 0x13a4 0x16a6 0x151f 0x1434 0x13e5 0x13b9 0x13aa 0x16a2 0x151a 0x1428 0x13e4 0x13b9 0x13aa 0x169d 0x1513 0x141e 0x13cd 0x13ac 0x13a1 0x1698 0x150e 0x1418 0x13b9 0x139f 0x1397 0x1693 0x150d 0x1416 0x13b4 0x1399 0x1391 0x1690 0x150d 0x1415 0x13b2 0x1394 0x138d 0x1691 0x150a 0x1415 0x13b1 0x1394 0x138c 0x169f 0x1505 0x1415 0x13b2 0x1394 0x138d 0x16b0 0x1502 0x1415 0x13b4 0x1395 0x138f 0x16c3 0x150a 0x1418 0x13b6 0x1397 0x1390 0x16d8 0x1519 0x141c 0x13b8 0x1399 0x1392 0x16ec 0x1528 0x141c 0x13bb 0x139c 0x1394 0x16ff 0x153a 0x141b 0x13be 0x139f 0x1396 0x1714 0x154e 0x141b 0x13c1 0x13a1 0x1399 0x172e 0x1562 0x141e 0x13c2 0x13a4 0x139c 0x174a 0x1578 0x1423 0x13c3 0x13a7 0x139e 0x1765 0x1593 0x142a 0x13c3 0x13a5 0x139c 0x1782 0x15b3 0x1433 0x13c0 0x139e 0x1395 0x17a0 0x15d6 0x143d 0x13be 0x139a 0x1391 0x17c4 0x15fd 0x1446 0x13bd 0x1398 0x138f 0x17e7 0x1626 0x1451 0x13bb 0x1396 0x138e 0x1805 0x1654 0x145c 0x13bd 0x1398 0x1390 0x1822 0x1687 0x1468 0x13c0 0x139a 0x1392 0x184d 0x16c1 0x1475 0x13c3 0x139a 0x1392 0x187d 0x16ff 0x1487 0x13c3 0x1399 0x1391 0x1870 0x16fc 0x147c 0x13be 0x1394 0x138c 0x18a1 0x174d 0x14a2 0x13c2 0x1397 0x138f 0x18d9 0x178e 0x14b8 0x13c8 0x139b 0x1392 0x1915 0x17ca 0x14d6 0x13ce 0x139e 0x1397 0x1950 0x180d 0x14fb 0x13d6 0x13a3 0x139f 0x199d 0x184b 0x1525 0x13de 0x13ac 0x13a5 0x1a53 0x1885 0x1542 0x13db 0x13a5 0x1399 0x1b8c 0x18be 0x156e 0x13d9 0x139d 0x1394 0x1dd6 0x197d 0x15ce 0x13e6 0x13a0 0x1395 0x21c7 0x1b3d 0x166d 0x13f7 0x13a4 0x139b 0x21c7 0x1b3d 0x166d 0x13f7 0x13a4 0x139b 0x21c7 0x1b3d 0x166d 0x13f7 0x13a4 0x139b>` | `000018970000158e00001453000013b8000013930000138c0000186c0000159000001452000013b8000013930000138c000018430000159000001451000013b8000013930000138c0000181c0000158e0000144f000013b8000013940000138c000017fa0000158a0000144d000013b8000013940000138d000017dc000015850000144b000013b8000013950000138d000017c40000157d00001448000013b8000013960000138e000017ad0000157600001445000013b9000013980000138f0000178f0000157500001445000013bb00001399000013900000176b0000157600001445000013bd0000139a000013910000175e0000157600001445000013bf0000139c00001392000017620000157600001445000013c10000139d00001394000017670000157600001446000013c30000139f0000139600001753000015790000144d000013c7000013a10000139800001717000015800000145d000013cc000013a40000139a000016e80000158000001461000013d1000013a60000139b000016c6000015540000145d000013d5000013a90000139d000016b00000152a00001455000013d8000013ac0000139f000016aa0000152200001447000013de000013b2000013a4000016a60000151f00001434000013e5000013b9000013aa000016a20000151a00001428000013e4000013b9000013aa0000169d000015130000141e000013cd000013ac000013a1000016980000150e00001418000013b90000139f00001397000016930000150d00001416000013b40000139900001391000016900000150d00001415000013b2000013940000138d000016910000150a00001415000013b1000013940000138c0000169f0000150500001415000013b2000013940000138d000016b00000150200001415000013b4000013950000138f000016c30000150a00001418000013b60000139700001390000016d8000015190000141c000013b80000139900001392000016ec000015280000141c000013bb0000139c00001394000016ff0000153a0000141b000013be0000139f00001396000017140000154e0000141b000013c1000013a1000013990000172e000015620000141e000013c2000013a40000139c0000174a0000157800001423000013c3000013a70000139e00001765000015930000142a000013c3000013a50000139c00001782000015b300001433000013c00000139e00001395000017a0000015d60000143d000013be0000139a00001391000017c4000015fd00001446000013bd000013980000138f000017e70000162600001451000013bb000013960000138e00001805000016540000145c000013bd0000139800001390000018220000168700001468000013c00000139a000013920000184d000016c100001475000013c30000139a000013920000187d000016ff00001487000013c3000013990000139100001870000016fc0000147c000013be000013940000138c000018a10000174d000014a2000013c2000013970000138f000018d90000178e000014b8000013c80000139b0000139200001915000017ca000014d6000013ce0000139e00001397000019500000180d000014fb000013d6000013a30000139f0000199d0000184b00001525000013de000013ac000013a500001a530000188500001542000013db000013a50000139900001b8c000018be0000156e000013d90000139d0000139400001dd60000197d000015ce000013e6000013a000001395000021c700001b3d0000166d000013f7000013a40000139b000021c700001b3d0000166d000013f7000013a40000139b000021c700001b3d0000166d000013f7000013a40000139b` | — |

## `/qcom,battery-data/qcom,sunwoda_4850mah`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,max-voltage-uv | `<0x432380>` | `00432380` | — |
| qcom,fg-cc-cv-threshold-uv | `<0x42fc70>` | `0042fc70` | — |
| qcom,fastchg-current-ma | `<0x7d0>` | `000007d0` | — |
| qcom,batt-id-kohm | `<0x15>` | `00000015` | — |
| qcom,battery-beta | `<0xd34>` | `00000d34` | — |
| qcom,battery-therm-kohm | `<0xa>` | `0000000a` | — |
| qcom,battery-type | `"LWN_Sunwoda_4850mAH_FG_averaged_MasterSlave_Jan3th2019"` | `4c574e5f53756e776f64615f343835306d41485f46475f61766572616765645f4d6173746572536c6176655f4a616e3374683230313900` | — |
| qcom,qg-batt-profile-ver | `<0x64>` | `00000064` | — |
| qcom,jeita-fcc-ranges | `<0x0 0x96 0xee098 0x97 0x1c2 0x1e8480 0x1c3 0x1f4 0x1e8480>` | `0000000000000096000ee09800000097000001c2001e8480000001c3000001f4001e8480` | — |
| qcom,jeita-fv-ranges | `<0x0 0x96 0x432380 0x97 0x1c2 0x432380 0x1c3 0x1f4 0x3f52f0>` | `00000000000000960043238000000097000001c200432380000001c3000001f4003f52f0` | — |
| qcom,jeita-soft-thresholds | `<0x2554 0xfdc>` | `0000255400000fdc` | — |
| qcom,jeita-hard-thresholds | `<0x36b9 0xdbf>` | `000036b900000dbf` | — |

## `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,fcc1-temp-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0x0 0xa 0x19 0x28 0x32>` | `000000000000000a000000190000002800000032` | — |
| qcom,lut-data | `<0x129d 0x1313 0x1376 0x139f 0x13ae>` | `0000129d00001313000013760000139f000013ae` | — |

## `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,fcc2-temp-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0xfffffff6 0x0 0xa 0x19 0x28 0x32>` | `fffffff6000000000000000a000000190000002800000032` | — |
| qcom,lut-data | `<0x1351 0x1369 0x137c 0x1369 0x1378 0x1377>` | `00001351000013690000137c000013690000137800001377` | — |

## `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-v1-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0x0 0xa 0x19 0x28 0x32>` | `000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0xaa27 0xaae4 0xab33 0xab4d 0xab5b 0xa912 0xa9ee 0xaa61 0xaa6d 0xaa6d 0xa813 0xa8ea 0xa985 0xa98a 0xa993 0xa729 0xa7ee 0xa888 0xa8a3 0xa8af 0xa64a 0xa6ff 0xa78c 0xa7bb 0xa7c7 0xa56e 0xa616 0xa696 0xa6ce 0xa6dd 0xa499 0xa531 0xa5a4 0xa5df 0xa5f2 0xa3c6 0xa451 0xa4b9 0xa4f2 0xa509 0xa2f3 0xa377 0xa3d5 0xa409 0xa422 0xa228 0xa29f 0xa2f6 0xa323 0xa33e 0xa176 0xa1d1 0xa216 0xa241 0xa25a 0xa0d8 0xa123 0xa146 0xa165 0xa17a 0xa017 0xa08a 0xa098 0xa092 0xa09f 0x9eed 0x9fc6 0x9ff3 0x9fc9 0x9fc9 0x9daa 0x9e8b 0x9f13 0x9ef9 0x9ef9 0x9cba 0x9d4b 0x9dd7 0x9e14 0x9e2f 0x9bf6 0x9c7c 0x9cd4 0x9d39 0x9d6c 0x9b5c 0x9bdc 0x9c3d 0x9c8a 0x9cb4 0x9af1 0x9b53 0x9bc2 0x9bf1 0x9c05 0x9a95 0x9ae4 0x9b37 0x9b57 0x9b5c 0x9a28 0x9a73 0x9aa7 0x9abe 0x9ac0 0x99ab 0x99df 0x99f6 0x9a12 0x9a19 0x992a 0x992f 0x98e6 0x9918 0x9933 0x98a7 0x9872 0x97df 0x9809 0x9831 0x9823 0x9793 0x9749 0x9768 0x9785 0x979d 0x96d6 0x96de 0x9702 0x9713 0x970f 0x966f 0x9681 0x96a4 0x96ad 0x9693 0x9627 0x9631 0x9642 0x9642 0x9638 0x95e9 0x95e8 0x95e6 0x95df 0x95ee 0x95b2 0x95a1 0x9590 0x9585 0x95ba 0x9583 0x9560 0x9541 0x9534 0x9594 0x955a 0x9525 0x94fb 0x94ec 0x9575 0x9535 0x94ef 0x94bf 0x94ae 0x955b 0x9515 0x94be 0x9488 0x9474 0x9546 0x94f9 0x9497 0x9454 0x943b 0x952d 0x94dd 0x9474 0x9423 0x9404 0x9516 0x94c0 0x944f 0x93f3 0x93c8 0x94f8 0x949f 0x942a 0x93c4 0x938b 0x94c7 0x946f 0x93f9 0x938b 0x9345 0x947a 0x941a 0x93a8 0x9339 0x92f2 0x941c 0x93b3 0x9341 0x92d4 0x9290 0x93a2 0x9342 0x92d1 0x9266 0x9222 0x9314 0x92be 0x9250 0x91e8 0x91a0 0x926f 0x921f 0x91b6 0x9150 0x9108 0x91df 0x918e 0x9125 0x90c2 0x907d 0x917a 0x912a 0x90c8 0x9069 0x902b 0x9162 0x9111 0x90b0 0x9051 0x9014 0x9143 0x90fa 0x909f 0x9042 0x9004 0x9128 0x90e5 0x908f 0x9031 0x8ff3 0x9101 0x90c1 0x906a 0x9003 0x8fbf 0x9045 0x8ffd 0x8f96 0x8f1a 0x8ec2 0x8e9a 0x8e5b 0x8df4 0x8d71 0x8d14 0x8c6a 0x8c28 0x8bc1 0x8b3c 0x8adf 0x8975 0x8931 0x88c4 0x883d 0x87e1 0x84d7 0x849b 0x842d 0x83a4 0x8342 0x7530 0x7530 0x7530 0x7530 0x7530>` | `0000aa270000aae40000ab330000ab4d0000ab5b0000a9120000a9ee0000aa610000aa6d0000aa6d0000a8130000a8ea0000a9850000a98a0000a9930000a7290000a7ee0000a8880000a8a30000a8af0000a64a0000a6ff0000a78c0000a7bb0000a7c70000a56e0000a6160000a6960000a6ce0000a6dd0000a4990000a5310000a5a40000a5df0000a5f20000a3c60000a4510000a4b90000a4f20000a5090000a2f30000a3770000a3d50000a4090000a4220000a2280000a29f0000a2f60000a3230000a33e0000a1760000a1d10000a2160000a2410000a25a0000a0d80000a1230000a1460000a1650000a17a0000a0170000a08a0000a0980000a0920000a09f00009eed00009fc600009ff300009fc900009fc900009daa00009e8b00009f1300009ef900009ef900009cba00009d4b00009dd700009e1400009e2f00009bf600009c7c00009cd400009d3900009d6c00009b5c00009bdc00009c3d00009c8a00009cb400009af100009b5300009bc200009bf100009c0500009a9500009ae400009b3700009b5700009b5c00009a2800009a7300009aa700009abe00009ac0000099ab000099df000099f600009a1200009a190000992a0000992f000098e60000991800009933000098a700009872000097df000098090000983100009823000097930000974900009768000097850000979d000096d6000096de00009702000097130000970f0000966f00009681000096a4000096ad000096930000962700009631000096420000964200009638000095e9000095e8000095e6000095df000095ee000095b2000095a10000959000009585000095ba00009583000095600000954100009534000095940000955a00009525000094fb000094ec0000957500009535000094ef000094bf000094ae0000955b00009515000094be000094880000947400009546000094f900009497000094540000943b0000952d000094dd00009474000094230000940400009516000094c00000944f000093f3000093c8000094f80000949f0000942a000093c40000938b000094c70000946f000093f90000938b000093450000947a0000941a000093a800009339000092f20000941c000093b300009341000092d400009290000093a200009342000092d1000092660000922200009314000092be00009250000091e8000091a00000926f0000921f000091b60000915000009108000091df0000918e00009125000090c20000907d0000917a0000912a000090c8000090690000902b0000916200009111000090b0000090510000901400009143000090fa0000909f000090420000900400009128000090e50000908f0000903100008ff300009101000090c10000906a0000900300008fbf0000904500008ffd00008f9600008f1a00008ec200008e9a00008e5b00008df400008d7100008d1400008c6a00008c2800008bc100008b3c00008adf0000897500008931000088c40000883d000087e1000084d70000849b0000842d000083a4000083420000753000007530000075300000753000007530` | — |

## `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-v2-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0xfffffff6 0x0 0xa 0x19 0x28 0x32>` | `fffffff6000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0xab86 0xab6d 0xab54 0xab13 0xaafa 0xaaeb 0xa9f0 0xaa19 0xaa33 0xa9ef 0xa9ef 0xa9e6 0xa888 0xa8e2 0xa921 0xa8dc 0xa8ec 0xa8e7 0xa753 0xa7cd 0xa81d 0xa7db 0xa7f4 0xa7f2 0xa647 0xa6d6 0xa726 0xa6eb 0xa706 0xa706 0xa558 0xa5e4 0xa634 0xa5ff 0xa61a 0xa61b 0xa48d 0xa4ee 0xa545 0xa514 0xa530 0xa530 0xa3c6 0xa400 0xa45a 0xa42c 0xa448 0xa447 0xa2a2 0xa324 0xa378 0xa34a 0xa363 0xa361 0xa127 0xa254 0xa29c 0xa26d 0xa281 0xa27e 0xa09b 0xa18a 0xa1c1 0xa191 0xa1a1 0xa19e 0xa0b1 0xa0ca 0xa0e2 0xa0b2 0xa0c2 0xa0c4 0xa0c9 0xa00a 0xa010 0x9fdb 0x9fea 0x9fed 0x9fe0 0x9f4b 0x9f65 0x9f21 0x9f26 0x9f1e 0x9d3e 0x9e85 0x9ec8 0x9e74 0x9e6b 0x9e52 0x9b7f 0x9d79 0x9dea 0x9da3 0x9da4 0x9d8d 0x9aa1 0x9bcf 0x9c9b 0x9c8c 0x9ccc 0x9ccc 0x99ef 0x9a72 0x9b71 0x9b9d 0x9c03 0x9c15 0x9948 0x99e3 0x9ab9 0x9b1b 0x9b60 0x9b6e 0x98b3 0x997e 0x9a1f 0x9ab2 0x9ac8 0x9aca 0x9813 0x98f5 0x996f 0x9a0e 0x9a0c 0x9a0c 0x9769 0x9844 0x98ad 0x990f 0x9929 0x9930 0x96c1 0x9799 0x97fd 0x9823 0x9856 0x9860 0x9610 0x9704 0x9765 0x9774 0x979a 0x97a2 0x956a 0x9679 0x96db 0x96dd 0x96f3 0x96f7 0x950d 0x95f9 0x9661 0x9660 0x9670 0x9670 0x94d5 0x9581 0x95f4 0x95f6 0x9604 0x9602 0x94a6 0x9514 0x958f 0x9595 0x95a1 0x959d 0x947c 0x94a9 0x9533 0x953b 0x9545 0x9542 0x9456 0x9450 0x94dc 0x94e8 0x94f0 0x94ee 0x942e 0x941e 0x9487 0x949e 0x94a5 0x94a0 0x9405 0x93fb 0x9436 0x9459 0x9460 0x9458 0x93dc 0x93dc 0x93f5 0x941a 0x9420 0x9418 0x93b1 0x93bf 0x93c0 0x93de 0x93e6 0x93e1 0x9385 0x93a3 0x9394 0x93a6 0x93a9 0x93a3 0x9355 0x9383 0x9371 0x936f 0x9359 0x9345 0x9321 0x9360 0x9351 0x933a 0x92ff 0x92d5 0x92e7 0x9338 0x9329 0x92fe 0x92aa 0x9272 0x92a5 0x9309 0x92f9 0x92b9 0x9258 0x9217 0x925e 0x92cc 0x92bd 0x926f 0x9207 0x91c2 0x9216 0x926e 0x926b 0x9224 0x91bf 0x9179 0x91c8 0x91fb 0x9208 0x91cd 0x916b 0x9128 0x9176 0x9187 0x9195 0x9159 0x90f9 0x90b5 0x911f 0x910c 0x9110 0x90d6 0x907a 0x9036 0x90c6 0x9093 0x9082 0x9041 0x8fed 0x8fb1 0x9066 0x9034 0x903a 0x9010 0x8fc7 0x8f8d 0x9038 0x9011 0x9027 0x9003 0x8fbb 0x8f82 0x900b 0x8ff2 0x9015 0x8ff3 0x8fae 0x8f77 0x8fdb 0x8fc1 0x8ffb 0x8fdd 0x8f95 0x8f5d 0x8f90 0x8f77 0x8fc2 0x8fa5 0x8f53 0x8f0c 0x8efb 0x8ec8 0x8f03 0x8ee8 0x8e5d 0x8dfb 0x8db2 0x8d53 0x8d54 0x8d2e 0x8c90 0x8c23 0x8bab 0x8b0f 0x8af6 0x8ada 0x8a2d 0x89ba 0x88b4 0x87f2 0x87bb 0x87c1 0x86f2 0x866a 0x8421 0x8303 0x82b0 0x8320 0x8212 0x8178 0x7a80 0x733d 0x72ec 0x72aa 0x72fc 0x734f>` | `0000ab860000ab6d0000ab540000ab130000aafa0000aaeb0000a9f00000aa190000aa330000a9ef0000a9ef0000a9e60000a8880000a8e20000a9210000a8dc0000a8ec0000a8e70000a7530000a7cd0000a81d0000a7db0000a7f40000a7f20000a6470000a6d60000a7260000a6eb0000a7060000a7060000a5580000a5e40000a6340000a5ff0000a61a0000a61b0000a48d0000a4ee0000a5450000a5140000a5300000a5300000a3c60000a4000000a45a0000a42c0000a4480000a4470000a2a20000a3240000a3780000a34a0000a3630000a3610000a1270000a2540000a29c0000a26d0000a2810000a27e0000a09b0000a18a0000a1c10000a1910000a1a10000a19e0000a0b10000a0ca0000a0e20000a0b20000a0c20000a0c40000a0c90000a00a0000a01000009fdb00009fea00009fed00009fe000009f4b00009f6500009f2100009f2600009f1e00009d3e00009e8500009ec800009e7400009e6b00009e5200009b7f00009d7900009dea00009da300009da400009d8d00009aa100009bcf00009c9b00009c8c00009ccc00009ccc000099ef00009a7200009b7100009b9d00009c0300009c1500009948000099e300009ab900009b1b00009b6000009b6e000098b30000997e00009a1f00009ab200009ac800009aca00009813000098f50000996f00009a0e00009a0c00009a0c0000976900009844000098ad0000990f0000992900009930000096c100009799000097fd000098230000985600009860000096100000970400009765000097740000979a000097a20000956a00009679000096db000096dd000096f3000096f70000950d000095f900009661000096600000967000009670000094d500009581000095f4000095f60000960400009602000094a6000095140000958f00009595000095a10000959d0000947c000094a9000095330000953b00009545000095420000945600009450000094dc000094e8000094f0000094ee0000942e0000941e000094870000949e000094a5000094a000009405000093fb00009436000094590000946000009458000093dc000093dc000093f50000941a0000942000009418000093b1000093bf000093c0000093de000093e6000093e100009385000093a300009394000093a6000093a9000093a30000935500009383000093710000936f00009359000093450000932100009360000093510000933a000092ff000092d5000092e70000933800009329000092fe000092aa00009272000092a500009309000092f9000092b900009258000092170000925e000092cc000092bd0000926f00009207000091c2000092160000926e0000926b00009224000091bf00009179000091c8000091fb00009208000091cd0000916b0000912800009176000091870000919500009159000090f9000090b50000911f0000910c00009110000090d60000907a00009036000090c600009093000090820000904100008fed00008fb100009066000090340000903a0000901000008fc700008f8d0000903800009011000090270000900300008fbb00008f820000900b00008ff20000901500008ff300008fae00008f7700008fdb00008fc100008ffb00008fdd00008f9500008f5d00008f9000008f7700008fc200008fa500008f5300008f0c00008efb00008ec800008f0300008ee800008e5d00008dfb00008db200008d5300008d5400008d2e00008c9000008c2300008bab00008b0f00008af600008ada00008a2d000089ba000088b4000087f2000087bb000087c1000086f20000866a0000842100008303000082b000008320000082120000817800007a800000733d000072ec000072aa000072fc0000734f` | — |

## `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-z1-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0x0 0xa 0x19 0x28 0x32>` | `000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x32ff 0x3020 0x2dd8 0x2d02 0x2ced 0x32e9 0x3024 0x2db1 0x2ce6 0x2cc7 0x32d2 0x3000 0x2d9f 0x2cdb 0x2cbf 0x32c1 0x2fe6 0x2d91 0x2cd4 0x2cba 0x32bc 0x2fda 0x2d87 0x2ccf 0x2cb7 0x32bf 0x2fd1 0x2d81 0x2ccc 0x2cb6 0x32c3 0x2fc3 0x2d7c 0x2cc9 0x2cb5 0x32c1 0x2fb0 0x2d77 0x2cc9 0x2cb5 0x329a 0x2fa4 0x2d72 0x2cc9 0x2cb7 0x326f 0x2f9f 0x2d71 0x2cca 0x2cb8 0x326c 0x2f9c 0x2d73 0x2cca 0x2cb8 0x3276 0x2f97 0x2d74 0x2cc9 0x2cb8 0x327a 0x2f93 0x2d75 0x2cca 0x2cb8 0x3269 0x2f8c 0x2d75 0x2ccb 0x2cb8 0x3249 0x2f77 0x2d73 0x2ccc 0x2cb8 0x3227 0x2f65 0x2d67 0x2cc9 0x2cb9 0x31fc 0x2f64 0x2d60 0x2cc6 0x2cb9 0x31e8 0x2f67 0x2d65 0x2cc7 0x2cba 0x31e9 0x2f6a 0x2d6c 0x2cca 0x2cbb 0x31ec 0x2f6f 0x2d72 0x2ccc 0x2cbc 0x31ef 0x2f76 0x2d77 0x2ccd 0x2cbd 0x31fa 0x2f82 0x2d7c 0x2cce 0x2cbe 0x3206 0x2f94 0x2d7f 0x2ccf 0x2cbf 0x3212 0x2f9c 0x2d82 0x2cd1 0x2cc0 0x3220 0x2fa0 0x2d86 0x2cd3 0x2cc1 0x3225 0x2fa3 0x2d8a 0x2cd6 0x2cc4 0x3225 0x2fa5 0x2d8e 0x2cd9 0x2cc7 0x3227 0x2fa7 0x2d92 0x2cdb 0x2cc9 0x3238 0x2faa 0x2d96 0x2cdd 0x2ccb 0x3254 0x2faf 0x2d9b 0x2ce0 0x2ccd 0x325c 0x2fb4 0x2da0 0x2ce4 0x2ccf 0x3252 0x2fb9 0x2da4 0x2ce7 0x2cd0 0x3248 0x2fbd 0x2da8 0x2ce9 0x2cd3 0x3248 0x2fc0 0x2dac 0x2cea 0x2cd5 0x324a 0x2fc2 0x2db1 0x2ced 0x2cd7 0x324e 0x2fc5 0x2db7 0x2cef 0x2cd8 0x3259 0x2fc9 0x2dbc 0x2cf1 0x2cda 0x3267 0x2fd0 0x2dc0 0x2cf4 0x2cdb 0x3271 0x2fd6 0x2dc5 0x2cf6 0x2cdc 0x327b 0x2fdc 0x2dc8 0x2cf8 0x2cdd 0x3281 0x2fe4 0x2dcc 0x2cf9 0x2cdf 0x328e 0x2ff4 0x2dd1 0x2cfc 0x2ce0 0x3296 0x3004 0x2dd6 0x2cfe 0x2ce2 0x3290 0x3008 0x2ddc 0x2d01 0x2ce4 0x3292 0x3006 0x2de4 0x2d04 0x2ce5 0x3295 0x3011 0x2dea 0x2d06 0x2ce6 0x3279 0x300c 0x2de9 0x2d05 0x2ce6 0x3289 0x3004 0x2dee 0x2d06 0x2ce5 0x3277 0x3002 0x2ded 0x2d06 0x2ce6 0x328d 0x301f 0x2def 0x2d08 0x2ce8 0x328b 0x302b 0x2df9 0x2d0c 0x2cea 0x3286 0x3034 0x2e02 0x2d11 0x2cef 0x3292 0x302f 0x2e0d 0x2d1a 0x2cf6 0x32d1 0x305b 0x2e23 0x2d26 0x2cff 0x32d1 0x305b 0x2e23 0x2d26 0x2cff 0x32d1 0x305b 0x2e23 0x2d26 0x2cff>` | `000032ff0000302000002dd800002d0200002ced000032e90000302400002db100002ce600002cc7000032d20000300000002d9f00002cdb00002cbf000032c100002fe600002d9100002cd400002cba000032bc00002fda00002d8700002ccf00002cb7000032bf00002fd100002d8100002ccc00002cb6000032c300002fc300002d7c00002cc900002cb5000032c100002fb000002d7700002cc900002cb50000329a00002fa400002d7200002cc900002cb70000326f00002f9f00002d7100002cca00002cb80000326c00002f9c00002d7300002cca00002cb80000327600002f9700002d7400002cc900002cb80000327a00002f9300002d7500002cca00002cb80000326900002f8c00002d7500002ccb00002cb80000324900002f7700002d7300002ccc00002cb80000322700002f6500002d6700002cc900002cb9000031fc00002f6400002d6000002cc600002cb9000031e800002f6700002d6500002cc700002cba000031e900002f6a00002d6c00002cca00002cbb000031ec00002f6f00002d7200002ccc00002cbc000031ef00002f7600002d7700002ccd00002cbd000031fa00002f8200002d7c00002cce00002cbe0000320600002f9400002d7f00002ccf00002cbf0000321200002f9c00002d8200002cd100002cc00000322000002fa000002d8600002cd300002cc10000322500002fa300002d8a00002cd600002cc40000322500002fa500002d8e00002cd900002cc70000322700002fa700002d9200002cdb00002cc90000323800002faa00002d9600002cdd00002ccb0000325400002faf00002d9b00002ce000002ccd0000325c00002fb400002da000002ce400002ccf0000325200002fb900002da400002ce700002cd00000324800002fbd00002da800002ce900002cd30000324800002fc000002dac00002cea00002cd50000324a00002fc200002db100002ced00002cd70000324e00002fc500002db700002cef00002cd80000325900002fc900002dbc00002cf100002cda0000326700002fd000002dc000002cf400002cdb0000327100002fd600002dc500002cf600002cdc0000327b00002fdc00002dc800002cf800002cdd0000328100002fe400002dcc00002cf900002cdf0000328e00002ff400002dd100002cfc00002ce0000032960000300400002dd600002cfe00002ce2000032900000300800002ddc00002d0100002ce4000032920000300600002de400002d0400002ce5000032950000301100002dea00002d0600002ce6000032790000300c00002de900002d0500002ce6000032890000300400002dee00002d0600002ce5000032770000300200002ded00002d0600002ce60000328d0000301f00002def00002d0800002ce80000328b0000302b00002df900002d0c00002cea000032860000303400002e0200002d1100002cef000032920000302f00002e0d00002d1a00002cf6000032d10000305b00002e2300002d2600002cff000032d10000305b00002e2300002d2600002cff000032d10000305b00002e2300002d2600002cff` | — |

## `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-z2-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0x0 0xa 0x19 0x28 0x32>` | `000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x27fb 0x2b2c 0x2a4f 0x2976 0x299e 0x2844 0x2a34 0x31a5 0x2a50 0x29f1 0x286b 0x2984 0x3601 0x2b12 0x2a05 0x2882 0x2929 0x3205 0x2cf2 0x2a24 0x2895 0x2900 0x2e82 0x2e3c 0x2a44 0x28a9 0x28e0 0x2ba4 0x2d1a 0x2a40 0x28bd 0x28cb 0x29d1 0x2ac6 0x2a16 0x28c2 0x28ba 0x29fe 0x2a26 0x29fc 0x28b7 0x28b4 0x2ab2 0x2a11 0x29ab 0x28a5 0x28b2 0x2b11 0x2a09 0x296a 0x2897 0x28b1 0x2be4 0x2afb 0x2950 0x2888 0x28b4 0x2c8b 0x2c57 0x291c 0x2876 0x28bd 0x2c6d 0x2ca1 0x2919 0x285d 0x28c3 0x2c30 0x2cb3 0x2931 0x2841 0x28c2 0x2c44 0x2ccf 0x294b 0x282e 0x28c2 0x2cfc 0x2d1a 0x2964 0x281d 0x28c5 0x2d6b 0x2d57 0x297d 0x2817 0x28cd 0x2c02 0x2c71 0x2994 0x2822 0x28dc 0x2a16 0x2a53 0x29a9 0x2838 0x290a 0x29f1 0x29bc 0x29c4 0x284b 0x2945 0x2a56 0x29e6 0x29ee 0x285c 0x2979 0x2a95 0x2a10 0x2a0c 0x286e 0x29ab 0x2a9c 0x2a28 0x2a0a 0x2883 0x29ce 0x2a99 0x2a3f 0x2a04 0x289a 0x29e8 0x2a90 0x2a42 0x2a14 0x28b7 0x29f6 0x2a7a 0x2a3c 0x2a80 0x28df 0x29f2 0x2a6f 0x2a50 0x2adb 0x28fb 0x29e5 0x2a81 0x2aa1 0x2b00 0x2904 0x29de 0x2a97 0x2af6 0x2b05 0x2909 0x29da 0x2ab5 0x2af8 0x2aad 0x2909 0x29d8 0x2ae3 0x2ac8 0x29e2 0x2904 0x29de 0x2af3 0x2ab3 0x2978 0x28ff 0x29ec 0x2af6 0x2a87 0x2971 0x28fb 0x29fa 0x2af6 0x2a62 0x2986 0x28fa 0x2a07 0x2aec 0x2a7f 0x29b4 0x28fc 0x2a13 0x2ade 0x2ac4 0x2a02 0x2908 0x2a1c 0x2ae6 0x2b0f 0x2a59 0x2918 0x2a25 0x2b07 0x2b6a 0x2ac5 0x292b 0x2a34 0x2b2b 0x2bb7 0x2b16 0x2944 0x2a51 0x2b52 0x2bf5 0x2b40 0x2959 0x2a64 0x2b75 0x2c20 0x2b5f 0x2967 0x2a62 0x2b86 0x2c0f 0x2b70 0x297b 0x2a5f 0x2b90 0x2bc4 0x2b6a 0x29a9 0x2a6b 0x2b92 0x2b81 0x2b44 0x2ab8 0x2ae0 0x2bac 0x2b62 0x2b21 0x2b47 0x2b58 0x2bd1 0x2b6e 0x2b17 0x2ac8 0x2b69 0x2b9d 0x2b6b 0x2b0a 0x2aba 0x2b87 0x2b78 0x2b55 0x2af4 0x2aa8 0x2ba6 0x2bab 0x2b70 0x2b36 0x2a66 0x2bd5 0x2ba2 0x2c07 0x2c44 0x2ad1 0x2c00 0x2ca8 0x2bb7 0x2aaf 0x2a26 0x2c7a 0x2c5f 0x2ad1 0x29dd 0x2948 0x2c1e 0x2c63 0x2a6e 0x295f 0x2865 0x2b96 0x2c53 0x2a10 0x2961 0x2865 0x2b96 0x2c53 0x2a10 0x2961 0x2865 0x2b96 0x2c53 0x2a10 0x2961>` | `000027fb00002b2c00002a4f000029760000299e0000284400002a34000031a500002a50000029f10000286b000029840000360100002b1200002a0500002882000029290000320500002cf200002a24000028950000290000002e8200002e3c00002a44000028a9000028e000002ba400002d1a00002a40000028bd000028cb000029d100002ac600002a16000028c2000028ba000029fe00002a26000029fc000028b7000028b400002ab200002a11000029ab000028a5000028b200002b1100002a090000296a00002897000028b100002be400002afb0000295000002888000028b400002c8b00002c570000291c00002876000028bd00002c6d00002ca1000029190000285d000028c300002c3000002cb30000293100002841000028c200002c4400002ccf0000294b0000282e000028c200002cfc00002d1a000029640000281d000028c500002d6b00002d570000297d00002817000028cd00002c0200002c710000299400002822000028dc00002a1600002a53000029a9000028380000290a000029f1000029bc000029c40000284b0000294500002a56000029e6000029ee0000285c0000297900002a9500002a1000002a0c0000286e000029ab00002a9c00002a2800002a0a00002883000029ce00002a9900002a3f00002a040000289a000029e800002a9000002a4200002a14000028b7000029f600002a7a00002a3c00002a80000028df000029f200002a6f00002a5000002adb000028fb000029e500002a8100002aa100002b0000002904000029de00002a9700002af600002b0500002909000029da00002ab500002af800002aad00002909000029d800002ae300002ac8000029e200002904000029de00002af300002ab300002978000028ff000029ec00002af600002a8700002971000028fb000029fa00002af600002a6200002986000028fa00002a0700002aec00002a7f000029b4000028fc00002a1300002ade00002ac400002a020000290800002a1c00002ae600002b0f00002a590000291800002a2500002b0700002b6a00002ac50000292b00002a3400002b2b00002bb700002b160000294400002a5100002b5200002bf500002b400000295900002a6400002b7500002c2000002b5f0000296700002a6200002b8600002c0f00002b700000297b00002a5f00002b9000002bc400002b6a000029a900002a6b00002b9200002b8100002b4400002ab800002ae000002bac00002b6200002b2100002b4700002b5800002bd100002b6e00002b1700002ac800002b6900002b9d00002b6b00002b0a00002aba00002b8700002b7800002b5500002af400002aa800002ba600002bab00002b7000002b3600002a6600002bd500002ba200002c0700002c4400002ad100002c0000002ca800002bb700002aaf00002a2600002c7a00002c5f00002ad1000029dd0000294800002c1e00002c6300002a6e0000295f0000286500002b9600002c5300002a10000029610000286500002b9600002c5300002a10000029610000286500002b9600002c5300002a1000002961` | — |

## `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-z3-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0x0 0xa 0x19 0x28 0x32>` | `000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x4c4e 0x4c23 0x4b8d 0x4b7c 0x4b71 0x4ce2 0x4c1c 0x4b96 0x4b88 0x4b7e 0x4d0e 0x4c5d 0x4ba4 0x4baa 0x4b93 0x4d10 0x4c7a 0x4bde 0x4bb7 0x4b9d 0x4d10 0x4c7b 0x4bf8 0x4bbd 0x4ba3 0x4d04 0x4c7c 0x4bf6 0x4bbd 0x4ba6 0x4ce5 0x4c7c 0x4bf4 0x4bba 0x4ba8 0x4cd2 0x4c7b 0x4bf9 0x4bba 0x4ba8 0x4ccb 0x4c7a 0x4c02 0x4bb9 0x4ba4 0x4cc6 0x4c73 0x4c05 0x4bb9 0x4b9f 0x4cc2 0x4c67 0x4c09 0x4bb8 0x4b9b 0x4cbe 0x4c59 0x4c0c 0x4bb7 0x4b96 0x4cbd 0x4c48 0x4c04 0x4bb6 0x4b93 0x4cd7 0x4c43 0x4bf8 0x4bb4 0x4b8f 0x4cf8 0x4c4b 0x4bf6 0x4bb2 0x4b8d 0x4cfa 0x4c53 0x4bf9 0x4bb0 0x4b89 0x4cea 0x4c4e 0x4bfa 0x4bad 0x4b86 0x4cd6 0x4c3b 0x4bdc 0x4ba2 0x4b83 0x4cb9 0x4c2e 0x4bb3 0x4b8f 0x4b81 0x4c9c 0x4c24 0x4bae 0x4b87 0x4b7f 0x4c94 0x4c1f 0x4baf 0x4b84 0x4b7c 0x4c96 0x4c1f 0x4bb1 0x4b83 0x4b79 0x4c9a 0x4c22 0x4bc1 0x4b86 0x4b76 0x4c9f 0x4c27 0x4bd1 0x4b8b 0x4b74 0x4ca4 0x4c30 0x4bce 0x4b8a 0x4b72 0x4cab 0x4c37 0x4bc3 0x4b7d 0x4b6f 0x4cba 0x4c35 0x4bba 0x4b76 0x4b6e 0x4cc4 0x4c30 0x4bb3 0x4b7f 0x4b82 0x4cc3 0x4c2c 0x4baf 0x4b8c 0x4b9c 0x4cc1 0x4c28 0x4bb1 0x4b94 0x4b9e 0x4cbd 0x4c24 0x4bb7 0x4ba0 0x4b9a 0x4cb7 0x4c22 0x4bbd 0x4ba4 0x4b96 0x4caf 0x4c20 0x4bc4 0x4b9f 0x4b8e 0x4ca9 0x4c1e 0x4bc8 0x4b99 0x4b86 0x4ca2 0x4c1d 0x4bc6 0x4b95 0x4b81 0x4c9b 0x4c1b 0x4bc2 0x4b91 0x4b7d 0x4c92 0x4c18 0x4bbe 0x4b8e 0x4b7c 0x4c88 0x4c14 0x4bbb 0x4b8a 0x4b7d 0x4c80 0x4c10 0x4bb7 0x4b87 0x4b7d 0x4c79 0x4c0c 0x4bb3 0x4b86 0x4b7c 0x4c71 0x4c08 0x4bb0 0x4b85 0x4b7b 0x4c67 0x4c05 0x4baf 0x4b84 0x4b7c 0x4c5c 0x4c01 0x4baf 0x4b83 0x4b7f 0x4c50 0x4bfb 0x4bac 0x4b82 0x4b7f 0x4c16 0x4be5 0x4ba5 0x4b7e 0x4b7d 0x4bea 0x4bd1 0x4b9a 0x4b78 0x4b72 0x4b7e 0x4bc7 0x4b96 0x4b75 0x4b6f 0x4b77 0x4bbe 0x4b8f 0x4b72 0x4b6c 0x4b6b 0x4bba 0x4b8c 0x4b71 0x4b66 0x4b5f 0x4bba 0x4b83 0x4b6a 0x4b5e 0x4b6c 0x4bb5 0x4b77 0x4b71 0x4b78 0x4b77 0x4b92 0x4b78 0x4b79 0x4b7c 0x4b7a 0x4b99 0x4b75 0x4b78 0x4b7c 0x4b75 0x4b81 0x4b6e 0x4b78 0x4b70 0x4b75 0x4b81 0x4b6e 0x4b78 0x4b70 0x4b75 0x4b81 0x4b6e 0x4b78 0x4b70>` | `00004c4e00004c2300004b8d00004b7c00004b7100004ce200004c1c00004b9600004b8800004b7e00004d0e00004c5d00004ba400004baa00004b9300004d1000004c7a00004bde00004bb700004b9d00004d1000004c7b00004bf800004bbd00004ba300004d0400004c7c00004bf600004bbd00004ba600004ce500004c7c00004bf400004bba00004ba800004cd200004c7b00004bf900004bba00004ba800004ccb00004c7a00004c0200004bb900004ba400004cc600004c7300004c0500004bb900004b9f00004cc200004c6700004c0900004bb800004b9b00004cbe00004c5900004c0c00004bb700004b9600004cbd00004c4800004c0400004bb600004b9300004cd700004c4300004bf800004bb400004b8f00004cf800004c4b00004bf600004bb200004b8d00004cfa00004c5300004bf900004bb000004b8900004cea00004c4e00004bfa00004bad00004b8600004cd600004c3b00004bdc00004ba200004b8300004cb900004c2e00004bb300004b8f00004b8100004c9c00004c2400004bae00004b8700004b7f00004c9400004c1f00004baf00004b8400004b7c00004c9600004c1f00004bb100004b8300004b7900004c9a00004c2200004bc100004b8600004b7600004c9f00004c2700004bd100004b8b00004b7400004ca400004c3000004bce00004b8a00004b7200004cab00004c3700004bc300004b7d00004b6f00004cba00004c3500004bba00004b7600004b6e00004cc400004c3000004bb300004b7f00004b8200004cc300004c2c00004baf00004b8c00004b9c00004cc100004c2800004bb100004b9400004b9e00004cbd00004c2400004bb700004ba000004b9a00004cb700004c2200004bbd00004ba400004b9600004caf00004c2000004bc400004b9f00004b8e00004ca900004c1e00004bc800004b9900004b8600004ca200004c1d00004bc600004b9500004b8100004c9b00004c1b00004bc200004b9100004b7d00004c9200004c1800004bbe00004b8e00004b7c00004c8800004c1400004bbb00004b8a00004b7d00004c8000004c1000004bb700004b8700004b7d00004c7900004c0c00004bb300004b8600004b7c00004c7100004c0800004bb000004b8500004b7b00004c6700004c0500004baf00004b8400004b7c00004c5c00004c0100004baf00004b8300004b7f00004c5000004bfb00004bac00004b8200004b7f00004c1600004be500004ba500004b7e00004b7d00004bea00004bd100004b9a00004b7800004b7200004b7e00004bc700004b9600004b7500004b6f00004b7700004bbe00004b8f00004b7200004b6c00004b6b00004bba00004b8c00004b7100004b6600004b5f00004bba00004b8300004b6a00004b5e00004b6c00004bb500004b7700004b7100004b7800004b7700004b9200004b7800004b7900004b7c00004b7a00004b9900004b7500004b7800004b7c00004b7500004b8100004b6e00004b7800004b7000004b7500004b8100004b6e00004b7800004b7000004b7500004b8100004b6e00004b7800004b70` | — |

## `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-z4-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0x0 0xa 0x19 0x28 0x32>` | `000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x3f7d 0x3b4b 0x3a86 0x39f5 0x39ad 0x3f41 0x3c5a 0x3a73 0x39df 0x39b6 0x3ed8 0x3bef 0x3a95 0x3a10 0x39e1 0x3e0d 0x3b82 0x3a44 0x39ec 0x39d3 0x3d3c 0x3b23 0x3a0c 0x39c4 0x39bb 0x3cbc 0x3acc 0x39f6 0x39b3 0x39a8 0x3c58 0x3a89 0x39e3 0x39a6 0x3997 0x3c05 0x3a53 0x39c4 0x3998 0x3988 0x3bc1 0x3a2c 0x399c 0x3986 0x397a 0x3b84 0x3a13 0x397f 0x3974 0x396e 0x3b42 0x39fe 0x3963 0x3964 0x3969 0x3afe 0x39e3 0x394d 0x3955 0x3965 0x3acd 0x39c6 0x3941 0x394c 0x3960 0x3ab2 0x39bb 0x3939 0x3944 0x395a 0x3a9b 0x39bb 0x3938 0x3940 0x3954 0x3a7d 0x39bb 0x393e 0x393f 0x394f 0x3a58 0x39b4 0x3946 0x393f 0x394a 0x3a35 0x39a0 0x3952 0x3940 0x3944 0x3a19 0x398d 0x395d 0x3943 0x393d 0x3a00 0x3979 0x395d 0x3943 0x393a 0x39ee 0x396b 0x3958 0x3943 0x393a 0x39dc 0x396f 0x3957 0x3943 0x393b 0x39d2 0x397e 0x398c 0x3970 0x3962 0x39cf 0x3994 0x39c6 0x39bc 0x39b0 0x39ce 0x39c4 0x39ce 0x39ca 0x39c1 0x39cf 0x39e9 0x39d0 0x39c8 0x39ba 0x39d9 0x39e7 0x39d0 0x39c6 0x39b0 0x39e3 0x39df 0x39c9 0x39b2 0x3990 0x39e7 0x39d6 0x39bd 0x3994 0x3967 0x39eb 0x39cd 0x39ae 0x397d 0x3958 0x39ec 0x39c2 0x399c 0x3965 0x3950 0x39e5 0x39b8 0x398c 0x3957 0x394b 0x39dc 0x39ae 0x397c 0x3950 0x3946 0x39d3 0x39a4 0x3971 0x394c 0x3943 0x39c9 0x399a 0x396c 0x394c 0x3944 0x39be 0x3991 0x3969 0x394d 0x3945 0x39b3 0x3989 0x3968 0x394f 0x3947 0x39a9 0x3982 0x3967 0x3952 0x394c 0x399e 0x3980 0x3967 0x3956 0x3951 0x3994 0x3980 0x396d 0x395e 0x3956 0x398d 0x3980 0x3974 0x3965 0x395b 0x398a 0x397a 0x3971 0x3963 0x3958 0x3985 0x396e 0x3966 0x395d 0x3950 0x3979 0x3967 0x3962 0x395e 0x3952 0x396b 0x3956 0x3958 0x395d 0x3953 0x3973 0x3945 0x3943 0x3948 0x3944 0x39e5 0x3946 0x393d 0x3942 0x393f 0x39e9 0x3945 0x3938 0x3936 0x3932 0x39ef 0x3942 0x392f 0x3924 0x3925 0x39f3 0x393b 0x3933 0x3927 0x3927 0x39e3 0x3948 0x3952 0x393a 0x3929 0x39ec 0x3979 0x3959 0x3938 0x392b 0x39f3 0x3978 0x395e 0x3939 0x392c 0x3a05 0x399a 0x3968 0x393a 0x3937 0x3a05 0x399a 0x3968 0x393a 0x3937 0x3a05 0x399a 0x3968 0x393a 0x3937>` | `00003f7d00003b4b00003a86000039f5000039ad00003f4100003c5a00003a73000039df000039b600003ed800003bef00003a9500003a10000039e100003e0d00003b8200003a44000039ec000039d300003d3c00003b2300003a0c000039c4000039bb00003cbc00003acc000039f6000039b3000039a800003c5800003a89000039e3000039a60000399700003c0500003a53000039c4000039980000398800003bc100003a2c0000399c000039860000397a00003b8400003a130000397f000039740000396e00003b42000039fe00003963000039640000396900003afe000039e30000394d000039550000396500003acd000039c6000039410000394c0000396000003ab2000039bb00003939000039440000395a00003a9b000039bb00003938000039400000395400003a7d000039bb0000393e0000393f0000394f00003a58000039b4000039460000393f0000394a00003a35000039a000003952000039400000394400003a190000398d0000395d000039430000393d00003a00000039790000395d000039430000393a000039ee0000396b00003958000039430000393a000039dc0000396f00003957000039430000393b000039d20000397e0000398c0000397000003962000039cf00003994000039c6000039bc000039b0000039ce000039c4000039ce000039ca000039c1000039cf000039e9000039d0000039c8000039ba000039d9000039e7000039d0000039c6000039b0000039e3000039df000039c9000039b200003990000039e7000039d6000039bd0000399400003967000039eb000039cd000039ae0000397d00003958000039ec000039c20000399c0000396500003950000039e5000039b80000398c000039570000394b000039dc000039ae0000397c0000395000003946000039d3000039a4000039710000394c00003943000039c90000399a0000396c0000394c00003944000039be00003991000039690000394d00003945000039b300003989000039680000394f00003947000039a90000398200003967000039520000394c0000399e0000398000003967000039560000395100003994000039800000396d0000395e000039560000398d0000398000003974000039650000395b0000398a0000397a000039710000396300003958000039850000396e000039660000395d000039500000397900003967000039620000395e000039520000396b00003956000039580000395d000039530000397300003945000039430000394800003944000039e5000039460000393d000039420000393f000039e900003945000039380000393600003932000039ef000039420000392f0000392400003925000039f30000393b000039330000392700003927000039e300003948000039520000393a00003929000039ec0000397900003959000039380000392b000039f3000039780000395e000039390000392c00003a050000399a000039680000393a0000393700003a050000399a000039680000393a0000393700003a050000399a000039680000393a00003937` | — |

## `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-z5-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0x0 0xa 0x19 0x28 0x32>` | `000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x30b5 0x36d3 0x359b 0x3bc2 0x3ac6 0x354a 0x370f 0x378d 0x4117 0x443a 0x37e1 0x3bce 0x3744 0x49bc 0x49e9 0x3950 0x3f60 0x3fc3 0x4d3f 0x4e02 0x3a48 0x4127 0x45a0 0x4f4c 0x51ba 0x3add 0x42b0 0x4844 0x50ad 0x5484 0x3b48 0x452e 0x4a94 0x51eb 0x572f 0x3bd7 0x4890 0x4f87 0x53c6 0x584d 0x3cd6 0x4aad 0x58ad 0x575e 0x5890 0x3e1a 0x4bba 0x61ef 0x5b74 0x58c9 0x3f45 0x4c64 0x710f 0x639c 0x588c 0x4073 0x4ca4 0x7dd2 0x6e92 0x57a5 0x4273 0x4cf3 0x8349 0x7738 0x5787 0x49ca 0x4de6 0x86de 0x804f 0x5925 0x518d 0x55b1 0x8754 0x84cf 0x5a4a 0x5298 0x5d83 0x8625 0x85ff 0x5aea 0x5230 0x5d91 0x83d9 0x84e7 0x5c50 0x51bc 0x5c3c 0x6f2f 0x7961 0x5fa4 0x514c 0x5c60 0x54d8 0x641e 0x6602 0x50e3 0x6872 0x5319 0x5e64 0x69ad 0x5218 0x7a13 0x5b87 0x609d 0x6ba3 0x5a39 0x884f 0x69c8 0x6355 0x6cc2 0x64ba 0x9683 0x9b38 0x6a75 0x6883 0x6ec7 0xa5f4 0xc9a4 0x74bc 0x5e13 0x7aba 0xbabc 0xbb9d 0x70fe 0x5411 0x8b1e 0xc8b4 0x8c38 0x558f 0x4641 0xa793 0xc045 0x6f63 0x4542 0x3f0c 0xbc12 0xa967 0x5fb6 0x45af 0x488a 0xbe21 0x9a7a 0x57d7 0x4914 0x57e2 0xbb6b 0x90ee 0x58ab 0x5089 0x60a6 0xb6cd 0x8bd7 0x5b9f 0x5f07 0x6748 0xae46 0x8c23 0x6136 0x6a0f 0x6a33 0xa564 0x8d7b 0x719a 0x70f5 0x6a85 0x9f74 0x8f96 0x80ad 0x7780 0x6ade 0x9a87 0x9456 0x89f6 0x80f0 0x6e9f 0x967b 0x9974 0x9067 0x8a43 0x75e4 0x9279 0x9d80 0x9144 0x8b54 0x7ad7 0x8fe3 0xa112 0x907a 0x863b 0x7ea3 0x9167 0xa2ac 0x8ed2 0x7f38 0x8052 0x9673 0xa385 0x858d 0x7437 0x7410 0x9886 0xa3a4 0x7bfc 0x68b7 0x629a 0x9119 0xa042 0x7be7 0x645f 0x6206 0x8c1c 0x9a7f 0x7d3a 0x6207 0x66d8 0x8e41 0x96eb 0x79bc 0x5cdf 0x6476 0x7b98 0x8fcf 0x7912 0x5a63 0x5e7a 0x5f60 0x867f 0x7a65 0x5ce5 0x56fb 0x34a4 0x6f46 0x7113 0x59e0 0x5369 0x338b 0x62c1 0x68d2 0x5aed 0x56d7 0x321f 0x5e96 0x65d3 0x6b72 0x5cb6 0x30e9 0x62d3 0x5a08 0x600e 0x50b4 0x3312 0x5ce4 0x45be 0x4d42 0x5f88 0x3385 0x4094 0x40e0 0x4ce8 0x599b 0x32d8 0x3f8a 0x3cef 0x47b1 0x549d 0x3170 0x36f8 0x3851 0x44f2 0x4104 0x3170 0x36f8 0x3851 0x44f2 0x4104 0x3170 0x36f8 0x3851 0x44f2 0x4104>` | `000030b5000036d30000359b00003bc200003ac60000354a0000370f0000378d000041170000443a000037e100003bce00003744000049bc000049e90000395000003f6000003fc300004d3f00004e0200003a4800004127000045a000004f4c000051ba00003add000042b000004844000050ad0000548400003b480000452e00004a94000051eb0000572f00003bd70000489000004f87000053c60000584d00003cd600004aad000058ad0000575e0000589000003e1a00004bba000061ef00005b74000058c900003f4500004c640000710f0000639c0000588c0000407300004ca400007dd200006e92000057a50000427300004cf3000083490000773800005787000049ca00004de6000086de0000804f000059250000518d000055b100008754000084cf00005a4a0000529800005d8300008625000085ff00005aea0000523000005d91000083d9000084e700005c50000051bc00005c3c00006f2f0000796100005fa40000514c00005c60000054d80000641e00006602000050e3000068720000531900005e64000069ad0000521800007a1300005b870000609d00006ba300005a390000884f000069c80000635500006cc2000064ba0000968300009b3800006a750000688300006ec70000a5f40000c9a4000074bc00005e1300007aba0000babc0000bb9d000070fe0000541100008b1e0000c8b400008c380000558f000046410000a7930000c04500006f630000454200003f0c0000bc120000a96700005fb6000045af0000488a0000be2100009a7a000057d700004914000057e20000bb6b000090ee000058ab00005089000060a60000b6cd00008bd700005b9f00005f07000067480000ae4600008c230000613600006a0f00006a330000a56400008d7b0000719a000070f500006a8500009f7400008f96000080ad0000778000006ade00009a8700009456000089f6000080f000006e9f0000967b000099740000906700008a43000075e40000927900009d800000914400008b5400007ad700008fe30000a1120000907a0000863b00007ea3000091670000a2ac00008ed200007f3800008052000096730000a3850000858d0000743700007410000098860000a3a400007bfc000068b70000629a000091190000a04200007be70000645f0000620600008c1c00009a7f00007d3a00006207000066d800008e41000096eb000079bc00005cdf0000647600007b9800008fcf0000791200005a6300005e7a00005f600000867f00007a6500005ce5000056fb000034a400006f4600007113000059e0000053690000338b000062c1000068d200005aed000056d70000321f00005e96000065d300006b7200005cb6000030e9000062d300005a080000600e000050b40000331200005ce4000045be00004d4200005f880000338500004094000040e000004ce80000599b000032d800003f8a00003cef000047b10000549d00003170000036f800003851000044f20000410400003170000036f800003851000044f20000410400003170000036f800003851000044f200004104` | — |

## `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-z6-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0x0 0xa 0x19 0x28 0x32>` | `000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x3ded 0x3ad8 0x3998 0x392a 0x3901 0x3df7 0x3b38 0x398f 0x3922 0x3908 0x3deb 0x3b21 0x39a2 0x3946 0x3923 0x3d8c 0x3b02 0x399b 0x393d 0x3920 0x3d16 0x3ad7 0x3992 0x3931 0x391b 0x3cc9 0x3aa9 0x3986 0x392a 0x3916 0x3c89 0x3a87 0x3979 0x3922 0x3910 0x3c56 0x3a6d 0x396d 0x391b 0x3909 0x3c2e 0x3a57 0x3960 0x3913 0x3901 0x3c0c 0x3a45 0x3956 0x390c 0x38fa 0x3be8 0x3a36 0x394d 0x3904 0x38f5 0x3bc3 0x3a21 0x3945 0x38fe 0x38f0 0x3bab 0x3a0a 0x393b 0x38f9 0x38ec 0x3ba2 0x3a00 0x3931 0x38f5 0x38e7 0x3b9a 0x39ff 0x3930 0x38f1 0x38e3 0x3b88 0x39fe 0x3933 0x38ef 0x38df 0x3b67 0x39f8 0x3934 0x38ed 0x38db 0x3b47 0x39e7 0x3928 0x38e7 0x38d7 0x3b2b 0x39d8 0x3918 0x38de 0x38d2 0x3b15 0x39cc 0x3915 0x38da 0x38d0 0x3b11 0x39c5 0x3915 0x38d8 0x38ce 0x3b10 0x39c8 0x3916 0x38d7 0x38cd 0x3b0f 0x39d3 0x3936 0x38ed 0x38dd 0x3b11 0x39e1 0x3958 0x3910 0x38fc 0x3b17 0x39fb 0x3959 0x3916 0x3903 0x3b1e 0x3a0f 0x3956 0x3910 0x3900 0x3b2e 0x3a0e 0x3952 0x390a 0x38fc 0x3b3a 0x3a0a 0x394c 0x3906 0x38f9 0x3b3d 0x3a05 0x3946 0x3902 0x38f5 0x3b3f 0x3a00 0x3941 0x38fe 0x38f1 0x3b3e 0x39fb 0x393e 0x38fa 0x38ed 0x3b3b 0x39f6 0x393b 0x38f6 0x38e8 0x3b36 0x39f2 0x3938 0x38f1 0x38e2 0x3b31 0x39ee 0x3936 0x38ed 0x38dd 0x3b2d 0x39ea 0x3933 0x38ea 0x38da 0x3b27 0x39e6 0x3930 0x38e8 0x38d8 0x3b21 0x39e2 0x392e 0x38e7 0x38d8 0x3b1b 0x39df 0x392c 0x38e7 0x38d9 0x3b17 0x39df 0x392c 0x38e7 0x38db 0x3b12 0x39df 0x392d 0x38e9 0x38dd 0x3b0e 0x39df 0x392f 0x38ec 0x38de 0x3b0a 0x39dc 0x392d 0x38eb 0x38de 0x3b05 0x39d8 0x392a 0x38e8 0x38dc 0x3afd 0x39d4 0x3927 0x38e8 0x38de 0x3ae0 0x39c5 0x3921 0x38e6 0x38dd 0x3ace 0x39b8 0x3913 0x38da 0x38d1 0x3ac8 0x39b3 0x390f 0x38d6 0x38cd 0x3ac9 0x39af 0x390a 0x38cf 0x38c6 0x3ac5 0x39ac 0x3904 0x38c7 0x38bd 0x3ac4 0x39ac 0x3902 0x38c5 0x38b9 0x3acc 0x39b4 0x390b 0x38d1 0x38c9 0x3adc 0x39bb 0x3911 0x38d6 0x38ce 0x3aeb 0x39c4 0x3915 0x38d8 0x38d1 0x3b02 0x39d3 0x391a 0x38dc 0x38d2 0x3b02 0x39d3 0x391a 0x38dc 0x38d2 0x3b02 0x39d3 0x391a 0x38dc 0x38d2>` | `00003ded00003ad8000039980000392a0000390100003df700003b380000398f000039220000390800003deb00003b21000039a2000039460000392300003d8c00003b020000399b0000393d0000392000003d1600003ad700003992000039310000391b00003cc900003aa9000039860000392a0000391600003c8900003a8700003979000039220000391000003c5600003a6d0000396d0000391b0000390900003c2e00003a5700003960000039130000390100003c0c00003a45000039560000390c000038fa00003be800003a360000394d00003904000038f500003bc300003a2100003945000038fe000038f000003bab00003a0a0000393b000038f9000038ec00003ba200003a0000003931000038f5000038e700003b9a000039ff00003930000038f1000038e300003b88000039fe00003933000038ef000038df00003b67000039f800003934000038ed000038db00003b47000039e700003928000038e7000038d700003b2b000039d800003918000038de000038d200003b15000039cc00003915000038da000038d000003b11000039c500003915000038d8000038ce00003b10000039c800003916000038d7000038cd00003b0f000039d300003936000038ed000038dd00003b11000039e10000395800003910000038fc00003b17000039fb00003959000039160000390300003b1e00003a0f00003956000039100000390000003b2e00003a0e000039520000390a000038fc00003b3a00003a0a0000394c00003906000038f900003b3d00003a050000394600003902000038f500003b3f00003a0000003941000038fe000038f100003b3e000039fb0000393e000038fa000038ed00003b3b000039f60000393b000038f6000038e800003b36000039f200003938000038f1000038e200003b31000039ee00003936000038ed000038dd00003b2d000039ea00003933000038ea000038da00003b27000039e600003930000038e8000038d800003b21000039e20000392e000038e7000038d800003b1b000039df0000392c000038e7000038d900003b17000039df0000392c000038e7000038db00003b12000039df0000392d000038e9000038dd00003b0e000039df0000392f000038ec000038de00003b0a000039dc0000392d000038eb000038de00003b05000039d80000392a000038e8000038dc00003afd000039d400003927000038e8000038de00003ae0000039c500003921000038e6000038dd00003ace000039b800003913000038da000038d100003ac8000039b30000390f000038d6000038cd00003ac9000039af0000390a000038cf000038c600003ac5000039ac00003904000038c7000038bd00003ac4000039ac00003902000038c5000038b900003acc000039b40000390b000038d1000038c900003adc000039bb00003911000038d6000038ce00003aeb000039c400003915000038d8000038d100003b02000039d30000391a000038dc000038d200003b02000039d30000391a000038dc000038d200003b02000039d30000391a000038dc000038d2` | — |

## `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-y1-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0xfffffff6 0x0 0xa 0x19 0x28 0x32>` | `fffffff6000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x184a 0x1723 0x15d7 0x1467 0x13ef 0x13d4 0x1893 0x171f 0x15cc 0x1465 0x13ee 0x13d6 0x18d1 0x1719 0x15bf 0x1463 0x13ed 0x13d7 0x1901 0x1714 0x15b4 0x1461 0x13ec 0x13d8 0x191f 0x1710 0x15ab 0x145f 0x13eb 0x13d9 0x1928 0x1710 0x15a5 0x145d 0x13ea 0x13d9 0x1917 0x1714 0x15a3 0x145a 0x13e9 0x13d8 0x18fe 0x171a 0x15a3 0x1458 0x13e9 0x13d7 0x18ee 0x171a 0x15a1 0x1457 0x13e8 0x13d7 0x18d7 0x1719 0x159d 0x1457 0x13e9 0x13d7 0x18ce 0x1719 0x159b 0x1456 0x13e9 0x13d7 0x18dd 0x171b 0x1599 0x1455 0x13e8 0x13d8 0x18f0 0x171d 0x1596 0x1453 0x13e8 0x13d8 0x18fe 0x171b 0x1593 0x1452 0x13e7 0x13d8 0x190f 0x1717 0x158e 0x1451 0x13e7 0x13d8 0x1914 0x1714 0x158c 0x1451 0x13e7 0x13d8 0x1902 0x170f 0x158a 0x1455 0x13e9 0x13d9 0x18f3 0x170b 0x1589 0x1459 0x13ea 0x13da 0x18fc 0x1711 0x158d 0x1459 0x13eb 0x13da 0x190f 0x171e 0x1593 0x145a 0x13eb 0x13da 0x1916 0x1727 0x1595 0x145a 0x13eb 0x13db 0x1909 0x1730 0x1595 0x145d 0x13ec 0x13db 0x18fe 0x1734 0x1596 0x145f 0x13ec 0x13dc 0x18f1 0x1728 0x159b 0x1462 0x13ed 0x13dd 0x18de 0x1717 0x15a2 0x1464 0x13ef 0x13dd 0x18d9 0x1717 0x15a4 0x1466 0x13f0 0x13de 0x18ed 0x1725 0x15a5 0x1468 0x13f1 0x13e0 0x18fb 0x172c 0x15a6 0x146b 0x13f3 0x13e1 0x18eb 0x172a 0x15a7 0x146e 0x13f5 0x13e2 0x18d6 0x1729 0x15a7 0x1471 0x13f7 0x13e3 0x18e0 0x172c 0x15aa 0x1476 0x13f9 0x13e5 0x1909 0x1730 0x15b0 0x147b 0x13fc 0x13e6 0x191c 0x1734 0x15b2 0x1481 0x13fe 0x13e8 0x18fe 0x1733 0x15b3 0x1485 0x1400 0x13ea 0x18d8 0x1731 0x15b4 0x148a 0x1402 0x13ed 0x18cf 0x172d 0x15b6 0x148c 0x1404 0x13ee 0x18c9 0x1728 0x15b9 0x148e 0x1405 0x13ef 0x18c9 0x172c 0x15bc 0x1491 0x1407 0x13f0 0x18db 0x173b 0x15c2 0x1494 0x1408 0x13f2 0x18ec 0x1744 0x15c7 0x1498 0x140a 0x13f3 0x18e6 0x1738 0x15d5 0x149e 0x140c 0x13f2 0x18d5 0x172c 0x15e0 0x14a3 0x140e 0x13f2 0x18e3 0x1742 0x15e1 0x14a9 0x140f 0x13f6 0x18e7 0x1745 0x15e4 0x14ac 0x1410 0x13f7 0x18fd 0x173f 0x15ef 0x14ae 0x1412 0x13f8 0x18e0 0x1745 0x15f3 0x14b4 0x1415 0x13fa 0x18d3 0x173e 0x15fc 0x14b7 0x1416 0x13fa 0x18fd 0x1753 0x15ff 0x14b8 0x1417 0x13fa 0x1907 0x1742 0x15fd 0x14bd 0x1417 0x13fa 0x1902 0x1741 0x1606 0x14be 0x1417 0x13fb 0x18ee 0x174c 0x15fc 0x14c2 0x1418 0x13fc 0x18e7 0x1750 0x160b 0x14cb 0x141d 0x13ff 0x1926 0x174f 0x1614 0x14da 0x1423 0x1404 0x197d 0x1773 0x163c 0x14eb 0x142b 0x140a 0x197d 0x1773 0x163c 0x14eb 0x142b 0x140a 0x197d 0x1773 0x163c 0x14eb 0x142b 0x140a>` | `0000184a00001723000015d700001467000013ef000013d4000018930000171f000015cc00001465000013ee000013d6000018d100001719000015bf00001463000013ed000013d70000190100001714000015b400001461000013ec000013d80000191f00001710000015ab0000145f000013eb000013d90000192800001710000015a50000145d000013ea000013d90000191700001714000015a30000145a000013e9000013d8000018fe0000171a000015a300001458000013e9000013d7000018ee0000171a000015a100001457000013e8000013d7000018d7000017190000159d00001457000013e9000013d7000018ce000017190000159b00001456000013e9000013d7000018dd0000171b0000159900001455000013e8000013d8000018f00000171d0000159600001453000013e8000013d8000018fe0000171b0000159300001452000013e7000013d80000190f000017170000158e00001451000013e7000013d800001914000017140000158c00001451000013e7000013d8000019020000170f0000158a00001455000013e9000013d9000018f30000170b0000158900001459000013ea000013da000018fc000017110000158d00001459000013eb000013da0000190f0000171e000015930000145a000013eb000013da0000191600001727000015950000145a000013eb000013db0000190900001730000015950000145d000013ec000013db000018fe00001734000015960000145f000013ec000013dc000018f1000017280000159b00001462000013ed000013dd000018de00001717000015a200001464000013ef000013dd000018d900001717000015a400001466000013f0000013de000018ed00001725000015a500001468000013f1000013e0000018fb0000172c000015a60000146b000013f3000013e1000018eb0000172a000015a70000146e000013f5000013e2000018d600001729000015a700001471000013f7000013e3000018e00000172c000015aa00001476000013f9000013e50000190900001730000015b00000147b000013fc000013e60000191c00001734000015b200001481000013fe000013e8000018fe00001733000015b30000148500001400000013ea000018d800001731000015b40000148a00001402000013ed000018cf0000172d000015b60000148c00001404000013ee000018c900001728000015b90000148e00001405000013ef000018c90000172c000015bc0000149100001407000013f0000018db0000173b000015c20000149400001408000013f2000018ec00001744000015c7000014980000140a000013f3000018e600001738000015d50000149e0000140c000013f2000018d50000172c000015e0000014a30000140e000013f2000018e300001742000015e1000014a90000140f000013f6000018e700001745000015e4000014ac00001410000013f7000018fd0000173f000015ef000014ae00001412000013f8000018e000001745000015f3000014b400001415000013fa000018d30000173e000015fc000014b700001416000013fa000018fd00001753000015ff000014b800001417000013fa0000190700001742000015fd000014bd00001417000013fa000019020000174100001606000014be00001417000013fb000018ee0000174c000015fc000014c200001418000013fc000018e7000017500000160b000014cb0000141d000013ff000019260000174f00001614000014da00001423000014040000197d000017730000163c000014eb0000142b0000140a0000197d000017730000163c000014eb0000142b0000140a0000197d000017730000163c000014eb0000142b0000140a` | — |

## `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-y2-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0xfffffff6 0x0 0xa 0x19 0x28 0x32>` | `fffffff6000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x26e3 0x2aeb 0x2cb5 0x2d75 0x2d71 0x2d96 0x2764 0x2aef 0x2c7b 0x2d62 0x2d3b 0x2d49 0x27da 0x2aee 0x2c43 0x2d3c 0x2cf4 0x2cfc 0x283b 0x2ae8 0x2c0e 0x2d0f 0x2caa 0x2cb2 0x287c 0x2adf 0x2bdf 0x2ce6 0x2c6f 0x2c6f 0x2890 0x2ad4 0x2bb6 0x2ccc 0x2c51 0x2c35 0x286f 0x2ac6 0x2b8e 0x2cb9 0x2c47 0x2bfa 0x2846 0x2ab3 0x2b70 0x2ca3 0x2c3f 0x2bcd 0x2912 0x2a85 0x2b67 0x2c7c 0x2c2a 0x2bbf 0x2bce 0x2a33 0x2b63 0x2c3f 0x2c06 0x2bb4 0x2cf0 0x2a1a 0x2b5e 0x2c1f 0x2bf6 0x2bb1 0x2b1a 0x2a91 0x2b58 0x2c15 0x2bf9 0x2bb0 0x292a 0x2b39 0x2b55 0x2c0d 0x2c00 0x2bad 0x2953 0x2bcd 0x2b72 0x2bfe 0x2c04 0x2ba2 0x2a2d 0x2c5b 0x2bc0 0x2bec 0x2c09 0x2b94 0x2ad3 0x2c74 0x2c0c 0x2bf4 0x2c15 0x2b94 0x2b45 0x2c16 0x2c6a 0x2c75 0x2c47 0x2bb6 0x2b99 0x2bce 0x2ca9 0x2d08 0x2c8b 0x2be3 0x2bd3 0x2bfc 0x2cbe 0x2d73 0x2d10 0x2c3f 0x2bfe 0x2c4f 0x2cce 0x2dca 0x2da8 0x2cc8 0x2c01 0x2c64 0x2cd8 0x2dd0 0x2dc2 0x2d31 0x2bb8 0x2c62 0x2ce6 0x2d9e 0x2dbd 0x2d95 0x2b35 0x2c63 0x2cf7 0x2d7f 0x2db4 0x2dbd 0x294d 0x2c7d 0x2d14 0x2d9c 0x2d92 0x2d88 0x269b 0x2c9e 0x2d33 0x2dd0 0x2d6f 0x2d49 0x25fb 0x2c9a 0x2d46 0x2dfb 0x2d84 0x2d4f 0x25e9 0x2c7a 0x2d54 0x2e27 0x2dd8 0x2d7c 0x25e0 0x2c6e 0x2d66 0x2e43 0x2e14 0x2dab 0x25d9 0x2cb4 0x2d83 0x2e5c 0x2e32 0x2dd8 0x25d4 0x2d01 0x2d98 0x2e73 0x2e52 0x2e0c 0x25d0 0x2cfa 0x2d92 0x2e7b 0x2e9a 0x2e4e 0x25cc 0x2cd4 0x2d84 0x2e81 0x2f0e 0x2ea1 0x25c9 0x2cad 0x2d7d 0x2e82 0x2f6c 0x2f15 0x25c5 0x2c87 0x2d7d 0x2e79 0x2fc4 0x2fde 0x25c2 0x2c5b 0x2d7b 0x2e6e 0x2ff1 0x305b 0x25c0 0x2c29 0x2d68 0x2e66 0x2f74 0x2fda 0x25bf 0x2bee 0x2d44 0x2e5b 0x2e96 0x2ee3 0x25be 0x2ba6 0x2d18 0x2e48 0x2e48 0x2e5d 0x25bd 0x2b52 0x2cdd 0x2e12 0x2e31 0x2e07 0x25bc 0x2ac7 0x2ca0 0x2de3 0x2e2b 0x2ddb 0x25bc 0x282b 0x2c6c 0x2dd2 0x2e23 0x2df8 0x25bc 0x25dc 0x2c2d 0x2dc2 0x2e15 0x2dfc 0x25bb 0x25d2 0x2bce 0x2d95 0x2df9 0x2d5d 0x25bb 0x25cb 0x2b87 0x2d6d 0x2e2a 0x2dd3 0x25bb 0x25cf 0x2b86 0x2d58 0x2dea 0x2dbb 0x25ba 0x25c7 0x2b17 0x2cd1 0x2d0c 0x2cc2 0x25ba 0x25c3 0x2ae1 0x2cc9 0x2cf6 0x2c74 0x25ba 0x25c1 0x2ab6 0x2cd1 0x2d01 0x2c49 0x25ba 0x25bf 0x2a80 0x2caf 0x2d10 0x2c43 0x25b9 0x25bd 0x2a5d 0x2ca0 0x2d23 0x2c1f 0x25b9 0x25bc 0x2a1e 0x2c74 0x2ce7 0x2c13 0x25b9 0x25ba 0x29ab 0x2c32 0x2c25 0x2bb8 0x25b7 0x25b9 0x2926 0x2bc1 0x2be7 0x2b43 0x25b5 0x25b7 0x2898 0x2b51 0x2b88 0x2abd 0x25b5 0x25b7 0x2898 0x2b51 0x2b88 0x2abd 0x25b5 0x25b7 0x2898 0x2b51 0x2b88 0x2abd>` | `000026e300002aeb00002cb500002d7500002d7100002d960000276400002aef00002c7b00002d6200002d3b00002d49000027da00002aee00002c4300002d3c00002cf400002cfc0000283b00002ae800002c0e00002d0f00002caa00002cb20000287c00002adf00002bdf00002ce600002c6f00002c6f0000289000002ad400002bb600002ccc00002c5100002c350000286f00002ac600002b8e00002cb900002c4700002bfa0000284600002ab300002b7000002ca300002c3f00002bcd0000291200002a8500002b6700002c7c00002c2a00002bbf00002bce00002a3300002b6300002c3f00002c0600002bb400002cf000002a1a00002b5e00002c1f00002bf600002bb100002b1a00002a9100002b5800002c1500002bf900002bb00000292a00002b3900002b5500002c0d00002c0000002bad0000295300002bcd00002b7200002bfe00002c0400002ba200002a2d00002c5b00002bc000002bec00002c0900002b9400002ad300002c7400002c0c00002bf400002c1500002b9400002b4500002c1600002c6a00002c7500002c4700002bb600002b9900002bce00002ca900002d0800002c8b00002be300002bd300002bfc00002cbe00002d7300002d1000002c3f00002bfe00002c4f00002cce00002dca00002da800002cc800002c0100002c6400002cd800002dd000002dc200002d3100002bb800002c6200002ce600002d9e00002dbd00002d9500002b3500002c6300002cf700002d7f00002db400002dbd0000294d00002c7d00002d1400002d9c00002d9200002d880000269b00002c9e00002d3300002dd000002d6f00002d49000025fb00002c9a00002d4600002dfb00002d8400002d4f000025e900002c7a00002d5400002e2700002dd800002d7c000025e000002c6e00002d6600002e4300002e1400002dab000025d900002cb400002d8300002e5c00002e3200002dd8000025d400002d0100002d9800002e7300002e5200002e0c000025d000002cfa00002d9200002e7b00002e9a00002e4e000025cc00002cd400002d8400002e8100002f0e00002ea1000025c900002cad00002d7d00002e8200002f6c00002f15000025c500002c8700002d7d00002e7900002fc400002fde000025c200002c5b00002d7b00002e6e00002ff10000305b000025c000002c2900002d6800002e6600002f7400002fda000025bf00002bee00002d4400002e5b00002e9600002ee3000025be00002ba600002d1800002e4800002e4800002e5d000025bd00002b5200002cdd00002e1200002e3100002e07000025bc00002ac700002ca000002de300002e2b00002ddb000025bc0000282b00002c6c00002dd200002e2300002df8000025bc000025dc00002c2d00002dc200002e1500002dfc000025bb000025d200002bce00002d9500002df900002d5d000025bb000025cb00002b8700002d6d00002e2a00002dd3000025bb000025cf00002b8600002d5800002dea00002dbb000025ba000025c700002b1700002cd100002d0c00002cc2000025ba000025c300002ae100002cc900002cf600002c74000025ba000025c100002ab600002cd100002d0100002c49000025ba000025bf00002a8000002caf00002d1000002c43000025b9000025bd00002a5d00002ca000002d2300002c1f000025b9000025bc00002a1e00002c7400002ce700002c13000025b9000025ba000029ab00002c3200002c2500002bb8000025b7000025b90000292600002bc100002be700002b43000025b5000025b70000289800002b5100002b8800002abd000025b5000025b70000289800002b5100002b8800002abd000025b5000025b70000289800002b5100002b8800002abd` | — |

## `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-y3-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0xfffffff6 0x0 0xa 0x19 0x28 0x32>` | `fffffff6000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x3503 0x343a 0x3405 0x33e3 0x33da 0x33d7 0x3500 0x343e 0x3407 0x33e3 0x33d9 0x33d8 0x34ff 0x3442 0x340a 0x33e4 0x33d9 0x33d8 0x34ff 0x3446 0x340d 0x33e4 0x33da 0x33d9 0x3500 0x3449 0x340f 0x33e5 0x33db 0x33d9 0x3502 0x344c 0x3410 0x33e6 0x33dc 0x33da 0x350b 0x344f 0x3411 0x33e6 0x33dd 0x33da 0x3515 0x3451 0x3412 0x33e7 0x33df 0x33db 0x34fa 0x3451 0x3413 0x33e9 0x33e0 0x33db 0x3498 0x3451 0x3415 0x33ed 0x33e2 0x33db 0x3464 0x3452 0x3416 0x33ef 0x33e3 0x33dc 0x3459 0x345d 0x3415 0x33ef 0x33e3 0x33df 0x3453 0x3467 0x3414 0x33ef 0x33e3 0x33e1 0x345d 0x345d 0x3417 0x33f1 0x33e5 0x33e1 0x3479 0x3443 0x341d 0x33f5 0x33e7 0x33e1 0x3481 0x3435 0x341e 0x33f6 0x33e7 0x33e1 0x3471 0x342d 0x3415 0x33f2 0x33e6 0x33e0 0x345f 0x342a 0x340e 0x33ef 0x33e5 0x33e0 0x3455 0x3429 0x340c 0x33f1 0x33e6 0x33e1 0x344d 0x3429 0x340b 0x33f4 0x33e7 0x33e3 0x3447 0x3428 0x3408 0x33f3 0x33e7 0x33e3 0x3443 0x3424 0x3404 0x33ef 0x33e4 0x33e1 0x343e 0x341f 0x3400 0x33ea 0x33e1 0x33de 0x3436 0x341c 0x33fe 0x33e6 0x33de 0x33db 0x342c 0x3419 0x33fd 0x33e3 0x33dc 0x33d9 0x3422 0x3416 0x33fc 0x33e3 0x33db 0x33d8 0x3415 0x3413 0x33fc 0x33e3 0x33db 0x33d7 0x340f 0x340f 0x33fb 0x33e3 0x33db 0x33d7 0x3417 0x3408 0x33fb 0x33e3 0x33da 0x33d8 0x3429 0x3402 0x33fa 0x33e4 0x33d9 0x33d9 0x343b 0x3402 0x33f9 0x33e4 0x33da 0x33d8 0x3452 0x3405 0x33f8 0x33e5 0x33da 0x33d8 0x346e 0x3409 0x33f7 0x33e5 0x33db 0x33d8 0x3493 0x340d 0x33f8 0x33e5 0x33db 0x33d9 0x34c0 0x3411 0x33f8 0x33e5 0x33dc 0x33da 0x34f1 0x3414 0x33f9 0x33e5 0x33db 0x33d9 0x3527 0x3418 0x33fb 0x33e6 0x33da 0x33d7 0x355e 0x341b 0x33fd 0x33e6 0x33da 0x33d7 0x3594 0x341f 0x3400 0x33e5 0x33da 0x33d7 0x35c8 0x3424 0x3402 0x33e5 0x33da 0x33d7 0x35fa 0x342b 0x3403 0x33e6 0x33da 0x33d9 0x362a 0x3436 0x3404 0x33e7 0x33db 0x33da 0x3656 0x344f 0x3404 0x33e7 0x33db 0x33da 0x367e 0x346b 0x3405 0x33e7 0x33db 0x33d9 0x3648 0x345b 0x3401 0x33e2 0x33d8 0x33d6 0x3690 0x348f 0x3404 0x33e8 0x33dd 0x33da 0x36cd 0x34b5 0x3407 0x33eb 0x33df 0x33dc 0x3709 0x34e7 0x340c 0x33ed 0x33e2 0x33e0 0x3742 0x3529 0x3413 0x33f2 0x33e4 0x33e2 0x3786 0x3577 0x341a 0x33f4 0x33e6 0x33e1 0x37d2 0x35c9 0x3420 0x33f5 0x33e2 0x33df 0x382e 0x3616 0x3422 0x33f3 0x33e2 0x33df 0x394a 0x369d 0x342d 0x33f8 0x33e4 0x33e1 0x3ad6 0x3795 0x3443 0x3400 0x33e9 0x33e4 0x3ad6 0x3795 0x3443 0x3400 0x33e9 0x33e4 0x3ad6 0x3795 0x3443 0x3400 0x33e9 0x33e4>` | `000035030000343a00003405000033e3000033da000033d7000035000000343e00003407000033e3000033d9000033d8000034ff000034420000340a000033e4000033d9000033d8000034ff000034460000340d000033e4000033da000033d900003500000034490000340f000033e5000033db000033d9000035020000344c00003410000033e6000033dc000033da0000350b0000344f00003411000033e6000033dd000033da000035150000345100003412000033e7000033df000033db000034fa0000345100003413000033e9000033e0000033db000034980000345100003415000033ed000033e2000033db000034640000345200003416000033ef000033e3000033dc000034590000345d00003415000033ef000033e3000033df000034530000346700003414000033ef000033e3000033e10000345d0000345d00003417000033f1000033e5000033e100003479000034430000341d000033f5000033e7000033e100003481000034350000341e000033f6000033e7000033e1000034710000342d00003415000033f2000033e6000033e00000345f0000342a0000340e000033ef000033e5000033e000003455000034290000340c000033f1000033e6000033e10000344d000034290000340b000033f4000033e7000033e3000034470000342800003408000033f3000033e7000033e3000034430000342400003404000033ef000033e4000033e10000343e0000341f00003400000033ea000033e1000033de000034360000341c000033fe000033e6000033de000033db0000342c00003419000033fd000033e3000033dc000033d90000342200003416000033fc000033e3000033db000033d80000341500003413000033fc000033e3000033db000033d70000340f0000340f000033fb000033e3000033db000033d70000341700003408000033fb000033e3000033da000033d80000342900003402000033fa000033e4000033d9000033d90000343b00003402000033f9000033e4000033da000033d80000345200003405000033f8000033e5000033da000033d80000346e00003409000033f7000033e5000033db000033d8000034930000340d000033f8000033e5000033db000033d9000034c000003411000033f8000033e5000033dc000033da000034f100003414000033f9000033e5000033db000033d90000352700003418000033fb000033e6000033da000033d70000355e0000341b000033fd000033e6000033da000033d7000035940000341f00003400000033e5000033da000033d7000035c80000342400003402000033e5000033da000033d7000035fa0000342b00003403000033e6000033da000033d90000362a0000343600003404000033e7000033db000033da000036560000344f00003404000033e7000033db000033da0000367e0000346b00003405000033e7000033db000033d9000036480000345b00003401000033e2000033d8000033d6000036900000348f00003404000033e8000033dd000033da000036cd000034b500003407000033eb000033df000033dc00003709000034e70000340c000033ed000033e2000033e0000037420000352900003413000033f2000033e4000033e200003786000035770000341a000033f4000033e6000033e1000037d2000035c900003420000033f5000033e2000033df0000382e0000361600003422000033f3000033e2000033df0000394a0000369d0000342d000033f8000033e4000033e100003ad6000037950000344300003400000033e9000033e400003ad6000037950000344300003400000033e9000033e400003ad6000037950000344300003400000033e9000033e4` | — |

## `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-y4-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0xfffffff6 0x0 0xa 0x19 0x28 0x32>` | `fffffff6000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x4242 0x4135 0x40cc 0x4057 0x4040 0x403d 0x426c 0x414e 0x40cb 0x4059 0x4040 0x403b 0x4298 0x416f 0x40ca 0x405a 0x4040 0x4039 0x42c1 0x4191 0x40ca 0x405c 0x4040 0x4039 0x42e3 0x41ab 0x40ca 0x405e 0x4040 0x4038 0x42fb 0x41b3 0x40ca 0x4060 0x4040 0x4038 0x4306 0x41af 0x40ca 0x4062 0x4041 0x4039 0x4311 0x41a9 0x40ca 0x4066 0x4042 0x403b 0x4334 0x41ac 0x40cd 0x4068 0x4042 0x403d 0x438b 0x41b8 0x40d6 0x4069 0x4044 0x4040 0x4406 0x41c9 0x40de 0x406b 0x4047 0x4042 0x4511 0x41e3 0x40e4 0x4072 0x404b 0x4043 0x45f3 0x4207 0x40eb 0x407d 0x4051 0x4044 0x452c 0x424b 0x4116 0x4089 0x4059 0x4048 0x42f3 0x42a4 0x4160 0x4099 0x4064 0x404e 0x4204 0x42a2 0x416c 0x40a6 0x406d 0x4055 0x41dd 0x41bf 0x4143 0x40af 0x4074 0x405d 0x41ca 0x410e 0x411c 0x40bb 0x407d 0x4065 0x41c5 0x4128 0x410c 0x40d6 0x408f 0x4073 0x41c2 0x4157 0x40ff 0x40f5 0x40a1 0x4080 0x41b6 0x415b 0x40e7 0x40ef 0x40a0 0x4080 0x417d 0x4135 0x40bf 0x40ac 0x408c 0x4078 0x4148 0x4110 0x40a4 0x4077 0x4074 0x406b 0x4132 0x40fa 0x4096 0x4063 0x4059 0x4054 0x4123 0x40e7 0x408e 0x4057 0x4043 0x403f 0x4123 0x40d3 0x408a 0x4056 0x4041 0x403d 0x4132 0x40c1 0x4089 0x4058 0x4043 0x403f 0x413b 0x40af 0x4088 0x4059 0x4046 0x4041 0x413b 0x409c 0x4088 0x405e 0x404d 0x4046 0x413b 0x408f 0x4088 0x4063 0x4055 0x404c 0x413d 0x408f 0x4084 0x4069 0x405d 0x4053 0x4145 0x4093 0x407b 0x4070 0x4066 0x405d 0x414c 0x4099 0x4075 0x4074 0x406e 0x4065 0x4152 0x40a3 0x4071 0x4077 0x4077 0x4070 0x4156 0x40b1 0x406f 0x4078 0x407c 0x4075 0x415c 0x40c4 0x4075 0x4076 0x4071 0x406b 0x4162 0x40db 0x4081 0x406f 0x405d 0x4056 0x4166 0x40f0 0x408c 0x4068 0x4051 0x404b 0x4168 0x4102 0x4097 0x405e 0x4049 0x4044 0x4169 0x4116 0x40a1 0x4059 0x4045 0x4041 0x4168 0x4134 0x40a7 0x405d 0x404c 0x4047 0x4165 0x4147 0x40ae 0x4062 0x4051 0x404b 0x4164 0x4139 0x40b7 0x4066 0x404f 0x4048 0x4165 0x412d 0x40b6 0x4066 0x404d 0x4046 0x4150 0x4113 0x4093 0x4055 0x403b 0x4035 0x4156 0x411d 0x40a4 0x405c 0x4042 0x403d 0x4161 0x4130 0x40b6 0x4066 0x404b 0x4047 0x4174 0x414d 0x40cb 0x4073 0x4058 0x4056 0x4191 0x4164 0x40e7 0x4088 0x406d 0x406e 0x41ae 0x418e 0x410b 0x409d 0x4079 0x4073 0x41b4 0x41a1 0x410e 0x4098 0x405a 0x404e 0x41a2 0x41a4 0x40f9 0x407f 0x404b 0x4040 0x41de 0x41a9 0x4107 0x4087 0x404e 0x4042 0x4281 0x41f1 0x4126 0x40a2 0x405d 0x404d 0x4281 0x41f1 0x4126 0x40a2 0x405d 0x404d 0x4281 0x41f1 0x4126 0x40a2 0x405d 0x404d>` | `0000424200004135000040cc00004057000040400000403d0000426c0000414e000040cb00004059000040400000403b000042980000416f000040ca0000405a0000404000004039000042c100004191000040ca0000405c0000404000004039000042e3000041ab000040ca0000405e0000404000004038000042fb000041b3000040ca00004060000040400000403800004306000041af000040ca00004062000040410000403900004311000041a9000040ca00004066000040420000403b00004334000041ac000040cd00004068000040420000403d0000438b000041b8000040d600004069000040440000404000004406000041c9000040de0000406b000040470000404200004511000041e3000040e4000040720000404b00004043000045f300004207000040eb0000407d00004051000040440000452c0000424b00004116000040890000405900004048000042f3000042a40000416000004099000040640000404e00004204000042a20000416c000040a60000406d00004055000041dd000041bf00004143000040af000040740000405d000041ca0000410e0000411c000040bb0000407d00004065000041c5000041280000410c000040d60000408f00004073000041c200004157000040ff000040f5000040a100004080000041b60000415b000040e7000040ef000040a0000040800000417d00004135000040bf000040ac0000408c000040780000414800004110000040a400004077000040740000406b00004132000040fa0000409600004063000040590000405400004123000040e70000408e00004057000040430000403f00004123000040d30000408a00004056000040410000403d00004132000040c10000408900004058000040430000403f0000413b000040af000040880000405900004046000040410000413b0000409c000040880000405e0000404d000040460000413b0000408f0000408800004063000040550000404c0000413d0000408f00004084000040690000405d0000405300004145000040930000407b00004070000040660000405d0000414c0000409900004075000040740000406e0000406500004152000040a30000407100004077000040770000407000004156000040b10000406f000040780000407c000040750000415c000040c40000407500004076000040710000406b00004162000040db000040810000406f0000405d0000405600004166000040f00000408c00004068000040510000404b0000416800004102000040970000405e00004049000040440000416900004116000040a10000405900004045000040410000416800004134000040a70000405d0000404c000040470000416500004147000040ae00004062000040510000404b0000416400004139000040b7000040660000404f00004048000041650000412d000040b6000040660000404d00004046000041500000411300004093000040550000403b00004035000041560000411d000040a40000405c000040420000403d0000416100004130000040b6000040660000404b00004047000041740000414d000040cb0000407300004058000040560000419100004164000040e7000040880000406d0000406e000041ae0000418e0000410b0000409d0000407900004073000041b4000041a10000410e000040980000405a0000404e000041a2000041a4000040f90000407f0000404b00004040000041de000041a900004107000040870000404e0000404200004281000041f100004126000040a20000405d0000404d00004281000041f100004126000040a20000405d0000404d00004281000041f100004126000040a20000405d0000404d` | — |

## `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-y5-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0xfffffff6 0x0 0xa 0x19 0x28 0x32>` | `fffffff6000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x346f 0x3dd1 0x471c 0x4109 0x4224 0x4a24 0x364e 0x4097 0x47a6 0x4167 0x424e 0x4b72 0x38be 0x42b2 0x47f9 0x40bd 0x425f 0x4bd1 0x3baa 0x4427 0x4822 0x3f88 0x425c 0x4b7f 0x3eff 0x44fd 0x4830 0x3e48 0x4248 0x4ab8 0x42ae 0x4534 0x482a 0x3d78 0x4233 0x49b5 0x4808 0x4463 0x46c0 0x3c44 0x4429 0x4814 0x4c79 0x4369 0x44c4 0x3b1e 0x467a 0x461f 0x47b7 0x4441 0x4383 0x3bf9 0x473e 0x4436 0x3647 0x4715 0x41f0 0x3ee8 0x48b2 0x4243 0x2edc 0x47ce 0x4072 0x3fef 0x4839 0x41f3 0x3653 0x410e 0x3e33 0x3d78 0x4539 0x4607 0x4287 0x3a90 0x3c9f 0x3b05 0x4262 0x49c0 0x50b3 0x3fbd 0x3cb7 0x3ad6 0x415e 0x483f 0x6151 0x4c21 0x3d32 0x3ae3 0x40b9 0x441c 0x6571 0x4fa2 0x4046 0x3ae9 0x3f72 0x408f 0x59a3 0x4e7a 0x50c9 0x3af2 0x3ca9 0x3d07 0x4f17 0x4d9a 0x5bfc 0x3b27 0x3af4 0x3b33 0x50d2 0x5027 0x5a05 0x3f77 0x3b7b 0x3bb1 0x55d9 0x552a 0x56ff 0x4854 0x3ce3 0x3d0a 0x59c0 0x57b3 0x56c1 0x4faa 0x41d4 0x4158 0x5d2c 0x58ff 0x57d9 0x5701 0x512b 0x4e11 0x5ef2 0x5a1a 0x5890 0x5a5d 0x5915 0x54a0 0x5121 0x5b39 0x5854 0x5406 0x56f6 0x52c4 0x38fc 0x5c43 0x5808 0x4b22 0x535c 0x5010 0x3293 0x5d5e 0x58bb 0x4a30 0x5050 0x4d0b 0x3159 0x5e93 0x5aa5 0x4c8d 0x4d39 0x46e3 0x30ee 0x5e9f 0x5c8b 0x4dad 0x4a25 0x4458 0x3187 0x5194 0x5e8f 0x4dae 0x4661 0x4456 0x3286 0x4331 0x6014 0x4e6a 0x43e9 0x4478 0x330a 0x42b7 0x60a2 0x50a5 0x4466 0x43b9 0x3354 0x44a7 0x60f8 0x543e 0x4635 0x41fc 0x33c3 0x46d7 0x610c 0x580a 0x48bd 0x421b 0x34d9 0x49d3 0x6136 0x5c9c 0x4d6c 0x4793 0x361d 0x4c32 0x6111 0x603a 0x51b4 0x4c88 0x36ff 0x4cf8 0x604a 0x61f2 0x54a0 0x4de8 0x37ce 0x4d6e 0x5f1c 0x6319 0x56e2 0x4ec5 0x380f 0x4dc0 0x5daa 0x6221 0x56b0 0x4f7d 0x37ee 0x4e60 0x5b9c 0x5bdd 0x53f5 0x5072 0x37ce 0x4e8b 0x5898 0x5636 0x514c 0x50eb 0x37e7 0x43ff 0x5230 0x53f0 0x4df1 0x50e7 0x3817 0x394c 0x4be6 0x51b3 0x4b2b 0x503d 0x37c5 0x3924 0x4768 0x4a74 0x49f0 0x4c66 0x36f9 0x386b 0x461b 0x4936 0x4b24 0x4efb 0x3658 0x3777 0x48a7 0x45e1 0x49ff 0x4ae1 0x3664 0x3804 0x445a 0x4a6f 0x498c 0x43ad 0x367d 0x37cc 0x4324 0x489b 0x4681 0x43c0 0x36dc 0x3798 0x4281 0x468c 0x471a 0x4770 0x3785 0x3827 0x4243 0x44cb 0x450f 0x450e 0x380a 0x3972 0x42d7 0x43ef 0x45e4 0x41be 0x3a60 0x3be6 0x45b1 0x464e 0x47f4 0x498c 0x3882 0x3aa2 0x44dd 0x4b2f 0x4bd8 0x4b88 0x3445 0x373d 0x449d 0x4bf9 0x4c54 0x52d3 0x2eb5 0x3478 0x454f 0x5042 0x5d1e 0x5ec7 0x2eb5 0x3478 0x454f 0x5042 0x5d1e 0x5ec7 0x2eb5 0x3478 0x454f 0x5042 0x5d1e 0x5ec7>` | `0000346f00003dd10000471c000041090000422400004a240000364e00004097000047a6000041670000424e00004b72000038be000042b2000047f9000040bd0000425f00004bd100003baa000044270000482200003f880000425c00004b7f00003eff000044fd0000483000003e480000424800004ab8000042ae000045340000482a00003d7800004233000049b50000480800004463000046c000003c44000044290000481400004c7900004369000044c400003b1e0000467a0000461f000047b7000044410000438300003bf90000473e000044360000364700004715000041f000003ee8000048b20000424300002edc000047ce0000407200003fef00004839000041f3000036530000410e00003e3300003d7800004539000046070000428700003a9000003c9f00003b0500004262000049c0000050b300003fbd00003cb700003ad60000415e0000483f0000615100004c2100003d3200003ae3000040b90000441c0000657100004fa20000404600003ae900003f720000408f000059a300004e7a000050c900003af200003ca900003d0700004f1700004d9a00005bfc00003b2700003af400003b33000050d20000502700005a0500003f7700003b7b00003bb1000055d90000552a000056ff0000485400003ce300003d0a000059c0000057b3000056c100004faa000041d40000415800005d2c000058ff000057d9000057010000512b00004e1100005ef200005a1a0000589000005a5d00005915000054a00000512100005b390000585400005406000056f6000052c4000038fc00005c430000580800004b220000535c000050100000329300005d5e000058bb00004a300000505000004d0b0000315900005e9300005aa500004c8d00004d39000046e3000030ee00005e9f00005c8b00004dad00004a2500004458000031870000519400005e8f00004dae000046610000445600003286000043310000601400004e6a000043e9000044780000330a000042b7000060a2000050a500004466000043b900003354000044a7000060f80000543e00004635000041fc000033c3000046d70000610c0000580a000048bd0000421b000034d9000049d30000613600005c9c00004d6c000047930000361d00004c32000061110000603a000051b400004c88000036ff00004cf80000604a000061f2000054a000004de8000037ce00004d6e00005f1c00006319000056e200004ec50000380f00004dc000005daa00006221000056b000004f7d000037ee00004e6000005b9c00005bdd000053f500005072000037ce00004e8b00005898000056360000514c000050eb000037e7000043ff00005230000053f000004df1000050e7000038170000394c00004be6000051b300004b2b0000503d000037c5000039240000476800004a74000049f000004c66000036f90000386b0000461b0000493600004b2400004efb0000365800003777000048a7000045e1000049ff00004ae100003664000038040000445a00004a6f0000498c000043ad0000367d000037cc000043240000489b00004681000043c0000036dc00003798000042810000468c0000471a00004770000037850000382700004243000044cb0000450f0000450e0000380a00003972000042d7000043ef000045e4000041be00003a6000003be6000045b10000464e000047f40000498c0000388200003aa2000044dd00004b2f00004bd800004b88000034450000373d0000449d00004bf900004c54000052d300002eb5000034780000454f0000504200005d1e00005ec700002eb5000034780000454f0000504200005d1e00005ec700002eb5000034780000454f0000504200005d1e00005ec7` | — |

## `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-y6-lut`

| Property | Rendered value | Raw hex bytes | Referenced stock node |
| --- | --- | --- | --- |
| qcom,lut-col-legend | `<0xfffffff6 0x0 0xa 0x19 0x28 0x32>` | `fffffff6000000000000000a000000190000002800000032` | — |
| qcom,lut-row-legend | `<0x2710 0x2648 0x2580 0x24b8 0x23f0 0x2328 0x2260 0x2198 0x20d0 0x2008 0x1f40 0x1e78 0x1db0 0x1ce8 0x1c20 0x1b58 0x1a90 0x19c8 0x1900 0x1838 0x1770 0x16a8 0x15e0 0x1518 0x1450 0x1388 0x12c0 0x11f8 0x1130 0x1068 0xfa0 0xed8 0xe10 0xd48 0xc80 0xbb8 0xaf0 0xa28 0x960 0x898 0x7d0 0x708 0x640 0x578 0x4b0 0x3e8 0x384 0x320 0x2bc 0x258 0x1f4 0x190 0x12c 0xc8 0x64 0x0>` | `000027100000264800002580000024b8000023f0000023280000226000002198000020d00000200800001f4000001e7800001db000001ce800001c2000001b5800001a90000019c8000019000000183800001770000016a8000015e0000015180000145000001388000012c0000011f8000011300000106800000fa000000ed800000e1000000d4800000c8000000bb800000af000000a280000096000000898000007d0000007080000064000000578000004b0000003e80000038400000320000002bc00000258000001f4000001900000012c000000c80000006400000000` | — |
| qcom,lut-data | `<0x1701 0x14d3 0x141a 0x13a4 0x1389 0x1384 0x16fe 0x14df 0x141b 0x13a4 0x1389 0x1384 0x16fa 0x14e8 0x141b 0x13a5 0x1389 0x1384 0x16f7 0x14ef 0x141b 0x13a5 0x1389 0x1384 0x16f4 0x14f3 0x141a 0x13a6 0x138a 0x1385 0x16f2 0x14f4 0x141a 0x13a7 0x138b 0x1385 0x16f1 0x14f0 0x1418 0x13a8 0x138c 0x1386 0x16f0 0x14ec 0x1417 0x13a9 0x138d 0x1387 0x16e3 0x14ec 0x1418 0x13ab 0x138f 0x1388 0x16bc 0x14ed 0x141b 0x13ae 0x1390 0x1389 0x16ae 0x14ef 0x141d 0x13b0 0x1392 0x138a 0x16ed 0x14fa 0x141d 0x13b2 0x1393 0x138c 0x1730 0x1507 0x141d 0x13b5 0x1395 0x138e 0x1704 0x1511 0x142a 0x13ba 0x1398 0x1390 0x1680 0x1519 0x1442 0x13c2 0x139d 0x1392 0x1641 0x1513 0x1446 0x13c5 0x13a0 0x1393 0x162f 0x14d0 0x1434 0x13c6 0x13a1 0x1395 0x1627 0x149b 0x1424 0x13c8 0x13a3 0x1398 0x1625 0x14a3 0x141f 0x13cf 0x13a9 0x139c 0x1624 0x14b1 0x141a 0x13da 0x13af 0x13a1 0x1621 0x14b2 0x1412 0x13d9 0x13ae 0x13a1 0x161a 0x14a6 0x1403 0x13c2 0x13a6 0x139d 0x1611 0x149b 0x13f9 0x13b0 0x139c 0x1397 0x1603 0x1496 0x13f4 0x13a7 0x1392 0x138e 0x15f5 0x1491 0x13f1 0x13a2 0x138a 0x1386 0x15f5 0x148d 0x13f1 0x13a2 0x138a 0x1385 0x1606 0x148a 0x13f1 0x13a3 0x138a 0x1385 0x161b 0x1486 0x13f1 0x13a4 0x138b 0x1386 0x1630 0x1482 0x13f3 0x13a5 0x138d 0x1387 0x1649 0x1480 0x13f4 0x13a7 0x138f 0x138a 0x1667 0x1483 0x13f3 0x13aa 0x1391 0x138c 0x168b 0x148e 0x13f1 0x13ad 0x1394 0x138e 0x16b3 0x149c 0x13f0 0x13af 0x1397 0x1391 0x16e0 0x14ad 0x13f1 0x13b0 0x139a 0x1395 0x1710 0x14c2 0x13f2 0x13b1 0x139c 0x1397 0x1741 0x14db 0x13f6 0x13b1 0x1399 0x1394 0x1775 0x14fa 0x13fd 0x13b0 0x1393 0x138c 0x17a6 0x151d 0x1405 0x13ae 0x138f 0x1389 0x17d3 0x1547 0x140d 0x13ac 0x138d 0x1388 0x17ff 0x1572 0x1417 0x13ab 0x138c 0x1387 0x1826 0x1599 0x1420 0x13ad 0x138f 0x138a 0x184b 0x15c2 0x142a 0x13b1 0x1391 0x138c 0x186e 0x15f1 0x1437 0x13b2 0x1390 0x138b 0x1890 0x1622 0x1441 0x13b3 0x1390 0x138a 0x1868 0x1602 0x142e 0x13ac 0x138a 0x1384 0x18a1 0x1650 0x1444 0x13b3 0x138f 0x1389 0x18d2 0x1683 0x1455 0x13b9 0x1393 0x138e 0x1907 0x16c3 0x1469 0x13bf 0x1399 0x1395 0x193e 0x1707 0x1481 0x13c9 0x13a1 0x139d 0x197f 0x175b 0x149c 0x13d2 0x13a6 0x139e 0x19be 0x17aa 0x14b1 0x13d1 0x139a 0x1392 0x1a0b 0x17f4 0x14c1 0x13ca 0x1396 0x138e 0x1b29 0x186f 0x14f6 0x13d4 0x1399 0x1391 0x1cd1 0x196d 0x154b 0x13e6 0x13a2 0x1398 0x1cd1 0x196d 0x154b 0x13e6 0x13a2 0x1398 0x1cd1 0x196d 0x154b 0x13e6 0x13a2 0x1398>` | `00001701000014d30000141a000013a40000138900001384000016fe000014df0000141b000013a40000138900001384000016fa000014e80000141b000013a50000138900001384000016f7000014ef0000141b000013a50000138900001384000016f4000014f30000141a000013a60000138a00001385000016f2000014f40000141a000013a70000138b00001385000016f1000014f000001418000013a80000138c00001386000016f0000014ec00001417000013a90000138d00001387000016e3000014ec00001418000013ab0000138f00001388000016bc000014ed0000141b000013ae0000139000001389000016ae000014ef0000141d000013b0000013920000138a000016ed000014fa0000141d000013b2000013930000138c00001730000015070000141d000013b5000013950000138e00001704000015110000142a000013ba0000139800001390000016800000151900001442000013c20000139d00001392000016410000151300001446000013c5000013a0000013930000162f000014d000001434000013c6000013a100001395000016270000149b00001424000013c8000013a30000139800001625000014a30000141f000013cf000013a90000139c00001624000014b10000141a000013da000013af000013a100001621000014b200001412000013d9000013ae000013a10000161a000014a600001403000013c2000013a60000139d000016110000149b000013f9000013b00000139c000013970000160300001496000013f4000013a7000013920000138e000015f500001491000013f1000013a20000138a00001386000015f50000148d000013f1000013a20000138a00001385000016060000148a000013f1000013a30000138a000013850000161b00001486000013f1000013a40000138b000013860000163000001482000013f3000013a50000138d000013870000164900001480000013f4000013a70000138f0000138a0000166700001483000013f3000013aa000013910000138c0000168b0000148e000013f1000013ad000013940000138e000016b30000149c000013f0000013af0000139700001391000016e0000014ad000013f1000013b00000139a0000139500001710000014c2000013f2000013b10000139c0000139700001741000014db000013f6000013b1000013990000139400001775000014fa000013fd000013b0000013930000138c000017a60000151d00001405000013ae0000138f00001389000017d3000015470000140d000013ac0000138d00001388000017ff0000157200001417000013ab0000138c00001387000018260000159900001420000013ad0000138f0000138a0000184b000015c20000142a000013b1000013910000138c0000186e000015f100001437000013b2000013900000138b000018900000162200001441000013b3000013900000138a00001868000016020000142e000013ac0000138a00001384000018a10000165000001444000013b30000138f00001389000018d20000168300001455000013b9000013930000138e00001907000016c300001469000013bf00001399000013950000193e0000170700001481000013c9000013a10000139d0000197f0000175b0000149c000013d2000013a60000139e000019be000017aa000014b1000013d10000139a0000139200001a0b000017f4000014c1000013ca000013960000138e00001b290000186f000014f6000013d4000013990000139100001cd10000196d0000154b000013e6000013a20000139800001cd10000196d0000154b000013e6000013a20000139800001cd10000196d0000154b000013e6000013a200001398` | — |
