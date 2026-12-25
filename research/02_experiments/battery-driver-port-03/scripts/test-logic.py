import hashlib, json, pathlib, re, shutil, subprocess, sys
R=pathlib.Path(__file__).resolve().parents[1]
W=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-b-smb5-src')
A=R.parent/'battery-driver-port-02'
D=R.parent/'battery-driver-port-01/source/stock/drivers/power/supply/qcom'
# Re-run the existing production voter/profile suite against the new baseline.
for name in ('host-shim.h','host-tests.c'):
    shutil.copyfile(A/'scripts'/name,R/'scripts'/name)
old=(A/'scripts/test-host.py').read_text().replace('/home/user/tbx505x/worktrees/battery-phase-a-src',str(W))
(R/'scripts/test-phase-a.py').write_text(old)
subprocess.run([sys.executable,str(R/'scripts/test-phase-a.py')],check=True)
T=R/'tests/smb5-logic';T.mkdir(parents=True,exist_ok=True)
s=(D/'smb5-lib.c').read_text();h=(D/'smb5-lib.h').read_text()
records=[]
def function(name):
    m=re.search(r'^(?:static )?(?:int|void|bool|const struct apsd_result \*)\s*'+name+r'\(',s,re.M)
    assert m,name
    b=s.index('{',m.start());level=1;i=b+1
    while level:
        if s[i]=='{':level+=1
        elif s[i]=='}':level-=1
        i+=1
    text=s[m.start():i]
    records.append(dict(name=name,line=s[:m.start()].count('\n')+1,sha256=hashlib.sha256(text.encode()).hexdigest()))
    if name=='smblib_get_apsd_result':
        # Test-only, explicit induction-variable type repair. The original
        # ten-entry array cannot overflow either type; retain donor source.
        text=text.replace('int rc, i;', 'int rc;\n\tsize_t i;')
        records[-1]['test_only_adaptation']='APSD array induction variable: int -> size_t; original -Wsign-compare retained in compile-attempt-1.log'
        records[-1]['test_body_sha256']=hashlib.sha256(text.encode()).hexdigest()
    return text
def struct(name):
    start=h.index('struct '+name+' {');end=h.index('\n};',start)+3
    return h[start:end]
ps=(R.parent/'battery-driver-port-01/source/stock/include/linux/power_supply.h').read_text()
start=ps.index('enum power_supply_type {');end=ps.index('\n};',start)+3
types=ps[start:end]
start=s.index('struct apsd_result {');end=s.index('\nstatic const struct apsd_result *smblib_get_apsd_result',start)
apsd=s[start:end]
prefix='''/* Host-only test declarations. No target kernel ABI or hardware. */
#include "../host-shim.h"
typedef uint8_t u8;
typedef uint16_t u16;
#define BIT(n) (1U << (n))
#define GENMASK(h,l) ((~0U >> (31-(h))) & (~0U << (l)))
#define ARRAY_SIZE(x) (sizeof(x)/sizeof((x)[0]))
#include "smb5-reg.h"
#include "../voter.c"
#define vote qcom_vote
#define THERMAL_CONFIG_FB 1
#define POGO_SUPPORT 1
#define THUB_PLUGIN 1
#define THERMAL_DAEMON_VOTER "THERMAL_DAEMON_VOTER"
#define smblib_err(...) do {} while(0)
#define smblib_dbg(...) do {} while(0)
union power_supply_propval { int intval; };
struct smb_charger {
    int thermal_levels, system_temp_level;
    int *thermal_mitigation;
    struct votable *fcc_votable, *chg_disable_votable;
    int usb_state_gpio, pogo_state_gpio;
};
union power_supply_propval lct_therm_lvl_reserved;
bool lct_backlight_off;
int LctIsInCall, LctThermal;
int ycable_need_support, id_adc_state;
static int gpio_states[2];
static int gpio_get_value(int pin) { assert(pin>=0 && pin<2); return gpio_states[pin]; }
static int read_otg_id_adc(void) { return id_adc_state; }
static u8 read_value, write_value, apsd_status, apsd_result;
static int read_error, write_error, writes;
static int smblib_read(struct smb_charger *chg, u16 addr, u8 *val) {
    (void)chg;
    if(read_error) return read_error;
    *val=addr==APSD_STATUS_REG ? apsd_status : addr==APSD_RESULT_STATUS_REG ? apsd_result : read_value;
    return 0;
}
static int smblib_write(struct smb_charger *chg, u16 addr, u8 val) {
    (void)chg;(void)addr;
    writes++; write_value=val; return write_error;
}
#define AICL_RANGE2_MIN_MV 5600
#define AICL_RANGE2_STEP_DELTA_MV 200
#define AICL_RANGE2_OFFSET 16
'''
names=['smblib_get_charge_param','smblib_set_charge_param','smblib_get_aicl_cont_threshold',
       'smblib_set_aicl_cont_threshold','smblib_get_apsd_result','smblib_set_prop_system_temp_level']
generated=prefix+'\n'+struct('smb_chg_param')+'\n'+types+'\n'+apsd+'\n'
generated+='\n\n'.join(function(n) for n in names)+'\n'
(T/'donor-excerpts.h').write_text(generated)
shutil.copyfile(D/'smb5-reg.h',T/'smb5-reg.h')
shutil.copyfile(R/'scripts/smb5-host-tests.c',T/'tests.c')
(T/'extraction-receipt.json').write_text(json.dumps(dict(source=str(D/'smb5-lib.c'),source_sha256=hashlib.sha256(s.encode()).hexdigest(),functions=records),indent=2)+'\n')
cmd=['/usr/lib/llvm-22/bin/clang','-std=gnu11','-O1','-g','-Wall','-Wextra','-Werror',
     '-Wno-unused-parameter','-fsanitize=address,undefined','-fno-omit-frame-pointer','-pthread',
     '-I'+str(R/'tests'),str(T/'tests.c'),'-o',str(T/'tests')]
if (T/'compile.log').exists():
    shutil.copyfile(T/'compile.log',T/'compile-attempt-1.log')
with (T/'compile.log').open('w') as f:
    f.write('COMMAND: '+' '.join(cmd)+'\n');f.flush()
    rc=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT).returncode
if rc:print((T/'compile.log').read_text());sys.exit(rc)
with (T/'run.log').open('w') as f:
    rc=subprocess.run([str(T/'tests')],stdout=f,stderr=subprocess.STDOUT).returncode
print((T/'run.log').read_text());sys.exit(rc)
