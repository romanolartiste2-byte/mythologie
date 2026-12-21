# Synthèse des musiques, ambiances et effets (aucun échantillon extérieur).
import numpy as np, math, re
from numba import njit
from scipy import signal as sg
SR=44100; rng=np.random.default_rng(5)
NOM=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def hz(n):
    if isinstance(n,(int,float)): return float(n)
    m=re.match(r'([A-G])([#b]?)(-?\d)',n); return 440*2**((NOM[m[1]]+(m[2]=='#')-(m[2]=='b')+12*(int(m[3])+1)-69)/12)
def env(n,a,d,s,r):
    a,d,r=[max(1,int(x*SR)) for x in(a,d,r)]; e=np.full(n,s); k=min(a,n); e[:k]=np.linspace(0,1,a)[:k]; j=min(n,a+d); e[k:j]=(1+(s-1)*np.linspace(0,1,d))[:j-k]; r=min(r,n); e[n-r:]*=np.linspace(1,0,r)**1.5; return e
def filt(x,f,t='low',o=2): return sg.sosfilt(sg.butter(o,np.clip(np.array(f)/(SR/2),1e-4,.99),t,output='sos'),x)
def reso(x,f,q): b,a=sg.iirpeak(f/(SR/2),q); return sg.lfilter(b,a,x)
@njit(cache=True)
def ks(exc,n,per,am,br):
    L=int(per)+3; buf=np.zeros(L); out=np.zeros(n); p=0; prev=0.; f=per-int(per)
    for i in range(n):
        a=buf[(p-int(per))%L]; b=buf[(p-int(per)-1)%L]; y=a*(1-f)+b*f; z=br*y+(1-br)*prev; prev=y; v=z*am+(exc[i] if i<len(exc) else 0.); buf[p%L]=v; p+=1; out[i]=v
    return out
def lyre(f,d=2.5,v=1.,br=.62,doux=.5):
    f=hz(f); n=int((d+.4)*SR); per=SR/f-(1-br); e=rng.standard_normal(int(per)); e=filt(np.r_[e,np.zeros(8)],min(1800+5200*v*(1-doux*.6),15000)); k=max(1,int(per*.17)); e=e-np.r_[np.zeros(k),e[:-k]]
    y=ks(e*.5,n,per,.9965**(110/f*.6+.4),br); y=y+.35*reso(y,190,3)+.25*reso(y,420,4); y*=np.exp(-np.arange(n)/SR/(d*.8)); y[-2000:]*=np.linspace(1,0,2000); return y*v*.9
def archet(f,d,v=1.,vib=.006,rug=.05,som=2600):  # tagelharpa : corde frottée en crin
    f=hz(f); n=int((d+.18)*SR); t=np.arange(n)/SR; w=vib*np.clip((t-.25)/.5,0,1)*np.sin(2*np.pi*(4.9+.3*rng.random())*t+rng.random()*6)+.003*filt(rng.standard_normal(n),6)*20+(-.022*np.exp(-t/.05)); ph=2*np.pi*np.cumsum(f*(1+w))/SR
    y=np.zeros(n)
    for k in range(1,int(min(28,9000/f))+1): y+=np.sin(k*ph+k*.7)/k**1.02*(1+.25*np.sin(k*1.7))
    b=filt(rng.standard_normal(n),[700,5200],'band')*(.5+.5*np.sign(np.sin(ph))); y=y*.42+b*rug*5
    y=filt(y,som,o=2)+.5*reso(y,310,4)+.45*reso(y,780,5)+.25*reso(y,1500,5); return y*env(n,.11,.2,.86,.18)*v*.34*(1+.09*np.sin(2*np.pi*5.2*t))
def flute(f,d,v=1.,souffle=.16):
    f=hz(f); n=int((d+.12)*SR); t=np.arange(n)/SR; ph=2*np.pi*np.cumsum(f*(1+.005*np.clip(t-.3,0,1)*np.sin(2*np.pi*5.1*t)-.03*np.exp(-t/.03)))/SR; y=np.sin(ph)+.22*np.sin(2*ph)+.10*np.sin(3*ph)+souffle*2.2*filt(rng.standard_normal(n),[f*.9,min(f*2.4,14000)],'band'); return y*env(n,.06,.1,.85,.13)*v*.42
def aulos(f,d,v=1.):
    f=hz(f); n=int((d+.08)*SR); t=np.arange(n)/SR; ph=2*np.pi*np.cumsum(f*(1+.006*np.clip((t-.15)*3,0,1)*np.sin(2*np.pi*5.6*t)-.02*np.exp(-t/.02)))/SR; y=np.zeros(n)
    for k in range(1,int(min(24,9500/f))+1): y+=np.sin(k*ph)*(1/k**.75)*(1 if k%2 else .45)
    y=.35*y+.8*reso(y,1050,3)+.45*reso(y,2300,5); return filt(y,5200)*env(n,.035,.08,.85,.08)*v*.20
