import collections,hashlib,json,pathlib,re,shutil
R=pathlib.Path(__file__).resolve().parents[1];S=R/'source/stock';C=R/'source/current/home/user/tbx505x/src/msm89x7-linux';RAW=R/'raw';RAW.mkdir(exist_ok=True)
def save(n,obj):(RAW/n).write_text(json.dumps(obj,indent=2)+'\n',encoding='utf-8')
def clean(t):return re.sub(r'/\*.*?\*/|//[^\n]*',lambda m:'\n'*m[0].count('\n'),t,flags=re.S)
def defs(t):
 # Lexical source index; callback invocations/PP branches remain separately recorded.
 pat=r'(?m)^[ \t]*(?P<prefix>(?:(?:static|inline|__init|__exit|const|unsigned|signed|struct|enum|long|int|void|bool|char|u\d+|s\d+|size_t|ssize_t|irqreturn_t|ktime_t|[A-Za-z_]\w*_t|[A-Za-z_]\w+)\s+|\*\s*)+?)(?P<name>[A-Za-z_]\w*)\s*\([^;{}]*?\)\s*\{'
 cleaned=clean(t)
 return [{'name':m['name'],'line':cleaned.count('\n',0,m.start())+1,'pos':m.start(),'static':'static' in m['prefix'].split()} for m in re.finditer(pat,cleaned,re.S)]
SMB=['qpnp-smb5.c','smb5-lib.c','battery.c','step-chg-jeita.c','storm-watch.c','schgm-flash.c'];QG=['qpnp-qg.c','qg-util.c','qg-soc.c','qg-sdam.c','qg-battery-profile.c','qg-profile-lib.c','fg-alg.c'];SHARED=['pmic-voter.c']
groups={'SMB5':SMB+SHARED,'QG':QG+SHARED};relbase='drivers/power/supply/qcom/'
texts={p.relative_to(S).as_posix():p.read_text(encoding='utf-8',errors='replace') for p in S.rglob('*') if p.suffix in ['.c','.h']}
current={p.relative_to(C).as_posix():p.read_text(encoding='utf-8',errors='replace') for p in C.rglob('*') if p.suffix in ['.c','.h']}
sourceproviders=collections.defaultdict(list);currentproviders=collections.defaultdict(list);exports=collections.defaultdict(list)
for root,collection,index in [('stock',texts,sourceproviders),('current',current,currentproviders)]:
 for rel,t in collection.items():
  for d in defs(t):index[d['name']].append({'file':rel,'line':d['line'],'static':d['static']})
  for m in re.finditer(r'EXPORT_SYMBOL(?:_GPL)?\s*\(\s*(\w+)\s*\)',t):exports[(root,m[1])].append({'file':rel,'line':t.count('\n',0,m.start())+1})
stocktokens=set(re.findall(r'\b[A-Za-z_]\w*\b','\n'.join(texts[relbase+p] for p in set(SMB+QG+SHARED))))
currenttokens=set(re.findall(r'\b[A-Za-z_]\w*\b','\n'.join(current.values())))
adapt_names={'wakeup_source_register','class_create','devm_regulator_register','regulator_register','of_get_named_gpio','gpio_request','gpio_direction_output','gpio_get_value','strlcpy','get_revid_data','qpnp_get_vadc','qpnp_vadc_read','power_supply_set_property','power_supply_get_property','alarm_start_relative','ktime_get_boottime','fb_register_client','fb_unregister_client'}
private_prefix=('smblib_','smb5_','qg_','qpnp_qg_','cap_learning_','cycle_count_','ttf_','storm_','schgm_','qcom_batt_','of_batterydata_','qpnp_adc_')
def classification(symbol,internal=False):
 if symbol in adapt_names:return 'PRESENT_API_DIFFERENT' if symbol in currenttokens else ('MISSING_MAJOR' if symbol.startswith('qpnp') else 'MISSING_SMALL')
 if internal:return 'MISSING_MAJOR' if symbol.startswith(private_prefix) else 'MISSING_SMALL'
 if symbol in ['read_otg_id_adc','check_y_cable_status','ycable_need_support','off_mode','using_battery','lct_backlight_off','LctIsInCall','LctThermal','lct_therm_lvl_reserved']:return 'STOCK_PRIVATE'
 if symbol in currenttokens:return 'PRESENT_API_DIFFERENT' # existence is not signature/semantic proof
 if symbol in sourceproviders:return 'STOCK_PRIVATE'
 return 'UNKNOWN'
