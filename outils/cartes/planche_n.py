import numpy as np, json, pickle, math
from scipy import ndimage as nd
from PIL import Image
from geo import bruit, ss, hx
W,H=3000,4000
POS=dict(asgard=(1500,760),vanaheim=(480,1190),alfheim=(2525,1190),midgard=(1500,2010),jotunheim=(2480,2150),svartalfheim=(500,2230),niflheim=(530,3190),muspellheim=(2470,3190),hel=(1500,3440))
def film(x): x=np.clip(x,0,None); g=x.mean(-1,keepdims=True); x=g+(x-g)*.88; return x*(1+x/2.6)/(1+x*.78)
Y,X=np.mgrid[0:H,0:W].astype(np.float32); b=lambda s,e=700,o=5:bruit(H//4,W//4,e//4,o,s).repeat(4,0).repeat(4,1)
def flou(a,s): return nd.gaussian_filter(a,s)
t=Y/H; bg=np.stack([np.interp(t,[0,.2,.45,.7,1],v) for v in([.045,.07,.07,.045,.02],[.085,.13,.12,.07,.035],[.17,.21,.17,.11,.055])],-1)
n1,n2=flou(b(1),3),flou(b(2,1300),3); bg*=(1+.35*n1)[...,None]
au=np.exp(-((Y-(560+190*np.sin(X/430+1)+90*n2))/230)**2)*(.55+.45*np.sin(X/37+6*n1+3*n2))*ss(1500,300,Y); bg+=np.clip(au,0,1)[...,None]*np.array([.10,.62,.44]); bg+=np.clip(np.roll(au,-170,0),0,1)[...,None]*np.array([.28,.17,.50])*.8
halo=np.exp(-((X-1500)**2/1.1e6+(Y-1250)**2/2.2e6)); bg+=halo[...,None]*np.array([.17,.17,.12])
fr=ss(1750,3700,Y)*ss(1500,-100,X); ch=ss(1800,3600,Y)*ss(1500,3100,X); bg+=fr[...,None]*np.array([.10,.24,.36])*(.7+.35*n1)[...,None]+ch[...,None]*np.array([.55,.13,.03])*(.65+.45*n1)[...,None]
r=np.random.default_rng(4)
for k in range(2600):
    x,y=r.integers(3,W-4),int(r.beta(1,1.7)*H*.8)+3; v=r.random()**4; bg[y:y+1+(v>.45),x:x+1+(v>.45)]+=.25+v
    if v>.8: bg[y-3:y+5,x]+=.25; bg[y,x-3:x+5]+=.25
q=np.load('arbre2.npz'); a=q['C'].astype(np.float32); Zt=q['Z']; al=flou((Zt>-1e5).astype(np.float32),.6)[...,None]; dev=flou((Zt>100).astype(np.float32),.6)[...,None]; odev=flou(np.roll(dev[...,0],(16,14),(0,1)),7)[...,None]; om=flou(al[...,0],26)[...,None]; im=bg*(1-.35*om); br=flou(np.clip(n2*.5+.3,0,1),2)
A=a[...,:3]*.95; im=im*(1-al)+np.nan_to_num(A)*al
# arc-en-ciel Bifrost derrière Midgard et devant l'arbre
lieux={}
def poser(n):
    global im
    I=np.load(f'ile_{n}.npy'); h,w=I.shape[:2]; cx,cy=POS[n]; x0,y0=cx-w//2,cy-h//2; X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h); I=I[Y0-y0:Y1-y0,X0-x0:X1-x0].astype(np.float32); al=I[...,3:]
    s=(slice(Y0,Y1),slice(X0,X1)); g=np.zeros((H//4,W//4),np.float32); q=al[::4,::4,0]; yy,xx=Y0//4,X0//4; g[yy:yy+q.shape[0],xx:xx+q.shape[1]]=q[:g.shape[0]-yy,:g.shape[1]-xx]; o=flou(np.roll(g,14,0),13).repeat(4,0).repeat(4,1)[...,None]; im*=(1-.5*o*(1-dev)); al=al*(1-dev[s]); im[s]=im[s]*(1-al)+I[...,:3]*(1-.5*odev[s])*al
    for k,(x,y) in pickle.load(open(f'ile_{n}.pkl','rb')).items(): lieux[k]=[round(x0+x),round(y0+y)]
    lieux['monde:'+n]=[cx,int(y0+h*.42)]
for n in('vanaheim','alfheim','asgard','svartalfheim','jotunheim'): poser(n)
hb=lieux['himinbjorg']; p0=np.array([1120,1800.]);p3=np.array([hb[0]+6,hb[1]+26.]); p1=p0+[-260,-420];p2=p3+[-420,190]
ar=np.zeros((H,W,4),np.float32); coul=[hx(c) for c in('ff5a4a','ff9a3c','ffd94a','6fdc6a','4ab8f0','7a6cf0')]
u=np.linspace(0,1,2600); B=((1-u)**3)[:,None]*p0+(3*(1-u)**2*u)[:,None]*p1+(3*(1-u)*u*u)[:,None]*p2+(u**3)[:,None]*p3; T=np.gradient(B,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]
for k in range(len(u)):
    L=74-44*u[k]
    for q in np.arange(0,1,.5/L):
        x,y=B[k]+np.array([-T[k,1],T[k,0]])*(q-.5)*L; i,j=int(y),int(x); f=q*5.999; c=np.array(coul[int(f)])*(1-(f%1)*.0); ar[i,j,:3]=c; ar[i,j,3]=.62*min(1,min(q,1-q)*9)*(.75+.25*math.sin(k/23))
ar[...,:3]*=ar[...,3:]; ar=nd.gaussian_filter(ar,(1.3,1.3,0)); ar*=(1-dev); im=im*(1-ar[...,3:]*.72)+ar[...,:3]*1.05; im+=nd.gaussian_filter(ar[::4,::4,:3],(9,9,0)).repeat(4,0).repeat(4,1)*.5
for n in('midgard','niflheim','muspellheim','hel'): poser(n)
# brumes devant les racines
br=np.clip(flou(b(9,520,6),3)*.6+.15,0,1)*ss(2700,3250,Y)*(1-.0); im=im*(1-.33*br[...,None])+br[...,None]*(np.array([.12,.20,.27])*ss(2100,300,X)[...,None]+np.array([.34,.11,.05])*ss(1700,2900,X)[...,None])*.6
b2=np.clip(flou(b(10,600,6),3)*.55,0,1)*np.exp(-((Y-1530)/150)**2); im=im*(1-.4*b2[...,None])+b2[...,None]*.4*np.array([.40,.47,.52])
lu=np.clip(im-1.0,0,2)[::4,::4]; im+=(nd.gaussian_filter(lu,(7,7,0))*1.1+nd.gaussian_filter(lu,(22,22,0))*.9).repeat(4,0).repeat(4,1)
im=film(im*1.24); vg=1-.5*np.clip(np.hypot((X-W/2)/W*1.25,(Y-H/2)/H*1.2)-.42,0,1); im*=vg[...,None]; im*=(1+.018*np.random.default_rng(1).standard_normal((H,W)))[...,None]
Image.fromarray((np.clip(im,0,1)**.94*255).astype(np.uint8)).save('yggdrasil.png'); lieux['chemin_bifrost']=[[round(float(x)),round(float(y))] for x,y in B[::325]]; json.dump(dict(W=W,H=H,lieux=lieux),open('yggdrasil.json','w')); print(lieux)
Image.open('yggdrasil.png').resize((1500,2000),Image.LANCZOS).save('ygg_v.jpg',quality=88)
