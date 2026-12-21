# Yggdrasil en un seul volume : champ de distance (cônes arrondis fondus), écorce, feuillage, profondeur réelle.
import numpy as np, math, sys, time
from numba import njit, prange
from scipy import ndimage as nd
from scipy.interpolate import CubicSpline
from PIL import Image
from geo import bruit, ss, hx
W,H=3000,4000; PAS=int(sys.argv[1]) if len(sys.argv)>1 and __name__=='__main__' else 1
POS=dict(asgard=(1500,760),vanaheim=(480,1190),alfheim=(2525,1190),midgard=(1500,2010),jotunheim=(2480,2150),svartalfheim=(500,2230),niflheim=(530,3190),muspellheim=(2470,3190),hel=(1500,3440))
r=np.random.default_rng(11); CH=[]; TIPS=[]
def spl(p,n):
    p=np.array(p,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1)**.6)]; return CubicSpline(d,p)(np.linspace(0,d[-1],n))
def pousse(c,R,niv,feuille,dens=1.,debut=.35):
    """c : points 3D, R : rayons. Ajoute la chaîne puis ses rameaux."""
    CH.append((c,R,feuille)); n=len(c); L=np.linalg.norm(np.diff(c,axis=0),axis=1).sum()
    if feuille and niv>=1:
        for f in ([1.] if niv>2 else [1.,.8,.6] if niv==2 else [1.,.86]): TIPS.append((*c[int(f*(n-1))],niv))
    if niv>=4: return
    nb=int(max(1,L/([95,70,52,40][niv]))*dens); 
    for k in range(nb):
        f=debut+(1-debut)*(k+r.random())/nb; q=min(n-2,int(f*n)); t=c[q+1]-c[max(0,q-1)]; t/=np.linalg.norm(t)+1e-6
        rr=R[q]*r.uniform(.42,.68)
        if rr<1.5: continue
        s=1 if (k+niv)%2 else -1; a=s*r.uniform(.45,1.05); ax=np.array([t[0]*math.cos(a)-t[1]*math.sin(a),t[0]*math.sin(a)+t[1]*math.cos(a),t[2]*.4+r.uniform(-.55,.55)])
        l=min(rr*r.uniform(13,21)+36,L*.62); g=np.array([0,-.55,0]) if feuille else np.array([0,.5,0]); m=7+int(l/26); p=[c[q]]; d=ax/np.linalg.norm(ax)
        for _ in range(m): d=d+g*(.30 if feuille else .16)*1.6/ m*3+r.normal(0,.13,3)*[1,1,.7]; d/=np.linalg.norm(d); p.append(p[-1]+d*l/m)
        p=np.array(p); u=np.linspace(0,1,len(p)); pousse(p,np.maximum(1.1,rr*(1-u)**.75),niv+1,feuille,dens,.25)
def axe(y): return np.interp(y,[900,1300,1700,2100,2600,3050],[1500,1512,1490,1518,1488,1500])
def anneau(y): return np.interp(y,[1000,1250,1700,2300,2750,3000,3150],[95,92,100,120,150,205,270])
def helice(a,y): th=a+(3100-y)/620; return np.c_[axe(y)+np.sin(th)*anneau(y),y,-330+np.cos(th)*anneau(y)*.85]
def membre(yb,yd,cote,ext,r0,r1,niv=0,feuille=True,dens=1.,debut=None,pw=.9):
    """Un brin du tronc qui le suit en torsade de yb à yd, puis s'en écarte vers les points ext."""
    a=(math.asin(.93)*cote if abs(cote)==1 else cote)-(3100-yd)/620; y=np.linspace(yb,yd,6); h=helice(a,y); n=130
    c=spl(np.r_[h,np.array(ext,float)],n); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; u=L/L[-1]; j=np.abs(c[:,1]-yd).argmin(); 
    w=nd.gaussian_filter1d(r.standard_normal((n,3)),4,axis=0)*r0*.22*ss(u[j]*.9,min(1,u[j]*1.4+.05),u)[:,None]; w[-1]=0; c=c+w
    v=np.clip((u-u[j]*.8)/(1-u[j]*.8),0,1); R=r1+(r0-r1)*(1-v)**pw; R*=ss(-.02,.16,u)*.5+.5; R*=1+.09*nd.gaussian_filter1d(r.standard_normal(n),3)*2
    pousse(c,R,niv,feuille,dens,(u[j]+.12) if debut is None else debut); return c
