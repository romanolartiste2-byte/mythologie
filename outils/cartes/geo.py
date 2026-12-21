# Carte peinte à partir du vrai relief (Terrain Tiles) : ombrage, teintes d'altitude, mer gravée, papier.
import numpy as np, sys
from scipy import ndimage as nd
from PIL import Image
from relief import merc
rng=np.random.default_rng(7)
def bruit(h,w,ech,oct=5,seed=0):
    r=np.random.default_rng(seed); o=np.zeros((h,w),np.float32); a=1;t=0
    for k in range(oct):
        e=max(1.5,ech/2**k); g=r.standard_normal((int(h/e)+4,int(w/e)+4)).astype(np.float32)
        Y,X=np.meshgrid(np.arange(h)/e+1,np.arange(w)/e+1,indexing='ij'); o+=a*nd.map_coordinates(g,[Y,X],order=1 if e<3 else 3,mode='reflect'); t+=a*a; a*=.55
    return o/np.sqrt(t)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def ramp(x,pts):
    xs=[p[0] for p in pts]; return np.stack([np.interp(x,xs,[p[1][c] for p in pts]) for c in range(3)],-1).astype(np.float32)
hx=lambda s:tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
def peindre(e,kmpx,st,seed=1,lat=None):
    H,W=e.shape; terre=e>.5
    lab,n=nd.label(terre); t=nd.sum(terre,lab,range(n+1)); terre=(t>12)[lab]&terre
    trou,n=nd.label(~terre); t=nd.sum(~terre,trou,range(n+1)); terre|=(t<300)[trou]&~terre
    el=np.where(terre,np.maximum(e,1),0)
    # ombrage à deux échelles
    omb=np.zeros((H,W),np.float32)
    for sig,p,z in((.7,.5,st['exag']),(2.5,.35,st['exag']*1.9),(8,.25,st['exag']*3.4)):
        g=nd.gaussian_filter(el,sig); gy,gx=np.gradient(g); k=z/(kmpx*1000); nx,ny=-gx*k,-gy*k; nz=1/np.sqrt(nx*nx+ny*ny+1)
        L=np.array([-.55,-.6,.58]);L/=np.linalg.norm(L); omb+=p*(nx*L[0]+ny*L[1]+L[2])*nz
    omb=omb/.58
    n1=bruit(H,W,220,6,seed); n2=bruit(H,W,18,3,seed+1); n3=bruit(H,W,3,2,seed+2)
    alt=el*(1+.12*n1)+n2*25
    if lat is not None: alt=alt+st.get('neige_lat',0)*lat
    base=ramp(alt,[(a,hx(c)) for a,c in st['alt']])
    pente=np.hypot(*np.gradient(nd.gaussian_filter(el,1.5)))/(kmpx*1000)
    foret=ss(st['for'][0],st['for'][1],n1+.35*n2+st['for'][2]*pente*8)*ss(st['for'][4],st['for'][3],alt)
    # petits arbres : pointillé en relief
    gr=np.zeros((H,W),np.float32); m=int(H*W/st.get('arb',34)); ys,xs=rng.integers(2,H-3,m),rng.integers(2,W-3,m); ok=rng.random(m)<foret[ys,xs]*.95; ys,xs=ys[ok],xs[ok]
    for dy,dx,v in((0,0,1),(-1,0,.75),(0,-1,.9),(0,1,-.5),(1,0,-.75),(1,1,-1),(1,-1,-.2)): gr[ys+dy,xs+dx]=v
    base=base*(1-foret[...,None]*.42)+np.array(hx(st['vert']))*foret[...,None]*.42
    c=base*(np.clip(omb,.25,1.55)[...,None]**1.15)
    c=c*(1+.16*gr[...,None])
    c*=(1+.035*n1+.03*n3)[...,None]
    # lumière chaude, ombre froide
    s=np.clip(1-omb,0,1)[...,None]; c=c*(1-s*np.array(st['ombre']))
    # mer
    d=nd.distance_transform_edt(~terre); prof=nd.gaussian_filter(np.where(terre,0,-e),2.5)
    mer=ramp(prof+n1*60,[(a,hx(c_)) for a,c_ in st['mer']])
    gy,gx=np.gradient(nd.gaussian_filter(prof,3)); mer*=(1+np.clip((gx+gy)*-.0012/kmpx*.8,-.12,.12))[...,None]
    mer*=(1+.05*n1+.02*n3)[...,None]
    for k,r in enumerate(st['lignes']):  # lignes d'eau, comme sur les cartes gravées
        rr=r+1.2*n2*(k+1)/3; li=np.exp(-((d-rr)/(.8))**2)*(.42*(1-k/len(st['lignes']))); mer=mer*(1-li[...,None])+np.array(hx(st['trait']))*li[...,None]
    Y,X=np.mgrid[0:H,0:W].astype(np.float32); on=np.sin(Y/3.1+2.2*np.sin(X/23+n1*2)+n2*.9); mer*=(1+.02*on*np.clip(d/60,0,1))[...,None]
    m=nd.gaussian_filter(terre.astype(np.float32),.8)[...,None]
    im=mer*(1-m)+c*m
    halo=np.exp(-d/6)*(~terre); im+=halo[...,None]*.10
    bord=np.clip(1-np.abs(nd.gaussian_filter(terre.astype(np.float32),1.1)-.5)*3.2,0,1)[...,None]*.8; im=im*(1-bord)+np.array(hx(st['trait']))*bord
    # papier
    pap=1+.03*bruit(H,W,500,4,seed+5)+.018*n3; im*=pap[...,None]
    im=im*np.array(st.get('teinte',(1,1,1)))
    return np.clip(im,0,1),terre
