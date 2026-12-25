"""Render traceable findings from preserved source, queries, and measured host results."""
import pathlib,json,collections,textwrap,re
R=pathlib.Path(__file__).resolve().parents[1]
def read(p):return json.loads((R/p).read_text())
def write(name,s):(R/name).write_text(textwrap.dedent(s).strip()+'\n')
def table(headers,rows):
    def cell(x):return str(x).replace('|','\\|').replace('\n',' ')
    return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(map(cell,r))+' |' for r in rows])+'\n'
counts=read('queries/inventory-counts.json');calls=read('queries/calls.json');writers=read('queries/writers.json');regs=read('queries/register-map.json')
model=read('tests/state-machine-result.json');raw=read('tests/raw-guard-result.json');donor=read('tests/donor-result.json');checks=read('tests/source-checks.json')
scope='''
Evidence scope: unchanged related Lenovo donor commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25` (4.9.122), preserved exact S001149/4.9.205 DT/config findings from Phase 02, and native Phase-A support/transport at `30570021083af89e2deb4803f2d8d7eff1ca71cd`. Related donor source is not the exact production kernel or a PMI632 silicon specification. Source receipts: [raw/source-receipt.json](raw/source-receipt.json). All line references below refer to preserved raw source. No tablet, SPMI, charger, kernel probe, deployment or production edit occurred. Thermal SAFE_STRONGER_EQUIVALENT is accepted history and was not re-investigated.
'''
write('00-SUMMARY.md',f'''
# MULTIPLE_OWNERSHIP_GAPS_REMAIN

Resume gate **CLOSED**. This offline assessment found concrete ownership violations and unresolved physical transfer contracts. All 20 requested reports, reproducible queries and memory-only host tests are preserved. No compile-only kernel prototype was created; the proof-complete condition is unmet.

Primary numeric encoding has one USB ICL call site, one FCC call site and one FV call site, through a shared encoder and regmap write. That small sink count is not complete policy ownership: indirect property clients, mode-selected current, no-vote semantics, independent secondary hardware, and command writes widen the paths. The inventory captures {counts['functions']} functions, {counts['calls']} lexical calls and {counts['writer_sites']} register/parameter/GPIO write API sites across eight source files, with callback and wider I/O queries. It is deliberately not claimed as a whole-kernel compiler proof.

Five source-allowed counterexamples were reproduced using six byte-exact donor bodies: a numeric 3 A USB request; INT_MAX preserving the old 3 A ICL byte while changing mode/unsuspending; FCC/FV encoders permitting 3 A/4.8 V; soft-JEITA recovery directly re-enabling despite an unrelated disable policy; and a 2 A FCC election allocating 4 A to the slave when the unvalidated `slave_pct` is 200. These demonstrate allowed requests/commands, not measured physical current.

The old 3 A fallback remains in preserved donor code. It causes no pre-DT write, but survives parsing into HW_LIMIT and can reach the main encoder later. No production correction was permitted in this proof-blocked task. INT_MAX USB skips numeric programming; removing the final minimum vote produces -EINVAL/NULL, which the USB callback converts to INT_MAX. Negative FCC/FV elections leave previous hardware requests intact.

Inherited firmware state is UNKNOWN. Probe parses data and starts policy support before any proven physical inhibit, conditionally hands secondary STAT control to hardware, then reads defaults and enables via votes without a consolidated verified transaction. Charge enable0x1042 bit0 and input suspend0x1340 bit0 are candidate commands, not a proved early safe-stop mechanism across all board paths.

The selected overlay describes two enabled SMB1355 children at I2C0x08/0x0c, parallel-mode1 (USBIN/USBIN); physical population and selected owner remain UNKNOWN. A master2 A clamp alone cannot prove aggregate input or battery current. The peer VOLTAGE_MAX property programs its battery overvoltage threshold; the +50mV request does not establish a4.45V regulated float voltage. Pogo is a charging policy input; source routes it through USB_ICL with1.5A policy, but shared physical input, independent limiting and simultaneous input safety are unproved. USB PHY also writes the routing GPIO94.

Four named primary control write sites bypass numeric parameter encoding: three charge-enable sites and one input-suspend site. Two enable writes are outside CHG_DISABLE election (soft-JEITA off/on); the other enable and suspend sites still lack a guarded transfer/acknowledgement transaction. No separately named direct numeric USB/FCC/FV raw write was found in the bounded primary source set; unrestricted dynamic wrappers and external owners prevent global exclusion.

Six required design layers: mandatory validated stock data; conservative defaults; bounded vote output; bounded parameter encoding; exclusive device-aware full/mask/bulk and mode/enable guard; uncached limit/mode/status readback before permission. All failures revoke permission and retain verified inhibit if already acquired; failed/unavailable acknowledgement leaves physical state UNKNOWN. Rejecting probe does not physically stop inherited charging.

Host design: {model['transitions']:,} transitions / {model['assertions']:,} assertions PASS, {model['exhaustive_five_event_sequences']:,} exhaustive five-event sequences plus4,000 deterministic80-event sequences,44,800 categorical combinations,216 injected fault/mismatch cases across18 transaction stages. Raw guard specification: {raw['assertions']:,} assertions PASS. Donor C characterization: ASan/UBSan PASS, -Wall -Wextra -Werror build emitted zero diagnostics with an explicit imported-unused-parameter diagnostic exception. Production source obligations: {checks['production_fail']} FAIL; {checks['characterization_pass']} characterization checks PASS. Passing host assumptions do not open the gate.

One next action: obtain an authoritative board electrical ownership contract specifying PMI632 safe inhibit/stop acknowledgement and USB/pogo/SMB1355 routing and population. See [NEXT_ACTION.md](NEXT_ACTION.md). Then stop.

{scope}
''')
# Comprehensive donor definition map, with unknown physical fields explicitly separated from raw encodings.
parambyreg={p['reg']:p for p in regs['parameters']}
rows=[]
for g in regs['groups']:
    address='UNKNOWN' if g['address'] is None else f"0x{g['address']:04x}"
    p=parambyreg.get(g['name'])
    if p:
        proc=p.get('set_proc','NONE')
        encoding=f"{p['parameter']}: floor (value-min)/step"
        if p['parameter']=='freq_switcher':encoding='requested kHz: 600->15, 800->11, 1050->8, 1200->7; others rejected'
        if p['parameter']=='aicl_cont_threshold':encoding='mV<5600: (mV-4000)/100; >=5600: 16+(mV-5600)/200; floor and saturate'
        rows.append([address,g['name'],'0xff (byte interface)','0',encoding,p.get('min_u','UNKNOWN'),p.get('max_u','UNKNOWN'),p.get('step_u','UNKNOWN'),'ordinary code0 is min; descriptor max is not board cap','UNKNOWN',f"qpnp-smb5.c:59-139; smb5-reg.h:{g['line']}"])
    elif not g['fields']:
        rows.append([address,g['name'],'UNKNOWN; byte I/O','UNKNOWN','physical encoding UNKNOWN; raw byte0..255','UNKNOWN','UNKNOWN','UNKNOWN','see semantic notes; no reset inference','UNKNOWN',f"smb5-reg.h:{g['line']}"])
    for f in g['fields']:
        bit=f['mask'] is not None and f['mask']!=0 and f['mask']&(f['mask']-1)==0
        mask='UNKNOWN' if f['mask'] is None else f"0x{f['mask']:02x}"
        mx='UNKNOWN' if f['mask'] is None else f['mask']>>f['shift']
        rows.append([address,f['name'],mask,f['shift'],'bit clear/set (polarity by named donor use)' if bit else '(byte & mask)>>shift; physical enumeration only where source defines it',0,mx,1,'raw code range; see notes for special meaning','UNKNOWN',f"smb5-reg.h:{f['line']}"])
