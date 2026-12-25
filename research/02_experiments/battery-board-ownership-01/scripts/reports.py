from pathlib import Path
import json,textwrap
R=Path(__file__).resolve().parents[1]; P=R.parents[1]
def write(name,text): (R/name).write_text(textwrap.dedent(text).strip()+'\n',encoding='utf-8')
halab='https://support.halabtech.com/index.php?a=downloads&b=file&id=641497'
schematic='https://support.halabtech.com/index.php?a=downloads&b=file&id=197858'
drive='https://firmwaredrive.com/index.php?a=downloads&b=file&id=60646'
fcc='https://fccid.io/O57TBX505F/Internal-Photos/Internal-photos-part-3-4255889'
pdf='https://fccid.io/m/07536747d39113f4197949b34d686b851b8da28aaef0c7753c4bb9eb9bf6e034.pdf'
parts='https://pcsupport.lenovo.com/us/en/products/tablets/m-series-tablets/tab-m10-hd/za52/parts'
psref='https://psref.lenovo.com/syspool/Sys/PDF/Lenovo_Tablets/Tab_M10/Tab_M10_Spec.html'
write('00-SUMMARY.md',f'''
# TB-X505X board ownership investigation

Primary classification: **MULTIPLE_BOARD_GAPS_REMAIN**. Resume gate: **CLOSED**.
Date: 2026-10-06. Documentary/static investigation only.

No electrical schematic, boardview or BOM contents were recovered for an exact or verified shared X505L/X505X PCB. The named [HalabTech repair package]({halab}) is listed as 1.53 GB, dated 2022-07-07 10:17:47; its ordinary download redirects to login. Its contents remain unknown. Two smaller schematic listings were also found, but their downloads require login or return 403. Filename and category do not establish authenticity, revision, or contents.

A public FCC photo PDF was recovered and inspected: Sporton EP912606, Rev. 01, issued 2019-04-25, report pages 79-98 of 208. It identifies **TB-X505F**, and page 81 shows **LLGM402 REV:B3-3 CA-F122B** and a readable **PMI632** package marking. Classification: SAME_FAMILY_BOARD, not a verified shared board. High confidence in the photographed family board identifier; no confidence sufficient to transfer its wiring or population to this tablet. See [PHOTO_CORRELATION.md](PHOTO_CORRELATION.md).

This unit's exact etched PCB number/revision remains UNKNOWN. Preserved stock software identifies LLG35003, lxf_p400_b01 and p400_pcb; these are not an observed etched PCB revision. A reseller's X505X assembly listing names 5B28C14718 / 6818AA000290, but does not prove this unit uses that assembly or map its charger nets.

| Requested result | Finding |
| --- | --- |
| USB physical route / independent limiter | UNKNOWN; stock 2 A is a software policy value, not proof of a board-level physical ceiling |
| Pogo physical route / input voltage / limiter | UNKNOWN; family pogo FPC exists in Lenovo's parts catalog |
| USB + pogo coexistence / arbitration | UNKNOWN |
| SMB1355 physical count | UNKNOWN: zero, one and two remain unexcluded |
| SMB1355 exact role and current contribution | UNKNOWN |
| Aggregate charge-current ownership | No validated formula; PMI632 FCC = 2 A does not establish <=2 A total |
| Secondary VOLTAGE_MAX | Prior software maps it to a battery-OV parameter; board/IC sense node and physical effect remain unverified; not a validated float-voltage control |
| Physical inhibit mechanism | Charge-enable and USB suspend are software candidates only; all-path physical effect and inherited-state handoff remain unproved |
| Inhibit acknowledgement | REGISTER_CONFIG_ACK_ONLY candidates; STRONG_PHYSICAL_ACK unavailable |
| Phase-05 failed obligations closed | **0 of 13**; all individually retained as STILL_OPEN |
| Eight board resume conditions closed | **0 of 8** |

All 6,286 files listed in the seven prior FILE_SHA256SUMS manifests verify unchanged. The Phase-B checkout remains clean at 30570021083af89e2deb4803f2d8d7eff1ca71cd, and its accepted build configuration hash matches Phase 05. No source audit, firmware extraction, kernel build, tablet access, DT change, charger write or deployment was performed.

**One next action:** obtain authorized copies of the TB-X505 circuit schematic, PCBA SBOM and motherboard CAD bundle for title-block and variant verification. [NEXT_ACTION.md](NEXT_ACTION.md) defines the acceptance evidence and the exact physical observation needed if records cannot establish this unit's identity.
''')
write('LOCAL_EVIDENCE.md','''
# Local evidence search

Searches began locally, before online recovery. Inventories are preserved in queries/project-files.txt (6,421 paths at initial capture) and queries/downloads-files.txt (170 paths). Project searches excluded .git and work/ssh-libs: the initial rg traversal encountered access-denied files in that unrelated dependency directory. This is a scoped search, not a claim to have read every file on the computer.

The Downloads tree contains the existing extracted TB-X505L_USR_S001149_2210181723_Q00015_ROW package, including firmware images and host flashing files. No locally named schematic, boardview, PDF, PCB CAD or BOM was found in the initial project/Downloads inventories. Existing flashing programs were not run. Existing firmware was not extracted again.

The four project ZIPs are prior evidence bundles: battery-bringup-01, battery-bringup-02, battery-driver-port-01 and battery-driver-port-02. Their central-directory entries were inspected, including document extensions and chip-level-repair/schematic/boardview/product/chip/charger/USB/pogo/dock keywords. No electrical drawing or board document was found. Matching charger names are preserved Linux sources, reports and stock artifacts. The expanded text reports were searched once for identity and repair-document references. See queries/local-archives-documents.json and queries/local-content-matches.txt.

A read-only WSL filename search under /home/user/tbx505x for PDF, BRD, BDV, RAR, schematic, boardview and chip-repair names returned no candidates (excluding .git). Kernel source bodies and firmware payloads were not re-audited. Prior artifact content already establishes software names and registers; it cannot replace circuit evidence.

Preserved exact stock image/build.prop identifies ro.build.lt.id=LLG35003 and ro.build.dock_enable=1. Prior evidence supplies lxf_p400_b01 and p400_pcb. These are search keys, not physical PCB revision proof.

scripts/local_inventory.py indexes the archives and verifies all seven prior FILE_SHA256SUMS manifests: 6,286 entries, zero missing files or mismatches. Other prior source/donor manifests use different roots and were not interpreted as output-folder manifests. Read-only git status was empty; HEAD and the accepted build .config matched Phase 05. See VERIFICATION.json.
''')
write('ONLINE_BOARD_SOURCES.md',f'''
# Online board sources and access results

Search date: 2026-10-06. Queries cover model names, the three exact stock identifiers, charger part numbers, pogo/dock, repair archives, and the newly observed LLGM402 board number. Raw web-tool results are preserved as raw/web-*.json; raw/download-*-receipt.json records actual HTTP responses, redirects, bytes and SHA-256 values. queries/online-search-log.json records the query terms. Cached search metadata can differ from live pages; live download receipts take precedence for access status.

| Candidate | Listing metadata | Access / inspected content | Authority decision |
| --- | --- | --- | --- |
| [HalabTech TB-X505X Chip Level Repair.zip]({halab}) | 1.53 GB; 2022-07-07 10:17:47 | Detail HTML saved. Download c=download&id=641497 redirects to login. No archive listing/content recovered. | UNKNOWN until contents and PCB variant are inspected |
| [HalabTech TB-X505 SCHEMATICS RAR]({schematic}) | 3.00 MB; 2019-11-27 21:44:42 | Detail HTML saved; download redirects to login. | UNKNOWN; X505 family filename only |
| [FirmwareDrive schematic ZIP]({drive}) | 2.60 MB; 2024-03-29 17:38:28 | Download redirects to login and returns HTTP 403. | UNKNOWN; no file retrieved |
| [EasyFirmware circuit ZIP listing](https://forum.imeisource.com/threads/lenovo_tb-x505_circuit_schematic-zip-easy-firmware-update.90617/post-242199) | 1.91 MB; 2022-04-22 21:36 | Cached announcement only; live forum URL redirects to unrelated home page. Direct public EasyFirmware search failed TLS issuer verification. | UNKNOWN |
| [EasyFirmware PCBA_SBOM ZIP listing](https://forum.imeisource.com/threads/lenovo_tb-x505_pcba_sbom-zip-easy-firmware-update.90625/post-242207) | 43.62 KB; 2022-04-22 21:36 | Cached announcement only; no BOM recovered. | UNKNOWN |
| [EasyFirmware MB_CAD ZIP listing](https://forum.imeisource.com/threads/lenovo_tb-x505_mb_cad-zip-easy-firmware-update.90624/post-242206) | 165.85 KB; 2022-04-22 21:36 | Cached announcement only; no CAD recovered. | UNKNOWN |
| EasyFirmware block diagram / exploded view | 742.20 KB / 488.24 KB; 2022-04-22 21:36 | Cached announcements, not inspected diagrams. | UNKNOWN |
| [FCC internal photographs]({fcc}) | Submission 4255889; EP912606 Rev. 01; 2019-04-25 | PDF recovered at the public content-addressed URL, hash matches published hash; all 20 pages indexed and visually reviewed. | SAME_FAMILY_BOARD, TB-X505F |
| [Lenovo parts catalog]({parts}) | X505 F/L/X family; pogo FPC 5F78C14579 / 6680AA000170 | Public catalog identifies replacement assemblies. Its Schematic tab is a parts diagram, not circuit nets. | SAME_FAMILY_BOARD catalog, not exact population proof |
| [Lenovo PSREF]({psref}) | Tab M10 family; updated 2022-12-21 | Public manufacturer specifications: pogo connector and 5V/2A adapter options; no charger circuit. | SAME_FAMILY_BOARD specification |
| [X505X mainboard reseller](https://www.ipc-computer.de/notebook-ersatzteile/mainboards/mainboard-5b28c14718-145210140) | 5B28C14718 / 6818AA000290, X505X 2+32G | Cached descriptive listing; not a photographed/revision-matched BOM for this unit. | UNKNOWN physical match |
| [X505X used board photos](https://www.ebay.com/itm/133574674093) | Seller labels it X505X | Page fetch 403. Image/browser inspection could not be completed: CUA initialization failed before creating a tab. | UNKNOWN; no visual claim made |

No mirror yielding exact/shared-board schematic, boardview or BOM contents was found by these queries. This is a search outcome, not a claim that no such document exists. The P400 laptop LA-9601P material is an unrelated Intel notebook; generic Snapdragon reference designs, X605/X606/X705 models and marketing compatibility lists were rejected as routing proof.

FCC family exhibit metadata also lists schematic and parts-list entries as metadata-only, without publicly recovered circuit contents. No access restriction was bypassed; no login, subscription, account creation, contact or purchase occurred. Shell network was initially blocked, then public-document retrieval succeeded with approved network access. Source-site login/403 failures remained.

Recovered PDF: documents/fccid-public-pdf-candidate.pdf, **6,018,601 bytes**, SHA-256 **07536747d39113f4197949b34d686b851b8da28aaef0c7753c4bb9eb9bf6e034**. The HTML metadata advertised 6,013,631 bytes; the actual recovered size differs, while the hash matches. Preserve the actual bytes and receipt rather than rewriting that discrepancy.
''')
write('BOARD_IDENTITY.md','''
# Board identity and variant boundaries

| Evidence object | Model / product | PCB number / revision | WWAN/WLAN | Date / revision | Classification |
| --- | --- | --- | --- | --- | --- |
| This tablet, prior stock artifacts | TB-X505X; LLG35003; lxf_p400_b01; p400_pcb | Etched PCB number/revision UNKNOWN | Stock LTE identity | S001149, 2022-10-18; software build revision | UNKNOWN physical board match |
| FCC photo report pages 79-98 | Lenovo TB-X505F | Page 81: LLGM402 REV:B3-3 CA-F122B; visible marking 1903 4-1 | WLAN model on page headers | EP912606 Rev. 01, 2019-04-25 | SAME_FAMILY_BOARD |
| HalabTech X505X repair package | Listing says TB-X505X | UNKNOWN; contents unavailable | UNKNOWN from archive contents | Listing 2022-07-07; board document date UNKNOWN | UNKNOWN |
| HalabTech / FirmwareDrive X505 schematics | Listing says TB-X505 | UNKNOWN | UNKNOWN | Listing 2019-11-27 / 2024-03-29; document dates UNKNOWN | UNKNOWN |
| EasyFirmware schematic, BOM, CAD | Listing says TB-X505 | UNKNOWN | UNKNOWN | Listing 2022-04-22; document dates UNKNOWN | UNKNOWN |
| Manufacturer family parts catalog / PSREF | X505F/L/X family | Assembly catalog, no revision-matched PCB identity | Mixed variants | Family catalog/specification | SAME_FAMILY_BOARD |
| X505X reseller assembly | TB-X505X, 2+32G, 5B28C14718 / 6818AA000290 | Assembly identifier; etched PCB/revision UNKNOWN | Seller model label implies LTE, not independently inspected | UNKNOWN board date | UNKNOWN |
| Newegg LLGM402 compatible-board advertisement | F/L/X compatibility claim; 11AA001311; 5B28C14563/564 | LLGM402; revision UNKNOWN in text | Mixed marketing fit list | Listing metadata only | SAME_FAMILY_BOARD claim; shared routing unproved |

No candidate qualifies as EXACT_TB_X505X_BOARD or SHARED_X505L_X505X_BOARD for this unit's safety-critical routing. In particular, a common outline, processor, connector fit, kernel configuration or compatibility advertisement does not establish equal power nets or equal populated options. LLGM402 is a newly recovered family silkscreen identifier, not a replacement for this unit's unresolved PCB identity.

The 1903 4-1 silkscreen is transcribed without decoding it as a manufacturing date. The PCB Rev:B3-3 is distinct from the report Rev.01. The software name lxf_p400_b01 is not automatically etched board revision B01. The unrelated Lenovo P400 notebook LA-9601P Rev2A is rejected entirely.
''')
write('PHYSICAL_POWER_TREE.md','''
# Physical power tree: evidence table

No exact/shared-board circuit nets were recovered. The table deliberately leaves each missing link unconnected. The required physical sequence is Source -> Protection/Switch -> Charger -> Battery/System; it is a tracing requirement, not an asserted topology.

| Source / endpoint | Protection / switch / sense | Charger connection | Battery / system destination | Evidence status |
| --- | --- | --- | --- | --- |
| USB connector VBUS on this unit | IC/refdes, input FETs, sense element, OV/UV device, mux all UNKNOWN | PMI632 input pins UNKNOWN; peer branches UNKNOWN | BAT+ and system rail nets UNKNOWN | Untraced |
| Pogo/dock input on this unit | Polarity, voltage, protection, mux/load switch/ideal diode, sense and limit all UNKNOWN | PMI632 vs SMB1355 vs another path UNKNOWN | BAT+/system destination UNKNOWN | Untraced |
| PMI632 described by stock | Chip presence supported by prior software; visible on X505F family photo only | Input nets and charge FET topology UNKNOWN for this unit | Physical controlled battery/system paths UNKNOWN | Software context + family photo, not circuit proof |
| SMB1355 candidate @8 | Actual part, refdes, VIN and sense UNKNOWN | UNKNOWN | BAT/VOUT/system connection UNKNOWN | Software description only |
| SMB1355 candidate @c | Actual part, refdes, VIN and sense UNKNOWN | UNKNOWN | BAT/VOUT/system connection UNKNOWN | Software description only |
| Battery connector positive | Pin number, sense resistor, isolation/charge FET UNKNOWN | UNKNOWN | Battery vs system branching UNKNOWN | Untraced |

Family photos show PCB connectors, discrete components and a PMI632 marking; photographs do not disclose buried layers, BGA pin connectivity or electrical polarity. No component can be labeled an input FET, ideal diode, current limiter or charger-current sense element here without a netlist or matching authoritative part identification.

No inferred USB-to-PMI632 or pogo-to-peer arrow is used. No assumption about dock adapter voltage at the tablet pins is made. Even a dock's external adapter rating would not establish its converted pogo output voltage.
''')
write('USB_ROUTING.md',f'''
# USB routing

Connector VBUS pin/net, protection IC/refdes, input switch/mux, current-sense path, PMI632 input pin, SMB1355 branch and any independent input limiter remain UNKNOWN for this exact PCB.

Preserved S001149 software requests USB ICL = 2 A through SMB5. The prior audit also retains alternate/default 3 A and sentinel paths. These are software facts; no new board evidence changes them. No exact-board schematic confirms which physical input the programmed ICL limits or whether another branch bypasses it.

Is 2 A a physical USB-source ceiling? **Not established.** Is it a software policy ceiling? **Yes, a preserved stock policy value**, whose comprehensive enforcement was already disproved in the audited donor paths. Which hardware block enforces the complete source ceiling? **UNKNOWN**; PMI632 is a software-controlled candidate, but all branches have not been traced.

The [manufacturer specification]({psref}) lists a 5V/2A adapter for this family. Adapter rated output, USB input current and battery charging current are distinct quantities. This does not prove a tablet hardware clamp at 2 A, guaranteed source behavior under overload, or a 2 A total battery-current bound.

Needed circuit evidence: connector/FPC VBUS pin to protection/switch, sense element and each charger VIN, including any branch shared with pogo and the state/limit control of each switch. USB state GPIO86 and OTG GPIO94 remain software labels until matched to nets.
''')
write('POGO_ROUTING.md',f'''
# Pogo and dock routing

[Lenovo's family parts catalog]({parts}) identifies TB-X505 Pogo-Pin FPC, assembly 6680AA000170, FRU 5F78C14579. The [family specification]({psref}) lists a two-point pogo connector. This establishes a documented family connector assembly, not this unit's charger path.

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
''')
write('SMB1355_POPULATION.md','''
# SMB1355 population on this tablet

**Actual count: UNKNOWN.** Zero, one and two devices remain unexcluded. No exact/shared-board BOM, boardview or fully correlated readable photo set was recovered. The family FCC photo is insufficient to assign absence or presence to this X505X board. No photograph was used to count a chip hidden by a shield or an unreadable marking.

| Candidate from prior DT | Population class on this unit | Refdes | Bus / address | Input / output | Enable / IRQ / sense |
| --- | --- | --- | --- | --- | --- |
| qcom,i2c-pmic @8, charger @1000 | UNKNOWN | UNKNOWN | Software: i2c_2, /soc/i2c@78b6000, 0x08; physical bus/address strap unverified | UNKNOWN | UNKNOWN |
| qcom,i2c-pmic @c, charger @1000 | UNKNOWN | UNKNOWN | Software: same described bus, 0x0c; physical bus/address strap unverified | UNKNOWN | UNKNOWN |

Both enabled descriptions occur in the preserved exact overlay candidate 019, fragment36, applied to the candidate001 base symbol. Their child offset 0x1000 is a described charger register block, not a third physical IC or an I2C slave address. Do not turn two nodes into two populated components.

No candidate is POPULATED_CONFIRMED, DNP_CONFIRMED or VARIANT_ONLY on this unit: a missing observation is UNKNOWN, not DNP. Family/variant scope belongs to the evidence document; it does not prove either candidate is a variant-only block.

Closure needs a revision/variant-matched fitted BOM or a readable marking/refdes/photo pair correlated with the relevant schematic symbols. A schematic symbol alone can describe an unstuffed option and does not prove fitted count without BOM/assembly evidence.
''')
write('SECONDARY_CHARGER_ROLE.md','''
# Secondary charger electrical role and aggregate current

Neither candidate SMB1355 has a physically established VIN, BAT/VOUT destination, current-sense network, enable line or control-bus connection on this unit. Roles therefore remain UNKNOWN: parallel battery charger, secondary-input/pogo charger, auxiliary path, monitor or DNP cannot be selected from a driver's name.

The prior qcom,parallel-mode=1 / USBIN_USBIN software label does not supply the missing nets. It does not prove both candidate devices share USB VBUS, that their battery outputs join, or that the deployed board contains either device.

**Critical answer:** PMI632 FCC = 2 A with a secondary enabled does **not establish** total battery charging current <=2 A. There is no validated ownership formula for this PCB. The prior audit's unbounded split percentage and independent peer enable remain open software counterexamples; a future schematic cannot repair those guards by itself.

Conditional accounting requirements, not board findings:

- If independent charger outputs join BAT+, the bound must include each physical battery-current contribution (with system-load/sign conventions and measurement tolerance defined).
- If a secondary stage feeds the primary input in a stack, adding nominal stage current settings would double-count or mix current domains. Trace energy flow before choosing a formula.
- If pogo feeds an independent battery branch, primary USB ICL/FCC may not constrain that branch.

These mutually different possibilities explain why a 2 A master setting cannot be promoted to a total-system safety contract. The authoritative contract must name the enforced current domain, contributing blocks and the sequence that inhibits all paths before ownership transfer.
''')
write('SECONDARY_VOLTAGE_SEMANTICS.md','''
# Secondary VOLTAGE_MAX semantics

Preserve the Phase-05 software finding: the audited related donor SMB1355 setter maps POWER_SUPPLY_PROP_VOLTAGE_MAX to param.ov, named "battery over voltage", with an encoded range 2.45-5.00 V in 10 mV steps. This was a source characterization, not a recovered board or silicon guarantee. The exact S001149 binary and the related donor source are not silently treated as identical.

| Interpretation | Evidence conclusion |
| --- | --- |
| Battery float-voltage regulation | Not established; property name does not prove this |
| Battery-side OV safety threshold | Supported by the donor parameter name and dispatch only; physical sense node/effect unverified |
| Input OV threshold | Not established; would require IC register specification and traced VIN/sense node |
| Output OV threshold | Not established; would require IC register specification and traced BAT/VOUT/sense node |
| Safety ceiling vs normal regulator target | Software identifies OV; independently enforced physical safety ceiling and fault response remain unproved |

No recovered schematic/BOM establishes which node is sensed or whether changing this threshold also affects regulated voltage. A software FV+50 mV request to the peer is not proof of a corresponding float setpoint or a <=4.4 V battery guarantee. Keep voltage regulation and protection-threshold semantics separate in any future power_supply translation.

Board resume condition SECONDARY_VOLTAGE_SEMANTICS stays open until an identified populated part, exact topology and authoritative IC/register context establish the sensed node, units, range, threshold action, tolerance and interaction with battery regulation. No source-level audit was repeated.
''')
write('PHYSICAL_INHIBIT_CONTRACT.md','''
# Physical inhibit contract: unresolved

The available software candidates do not define an accepted physical contract. No mechanism below has a proved all-path stop effect on this PCB.

| Candidate mechanism, preserved from Phase 05 | Software meaning | Physical charge / input effect | Pogo / SMB1355 effect | Readback / firmware behavior |
| --- | --- | --- | --- | --- |
| PMI632 charge command 0x1042 bit0 cleared | Charge-enable control candidate | Battery stop extent, latency, residual energy and system-input behavior unverified | UNKNOWN | Configuration readback candidate only; inherited state and other owners unexcluded |
| PMI632 USB command 0x1340 bit0 set | USB input-suspend candidate | Input shutdown vs battery/system behavior unverified on complete topology | UNKNOWN | Configuration readback candidate; firmware defaults/override behavior unproved |
| PMI632 status 0x110b bit6 | Power-path suspend indication in prior register analysis | Candidate observation, not a stop mechanism | Coverage UNKNOWN | Truth conditions, latency and independence unproved |
| SMB1355 charging enable/disable | Related software peer control | Actual device/population and disable extent UNKNOWN | UNKNOWN | Cached disabled shortcut and error/ordering issues remain; no strong physical ack |
| GPIO130 pogo-enable / GPIO25 OVP | DT labels / routing policy | Switch/IC/polarity/net/effect UNKNOWN | UNKNOWN | GPIO request/read level would not prove FET state or battery-current cessation |
| GPIO94 OTG-enable | Independent USB PHY software owner | Power-path effect / direction UNKNOWN | UNKNOWN | Separate owner; not a validated inhibit control |
| External battery disable, charge/input FET, load switch or ideal diode | No exact part/net identified | UNKNOWN | UNKNOWN | UNKNOWN |

No undocumented external GPIO or FET is asserted to exist. Command readback cannot prove every physical charger is stopped, especially with an independently energized peer or pogo path. No authoritative evidence establishes that Linux can inhibit inherited bootloader charging before configuration, or that retained autonomous/watchdog state cannot re-enable a path.

Contract acceptance requires all physically contributing charging paths and all owners to be enumerated; a stop operation must be linked to each path, a bounded settling interval and an independent readable physical-state condition. On read/write/error/mismatch, charging must remain inhibited. This is a future proof requirement, not an implemented or approved probe sequence.
''')
write('INHIBIT_ACKNOWLEDGEMENT.md','''
# Inhibit acknowledgement

**STRONG_PHYSICAL_ACK: unavailable.** No recovered document links an acknowledgement to every battery-current contribution for this exact PCB and inherited firmware state.

| Observation | Classification | What is established / missing |
| --- | --- | --- |
| Readback of charge-enable or input-suspend command | REGISTER_CONFIG_ACK_ONLY | Requested register state only; physical path effect and other contributors unresolved |
| 0x110b power-path suspend status | INDIRECT, unvalidated candidate | Could strengthen a primary-path observation after authoritative status semantics/latency; currently not proved all-path ack |
| Charge-state machine / STAT signal | UNAVAILABLE | Exact part, signal, truth table, latency and wiring not recovered |
| Charger current ADC | INDIRECT, unvalidated candidate | Sensor placement, offset, resolution, sign, sample age and coverage not established; zero reported value alone not all-path proof |
| Secondary charger status | UNAVAILABLE for board contract | Population/count, actual registers, status coverage and read validity unresolved |
| Cached software disabled flag | INDIRECT | May avoid physical I/O; it cannot acknowledge this unit's hardware state |

The future logical sequence remains inhibit -> confirm physical charger state -> validate policy -> configure -> confirm -> permit charging. This report does not authorize implementing or exercising it. Unknown readback, stale samples, I/O failure and contradictory status cannot be accepted as inhibited.

Required authoritative evidence must define the stopped state, all relevant sources and peers, acknowledgement polarity/meaning, worst-case latency/timeout, reset and watchdog effects, and behavior under partial failures. A schematic alone will not supply undocumented silicon status semantics; matching IC documentation is also needed.
''')
write('PHOTO_CORRELATION.md',f'''
# Photo correlation

Recovered primary-document content: Sporton International (Kunshan) EP912606, Photographs of EUT, Rev.01, issued 2019-04-25. All recovered page headers identify **Lenovo TB-X505F**, FCC ID O57TBX505F. This is applicant/laboratory material hosted by a public mirror, not an exact X505X circuit document. The [mirror metadata]({fcc}) and [PDF bytes]({pdf}) are preserved with hashes and HTTP receipts.

PDF pages 1-20 correspond to report pages 79-98 of 208. Text from all pages was extracted; a 20-page contact sheet was visually reviewed. Full/detail images for pages 3-6 and 18 were inspected for markings and charger-region evidence. Reviewed content groups:

| Report pages | Visible material / accepted observation | Limit |
| --- | --- | --- |
| 79-84 | Unshielded motherboard overview/detail; page81 reads LLGM402 REV:B3-3 CA-F122B and PMI632; SDM429/memory and many discretes visible | Applies to photographed F board; no charger net names or decoded full BOM |
| 85-87 | Chassis and separate small PCB views | No electrical pin assignment or cable-net proof |
| 88-92 | Sample3 chassis, battery/back structures and antenna labels | Sample identity remains X505F; no charging topology |
| 93-94 | Flex/part and board overview | No BOM/netlist correlation |
| 95-96 | Shielded board face and reverse with contacts | Shielded markings / hidden layers prevent reliable population count |
| 97-98 | Camera module views | Not charger evidence |

The PCB marking is a real new family identity lead. A PMI632 package can be recognized on report page81, but no SMB1355 part is reliably identified and mapped to an exact-unit schematic/refdes. That does not establish zero SMB1355s. No hidden copper, BGA pin connection, sense resistor value, FET role, pogo polarity or independent limiter is inferred.

The X505X-specific used-board listing at eBay item133574674093 returned 403. Image search also surfaced shielded F/L/X-compatible boards, unrelated X605 boards and mixed-model listings. Their search captions are not personal visual observations. Direct web image opens failed; the browser tool failed initialization before a tab could be created. Therefore exact X505X marketplace images were not inspected or downloaded, and no identity/population result is attributed to them.

Evidence classification: SAME_FAMILY_BOARD. No verified shared X505L/X505X circuit identity or component-location drawing is available to correlate these pictures to stock DT addresses.
''')
write('DT_TO_HARDWARE_MAP.md','''
# Stock DT to hardware mapping

Physical topology remains unknown, so the correlation requested after topology discovery cannot be completed. The table preserves previously established software descriptions and explicitly leaves physical matches unresolved. No new DT interpretation or extraction was performed.

| Prior exact S001149 description | Software identity | Physical device / populated state / owned nets |
| --- | --- | --- |
| PMI632 on SPMI USIDs2/3, SMB5 charger block | Primary charger, QG/SDAM context | Exact PCB device/net/refdes not newly verified; family photo supports PMI632 in X505F only |
| PM8953 USIDs0/1 | Other PMIC | Not reassigned charging ownership from generic PMIC name |
| i2c_2 /soc/i2c@78b6000, qcom,i2c-pmic @8, smb1355 charger @1000 | Enabled overlay candidate019 fragment36 | UNKNOWN population, refdes, VIN/BAT and role |
| Same bus, qcom,i2c-pmic @c, smb1355 charger @1000 | Second enabled description | UNKNOWN population, refdes, VIN/BAT and role |
| USB-state86, pogo-state90 | Route/input detection labels | Connector/switch/status nets UNKNOWN |
| OTG-enable94 | Independent USB PHY owner | External power control net/polarity UNKNOWN |
| Pogo-enable130, OVP25 | GPIO policy labels | Switch/protection part, wiring and physical stop effect UNKNOWN |
| USB-ID124, y-cable strap127 | Role/classification labels | Physical routing and hardware interlock UNKNOWN |

Why nodes are enabled and whether variant overlays explain duplicated charger descriptions cannot be answered electrically. Both may be fitted, one may be an option, both may be absent, or descriptions may be shared across builds; none is promoted to a finding. Enabled DT status is not a fitted BOM.

When matching board evidence arrives, correlate every symbol/refdes, I2C strap, SPMI identity and GPIO net separately. Match document revision and stuffed-option table before assigning software owners. Until then, the misleading two-description-equals-two-chips interpretation remains rejected.
''')
write('USERSPACE_POLICY_CORRELATION.md','''
# Userspace policy correlation: deferred

Physical routing is not known. Per the requested dependency, no new stock init/vendor/thermal policy search was performed to infer USB/pogo arbitration, peer enable, split percentage or secondary thermal control.

The preserved dock_enable=1 property and prior thermal/source results remain context only. No userspace action can prove a missing electrical edge, a stuffed option, an independent current limiter or physical mutual exclusion.

Reusing the accepted thermal SAFE_STRONGER_EQUIVALENT conclusion would not close the board evidence gaps. Its analysis is not repeated. Correlation should resume only after exact/shared-board evidence identifies the contributing physical charging paths, with each policy control then tied to the relevant net/device and failure behavior.
''')
write('BOARD_OWNERSHIP_CONTRACT.md','''
# Board ownership contract: not complete

| Domain | Physical path / owner / limit / acknowledgement |
| --- | --- |
| USB | Connector-to-protection/mux/charger/BAT/system route UNKNOWN. Complete current limiter/owner UNKNOWN. No max validated board current; 2 A is preserved stock policy, not physical ceiling proof. |
| Pogo | Voltage/polarity/pins, protection, current limiter and destination UNKNOWN. Hardware owner/arbitration UNKNOWN. USB coexistence UNKNOWN. |
| PMI632 | Preserved stock SMB5 role and software controls for ICL/FCC/FV are established context. Exact controlled physical nets, branch coverage, stop effect and inherited state are not validated. |
| SMB1355 | Count UNKNOWN (0/1/2 unexcluded), both candidate nodes UNKNOWN population. VIN/BAT/refdes/sense/enable/IRQ/role/current contribution UNKNOWN. |
| Secondary voltage | Donor VOLTAGE_MAX dispatches to battery-OV parameter. Physical sensed node, threshold action and relation to regulation UNKNOWN; no validated float control translation. |
| Inhibit | 0x1042 charge-enable and 0x1340 USB suspend are candidates. No exact mechanism with proven all-source/all-peer battery-charge stop. External controls untraced. |
| Acknowledgement | Command readback = REGISTER_CONFIG_ACK_ONLY candidate. Independent all-path physical acknowledgement unavailable. |
| Total battery current | No exact validated ownership formula/constraint. PMI632 FCC=2 A cannot be treated as <=2 A total. |

No maximum validated current is synthesized from the 5V/2A adapter label. No unknown chip is classified DNP. No software vote, DT node or family photograph is used as proof of physical routing. The desired 2 A USB, 2 A aggregate battery and 4.4 V battery limits remain safety obligations, not achieved board contracts.

The eight documentary gate entries are all open. Phase-05 software integration/counterexample obligations also persist independently. Even a completed future board contract would not by itself prove the still-unimplemented hard production invariants.
''')
failed=[x for x in json.loads((P/'outputs/battery-driver-port-05/tests/source-checks.json').read_text())['checks'] if x['result']=='FAIL' and x['kind']=='PRODUCTION_SAFETY_OBLIGATION']
assert len(failed)==13
reasons=[
 'No new board evidence excludes firmware/SPMI/other owners; no production guards were added.',
 'The existing raw command paths and missing transaction/readback remain unchanged.',
 'A family photo provides no bounded transition or committed-policy implementation.',
 'Schematic metadata does not constrain sentinels or split arithmetic; code is unchanged.',
 'No physical exact-board clamp was proved; the prior accepted 3 A request remains.',
 'No comprehensive primary/peer/aggregate bound or production guard was proved.',
 'No battery regulator safety contract or new guard closes the prior 4.8 V request.',
 'All-path stop, inherited-state ordering, peer coverage and strong physical acknowledgement remain undocumented.',
 'Peer population/topology is unknown and the prior split/independent-enable counterexamples remain.',
 'A cataloged pogo FPC does not trace its voltage, destination, switch or independent limiter.',
 'No guarded SMB5 consumer or new integration was created.',
 'No guarded SMB5 consumer or new integration was created.',
 'No guarded SMB5 consumer or new integration was created.']
