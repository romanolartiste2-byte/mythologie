"""calques pour le moteur (js/anim.js) : decor | personnage // yeux fermes | zones qui ondulent. PXZ=2 python3 calques.py <dossier> [ids]"""
import sys,os
from concurrent.futures import ProcessPoolExecutor
from scipy import ndimage as nd
import monstres_g,bb
from betes import *;import geants
from monstres_g import N,GR
A={**BETES,**geants.G,**N,**GR};A['thora-serpent']=A.pop('ragnar');A['lejre-beast']=A.pop('bodvar-bjarki')
F0=1
def propre(L):
    """enleve les particules isolees : si 6 images sur 8 sont d'accord, on prend leur couleur"""
    T=np.stack(L).astype(np.int16);m=np.median(T,0);ok=(np.abs(T-m).max(3)<=6).sum(0)>=6;o=L[F0].copy();o[ok]=m[ok].astype(np.uint8);return o,ok
def un(k):
    F,C,V=A[k];ferme=[False];bb.cligne=lambda n=0:ferme[0];bb.CL.update(f=F0,n=0)
    p=C(F0,0);bb.CL['n']=0;ferme[0]=True;q=C(F0,0);ferme[0]=False;omb=np.roll(p.a,(int(2*Z),int(4*Z)),(0,1))&~p.a
    fd,av,fe=[],[],[]
    for f in range(8):
        for X,pp in((fd,None),(av,p),(fe,q)):
            s=F(f)
            s.c[omb]=(s.c[omb]*.55).astype(np.uint8)
            if pp is not None: s.c[pp.a]=pp.c[pp.a]
            V(s,f);X.append(s.c.copy())
    B,ok=propre(fd);P,_=propre(av);Q,_=propre(fe)
    # zones vivantes du decor : flammes, eau
    v=np.stack(fd).astype(float).std(0).max(2)*(~ok);v=nd.gaussian_filter(nd.grey_opening(np.minimum(v/22,1),3),3);v=np.round(np.clip(v*1.7,0,1)*12)/12
    ch=nd.gaussian_filter((v>.2)*(B[...,0].astype(int)>B[...,2]+25)*1.,9)/(nd.gaussian_filter((v>.2)*1.,9)+.02);ch=np.round(ch*8)/8*(v>0)
    rgba=lambda c,a:np.dstack([np.where(a[...,None],c,0),a*255]).astype(np.uint8);d=np.any(P!=Q,2)&q.a
    M=np.dstack([v*255,ch*255,v*0,np.full(v.shape,255)]).astype(np.uint8);h,w=p.a.shape
    o=np.vstack([np.hstack([rgba(B,np.ones_like(p.a)),rgba(P,p.a)]),np.hstack([rgba(Q,d),M])]);n=f'{sys.argv[1]}/{k}.webp'
    Image.fromarray(o,'RGBA').save(n,lossless=True,quality=95,method=5);return k,os.path.getsize(n)//1024,round(float(v.mean()),3),int(d.sum()),round(float(p.a.mean()),2)
if __name__=='__main__':
    with ProcessPoolExecutor(3) as E:
        for r in E.map(un,sys.argv[2:] or list(A)): print(*r,flush=True)
    print('FINI')
