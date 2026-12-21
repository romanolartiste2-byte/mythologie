# Îles flottantes sculptées en relief et rendues par lancer de rayons (vue oblique, soleil, ombres portées).
import numpy as np, math
from numba import njit, prange
from scipy import ndimage as nd
from geo import bruit, ss, hx
import os; N=int(os.environ.get('NG','1000')); C=N/2; PHI=math.radians(40)
ZZ,XX=np.mgrid[0:N,0:N].astype(np.float32)
@njit(parallel=True,fastmath=True,cache=True)
def rendre(h,u,m,col,em,ao,W,H,ech,cy,phi,hmax,umax,sun,amb,sunc,eau,t):
    N=h.shape[0]; out=np.zeros((H,W,4),np.float32); s,c=math.sin(phi),math.cos(phi)
    def lit(a,x,z):
        i=int(z);j=int(x)
        if i<0 or j<0 or i>=N-1 or j>=N-1: return -1e9
        f=z-i;g=x-j; return (a[i,j]*(1-g)+a[i,j+1]*g)*(1-f)+(a[i+1,j]*(1-g)+a[i+1,j+1]*g)*f
    for py in prange(H):
        for px in range(W):
            X=(px+.5-W/2)/ech+N/2; v=(H/2-py-.5)/ech+cy
            # v = y*c + (z-N/2)*s ; on part de y=hmax et on descend
            y=hmax; z=N/2+(v-y*c)/s; touche=0; pas=.7
            dy=-s*pas; dz=c*pas
            if X<1 or X>=N-2: continue
            while y>-umax:
                y+=dy; z+=dz
                if z>=N-2: break
                if z<1: continue
                i=int(z);j=int(X)
                if m[i,j]>.5:
                    if y<lit(h,X,z) and y>-lit(u,X,z): touche=1; break
            if not touche: continue
            a,b=0.,1.
            for k in range(6):
                q=(a+b)/2; yy=y-dy*q; zz=z-dz*q; i=int(zz);j=int(X)
                if m[i,j]>.5 and yy<lit(h,X,zz) and yy>-lit(u,X,zz): a=q
                else: b=q
            y-=dy*a; z-=dz*a; i=int(z);j=int(X); hh=lit(h,X,z)
            haut=y>hh-3.0 or y>1
            if y>-1.5 and (y>hh-6 or y>1.5):
                e=1.
                gx=(lit(h,X+e,z)-lit(h,X-e,z))/2; gz=(lit(h,X,z+e)-lit(h,X,z-e))/2
                if gx<-50: gx=-50
                if gz<-50: gz=-50
                if gx>50: gx=50
                if gz>50: gz=50
                nl=1/math.sqrt(gx*gx+gz*gz+1); nx,ny,nz=-gx*nl,nl,-gz*nl
                i2=min(N-1,int(z+1.6))
                if h[i2,j]>y+2.5: i=i2
                r,g,bb=col[i,j,0],col[i,j,1],col[i,j,2]; occ=ao[i,j]
                if eau[i,j]>.5 and occ<.95: occ=.95
                if eau[i,j]>.5:
                    ry=.35+.65*max(0,1-abs(nx*6+.2))
                    r*=.8+.3*ry; g*=.8+.3*ry; bb*=.85+.35*ry
                # ombre portée
                L=nx*sun[0]+ny*sun[1]+nz*sun[2]; om=1.
                if L>0:
                    q=2.
                    while q<220:
                        hx_=lit(h,X+sun[0]*q,z+sun[2]*q)
                        if hx_>y+sun[1]*q+(3. if eau[i,j]>.5 else .4): om=.0; break
                        q+=1.+q*.03
                L=max(0,L)*om
                hal=max(0.,1-abs(nz*(-c)+ny*s))**2*.25
                for k,cc in ((0,r),(1,g),(2,bb)):
                    out[py,px,k]=cc*((amb[k]*(.55+.45*ny)*occ)+sunc[k]*L+hal*amb[k])+em[i,j,k]
            else:
                e=2.
                gx=(lit(u,X+e,z)-lit(u,X-e,z))/4; gz=(lit(u,X,z+e)-lit(u,X,z-e))/4
                if abs(gx)>1e3: gx=0.
                if abs(gz)>1e3: gz=-3.
                nl=1/math.sqrt(gx*gx+gz*gz+1); nx,ny,nz=-gx*nl*-1*-1,-nl,gz*nl
                L=max(0,-gx*nl*sun[0]*-1*-1*-1+nz*sun[2]*.6+.15)
                st=.82+.18*math.sin(y*.23+3*math.sin(X*.03)+2*math.sin(z*.05))+.08*math.sin(y*.9+X*.11)
                pr=max(0.,1+y/umax); f=(.35+.65*pr)*st
                for k in range(3): out[py,px,k]=t[k]*f*(amb[k]*.7+sunc[k]*L*.8)
            out[py,px,3]=1
    return out
