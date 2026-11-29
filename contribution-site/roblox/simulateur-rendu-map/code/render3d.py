import numpy as np, math, sys, time
from PIL import Image
W,H,SS=1600,900,2
rows=[l.rstrip('\n').split('\t') for l in open('parts.tsv')]
N=len(rows)
M=np.array([[float(v) for v in r[10].split()] for r in rows],dtype=np.float64)
P=M[:,:3];R=M[:,3:].reshape(N,3,3)
S=np.array([[float(r[7]),float(r[8]),float(r[9])] for r in rows])
COL=np.array([[float(r[4]),float(r[5]),float(r[6])] for r in rows])
TR=np.array([float(r[3]) for r in rows])
BALL=np.array(['Ball' in r[1] for r in rows])
STUDTOP=np.array([('Studs' in r[13]) and r[2].endswith('Plastic') and not r[2].endswith('SmoothPlastic') for r in rows])&(S[:,0]>=1)&(S[:,2]>=1)
NEON=np.array([r[2].endswith('Neon') for r in rows])
def build(sel):
    """triangles (T,3,3) monde, normales, couleur, transparence, flag studs, attr(T,3,2)"""
    V=[];Nn=[];C=[];T=[];F=[];A=[]
    idx=np.nonzero(sel&~BALL)[0]
    Pn,Rn,Sn=P[idx],R[idx],S[idx]
    for a in range(3):
        for s in(-1,1):
            b,c=[k for k in range(3) if k!=a]
            cs=[(-1,-1),(1,-1),(1,1),(-1,1)]
            loc=np.zeros((4,3));
            for k,(u,v) in enumerate(cs):loc[k,a]=s*.5;loc[k,b]=u*.5;loc[k,c]=v*.5
            lv=loc[None,:,:]*Sn[:,None,:]                       # (n,4,3)
            wv=np.einsum('nij,nkj->nki',Rn,lv)+Pn[:,None,:]
            nl=np.zeros(3);nl[a]=s;nw=np.einsum('nij,j->ni',Rn,nl)
            att=np.stack([lv[:,:,b]+Sn[:,None,b]/2,lv[:,:,c]+Sn[:,None,c]/2],-1)
            top=(a==1 and s==1)
            for tri in((0,1,2),(0,2,3)):
                V.append(wv[:,list(tri),:]);Nn.append(nw);C.append(COL[idx]);T.append(TR[idx])
                F.append(STUDTOP[idx] if top else np.zeros(len(idx),bool));A.append(att[:,list(tri),:])
    # sphères (Ball) : icosphère simple
    bi=np.nonzero(sel&BALL)[0]
    if len(bi):
        t=(1+5**.5)/2
        v=np.array([[-1,t,0],[1,t,0],[-1,-t,0],[1,-t,0],[0,-1,t],[0,1,t],[0,-1,-t],[0,1,-t],[t,0,-1],[t,0,1],[-t,0,-1],[-t,0,1]],float);v/=np.linalg.norm(v[0])
        f=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
        for (i,j,k) in f:
            tv=v[[i,j,k]]
            lv=tv[None]*(S[bi][:,None,:]/2)
            wv=np.einsum('nij,nkj->nki',R[bi],lv)+P[bi][:,None,:]
            nw=np.einsum('nij,j->ni',R[bi],tv.mean(0)/np.linalg.norm(tv.mean(0)))
            V.append(wv);Nn.append(nw);C.append(COL[bi]);T.append(TR[bi]);F.append(np.zeros(len(bi),bool));A.append(np.zeros((len(bi),3,2)))
    return [np.concatenate(x) for x in(V,Nn,C,T,F,A)]
