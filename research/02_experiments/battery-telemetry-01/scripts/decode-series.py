import sys,re
t=open(sys.argv[1]).read()
blocks=t.split("## t=")[1:]
print("uptime,qg_status1,qg_vbat_mV,qg_ibat_mA(+dis/-chg),burst_ibat_mA,chg_state,chg_status2,status7,adc_vbat_mV,adc_vph_mV,usb_in_v_mV,usb_in_mA(stock x2.5)")
def g(b,a):
    m=re.search(a+r": ([0-9a-f]{2})",b); return int(m.group(1),16)
s=lambda x: x-65536 if x&0x8000 else x
for b in blocks:
    up=b.split("\n")[0]
    v=g(b,"48c0")|g(b,"48c1")<<8; i=g(b,"48c2")|g(b,"48c3")<<8; bi=g(b,"48c6")|g(b,"48c7")<<8
    adc=re.search(r"vbat_sns=(\d+) vph=(\d+) usb_v16=(\d+) usb_i_uv=(\d+)",b)
    st=["INHIBIT","TRICKLE","PRE","FULLON","TAPER","TERMINATE","PAUSE","DISABLE"][g(b,"1006")&7]
    print(f"{up},{g(b,'4808'):02x},{v*194.637/1000:.1f},{s(i)*152.588/1000:.1f},{s(bi)*152.588/1000:.1f},{st},{g(b,'1007'):02x},{g(b,'100d'):02x},{int(adc[1])/1000:.1f},{int(adc[2])/1000:.1f},{int(adc[3])/1000:.1f},{int(adc[4])*2.5/1000:.0f}")