extra=[
 ['0x1067..0x1068','ITERM upper threshold','0xffff','0','raw=trunc(mA*10000/1525), sign-extend16, big-endian','-5000 mA accepted by donor','5000 mA accepted by donor','1525/10000 mA per signed raw code','DT zero skips programming; +/-4998..5000 mA aliases signed16 range','UNKNOWN','qpnp-smb5.c:1351,1960-2006'],
 ['0x1069..0x106a','ITERM lower threshold','0xffff','0','same signed16 conversion as upper threshold','-5000 mA accepted by donor','5000 mA accepted by donor','1525/10000 mA per signed raw code','DT zero skips programming; arithmetic accepted range exceeds signed-code extrema','UNKNOWN','qpnp-smb5.c:2008-2019'],
 ['0x107e..0x107f','VBAT recharge threshold','0xffff','0','floor(mV*1000000/194637), low16, big-endian',0,'source validates nonnegative only; electrical max UNKNOWN','194637/1000000 mV per raw code','missing -EINVAL skips write; excessive values truncate/alias','UNKNOWN','smb5-lib.h:79; qpnp-smb5.c:2349-2357'],
 ['0x107d','SOC recharge threshold','0xff','0','floor(SOC-percent*255/100)',0,'100 percent','100/255 percent per code','missing -EINVAL skips write; code0/255 means0/100 percent','UNKNOWN','qpnp-smb5.c:507-515,2382-2384'],
 ['0x1094..0x1097','JEITA soft hot/cold thresholds','0xffff each','0','big-endian16-bit ADC threshold; physical temperature mapping UNKNOWN',0,65535,1,'type0; thresholds masked to16bits','UNKNOWN','smb5-reg.h:117; smb5-lib.c:4387-4417'],
 ['0x1098..0x109b','JEITA hard hot/cold thresholds','0xffff each','0','big-endian16-bit ADC threshold; physical temperature mapping UNKNOWN',0,65535,1,'type1; thresholds masked to16bits','UNKNOWN','same sources'],
 ['0x1186','OTG_OUTPUT_VOLTAGE','0xff','0','donor writes0x2b; comment5.25V; full transfer function UNKNOWN','UNKNOWN','UNKNOWN','UNKNOWN','fixed donor0x2b, not a proved safe role-routing state','UNKNOWN','smb5-reg.h:146; qpnp-smb5.c:2231'],
 ['0x1210','BATIF interrupt status','0xff','named bit positions','battery missing/therm-ID missing/OV/buckOC/temperature/conversion status',0,255,1,'status, not inhibit command','UNKNOWN','smb5-reg.h:BATIF Interrupt Bits'],
 ['0x1310','USBIN interrupt status','0xff','named bit positions','ICL/source/plugin/OV/UV/collapse status',0,255,1,'status, not a programmed limit','UNKNOWN','smb5-reg.h:USBIN Interrupt Bits'],
 ['0x1410','DCIN interrupt status','0x10','4','DC plug status',0,1,1,'PMI632 DC path not used; retain in shared-source audit','UNKNOWN','smb5-reg.h:DCIN Interrupt Bits'],
 ['0x1380','PMI632 AICL literal undocumented fields','0xff','0','init writes0x54; names for bits6/4/2 absent in captured header','UNKNOWN','UNKNOWN','UNKNOWN','do not infer autonomous/AICL constraints from0x54','UNKNOWN','qpnp-smb5.c:2213'],
 ['0xa641','flash force boost','0x01','0','FORCE_FLASH_BOOST_5V_BIT',0,1,1,'flash-active modifies input policy via votes','UNKNOWN','schgm-flash.h:32-33; schgm-flash.c:212'],
 ['0xa644','flash latch reset','0x01','0','FLASH_S2_LATCH_RESET_BIT',0,1,1,'reset command acknowledgement UNKNOWN','UNKNOWN','schgm-flash.h:35-36'],
 ['0xa663','torch priority','0x01','0','buck/boost priority',0,1,1,'is_flash_active changes current policy','UNKNOWN','schgm-flash.h:41-42'],
 ['0xa667/0xa668','flash SOC derate/disable thresholds','0xff','0','donor SOC policy bytes; no ceiling proof','UNKNOWN','UNKNOWN','UNKNOWN','charging input/boost coupling','UNKNOWN','schgm-flash.h:44-47']]
rows+=extra
write('PMI632_SAFETY_REGISTER_MAP.md',f'''
# Safety register and field map

{len(rows)} source-defined field/register rows are listed, including all register groups in the captured SMB5 header (a conservative superset), dynamic JEITA spans, status/IRQ evidence and flash/OTG coupling. The source does not supply silicon reset defaults: **every reset/default is UNKNOWN**. The table records raw field ranges for bitfields; these are not electrical minimum/maximum ratings. Full-byte numeric encoding comes from the PMI632 descriptor, not from PM855B descriptors. Byte I/O alone does not prove all8bits are physically significant.

Primary board ceilings: USB code<=40 (2A), FCC code<=40 (2A), FV code<=80 (4.4V). Donor maxima are60/60/120 (3A/3A/4.8V). FV code0 represents3.6V; zero physical FV is not an encodable shutdown command. Status limits use the same50mA descriptors but are read-only observations. Frequency uses a custom encoder, so its600..1200kHz descriptor/400step is not a complete linear silicon map; continuous AICL uses `smblib_set/get_aicl_cont_threshold`, a piecewise mapping at5.6V (see preserved source). No such custom encoder is assigned to USB/FCC/FV.

Charge disable is inverse of0x1042 bit0; it is not a separate numeric current setting. Input suspend is0x1340 bit0. CHGR_CFG2 inhibit bit controls voltage-threshold inhibit configuration; do not substitute it for a guaranteed emergency off command. Charger status1 codes0..7 are inhibit,trickle,precharge,fullon,taper,terminate,pause,disable. Power-path suspend status0x110b bit6 can support an acknowledgement design, but physical stop latency and peer coverage remain UNKNOWN.

AICL commands0x1644 bit0 rerun / bit1 restart; mode selection0x1366 bit0; override0x1365 bit4; SDP bits0x1366[2:1] select100/150/500/900mA in the source. APSD-result bits select SDP/OCP/CDP/DCP/FLOAT/QC; adapter-allow enum values0,2,3,4,5,6,7,8,12 are in the header. HVDCP autonomous mode and BC1.2 detection can change the active policy independently of a numeric register. Watchdog init clears bite-disable-charging; pet is a restart command, not a limit verification. JEITA compensation is subtracted from FCC; enabling/disabling its engines changes effective current/voltage separately. MISC_SMB_EN bits transfer STAT/secondary control, requiring a separate board coupling contract.

{table(['Address','Field / register','Mask','Shift','Encoding','Min','Max','Step','Special values','Reset/default','Source'],rows)}

Unknowns: hardware reset/retention, autonomous selection priority under INT_MAX, inhibit safety/latency, mode acknowledgement, literal AICL0x54 meanings, actual peer/pogo electrical routing, and absolute ratings. This is a donor definition map, not an authoritative silicon register manual.

{scope}
''')
primaryset={'qpnp-smb5.c','smb5-lib.c','battery.c','step-chg-jeita.c','schgm-flash.c'}
primarywriters=[w for w in writers if pathlib.Path(w['file']).name in primaryset]
props={}
for key,prop in [('USB_ICL','POWER_SUPPLY_PROP_CURRENT_MAX'),('FCC','POWER_SUPPLY_PROP_CONSTANT_CHARGE_CURRENT_MAX'),('FV','POWER_SUPPLY_PROP_VOLTAGE_MAX')]:
    sites=[c for c in calls if c['callee']=='power_supply_set_property' and prop in c['arguments']]
    props[key]=dict(sites=len(sites),functions=sorted(set(c['function'] for c in sites)),records=sites)
(R/'queries/property-forwarders.json').write_text(json.dumps(props,indent=2)+'\n')
summaryrows=[[k,counts['primary_numeric_sites'][{'USB_ICL':'usb_icl','FCC':'fcc','FV':'fv'}[k]],props[k]['sites'],len(props[k]['functions']),', '.join(props[k]['functions'])] for k in props]
write('REGISTER_WRITER_CLOSURE.md',f'''
# Writer closure assessment: incomplete production ownership

Inventory includes{counts['functions']} lexical function definitions,{counts['calls']} calls,{counts['writer_sites']} register/parameter/GPIO writer sites across the five primary charging files, donor voter, USB PHY and SMB1355 provider. Of these,{len(primarywriters)} sites are in the five primary files. Each is enumerated below with line, classifier and conditional alternatives. These are source sites, not hardware writes or proven stock-reachable branches. `#if0`, P407, Type-C and shared PM855B paths are retained visibly. UNKNOWN classifiers are unresolved ownership, not silently treated as fixed-safe.

{table(['Field','Primary numeric setter sites','Named property-forwarder sites (main and peer)','Distinct forwarding functions','Functions'],summaryrows)}

USB final writer:0x1370 <-regmap_write <-smblib_write <-smblib_set_charge_param <-smblib_set_icl_current <-smb5_usb_main_set_prop(CURRENT_MAX) <-indirect power_supply dispatch <-USB vote callback, split_settled, status/IRQ/USB PHY and external property clients. Numeric dispatch count1; generic parameter encoder and generic regmap sink each1. FCC and FV final writers0x1061/0x1070 use the same encoder <-smb5_usb_main_set_prop <-pl_disable_vote_callback/fcc_stepper_work and pl_fv_vote_callback respectively <-FCC/FV minimum election <-DT/profile/step/JEITA/thermal/user votes. The provider property setter is an externally invocable boundary; lack of a textual caller is not exclusion.

Enable0x1042 <-smblib_masked_write <-smblib_chg_disable_vote_callback <-CHG_DISABLE SET_ANY (init,user,thermal,recharge/debug). It also <-smblib_write <-smblib_recover_from_soft_jeita <-batt_temp_changed_irq_handler <-initial-status replay or registered battery-temperature IRQ. Input suspend0x1340 <-smblib_masked_write <-smblib_set_usb_suspend <-smblib_set_icl_current <-both vote and direct property clients. Mode/current interpretation also traverses0x1366,0x1365,0x1362/63,0x1380,APSD/AICL/STAT/OTG/flash commands.

Peer graph: distinct I2C regmap identity ->secure unlock/full/mask/forced write ->smb1355 parameter/enable helpers ->parallel power_supply callback ->battery.c split, stepper, FV and disable policy; master STAT can drive its pin. USB PHY independently controls routing GPIO94 and publishes USB properties. Donor and target voter force callbacks bypass MIN and call hardware policy callbacks directly.

Evidence [queries/reverse-call-graph.json](queries/reverse-call-graph.json) contains all lexical reverse edges; [queries/callbacks.txt](queries/callbacks.txt) preserves function-pointer registrations; [queries/limits.txt](queries/limits.txt) preserves external property/vote boundaries. [queries/io.txt](queries/io.txt) searches all copied donor C/headers, including sibling QG/raw helpers. Other QG helpers use different bases, but computed addresses and shared parent/SPMI access prevent a whole-kernel exclusivity proof. Native transport/debugfs was separately examined; regmap-debugfs writes are compiled out, not counted as an active bypass.

For every field the final full-byte/mask sites can be mechanically matched against the register/mask arguments below; dynamic `param->reg`, JEITA spans and transport helper addresses require the descriptor/manual resolutions above. The inventory is a lexical audit, not formal C pointer or preprocessor closure. Every field's exclusive production writer, all external property clients and autonomous hardware ownership remain UNPROVEN.

{table(['File:line','Writer function','API and exact argument expression','Class','Conditional scope'],[[w['file']+':'+str(w['line']),w['function'],w['text'],w['classification'],w.get('preprocessor_context','UNKNOWN')] for w in writers])}

{scope}
''')
def votetable(token):
    vc=[c for c in calls if c['callee']=='vote' and c['arguments'] and token in c['arguments'][0]]
    return table(['Source','Policy function','Vote client / enable / value'],[[c['file']+':'+str(c['line']),c['function'],' / '.join(c['arguments'][1:])] for c in vc])
