"""Offline evidence checks, archive parsing and exact event extraction."""
import hashlib,json,pathlib,re,tarfile
root=pathlib.Path.cwd();area=root/'outputs/display-freeze-01/validation/display-only-recheck-01'
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
expected={'package_zip':'f69a228edc0686b907dd7aa003996a058c22180d85760175e2535540796e98ff','msm':'03e6215e182195bf99d67ed5c34471b08796f45c1a9423e875bb058d09c8473a'}
assert sha(root/'outputs/display-freeze-01/package/display-clean-01.zip')==expected['package_zip']
assert sha(root/'outputs/display-freeze-01/package/display-clean-01/payload/modules/msm.ko')==expected['msm']
result={'classification':'DISPLAY_OTHER_FAILURE','unchanged_identities':expected,'boots':[],'boot3':'NOT_RUN'}
for i,boot in [(1,'<UUID>'),(2,'<UUID>')]:
    archive=area/f'boot{i}-tablet-state.tar.gz';prefix=f'state/display-only-recheck-01-boot{i}/'
    with tarfile.open(archive,'r:gz') as tf:
        members={m.name:m for m in tf.getmembers() if m.isfile()}
        def read(name):return tf.extractfile(members[prefix+name]).read().decode()
        assert read('expected-boot-id').strip()==boot
        for name in ['msm-insmod.rc','ubwc_config.rc','panel_inx_ili9881c_800p.rc']:assert read(name).strip()=='0'
        assert prefix+'msm-attempted.flag' in members
        assert prefix+'blank-unblank-attempted.flag' not in members
        assert prefix+'post-unblank-brightness-result.json' not in members
        brightness=json.loads(read('pre-blank-brightness-result.json'));assert brightness['pass']
        writes=[r for r in brightness['records'] if r['kind']=='write_end'];assert len(writes)==2
        assert [r['requested_value'] for r in writes]==[20,40]
        assert all(r['rc']==0 and r['errno']==0 and r['write_return_bytes']==3 for r in writes)
        if i==1:
            extra=json.loads(read('user-authorized-restore40-result.json'));assert extra['pass']
            ew=[r for r in extra['records'] if r['kind']=='write_end'];assert len(ew)==1 and ew[0]['errno']==0 and ew[0]['write_return_bytes']==3
        else:extra=None
    text=(area/f'boot{i}-kernel-live.txt').read_text(encoding='utf-8',errors='replace')
    full=(area/('boot1-after-user-restore-passive.txt' if i==1 else 'boot2-after-blank-observation-passive.txt')).read_text(encoding='utf-8',errors='replace')
    source=text+'\n'+full
    meaningful=[]
    for line in source.splitlines():
        if re.search(r'(?i)(fifo.*(?:overflow|underflow)|mdp.*underrun|dpu.*underrun|dsi.*timeout)',line):meaningful.append(line)
    goodix=[line for line in source.splitlines() if 'Goodix-TS' in line and 'Error ' in line]
    transcript=(area/f'boot{i}-msm-preblank-brightness.txt').read_text(encoding='utf-8')
    assert transcript.count('START ONE exact-path clean msm insmod')==1
    assert 'CLEAN_ONE_ATTEMPT_COMPLETE rc=0' in transcript
    result['boots'].append({'boot_id':boot,'insmod_rc':{'UBWC':0,'panel':0,'MSM':0},'msm_attempts':1,'brightness_writes':writes,'extra_user_restore':extra,'blank_unblank':'NOT_RUN','post_unblank_brightness':'NOT_RUN','display_error_log_matches':meaningful,'goodix_error_log_matches':goodix,'hs_raw_status':'NOT_SAMPLED_UNKNOWN','tablet_state_sha256':sha(archive),'continuous_kernel_sha256':sha(area/f'boot{i}-kernel-live.txt'),'native_drm_registration':[line for line in text.splitlines() if 'Initialized msm' in line or 'msmdrmfb frame buffer' in line]})
with (area/'VERIFICATION.json').open('x',encoding='utf-8') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({'classification':result['classification'],'exact_identities_verified':True,'boots':[{'boot_id':b['boot_id'],'msm_attempts':b['msm_attempts'],'setter_errno':[r['errno'] for r in b['brightness_writes']],'logged_display_errors':len(b['display_error_log_matches']),'logged_goodix_errors':len(b['goodix_error_log_matches'])} for b in result['boots']]},indent=2))
