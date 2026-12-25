import struct,sys
src,dst=sys.argv[1:]
f=open(src,'rb'); m,_,_,fh,ch,bs,tb,tc,_=struct.unpack('<IHHHHIIII',f.read(28)); assert m==0xED26FF3A; f.seek(fh)
pos=0
with open(dst,'wb') as o:
    for _ in range(tc):
        t,_,n,sz=struct.unpack('<HHII',f.read(12)); f.seek(ch-12,1); o.seek(pos*bs)
        if t==0xCAC1:
            left=n*bs
            while left:
                b=f.read(min(left,1<<22)); assert b; o.write(b); left-=len(b)
        elif t==0xCAC2:
            v=f.read(4)
            if v!=b'\0\0\0\0':
                for _ in range(n): o.write(v*(bs//4))
        elif t==0xCAC3: pass
        elif t==0xCAC4: f.read(4); continue
        else: raise SystemExit('bad chunk %x'%t)
        pos+=n
    assert pos==tb,(pos,tb); o.truncate(tb*bs)
    print('ok',tb*bs,'trailing',len(f.read()))