graphs={};headerrows=[];symbolrows=[]
for group,names in groups.items():
 build={relbase+p for p in names};closure=set(build);queue=list(build);edges=[]
 while queue:
  p=queue.pop();t=texts.get(p,'')
  for delim,name in re.findall(r'^\s*#\s*include\s*([<"])([^>"\n]+)',t,re.M):
   target=('include/'+name) if delim=='<' else str(pathlib.PurePosixPath(p).parent/name)
   if target not in texts and delim=='<':
    target=next((a for a in ['include/uapi/'+name,'arch/arm64/include/uapi/'+name,'include/uapi/asm-generic/'+name.split('/')[-1]] if a in texts),target)
   edge={'from':p,'include':name,'target':target,'stock_file_preserved':target in texts,'current_file_exists':(C/target).exists()}
   edges.append(edge)
   if target in texts and target not in closure:
    closure.add(target)
    if delim=='"' or re.search(r'qpnp|pmic-voter|batterydata|qg-|fg-alg',target):queue.append(target)
  # generic kernel transitive includes treated as subsystem graph, not new port objects
 functions={d['name'] for p in build for d in defs(texts[p])};calls=collections.defaultdict(list)
 for p in sorted(build):
  t=clean(texts[p]);ds=defs(t)
  for m in re.finditer(r'(?<![\w])([A-Za-z_]\w*)\s*\(',t):
   name=m[1]
   if name in {'if','for','while','switch','return','sizeof','typeof','__typeof__','defined','do'}:continue
   if any(d['name']==name and abs(d['pos']-m.start())<160 for d in ds):continue
   line=t.count('\n',0,m.start())+1
   if len(calls[name])<12:calls[name].append({'file':p,'line':line})
 symbol_list=[]
 for name,refs in sorted(calls.items()):
  internal=name in functions
  row={'symbol':name,'group':group,'kind':'INTRA_STACK' if internal else 'EXTERNAL_CALL_OR_MACRO','references':refs,'stock_providers':sourceproviders.get(name,[]),'stock_exports':exports.get(('stock',name),[]),'current_providers':currentproviders.get(name,[]),'current_exports':exports.get(('current',name),[]),'current_token_present':name in currenttokens,'classification':classification(name,internal)}
  symbol_list.append(row);symbolrows.append(row)
 graphs[group]={'build_sources':sorted(build),'header_closure':sorted(closure-build),'include_edges':edges,'symbols':symbol_list}
 for p in sorted(closure):
  exists=(C/p).exists();typ='source' if p.endswith('.c') else 'header'
  if exists:cl='PRESENT_API_DIFFERENT' # Presence alone is not a blanket header ABI proof.
  elif p.startswith('drivers/power/supply/qcom/'):cl='MISSING_MAJOR' if p.endswith('.c') and pathlib.PurePosixPath(p).name not in ['pmic-voter.c','storm-watch.c','schgm-flash.c','qg-profile-lib.c'] else 'MISSING_SMALL'
  elif re.search(r'qpnp|pmic-voter|batterydata|qg',p):cl='MISSING_SMALL'
  else:cl='UNKNOWN'
  headerrows.append({'group':group,'file':p,'kind':typ,'current_same_path':exists,'classification':cl,'sha256':hashlib.sha256((S/p).read_bytes()).hexdigest() if (S/p).exists() else None})
save('dependency-graph.json',graphs);save('source-header-inventory.json',headerrows);save('symbol-inventory.json',symbolrows)
save('export-provider-inventory.json',[{'source':root,'symbol':name,'declarations':declarations} for (root,name),declarations in sorted(exports.items())])
core='\n'.join(texts[relbase+p] for p in set(SMB+QG+SHARED));curpsy=current['include/linux/power_supply.h']
props=[]
for token in sorted(set(re.findall(r'\bPOWER_SUPPLY_PROP_\w+',core))):
 refs=[]
 for p in set(SMB+QG+SHARED):
  for i,l in enumerate(texts[relbase+p].splitlines(),1):
   if token in l:refs.append({'file':relbase+p,'line':i,'text':l.strip()})
 props.append({'symbol':token,'current_header_present':bool(re.search(r'\b'+token+r'\b',curpsy)),'classification':'PRESENT_API_DIFFERENT' if token in curpsy else 'STOCK_PRIVATE','references':refs})
save('power-supply-property-inventory.json',props)
extern=[]
for p in sorted(set(SMB+QG+SHARED)):
 for i,l in enumerate(texts[relbase+p].splitlines(),1):
  if 'extern ' in l:extern.append({'file':relbase+p,'line':i,'text':l.strip(),'classification':'STOCK_PRIVATE','module_link_warning':'Several board globals lack EXPORT_SYMBOL; do not assume modular linkage works.'})
