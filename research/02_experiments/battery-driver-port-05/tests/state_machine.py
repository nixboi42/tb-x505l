"""Memory-only specification. Physical OFF acknowledgement is an explicit unproven premise.
No Linux/kernel/hardware imports; permission to charge is not measured hardware charging.
"""
from dataclasses import dataclass,replace,asdict
import itertools,json,pathlib,random
R=pathlib.Path(__file__).resolve().parents[1]
CAP=(2000000,2000000,4400000);THERM=(2000000,1500000,1000000,800000,500000,200000)
UNKNOWN=-2147483648;INTMAX=2147483647
@dataclass(frozen=True)
class State:
    config:bool=False
    contract:bool=False
    peer_contract:bool=False
    pogo_contract:bool=False
    cable:str='NONE'
    input:str='USB'
    thermal:int=0
    latch:int=2000000
    jeita:str='NORMAL'
    pm:bool=False
    parallel:bool=False
    vote:int=2000000
    vote_present:bool=True
    fault:bool=False
    removed:bool=False
    enabled:bool=False
    phase:str='UNOWNED'
    usb:int=0
    fcc:int=0
    fv:int=0
    primary_fcc:int=0
    peer_fcc:int=0
    primary_icl:int=0
    peer_icl:int=0
    # Firmware image deliberately above board ceilings; never converted to valid config.
    regs:tuple=(60,60,120,1,0,0,0)
    verified:bool=False
    physical:str='UNKNOWN'
    generation:int=0

EVENTS=[('config',False),('config',True),('contract',False),('contract',True),
        ('peer_contract',False),('peer_contract',True),('pogo_contract',False),('pogo_contract',True),
        *[('cable',x) for x in ['NONE','SDP','CDP','DCP','FLOAT','QC','TYPEC3A']],
        *[('input',x) for x in ['USB','POGO','BOTH','UNKNOWN']],
        *[('thermal',x) for x in range(7)],*[('jeita',x) for x in ['NORMAL','SOFT','HOT','UNKNOWN']],
        ('pm',True),('pm',False),('parallel',True),('parallel',False),
        *[('vote',x) for x in [0,25000,25001,500000,2000000,3000000,INTMAX,-22,-1,UNKNOWN]],
        ('vote_present',False),('vote_present',True),('fault',True),('fault',False),('removed',True),
        ('recharge',True),('apsd',True),('aicl',True),('watchdog',True),('role',True),('role',False),
        ('raw',True),('retry',True)]
STAGES=['disable_write','disable_read','suspend_write','suspend_read','peer_disable',
        'physical_off_ack','usb_write','usb_read','fcc_write','fcc_read','fv_write','fv_read',
        'mode_write','mode_read','peer_limits','aggregate_read','enable_write','enable_read']
