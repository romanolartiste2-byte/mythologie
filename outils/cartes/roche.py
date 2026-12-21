# Caverne des Enfers et nuages de l'Olympe, en volume.
import numpy as np, math, sys, time
from numba import njit, prange
from scipy import ndimage as nd
from PIL import Image
from geo import bruit, ss, hx
W,H=3000,4800
def worley(n,k,s):
    g=np.random.default_rng(s); p=(g.random((k**3,3))+np.stack(np.meshgrid(*[np.arange(k)]*3,indexing='ij'),-1).reshape(-1,3))/k*n; from scipy.spatial import cKDTree
    t=cKDTree(p%n,boxsize=n); q=np.stack(np.meshgrid(*[np.arange(n)+.0]*3,indexing='ij'),-1).reshape(-1,3); d,_=t.query(q,workers=-1); return np.clip(1-d.reshape(n,n,n)/(n/k)*1.05,0,1)
def bruit3():
    import os
    if os.path.exists('worley.npy'): return np.load('worley.npy')
    n=128; v=.55*worley(n,4,1)+.27*worley(n,9,2)+.13*worley(n,19,3)+.07*worley(n,38,4); np.save('worley.npy',v.astype(np.float32)); return v.astype(np.float32)
@njit(fastmath=True,cache=False)
def vox(V,x,y,z):
    n=V.shape[0]; x%=n;y%=n;z%=n; i,j,k=int(x),int(y),int(z); a,b,c=x-i,y-j,z-k; i%=n;j%=n;k%=n; i1,j1,k1=(i+1)%n,(j+1)%n,(k+1)%n
    return ((V[i,j,k]*(1-a)+V[i1,j,k]*a)*(1-b)+(V[i,j1,k]*(1-a)+V[i1,j1,k]*a)*b)*(1-c)+((V[i,j,k1]*(1-a)+V[i1,j,k1]*a)*(1-b)+(V[i,j1,k1]*(1-a)+V[i1,j1,k1]*a)*b)*c
VR=bruit3()
def tuiles(S,cid,T,m):
    nx,ny=W//T+1,H//T+1; x0=((np.minimum(S[:,0],S[:,4])-np.maximum(S[:,3],S[:,7])-m)//T).clip(0,nx-1).astype(int); x1=((np.maximum(S[:,0],S[:,4])+np.maximum(S[:,3],S[:,7])+m)//T).clip(0,nx-1).astype(int); y0=((np.minimum(S[:,1],S[:,5])-np.maximum(S[:,3],S[:,7])-m)//T).clip(0,ny-1).astype(int); y1=((np.maximum(S[:,1],S[:,5])+np.maximum(S[:,3],S[:,7])+m)//T).clip(0,ny-1).astype(int)
    B=[[] for _ in range(nx*ny)]
    for i in range(len(S)):
        for y in range(y0[i],y1[i]+1):
            for x in range(x0[i],x1[i]+1): B[y*nx+x].append(i)
    st=np.r_[0,np.cumsum([len(b) for b in B])]; return nx,st,np.array([i for b in B for i in b],np.int64)
@njit(fastmath=True,cache=False)
def seg(S,i,x,y,z):
    ax,ay,az,ra,bx,by,bz,rb=S[i,0],S[i,1],S[i,2],S[i,3],S[i,4],S[i,5],S[i,6],S[i,7]; dx,dy,dz=bx-ax,by-ay,bz-az; l=dx*dx+dy*dy+dz*dz+1e-6; t=((x-ax)*dx+(y-ay)*dy+(z-az)*dz)/l; t=0. if t<0 else 1. if t>1 else t
    ex,ey,ez=x-ax-t*dx,y-ay-t*dy,z-az-t*dz; return math.sqrt(ex*ex+ey*ey+ez*ez)-(ra+(rb-ra)*t),t
