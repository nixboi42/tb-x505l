# API compatibility against the preserved 7.1.3 source

Current headers and providers were read from the local 7.1.3 tree, not guessed from generic upstream version numbers. Exact shipped-source equivalence remains unproven. The key header evidence is include/linux/power_supply.h, alarmtimer.h, pm_wakeup.h, device/class.h, platform_device.h, regulator/driver.h, iio/consumer.h, nvmem-consumer.h, extcon-provider.h, thermal.h and include/soc/qcom/qcom-spmi-pmic.h under source/current/.

| API | Donor form | Current form | Classification | Required adaptation |
| --- | --- | --- | --- | --- |
| power_supply_desc | same core callbacks; mutable property array; BMS/vendor enum/type | const property array; standard properties; no BMS/vendor enum members | PRESENT_API_DIFFERENT | Keep callback semantics and checked standard mappings; local typed bridge for private control/status. Do not append59 global enum values. |
| power_supply_config | .of_node | .fwnode, .drv_data, .attr_grp | PRESENT_API_DIFFERENT | Use .fwnode=dev_fwnode(dev) or of_fwnode_handle(node); keep drv_data and dependencies explicit. |
| power_supply_register / devm_power_supply_register | (dev,desc,cfg) | same three-argument forms | PRESENT_COMPATIBLE | Adapt config/type/property data, retain error handling; register no writable charger controls during observation. |
| power_supply_get_property / set_property | same signatures, many private PSP values | same signatures, restricted standard PSP enum | PRESENT_API_DIFFERENT | Use standard values where semantics coincide; typed per-device ops for all private callbacks; no fabricated casts. |
| power_supply_changed / get_drvdata | same core calls | same core calls | PRESENT_COMPATIBLE | Retain notifications after initialization; cancellation/lifetime audit for asynchronous callers. |
| get_by_name / power_supply_put | global bms/battery/main naming and cached refs | same API, references need balanced put | PRESENT_API_DIFFERENT | Explicit fwnode association/typed bridge, deferred probe and reference release; one battery owner. |
| regmap / SPMI | parent regmap; bulk/raw/update/secure writes | same generic APIs and MFD bus regmap | PRESENT_COMPATIBLE | Reuse parent; verify USID2/base/width/secure-unlock and negative-current byte order; prohibit unintended writes in observer. |
| PMIC revid | get_revid_data(phandle), pmic_subtype/rev4... | qcom_pmic_get(dev), subtype/major/minor/rev2/fab_id | PRESENT_API_DIFFERENT | Use include/soc/qcom/qcom-spmi-pmic.h; audit errata-field mapping and rejected revisions. |
| devm_request_threaded_irq | name lookup via OF children; NULL primary, threaded handlers | same API / IRQ domains | PRESENT_COMPATIBLE | Exact name/tuple/trigger/wake mapping, threaded context; new disabled observer must not run changing status handlers. |
| ADC/IIO | qpnp_get_vadc, qpnp_vadc_result(raw+physical), channel enums | devm_iio_channel_get/read_channel_processed; current ADC5 processed-only | PRESENT_API_DIFFERENT | Add bounded raw/30k ADC5 support then a unit-explicit adapter; do not double-scale UV or substitute generic temperature. |
| nvmem/SDAM | qg-sdam global raw parent regmap | devm_nvmem_device_get/nvmem_device_read/write, qcom-spmi-sdam provider | PRESENT_API_DIFFERENT | Peripheral-relative offsets, exact layout/endianness, no duplicated owner; defer until provider and size verified. |
| thermal | SYSTEM_TEMP_LEVEL vendor property + FB/call policy; #cooling-cells | thermal_cooling_device_ops + explicit registration / existing thermal subsystem | PRESENT_API_DIFFERENT | Map levels exactly to existing vote callback; #cooling-cells alone does not register cooling. Preserve external policy and never drop active limits on display events. |
| extcon | devm allocate/register + sync USB/USB_HOST notifications | same APIs declared in extcon-provider.h | PRESENT_API_DIFFERENT | Include provider header; one extcon/role owner; retain orientation/state gating appropriate to actual connector. |
| USB role / Type-C | vendor power_supply TYPEC/PD/DP_DM, USB PHY globals | usb_role_switch/typec/TCPM infrastructure | PRESENT_API_DIFFERENT | Device-scoped adapter for actual board connector/pogo/ID routing; no duplicate VBUS or enabling PD/HVDCP. |
| regulators | devm_regulator_register(dev,desc,cfg) | same three arguments | PRESENT_COMPATIBLE | Keep supplied device/OF/fwnode config, constraints and regulator references; non-devm old register form would need separate audit if introduced. |
| GPIO | of_get_named_gpio/integer GPIO/private USB globals | legacy access still available; preferred descriptor APIs | PRESENT_API_DIFFERENT | Explicit migration for singular qcom,...-gpio names and active flags; descriptor retrieval must honor actual legacy property or documented binding rename. |
| workqueues | INIT_WORK/DELAYED_WORK, schedule/cancel | same base APIs | PRESENT_COMPATIBLE | Cancel every work/timer and unregister notifier before freeing state; no stub callbacks; fix donor incomplete unwind. |
| alarmtimer | enum alarmtimer_restart callback returns ALARMTIMER_NORESTART | void callback(struct alarm *,ktime_t) | PRESENT_API_DIFFERENT | Convert callback signature/returns and explicit rearming; keep atomic callback non-sleeping and election work deferred. |
| wakeup_source | wakeup_source_register(name) | wakeup_source_register(dev,name) | PRESENT_API_DIFFERENT | Pass owning device, balance registration/pm_stay_awake/relax, preserve deferred work wake intervals. |
| pm_runtime / system PM | no direct runtime-PM calls in selected core; suspend/noirq/shutdown perform QG/SMB work | PM runtime infrastructure and dev_pm_ops available | PRESENT_COMPATIBLE | Do not invent runtime suspend policy or IO in atomic/noirq context; audit system callbacks and all writes under inhibit/observation modes. |
| class_create / platform remove | class_create(THIS_MODULE,name); remove returns int | class_create(name); platform remove returns void | PRESENT_API_DIFFERENT | Change signatures and error unwinds; maintain char-device teardown ordering. |
| string/sysfs/module plumbing | strlcpy; stock private globals often lack exports; THERMAL_CONFIG_FB | strscpy; module symbol/namespaces and current fb notifications differ | PRESENT_API_DIFFERENT | Use bounds-correct string helper; explicit namespace exports; isolate UI hooks and fix uninitialized thermalcall return. |
| Profile selector/LUT | of_batterydata_get_best_profile + QG table ioctl/interpolation | no equivalent current private parser | MISSING_MAJOR | Import used selection/math intact behind per-device immutable profile state; validate dimensions/signed legends/null results; retain exact data. |