def contour(n):
    I=np.load(f'ile_{n}.npy',mmap_mode='r'); h,w=I.shape[:2]; a=np.array(I[::4,::4,3])>.5; x0,y0=POS[n][0]-w//2,POS[n][1]-h//2; cx=a.shape[1]//2; bas={}
    for i in range(a.shape[1]):
        k=np.nonzero(a[:,i])[0]
        if len(k): bas[x0+i*4]=(y0+k[0]*4,y0+k[-1]*4)
    return bas
RIM=dict(asgard=(715,620,300),midgard=(1865,650,395))
def main_(n,src,nb,rr,feuille,haut=.90,zt=150):
    """Des doigts partent de src, passent devant le dessous de l'île et s'agrippent au bord."""
    b=contour(n); xs=np.array(sorted(b)); ha=np.array([b[x][0] for x in xs]); ba=np.array([b[x][1] for x in xs]); l,ri=xs[0],xs[-1]; src=np.array(src,float)
    for k in range(nb):
        f=(k+.5+r.uniform(-.25,.25))/nb; x=l+(ri-l)*(.02+.96*f); i=np.abs(xs-x).argmin(); e=abs(2*f-1); 
        yb=ba[i]; yr=ha[i]+(yb-ha[i])*(haut-.30*e**4*(haut<.95))
        if n in RIM: cy_,rx_,ry_=RIM[n]; yr=min(yb,cy_+ry_*math.sqrt(max(0,1-((x-1500)/rx_)**2))-10)
        m=src+(np.array([x,yb,0])-src)*.55; m[2]=zt*.75; m[1]=max(m[1],np.interp(m[0],xs,ba)-30+60*e)
        q=np.array([x+(x-src[0])*.05,yb-(yb-yr)*.35,zt+20]); fin=np.array([x-(x-src[0])*.07*r.uniform(.3,1.6),yr,zt+30]); cr=fin+np.array([-(x-src[0])*.12+r.uniform(-15,15),r.uniform(-28,6),8])
        c=spl([src,m,q,fin,cr],70); w=nd.gaussian_filter1d(r.standard_normal((70,3)),3,axis=0)*rr*.55; w[0]=0; c+=w; u=np.linspace(0,1,70); R0=rr*r.uniform(.7,1.15); pousse(c,1.6+(R0-1.6)*(1-u)**.8,3,feuille,.28 if n in RIM else .55,.2)