@njit(fastmath=True,cache=False)
def champ(S,cid,idx,a,b,x,y,z):
    d=1e6; i=a; rn=1.
    while i<b:
        c=cid[idx[i]]; dc=1e6; rr=1.
        while i<b and cid[idx[i]]==c:
            q,t=seg(S,idx[i],x,y,z)
            if q<dc: dc=q; rr=S[idx[i],3]
            i+=1
        rn=rr if dc<d else rn; k=max(2.,min(26.,.62*rr)); h=max(k-abs(d-dc),0.)/k; d=min(d,dc)-h*h*k*.25
    if d>70: return d-50
    am=min(1.,rn/75.); w=vox(VR,x/7.5,y/12.5,z/7.5); w2=vox(VR,x/2.3+31,y/3.4,z/2.3); w3=vox(VR,x/.8+7,y/1.05,z/.8)
    return d+am*(105*(w-.42)+30*(w2-.42)+8*(w3-.42))
@njit(parallel=True,fastmath=True,cache=False)
def rendu(S,cid,arc,rm,st,idx,nx,T,P,tex,texu,texv):
    h,w=H//P,W//P; Z=np.full((h,w),-1e6,np.float32); N=np.zeros((h,w,3),np.float32); B=np.zeros((h,w),np.float32); A=np.zeros((h,w),np.float32); M=tex.shape[0]
    for j in prange(h):
        for i in range(w):
            x,y=(i+.5)*P,(j+.5)*P; k=int(y//T)*nx+int(x//T); a,b=st[k],st[k+1]
            if a==b: continue
            z=420.; ok=False
            for _ in range(190):
                d=champ(S,cid,idx,a,b,x,y,z)
                if d<.6: ok=True; break
                z-=d*.55
                if z<-1750: break
            if not ok: continue
            e=2.0; g0=g1=g2=0.
            for s in range(4):
                sx=1. if s in(0,3) else -1.; sy=1. if s in(2,3) else -1.; sz=1. if s in(1,3) else -1.
                q=champ(S,cid,idx,a,b,x+sx*e,y+sy*e,z+sz*e); g0+=sx*q; g1+=sy*q; g2+=sz*q
            l=math.sqrt(g0*g0+g1*g1+g2*g2)+1e-9; n0,n1,n2=g0/l,g1/l,g2/l
            occ=0.; sca=1.
            for s in range(1,6):
                o=s*8.; q=champ(S,cid,idx,a,b,x+n0*o,y+n1*o,z+n2*o); occ+=(o-q)*sca/o; sca*=.72
            A[j,i]=max(.0,1-occ*.36)
            # ombre portée du tronc et des grosses branches (vers la lumière, en haut à gauche)
            sh=1.; o=10.
            for s in range(9):
                X2,Y2,Z2=x-.50*o,y-.52*o,z+.69*o; kk=min(max(int(Y2//T),0),H//T)*nx+min(max(int(X2//T),0),W//T); q=champ(S,cid,idx,st[kk],st[kk+1],X2,Y2,Z2) if st[kk]<st[kk+1] else 60.
                sh=min(sh,.5+.5*q/(o*.16)); o+=max(8.,min(40.,q)); 
                if sh<.02: break
            A[j,i]+=10*math.floor(100*max(0.,min(1.,sh)))
            # écorce : moyenne pondérée des brins proches
            wt=bt=d0=d1=d2=0.; m=a
            while m<b:
                c=cid[idx[m]]; dc=1e6; bi=0; bt_=0.
                while m<b and cid[idx[m]]==c:
                    q,t=seg(S,idx[m],x,y,z)
                    if q<dc: dc=q; bi=idx[m]; bt_=t
                    m+=1
                rr=S[bi,3]+(S[bi,7]-S[bi,3])*bt_
                if dc>6+rr*.3: continue
                we=math.exp(-max(0.,dc)/(1.5+rr*.09)); tx,ty,tz=S[bi,4]-S[bi,0],S[bi,5]-S[bi,1],S[bi,6]-S[bi,2]; l=math.sqrt(tx*tx+ty*ty+tz*tz)+1e-9; tx/=l;ty/=l;tz/=l
                ex,ey=ty,-tx; le=math.sqrt(ex*ex+ey*ey)+1e-9; ex/=le; ey/=le; fx,fy,fz=-ey*tz*-1,-(ex*tz),ex*ty-ey*tx
                if fz<0: fx,fy,fz=-fx,-fy,-fz
                cx,cy,cz=x-(S[bi,0]+tx*l*bt_),y-(S[bi,1]+ty*l*bt_),z-(S[bi,2]+tz*l*bt_); th=math.atan2(cx*fx+cy*fy+cz*fz,cx*ex+cy*ey); fr=1.5*min(3.2,max(1.,(70./(rm[c]+4))**.62)); u=(th*rm[c]*.8*fr+c*131.7+arc[bi]*.10)%M; v=((arc[bi]+l*bt_)*fr*.36+c*77.3)%M
                iu,iv=int(u),int(v); fu,fv=u-iu,v-iv; i1,v1=(iu+1)%M,(iv+1)%M
                f=lambda q:(q[iv,iu]*(1-fu)+q[iv,i1]*fu)*(1-fv)+(q[v1,iu]*(1-fu)+q[v1,i1]*fu)*fv
                hb=f(tex); gu=f(texu); gv=f(texv); am=min(1.,rr/16.)
                sx,sy,sz=-math.sin(th)*ex+math.cos(th)*fx,-math.sin(th)*ey+math.cos(th)*fy,math.cos(th)*fz
                wt+=we; bt+=we*hb; d0+=we*am*(gu*sx+gv*tx*.8); d1+=we*am*(gu*sy+gv*ty*.8); d2+=we*am*(gu*sz+gv*tz*.8)
            if wt>0: bt/=wt;d0/=wt;d1/=wt;d2/=wt
            n0-=d0;n1-=d1;n2-=d2; l=math.sqrt(n0*n0+n1*n1+n2*n2)+1e-9; N[j,i,0]=n0/l;N[j,i,1]=n1/l;N[j,i,2]=n2/l; Z[j,i]=z; B[j,i]=bt
    return Z,N,B,A

r=np.random.default_rng(21); CH=[]
def ch(p,R,n=0,am=0.):
    p=np.array(p,float); R=np.array(R,float)
    if n: 
        t=np.linspace(0,len(p)-1,n); p=np.stack([np.interp(t,np.arange(len(p)),nd.gaussian_filter1d(p[:,k],.01)) for k in range(3)],1); R=np.interp(t,np.arange(len(R)),R)
        w=nd.gaussian_filter1d(r.standard_normal((n,3)),5,axis=0)*am*4; p=p+w; R=R*(1+.10*nd.gaussian_filter1d(r.standard_normal(n),4)*3)
    CH.append((p,np.maximum(R,1.5)))
def voute(x): return 2268+190*(abs(x-1500)/1500)**1.7+45*math.sin(x/210)+26*math.sin(x/83+1)
def caverne():
    for z,nb,dy in((-1500,2,20),(-1150,2,0),(-800,2,-10),(-480,2,0)):
        for k in range(nb):
            x=np.linspace(-250,3250,34); y=np.array([voute(q) for q in x])+dy-k*70+nd.gaussian_filter1d(r.standard_normal(34),1.6)*70; ch(np.c_[x,y,z+r.uniform(-70,70,34)],r.uniform(85,135,34),90,14)
    for s in(-1,1):   # épaules rocheuses au premier plan
        x=1500+s*np.linspace(1750,820,14); y=np.array([voute(q) for q in x])+np.linspace(60,-30,14); ch(np.c_[x,y,np.linspace(-150,-420,14)],np.linspace(210,40,14),50,18)
        for k in range(9):  # parois : piliers noués qui se resserrent vers le gouffre
            z=-180-k*125; yy=np.linspace(2280,4950,12); ec=np.interp(yy,[2300,2700,3300,3750,4150,4500,4950],[1440,1500,1560,1430,1130,1010,900])+k*26-(k%3)*70*(k>2); ch(np.c_[1500+s*(ec+r.uniform(-60,60,12)),yy,z+r.uniform(-60,60,12)],np.interp(yy,[2300,3000,3800,4950],[120,125,190,260])*r.uniform(.8,1.2,12),70,20)
        for k in range(16):  # corniches et leurs stalagmites
            y=r.uniform(2850,4500); ec=np.interp(y,[2300,3300,3750,4150,4500],[1420,1540,1410,1110,980]); x0=1500+s*(ec+60); z=r.uniform(-900,-250); L=r.uniform(120,300); ch([(x0,y,z),(x0-s*L*.6,y+20,z+30),(x0-s*L,y+45,z+40)],[80,52,14],14,8)
            for q in range(int(r.integers(2,6))): f=r.uniform(.2,.95); h=r.uniform(50,190); xx=x0-s*L*f; ch([(xx,y+20,z+30),(xx+r.uniform(-8,8),y-h*.5,z+30),(xx+r.uniform(-10,10),y-h,z+30)],[r.uniform(20,36),r.uniform(9,16),2],10,3)
    for k in range(26):  # fond : colonnes lointaines
        x=-60+k*125+r.uniform(-40,40); yy=np.linspace(2350,4950,9); q=np.interp(yy,[2350,3000,3700,4950],[1,.62,.85,1.35]); ch(np.c_[x+r.uniform(-40,40,9),yy,np.full(9,-1560)+r.uniform(-60,40,9)],r.uniform(62,92)*q,40,16)
    for k in range(330):  # stalactites, longues sur les côtés, serrées en grappes
        x=r.uniform(-50,3050); e=abs(x-1500)/1500; z=r.choice([-1450,-1150,-820,-500,-260],p=[.24,.24,.22,.2,.1]); 
        if z>-300 and e<.62: z=-900.
        L=(40+r.pareto(1.6)*95)*(.55+1.0*e); L=min(L,760*(.35+.65*e)); R0=8+L**.62*r.uniform(.55,.95); y=voute(x)+r.uniform(0,60); d=r.uniform(-.05,.05)*L; n=max(8,int(L/22))
        ch([(x,y-40,z),(x+d*.4,y+L*.35,z),(x+d,y+L,z)],[R0*1.5,R0*.62,2],n,R0*.10)
        for q in range(int(r.integers(0,4))): l=L*r.uniform(.2,.6); xx=x+r.choice([-1,1])*r.uniform(.7,2.)*R0; ch([(xx,y-20,z),(xx,y+l*.4,z),(xx+r.uniform(-4,4),y+l,z)],[R0*.8,R0*.34,1.6],8,1.5)
    for x,z,a in((215,-330,1.),(470,-760,.8),(2800,-330,1.05),(2560,-760,.8),(820,-1200,.7),(2230,-1200,.7)):  # colonnes entières
        ch([(x,voute(x)-20,z),(x+20,2620,z),(x-10,2950,z),(x+15,3330,z),(x-20,3700,z),(x,4200,z)],np.array([150,70,46,60,110,190])*a,60,12)
def roche_tex(M=1024):
    per=lambda s,e:(lambda q:q/q.std())(nd.gaussian_filter(np.random.default_rng(s).standard_normal((M,M)),e,mode='wrap')); h=0
    for s,e,a in((1,30,.34),(2,13,.26),(3,6,.18),(4,2.8,.11),(5,1.3,.06)): h=h+a*(1-np.abs(per(s,e))*1.25)
    return np.clip(.25+h,-.3,1.2)
def lum(P,N,A,z,X,Y,m):
    sh=np.floor(A/10)/100; ao=np.clip(A-1000*sh,0,1); return sh,ao
def rendre(P):
    t0=time.time(); caverne(); S=[];cid=[];arc=[];rm=[]
    for k,i in enumerate(sorted(range(len(CH)),key=lambda i:-CH[i][1].max())):
        c,R=CH[i]; l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; S.append(np.c_[c[:-1],R[:-1],c[1:],R[1:]]); cid+=[k]*(len(c)-1); arc.append(l[:-1]); rm.append(R.max())
    S=np.concatenate(S); cid=np.array(cid); arc=np.concatenate(arc); nx,st,idx=tuiles(S,cid,24,42); tex=roche_tex(); am=1.6; tu=(np.roll(tex,-1,1)-np.roll(tex,1,1))*.5*am; tv=(np.roll(tex,-1,0)-np.roll(tex,1,0))*.5*am
    Z,N,B,A=rendu(S,cid,arc,np.array(rm),st,idx,nx,24,P,tex,tu,tv); print(len(S),'segments, roche',round(time.time()-t0,1),flush=True)
    h,w=Z.shape; Y,X=np.mgrid[0:h,0:w].astype(np.float32)*P; m=Z>-1e5; z=np.where(m,Z,-1700); sh=np.floor(A/10)/100; ao=np.clip(A-1000*sh,0,1); b=np.clip(B,0,1.1)
    va=nd.zoom(bruit(h//4+1,w//4+1,max(4,360//(4*P)),4,9),4,order=1)[:h,:w]; strat=.5+.5*np.sin((Y+110*va+.2*z)/27); col=np.array(hx('5a4a48'))*(1-b[...,None])+np.array(hx('a08a7c'))*b[...,None]; col=col*(.88+.13*strat+.22*va)[...,None]
    c=np.zeros((h,w,3),np.float32)
    def pt(p,cou,ray,f=1.):
        nonlocal c
        d=[p[0]-X,p[1]-Y,p[2]-z]; q=np.sqrt(d[0]**2+d[1]**2+d[2]**2)+1; l=np.clip((N[...,0]*d[0]+N[...,1]*d[1]+N[...,2]*d[2])/q*.85+.15,0,1); c+=(col*(l*ao*f/(1+(q/ray)**2))[...,None])*np.array(cou)
    c+=col*(ao**1.3)[...,None]*np.array([.115,.115,.20]); so=ss(2620,2250,Y); c+=col*(np.clip(.62*N[...,0]-.62*N[...,1]+.48*N[...,2],0,1)*so*ao)[...,None]*np.array([1.9,1.25,.75]); c+=col*(np.clip(-N[...,1],0,1)*so*ao)[...,None]*np.array([.5,.55,.8])
    pt((1780,3050,260),(3.0,1.05,.30),620); pt((1500,4330,120),(3.4,.85,.22),560); pt((560,2900,300),(.55,1.15,1.9),700); pt((2500,2860,320),(1.0,.85,1.7),650); pt((2109,3023,300),(.9,1.1,.45),420); pt((1500,2560,-700),(.9,.8,1.6),520)
    # végétation et racines au bord de la croûte terrestre
    v=ss(.35,.85,-N[...,1]+.25*va)*ss(2480,2300,Y); c=c*(1-.75*v[...,None])+np.array(hx('7f8a44'))*(.45+1.1*np.clip(.5*N[...,0]-.6*N[...,1]+.4,0,1))[...,None]*.75*v[...,None]
    br=(1-np.exp(-np.clip(-z-260,0,None)/620))[...,None]; hz=np.stack([np.interp(Y,[2200,2500,3200,3800,4300,4800],q) for q in([.42,.17,.115,.12,.17,.09],[.33,.14,.105,.075,.075,.03],[.34,.25,.215,.135,.05,.025])],-1); hz=hz*(1+.35*va)[...,None]; c=np.where(m[...,None],c*(1-br)+hz*br*.92,hz*.86)
    return c.astype(np.float32),z,m
# ---- nuages : bruit de Worley 3D périodique, marche de rayons, ombre vers la lumière ----
@njit(fastmath=True,cache=False)
def couv(x,y,z,t):
    if t==0:   # ciel : mer de nuages, tours à gauche, trône de l'Olympe
        s=1900+130*math.sin(x/310+.6)+70*math.sin(x/127+2)-520*math.exp(-((x-230)/330)**2)-250*math.exp(-((x-820)/260)**2)-70*math.exp(-((x-2860)/250)**2)+.95*(z+560)+55*math.sin(z/95+x/400)
        a=(y-s)/300; a=min(a,.56)-max(0.,(y-2250)/260)
        q=((x-1500)/900)**2+((y-1010)/165)**2+((z+260)/420)**2; b=.62-q*.62
        c=.40-((x-2350)/420)**2-((y-560)/75)**2; d=.42-((x-560)/480)**2-((y-250)/70)**2
        return max(max(a,b),max(c,d)*.66)
    if t==1:   # devant l'Olympe
        u=abs(x-1500)/900; q=max(0.,u-.55)**2*3.4+((y-1165+250*min(1.25,u)**2.3-34*math.sin(x/190))/128)**2+((z-120)/230)**2; return .64-q*.62
    if t==3:   # écume de nuages sous le bord du disque de la Terre
        u=abs(x-1500)/900; r=1775+410*math.sqrt(max(0.,1-min(1.,u)**2)); q=((y-r-75-26*math.sin(x/160))/(95+60*u))**2+((z-150)/230)**2+max(0.,u-1.02)**2*9+max(0.,.35-u)**2*9; return .62-q*.60
    # les trois anneaux de nuit autour du col du Tartare (Hésiode, Théogonie 726)
    m=-9.
    for k in range(3):
        cy=3775+k*92; R=930-k*150; e=math.sqrt((x-1500)**2+(z+260)**2)-R; q=(e/170)**2+((y-cy-z*.16-26*math.sin(x/210+k*2))/46)**2; m=max(m,.52-.55*q)
    return m
@njit(parallel=True,fastmath=True,cache=False)
def nuage(V,x0,y0,w,h,P,t,z0,z1,lx,ly,lz,pas,ech):
    O=np.zeros((h,w,4),np.float32)
    for j in prange(h):
        for i in range(w):
            x,y=x0+i*P,y0+j*P; T=1.; L=A=0.; z=z0-pas*((i*.7548776662+j*.5698402910)%1.)
            while z>z1 and T>.02:
                c=couv(x,y,z,t)
                if c>-.62:
                    n=vox(V,x/ech,y/ech,z/ech)+.35*vox(V,x/ech*3.1+11,y/ech*3.1,z/ech*3.1)-.35*.42; d=c+n*1.25-.62
                    if d>0:
                        d=min(1.,d*3.2); dx,dy,dz=lx-x,ly-y,lz-z; q=math.sqrt(dx*dx+dy*dy+dz*dz); dx/=q;dy/=q;dz/=q; s=0.; o=16.
                        for m in range(6):
                            X,Y,Zz=x+dx*o,y+dy*o,z+dz*o; c2=couv(X,Y,Zz,t)
                            if c2>-.62: s+=min(1.,max(0.,(c2+vox(V,X/ech,Y/ech,Zz/ech)*1.25-.62)*3.2))*o*.55
                            o*=1.55
                        e=math.exp(-d*pas*.020); li=(.72*math.exp(-s*.013)+.28*math.exp(-s*.0035))*(1-.55*math.exp(-d*2.4)); a_=.45+.55*max(0.,min(1.,.5+c*.0+(1-c)*.5))
                        L+=T*(1-e)*li; A+=T*(1-e)*a_; T*=e
                z-=pas
            O[j,i,0]=L; O[j,i,1]=A; O[j,i,2]=0; O[j,i,3]=1-T
    return O