def forme(seed,ray=.44,rug=.09):
    d=np.hypot(XX-C,ZZ-C)/N; a=np.arctan2(ZZ-C,XX-C); b=bruit(N,N,170,5,seed)
    f=ray-d+rug*b*.55; return f  # >0 dans l'île
class Ile:
    def __init__(s,seed,ray=.43,rug=.09,prof=250):
        s.r=np.random.default_rng(seed); s.seed=seed; f=forme(seed,ray,rug); lab,n=nd.label(f>0); f=np.where(lab==lab[N//2,N//2],f,-1)
        s.f=f; s.m=(f>0).astype(np.float32); s.d=nd.distance_transform_edt(f>0)
        k=np.clip(s.d/(N*ray),0,1); b=bruit(N,N,70,4,seed+9); b2=1-np.abs(bruit(N,N,34,3,seed+8))
        s.u=np.clip(18+prof*2.35*(k**.92)*(.88+.16*b)+60*b2*np.sqrt(k),4,None).astype(np.float32)
        s.h=np.zeros((N,N),np.float32); s.c=np.zeros((N,N,3),np.float32); s.e=np.zeros((N,N,3),np.float32); s.w=np.zeros((N,N),np.float32); s.roche=(.42,.36,.31)
    def sol(s,h,pts,var=.10):
        s.h=np.where(s.m>0,h,0).astype(np.float32); xs=[p[0] for p in pts]; g=np.hypot(*np.gradient(nd.gaussian_filter(s.h,1.5))); v=s.h+bruit(N,N,30,4,s.seed+3)*pts[-1][0]*.05
        c=np.stack([np.interp(v,xs,[hx(p[1])[k] for p in pts]) for k in range(3)],-1); s.c=(c*(1+var*bruit(N,N,9,3,s.seed+4)*.5+.07*bruit(N,N,80,3,s.seed+5))[...,None]).astype(np.float32); s.pente=g
    def peint(s,masque,coul,f=1.): a=(np.clip(masque,0,1)*f)[...,None]; s.c=s.c*(1-a)+np.array(hx(coul) if isinstance(coul,str) else coul,np.float32)*a
    def roc(s,coul,a=.6,b=1.4): s.peint(ss(a,b,s.pente),coul,.9)
    def eau(s,masque,coul,niv=None,vague=.35):
        k=masque&(s.m>0); 
        if niv is not None: s.h[k]=niv
        s.h[k]+=(bruit(N,N,7,2,s.seed+20)*vague)[k]; s.w[k]=1; s.peint(k.astype(np.float32),coul)
    def arbre(s,x,z,r,h,coul,rond=False):
        R=int(r+2); x0,z0=int(x),int(z)
        if x0<R+1 or z0<R+1 or x0>N-R-2 or z0>N-R-2 or s.d[z0,x0]<R: return
        sl=(slice(z0-R,z0+R+1),slice(x0-R,x0+R+1)); d=np.hypot(XX[sl]-x,ZZ[sl]-z)/r; b=s.h[z0,x0]
        t=b+h*(np.sqrt(np.clip(1-d*d,0,1))*.75+.25 if rond else np.clip(1-d,0,1)*.88+.12); k=(d<1)&(t>s.h[sl]); s.h[sl]=np.where(k,t,s.h[sl]); v=(.72+.45*np.clip(1-d,0,1))[...,None]*np.array(coul); s.c[sl]=np.where(k[...,None],v,s.c[sl])
    def foret(s,masque,n,coul,r=(3.5,6),h=(12,22),rond=False,var=.18):
        c=np.array(hx(coul)); k=0; pts=[]
        X=s.r.integers(12,N-12,n*4);Z=s.r.integers(12,N-12,n*4); ok=(masque[Z,X])&(s.w[Z,X]<.5); X,Z=X[ok][:n],Z[ok][:n]; o=np.argsort(-Z)
        for x,z in zip(X[o],Z[o]): s.arbre(x,z,s.r.uniform(*r),s.r.uniform(*h),c*(1+s.r.normal(0,var))*np.array([1+s.r.normal(0,.05),1,1]),rond)
    def plat(s,x,z,r,mel=1.):
        d=np.hypot(XX-x,ZZ-z)/r; n=s.h[int(z),int(x)]; k=1-ss(.75,1.25,d); s.h=(s.h*(1-k*mel)+n*k*mel).astype(np.float32); return n
    def hall(s,x,z,L,l,mur,toit,ang=0,cm='6b4a2e',ct='8a5a30',em=None,col=False):
        a=math.radians(ang); X=(XX-x)*math.cos(a)+(ZZ-z)*math.sin(a); Z=-(XX-x)*math.sin(a)+(ZZ-z)*math.cos(a)
        k=(np.abs(X)<L/2)&(np.abs(Z)<l/2); b=s.h[int(z),int(x)]; hh=b+mur+toit*np.clip(1-np.abs(Z)/(l/2),0,1); s.h=np.where(k,np.maximum(hh,s.h),s.h).astype(np.float32)
        ct=np.array(hx(ct)); st=1+.13*np.sin(X*1.25)+.1*(np.abs(Z)<1.2); s.c=np.where(k[...,None],ct*st[...,None],s.c)
        bd=k&((np.abs(X)>L/2-1.6)|(np.abs(Z)>l/2-1.6)); t=np.array(hx(cm))*np.ones((N,N,1)); 
        if col: t=t*np.where(np.sin((X+Z)*1.15)>-.1,1.1,.42)[...,None]
        s.c=np.where(bd[...,None],t,s.c).astype(np.float32); s.w=np.where(k,0,s.w)
        if em is not None: s.e=np.where((k&(np.abs(Z)<1.6))[...,None],np.array(em,np.float32),s.e)
    def mur(s,x,z,r,ep,h,coul='9a8f7d',ouv=None,crenel=True,ry=None):
        dx,dz=XX-x,(ZZ-z)*(1 if ry is None else r/ry); d=np.hypot(dx,dz); a=np.arctan2(dz,dx); k=np.abs(d-r)<ep/2
        if ouv is not None: k&=np.abs((a-math.radians(ouv)+np.pi)%(2*np.pi)-np.pi)>9/r
        base=nd.gaussian_filter(s.h,4); t=base+h+(2.2*(np.sin(a*r*.55)>0) if crenel else 0); s.h=np.where(k&(s.m>0),np.maximum(s.h,t),s.h).astype(np.float32); s.peint(k.astype(np.float32),coul)
    def tour(s,x,z,r,h,toit,cm='8f8674',ct='7a3b2a',em=None):
        d=np.hypot(XX-x,ZZ-z); b=s.h[int(z),int(x)]; k=d<r; s.h=np.where(k,np.maximum(s.h,b+h+toit*np.clip(1-d/r,0,1)),s.h).astype(np.float32); s.peint(k.astype(np.float32),ct if toit else cm); s.peint(((d<r)&(d>r-1.6)).astype(np.float32),cm); s.w=np.where(k,0,s.w)
        if em is not None: s.e=np.where((d<r*.5)[...,None],np.array(em,np.float32),s.e)
    def rend(s,W,sun=(-.55,.62,-.56),amb=(.42,.47,.58),sunc=(1.05,.95,.78),phi=PHI,ss_=2):
        h=s.h.copy(); v=np.where(s.m>0,h,0); ao=np.clip(1+(v-nd.gaussian_filter(v,5))*.045,.35,1.15)*np.clip(1+(v-nd.gaussian_filter(v,26))*.010,.5,1.12)
        sun=np.array(sun,np.float64); sun/=np.linalg.norm(sun); hmax=float(h[s.m>0].max())+2; umax=float(s.u[s.m>0].max())+2; s.h=h
        ech=W*ss_/N; sp,cp=math.sin(phi),math.cos(phi); top=hmax*cp+C*sp; bas=-umax*cp-C*sp*.75; Hh=int((top-bas)*ech); cy=(top+bas)/2
        o=rendre(h,s.u.astype(np.float32),s.m,s.c.astype(np.float32),s.e.astype(np.float32),ao.astype(np.float32),W*ss_,Hh//2*2,ech,cy,phi,hmax,umax,sun,np.array(amb,np.float64),np.array(sunc,np.float64),s.w,np.array(s.roche,np.float64))
        H=o.shape[0]//ss_; o=o[:H*ss_].reshape(H,ss_,W,ss_,4).mean((1,3)); al=o[...,3:]; o[...,:3]=np.where(al>0,o[...,:3]/np.maximum(al,1e-4),0)
        s.proj=lambda x,z,dy=0:((x-C)*W/N+W/2, H/2-((s.h[int(z),int(x)]+dy)*cp+(z-C)*sp-cy)*W/N)
        return o
def monts(seed,ech=150,p=1.):  # crêtes
    a=np.zeros((N,N),np.float32); w=1;t=0; poids=1
    for k in range(6):
        r=1-np.abs(bruit(N,N,ech/2**k,1,seed+k*7)); r=np.clip(r,0,1)**2; a+=w*r*poids; poids=np.clip(r*1.6,0,1); t+=w; w*=.5
    return (a/t)**p
