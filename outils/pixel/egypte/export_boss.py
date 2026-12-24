"""boss egyptiens : <id>-f.webp (attend), <id>-h.webp (touche), et la feuille de calques lue par js/anim.js
PXZ=2 python3 export_boss.py <dossier boss> <dossier calques> [ids]"""
import sys
from concurrent.futures import ProcessPoolExecutor
from scipy import ndimage as nd
from boss_base import *
from boss_a import A_
from boss_b import B_
from boss_c import C_
A={**A_,**B_,**C_};F0=1
EAU={'sekhmet':0,'shezmu':84,'set':0,'apophis':0,'maga':0,'undying-serpent':0,'nun':0} # sous cette hauteur, les zones vivantes rouges ou dorees sont de l'eau, pas du feu
up=lambda c:Image.fromarray(c).resize((W*4,H*4),0)
def propre(L):
    T=np.stack(L).astype(np.int16);m=np.median(T,0);ok=(np.abs(T-m).max(3)<=6).sum(0)>=6;o=L[F0].copy();o[ok]=m[ok].astype(np.uint8);return o,ok
def un(k):
    up(compose(A,k,F0)).save(f'{sys.argv[1]}/{k}-f.webp',lossless=True,quality=90,method=5);up(compose(A,k,F0,1)).save(f'{sys.argv[1]}/{k}-h.webp',lossless=True,quality=90,method=5)
    F,C_c,V=A[k];ferme=[False];bb.cligne=lambda n=0:ferme[0];bb.CL.update(f=F0,n=0)
    p=C_c(F0,0);bb.CL['n']=0;ferme[0]=True;q=C_c(F0,0);ferme[0]=False;omb=ombre(p.a);fd,av,fe=[],[],[]
    for f in range(8):
        for X,pp in((fd,None),(av,p),(fe,q)):
            s=F(f);s.c[omb]=(s.c[omb]*.55).astype(np.uint8)
            if pp is not None: s.c[pp.a]=pp.c[pp.a]
            V(s,f);X.append(s.c.copy())
    B,ok=propre(fd);P,_=propre(av);Q,_=propre(fe)
    v=np.stack(fd).astype(float).std(0).max(2)*(~ok);v=nd.gaussian_filter(nd.grey_opening(np.minimum(v/22,1),3),3);v=np.round(np.clip(v*1.7,0,1)*12)/12
    if k=='apophis': v=v*(yy>70)
    if k=='nun': v=np.full(v.shape,5/12) # tout le decor est de l'eau
    ch=nd.gaussian_filter((v>.2)*(B[...,0].astype(int)>B[...,2]+25)*1.,9)/(nd.gaussian_filter((v>.2)*1.,9)+.02);ch=np.round(ch*8)/8*(v>0)
    if k in EAU: ch=ch*(yy<EAU[k])
    rgba=lambda c,a:np.dstack([np.where(a[...,None],c,0),a*255]).astype(np.uint8);d=np.any(P!=Q,2)&q.a
    M=np.dstack([v*255,ch*255,v*0,np.full(v.shape,255)]).astype(np.uint8)
    o=np.vstack([np.hstack([rgba(B,np.ones_like(p.a)),rgba(P,p.a)]),np.hstack([rgba(Q,d),M])]);n=f'{sys.argv[2]}/{k}.webp'
    Image.fromarray(o,'RGBA').save(n,lossless=True,quality=95,method=5);return k,os.path.getsize(n)//1024,'vivant',round(float(v.mean()),3),'clin',int(d.sum()),'corps',round(float(p.a.mean()),2)
if __name__=='__main__':
    with ProcessPoolExecutor(3) as E:
        for r in E.map(un,sys.argv[3:] or list(A)): print(*r,flush=True)