def construire():
    y=np.linspace(3330,1080,60); CH.append((np.c_[axe(y),y,np.full(60,-400.)],np.interp(y,[1080,1700,2600,2950,3150,3330],[70,84,120,150,95,20]),True))
    for k in range(9):
        yy=np.linspace(3060,1150,90); h=helice(k/9*2*math.pi+.35,yy); h[:,0]+=(h[:,0]-axe(yy))*.16; w=nd.gaussian_filter1d(r.standard_normal((90,2)),5,axis=0)*26; h[:,0]+=w[:,0]; pr=np.array([[h[0,0]+(h[0,0]-1500)*.55,3240,h[0,2]-10],[h[0,0]+(h[0,0]-1500)*1.1,3420,h[0,2]-40]]); c=spl(np.r_[pr[::-1],h[::9]],110); u=np.linspace(0,1,110); CH.append((c,(np.interp(c[:,1],[1150,1700,2500,3000,3240,3420],[30,40,58,74,40,6]))*(1+.14*nd.gaussian_filter1d(r.standard_normal(110),4)*2),True))
    # houppier : les brins du tronc deviennent les maîtresses branches
    for yb,yd,c,ext,r0 in [(2500,1330,-1,[(1200,1130,-300),(860,860,-260),(470,700,-240),(120,470,-220)],84),(2500,1330,1,[(1800,1130,-300),(2140,860,-260),(2530,700,-240),(2880,470,-220)],84),
      (2300,1240,-1,[(1290,980,-360),(1000,560,-380),(640,300,-360),(420,150,-340)],76),(2300,1240,1,[(1710,980,-360),(2000,560,-380),(2360,300,-360),(2580,150,-340)],76),
      (2100,1180,-.5,[(1400,850,-420),(1230,420,-430),(1040,150,-400),(930,40,-380)],70),(2100,1180,.5,[(1600,850,-420),(1770,420,-430),(1960,150,-400),(2080,40,-380)],70),(2000,1130,0,[(1500,700,-450),(1470,330,-450),(1520,90,-420)],66),
      (2700,1700,-1,[(1240,1560,-300),(960,1540,-260),(740,1640,-220),(560,1600,-200)],58),(2700,1700,1,[(1760,1560,-300),(2040,1540,-260),(2260,1640,-220),(2440,1600,-200)],58)]: membre(yb,yd,c,ext,r0,3)
    # branches porteuses, avec des doigts qui agrippent chaque île
    for n,yb,yd,c,ext,r0,nb,rd,fe in [('vanaheim',2600,1560,-1,[(1230,1450,-280),(900,1430,-160),(640,1500,-20),(500,1470,60)],92,7,24,True),('alfheim',2600,1560,1,[(1770,1450,-280),(2100,1430,-160),(2370,1500,-20),(2520,1480,60)],92,7,24,True),
      ('svartalfheim',3000,2420,-1,[(1260,2400,-260),(960,2500,-140),(700,2560,-20),(520,2540,50)],98,7,24,True),('jotunheim',3000,2420,1,[(1740,2400,-260),(2040,2500,-140),(2290,2520,-20),(2470,2500,50)],98,7,24,True)]:
        q=membre(yb,yd,c,ext,r0,34,0,fe,.7); main_(n,q[-1],nb,rd,fe)
    for x in(-1,1): 
        q=membre(2300,1290,x*.55,[(1500+x*70,1160,-120),(1500+x*60,1090,40)],66,34,3); main_('asgard',q[-1],6,30,True,.97)
        q=membre(3000,2560,x*.5,[(1500+x*95,2440,-90),(1500+x*110,2360,60)],70,36,3); main_('midgard',q[-1],6,30,True,1.0)
    # racines : les mêmes brins, prolongés vers le bas
    def racine(ys,c,ext,r0,r1,dens=1.,niv=0):
        th=(math.asin(.9)*c if abs(c)==1 else c); ya=np.linspace(ys,3000,5); a=th-(100)/620; h=helice(a,ya); p=spl(np.r_[h,np.array(ext,float)],120); u=np.linspace(0,1,120); w=nd.gaussian_filter1d(r.standard_normal((120,3)),4,axis=0)*r0*.25*ss(.3,.5,u)[:,None]; w[-1]=0; p+=w; R=(r1+(r0-r1)*(1-np.clip((u-.25)/.75,0,1))**.9)*(ss(-.02,.2,u)*.5+.5); pousse(p,R,niv,False,dens,.42); return p
    for n,c,ext,nb in [('niflheim',-1,[(1230,3090,-260),(930,3200,-160),(700,3480,-20),(560,3560,60)],7),('muspellheim',1,[(1770,3090,-260),(2070,3200,-160),(2300,3480,-20),(2450,3560,60)],7)]:
        q=racine(2100,c,ext,112,40,.6); main_(n,q[-1],nb,28,False)
    for x in(-1,1): q=racine(2300,x*.75,[(1500+x*330,3150,-160),(1500+x*400,3450,10),(1500+x*190,3740,60)],92,36,.5); main_('hel',q[-1],5,27,False,.99)
    for k in range(15):
        f=(k-7)/7+r.uniform(-.05,.05); x=1500+f*1400; racine(2350+r.uniform(0,300),max(-1.2,min(1.2,f*1.3)),[(1500+f*430,3190+r.uniform(-30,60),-400),(1500+f*930,3480+r.uniform(-80,140),-380),(x,3780+r.uniform(-120,90),-360),(x+f*110+r.uniform(-60,60),4010+r.uniform(-60,60),-350)],r.uniform(46,74),3,.75)
def tuiles(S,cid,T,m):
    nx,ny=W//T+1,H//T+1; x0=((np.minimum(S[:,0],S[:,4])-np.maximum(S[:,3],S[:,7])-m)//T).clip(0,nx-1).astype(int); x1=((np.maximum(S[:,0],S[:,4])+np.maximum(S[:,3],S[:,7])+m)//T).clip(0,nx-1).astype(int); y0=((np.minimum(S[:,1],S[:,5])-np.maximum(S[:,3],S[:,7])-m)//T).clip(0,ny-1).astype(int); y1=((np.maximum(S[:,1],S[:,5])+np.maximum(S[:,3],S[:,7])+m)//T).clip(0,ny-1).astype(int)
    B=[[] for _ in range(nx*ny)]
    for i in range(len(S)):
        for y in range(y0[i],y1[i]+1):
            for x in range(x0[i],x1[i]+1): B[y*nx+x].append(i)
    st=np.r_[0,np.cumsum([len(b) for b in B])]; return nx,st,np.array([i for b in B for i in b],np.int64)