GREC=dict(exag=5,alt=[(0,'c9b67e'),(150,'d3bd84'),(500,'cfa968'),(1000,'b98a52'),(1700,'9a7350'),(2400,'b9aa98'),(3000,'efe8da')],**{'for':(-.35,1.1,1.2,900,1900)},vert='5c6b35',ombre=(.30,.36,.22),
 mer=[(0,'8fb9ae'),(60,'6fa5a3'),(400,'4d8a92'),(1500,'36707f'),(4000,'275566')],lignes=(5,10,16,24,34),trait='3a2a1c')
NORD=dict(exag=6.5,alt=[(0,'9c9a72'),(120,'8f9168'),(350,'858260'),(700,'857b66'),(1000,'a5a29b'),(1300,'dfe2e2'),(2200,'f7f9fa')],**{'for':(-.6,.7,1.0,450,800)},vert='3c4c33',ombre=(.38,.30,.16),neige_lat=1,
 mer=[(0,'a9bcbc'),(60,'93abb0'),(300,'7894a0'),(1500,'5c7b8c'),(4000,'48667a')],lignes=(5,10,16,24,34),trait='2b2a2c')
def ech(M,x0,y0,lon,lat,z,r):
    X,Y=merc(lon,lat,z); 
    if r>1: M=nd.gaussian_filter(M,r*.42)
    return nd.map_coordinates(M,[Y-y0,X-x0],order=1,mode='nearest')
def imercy(y): return np.degrees(2*np.arctan(np.exp(y))-np.pi/2)
def mercy(l): return np.log(np.tan(np.pi/4+np.radians(l)/2))
def carte_merc(npz,lo0,lo1,la0,la1,W,st,seed):
    a=np.load(npz); k=W/np.radians(lo1-lo0); H=int(k*(mercy(la1)-mercy(la0)))
    lon=np.linspace(lo0,lo1,W,endpoint=False)[None].repeat(H,0); lat=imercy(mercy(la1)-np.arange(H)/k)[:,None].repeat(W,1)
    r=256*2**int(a['z'])*(lo1-lo0)/360/W
    e=ech(a['M'],a['x'],a['y'],lon,lat,int(a['z']),r); km=111.3*(lo1-lo0)/W*np.cos(np.radians((la0+la1)/2))
    print(npz,W,H,'km/px',km); return peindre(e,km,st,seed)
def laea(lon,lat,l0=6,p0=61):  # projection azimutale équivalente, centrée sur la Scandinavie
    a,b,l,p=map(np.radians,(lon,lat,l0,p0)); k=np.sqrt(2/(1+np.sin(p)*np.sin(b)+np.cos(p)*np.cos(b)*np.cos(a-l))); return k*np.cos(b)*np.sin(a-l),k*(np.cos(p)*np.sin(b)-np.sin(p)*np.cos(b)*np.cos(a-l))
def ilaea(x,y,l0=6,p0=61):
    r=np.hypot(x,y)+1e-9; c=2*np.arcsin(np.clip(r/2,0,1)); p=np.radians(p0)
    return l0+np.degrees(np.arctan2(x*np.sin(c),r*np.cos(p)*np.cos(c)-y*np.sin(p)*np.sin(c))),np.degrees(np.arcsin(np.cos(c)*np.sin(p)+y*np.sin(c)*np.cos(p)/r))
R=6371
def carte_nord(W,x0,x1,y0,y1,seed):
    a=np.load('nord.npz'); km=(x1-x0)/W; H=int((y1-y0)/km); X,Y=np.meshgrid((x0+np.arange(W)*km)/R,(y1-np.arange(H)*km)/R); lon,lat=ilaea(X,Y)
    e=ech(a['M'],a['x'],a['y'],lon,lat,int(a['z']),km/.57); print('nord',W,H,km,lon.min(),lon.max(),lat.min(),lat.max()); return peindre(e,km,NORD,seed,(lat-60)*45)
if __name__=='__main__':
    q=sys.argv[1]; f=float(sys.argv[2]) if len(sys.argv)>2 else 1
    im=dict(med=lambda:carte_merc('med.npz',7.6,44.6,31.4,47.2,int(3840*f),GREC,1),grece=lambda:carte_merc('grece.npz',19.3,29.3,34.6,41.6,int(3200*f),dict(GREC,exag=3.6),2),nord=lambda:carte_nord(int(3600*f),-1750,1350,-1360,1090,3))[q]()[0]
    Image.fromarray((im*255).astype(np.uint8)).save(f'{q}.png')
