import struct, json, sys, collections
def lz4(src, usize):
    out=bytearray(); i=0
    while i<len(src):
        t=src[i]; i+=1
        l=t>>4
        if l==15:
            while True:
                b=src[i]; i+=1; l+=b
                if b!=255: break
        out+=src[i:i+l]; i+=l
        if i>=len(src): break
        off=src[i]|(src[i+1]<<8); i+=2
        m=t&15
        if m==15:
            while True:
                b=src[i]; i+=1; m+=b
                if b!=255: break
        m+=4
        s=len(out)-off
        for k in range(m): out.append(out[s+k])
    return bytes(out)
d=open(sys.argv[1],'rb').read()
ncls,ninst=struct.unpack('<ii',d[16:24]); p=32
classes={}; props=collections.defaultdict(dict); par={}; names={}
def il(b,n,sz):  # de-interleave
    return [int.from_bytes(bytes(b[j*n+i] for j in range(sz)),'big') for i in range(n)]
def ints(b,n): return [(x>>1)^-(x&1) for x in il(b,n,4)]
def flts(b,n):
    r=[]
    for x in il(b,n,4):
        x=((x>>1)|((x&1)<<31))
        r.append(struct.unpack('>f',x.to_bytes(4,'big'))[0])
    return r
def accum(l):
    o=[];s=0
    for v in l: s+=v;o.append(s)
    return o
while True:
    name=d[p:p+4]; cl,ul=struct.unpack('<ii',d[p+4:p+12]); p+=16
    if cl: data=lz4(d[p:p+cl],ul); p+=cl
    else: data=d[p:p+ul]; p+=ul
    if name==b'INST':
        cid=struct.unpack('<i',data[:4])[0]; L=struct.unpack('<i',data[4:8])[0]
        cn=data[8:8+L].decode(); q=8+L; svc=data[q]; n=struct.unpack('<i',data[q+1:q+5])[0]
        refs=accum(ints(data[q+5:q+5+4*n],n)); classes[cid]=(cn,refs)
        for r in refs: names[r]=cn
    elif name==b'PROP':
        cid=struct.unpack('<i',data[:4])[0]; L=struct.unpack('<i',data[4:8])[0]
        pn=data[8:8+L].decode(); t=data[8+L]; b=data[9+L:]; refs=classes[cid][1]; n=len(refs)
        v=None
        try:
            if t==1:
                v=[];q=0
                for _ in range(n):
                    l=struct.unpack('<i',b[q:q+4])[0]; v.append(b[q+4:q+4+l].decode('utf8','replace')); q+=4+l
            elif t==2: v=[bool(x) for x in b[:n]]
            elif t==3: v=ints(b,n)
            elif t==4: v=flts(b,n)
            elif t==0x12: v=il(b,n,4)
            elif t==0x0E:
                x=flts(b[:4*n],n);y=flts(b[4*n:8*n],n);z=flts(b[8*n:12*n],n); v=list(zip(x,y,z))
            elif t==0x1A: v=list(zip(b[:n],b[n:2*n],b[2*n:3*n]))
            elif t==0x0C:
                x=flts(b[:4*n],n);y=flts(b[4*n:8*n],n);z=flts(b[8*n:12*n],n); v=list(zip(x,y,z))
            elif t==0x10:
                q=0;rots=[]
                for _ in range(n):
                    rid=b[q];q+=1
                    if rid==0: rots.append(('m',struct.unpack('<9f',b[q:q+36])));q+=36
                    else: rots.append(('i',rid))
                x=flts(b[q:q+4*n],n);y=flts(b[q+4*n:q+8*n],n);z=flts(b[q+8*n:q+12*n],n)
                v=[(rots[i],(x[i],y[i],z[i])) for i in range(n)]
        except Exception as e: print('ERR',pn,t,e,file=sys.stderr)
        if v is not None:
            for r,val in zip(refs,v): props[r][pn]=val
        else: props.setdefault('_unk',{})[(classes[cid][0],pn)]=t
    elif name==b'PRNT':
        n=struct.unpack('<i',data[1:5])[0]
        ch=accum(ints(data[5:5+4*n],n)); pr=accum(ints(data[5+4*n:5+8*n],n))
        for c,pp in zip(ch,pr): par[c]=pp
    elif name==b'END\x00': break
import pickle
pickle.dump((names,dict(props),par),open('./m.pkl','wb'))
c=collections.Counter(names.values()); print(c.most_common(25))
print(props.get('_unk'))