@njit(fastmath=True,cache=True)
def seg(S,i,x,y,z):
    ax,ay,az,ra,bx,by,bz,rb=S[i,0],S[i,1],S[i,2],S[i,3],S[i,4],S[i,5],S[i,6],S[i,7]; dx,dy,dz=bx-ax,by-ay,bz-az; l=dx*dx+dy*dy+dz*dz+1e-6; t=((x-ax)*dx+(y-ay)*dy+(z-az)*dz)/l; t=0. if t<0 else 1. if t>1 else t
    ex,ey,ez=x-ax-t*dx,y-ay-t*dy,z-az-t*dz; return math.sqrt(ex*ex+ey*ey+ez*ez)-(ra+(rb-ra)*t),t
@njit(fastmath=True,cache=True)
def champ(S,cid,idx,a,b,x,y,z):
    d=1e6; i=a
    while i<b:
        c=cid[idx[i]]; dc=1e6; rr=1.
        while i<b and cid[idx[i]]==c:
            q,t=seg(S,idx[i],x,y,z)
            if q<dc: dc=q; rr=S[idx[i],3]
            i+=1
        k=max(2.,min(26.,.62*rr)); h=max(k-abs(d-dc),0.)/k; d=min(d,dc)-h*h*k*.25
    return d
@njit(parallel=True,fastmath=True,cache=True)
def rendu(S,cid,arc,rm,st,idx,nx,T,P,tex,texu,texv):
    h,w=H//P,W//P; Z=np.full((h,w),-1e6,np.float32); N=np.zeros((h,w,3),np.float32); B=np.zeros((h,w),np.float32); A=np.zeros((h,w),np.float32); M=tex.shape[0]
    for j in prange(h):
        for i in range(w):
            x,y=(i+.5)*P,(j+.5)*P; k=int(y//T)*nx+int(x//T); a,b=st[k],st[k+1]
            if a==b: continue
            z=260.; ok=False
            for _ in range(70):
                d=champ(S,cid,idx,a,b,x,y,z)
                if d<.6: ok=True; break
                z-=d*.93
                if z<-760: break
            if not ok: continue
            e=1.2; g0=g1=g2=0.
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
                wt+=we; bt+=we*hb; d0+=we*am*(gu*sx+gv*tx*.36); d1+=we*am*(gu*sy+gv*ty*.36); d2+=we*am*(gu*sz+gv*tz*.36)
            if wt>0: bt/=wt;d0/=wt;d1/=wt;d2/=wt
            n0-=d0;n1-=d1;n2-=d2; l=math.sqrt(n0*n0+n1*n1+n2*n2)+1e-9; N[j,i,0]=n0/l;N[j,i,1]=n1/l;N[j,i,2]=n2/l; Z[j,i]=z; B[j,i]=bt
    return Z,N,B,A
def ecorce(M=1024):
    rg=np.random.default_rng(2); n=430; p=np.c_[rg.random(n)*M,rg.random(n)*M]; q=np.concatenate([p+[a*M,b*M] for a in(-1,0,1) for b in(-1,0,1)]); from scipy.spatial import cKDTree
    Y,X=np.mgrid[0:M,0:M].astype(float); per=lambda s,e:nd.gaussian_filter(np.random.default_rng(s).standard_normal((M,M)),e,mode='wrap'); w=per(3,20);w/=w.std(); w2=per(4,7);w2/=w2.std(); X2=X+9*w+3*w2; Y2=Y+12*per(5,16)/per(5,16).std()
    k=2.6; q[:,1]/=1; t=cKDTree(np.c_[q[:,0]*k,q[:,1]]); d,_=t.query(np.c_[(X2*k).ravel(),Y2.ravel()],k=2,workers=-1); f=(d[:,1]-d[:,0]).reshape(M,M); h=ss(0,34,f)
    fib=per(6,(9,1.1));fib/=fib.std(); fi2=per(7,(3,.8));fi2/=fi2.std(); return np.clip(h*.78+.10*fib*h+.05*fi2+.08*w2,-.2,1.25)
@njit(parallel=False,fastmath=True,cache=True)
def feuilles(C,Z,F,P):
    H_,W_=Z.shape
    for k in range(len(F)):
        x,y,z,a,t,c0,c1,c2=F[k,0]/P,F[k,1]/P,F[k,2],F[k,3],F[k,4]/P,F[k,5],F[k,6],F[k,7]; ca,sa=math.cos(a),math.sin(a); R=int(t+2)
        for j in range(max(0,int(y)-R),min(H_,int(y)+R+1)):
            for i in range(max(0,int(x)-R),min(W_,int(x)+R+1)):
                if Z[j,i]>z: continue
                u=(i-x)*ca+(j-y)*sa; v=-(i-x)*sa+(j-y)*ca; q=u/t
                if q*q>=1: continue
                l=.36*t*(1-q*q)*(1-.45*q)
                if abs(v)>l: continue
                m=1.10 if v<0 else .84
                if abs(v)<.5/P: m*=.8
                Z[j,i]=z; C[j,i,0]=c0*m; C[j,i,1]=c1*m; C[j,i,2]=c2*m
def feuillage(P):
    T=np.array([t for t in TIPS if t[1]<2750]); print(len(T),'bouts'); rg=np.random.default_rng(8)
    # densité 3D grossière pour l'ombre propre du houppier
    g=24; D=np.zeros((H//g+20,W//g+20,60),np.float32); K=17; n=len(T)*K; R=np.repeat(np.where(T[:,2]>40,20,40),K); o=rg.normal(size=(n,3)); o/=np.linalg.norm(o,axis=1)[:,None]; o*=(rg.random(n)**.45)[:,None]; p=np.repeat(T[:,:3],K,0)+o*R[:,None]*[1.15,.8,1]
    ij=np.c_[p[:,1]//g+10,p[:,0]//g+10,(p[:,2]+760)//g].astype(int); ok=(ij>=0).all(1)&(ij<D.shape).all(1); p,o,ij=p[ok],o[ok],ij[ok]; np.add.at(D,tuple(ij.T),1.); D=nd.gaussian_filter(D,.8); s=np.zeros(len(p)); q=ij+.5
    for k in range(1,9): s+=nd.map_coordinates(D,(q+np.array([-.52,-.50,.69])*k*1.1).T,order=1,mode='constant')
    med=np.median(s)+1e-3; so=np.exp(-s/med*.85); gr=np.stack(np.gradient(nd.gaussian_filter(D,1.6)),0); gn=np.stack([nd.map_coordinates(gr[k],q.T,order=1) for k in range(3)],1); gn=-gn/(np.linalg.norm(gn,axis=1)[:,None]+1e-6); nn=gn*.75+o[:,[1,0,2]]*.45; nn/=np.linalg.norm(nn,axis=1)[:,None]
    lam=np.clip(nn@np.array([-.52,-.50,.69])*.65+.35,0,1); ciel=np.clip(-nn[:,0]*.5+.5,0,1); li=lam*(.12+1.05*so); te=rg.random(len(p)); grp=np.repeat(rg.random(len(T)),K)[ok]
    base=np.array(hx('3f6230'))*(1-grp[:,None])+np.array(hx('667a34'))*grp[:,None]; base=np.where((grp>.93)[:,None],np.array(hx('94802f')),base); dor=np.array([1.28,1.10,.72])
    c=base*(np.array([.30,.42,.52])*(.35+.65*ciel*np.exp(-s/med*.35))[:,None]+dor*1.55*li[:,None])*(.85+.3*te)[:,None]; c+=np.array([.20,.21,.03])*(np.clip(so-.55,0,1)*lam*te)[:,None]
    fo=ss(-150,-520,p[:,2])[:,None]*.42; c=c*(1-fo)+np.array([.09,.17,.18])*fo
    return np.c_[p,rg.uniform(0,2*np.pi,len(p)),rg.uniform(7,13,len(p)),c]
def peindre(Z,N,B,A,P):
    m=Z>-1e5; h,w=Z.shape; Y,X=np.mgrid[0:h,0:w].astype(np.float32)*P; sh=np.floor(A/10)/100; ao=A-1000*sh; ao=np.clip(ao,0,1); nx,ny,nz=N[...,0],N[...,1],N[...,2]; L=np.clip(-.52*nx-.50*ny+.69*nz,0,1)*(.12+.88*sh); b=np.clip(B,0,1.1)
    va=bruit(h//4+1,w//4+1,300//(4*P),4,9).repeat(4,0).repeat(4,1)[:h,:w]
    col=(np.array(hx('2c1f17'))*(1-b[...,None])+np.array(hx('8a6d50'))*b[...,None]); col*=(1+.22*va)[...,None]; mo=ss(.05,.75,-ny*.9+.45*va+.25*b-.05)*ss(3050,2300,Y); col=col*(1-.7*mo[...,None])+np.array(hx('566b2c'))*(.55+.6*b[...,None])*.7*mo[...,None]
    c=col*(np.array([.34,.42,.55])*(ao**1.2*(.62-.38*ny))[...,None]+np.array([1.55,1.28,.92])*(L*(.45+.55*ao))[...,None]*1.25); hv=np.array([-.25,-.25,1.65]); hv/=np.linalg.norm(hv); c+=(np.clip(nx*hv[0]+ny*hv[1]+nz*hv[2],0,1)**26*b*sh*.05)[...,None]
    g=ss(2300,3700,Y)*ss(1500,400,X); c=c*(1-.35*g[...,None])+np.array([.42,.66,.90])*(g*(np.clip(-nx*.6-ny*.5,0,1)*.45+.05)*ao)[...,None]
    f=ss(2300,3600,Y)*ss(1600,2700,X); c=c*(1-.25*f[...,None])+np.array([1.1,.34,.07])*(f*(np.clip(nx*.55+ny*.55+.1,0,1)*.75)*ao)[...,None]
    fo=(ss(-250,-600,Z)*.34+ss(3300,4050,Y)*.38)[...,None]; tf=np.stack([.05+.10*ss(1500,2900,X)*ss(2500,3600,Y),.12-.03*ss(1500,2900,X),.17-.1*ss(1500,2900,X)*ss(2500,3600,Y)],-1); return np.where(m[...,None],c*(1-fo)+tf*fo,0).astype(np.float32)
def tout(P):
    t0=time.time(); construire(); S=[];cid=[];arc=[]; rm=[]
    ordre=sorted(range(len(CH)),key=lambda i:-CH[i][1].max())
    for k,i in enumerate(ordre):
        c,R,_=CH[i]; l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; S.append(np.c_[c[:-1],R[:-1],c[1:],R[1:]]); cid+= [k]*(len(c)-1); rm.append(R.max()); arc.append(l[:-1])
    S=np.concatenate(S); cid=np.array(cid); arc=np.concatenate(arc); nx,st,idx=tuiles(S,cid,24,30); print(len(CH),'brins',len(S),'segments, max/tuile',np.diff(st).max(),round(time.time()-t0,1),'s',flush=True)
    tex=ecorce(); am=5.5; tu=(np.roll(tex,-1,1)-np.roll(tex,1,1))*.5*am; tv=(np.roll(tex,-1,0)-np.roll(tex,1,0))*.5*am
    Z,N,B,A=rendu(S,cid,arc,np.array(rm),st,idx,nx,24,P,tex,tu,tv); print('volume',round(time.time()-t0,1),flush=True); C=peindre(Z,N,B,A,P); F=feuillage(P); print(len(F),'feuilles'); 
    # ombre des feuilles sur le bois
    d=np.zeros(Z.shape,np.float32); q=F[(F[:,2]>-400)]; j=((q[:,1]+30)/P).astype(int); i=((q[:,0]+28)/P).astype(int); ok=(i>=0)&(j>=0)&(i<Z.shape[1])&(j<Z.shape[0]); np.add.at(d,(j[ok],i[ok]),1.); d=nd.gaussian_filter(d,9/P)*(P and 60/P**2*P**2/ (P*P)) ; C*=(1-.5*np.clip(d,0,1))[...,None]
    feuilles(C,Z,F,P); print('fini',round(time.time()-t0,1)); return C,Z
if __name__=='__main__':
    C,Z=tout(PAS); al=(Z>-1e5).astype(np.float32); np.savez('arbre2.npz',C=C.astype(np.float16),Z=Z) if PAS<=2 else 0
    im=np.clip(C/(1+C*.35)*1.25,0,1)**.8*al[...,None]+(1-al[...,None])*np.array([.06,.09,.13]); Image.fromarray((im*255).astype(np.uint8)).save('arbre2.jpg',quality=90)
