import struct,sys
u=open('Image','rb').read(); print('text_offset',struct.unpack('<QQ',u[8:24]))
def refs(name):
    s=u.find(name+b'\0'); print(name,hex(s)); 
    pg=s>>12; lo=s&0xfff
    w=memoryview(u[:len(u)&~3]).cast('I')
    for i in range(len(w)-8):
        x=w[i]
        if x&0x9f000000==0x90000000:
            imm=((x>>5&0x7ffff)<<2)|(x>>29&3); imm-= (imm>>20&1)<<21
            if (i*4>>12)+imm==pg:
                rd=x&31
                for j in range(1,8):
                    y=w[i+j]
                    if y&0xffc00000==0x91000000 and y>>5&31==rd and y>>10&0xfff==lo:
                        print(' ref adrp',hex(i*4),'add',hex((i+j)*4)); 
                        print('  ',' '.join('%x:%08x'%((i+j+k)*4,w[i+j+k]) for k in range(-6,16)))
                        break
refs(b'qcom,mdss-dsi-panel-framerate')