def render(cam,yaw,pitch,fov,name,maxd=1500,sun=(0.38,0.82,0.42)):
    t0=time.time()
    V,Nn,C,T,F,A=TRI
    cam=np.array(cam,float)
    f=np.array([math.sin(yaw)*math.cos(pitch),math.sin(pitch),math.cos(yaw)*math.cos(pitch)])
    r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    Fp=(W*SS/2)/math.tan(math.radians(fov/2))
    d=V-cam
    vis=np.einsum('ti,ti->t',Nn,d[:,0,:])<0
    vis&=(np.linalg.norm(d[:,0,:],axis=1)<maxd)&(T<0.99)
    sel=np.nonzero(vis)[0]
    d=d[sel];cz=d@f;cx=d@r;cy=d@u
    near=0.5
    front=(cz>near).all(1);part=(cz>near).any(1)&~front
    L=np.array(sun);L/=np.linalg.norm(L)
    shade=0.52+0.55*np.clip(Nn[sel]@L,0,1)
    zb=np.zeros((H*SS,W*SS),np.float32);img=np.zeros((H*SS,W*SS,3),np.float32)
    # ciel
    yy=np.linspace(0,1,H*SS)[:,None,None]
    sky=(1-yy)*np.array([108,166,244])+yy*np.array([170,212,252]);img[:]=sky/255.
    queue=[]
    def push(sx,sy,iz,att,i):
        queue.append((sx,sy,iz,att,i))
    sxA=W*SS/2+Fp*cx/np.where(cz>near,cz,1);syA=H*SS/2-Fp*cy/np.where(cz>near,cz,1)
    onscreen=(~((sxA<0).all(1)|(sxA>W*SS).all(1)|(syA<0).all(1)|(syA>H*SS).all(1)))
    for k in np.nonzero(front&onscreen)[0]:push(sxA[k],syA[k],1/cz[k],A[sel[k]],k)
    for k in np.nonzero(part)[0]:
        poly=[(cx[k,j],cy[k,j],cz[k,j],A[sel[k]][j,0],A[sel[k]][j,1]) for j in range(3)];out=[]
        for j in range(3):
            a,b=poly[j],poly[(j+1)%3]
            if a[2]>near:out.append(a)
            if (a[2]>near)!=(b[2]>near):
                t=(near-a[2])/(b[2]-a[2]);out.append(tuple(a[q]+t*(b[q]-a[q]) for q in range(5)))
        for j in range(1,len(out)-1):
            tv=[out[0],out[j],out[j+1]]
            sx=np.array([W*SS/2+Fp*p[0]/p[2] for p in tv]);sy=np.array([H*SS/2-Fp*p[1]/p[2] for p in tv])
            push(sx,sy,np.array([1/p[2] for p in tv]),np.array([[p[3],p[4]] for p in tv]),k)
    def draw(sx,sy,iz,att,i,alpha=None):
        x0=max(int(sx.min()),0);x1=min(int(sx.max())+1,W*SS);y0=max(int(sy.min()),0);y1=min(int(sy.max())+1,H*SS)
        if x1<=x0 or y1<=y0:return
        den=(sy[1]-sy[2])*(sx[0]-sx[2])+(sx[2]-sx[1])*(sy[0]-sy[2])
        if abs(den)<1e-9:return
        px=np.arange(x0,x1)[None,:]+.5;py=np.arange(y0,y1)[:,None]+.5
        w0=((sy[1]-sy[2])*(px-sx[2])+(sx[2]-sx[1])*(py-sy[2]))/den
        w1=((sy[2]-sy[0])*(px-sx[2])+(sx[0]-sx[2])*(py-sy[2]))/den
        w2=1-w0-w1;e=-1e-4
        m=(w0>=e)&(w1>=e)&(w2>=e)
        izv=w0*iz[0]+w1*iz[1]+w2*iz[2]
        sub=zb[y0:y1,x0:x1];m&=izv>sub
        if not m.any():return
        col=C[sel[i]]*shade[i]
        out=np.empty((m.sum(),3),np.float32);out[:]=col
        if F[sel[i]]:
            ys,xs=np.nonzero(m)
            a0,a1,a2=w0[ys,xs]*iz[0],w1[ys,xs]*iz[1],w2[ys,xs]*iz[2];tot=a0+a1+a2
            u_=(a0*att[0,0]+a1*att[1,0]+a2*att[2,0])/tot;v_=(a0*att[0,1]+a1*att[1,1]+a2*att[2,1])/tot
            fx=(u_%1)-.5;fz=(v_%1)-.5;rr=np.hypot(fx,fz)
            k=np.where(rr<.27,1.12,np.where(rr<.36,.74,1.0))
            dist=1/tot;k=1+(k-1)*np.clip(1.4-dist/260,0,1)
            out*=k[:,None]
        if alpha is None:
            img[y0:y1,x0:x1][m]=out;sub[m]=izv[m]
        else:
            dst=img[y0:y1,x0:x1];dst[m]=dst[m]*(1-alpha)+out*alpha
    opaque=[q for q in queue if T[sel[q[4]]]<=0.05]
    glass=[q for q in queue if T[sel[q[4]]]>0.05]
    for q in opaque:draw(*q)
    for q in glass:draw(*q,alpha=1-T[sel[q[4]]])
    im=np.clip(img*255,0,255).astype(np.uint8)
    Image.fromarray(im).resize((W,H),Image.LANCZOS).save(name)
    print(name,len(queue),'tris',round(time.time()-t0,1),'s')
TRI=build(np.ones(N,bool))
print('triangles',len(TRI[0]))
if __name__=='__main__':
    which=sys.argv[1] if len(sys.argv)>1 else 'spawn'
    views={'spawn':((0,40,-16),0,-math.radians(13),72,'vue_spawn.png'),
           'aerienne':((0,300,-150),0,-math.radians(52),60,'vue_aerienne.png'),
           'couloir':((0,-6,-40),math.pi,-math.radians(3),75,'vue_couloir.png')}
    cam,yw,pt,fv,nm=views[which];render(cam,yw,pt,fv,'./'+nm,maxd=700 if which!='aerienne' else 2500)
