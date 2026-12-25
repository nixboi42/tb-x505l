import struct
def props(b):
    ost,ostr=struct.unpack('>2I',b[8:16]); p=ost; path=[]; P={}
    while True:
        x=struct.unpack('>I',b[p:p+4])[0]; p+=4
        if x==1: e=b.index(0,p); path.append(b[p:e].decode()); p=(e+4)&~3
        elif x==2: path.pop()
        elif x==3:
            l,no=struct.unpack('>2I',b[p:p+8]); p+=8; P['/'.join(path)+':'+b[ostr+no:b.index(0,ostr+no)].decode()]=(p,l); p=(p+l+3)&~3
        elif x==9: return P
