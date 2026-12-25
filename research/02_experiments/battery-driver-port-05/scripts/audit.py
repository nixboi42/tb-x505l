"""Reproducible lexical inventory. Not a preprocessor, C parser or whole-kernel proof."""
import json,pathlib,re,hashlib
R=pathlib.Path(__file__).resolve().parents[1]
def stripped(s):
    return re.sub(r'/\*.*?\*/|//[^\n]*',lambda m:re.sub(r'[^\n]',' ',m[0]),s,flags=re.S)
def match(s,p,left='(',right=')'):
    n=1;i=p+1;quote=None
    while n and i<len(s):
        c=s[i]
        if quote:
            if c=='\\':i+=2;continue
            if c==quote:quote=None
        elif c in '\"\'':quote=c
        elif c==left:n+=1
        elif c==right:n-=1
        i+=1
    return i
def args(s):
    out=[];start=0;n=0;quote=None
    for i,c in enumerate(s):
        if quote:
            if c==quote and (i==0 or s[i-1]!='\\'):quote=None
        elif c in '\"\'':quote=c
        elif c in '([{':n+=1
        elif c in ')]}':n-=1
        elif c==',' and n==0:out.append(s[start:i].strip());start=i+1
    return out+[s[start:].strip()]
skip={'if','for','while','switch','sizeof','return','typeof','__attribute__'}
def parse(p):
    original=p.read_text();s=stripped(original);fs=[];cs=[]
    for m in re.finditer(r'\b([A-Za-z_]\w*)\s*\(',s):
        name=m[1]
        if name in skip:continue
        a=s.index('(',m.start());e=match(s,a);z=e
        while z<len(s) and s[z].isspace():z+=1
        if z<len(s) and s[z]=='{' and not any(f['begin']<=m.start()<f['end'] for f in fs):
            end=match(s,z,'{','}')
            # Include signature from its preceding source line; expressions are never compiled here.
            begin=s.rfind('\n',0,m.start())+1
            fs.append(dict(name=name,begin=begin,body=z,end=end,line=s.count('\n',0,begin)+1))
    for f in fs:
        for m in re.finditer(r'\b([A-Za-z_]\w*)\s*\(',s[f['body']+1:f['end']-1]):
            if m[1] in skip:continue
            start=f['body']+1+m.start();a=s.index('(',start);e=match(s,a)
            cs.append(dict(file=p.relative_to(R).as_posix(),function=f['name'],callee=m[1],line=s.count('\n',0,start)+1,
                           arguments=args(original[a+1:e-1]),text=' '.join(original[start:e].split())))
    return original,s,fs,cs
primary=['qpnp-smb5.c','smb5-lib.c','battery.c','step-chg-jeita.c','schgm-flash.c']
files=[R/'raw/donor/qcom'/x for x in primary+['pmic-voter.c']]+[R/'raw/donor/smb1355-charger.c',R/'raw/donor/phy-msm-usb.c']
calls=[];functions=[];parsed={}
for p in files:
    original,s,fs,cs=parse(p);parsed[p.name]=(original,s,fs,cs);calls+=cs
    functions += [dict(file=p.relative_to(R).as_posix(),name=f['name'],line=f['line']) for f in fs]
write_names={'smblib_write','smblib_masked_write','smblib_batch_write','smblib_set_charge_param','regmap_write','regmap_update_bits','regmap_bulk_write','regmap_write_bits','smb1355_write','smb1355_masked_write','smb1355_masked_force_write','smb1355_set_charge_param','gpio_direction_output','gpio_set_value','spmi_ext_register_writel','spmi_ext_register_write','spmi_register_write'}
writers=[c for c in calls if c['callee'] in write_names]
def category(c):
    f=c['function']
    if 'smb1355' in f or c['file'].endswith('battery.c'):return 'PARALLEL_PATH'
    if any(x in f for x in ['probe','init','config','create']):return 'INITIALIZATION'
    if any(x in f for x in ['recover','reset']):return 'ERROR_RECOVERY'
    if any(x in f for x in ['suspend','resume']) and 'usb_suspend' not in f:return 'SUSPEND_RESUME'
    if any(x in f for x in ['irq','work']):return 'IRQ_WORKER'
    if any(x in f for x in ['debug','force_active']):return 'DEBUG_INTERFACE'
    if any(x in f for x in ['icl','apsd','adapter','otg','typec','hvdcp','dp_dm','usb_remove','aicl']):return 'MODE_TRANSITION'
    if f in ['smblib_write','smblib_masked_write','smblib_batch_write']:return 'DIRECT_RAW_WRITE'
    return 'NORMAL_SETTER' if 'set_' in f or 'vote_callback' in f else 'UNKNOWN'
for c in writers:c['classification']=category(c)
# Record conditional alternatives without pretending to preprocess the donor for 7.1.3.
for p in files:
    stack=[];contexts={}
    for n,line in enumerate(p.read_text().splitlines(),1):
        directive=re.match(r'\s*#\s*(if|ifdef|ifndef|elif|else|endif)\b(.*)',line)
        if directive:
            d,rest=directive.groups()
            if d in ['if','ifdef','ifndef']:stack.append(d+rest)
            elif d=='endif' and stack:stack.pop()
            elif d in ['else','elif'] and stack:stack[-1]+=' / '+d+rest
        contexts[n]='; '.join(stack) or 'unconditional lexical scope'
    for c in writers:
        if c['file']==p.relative_to(R).as_posix():c['preprocessor_context']=contexts[c['line']]