save('stock-private-externs.json',extern)
# Every exact stock property in SMB5/QG/battery-data nodes, including all profile LUT children.
nodes=json.loads((R.parent/'battery-bringup-02/dt/x505x/boot/candidate-001.json').read_text());propertyrows=[]
ch='/soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,qpnp-smb5';qg='/soc/qcom,spmi@200f000/qcom,pmi632@2/qpnp,qg';bd='/qcom,battery-data'
safety_words=r'fv-|fcc-|icl-|current|voltage|thermal|temp|mitigation|jeita|recharge|chg-term|hvdcp|battery-data|batt-id|battery-beta|therm-kohm|lut-|hold-soc|esr-|qg-iterm|reg|interrupt|cc-cv|step-charging'
auto={'compatible':'OF platform matching + match table','status':'OF population gate','phandle':'DT resolver bookkeeping; target must allocate labels','pinctrl-names':'driver-core pinctrl binding','pinctrl-0':'driver-core pinctrl binding','#address-cells':'child resource encoding','#size-cells':'child resource encoding','#cooling-cells':'thermal binding cell format; explicit cooling registration still required','regulator-name':'smb5_init_vbus_regulator regulator DT registration','interrupts':'of_irq_get_byname + IRQ domain; named child parsing','interrupt-names':'smb5_request_interrupts / qg_request_irqs child traversal'}
for node in nodes:
 path=node['path']
 if not any(path==p or path.startswith(p+'/') for p in [ch,qg,bd]):continue
 group='SMB5' if path.startswith(ch) else 'QG' if path.startswith(qg) else 'PROFILE'
 scope=[relbase+p for p in (SMB+SHARED if group=='SMB5' else QG+SHARED if group=='QG' else SMB+QG+SHARED)]
 scope+=['drivers/of/of_batterydata.c','drivers/hwmon/qpnp-adc-common.c']
 for prop,v in node['properties'].items():
  hits=[]
  for p in scope:
   t=texts.get(p,'');ds=defs(t)
   for m in re.finditer(re.escape('"'+prop+'"'),t):
    start=t.rfind('\n',0,m.start())+1;end=t.find('\n',m.end());line=t.count('\n',0,m.start())+1
    functions=[d for d in ds if d['line']<=line];func=functions[-1]['name'] if functions else '(initializer/macro)'
    hits.append({'file':p,'line':line,'function':func,'text':t[start:end].strip()})
  implicit=auto.get(prop)
  if prop=='reg':implicit='smb5 blocks use fixed register constants; QG/SDAM enumerate children and read peripheral type; resource span is not fully validated by stock u32 base read'
  if prop=='qcom,battery-data':implicit='stock uses global of_find_node_by_name search; exact phandle exists but must become explicit reference in port'
  if prop=='qcom,qg-vadc':implicit='qpnp_get_vadc(dev,"qg") -> qpnp ADC helper constructs qcom,qg-vadc; port to explicit IIO consumer'
  safety=bool(re.search(safety_words,prop))
  classification='REQUIRED' if prop in ['compatible','reg','interrupts','interrupt-names','qcom,pmic-revid','qcom,battery-data','qcom,battery-type','qcom,batt-id-kohm','qcom,batt-id-range-pct','qcom,lut-data','qcom,lut-col-legend'] else 'OPTIONAL' if hits or implicit else 'STOCK_UNUSED'
  if safety:classification+=' + SAFETY_CRITICAL'
  propertyrows.append({'path':path,'property':prop,'raw':v,'group':group,'classification':classification,'consumers':hits,'implicit_consumer':implicit,'caveat':'STOCK_UNUSED means no consumer established in recovered related source; do not discard exact firmware property or infer production unused.' if not hits and not implicit else ''})
save('dt-property-map.json',propertyrows)
defaultrows=[]
for p in [relbase+'qpnp-smb5.c',relbase+'qpnp-qg.c',relbase+'step-chg-jeita.c','drivers/of/of_batterydata.c']:
 t=texts[p]
 for m in re.finditer(r'"(qcom,[\w,-]+)"',t):
  prop=m[1]
  if any(x['property']==prop for x in propertyrows):continue
  line=t.count('\n',0,m.start())+1
  defaultrows.append({'property':prop,'file':p,'line':line,'classification':'DRIVER_DEFAULTED / absent selected exact DT; inspect source fallback before enable','context':'\n'.join(t.splitlines()[max(0,line-3):line+5])})
save('absent-dt-defaults.json',defaultrows)
config=(R.parent/'battery-bringup-02/baseline/current/live.config').read_text();cfg=[]
for token in sorted(set(re.findall(r'\bCONFIG_\w+',core+'\n'+'\n'.join(texts[p] for p in set(sum([g['header_closure'] for g in graphs.values()],[])) if p in texts)))):
 line=next((l for l in config.splitlines() if l.startswith(token+'=') or l=='# '+token+' is not set'),None)
 cfg.append({'symbol':token,'live_config':line or 'not present in captured config','classification':'PRESENT_COMPATIBLE' if line and line.endswith(('=y','=m')) else 'UNKNOWN','note':'Textual conditional inventory; presence does not prove source semantics or all prerequisites.'})
save('config-symbol-inventory.json',cfg)
for group,g in graphs.items():
 print(group,'build sources',len(g['build_sources']),'headers',len(g['header_closure']),'call/macro names',len(g['symbols']))
print('properties',len(propertyrows),'psy_used',len(props),'psy_absent',sum(not p['current_header_present'] for p in props),'defaults_to_review',len(defaultrows),'current_files',len(current))
