# USB routing

Connector VBUS pin/net, protection IC/refdes, input switch/mux, current-sense path, PMI632 input pin, SMB1355 branch and any independent input limiter remain UNKNOWN for this exact PCB.

Preserved S001149 software requests USB ICL = 2 A through SMB5. The prior audit also retains alternate/default 3 A and sentinel paths. These are software facts; no new board evidence changes them. No exact-board schematic confirms which physical input the programmed ICL limits or whether another branch bypasses it.

Is 2 A a physical USB-source ceiling? **Not established.** Is it a software policy ceiling? **Yes, a preserved stock policy value**, whose comprehensive enforcement was already disproved in the audited donor paths. Which hardware block enforces the complete source ceiling? **UNKNOWN**; PMI632 is a software-controlled candidate, but all branches have not been traced.

The [manufacturer specification](https://psref.lenovo.com/syspool/Sys/PDF/Lenovo_Tablets/Tab_M10/Tab_M10_Spec.html) lists a 5V/2A adapter for this family. Adapter rated output, USB input current and battery charging current are distinct quantities. This does not prove a tablet hardware clamp at 2 A, guaranteed source behavior under overload, or a 2 A total battery-current bound.

Needed circuit evidence: connector/FPC VBUS pin to protection/switch, sense element and each charger VIN, including any branch shared with pogo and the state/limit control of each switch. USB state GPIO86 and OTG GPIO94 remain software labels until matched to nets.