write('USB_ICL_OWNERSHIP.md',f'''
# USB ICL: not closed

Protected numeric field0x1370 has one parameter-dispatch site. Final programmer also writes mode0x1366, override0x1365, suspend0x1340 and reruns AICL0x1644. Numeric code<=40 would enforce2A only if the proved active mode actually follows that register; current donor provides neither a board-specific final clamp nor the required mode proof.

{table(['Source','Can raise effective ICL / exceed2A?','Bypass clamp or direct hardware?','Old value/restoration'],[
['DT usb-icl2A','Sets policy; a removed smaller vote can raise the election','Not immutable board guard; parse does not replace hw_max','Removal/unplug can expose HW_LIMIT'],
['hw_max default3A','YES,3A when it wins','Vote ->property ->encoder; direct main setter bypasses minimum','Persists after DT parse; not written before parse'],
['SDP/USB enumeration','100/150/500/900mA; cannot itself exceed2A','Mode bits, not numeric setter; USB PHY property changes policy','Prior numeric byte retained in SDP'],
['CDP / DCP / float','CDP1.5A; selected DCP2A; float100mA/USB detection','SW_ICL_MAX/DCP/USB_PSY votes; no immutable final bound','Removal/re-election changes winning vote'],
['Type-C / QC / PD','Shared source has3A high-current / external PD requests','Modes and direct properties; stock PMI632 microUSB/disabledHVDCP limits applicability','Cannot use stock disabling alone to prove every entry point'],
['AICL / weak / boost-back / OV','Settled/threshold/restart affect policy; removal can raise','Raw threshold,options,commands and smaller votes','Plug restores saved AICL thresholds; read error may retain state'],
['thermal / JEITA / moisture / OTG / user disable','Restrictions reduce; removal can increase','Vote; accepted thermal latch required in future guard','ZeroUSB vote suspends; resume removes restrictions'],
['main CURRENT_MAX or debug force','YES3A; encoder max3A','Main property bypasses USB minimum; force bypasses election','INT_MAX changes mode without rewriting number'],
['pogo / THUB','POGO1.5A; THUB2A intended','Shares logical USB_ICL/mode, GPIO routing externalowner','Insertion/removal/APSD recompute; concurrentphysicalbudgetUNKNOWN'],
['parallel split','YES aggregate unclosed; percent unvalidated','Main and peer direct property writes','No-vote split falls back to HW_CURRENT_MAX; partially applied pair retained'],
['vote removal / INT_MAX','NULL ->INT_MAX; can preserve byte3A and unsuspend','Skips parameter clamp entirely','No readback or rollback; final setter error discarded']])}

Exact chain and stale default disposition are preserved from Phase04 rather than redoing its analysis. A guarded port must replace the stale default with a conservative value, make board ceilings immutable, reject/explicitly resolve sentinels before any mode change, bound aggregate allocation, and serialize all numeric/mode/unsuspend commands through readback. None is integrated.

Full vote-source inventory (enable=false/value0 represents abstention, not0A unless enabled):

{votetable('usb_icl_votable')}

{scope}
''')
write('FCC_OWNERSHIP.md',f'''
# FCC: not closed

Primary0x1061 donor descriptor0..3A/50mA; one numeric dispatch in smb5_usb_main_set_prop. A direct main CONSTANT_CHARGE_CURRENT_MAX request bypasses FCC minimum election and accepts3A. DT HW_LIMIT2A can bound normal votes only while present and honored; debug force, direct properties and split composition still need final guards.

{table(['Owner/source','Raise/exceed possibility','Route and restore behavior'],[
['DT/profile','Positive profile/property may raise; exact stock2A remains required','HW_LIMIT andBATT_PROFILE ->FCC MIN; missingDT donor reads firmware FCC; never accept that as safety config'],
['thermal','Restriction/removal can raise; accepted latch retains strongest','FCC/CHG_DISABLE; latch design accepted, not integrated'],
['step/JEITA','Profiles/ranges supply FCC; zero JEITA vote abstains; unplug removes votes','step-chg-jeita.c workers ->FCC; reruns/restores normal election'],
['hardware JEITA','Donor current delta is nonpositive (subtracts compensation)','smblib_get_jeita_cc_delta ->FCC_DELTA; disabling HW JEITA removes reduction'],
['main user/internal property','3A direct request possible','main setter ->encoder ->0x1061'],
['charger master / secondary','Aggregate may exceed2A despite2A total election','get_fcc_split ->PL_DISABLE callback/stepper ->main+parallel properties'],
['debug / factory/runin','Force can bypass minimum; runin USB/DC suspension removal affects charging','voter force, battery property paths and sysfs policy'],
['PM/errors/re-election','No explicit master PM transaction; cached election survives callback failure','Repeated same vote may skip retry; negativeFCC ignores programming; read/set errors can retain old state']])}

For well-formed nonstacked policy with0<=slave_pct<=100, nonpositiveJEITA delta and successful ordered writes, slave<=total and master=total-slave, so algebraic sum=total before quantization. Stacked mode keeps master=total because peer current traverses its BATFET; blindly summing registers is wrong. Neither algebra proves physical topology or intermediate states. `slave_pct_store` does not check0..100: source test with200 yields4A slave and0A master from a2A election. Signed multiplies/adds can overflow; unsigned-long-to-int conversion can wrap. Require checked64bit budgets and producer validation before split, not per-primary clamps alone.

{votetable('fcc_votable')}

{scope}
''')
write('FV_OWNERSHIP.md',f'''
# Float voltage: not closed

Primary0x1070 descriptor3.6..4.8V/10mV, one numeric dispatch. Board ceiling4.4V is byte80. Generic INT_MAX saturates to4.8V/code120; zero or negative direct parameter values saturate to3.6V, which does not disable charging. Only validated board/profile data can be authoritative.

DT FV4.4V is installed as HW_LIMIT; profile/battery property values become BATT_PROFILE votes; software JEITA adds/removes FV limits; pl_fv_vote_callback forwards to main. No-vote/negative FV returns success without reprogramming, preserving older hardware. Direct main VOLTAGE_MAX and debug-force callbacks bypass the normal minimum. Battery profile switch/recovery, unplug JEITA removal and re-election can increase effective FV; none performs consolidated inhibit/readback/re-enable. No explicit SMB5 master PM resume transaction exists.

Recharge changesCHG_DISABLE/recharge config and termination/soft-JEITA can toggle enable; they do not inherently re-clamp FV. The soft-JEITA direct on write can expose previously programmed voltage independently of the disable election. Accepted thermal latch alone does not closeFV enable policy.

Parallel forwarding adds50mV to the FV property. New precision: SMB1355 VOLTAGE_MAX maps to `param.ov` named battery over voltage (2.45..5V/10mV), not a regulated float voltage parameter. Thus4.4V ->4.45V is an OV-threshold request. It cannot prove either secondary FV>4.4V or secondary FV<=4.4V. Treat the separate OV guard and physical primary/secondary voltage coupling as unresolved; do not cap this property blindly to4.4V without knowing its protection contract.

{votetable('fv_votable')}

{scope}
''')
write('SENTINEL_SEMANTICS.md',f'''
# Sentinel and arithmetic semantics

All occurrences preserved in [queries/sentinels.txt](queries/sentinels.txt) across the copied donor tree; table covers safety-relevant semantic classes and conversions. Display/gauge fake telemetry -EINVAL is not automatically a charger limit. A literal0 has different meanings in different APIs.

{table(['Value/site','Meaning / effective result','Encoder / hardware consequence','Unlimited / overflow / required disposition'],[
['INT_MAX in vote_min','Initializer, strict greater comparison; an onlyINT_MAX vote never gets a client; effective becomes-EINVAL','USB callbackNULL ->INT_MAX; FCC/FV negative no-op','Not harmless infinity; donor body tested'],
['no MIN/MAX vote','-EINVAL result, NULLclient (comment sayingINT_MAX is stale)','USB mapsNULL toINT_MAX then mode/unsuspend; FCC/FV leave oldrequests','Reject unresolved election; retain immutable ceiling/valid producer'],
['INT_MAX USB setter','Explicit skip numeric and choosehc=false,override=false','Preserves0x1370, writesmode/override, clears suspend, rerunsAICL','Autonomous selection/currentUNKNOWN; must not forward sentinel'],
['INT_MAX USB getter','ReturnsINT_MAX as function return if overrideclear; outputpointer not set there','Can be mistaken for positive status; original outputinitialized? externaluse auditunclosed','Getter sentinel is distinct from errno and encodedvalue'],
['INT_MAX FCC/FV main','Large finite signed request to genericencoder','Saturates to donor3A/4.8V; directcommands later canenable','Reject or map validated ceiling before split/encoder'],
['INT_MAX parallelmax / bcl','Unknown peer max / USBMID power budget initializer','min may impose no useful cap; inputpower/effectiveFV calculation','Use known finite peer/budget; denominator must be positive'],
['UINT_MAX / u32 force_val','No explicit UINT_MAX token in fiveprimaryfiles; u32field admits0xffffffff','Conversion to int callback implementation-defined; may become-1; unsignedDT values also needcheck','Validate width before cast; never rely on wrap'],
['0 enabledUSB / <=25mA','Suspends input; negativeUSB also takes suspend branch','Writes0x1340 bit0, no numericzero','Does not prove battery/peer physically off'],
['0 FCC / FV generic','FCC0 code0; FV0clamps to3.6V','Writesnumeric; not guaranteedenableoff','Use explicitdisable permission, not FV0'],
['0 vote value,enabledfalse','Abstention forMIN/MAX; SET_ANY usesenabled asboolean','May raise winner/remove final vote; enabling0 vs abstaining differ','Preserveboard ceiling and valid-owner requirement'],
['JEITA FCC/FV0','Worker usesvalue?true:false, so zero removes restriction','Older profile election can be restored','Zero tableentry is not necessarily0A hardware'],
['CHG_DISABLE / INPUT_SUSPEND bool','Nonzero int converted boolean including negative','Disablevote / suspend command; !value inverse forcharging-enabled','Validate enum/bool atpolicy boundary'],
['missingDT -EINVAL','Optional defaults in donor; profile mayreadfirmware','Oldnumericstate can becomevotedprofile','Mandatory safetyconfigfail, neverfirmwarereadfallback'],
['callbackfailure / retry','Vote state/result saved beforecallback; repeatedsamevote can skipcallback','No rollback/ack; rerun forwards cached result, not new acquisition','Separatedesired/applied/verifiedgeneration; dirty until verified'],
['slave_pct kstrtoul -> int','No0..100rangecheck; truncationimplementation-defined','slave_limited*pct signed32 multiply; pct200gives4A','Reject beforecast, checked64bit arithmetic'],
['split/JEITA arithmetic','total+delta; settledmain+peer; share*pct; total-share','Negative masterUSB maysuspend while oversizedpeersharepersists; callbacksno-opnegativeFCC','Check eachoperand andaggregate; atomicinhibittransaction'],
['parallelFV +50000','Addition beforepeerOVsetter','INT_MAX+50000would overflow if forcedlargeFV forwarded','Bound voltage beforeaddition; separateOVsemantics'],
['parameterencoding','ordinarydescriptors clamp before subtract/divide; set_proc bypassesgenericclamp','Validnumerics floorencode; rawu8 truncation if customoutofrange','Boardhardmax lowerthandescriptor; validatecustomproc separately'],
['watchdog/sample/recharge0','Bitfields/timers/samplecodesnotcurrentzero','Canalterenable/restartwithoutlimitwrite','Treatastransaction-affectingmodecommands']])}

Source-algebra proof is conditional, not UB simulation. Sanitized counterexamples use representable values; do not execute known signed overflow to call it safe. Current Phase-A qcom voter retains the same no-vote/force/conversion/callback caching semantics. Its force_active debug node is0444 (donor0644), force_val remains0644 and the setter callback is still present. Restrictive mode alone does not constitute removal of a privileged debug bypass.

{scope}
''')
write('OWNERSHIP_TRANSFER.md',f'''
# Firmware-to-Linux transfer: unsafe/unproven

{table(['Order','Donor operation / evidence','Ownership significance'],[
['1','smb5_probe:3092 allocates, acquires parentregmap:3122','No physicalstate guarantee; device/USIDidentityneeded'],
['2','smb5_chg_config_init:3128 selectsPMI632 descriptor/default/revision; parse_dt:3136','Revision is not limitread; DT parsed before stale3AHWvote; missingdata mayremainoptional'],
['3','smblib_init:3141 ->qcom_batt_init ->qcom_step_chg_init ->create_votables:4642','Sharedmaster ownsFCC/FV/USB_ICL; callbacks/workobjectscreated beforeverifiedclamps'],
['4','smblib_init looksupbms/parallel; ifpeerexists stat_sw_override_cfg(false):4655','Can clearSTAToverride0x1648 bit3: hardwarehandoff beforeinit_hw; dependsregistrationorder'],
['5','registernotifier:4664 andvbus/vconn/extcon interfaces','Other asynchronousowners becomevisible; noearly inhibit'],
['6','smb5_init_hw:2039 readsFCC/FV onlyifDTnegative; alwaysreadsUSBICL/AICL defaults:2050-2066','First directnumericreads; returnvalueshereignored; inheritedstatecanbeusedasprofile/default'],
['7','init_hw changesHVDCP/STAT/mode/OTG; votesDT/profile:2185-2194; staleHW_LIMITUSB:2197','Noaggregatecommittedlimitimage; mainPSYnotyetregisteredso callbacks mayreturnsuccesswithoutwrite'],
['8','DEFAULTCHG_DISABLE falsevote:2221 enablespath; noverifiedinhibitpreceded it','Firstintendedenableaction canoccurbefore mainnumericcallbacksareavailable'],
['9','USB/main/batteryPSYregistration afterinit_hw:3179-3215','Internal/electedrequests nowcanreach finalsetters; externalpropertyclients accessible'],
['10','determine_initial_status:3230 invokesIRQhandlersinclJEITA; requestIRQs/post_init','Re-election/statusreplay canenableorreapply; noconsolidatedreadback'],
['11','cleanup/deinit/remove/shutdown','Workcancellation/modechanges; no universal verifiedoff guarantee']])}

The first physical inhibit time is **not established**. A user/thermal/no-battery/OTG vote may later inhibit, but there is no unconditional early safe-stop transfer. Inherited firmware can remain charging at unknown current/voltage while parsing; source does not disprove it. This is possible retained state, not an observation of boot firmware.

Probe failure before validated access makes no new charger requests. It does not stop an already active firmware-controlled charger. A software model must retain UNOWNED/physicalUNKNOWN and never report that merely returning an error means charging is off. The model deliberately starts with oversized inherited bytes and verifies this distinction.

{scope}
''')
write('SAFE_PROBE_ORDER.md',f'''
# Proposed probe order; blocked physical prerequisite

Candidate source commands: masked0x1042 bit0=0 stops primary charge permission; masked0x1340 bit0=1 requestsUSB input suspend. Donor usesboth and reads charger/power-path status, but supplies no authoritative safety proof for issuingeither first with inheritedUSB/OTG/pogo/secondarystate, stoplatency, accessiblepowerrail, peerpincontrolor autonomousrestart. `CHGR_CFG2.CHARGER_INHIBIT_BIT` is voltage-threshold configuration, not a justified substitute. **No safe early-inhibit mechanism is proven from available evidence.** Therefore the following is a conditional specification, not code to execute.

1. Acquire exact PMI632 USID2 register identity, required providers and exclusive policy ownership; gate all callbacks/debug/master/peer/routing actors before publication. Do not expose writable supply/regulator APIs yet.
2. Using an authoritative board/silicon stop contract, inhibit primary, USB input and all physically possible peers/routes in its proved order. Check each bus result and uncached command/status acknowledgements. If this contract is absent, remain UNOWNED and fail probe; no assumed-safe writes.
3. Once physically inhibited, snapshot limits, mode, override, APSD/AICL/JEITA/watchdog, STAT/peer enable and routing states. These describe inherited state, never replace mandatory validated stock data.
4. Validate all mandatory DT caps/profile/batt-id/thermal table and topology; keep the existing approved conservative thermal semantics. Missing/unknown data fail closed.
5. Install immutable2AUSB/2AFCC/4.4VFV guards and conservative defaults before initializing any voter callback. Replace stale3A ceiling; reject unknown/negative/INT_MAX values before arithmetic or mode changes.
6. Initialize votes/providers privately with a held inhibit token; prohibit direct raw and externally forced callbacks from changing enable permission. Bind peer by board identity, not global name.
7. Reconcile requested and inherited mode under inhibit; program primary and peer limits using checked aggregate budgets and proper parameter meanings. Keep autonomous mode controls in the proved restricted state.
8. Uncached readback verifies encoded limits, active mode, suspend/charge status and peer allocation/enable state for one generation. Re-read if asynchronousstatuschanges; command echo alone is insufficient.
9. Publish interfaces/IRQs only with guard enforcement active. Release inhibit once configuration,mode,limits,aggregate andreadbackare verified. Every asynchronous transition must use the same coordinator.
10. On suspend/remove/error, revoke permission and invalidate generation; acquire confirmed inhibit if transportallows. Onresume re-read/reprogram/reverify before re-enabling; retry cannot reuse an unverified cachedvote.

Stop-contract unknown or failedack ->no permission; physicalstateUNKNOWN ifaccess fails. This prevents new unbounded Linux requests but does not retroactively bound firmware. Kernel prototype remains prohibited.

{scope}
''')
# All required transitions plus adjacent restoration and debug/worker paths.
modes=[
('Cable unplug','usb_plugin_irq_handler ->smblib_usb_plugin_locked /smblib_uusb_removal; typec_src_removal','USB/PD/DCP/SW_ICL/JEITA/PLvotesremoved orreset','float/AICL/frequency/STATrestore; election ->mainsetters','Oldfloat_cfg/defaultAICL; removedvote exposesolder/higherrequest'),
('Cable plug','usb_plugin_irq_handler ->smblib_usb_plugin_locked','attach/PL_DELAY/SW_ICL','AICLthresholds,freq,notifications,rerunAPSD','No universal inhibit/readback'),
('SDP','update_sw_icl_max /smblib_handle_sdp_enumeration_done /USBPHYpowerproperty','SW_ICL_MAX/USB_PSY','set_sdp_current modebits; suspendclear','NumericICLcanremainold'),
('CDP','smblib_handle_apsd_done ->update_sw_icl_max','SW_ICL_MAX1.5A','mainICL ->mode/AICL','No finalboardtransaction'),
('DCP','same','DCP/SW_ICL2Aselectedstock','mainICL ->mode/AICL','3AHWceilingstillexists'),
('APSD completion/rerun','usb_source_change_irq_handler /smblib_rerun_apsd','USBclassification/SW_ICL','CMD_APSD; typeupdate ->ICL','Autonomousselectionnotverified'),
('AICL completion/ICLchange','icl_change_irq_handler ->smblib_icl_change_work; battery status_change_work','PL_ENABLE_INDIRECT/PL_DISABLE','split_settled ->main/peerICL','Settledobservationnotceilingproof'),
('HVDCP/QC authentication/adaptive','smblib_handle_hvdcp_* /smblib_hvdcp_adaptive_voltage_change /smblib_dp_dm','QC/SW_ICL; pulseICL_DOWN','CMD_HVDCP/frequency/adapterallow','Stockdisabled butsharedentrypointsneedguard'),
('Pogo insertion','APSDGPIOclassification /USBPHY ycable work','SW_ICL_MAX1.5A; THUB2A','ICLoverride/AICLrestart/routingGPIO','PhysicalsharedpathUNKNOWN'),
('Pogo removal/input switching','same plusVBUSdisable/uusb_otg_work','USBtype/elections','pogo_path_enable(GPIO130/94)','IgnoredGPIOerrors; coexistencenotinterlocked'),
('Charging disable','battproperty/thermal ->CHG_DISABLEcallback','USER/THERMAL/DEFAULT/DEBUG SET_ANY','0x1042 bit0clear; possibleUSB0vote','No physicaloffack'),
('Charging enable','same orinit_hw','disablevotesremoved','0x1042 bit0set; USBunsuspend','No unifiedrevalidation'),
('Thermal level change','smblib_set_prop_system_temp_level','FCC/CHG_DISABLE','policycallbacks ->limits/enable','Acceptedstrongerlatch required; notintegrated'),
('JEITA region change','step-chg status_change_work /batt_temp_changed_irq_handler','JEITAFCC/FV/USB; FCCrerun','HWJEITAengine; softrecoverdirectoff/on','Explicitenableelectionbypass'),
('Battery profile selection/switch','step-chg get_config_work /batteryproperty /jeita_update_work','BATT_PROFILE/STEP/JEITA','FV/FCC/JEITAthresholdbatchwrites','No strictmandatoryhandovergeneration'),
('System suspend','No SMB5 masterdev_pm_ops; providers/PHYPM canchangeevents','No explicitmasterfreeze/inhibitcontract','Outstandingworks/transport/providerbehavior','AbsentPMhooknotproofstateunchanged'),
('System resume','No masterrestorehook; PHYproviderresume/propertynotifications','Possible USB/PL/newvotes','No verifiedlimit/mode restorationtransaction','Firmware/reset/transportstateUNKNOWN'),
('Watchdog bark/bite','wdog_bark_irq_handler; init_hw WDconfig','status/policyworknotification','0x1643 pet;0x1653 clearsbite-disable','Pet/returnnotlimitverification'),
('Charger fault recovery','usbin_uv_irq_handler /usbin_ov_irq_handler /boost_back_work /arb_monitor_work','WEAK_CHARGER/BOOST_BACK/OV/PLvotes','AICLthreshold/restart/frequency; election','Transporterrorcanleavepartialstate'),
('USB role /OTG source-sink','smblib_vbus_regulator_enable/disable /smblib_uusb_otg_work /typec handlers','OTG/SW_ICL/PD','0x1140,rolebits,GPIO94/130,STAT','MultipleGPIOowners; OTGenableonlylogsdisablepogo'),
('Parallel enable','PL_DISABLEcallback /status_change_work /pl_update_work','PL_DISABLE/PL_ENABLE_INDIRECT/FCC','main+peerICL/FCC/FVOV;STAT pin','PeerenablebeforeitsICLwrite'),
('Parallel disable/missing','PL_DISABLEcallback /pl_disable_forever_work','PL_HW_ABSENT/ICL_CHANGE','peerINPUT_SUSPEND,splitbacktomaster; autonomousvote removal','No verifiedphysicalabsence'),
('Forced recharge','battRECHARGE_SOCproperty','FORCE_RECHARGEtrue;50ms;false','CHG_DISABLEcallback','Vote/transportfailuresnottransactionallyhandled'),
('Termination','chg_state_change_irq_handler; softJEITA recovery','statuschange/FCCrerun','0x1042 rawtoggle onJEITAnormalrecovery','No FV/FCCreclampatrawenable'),
('Battery presence/removal','batt_psy_changed_irq_handler; profileworker presencechecks','STEP/JEITAunvotes/profileinvalid','PSYnotifications; no universalinhibit','Unknownbattery/profilemustblockfutureport'),
('Vote removal/re-election','vote /rerun_election; unplug/JEITA/user/debug','AllMIN/MAX/SET_ANY','Cachedresult ->callbacks ->main/peer','NULL/-EINVAL/INT_MAX; no rollback'),
('Direct main property update','smb5_usb_main_set_prop','None','FCC/FVencoder;ICLmode/suspend','BypassesMINelection'),
('Debug force /disable force','pmic-voter force_active_set; targetqcom variant','Forceoverride /restorecachedelection','Directcallbackwithu32force_val','No immutablehardbound'),
('Factory/runin /ship','battCHARGING_ENABLED/set_ship_mode;moisturefactorymode','USERUSB/DC;peerdisable','GPIO/shipmode/clock;factorydetectbits','Modecommandsoutsideconsolidatedguard'),
('Moisture protection/recovery','smblib_moisture_protection_work/alarm','MOISTUREUSB0voteon/off','factorydetect/water/IRQcontrol','Releasevote canrestoreolderICL'),
('Flash activation /torch priority','smb5_mainFLASH_ACTIVE /schgm-flash.c','USB_ICL/FLASHpolicy','flashboost/priority,freq,AICL','Input/boostcouplingneedsguard'),
('Remove/shutdown/cleanup','smb5_remove /smb5_shutdown /smblib_deinit;peerremove','callbackteardown','BC1.2enable/force5V/rolechange/peerdisable','No globalverifiedstop; in-flightownershipunclosed'),
('FCC stepper /restriction/sysfs split','fcc_stepper_work /restrict_chg_store /slave_pct_store','FCC/PL_DISABLE/re-election','Independentmain/peerpropertyupdates','Unvalidatedpct andintermediateallocations'),
('IRQ/work errors and retry','All writer callers; qcom_vote callbackfailure','CachecommitsdespitefailedI/O','Partialimage; some errorsignored','Samevote mayskipretry; needdirtygeneration')]
(R/'queries/mode-transitions.json').write_text(json.dumps([dict(name=a,trigger_callback=b,votes=c,setter_raw=d,gap=e,final_revalidation='ABSENT/UNPROVEN in donor; proposed shared guard transaction required') for a,b,c,d,e in modes],indent=2)+'\n')
write('MODE_TRANSITIONS.md',f'''
# {len(modes)} runtime transition classes audited

All23 minimum requested transitions are included, with separate plug/unplug/pogo/enable/disable cases and11 adjacent ownership changes. Count is distinct policy transition classes, not IRQlines. Callback/source registrations are preserved in queries/callbacks.txt and reverse graph. Every row lists trigger/callback,votes,setter/raweffects and closure gap. **No row has a proved production final guard/revalidation transaction.** Proposed closure for every row is revokepermission ->provedinhibit ->resolveboundedpolicy ->programprimary/peer/mode ->uncachedverify ->conditionallyenable; unknownstateerrors retaininhibit/UNKNOWNphysicalstatus.

{table(['Transition','Trigger / IRQ / work','Votes modified','Setters / raw writes','Missing final revalidation / clamp'],modes)}

Framebuffer events are not PM callbacks; accepted conservative thermal design needs no displaynotifier. No thermal event analysis is repeated here. Source presence of shared Type-C/QC/DC/PM855B branches is not proof they are stock active, and stock disabling does not close directproperty/debug/rawinterfaces.

{scope}
''')
nodes=read('raw/stock/candidate-019.json');base=read('raw/stock/candidate-001.json')
proof=dict(overlay=[n for n in nodes if n['path'].startswith('/fragment@36')],
           i2c_fixup=next(n for n in nodes if n['path']=='/__fixups__')['properties']['i2c_2'],
           base=[n for n in base if n['path']=='/soc/i2c@78b6000' or n['path']=='/__symbols__'])