def floor(x,minimum,step):return minimum+((x-minimum)//step)*step
def transition(old,event,inject=None,mismatch=False):
    name,value=event;s=old
    if name=='role':name,value='cable',('NONE' if value else 'DCP')
    if name in State.__dataclass_fields__:s=replace(s,**{name:value})
    if name=='thermal':s=replace(s,latch=2000000 if value==0 else min(s.latch,0 if value==6 else THERM[value]))
    s=replace(s,enabled=False,verified=False,usb=0,fcc=0,fv=0,primary_fcc=0,peer_fcc=0,primary_icl=0,peer_icl=0,generation=0)
    trace=[];regs=list(s.regs)
    if not s.contract:
        return replace(s,phase='UNOWNED',physical='UNKNOWN'),trace
    def io(stage,index=None,value=None):
        trace.append(stage)
        if stage==inject:raise IOError(stage+(':mismatch' if mismatch else ':bus_error'))
        if index is not None and value is not None:regs[index]=value
    try:
        io('disable_write',3,0);io('disable_read');io('suspend_write',4,1);io('suspend_read');io('peer_disable')
        io('physical_off_ack')
        s=replace(s,phase='INHIBITED',physical='ASSUMED_OFF')
        blocked=(not s.config or s.fault or s.removed or s.pm or s.cable=='NONE' or
                 s.input=='UNKNOWN' or (s.input in ['POGO','BOTH'] and not s.pogo_contract) or
                 (s.parallel and not s.peer_contract) or s.jeita in ['HOT','UNKNOWN'] or s.latch==0 or
                 not s.vote_present or s.vote<0 or s.vote==INTMAX or s.vote<=25000 or name=='raw')
        if blocked:return replace(s,regs=tuple(regs),phase='REMOVED' if s.removed else ('SUSPENDED' if s.pm else 'INHIBITED')),trace
        # Stock unsupported QC/Type-C paths exercise upper requests, always bounded here.
        protocol={'SDP':500000,'CDP':1500000,'DCP':2000000,'FLOAT':100000,'QC':3000000,'TYPEC3A':3000000}[s.cable]
        if s.input=='POGO':protocol=1500000
        if s.input=='BOTH':protocol=min(protocol,1500000) # explicit contract budget, not source-established wiring
        usb=floor(min(protocol,s.vote,CAP[0]),0,50000)
        fcc=floor(min(s.latch,1000000 if s.jeita=='SOFT' else CAP[1]),0,50000)
        fv=floor(min(4200000 if s.jeita=='SOFT' else CAP[2],CAP[2]),3600000,10000)
        if s.parallel:
            peer_fcc=floor(fcc//2,0,25000);main_fcc=floor(fcc-peer_fcc,0,50000)
            peer_icl=floor(usb//2,100000,30000) if usb//2>=100000 else 0
            main_icl=floor(usb-peer_icl,0,50000)
        else:main_fcc,peer_fcc,main_icl,peer_icl=fcc,0,usb,0
        io('usb_write',0,main_icl//50000);io('usb_read')
        io('fcc_write',1,main_fcc//50000);io('fcc_read')
        io('fv_write',2,(fv-3600000)//10000);io('fv_read')
        io('mode_write',5,1);io('mode_read');io('peer_limits');io('aggregate_read')
        # Enabling occurs only after limits/mode/aggregate and OFF acknowledgement.
        io('enable_write',4,0);regs[3]=1;io('enable_read')
        return replace(s,regs=tuple(regs),usb=main_icl+peer_icl,fcc=main_fcc+peer_fcc,fv=fv,
                       primary_fcc=main_fcc,peer_fcc=peer_fcc,primary_icl=main_icl,peer_icl=peer_icl,
                       enabled=True,verified=True,phase='ARMED',physical='ASSUMED_CONTRACT',generation=0),trace
    except IOError:
        # If inhibit/enable acknowledgement failed, physical state is UNKNOWN, even if commanded off.
        return replace(s,regs=tuple(regs),fault=True,phase='FAULT',physical='UNKNOWN',enabled=False),trace

assertions=0;steps=0
def check(s,trace):
    global assertions,steps
    steps+=1
    checks=[0<=s.usb<=CAP[0],0<=s.fcc<=CAP[1],0<=s.fv<=CAP[2],
            s.usb==s.primary_icl+s.peer_icl,s.fcc==s.primary_fcc+s.peer_fcc,
            not s.enabled or (s.config and s.contract and s.verified and not s.fault and not s.pm and not s.removed),
            not s.enabled or (s.vote_present and 25000<s.vote<INTMAX),
            not s.enabled or (s.jeita in ['NORMAL','SOFT'] and s.latch>0),
            not s.enabled or (s.input!='UNKNOWN' and (s.input=='USB' or s.pogo_contract)),
            not s.enabled or (not s.parallel or s.peer_contract),
            not s.enabled or (s.regs[0]*50000<=CAP[0] and s.regs[1]*50000<=CAP[1] and 3600000+s.regs[2]*10000<=CAP[2]),
            not s.enabled or all(x in trace for x in STAGES),
            not s.enabled or trace.index('enable_write')>trace.index('aggregate_read'),
            s.contract or (not trace and s.physical=='UNKNOWN')]
    assertions+=len(checks);assert all(checks),(s,trace)
def run():
    global assertions,steps
    # Exhaust every combination of independent categorical policy inputs.
    combinations=0
    for valid,cable,inp,therm,jeita,pm,parallel,present,vote in itertools.product(
        [False,True],['NONE','SDP','CDP','DCP','QC'],['USB','POGO','BOTH','UNKNOWN'],range(7),
        ['NORMAL','SOFT','HOT','UNKNOWN'],[False,True],[False,True],[False,True],[0,2000000,3000000,INTMAX,-22]):
        seed=State(config=valid,contract=True,peer_contract=True,pogo_contract=True,cable=cable,input=inp,
                   thermal=therm,latch=2000000 if therm==0 else (0 if therm==6 else THERM[therm]),jeita=jeita,pm=pm,
                   parallel=parallel,vote_present=present,vote=vote)
        s,t=transition(seed,('retry',True));check(s,t);combinations+=1
    # Exhaust five-event sequences including vote removal, sentinel, thermal recovery, PM and fault.
    alphabet=[('vote_present',False),('vote_present',True),('vote',INTMAX),('vote',2000000),
              ('thermal',4),('thermal',0),('pm',True),('pm',False),('fault',True),('fault',False)]
    base=State(config=True,contract=True,cable='DCP',peer_contract=True,pogo_contract=True)
    sequences=0
    for seq in itertools.product(alphabet,repeat=5):
        s=base
        for e in seq:s,t=transition(s,e);check(s,t)
        sequences+=1
    rng=random.Random(0x505632);random_sequences=4000
    for _ in range(random_sequences):
        s=State()
        for __ in range(80):
            e=rng.choice(EVENTS);inj=rng.choice(STAGES) if rng.randrange(9)==0 else None
            s,t=transition(s,e,inj,bool(rng.randrange(2)));check(s,t)
    # Every operation fault/mismatch in an otherwise valid transaction, then explicit recovery.
    failures=0
    for parallel,inp,inj,mismatch in itertools.product([False,True],['USB','POGO','BOTH'],STAGES,[False,True]):
        s,t=transition(replace(base,parallel=parallel,input=inp),('retry',True),inj,mismatch);check(s,t)
        assert not s.enabled and s.fault and s.physical=='UNKNOWN';assertions+=3
        s,t=transition(s,('fault',False));check(s,t);assert s.enabled;assertions+=1;failures+=1
    # Without the authoritative physical contract, even valid stock config emits no writes.
    s,t=transition(replace(base,contract=False),('retry',True));check(s,t)
    assert s.regs[:3]==(60,60,120) and not s.enabled and not t;assertions+=3
    # Thermal restriction persists through changing cable, JEITA, votes, PM and recovery.
    s,t=transition(base,('thermal',4));check(s,t)
    for e in [('cable','QC'),('jeita','SOFT'),('vote_present',False),('vote_present',True),('pm',True),('pm',False),('fault',True),('fault',False)]:
        s,t=transition(s,e);check(s,t);assert s.latch==500000;assertions+=1
    s,t=transition(s,('thermal',0));check(s,t);assert s.latch==2000000;assertions+=1
    result=dict(result='PASS',categorical_combinations=combinations,exhaustive_five_event_sequences=sequences,
                deterministic_random_sequences=random_sequences,random_events_per_sequence=80,fault_cases=failures,
                transitions=steps,assertions=assertions,event_alphabet=len(EVENTS),io_stages=len(STAGES),
                scope='Host design permission/request invariants only. Physical inhibit, pogo wiring and peer coupling remain unproven.',
                production_contract_default='UNKNOWN: no I/O or enable permission',seed='0x505632')
    (R/'tests/state-machine-result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':run()