**86 distinct power_supply property tokens are used by selected stack C files;59 are absent from the current power_supply.h.** Core get/set callbacks being recognizable does not make these property semantics compatible. Per-device typed operations should carry profile readiness/ID, recharge/SW-JEITA state, disable reasons, detection state and thermal levels internally; expose standard units/attributes where they mean the same thing. Existing power_supply extensions do not make arbitrary out-of-range vendor enum IDs safe. No full core header/sysfs replacement is proposed.

## Every referenced power_supply property

| Property | Current 7.1.3 status | Sample donor references (all in JSON) |
| --- | --- | --- |
| `POWER_SUPPLY_PROP_BATTERY_CHARGING_ENABLED` | STOCK_PRIVATE / absent | `qpnp-smb5.c:1318`, `qpnp-smb5.c:1417`, `qpnp-smb5.c:1549`, `qpnp-smb5.c:1659` |
| `POWER_SUPPLY_PROP_BATTERY_TYPE` | STOCK_PRIVATE / absent | `qpnp-qg.c:1746`, `qpnp-qg.c:1838` |
| `POWER_SUPPLY_PROP_BATT_FULL_CURRENT` | STOCK_PRIVATE / absent | `qpnp-qg.c:1755`, `qpnp-qg.c:1841` |
| `POWER_SUPPLY_PROP_BATT_PROFILE_VERSION` | STOCK_PRIVATE / absent | `qpnp-qg.c:1758`, `qpnp-qg.c:1842` |
| `POWER_SUPPLY_PROP_BOOST_CURRENT` | STOCK_PRIVATE / absent | `qpnp-smb5.c:677`, `qpnp-smb5.c:766`, `qpnp-smb5.c:890` |
| `POWER_SUPPLY_PROP_BUCK_FREQ` | STOCK_PRIVATE / absent | `smb5-lib.c:493` |
| `POWER_SUPPLY_PROP_CAPACITY` | PRESENT_API_DIFFERENT (standard entry exists) | `step-chg-jeita.c:271`, `smb5-lib.c:1557`, `qpnp-smb5.c:1323`, `qpnp-smb5.c:1424` |
| `POWER_SUPPLY_PROP_CHARGE_CONTROL_LIMIT` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-smb5.c:1340`, `qpnp-smb5.c:1341`, `qpnp-smb5.c:1432`, `qpnp-smb5.c:1435` |
| `POWER_SUPPLY_PROP_CHARGE_CONTROL_LIMIT_MAX` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-smb5.c:1340`, `qpnp-smb5.c:1435` |
| `POWER_SUPPLY_PROP_CHARGE_COUNTER` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-smb5.c:1342`, `qpnp-smb5.c:1495`, `qpnp-smb5.c:1497`, `qpnp-qg.c:1761` |
| `POWER_SUPPLY_PROP_CHARGE_DONE` | STOCK_PRIVATE / absent | `qpnp-smb5.c:1334`, `qpnp-smb5.c:1472`, `qpnp-qg.c:2156` |
| `POWER_SUPPLY_PROP_CHARGE_FULL` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-smb5.c:1345`, `qpnp-smb5.c:1506`, `qpnp-smb5.c:1508`, `qpnp-qg.c:1589` |
| `POWER_SUPPLY_PROP_CHARGE_FULL_DESIGN` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-qg.c:1772`, `qpnp-qg.c:1846` |
| `POWER_SUPPLY_PROP_CHARGE_TERM_CURRENT` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-smb5.c:1329`, `qpnp-smb5.c:1463`, `qpnp-qg.c:238` |
| `POWER_SUPPLY_PROP_CHARGE_TYPE` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-smb5.c:1322`, `qpnp-smb5.c:1421`, `battery.c:550`, `battery.c:1026` |
| `POWER_SUPPLY_PROP_CHARGING_ENABLED` | STOCK_PRIVATE / absent | `qg-util.c:292`, `qpnp-smb5.c:1348`, `qpnp-smb5.c:1514`, `qpnp-smb5.c:1619` |
| `POWER_SUPPLY_PROP_CONNECTOR_TYPE` | STOCK_PRIVATE / absent | `qpnp-smb5.c:686`, `qpnp-smb5.c:797` |
| `POWER_SUPPLY_PROP_CONSTANT_CHARGE_CURRENT_MAX` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-smb5.c:1063`, `qpnp-smb5.c:1085`, `qpnp-smb5.c:1136`, `qpnp-smb5.c:1328` |
| `POWER_SUPPLY_PROP_CTM_CURRENT_MAX` | STOCK_PRIVATE / absent | `qpnp-smb5.c:679`, `qpnp-smb5.c:778`, `qpnp-smb5.c:893`, `qpnp-smb5.c:922` |
| `POWER_SUPPLY_PROP_CURRENT_MAX` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-smb5.c:669`, `qpnp-smb5.c:733`, `qpnp-smb5.c:966`, `qpnp-smb5.c:996` |
| `POWER_SUPPLY_PROP_CURRENT_NOW` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-smb5.c:1327`, `qpnp-smb5.c:1455`, `qpnp-smb5.c:1457`, `qpnp-qg.c:1705` |
| `POWER_SUPPLY_PROP_CYCLE_COUNT` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-smb5.c:1343`, `qpnp-smb5.c:1499`, `qpnp-smb5.c:1501`, `qpnp-qg.c:1777` |
| `POWER_SUPPLY_PROP_CYCLE_COUNTS` | STOCK_PRIVATE / absent | `qpnp-qg.c:1777`, `qpnp-qg.c:1844` |
| `POWER_SUPPLY_PROP_DEBUG_BATTERY` | STOCK_PRIVATE / absent | `smb5-lib.c:943`, `qpnp-qg.c:210`, `qpnp-qg.c:1729`, `qpnp-qg.c:1837` |
| `POWER_SUPPLY_PROP_DIE_HEALTH` | STOCK_PRIVATE / absent | `qpnp-smb5.c:1337`, `qpnp-smb5.c:1483`, `qpnp-smb5.c:1603`, `qpnp-smb5.c:1658` |
| `POWER_SUPPLY_PROP_DP_DM` | STOCK_PRIVATE / absent | `qpnp-smb5.c:1339`, `qpnp-smb5.c:1489`, `qpnp-smb5.c:1596`, `qpnp-smb5.c:1653` |
| `POWER_SUPPLY_PROP_ESR_ACTUAL` | STOCK_PRIVATE / absent | `qpnp-qg.c:1676`, `qpnp-qg.c:1791`, `qpnp-qg.c:1815`, `qpnp-qg.c:1849` |
| `POWER_SUPPLY_PROP_ESR_NOMINAL` | STOCK_PRIVATE / absent | `qpnp-qg.c:1679`, `qpnp-qg.c:1795`, `qpnp-qg.c:1816`, `qpnp-qg.c:1850` |
| `POWER_SUPPLY_PROP_FCC_DELTA` | STOCK_PRIVATE / absent | `qpnp-smb5.c:1067`, `qpnp-smb5.c:1098`, `battery.c:429` |
| `POWER_SUPPLY_PROP_FCC_STEPPER_ENABLE` | STOCK_PRIVATE / absent | `qpnp-smb5.c:1346`, `qpnp-smb5.c:1510`, `battery.c:994` |
| `POWER_SUPPLY_PROP_FLASH_ACTIVE` | STOCK_PRIVATE / absent | `qpnp-smb5.c:1069`, `qpnp-smb5.c:1104`, `qpnp-smb5.c:1142` |
| `POWER_SUPPLY_PROP_FLASH_TRIGGER` | STOCK_PRIVATE / absent | `qpnp-smb5.c:1070`, `qpnp-smb5.c:1107` |
| `POWER_SUPPLY_PROP_HEALTH` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-smb5.c:1320`, `qpnp-smb5.c:1408`, `qpnp-qg.c:1874` |
| `POWER_SUPPLY_PROP_HVDCP_OPTI_ALLOWED` | STOCK_PRIVATE / absent | `qpnp-smb5.c:691`, `qpnp-smb5.c:822` |
| `POWER_SUPPLY_PROP_HW_CURRENT_MAX` | STOCK_PRIVATE / absent | `smb5-lib.c:2015`, `qpnp-smb5.c:680`, `qpnp-smb5.c:781`, `battery.c:171` |
| `POWER_SUPPLY_PROP_INPUT_CURRENT_LIMITED` | STOCK_PRIVATE / absent | `qpnp-smb5.c:1324`, `qpnp-smb5.c:1438`, `qpnp-smb5.c:1600`, `qpnp-smb5.c:1655` |
| `POWER_SUPPLY_PROP_INPUT_CURRENT_NOW` | STOCK_PRIVATE / absent | `smb5-lib.c:3207`, `qpnp-smb5.c:676`, `qpnp-smb5.c:809` |
| `POWER_SUPPLY_PROP_INPUT_CURRENT_SETTLED` | STOCK_PRIVATE / absent | `qpnp-smb5.c:675`, `qpnp-smb5.c:763`, `qpnp-smb5.c:1065`, `qpnp-smb5.c:1092` |
| `POWER_SUPPLY_PROP_INPUT_SUSPEND` | STOCK_PRIVATE / absent | `qpnp-smb5.c:1214`, `qpnp-smb5.c:1229`, `qpnp-smb5.c:1260`, `qpnp-smb5.c:1317` |
| `POWER_SUPPLY_PROP_INPUT_VOLTAGE_SETTLED` | STOCK_PRIVATE / absent | `qpnp-smb5.c:1066`, `qpnp-smb5.c:1095`, `battery.c:446` |
| `POWER_SUPPLY_PROP_MIN_ICL` | STOCK_PRIVATE / absent | `battery.c:1279` |
| `POWER_SUPPLY_PROP_MOISTURE_DETECTED` | STOCK_PRIVATE / absent | `qpnp-smb5.c:693`, `qpnp-smb5.c:832` |
| `POWER_SUPPLY_PROP_ONLINE` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-smb5.c:667`, `qpnp-smb5.c:709`, `qpnp-smb5.c:964`, `qpnp-smb5.c:981` |
| `POWER_SUPPLY_PROP_PARALLEL_BATFET_MODE` | STOCK_PRIVATE / absent | `battery.c:1270` |
| `POWER_SUPPLY_PROP_PARALLEL_DISABLE` | STOCK_PRIVATE / absent | `qpnp-smb5.c:1335`, `qpnp-smb5.c:1475`, `qpnp-smb5.c:1558`, `qpnp-smb5.c:1652` |
| `POWER_SUPPLY_PROP_PARALLEL_FCC_MAX` | STOCK_PRIVATE / absent | `battery.c:1285` |
| `POWER_SUPPLY_PROP_PARALLEL_MODE` | STOCK_PRIVATE / absent | `battery.c:1242` |
| `POWER_SUPPLY_PROP_PD_ACTIVE` | STOCK_PRIVATE / absent | `qpnp-smb5.c:674`, `qpnp-smb5.c:760`, `qpnp-smb5.c:881` |
| `POWER_SUPPLY_PROP_PD_CURRENT_MAX` | STOCK_PRIVATE / absent | `qpnp-smb5.c:668`, `qpnp-smb5.c:730`, `qpnp-smb5.c:858` |
| `POWER_SUPPLY_PROP_PD_IN_HARD_RESET` | STOCK_PRIVATE / absent | `qpnp-smb5.c:769`, `qpnp-smb5.c:884` |
| `POWER_SUPPLY_PROP_PD_USB_SUSPEND_SUPPORTED` | STOCK_PRIVATE / absent | `qpnp-smb5.c:772`, `qpnp-smb5.c:887` |
| `POWER_SUPPLY_PROP_PD_VOLTAGE_MAX` | STOCK_PRIVATE / absent | `qpnp-smb5.c:683`, `qpnp-smb5.c:787`, `qpnp-smb5.c:900` |
| `POWER_SUPPLY_PROP_PD_VOLTAGE_MIN` | STOCK_PRIVATE / absent | `qpnp-smb5.c:684`, `qpnp-smb5.c:790`, `qpnp-smb5.c:903` |
| `POWER_SUPPLY_PROP_PE_START` | STOCK_PRIVATE / absent | `qpnp-smb5.c:678`, `qpnp-smb5.c:775` |
| `POWER_SUPPLY_PROP_PRESENT` | PRESENT_API_DIFFERENT (standard entry exists) | `qg-util.c:269`, `step-chg-jeita.c:622`, `step-chg-jeita.c:681`, `qpnp-smb5.c:666` |
| `POWER_SUPPLY_PROP_PR_SWAP` | STOCK_PRIVATE / absent | `qpnp-smb5.c:682`, `qpnp-smb5.c:784`, `qpnp-smb5.c:897` |
| `POWER_SUPPLY_PROP_QC_OPTI_DISABLE` | STOCK_PRIVATE / absent | `qpnp-smb5.c:692`, `qpnp-smb5.c:825` |
| `POWER_SUPPLY_PROP_REAL_TYPE` | STOCK_PRIVATE / absent | `qpnp-smb5.c:681`, `qpnp-smb5.c:739`, `qpnp-smb5.c:862`, `qpnp-smb5.c:1217` |
| `POWER_SUPPLY_PROP_RECHARGE_SOC` | STOCK_PRIVATE / absent | `qpnp-smb5.c:1344`, `qpnp-smb5.c:1503`, `qpnp-smb5.c:1607`, `qpnp-qg.c:1882` |
| `POWER_SUPPLY_PROP_RERUN_AICL` | STOCK_PRIVATE / absent | `qpnp-smb5.c:1338`, `qpnp-smb5.c:1492`, `qpnp-smb5.c:1593`, `qpnp-smb5.c:1654` |
| `POWER_SUPPLY_PROP_RESISTANCE` | STOCK_PRIVATE / absent | `step-chg-jeita.c:228`, `smb5-lib.c:4444`, `qpnp-qg.c:1726`, `qpnp-qg.c:1732` |
| `POWER_SUPPLY_PROP_RESISTANCE_CAPACITIVE` | STOCK_PRIVATE / absent | `qpnp-qg.c:1743`, `qpnp-qg.c:1836` |
| `POWER_SUPPLY_PROP_RESISTANCE_ID` | STOCK_PRIVATE / absent | `step-chg-jeita.c:228`, `smb5-lib.c:4444`, `qpnp-qg.c:1726`, `qpnp-qg.c:1833` |
| `POWER_SUPPLY_PROP_RESISTANCE_NOW` | STOCK_PRIVATE / absent | `qpnp-qg.c:1737`, `qpnp-qg.c:1834` |
| `POWER_SUPPLY_PROP_SCOPE` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-smb5.c:689`, `qpnp-smb5.c:800` |
| `POWER_SUPPLY_PROP_SDP_CURRENT_MAX` | STOCK_PRIVATE / absent | `qpnp-smb5.c:685`, `qpnp-smb5.c:793`, `qpnp-smb5.c:906` |
| `POWER_SUPPLY_PROP_SET_SHIP_MODE` | STOCK_PRIVATE / absent | `qpnp-smb5.c:1336`, `qpnp-smb5.c:1479`, `qpnp-smb5.c:1584`, `qpnp-smb5.c:1590` |
| `POWER_SUPPLY_PROP_SOC_REPORTING_READY` | STOCK_PRIVATE / absent | `qpnp-qg.c:1740`, `qpnp-qg.c:1835` |
| `POWER_SUPPLY_PROP_SOH` | STOCK_PRIVATE / absent | `qpnp-qg.c:1671`, `qpnp-qg.c:1799`, `qpnp-qg.c:1817`, `qpnp-qg.c:1851` |
| `POWER_SUPPLY_PROP_STATUS` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-smb5.c:1319`, `qpnp-smb5.c:1405`, `qpnp-smb5.c:1543`, `qpnp-smb5.c:1648` |
| `POWER_SUPPLY_PROP_STEP_CHARGING_ENABLED` | STOCK_PRIVATE / absent | `step-chg-jeita.c:450`, `qpnp-smb5.c:1332`, `qpnp-smb5.c:1441`, `qpnp-smb5.c:1565` |
| `POWER_SUPPLY_PROP_SW_JEITA_ENABLED` | STOCK_PRIVATE / absent | `step-chg-jeita.c:510`, `qpnp-smb5.c:1333`, `qpnp-smb5.c:1444`, `qpnp-smb5.c:1571` |
| `POWER_SUPPLY_PROP_SYSTEM_TEMP_LEVEL` | STOCK_PRIVATE / absent | `qpnp-smb5.c:1650` |
| `POWER_SUPPLY_PROP_TECHNOLOGY` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-smb5.c:1331`, `qpnp-smb5.c:1469` |
| `POWER_SUPPLY_PROP_TEMP` | PRESENT_API_DIFFERENT (standard entry exists) | `step-chg-jeita.c:782`, `step-chg-jeita.c:785`, `qpnp-smb5.c:1330`, `qpnp-smb5.c:1466` |
| `POWER_SUPPLY_PROP_TIME_TO_EMPTY_AVG` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-qg.c:1788`, `qpnp-qg.c:1848` |
| `POWER_SUPPLY_PROP_TIME_TO_FULL_AVG` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-qg.c:1785`, `qpnp-qg.c:1847` |
| `POWER_SUPPLY_PROP_TYPE` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-smb5.c:670`, `qpnp-smb5.c:671`, `qpnp-smb5.c:672`, `qpnp-smb5.c:673` |
| `POWER_SUPPLY_PROP_TYPEC_CC_ORIENTATION` | STOCK_PRIVATE / absent | `qpnp-smb5.c:673`, `qpnp-smb5.c:754` |
| `POWER_SUPPLY_PROP_TYPEC_MODE` | STOCK_PRIVATE / absent | `qpnp-smb5.c:671`, `qpnp-smb5.c:742` |
| `POWER_SUPPLY_PROP_TYPEC_POWER_ROLE` | STOCK_PRIVATE / absent | `qpnp-smb5.c:672`, `qpnp-smb5.c:748`, `qpnp-smb5.c:878` |
| `POWER_SUPPLY_PROP_VOLTAGE_MAX` | PRESENT_API_DIFFERENT (standard entry exists) | `step-chg-jeita.c:579`, `qpnp-smb5.c:687`, `qpnp-smb5.c:688`, `qpnp-smb5.c:724` |
| `POWER_SUPPLY_PROP_VOLTAGE_MAX_DESIGN` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-smb5.c:688`, `qpnp-smb5.c:727` |
| `POWER_SUPPLY_PROP_VOLTAGE_MIN` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-qg.c:1749`, `qpnp-qg.c:1839` |
| `POWER_SUPPLY_PROP_VOLTAGE_NOW` | PRESENT_API_DIFFERENT (standard entry exists) | `step-chg-jeita.c:591`, `step-chg-jeita.c:771`, `smb5-lib.c:1727`, `smb5-lib.c:3218` |
| `POWER_SUPPLY_PROP_VOLTAGE_OCV` | PRESENT_API_DIFFERENT (standard entry exists) | `qpnp-qg.c:1708`, `qpnp-qg.c:1829` |

Full refs are in raw/power-supply-property-inventory.json; sources defining private enums are preserved. Standard entry existence is not semantic equivalence: check signed current direction, TEMP deciC, USB type/capability, charge status and representable ranges. Current IIO ADC5 processed bat-ID looks like an IIO_TEMP label but returns voltage; use provider-specific unit proof. Stock unit conversions must be explicit and overflow-checked, not prematurely rewritten into new charging values.
