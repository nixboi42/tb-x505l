import json,pathlib,re
R=pathlib.Path(__file__).resolve().parents[1]
checks=[]
def read(path):return (R/path).read_text()
def check(name,condition):
    checks.append(dict(name=name,passed=bool(condition)));assert condition,name
def body(text,fun):
    m=re.search(r'^(?:static )?(?:int|void)\s*\n?'+fun+r'\s*\(',text,re.M);assert m,fun
    start=text.index('{',m.end());end=start+1;depth=1
    while depth:depth+=(text[end]=='{')-(text[end]=='}');end+=1
    return text[start:end]
fbh=read('raw/donor/fb.h'); fbmem=read('raw/donor/fbmem.c')
check('donor event values0x10/0x09',bool(re.search(r'FB_EARLY_EVENT_BLANK\s+0x10',fbh)) and bool(re.search(r'FB_EVENT_BLANK\s+0x09',fbh)))
b=body(fbmem,'fb_blank')
check('early event before driver before late event',b.index('FB_EARLY_EVENT_BLANK')<b.index('info->fbops->fb_blank')<b.index('FB_EVENT_BLANK'))
check('late event gated on successful driver return','if (!ret)' in b)
check('int blank payload points to stack value','event.data = &blank;' in b)
q=read('raw/donor/qpnp-smb5.c');lib=read('raw/donor/smb5-lib.c');batt=read('raw/donor/battery.c')
b=body(q,'smb5_probe'); order=['smb5_chg_config_init','smb5_parse_dt','smblib_init','smb5_init_hw','smb5_init_usb_main_psy','smb5_post_init']
check('probe call order', [b.index(x) for x in order]==sorted(b.index(x) for x in order))
check('zero allocator before config initialization',b.index('devm_kzalloc')<b.index('smb5_chg_config_init'))
check('PMI632 fallback3 A',bool(re.search(r'#define PMI632_MAX_ICL_UA\s+3000000',q)))
check('one assignment to hw_max_icl_ua in donor',len(re.findall(r'hw_max_icl_ua\s*=',q+'\n'+lib+'\n'+batt))==1)
check('no parse-time hw_max correction','hw_max_icl_ua' not in body(q,'smb5_parse_dt'))
check('no HW_LIMIT vote in config initializer','vote(' not in body(q,'smb5_chg_config_init'))
check('INT_MAX skips numeric programming',bool(re.search(r'if \(icl_ua == INT_MAX\)\s*goto set_mode;',body(lib,'smblib_set_icl_current'))))
check('USB main setter direct ICL call','smblib_set_icl_current(chg, val->intval)' in body(q,'smb5_usb_main_set_prop'))
check('parallel FV50 mV uplift',bool(re.search(r'PARALLEL_FLOAT_VOLTAGE_DELTA_UV\s+50000',batt)) and 'pval.intval += PARALLEL_FLOAT_VOLTAGE_DELTA_UV' in batt)
direct=[]
for name in ['qpnp-smb5.c','smb5-lib.c','battery.c','step-chg-jeita.c','schgm-flash.c']:
    direct.extend((name,m.group()) for m in re.finditer(r'\bregmap_(?:write|bulk_write|update_bits)\s*\(',read('raw/donor/'+name)))
check('three direct write sinks all centralized',len(direct)==3 and all(x[0]=='smb5-lib.c' for x in direct))
panel=read('raw/target/drivers/gpu/drm/drm_panel.c')
b=body(panel,'drm_panel_disable')
check('target follower off callback precedes physical disable',b.index('follower->funcs->panel_disabling(follower)')<b.index('backlight_disable')<b.index('panel->funcs->disable(panel)'))
b=body(panel,'drm_panel_remove_follower')
check('target removal invokes off callback without disabling panel','follower->funcs->panel_disabling(follower)' in b and 'drm_panel_disable(' not in b and 'panel->funcs->disable(' not in b)
b=body(panel,'drm_panel_prepare')
check('target prepared callback after prepare',b.index('panel->funcs->prepare(panel)')<b.index('follower->funcs->panel_prepared(follower)'))
inx=read('raw/target/drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c')
check('working INX on routine sends display-on0x29','mipi_dsi_dcs_write_seq(dsi, 0x29, 0x00)' in inx and 'inx_ili9881c_800p_on(ctx)' in body(inx,'inx_ili9881c_800p_prepare'))
targetfb=read('raw/target/include/linux/fb.h')
check('target event constants absent','FB_EARLY_EVENT_BLANK' not in targetfb and 'FB_EVENT_BLANK' not in targetfb)
check('target fb_blank has no blank notifier','fb_notifier_call_chain' not in body(read('raw/target/drivers/video/fbdev/core/fbmem.c'),'fb_blank'))
nodes=json.loads(read('raw/selected-contract-nodes.json'))
charger=next(n for n in nodes if 'qcom,usb-icl-ua' in n['properties'])['properties']
for prop,val in [('qcom,usb-icl-ua',2000000),('qcom,fcc-max-ua',2000000),('qcom,fv-max-uv',4400000)]:
    check('stock '+prop,int(charger[prop]['hex'],16)==val)
check('stock thermal cells exact',charger['qcom,thermal-mitigation']['hex']=='001e84800016e360000f4240000c35000007a12000030d40')
profiles=[n['properties'] for n in nodes if 'qcom,battery-beta' in n['properties']]
check('supplier beta and thresholds retained separately',len(profiles)==2 and profiles[0]['qcom,battery-beta']['hex']!=profiles[1]['qcom,battery-beta']['hex'] and profiles[0]['qcom,jeita-hard-thresholds']['hex']!=profiles[1]['qcom,jeita-hard-thresholds']['hex'])
for name in ['smb5-lib.c','qpnp-smb5.c','fbmem.c']:
    check('byte-excerpt source LF '+name,b'\r' not in (R/'raw/donor'/name).read_bytes())
(R/'tests/static-source-checks.json').write_text(json.dumps(dict(passed=len(checks),checks=checks),indent=2)+'\n')
print('PASS '+str(len(checks))+' source/config contract checks')
