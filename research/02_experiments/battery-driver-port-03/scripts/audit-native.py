import json, pathlib, re
R=pathlib.Path(__file__).resolve().parents[1]
W=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-b-smb5-src')
tokens=['FB_EARLY_EVENT_BLANK','FB_EVENT_BLANK','fb_register_client','fb_unregister_client',
        'read_otg_id_adc','ycable_need_support','off_mode','qcom,usbid-vadc']
paths=[W/'include/linux/fb.h', W/'include/linux/extcon.h', W/'drivers/iio/adc/qcom-spmi-vadc.c',
       W/'include/dt-bindings/iio/qcom,spmi-vadc.h', W/'include/linux/iio/consumer.h',
       W/'include/linux/usb/role.h',W/'include/linux/soc/qcom/qcom-spmi-pmic.h']
hits={}
for p in paths:
    if not p.exists(): continue
    hits[str(p.relative_to(W))]={t:[i for i,l in enumerate(p.read_text().splitlines(),1) if t in l] for t in tokens}
    dest=R/'raw/native-api'/p.relative_to(W);dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(p.read_bytes())
usb=[]
for p in (W/'drivers/usb').rglob('*.[ch]'):
    s=p.read_text(errors='replace')
    for t in tokens[4:]:
        if t in s: usb.append(dict(file=str(p.relative_to(W)),token=t))
config=[l for l in (W.parent/'battery-phase-b-smb5-build/.config').read_text().splitlines()
        if re.match(r'(?:# )?CONFIG_(?:FB|DRM|QCOM_SPMI_VADC|USB_MSM_OTG|QCOM_SPMI_ADC5)(?:=| )',l)]
record=dict(native_hits=hits,usb_provider_hits=usb,config=config)
(R/'raw/native-api-audit.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