def cor(f,d,v=1.):  # lur / salpinx
    f=hz(f); n=int((d+.35)*SR); t=np.arange(n)/SR; e=env(n,.16,.3,.85,.35); ph=2*np.pi*np.cumsum(f*(1+.0025*np.sin(2*np.pi*4.3*t)-.03*np.exp(-t/.05)))/SR; y=np.zeros(n)
    for k in range(1,int(min(18,6000/f))+1): y+=np.sin(k*ph)/k**.6*np.clip(e*1.25-.055*k*(1.2-.5*v),0,1)
    return filt(y,3000)*e*v*.17
def choeur(f,d,v=1.,vo=((420,1.),(850,.6),(2500,.12)),a=1.1):
    f=hz(f); n=int((d+1.2)*SR); t=np.arange(n)/SR; s=np.zeros(n)
    for k in range(6): s+=sg.sawtooth(2*np.pi*np.cumsum(f*(1+rng.normal(0,.0035)+.004*np.sin(2*np.pi*rng.uniform(4,5.6)*t+rng.random()*6)))/SR+rng.random()*6)
    y=sum(g*reso(s,ff,5) for ff,g in vo)+.15*filt(s,400); return filt(y,3200)*env(n,a,.2,.95,1.2)*v*.16
def tambour(v=1.,f=62,d=.9,peau=.5):
    n=int(d*SR); t=np.arange(n)/SR; y=np.sin(2*np.pi*np.cumsum(f*(1+1.6*np.exp(-t/.022)))/SR)*np.exp(-t/(d*.28))+.35*np.sin(2*np.pi*f*1.59*t)*np.exp(-t/.09)+peau*filt(rng.standard_normal(n),[180,2600],'band')*np.exp(-t/.022)*1.4; return np.tanh(y*1.5)*v*.75
def cliq(v=1.,f=2300): n=int(.09*SR);t=np.arange(n)/SR; return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.51*t))*np.exp(-t/.013)*v*.3
def chaine(v=1.,d=.16): n=int(d*SR);t=np.arange(n)/SR; return filt(rng.standard_normal(n),[5200,12000],'band')*np.exp(-t/.05)*np.clip(t/.012,0,1)*v*.4
def cloche(f,d=4,v=1.):
    f=hz(f); n=int(d*SR); t=np.arange(n)/SR; return sum(a*np.sin(2*np.pi*f*r*t+i)*np.exp(-t/(d*q)) for i,(r,a,q) in enumerate(((1,1,.30),(2.0,.55,.22),(2.76,.40,.16),(5.4,.22,.07),(8.9,.10,.03))))*v*.26
def salle(d=2.6,br=4200,seed=1):
    r=np.random.default_rng(seed); n=int(d*SR); t=np.arange(n)/SR; o=[]
    for _ in(0,1): x=r.standard_normal(n)*np.exp(-t*6.0/d); x=filt(x,br,o=1); x=filt(x,160,'high'); x[:int(.012*SR)]=0; o.append(x/np.sqrt((x**2).sum()))
    return np.stack(o)
class Piste:
    def __init__(s,duree,queue=5): s.n=int(duree*SR); s.L=np.zeros((2,s.n+int(queue*SR))); s.R=np.zeros_like(s.L)
    def pose(s,t,x,pan=0.,rev=.3,g=1.):
        i=int(t*SR); 
        if i<0 or i>=s.n: return
        x=x[:s.L.shape[1]-i]*g; a=(pan+1)*math.pi/4; m=np.stack([math.cos(a)*x,math.sin(a)*x]); s.L[:,i:i+len(x)]+=m; s.R[:,i:i+len(x)]+=m*rev
    def fin(s,ir,cible=-17.):
        w=np.stack([sg.fftconvolve(s.R[c],ir[c])[:s.L.shape[1]] for c in(0,1)]); y=s.L+w*1.0; o=y[:,:s.n].copy(); q=y[:,s.n:]; o[:,:q.shape[1]]+=q  # la fin résonne sur le début : boucle sans coupure
        o=np.stack([filt(np.r_[c[-SR:],c],38,'high')[SR:] for c in o]); r=np.sqrt((o**2).mean()); o*=10**(cible/20)/r; return np.tanh(o*1.1)/1.1*.94
def melodie(p,instr,notes,t0,bt,**k):
    """notes : 'D4:2 F4:1 -:1' en temps ; bt = secondes par temps"""
    t=t0; pose={x:k.pop(x) for x in('pan','rev','g') if x in k}; art=k.pop('art',.96)
    for w in notes.split():
        a,d=w.split(':'); d=float(d)*bt
        if a!='-': p.pose(t+rng.normal(0,.006),instr(a,d*art,**{**k,'v':k.get('v',1.)*(1+rng.normal(0,.06))}),**pose)
        t+=d
    return t
