"""Specification for preflight full/mask/bulk guard; no register access."""
import json,pathlib
R=pathlib.Path(__file__).resolve().parents[1]
NUM={0x1370:40,0x1061:40,0x1070:80}
COMMAND={0x1042,0x1340,0x1362,0x1363,0x1365,0x1366,0x1380,0x1644,0x1648,0x1651,0x1653}
def authorize(device,start,values,masks=None,image=None,transaction=False):
    if device!='PMI632:USID2' or start<0 or not values or start+len(values)>65536:return False
    if masks is not None and len(masks)!=len(values):return False
    for i,value in enumerate(values):
        addr=start+i
        if not 0<=value<=255:return False
        if masks is not None:
            if not 0<=masks[i]<=255 or image is None or addr not in image:return False
            value=(image[addr]&~masks[i])|(value&masks[i])
        if addr in COMMAND and not transaction:return False
        if addr in NUM and (not transaction or value>NUM[addr]):return False
    return True
def run():
    assertions=0
    for addr,maxcode in NUM.items():
        for code in range(256):
            assert authorize('PMI632:USID2',addr,[code],transaction=True)==(code<=maxcode);assertions+=1
            assert not authorize('PMI632:USID2',addr,[code]);assertions+=1
            for mask in [0,1,15,63,127,255]:
                for inherited in [0,maxcode,255]:
                    merged=(inherited&~mask)|(code&mask)
                    assert authorize('PMI632:USID2',addr,[code],[mask],{addr:inherited},True)==(merged<=maxcode);assertions+=1
            assert not authorize('PMI632:USID2',addr,[code],[255],None,True);assertions+=1
        for offset in range(9):
            for code in [0,maxcode,maxcode+1,255]:
                for length in range(offset+1,offset+10):
                    vals=[0]*length;vals[offset]=code
                    assert authorize('PMI632:USID2',addr-offset,vals,transaction=True)==(code<=maxcode);assertions+=1
    for addr in COMMAND:
        for value in range(256):assert not authorize('PMI632:USID2',addr,[value]);assertions+=1
    for device in ['PM8953:USID0','PMI632:USID3','SMB1355:I2C8','UNKNOWN']:
        assert not authorize(device,0x1370,[40],transaction=True);assertions+=1
    assert not authorize('PMI632:USID2',65535,[0,0],transaction=True);assertions+=1
    result=dict(result='PASS',assertions=assertions,coverage='Numeric full/mask/bulk spans, unknown prior byte, unprivileged command/mode writes, wrong device, address wrap',
                limitation='Illustrative command allowlist only. Full field/mode/peer whitelist and exclusive production access are not implemented.')
    (R/'tests/raw-guard-result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':run()
