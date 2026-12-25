# Pogo and dock routing

[Lenovo's family parts catalog](https://pcsupport.lenovo.com/us/en/products/tablets/m-series-tablets/tab-m10-hd/za52/parts) identifies TB-X505 Pogo-Pin FPC, assembly 6680AA000170, FRU 5F78C14579. The [family specification](https://psref.lenovo.com/syspool/Sys/PDF/Lenovo_Tablets/Tab_M10/Tab_M10_Spec.html) lists a two-point pogo connector. This establishes a documented family connector assembly, not this unit's charger path.

| Required fact | Result |
| --- | --- |
| Tablet pogo input voltage and polarity | UNKNOWN |
| Connector pin numbers / power net names | UNKNOWN |
| Protection IC and OV/UV behavior | UNKNOWN |
| Mux / ideal diode / load switch | UNKNOWN |
| Independent current limiter and sense | UNKNOWN |
| Feeds PMI632, SMB1355 or another rail | UNKNOWN |
| Bypasses USB limiting path | UNKNOWN |
| USB + pogo electrical coexistence | UNKNOWN |
| Hardware priority / arbitration / backfeed prevention | UNKNOWN |

The preserved ro.build.dock_enable=1, pogo-state GPIO90, pogo-enable GPIO130 and OVP GPIO25 do not fill these electrical blanks. The prior 1.5 A pogo and 2 A THUB policies are intended software classifications, not proof of independent source limiting or an interlock. Both-present classification is not a physical mutual-exclusion guarantee.

A dock adapter's rating cannot be transferred to the pogo pins without tracing the dock's conversion and tablet input network. No dock voltage is assumed. Neither electrical coexistence nor exclusion can be asserted from the available evidence.