edges=sorted(set((c['function'],c['callee']) for c in calls))
roots={}
for field,name in [('USB_ICL','smblib_set_icl_current'),('FCC','smb5_usb_main_set_prop'),('FV','smb5_usb_main_set_prop')]:
    seen={name};front=[name]
    while front:
        f=front.pop()
        for a,b in edges:
            if b==f and a not in seen:seen.add(a);front.append(a)
    roots[field]=sorted(seen)
def save(rel,obj):(R/rel).write_text(json.dumps(obj,indent=2)+'\n')
save('queries/functions.json',functions);save('queries/calls.json',calls);save('queries/writers.json',writers)
save('queries/reverse-call-graph.json',dict(edges=edges,lexical_roots=roots,callback_limit='Function pointers, external power_supply clients, preprocessor alternatives and indirect calls require manual closure.'))
for key,pattern in {
    'sentinels':r'INT_MAX|INT_MIN|UINT_MAX|EINVAL|no vote|no limit|effective.*[<=>]|intval.*[<=>]|disabled|force_val',
    'callbacks':r'\.set_property|\.get_property|\.handler|\.probe|\.remove|\.shutdown|create_votable|INIT_.*WORK|notifier_call|debugfs|sysfs|\.pm\s*=',
    'limits':r'3000000|2000000|4400000|4800000|50000|FCC|FV|USB_ICL|CURRENT_MAX|VOLTAGE_MAX',
    'io':r'regmap_|spmi_.*(read|write)|smblib_.*write|smb1355_.*write|gpio_.*(set|output)',
}.items():
    lines=[]
    for p in sorted((R/'raw/donor').rglob('*')):
        if p.suffix not in ['.c','.h']:continue
        for n,line in enumerate(p.read_text().splitlines(),1):
            if re.search(pattern,line,re.I if key=='sentinels' else 0):lines.append(f'{p.relative_to(R).as_posix()}:{n}:{line}')
    (R/'queries'/f'{key}.txt').write_text('\n'.join(lines)+'\n')
# Evaluate only integer macro expressions; never infer undocumented silicon values.
header=R/'raw/donor/qcom/smb5-reg.h';hs=stripped(header.read_text());constants={};groups=[];group=None
def evaluate(expr):
    expr=expr.strip();expr=re.sub(r'BIT\((\d+)\)',lambda m:str(1<<int(m[1])),expr)
    expr=re.sub(r'GENMASK\((\d+),\s*(\d+)\)',lambda m:str(((1<<(int(m[1])+1))-1)^((1<<int(m[2]))-1)),expr)
    for name in sorted(constants,key=len,reverse=True):expr=re.sub(r'\b'+name+r'\b',str(constants[name]),expr)
    if not re.fullmatch(r'[\s0-9a-fA-FxX()+*|&<>~\-]+',expr):return None
    try:return eval(expr,{'__builtins__':{}},{})
    except Exception:return None
for n,line in enumerate(hs.splitlines(),1):
    if 'Interrupt Bits' in header.read_text().splitlines()[n-1]:group=None
    m=re.match(r'#define\s+(\w+)(\([^ ]*\))?\s+(.+)',line)
    if not m:continue
    name,fn,expr=m.groups()
    if fn:continue
    value=evaluate(expr)
    if value is not None:constants[name]=value
    if name.endswith('_REG'):
        group=dict(name=name,address=value,line=n,fields=[]);groups.append(group)
    elif group is not None and (name.endswith('_BIT') or name.endswith('_MASK') or 'NO_OF_SAMPLE_FOR_RCHG'==name):
        shift=(value & -value).bit_length()-1 if value else None
        group['fields'].append(dict(name=name,mask=value,shift=shift,expression=expr,line=n))
q=parsed['qpnp-smb5.c'][0];block=q[q.index('static struct smb_params smb5_pmi632_params'):q.index('static struct smb_params smb5_pm855b_params')]
params=[]
for m in re.finditer(r'\.(\w+)\s*=\s*\{(.*?)\}',block,re.S):
    fields=dict(re.findall(r'\.(\w+)\s*=\s*([^,\n]+)',m[2]));params.append(dict(parameter=m[1],**fields))
save('queries/register-map.json',dict(groups=groups,parameters=params,constants=constants,unknown_reset='ALL: no authoritative PMI632 reset table supplied'))
save('queries/inventory-counts.json',dict(functions=len(functions),calls=len(calls),writer_sites=len(writers),
    primary_numeric_sites={x:sum(c['callee']=='smblib_set_charge_param' and any('param.'+x in a for a in c['arguments']) for c in calls if pathlib.Path(c['file']).name in primary) for x in ['usb_icl','fcc','fv']},
    primary_enable_sites=sum(c['callee'] in ['smblib_write','smblib_masked_write'] and 'CHARGING_ENABLE_CMD_REG' in c['arguments'] for c in calls),
    primary_suspend_sites=sum(c['callee'] in ['smblib_write','smblib_masked_write'] and 'USBIN_CMD_IL_REG' in c['arguments'] for c in calls)))
print((R/'queries/inventory-counts.json').read_text())