(R/'queries/parallel-dt-evidence.json').write_text(json.dumps(proof,indent=2)+'\n')
write('PARALLEL_CHARGING.md',f'''
# Parallel path cannot be excluded; aggregate not proved

Reuse of selected Phase02 data: candidate019 fragment36 targets `i2c_2`; candidate001 resolves that symbol to `/soc/i2c@78b6000` with statusokay. Overlay children `qcom,smb1355@8` and `@c` are I2CPMIC wrappers; each child `qcom,smb1355-charger@1000` is compatibleqcom,smb1355,statusok,parallel-mode1,disable-ctm,hardwaredie-temperaturemitigation. Missingancestorstatus defaults enabled in DT. StockCONFIG_SMB1355_SLAVE_CHARGER=y andCONFIG_SMB135X_CHARGER=y. Evidence [queries/parallel-dt-evidence.json](queries/parallel-dt-evidence.json). Exactstock DT therefore describes enabled parallel paths; it does not prove either/both physically populated. Prior Phase02 explicitly left population UNKNOWN; that remains unchanged.

Power_supply enum1 is USBIN_USBIN; defaultproviderbattery-FET mode is NON_STACKED unlessstackedpropertyexists (not onthesechildren). Master is `main` (SMB5), inputclassification `usb`, secondary globally named `parallel`; both providerdescriptionsuse thatname. Registrationorder/name lookup cannot uniquely establishwhich board device is owned. Future topology must bindfwnode/controller/address andprovepeerabsenceor safeinhibit. Simply compilingoutpeerorassumingunused would hide the gap.

NormalFCC: total_elected, delta<=0, effective=max(0,total+delta); slave=min(effective,bcl)*pct/100 cappedpl_fcc_max; nonstackedmaster=max(0,total-slave). At validatedpct50 and2Atotal the intendedsplit is1A+1A, not2A+another2A. Stacked variant keepsmaster2A becausesecondarypassesBATFET. This intendednormalalgebra does not make a2A **master-only** guard anaggregateguard. Badpct200 is source-allowed andtested to4Aslave from2Atotal. Directproperties canindependentlyprogram primary3A orpeer6A. PeerFCC descriptor0..6A/25mA; PMI632FCC0..3A/50mA. Hardwareadvertisedmax canbeINT_MAX (SMB1355); onlySMB1354 capped2.5A. Alllimits must beboardbudgeted beforeallocation.

USB split usesmainsettledICL+cachedpeersettled, thenpct; totalrequest fromUSB_ICLelection orHW_CURRENT_MAX onnegativeelection; main=total-slave. `split_settled` reducesmainfirst beforeincreasingpeer andpeerfirst beforeraisingmain. This ordering intendsbudgetconservation for valid old/newvalues, but absentverifiedstate, read/writefailure, badpct andcachedpeer mismatchpreventproof. Signedaddition/multiplication/subtraction canoverflow.

Enableconditions include indirectPLenable fromsettledICL, voltage/currentvotes, FCCmin, userdisable, delay, presence andhardwareabsencevotes. Failures can schedulepermanent-disable fallback and removeautonomousoverridevote; sourceignored settererrors/cachedstates stillneedconfirmation. SMB1355 `CURRENT_MAX` enablespeer beforewriting itsnumericICL; oldICLcan briefly remainactive. Input_suspend writeswatchdog,charge-enablesource/polarity (pinvscommand),bandgap; a cachedsame-state shortcut skipsallwrites. PrimarySTAT/SMB_EN commandcouplespincontrol; exactelectricalwire/latencyUNKNOWN.

PeerVOLTAGE_MAX programsbatteryOV threshold2.45..5V/10mV; primaryFV+50mV is4.45VOVthreshold, not proved regulatedFV. Needsappropriate protectionconstraintsandverifiedbatteryvoltageownership ratherthanblindperproperty4.4Vclamp. AggregateUSB<=2A, aggregateFCC<=2A, regulatedbatteryFV<=4.4V remain UNPROVEN.

{scope}
''')
write('POGO_OWNERSHIP.md',f'''
# Pogo ownership: logical USB policy; electrical gap

Exact preserved board data: TLMM USB-state86,pogo-state90,OTG-enable94,pogo-enable130,OVP25; USB-ID124 and PHY Y-cable strap127 are separateintegrationinputs. Numericphandle0xa is stock TLMM linkage, not portableprovideridentity. Pogo is present and donor explicitly calls itPOGOcharging, with1.5Arequest; THUB/Y-cable pathrequests2A in the non-P407 stockconfiguration. Do not suppressY-cable/P407branches to inventclosure.

`smblib_get_apsd_result` samplesactive-low USB/pogoGPIOs and selectsPOGO whenUSBabsent,pogopresent. Both-present keepsUSB/APSDclassification ratherthanenforcingamutualexclusioninterlock. Numeric ICL flows throughUSB_ICLvotable/mainsetter/0x1370, withpogooverride andAICLRESTART. No independentpogo numericlimiter/power_supply is implemented in the fivechargerfiles. This proveslogical reuse, not thatphysicalpogo passes through the same limitedinput. Independentupstreamlimiter andconcurrenttotalbudget areUNKNOWN withoutwiringevidence.

`pogo_path_enable(true)` setsOTG-enable94low thenpogo-enable130low;false reversescontrolorder (pogohigh thenOTGhigh). GPIOdirection/outputreturns are ignored,helpervoid; norouteverification. VBUSenablewrites0x1140 bit0 afterlogging“disablepogo” but does not actuallycallroutehelperthere; disablemayre-enablepogo whenYcablesupportfalse. uusb_otg_work alsochangesrouting. USBPHY directlywritesGPIO94 atlines2221/2237, anindependentowneroutsideSMB5.

Insertion/removal orUSBrole/APSDchangescanreelectICL andunsuspendinput;1.5Aintendedpogo request doesnotcloseINT_MAX,3AHWfallback, directproperty, peerorconcurrentinput paths. Both-presentstate, unknownGPIOread/error andfailedGPIOwrite must blockpermission untilan authoritativeinterlock/budgetcontract is available. Aninput routingreadback isseparatefromPMIC commandreadback; GPIOoutputleveldoesnotproveconnectorpathcurrent.

{scope}
''')
write('BYPASS_AUDIT.md',f'''
# Direct-write bypass disposition

Countdefinition: four named primary control write sites to the requested five settings bypassnumericparameterencoding: threecharge-enable andoneinputsuspend. **Two sites (soft-JEITA off/on) bypassCHG_DISABLE election**. Ordinaryenablecallback andsuspendhelper are knownpolicyhelpers but notguarded/readbacktransactions. Zero separatelynamed direct numericUSB/FCC/FV writes werefound in thefive-fileprimaryset. The genericencoder'sdynamicparam->reg write isone sharednumeric rawsink, notan additional field-specificbypass.

{table(['Site','Class / current behavior','Required production disposition','Result'],[
['smb5-lib.c:1338 CHG_DISABLEcallback','NORMAL_SETTER ->0x1042 bit0; nofinalverify','Route throughsharedpermissiontransaction; enableonlyafterverifiedgeneration','OPEN'],
['smb5-lib.c:2804 softJEITA off','ERROR_RECOVERY ->full0x1042=0','Replace withhelddisabletoken undercoordinator; preserveotherfields byprovedmask','OPEN'],
['smb5-lib.c:2810 softJEITA on','ERROR_RECOVERY ->full0x1042=1 withoutvote','Remove directenable; re-electguards andverify beforepermission','OPEN'],
['smb5-lib.c:548 USBsuspend','MODE_TRANSITION ->0x1340 bit0; negatives/0/INTMAXunsuspend','Guard suspendclear togetherwithlimit/modeownership; readstatus','OPEN'],
['smb5-lib.c:103/109/114 full/bulk/mask wrappers','DIRECT_RAW_WRITE genericaddresses unrestricted','Singledevice-awareprotectedwrite API; preflight everyaddress/mask/span','OPEN'],
['main setter numeric /INTMAXmode','NORMAL_SETTER bypassesvotable; INTMAXskipscode','Mandatoryclamps beforemode branch plusrawencoder guard','OPEN'],
['mode/APSD/AICL/JEITA/watchdog/STAT/flash','INITIALIZATION/MODE/IRQ restoresandcommands','All inventorysitesclassified; defineperfieldallowedtransitions/fixed-safeproof','UNPROVEN fixed-safety'],
['SMB1355 enable/ICL/FCC/OV andsecureunlock','PARALLEL_PATH separatebus/limits/pincontrol','Guardaggregate/deviceidentity/enableorder andseparateOVcontract','OPEN'],
['GPIO94/130andPHY94','MODE_TRANSITION multipleowners','Exclusiveboardrouteowner andverifiedinterlock','OPEN'],
['donor/targetforceinterface','DEBUG_INTERFACE callbackoutsideMIN','Removeproductionforce orenforceguard downstream;0444aloneinsufficient','OPEN'],
['factory/runin/shipproperty','FACTORY_TEST/normalproperty modes','No enableorunsuspend outsidecoordinator; explicitlyreviewshipandfactorybits','OPEN'],
['native regmapdebugfswrite','Notcompiled: #undef REGMAP_ALLOW_WRITE_DEBUGFS','Noactivegenericdebugwrite atpinnedtarget; read-onlyregisterview','EXCLUDED'],
['otherMFD/directSPMIhelpers','UNKNOWN kernel-wideownership','Audit/blockalternativeaccess toprotecteddevice/peripheral','NOT EXCLUDED']])}

Broaderinventory:{counts['writer_sites']} sites includingnumeric,mode,transport,secondaryandGPIOs; not{counts['writer_sites']} independentcorebypasses. Per-siteclass/conditional/address/maskargument inREGISTER_WRITER_CLOSURE.md andqueries/writers.json. Rawunknownsarekeptopen. No productionremoval/rerouteis claimed: userpermitsprototypeonlyaftercompleteproof,whichhasfailed.

{scope}
''')
write('GUARD_ARCHITECTURE.md',f'''
# Required six-layer design

Invariant applies to allproductionrequests: USB<=2,000,000uA, aggregateFCC<=2,000,000uA andregulatedbatteryFV<=4,400,000uV. These are boardlimits, notPMICelectricalratings. Lowerprotocol/thermal/JEITA budgets stillapply. A registercodebounddoesnotaloneprovephysicalcurrentwhenmodes/peerscanselectanotherpath.

{table(['Layer','Necessary design / enforcement'],[
['1 Mandatory safetyconfiguration','ValidateDT2A/2A/4.4V plusprofile,batt-id,thermal andtopology; failmissing/malformed/unidentified data. Do notusehardwaredefaultasconfiguration.'],
['2 Conservativeinternaldefaults','Remove persistent3Aboardfallback; startpermissionfalse,unknownlimitsinvalid; do notinitializefirmwareUNKNOWNas0/off.'],
['3 Votableoutput','Immutableboardbudget, boundsbeforechecked64bitsplit; rejectINTMAX/negative/no-valid-owner; forceandvoteremovalstillpassthroughguard; failedcallbackmarksdirty.'],
['4 Parameter/modesetter','Boardboundbeforecustomencoder/mode branch; FVmin/quantizationverified; SDP/HC/override/AICL/unsuspendareonecoordinatedtransaction, notjustnumericclamp.'],
['5 Exclusivehardwareguard','Identity=(controller,USID/address,peripheral,field). Validatefullbyte,maskedmerge andeachbulkbyte beforeanywrite; protectedmode/enablewritesneedtransactiontoken; guardedpeeraggregateandGPIOowner. Noexportedrawescape/debugforce.'],
['6 Post-writereadback','Uncachedencodedlimit plusmode/status/peer/routeverification. Synchronousbuscompletionisnotphysicalstop. Enableonlyafterverifiedgeneration andexternalstopcontract.']])}

Coordinator states: UNOWNED ->INHIBITING ->VALIDATING ->INHIBITED ->ARMED; SUSPENDED/FAULT/REMOVED revokepermission. Register-readfailure, generationchange orprovideruncertainty marksdesired!=applied!=verified. AllIRQ/work/property/debug/init/PMcallbacksenqueueboundedpolicy; no callback directlyunsuspends/enables. Freezeor serializeevents duringtransaction, donotrelyonindependentvoterlocks toserializewholecharger. No mutexshouldspanbackcalls intoothervotables/providerswithoutalockorder; need explicitworkqueue/epoch design.

Two-phase budgethandover underverifiedprimary/peerinhibit: set/verifyallfiniteallocationlimits,mode/OV/route; verifyaggregate foractualnonstacked/stackedtopology; releaseonlyvalidpaths. Optionalmissingpeer safe-degradationallowed onlywhenboardabsence/disablecanbeproved; physicalUNKNOWN isnotoptionalabsence. Per-peer2Acaps donotboundaggregate2A. Read-onlynodepermissions alonearenotdebugcodeexclusion.

Hostspecification tests these request/permission rules underexplicitphysicalcontracts. Real contractdefaultsUNKNOWN, so noI/O/enablepermission. No guardexistsinproductionSMB5. Architecturedoesnotreplace missingPMIC/boardevidence and gate staysCLOSED.

{scope}
''')
write('READBACK_VERIFICATION.md',f'''
# Readback and acknowledgement design

Native parent regmap: qcom-spmi-pmic.c uses16-bitregister/8-bitvalue,max0xffff anddefaultREGCACHE_NONE; perSPMIdeviceUSID identity matters. regmap-spmi extendedwrite is synchronous throughSPMIarbiter; pmic_arb_wait_for_done pollsDONE/error for up to1000us andreturnsdenied/failure/dropped/timeout errors. This is completion of a bus command, not proof thatcharger current has ceased or a newmodehas settled. Bothrawsources andqueries are preserved.

{table(['Setting','Readback/decode evidence','Need beforepermission / autonomous caveat'],[
['USBnumeric0x1370','smblib_get_charge_param readsbyte; decodecode*50mA','<=40, verifiedmode/override andSDP bits; AICLsettled/maxstatus separatelyread; INTMAXgetterreturnnotactualcurrent'],
['FCC0x1061','code*50mA','<=40 plusJEITAcompensation/engine andactualpeeraggregate'],
['FV0x1070','3.6V+code*10mV','<=80; hardwareJEITAvoltagebehavior andsecondaryvoltagecouplingneeded'],
['charge enable0x1042 bit0','genericregmapread possible; donorstatus1/5 getters','Commandecho plus0x1006 statusdisabled/inhibited etc withdocumentedlatency; donornomandatoryhandshake'],
['USBsuspend0x1340 bit0','commandpluspower-path0x110b bit6 source-read','Confirmstatus,activeinput andpeerpaths; physicalstop notassumedfrombit alone'],
['ICLmode0x1366 /override0x1365','SDPgetter andloadconfigreadexist','Verifyselectedmode/priority/HCnumericownership; AICL/autonomousbehaviorcannotbedecodedfromnumericbytealone'],
['APSD/QC/AICLcommands','status0x1307/08/09,0x1106-0a','Self-clearingcommands notcomparedasstaticbyte; requiredocumentedcompletion andboundsduringtransition'],
['JEITAthreshold/engine','readableviaregmap;16-bitBEthresholds','Verifybatchspan andprofilemapping; autonomousreductionscanchangeeffectivecurrent'],
['secondarySTAT0x1648','readcommandbits','Needpeerpin/STATstate plussecondarycfg/enableack; hardwarefollowermaychange'],
['watchdog0x1643/51/53','configreadable;petcommandcanpulse','Needrevalidateafterbite/reset; configurationdoesnotprovepersistentlimits'],
['SMB1355ICL/FCC/OV','providerget_charge_param andprops;differentencodings','Verifyidentifiedpeer andaggregate; OVnotFV; cacheddisabledshortcutnotphysicalack'],
['GPIOpogo/OTG','GPIOlevelreadpossible','Level!=electricalrouteproof; boardinterlock/settling/currentpath needed']])}

All numericdescriptors allowreliable donordecode forvaluesinrange; reserved/out-ofdescriptorcodes must reject, notbeclampedintovalidreadback. Readactualuncachedbytes aftereachwrite andagainattransactioncommit; checkgenerationandmode-stability. No maskoverwriteofunrelatedbitwithoutcurrentvalidimage. Ifbuswrite succeedsbutreadmismatch/failure, clearpermission, markfault, attemptonlyprovedsafeinhibit; ifthatfailsactualphysicalstateUNKNOWN. TimeoutstocheckstatusmustcomefromauthoritativePMICsemantics ratherthanarbitrarydelay.

Alternateevidence forself-clearingcommands isdocumentedstatuscompletion; forphysicalstop isdocumentedcharger/powerpath/secondaryack (possibly independentvalidatedroutingmonitor). None isprovencomplete here. AICLsettled observationdoesnotguarantee afutureupperbound; changingcable orroute requiresrevalidation. No hardware readback wasperformed.

{scope}
''')
failure=[('DT missing','PROBE_FAIL','No authoritativecaps; do notreadfirmwaredefault'),('DT malformed','PROBE_FAIL','Types/ranges/structuremustvalidate'),('batt-id missing','PROBE_FAIL','No safeprofileselection'),('batt-id unknown','PROBE_FAIL','No nearest/guessedprofile'),('profile not found','PROBE_FAIL','No hardware/defaultprofilefallback'),('thermal table missing','PROBE_FAIL','Approvedlatchrequiresvalidatedtable'),('USB limit missing','PROBE_FAIL','No3Afallback'),('FCC missing','PROBE_FAIL','NofirmwareFCCfallback'),('FV missing','PROBE_FAIL','NofirmwareFVfallback'),('raw write failure','CHARGING_INHIBITED','Revokepermission; dirtygeneration; physicalUNKNOWNifstopunconfirmed'),('readback mismatch','CHARGING_INHIBITED','Noenable; reconcileonlyunderprovedstop'),('vote failure','CHARGING_INHIBITED','Cachedvoteisnotapplied; retriesmustperformI/O'),('charger-master missing','PROBE_FAIL','Callbackno-op successcannot establishlimits'),('secondary charger missing','CHARGING_INHIBITED','DTdescribed/possiblepeer; requirephysicalabsence/inhibitproof'),('pogo state unknown','CHARGING_INHIBITED','No guesswhichinputorrouteisenabled'),('resume restore failure','CHARGING_INHIBITED','Suspendgenerationinvalid; noresumepermission')]
write('FAILURE_MATRIX.md',f'''
# Sixteen required failure modes

Each failure makeschargingpermissionfalse. PROBE_FAIL describesLinuxresult, notphysicalfirmwareoff. Ifalreadyownedwithverifiedinhibit, retainit; ifaccess/stopcontractisunknown markphysicalUNKNOWNandissue noassumed-safecommands. Every runtime failureattemptedstopmustuseprovedcontract. No safety-criticalcaseisALLOWEDbydefault.

{table(['Failure','Disposition','Reason / handling'],failure)}

SAFE_DEGRADED_MODE may be specified later for a peer proven physically absent/disabled or a pogo input proven isolated, with independentlyvalidatedprimarycaps/route andreadback. Currentevidenceallowsno such exemption. ALLOWED is only fullyvalidatedconfigurationandverifiedtransactionwithnownfault,validprofile,knowninputs andaggregatecontract. Donor callbacks often returnsuccesswhenmainabsent/negativevote,orignore errors: thatbehaviorfails thismatrix.

Hostmodel configurationvalidity consolidates allmandatoryDT/profile/batt-id/thermalfailures into invalidconfig; stagefaults/mismatches exhausttransport/ackfailures. Missingmain/peer andunknownpogo requiretheadditionalprovider/routegates, notonlyconfigbool. Hardwarephysicalinhibitionstillrequiresunresolvedackcontract.

{scope}
''')
write('STATE_MACHINE_TESTS.md',f'''
# Host state-machine and source characterization results

Memory-only files [tests/state_machine.py](tests/state_machine.py), [tests/raw_guard.py](tests/raw_guard.py), [tests/donor_tests.c](tests/donor_tests.c), [tests/donor-excerpts.h](tests/donor-excerpts.h). Extraction receipt records sixunchangedsourcebodyhashes; mocktransport/structures replacekernel/hardware. No actualchargeraccess.

{table(['Test','Measured result'],[
['Categoricalpolicygrid',str(model['categorical_combinations'])+' combinations: config,cable,input,thermal,JEITA,PM,parallel,votepresence,sentinel'],
['Exhaustivefive-eventtraces',str(model['exhaustive_five_event_sequences'])+' traces over10events includingremoval,INTMAX,thermalrecovery,PM,fault'],
['Deterministicpropertytraces','4,000 x80events;57-eventalphabet; seed0x505632'],
['I/Ofault/readbackmismatch','216cases at18stagepoints acrossUSB/POGO/BOTH andpeeron/off; recoverysubsequences'],
['Totalstatemodel',f"{model['transitions']:,} transitions;{model['assertions']:,} assertions PASS"],
['Rawguard',f"{raw['assertions']:,} assertions PASS: byte/mask/bulk,identity,unknownoldbyte,commandtoken,addresswrap"],
['Exactdonorcharacterization','Sixfunctions;fivecounterexampleclasses; ASan/UBSan PASS'],
['HostCcompiler','Clang22.1.8; -std=c11 -Wall -Wextra -Werror; zero emitteddiagnostics; explicitlyscopedunusedlegacyparameterexception'],
['Productionsourceproof',f"{checks['characterization_pass']} characterizationPASS;{checks['production_fail']} requiredsafetyobligationsFAIL (expected logicalexit2)"]])}

Outputs distinguish permission/requestedlimits from inheritedhardwareimage. Invalidconfiguration, missingcontract, PM,fault,unknowninput,invalidJEITA,removedvotes andINTMAXsuppresspermission. Allpositivefiniteceilings useboardcaps beforequantization. Nonstackedpeermodelallocates acombinedUSB/FCCbudget; actualpeerpin/wiring/OVcontract is explicitly anunprovenenvironmentpremise. Conservativethermal latch survivescable/vote/PM/faultchanges andonlyfreshlevel0recovery releasesit.

Modelinitialimage deliberatelycontains3AUSB/3AFCC/4.8VFVandcommandenabled. WhenphysicalstopcontractUNKNOWN, model emitsnowrites,requestoutputzero,permissionfalse andphysicalUNKNOWN; it doesnotclaiminheritedhardwareisofforbounded. Provencontract=true tests are hypotheticalspecificationexecution, nothardwareproof. Everyinjectedackfailure revokespermission evenif anenablewritealreadyoccurred; physicalstateUNKNOWNisreported. Physicalofflatency, autonomousintermediatecurrents andrealconcurrency are outside hostmodelproof.

Rawguardspec is anillustrativenumeric/coremodeallowlist, notcompletefieldproductionguard. It preflightsspans withoutdoingI/O. Donortests mockSDPhelper (itsmodevaluescoveredbysourceaudit); exactINTMAX/non-SDP andJEITAbodiesexerciseactualsourcecontrolflow. Anunusedclient_id inunchangedvote_min requiresalocal diagnosticexception forimportedexcerpts; nootherharnesswarningissuppressed. Output logs andJSON resultspreserved;productioncodeisuntouched.

Reproduction inWSLDebian: python3scripts/collect.py;python3scripts/audit.py;python3scripts/extract_donor.py;python3scripts/run_donor_tests.py;python3tests/state_machine.py;python3tests/raw_guard.py;python3scripts/source_checks.py (logicalexit2expected);python3scripts/reports.py. Runfromthisbundle oruseabsolutepaths. Sourcecollection requiresalreadyexistingacceptedworktreeandpriorbundles; nohardware dependencies.

{scope}
''')
write('SOURCE_CHECKS.md',f'''
# Source checks: characterization passes; safety proof fails

Reproducible [scripts/source_checks.py](scripts/source_checks.py) produces [tests/source-checks.json](tests/source-checks.json). Logicalexit2 denotesexpectedunmetproductionobligations;exit1 woulddenoteacharacterizationmismatch. Counts:{checks['characterization_pass']} PASScharacterizationchecks;{checks['production_fail']} FAILproductionobligations. Neitherregexmatchingnorapassinghostspec is aformalwhole-kernelownershipproof.

{table(['Check','Result','Kind','Evidence / counterexample'],[[x['name'],x['result'],x['kind'],x['evidence']] for x in checks['checks']])}

Searchscope/evidence: eightimplementationfiles parsedlexically, everycopieddonorC/header searchedforrawI/O,sentinels,callbacks andlimits; nativeMFD/regmap/SPMI/voters inspected. Missingexactproduction4.9.205source, Cfunctionpointerexternalclients, computedaddresses, hardwareautonomousbehavior andelectricalwiring areexplicitclosurelimits. Unconditionalwriterlists are not presentedaspreprocessedstock-callreachability. PhaseBhasacceptedcommonsupportonly, noSMB5consumerguards; no safecompileportclaim.

{scope}
''')
gate=[('USB_OWNERSHIP_CLOSED','COUNTEREXAMPLE','3A/default/main/INTMAXandpeerinputpaths'),('FCC_OWNERSHIP_CLOSED','COUNTEREXAMPLE','Primary3A;splitbadpct->4Apeer'),('FV_OWNERSHIP_CLOSED','COUNTEREXAMPLE','Main4.8Vdirect;peerOVcouplingunproved'),('SENTINEL_SEMANTICS_CLOSED','UNPROVEN','Semanticscharacterized; unguardedno-vote/casts/arithmetic'),('BOOT_OWNERSHIP_TRANSFER_SAFE','UNPROVEN','Inheritedstate/physicalearlystopUNKNOWN'),('MODE_TRANSITIONS_CLOSED','COUNTEREXAMPLE','SoftJEITAdirectenable;INTMAXmode/unsuspend;PMmissing'),('PARALLEL_PATH_CLOSED','UNPROVEN','Physicalidentity,aggregate,enable/pinordering'),('POGO_PATH_CLOSED','UNPROVEN','Electricalrouting/concurrency/limiter'),('RAW_WRITE_BYPASSES_CLOSED','COUNTEREXAMPLE','Twoelection-bypasscommands+unrestrictedrawaccess'),('<=2A_USB_HARD_INVARIANT','COUNTEREXAMPLE','Actualdonorallows3Arequest'),('<=2A_FCC_HARD_INVARIANT','COUNTEREXAMPLE','Actualdonorallows3A/4Asplitrequest'),('<=4.4V_FV_HARD_INVARIANT','COUNTEREXAMPLE','Actualdonorallows4.8Vrequest')]
write('RESUME_GATE.md',f'''
# Resume gate CLOSED

Primary classification: **MULTIPLE_OWNERSHIP_GAPS_REMAIN**. Noneof12requiredconditionsisprovedfor anintegratedproductionSMB5path. Hostconditionaldesignpassescannotchangethisgate. ExistingacceptedPhaseAcompilecompleteandthermalSAFE_STRONGERsemanticsremainvalid; theydo notestablishchargerownership.

{table(['Required condition','Proof status','Reason'],gate)}

No compile-onlykernelprototype, SMB5import, module, probe, DTchangeorhardwaredeploymentwascreated. Userpermitsprototypeonlyaftercompleteownershipproof; thatrequirementisunmet. Finalworktree/config/sourceintegrityreceiptisVERIFICATION.json. Continueonlyafternewauthoritativeevidenceaddressesphysicalstop/routingboundariesandthen sourceguardscloseknowncounterexamples; do notrepeatthermal/profile/firmwareanalysis.
''')
write('NEXT_ACTION.md','''
# One next action

Obtain an authoritative **board electrical ownership contract** for TB-X505X/PMI632: a documented safe early inhibit order and physical stop acknowledgement (including autonomous restart and secondary STAT/pin control), and the USB/pogo/SMB1355 routing/population that determines the total current and regulated battery-voltage owner. Record the exact source/revision, GPIO polarities, concurrent-input behavior and which I2C0x08/0x0c device is populated or provably disabled.

Existing source identifies command bits and GPIO intent but cannot supply the missing physical contract. A schematic/vendor charging sequence or equivalent authoritative board/silicon documentation is needed. Do not treat a kernel source comment, a host-model premise or global power_supply name as this evidence. Keep SMB5 integration and prototypes blocked; stop after this offline bundle.
''')
print(json.dumps(dict(reports=20,map_rows=len(rows),mode_transitions=len(modes),property_forwarders={k:{a:b for a,b in v.items() if a!='records'} for k,v in props.items()}),indent=2))
