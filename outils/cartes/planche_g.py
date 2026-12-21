import numpy as np, json, pickle, math
from scipy import ndimage as nd
from PIL import Image
from geo import bruit, ss, hx
W,H=3000,4800
POS=dict(olympus=(1500,700),terre=(1500,1830),enfers=(1500,3330),tartare=(1500,4650))
def film(x): x=np.clip(x,0,None); g=x.mean(-1,keepdims=True); x=g+(x-g)*.9; return x*(1+x/2.6)/(1+x*.78)
Y,X=np.mgrid[0:H,0:W].astype(np.float32); b=lambda s,e=700,o=5:bruit(H//4,W//4,e//4,o,s).repeat(4,0).repeat(4,1); G=nd.gaussian_filter
t=Y; bg=np.stack([np.interp(t,[0,700,1300,1900,2250,2500,3300,4800],v) for v in([.16,.42,.80,.62,.20,.09,.055,.03],[.27,.50,.66,.46,.14,.07,.05,.015],[.46,.62,.52,.38,.13,.10,.075,.02])],-1)
n1,n2,n3=G(b(1),3),G(b(2,1300),3),G(b(3,260,5),2)
grand=lambda q,h,w:np.asarray(Image.fromarray(q.astype(np.float32)).resize((w,h),Image.BICUBIC))
def couche(n,x0,y0,w,h): q=np.load(f'f_{n}.npy').astype(np.float32); q=G(q,(.6,.6,0)); e=max(4,140*q.shape[0]//h); q[...,3]*=1; R1=np.minimum(1,np.minimum(np.arange(q.shape[1]),np.arange(q.shape[1])[::-1])/e)[None,:,None]; R2=np.minimum(1,np.arange(q.shape[0])[::-1]/e)[:,None,None]; q=q*(R1 if w<W else 1)*R2; return np.stack([grand(q[...,k],h,w) for k in(0,1,3)],-1),(slice(y0,y0+h),slice(x0,x0+w))
t=Y; bg=np.stack([np.interp(t,[0,500,1000,1450,1900,2300],v) for v in([.015,.05,.26,.86,1.0,.80],[.085,.24,.47,.62,.62,.46],[.30,.56,.70,.56,.50,.46])],-1)
n1=G(b(1),3); sx,sy=2560,1150; R=np.hypot(X-sx,Y-sy); an=np.arctan2(Y-sy,X-sx)
bg+=(np.exp(-(R/620)**1.0))[...,None]*np.array([1.25,.72,.26]); bg+=(np.exp(-(R/1300)**1.8))[...,None]*np.array([.30,.12,.02]); bg+=(ss(104,97,R))[...,None]*np.array([1.7,1.4,.8])
bg+=((.5+.5*np.sin(an*26+.9*np.sin(an*9)))**4*np.exp(-R/800)*.24)[...,None]*np.array([1,.8,.45])
ci=np.clip(G(b(61,900,6)*1.0,2)+.25*np.sin(X/260+Y/60+3*n1)-.18,0,1)*ss(1300,200,Y)*.13; bg=bg*(1-ci[...,None])+ci[...,None]*np.array([.95,.78,.72])
r=np.random.default_rng(4)
for k in range(1500):
    x,y=r.integers(3,W-4),int(r.random()**1.8*900)+3; v=r.random()**5; bg[y:y+1+(v>.3),x:x+1+(v>.3)]+=(.12+v*1.1)*(1-y/1000)
    if v>.75: bg[y-5:y+7,x]+=.22; bg[y,x-5:x+7]+=.22
# croissant de Séléné, face au soleil levant
mx,my=430,470; q=np.hypot(X-mx,Y-my); lune=ss(77,74,q)*ss(70,78,np.hypot(X-mx+32,Y-my+16)); bg+=(np.exp(-(q/170)**1.2)*.16)[...,None]*np.array([.8,.9,1.1]); bg+=(ss(77,74,q)*.05)[...,None]; bg=bg*(1-lune[...,None])+lune[...,None]*(np.array([1.15,1.12,1.02])*(1+.12*n1[...,None]))
def mettre(I,s,sol,amb,op=1.):
    global im
    al=I[...,2:]*op; im[s]=im[s]*(1-al)+(I[...,:1]*np.array(sol)+I[...,1:2]*np.array(amb))*op
im=bg; lieux={}
def ombre(al,x0,y0,f=.45):
    global im
    g=np.zeros((H//4+2,W//4+2),np.float32); q=al[::4,::4]; g[y0//4:y0//4+q.shape[0],x0//4:x0//4+q.shape[1]]=q[:g.shape[0]-y0//4,:g.shape[1]-x0//4]; im*=(1-f*G(np.roll(g,16,0),15)[:H//4,:W//4].repeat(4,0).repeat(4,1)[...,None])
def poser(n):
    I=np.load(f'ile_{n}.npy'); h,w=I.shape[:2]; cx,cy=POS[n]; x0,y0=cx-w//2,cy-h//2; X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h); I=I[Y0-y0:Y1-y0,X0-x0:X1-x0]; al=I[...,3:]; ombre(al[...,0],X0,Y0); s=(slice(Y0,Y1),slice(X0,X1)); im[s]=im[s]*(1-al)+I[...,:3]*al
    for k,(x,y) in pickle.load(open(f'ile_{n}.pkl','rb')).items(): lieux[k]=[round(x0+x),round(y0+y)]
def nuages(cy,ep,seed,dens,coul,larg=1700,cx=1500,op=.96):
    global im
    hh,ww=H//2,W//2; n=1-np.abs(bruit(hh,ww,230,5,seed)); n=.55*n+.45*bruit(hh,ww,300,4,seed+50); n=G(n,1.6)
    y,x=np.mgrid[0:hh,0:ww].astype(np.float32); y*=2;x*=2; v=n*.62+dens-((y-cy)/ep)**2*np.where(y>cy,1.8,1)-((x-cx)/larg)**4; al=ss(-.02,.55,v); q=G(v,5); lum=np.clip(.92+7*(np.roll(q,9,0)-q)*-1*-1+4*(np.roll(q,9,1)-q)-.18*(y-cy)/ep,.55,1.22)
    al,lum=[np.asarray(Image.fromarray(z.astype(np.float32)).resize((W,H),Image.BICUBIC)) for z in(al,lum)]; al=np.clip(al*op,0,1)[...,None]
    ombf=np.array([.62,.60,.74]); k=np.clip((lum-.55)/.67,0,1)[...,None]; im=im*(1-al)+(ombf*(1-k)+np.array(coul)*k)*al
C,s=couche('ciel',0,0,W,2500); f=ss(2470,2300,Y[s]); pr=np.exp(-((X[s]-sx)**2+(Y[s]-sy)**2)/900**2)[...,None]
C[...,:]*=f[...,None]; dc=ss(900,2300,Y[s])[...,None]; mettre(C,s,(1.42,.98,.60),(.33,.36,.52)); im[s]+=pr*C[...,2:]*np.array([.42,.22,.06])*(1-C[...,:1])
poser('olympus'); C,s=couche('devant',300,640,2400,720); mettre(C,s,(1.45,1.08,.74),(.36,.39,.54))
poser('terre')
I=np.load('ile_terre.npy',mmap_mode='r'); h,w=I.shape[:2]; a0=np.pad((np.array(I[::4,::4,3])>.5),40); dd=nd.distance_transform_edt(a0)-nd.distance_transform_edt(~a0); y0,x0=POS['terre'][1]-h//2-160,POS['terre'][0]-w//2-160; ec=grand(np.exp(-((dd-1)/7.)**2).astype(np.float32),a0.shape[0]*4,a0.shape[1]*4); s=(slice(y0,y0+ec.shape[0]),slice(x0,x0+ec.shape[1])); ec=(np.clip(G(ec,3)*(.62+.55*b(77,120,5)[s]),0,1)*.8)[...,None]; im[s]=im[s]*(1-ec)+ec*np.array([.97,.86,.84])
C,s=couche('terre',400,1640,2200,820); mettre(C,s,(1.35,.92,.60),(.36,.36,.48))
q=np.load('f_roche.npz'); z=grand(q['z'],H,W); m=grand(q['m'],H,W); c=np.stack([grand(q['c'][...,k],H,W) for k in range(3)],-1); bord=2310+190*(np.abs(X-1500)/1500)**1.7; m=np.maximum(m,ss(bord-20,bord+60,Y))[...,None]; pres=(m[...,0]*ss(-455,-395,z))[...,None]
im=im*(1-m)+c*m
def fondu(n,bas,f=70,g=1.):  # une île dont le bord arrière se perd dans la brume, et dont les parois proches cachent les côtés
    global im
    I=np.load(f'ile_{n}.npy').astype(np.float32); h,w=I.shape[:2]; cx,cy=POS[n]; x0,y0=cx-w//2,cy-h//2; X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h); I=I[Y0-y0:Y1-y0,X0-x0:X1-x0]; s=(slice(Y0,Y1),slice(X0,X1)); al=I[...,3:]
    d=nd.distance_transform_edt(np.pad(al[::4,::4,0]>.5,1))[1:-1,1:-1]*4; d=grand(d,al.shape[0],al.shape[1]); yy=Y[s]; hz=ss(cy+80,cy-h*.12,yy); al=al*(1-hz+hz*ss(0,f,d))[...,None]*(1-pres[s])
    k=np.interp(yy,[bas-260,bas+260],[0,1])[...,None]; col=I[...,:3]*g; v=(hz*np.exp(-d/150)*.55+.0)[...,None]; col=col*(1-v)+np.array([.14,.12,.21])*v; col=col*(1-.8*k*(col.mean(-1,keepdims=True)<.35))+np.array([.10,.035,.035])*.5*k
    ombre(al[...,0],X0,Y0,.35); im[s]=im[s]*(1-al)+col*al
    for kk,(x,y) in pickle.load(open(f'ile_{n}.pkl','rb')).items(): lieux[kk]=[round(x0+x),round(y0+y)]
go=np.exp(-(((X-1500)/760)**2+((Y-4380)/420)**2)); im+=go[...,None]*np.array([.30,.065,.02])*(1+.7*n1)[...,None]
C,s=couche('anneaux',300,3560,2400,560); A2=(slice(3560+230,3560+790),s[1]); C=C*(1-pres[A2]); mettre(C,A2,(.62,.20,.10),(.095,.075,.15),.93)
fondu('tartare',5100,60); 
fondu('enfers',4000,90)
# Phlégéthon : la rivière de feu tombe de la falaise jusqu'au Tartare (Platon, Phédon 113)
ph=lieux['phlegethon']; 
lf=np.load('ile_enfers.npy',mmap_mode='r'); 
for x0,l in((1130,60),(1420,95),(1790,70),(2020,40)): ra=np.exp(-((X-x0-(Y-2350)*.16*(1 if x0>1500 else -1))/(l+(Y-2350)*.12))**2)*ss(2330,2430,Y)*ss(3300,2500,Y); im+=ra[...,None]*np.array([.20,.18,.24])*.6
br=np.clip(G(b(9,520,6),3)*.6+.25,0,1)*(np.exp(-((Y-2470)/110)**2)*.8+np.exp(-((Y-3960)/170)**2)); im=im*(1-.5*br[...,None])+br[...,None]*(np.array([.20,.17,.28])*ss(3500,2600,Y)[...,None]+np.array([.13,.08,.12])*ss(2600,3500,Y)[...,None])*.55
lu=np.clip(im-1.05,0,2)[::4,::4]; im+=(G(lu,(7,7,0))*1.0+G(lu,(22,22,0))*.8).repeat(4,0).repeat(4,1)
im=film(im*1.10); vg=1-.42*np.clip(np.hypot((X-W/2)/W*1.25,(Y-H/2)/H*1.1)-.45,0,1); im*=vg[...,None]; im*=(1+.018*np.random.default_rng(1).standard_normal((H,W)))[...,None]
Image.fromarray((np.clip(im,0,1)**.94*255).astype(np.uint8)).save('olympe.png'); json.dump(dict(W=W,H=H,lieux=lieux),open('olympe.json','w')); print(lieux)
Image.open('olympe.png').resize((1200,1920),Image.LANCZOS).save('oly_v.jpg',quality=88)