rows=[]; machine=[]
for i,(f,why) in enumerate(zip(failed,reasons),1):
 rows.append(f"| {i} | {f['name']} | STILL_OPEN | {why} |")
 machine.append({'id':i,'name':f['name'],'phase05_evidence':f['evidence'],'status':'STILL_OPEN','reason':why})
write('SAFETY_OBLIGATION_RECHECK.md','# Recheck of all 13 failed Phase-05 obligations\n\nAuthoritative input: ../battery-driver-port-05/tests/source-checks.json. No source audit or test run was repeated. This is an evidence recheck against the new documentary findings.\n\n| # | Original obligation (verbatim name) | New status | Reason |\n| --- | --- | --- | --- |\n'+'\n'.join(rows)+'\n\nClosed by board evidence: **0**. Closed by software evidence: **0**. STILL_OPEN: **13**. NOT_APPLICABLE: **0**.\n\nNo failure is silently dropped, renamed into a weaker obligation, or marked not applicable because population is unknown. Family PMI632 presence and connector catalog entries improve search identity, but close none of these production obligations. Original failure reasons are retained in queries/safety-obligation-recheck.json.\n')
(R/'queries/safety-obligation-recheck.json').write_text(json.dumps(machine,indent=2),encoding='utf-8')
gates=[('PHYSICAL_INHIBIT_PATH','No all-path stop mechanism linked to exact PCB nets.'),('INHIBIT_ACKNOWLEDGEMENT','No authoritative strong physical acknowledgement or bounded latency.'),('USB_ROUTING','Exact input branches, protection and limiting untraced.'),('POGO_ROUTING','Voltage, pins, mux, destination, coexistence and limiting unknown.'),('SMB1355_POPULATION','No fitted exact/shared-board BOM or correlated readable photo count.'),('SMB1355_ROLE','VIN/BAT/sense/enable/IRQ wiring and role unknown.'),('AGGREGATE_CURRENT_OWNERSHIP','No validated current-domain formula or bound.'),('SECONDARY_VOLTAGE_SEMANTICS','Software OV dispatch known; physical sense node and action unverified.')]
write('RESUME_GATE.md','# Resume gate CLOSED\n\nPrimary classification: **MULTIPLE_BOARD_GAPS_REMAIN**. All eight required conditions remain materially unknown.\n\n| Required condition | Status | Missing proof |\n| --- | --- | --- |\n'+'\n'.join(f'| {n} | STILL_OPEN | {why} |' for n,why in gates)+'\n\nClosed: **0 of 8**. The port must not resume. Phase-05 counterexamples and unimplemented production invariants also remain; the board-evidence gate does not supersede them. No kernel modifications, build/deployment, tablet opening, probing, SSH, SPMI or charging changes occurred.\n')
(R/'queries/resume-gate.json').write_text(json.dumps({'primary_classification':'MULTIPLE_BOARD_GAPS_REMAIN','state':'CLOSED','conditions':[{'name':n,'status':'STILL_OPEN','reason':why} for n,why in gates],'safety_obligations_closed':0,'safety_obligations_total':13},indent=2),encoding='utf-8')
write('NEXT_ACTION.md','''
# One next action

**Obtain an authorized copy of the TB-X505 circuit schematic + PCBA_SBOM + MB_CAD repair-document bundle for identity verification.** The public listing URLs and access failures are in ONLINE_BOARD_SOURCES.md. No subscription, purchase, account creation or third-party message is authorized/performed in this phase.

Acceptance requires actual archive contents, document title blocks/revisions, X505X SKU/WWAN option identification, and fitted/DNP BOM links to charger symbols. Merely supplying another filename, compatible-model advertisement or a circuit for an X505F/reference design will not meet the gate. Preserve the original bytes and SHA-256 before examination.

If those records cannot establish the PCB fitted in THIS tablet, the required physical observation is a separately authorized **unpowered identification/photo inspection**: readable mainboard PCB number and revision, assembly/FRU label without unrelated serial identifiers, both sides of each charger region and USB/pogo daughterboards/FPC markings, and readable charger package markings plus reference designators and fitted/empty option positions. Existing service photographs with adequate provenance can supply this observation. It was not performed here; no opening, shield removal, connection, meter or probe was attempted.

That observation would establish identity/population only. It would not prove hidden multilayer nets, input voltage, independent limiting, total-current bounds or physical inhibit latency. Those still require a matching schematic/netlist/BOM and authoritative IC status semantics. Any later electrical verification would require its own explicit scope; this phase supplies no instructions to energize or alter charging.
''')
print('Wrote 19 reports and machine-readable recheck/gate.')
