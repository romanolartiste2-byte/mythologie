import sys
from synth import *
from musiques import ecrire
def boucle(x,n):  # fond enchaîné : x plus long que n, la fin se fond dans le début
    k=x.shape[-1]-n; r=np.sqrt(np.linspace(0,1,k)); y=x[...,:n].copy(); y[...,:k]=x[...,:k]*r+x[...,n:]*np.sqrt(1-r**2); return y
def lent(n,f): x=filt(np.random.default_rng(int(f*1e4)+n%97).standard_normal(n//200+8),f*200*1.0 if f*200<SR/2*.9 else 8000); x=np.interp(np.arange(n)/200,np.arange(len(x)),x); return x/x.std()
def bruitst(n): return rng.standard_normal((2,n))
F=lambda x,f,t='low',o=2: np.stack([filt(c,f,t,o) for c in x])
def semer(n,k,fab,g=1.):
    y=np.zeros((2,n+SR*3))
    for _ in range(k): x=fab(); i=int(rng.uniform(0,n-10)); a=rng.uniform(.1,1.47); x=x[:y.shape[1]-i]; y[:,i:i+len(x)]+=np.stack([math.cos(a)*x,math.sin(a)*x])*g
    y[:,:SR*3]+=y[:,n:]; return y[:,:n]
def niv(y,db): return np.tanh(y*10**(db/20)/np.sqrt((y**2).mean())*1.05)/1.05
D=26; N=D*SR; M=N+3*SR
def crac(): n=int(rng.uniform(.004,.03)*SR); return filt(rng.standard_normal(n+200),[900,9000],'band')[:n]*np.exp(-np.arange(n)/n*5)*rng.pareto(1.7)*.6
def feu(): y=F(bruitst(M),[60,420],'band')*(1+.35*lent(M,.004))*.9+F(bruitst(M),[700,3500],'band')*.10*(1+.5*np.clip(lent(M,.012),-1.5,3)); return niv(boucle(y,N)*.9+semer(N,900,crac,.55),-24)
def vent():
    y=0
    for f,g,s in((260,1.,.0016),(520,.6,.0021),(980,.25,.0028)): a=lent(M,s); x=bruitst(M); y=y+F(x,[f*.6,f*1.5],'band')*np.clip(1+.65*a,.08,3)*g
    sif=reso(rng.standard_normal(M),640,18)*np.clip(lent(M,.0019),0,3)*1.1; return niv(boucle(y+np.stack([sif*.8,sif*.5]),N),-24)
def mer():
    t=np.arange(M)/SR; y=F(bruitst(M),[50,500],'band')*.6; 
    for per,ph,pn in((6.5,0,.3),(8.6667,2.1,.7),(13,4,.5)):
        u=((t+ph)%per)/per; e=np.where(u<.32,(u/.32)**2.2,np.exp(-(u-.32)*5.2)); x=F(bruitst(M),[260,4200],'band'); br=F(x,900)*1.6*(1-u)+x*np.clip(1.25-abs(u-.36)*3,.12,1); y=y+br*e*np.array([[1-pn],[pn]])*1.5
    return niv(boucle(y,N),-23)
def grotte():
    def goutte(): f=rng.uniform(700,1900); n=int(.35*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(f*(1+.9*np.clip(t/.03,0,1)))/SR)*np.exp(-t/.03)*rng.uniform(.2,1)
    g=semer(N,34,goutte,1.); ir=salle(3.5,3600,12); w=np.stack([sg.fftconvolve(np.r_[g[c],g[c]],ir[c])[N:2*N] for c in(0,1)]); y=boucle(F(bruitst(M),[35,190],'band')*(1+.4*lent(M,.002)),N); return niv(y/y.std()*.05+(g*.35+w*2.2)*.5,-27)
def cigales():
    t=np.arange(M)/SR; y=np.zeros((2,M))
    for k in range(7): f=rng.uniform(3600,5600); r=rng.uniform(9,15); e=np.clip(lent(M,.003+.0005*k)+.6,0,2); x=filt(rng.standard_normal(M),[f*.93,f*1.07],'band')*(np.maximum(0,np.sin(2*np.pi*r*t+k))**.6)*(.6+.4*np.sign(np.sin(2*np.pi*r*9*t)))*e; a=rng.uniform(.1,1.47); y+=np.stack([math.cos(a)*x,math.sin(a)*x])
    y=y*.8+F(bruitst(M),[150,700],'band')*.12; return niv(boucle(y,N),-29)
def foret():
    def oiseau():
        n=int(rng.uniform(.5,1.4)*SR); y=np.zeros(n); p=0; b=rng.uniform(2300,4600)
        while p<n-SR*.12: d=int(rng.uniform(.04,.13)*SR); t=np.arange(d)/SR; f=b*rng.uniform(.85,1.2); y[p:p+d]+=np.sin(2*np.pi*np.cumsum(f*(1+rng.uniform(-.25,.25)*np.sin(np.pi*t*SR/d)))/SR)*np.sin(np.pi*np.arange(d)/d)**1.5; p+=d+int(rng.uniform(.01,.09)*SR)
        return y*rng.uniform(.08,.35)
    g=semer(N,26,oiseau); ir=salle(1.8,5000,13); w=np.stack([sg.fftconvolve(np.r_[g[c],g[c]],ir[c])[N:2*N] for c in(0,1)]); y=boucle(F(bruitst(M),[250,2600],'band')*np.clip(1+.6*lent(M,.002),.1,3),N); return niv(y/y.std()*.05+g*.3+w*.7,-27)
def lave():
    def bulle(): f=rng.uniform(50,170); n=int(rng.uniform(.12,.4)*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(f*(1+1.2*t*SR/n))/SR)*np.sin(np.pi*np.arange(n)/n)**.7*rng.uniform(.3,1)
    y=boucle(F(bruitst(M),[28,140],'band')*(1+.4*lent(M,.002)),N); return niv(y/y.std()*.22+semer(N,150,bulle,.5)+semer(N,350,crac,.10),-22)
def orage():
    def tonnerre(): n=int(3*SR-10); t=np.arange(n)/SR; x=filt(rng.standard_normal(n),rng.uniform(140,420)); return x/x.std()*np.exp(-t/.9)*np.clip(t/.03,0,1)*(1+.7*np.sin(2*np.pi*(3+rng.random()*4)*t))*rng.uniform(.25,.7)
    y=boucle(F(bruitst(M),[500,7500],'band')*(1+.15*lent(M,.004)),N); return niv(y/y.std()*.10+semer(N,4,tonnerre,.45),-23)
AMB=dict(feu=feu,vent=vent,mer=mer,grotte=grotte,cigales=cigales,foret=foret,lave=lave,orage=orage)
# ---- effets ----
def st(*xs,d=None,rev=.25,ir=None):
    n=max(int(t*SR)+len(x) for t,x,_ in xs)+int(1.2*SR); y=np.zeros((2,n)); ir=salle(1.4,5200,21) if ir is None else ir
    for t,x,p in xs: i=int(t*SR); a=(p+1)*math.pi/4; y[:,i:i+len(x)]+=np.stack([math.cos(a)*x,math.sin(a)*x])
    w=np.stack([sg.fftconvolve(y[c],ir[c])[:n] for c in(0,1)]); y=y+w*rev; k=np.nonzero(np.abs(y).max(0)>.004)[0]; y=y[:,:k[-1]+1]; y[:,-800:]*=np.linspace(1,0,800); return y/np.abs(y).max()*.8
def souf(d,f0,f1,v=1.): n=int(d*SR); x=rng.standard_normal(n); t=np.linspace(0,1,n); a=filt(x,[f0*.6,f0*1.6],'band'); b=filt(x,[f1*.6,f1*1.6],'band'); return (a*(1-t)+b*t)*np.sin(np.pi*t)**1.3*v
def metal(v=1.,d=.7): n=int(d*SR);t=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*t+k)*np.exp(-t/(d*q)) for k,(f,q) in enumerate(((1870,.3),(2760,.24),(3490,.2),(4710,.14),(6230,.1),(1210,.22))))*v*.16+filt(rng.standard_normal(n),[2500,11000],'band')*np.exp(-t/.012)*v*.5
def bois(v=1.): n=int(.25*SR);t=np.arange(n)/SR; return (np.sin(2*np.pi*190*t)*np.exp(-t/.05)+.5*np.sin(2*np.pi*430*t)*np.exp(-t/.03)+.4*filt(rng.standard_normal(n),1800)*np.exp(-t/.01))*v
def suite(i,ns,pas,v=1.,**k): return [(j*pas,i(n,**k)*v,(-.3+.6*j/max(1,len(ns)-1))) for j,n in enumerate(ns)]
def corbeau(): 
    n=int(.36*SR);t=np.arange(n)/SR; f=520*(1+.12*np.sin(np.pi*t/.36))*(1-.15*t/.36); s=sg.sawtooth(2*np.pi*np.cumsum(f)/SR)*(.6+.4*sg.sawtooth(2*np.pi*78*t))+.5*rng.standard_normal(n); return (reso(s,1150,4)+.8*reso(s,1750,5)+.3*reso(s,2900,5))*env(n,.03,.05,.9,.12)*.5
def chouette(): 
    n=int(.55*SR);t=np.arange(n)/SR; f=900+620*np.clip(t/.4,0,1)**1.5; return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.06,.1,.9,.1)*.5
SFX=dict(
 n_hit=lambda:st((0,tambour(.9,70,.5,.8),0),(0,metal(.45,.35),.2)), g_hit=lambda:st((0,lyre('E4',.7,.9),0),(0,cliq(.8),.2),(0,tambour(.5,120,.3,.7),-.1)),
 n_crit=lambda:st((0,souf(.14,900,3500,.7),-.3),(.1,metal(1.1,1.),.1),(.1,tambour(1.1,52,.8,1.),0)), g_crit=lambda:st((0,souf(.14,900,3500,.7),-.3),(.1,metal(1.,.8),.1),(.1,lyre('B4',1,1.),.2),(.16,lyre('E5',1,1.),-.2),(.1,tambour(.9,70,.5,1.),0)),
 n_faux=lambda:st((0,archet('Eb2',.4,1.1,rug=.2,som=900),0),(0,tambour(.8,44,.8,.3),0)), g_faux=lambda:st((0,lyre('E3',.5,.9),-.1),(.02,lyre('F3',.5,.9),.1),(0,tambour(.6,60,.5,.4),0)),
 n_clic=lambda:st((0,bois(.7),0),rev=.1), g_clic=lambda:st((0,cliq(.8,1900),0),rev=.1),
 n_victoire=lambda:st(*suite(cor,['D3','A3','D4','F4'],.17,1.,d=.28),(.72,cor('A4',1.3,1.1),0),(.72,cor('D4',1.3,.9),-.3),(.72,tambour(1,50,1.4,.6),0),(0,tambour(.7,60,.8,.5),0),rev=.6), g_victoire=lambda:st(*suite(lyre,['E4','B4','E5','G#5','B5','E6'],.09,.9),(.55,aulos('E5',1.2,1.1),.2),(.55,aulos('B4',1.2,.9),-.2),(.55,lyre('E3',1.6,1.),0),(.55,chaine(.8,.4),.3),rev=.5),
 n_niveau=lambda:st(*suite(cloche,['D4','A4','D5','A5'],.1,.8,d=2.2),(.35,choeur('D3',1.4,1.1,a=.3),0),(.35,cor('D3',1.4,.9),-.2),(0,tambour(1,48,1.3,.4),0),rev=.7), g_niveau=lambda:st(*suite(lyre,['A4','C#5','E5','A5','C#6','E6'],.075,.9),*suite(cloche,['A5','E6'],.3,.5,d=2),(.4,choeur('A3',1.3,1.,((700,1.),(1200,.6)),.3),0),rev=.7),
 n_succes=lambda:st(*suite(lyre,['D4','A4','D5'],.12,1.),(.24,cloche('D6',1.8,.5),.3),rev=.5), g_succes=lambda:st(*suite(lyre,['E5','B5','E6'],.11,1.),(.22,cloche('E7',1.5,.35),.3),rev=.5),
 n_defaite=lambda:st((0,cor('A3',.7,.9),-.1),(.7,cor('F3',.7,.9),.1),(1.4,cor('D3',1.6,.9),0),(1.4,tambour(.9,42,1.6,.2),0),rev=.8), g_defaite=lambda:st((0,aulos('C5',.6,1.),-.1),(.6,aulos('B4',.6,1.),.1),(1.2,aulos('E4',1.5,1.),0),(1.2,tambour(.7,55,1.,.2),0),rev=.8),
 n_decouvre=lambda:st((0,cloche('D5',3,.7),-.3),(.16,cloche('A5',3,.6),.3),(.1,choeur('D3',.9,.9,a=.4),0),(0,souf(.8,300,1800,.25),0),rev=.9), g_decouvre=lambda:st(*suite(lyre,['E4','F4','G#4','B4','E5'],.055,.8),(.3,cloche('B5',2.5,.5),.3),(0,souf(.8,300,1800,.25),0),rev=.9),
 n_gong=lambda:st((0,cor('D3',1.3,1.2),-.2),(.05,cor('A3',1.25,1.),.2),(0,tambour(1.1,45,1.5,.5),0),rev=.8), g_gong=lambda:st((0,cor('E4',.35,1.1),-.2),(.36,cor('E4',.2,1.1),-.2),(.58,cor('B4',1.1,1.2),.2),(0,tambour(.9,60,.8,.6),0),rev=.7),
 n_bete=lambda:st((0,corbeau(),-.3),(.48,corbeau()*.8,-.1),rev=.5), g_bete=lambda:st((0,chouette(),.3),(1.1,chouette()*.7,.3),rev=.7),
 page=lambda:st((0,souf(.22,1800,5200,.8),-.2),(.12,souf(.16,3500,1500,.5),.3),rev=.1), carte=lambda:st((0,souf(.12,2500,6500,.7),0),(.07,bois(.35),.1),rev=.15), piece=lambda:st((0,cloche(2650,.7,.8),-.1),(.07,cloche(3300,.8,.8),.2),(.16,cloche(2900,.6,.4),0),rev=.25),
 paquet=lambda:st((0,souf(.5,400,4500,.8),0),(.42,cloche('A5',2,.5),-.3),(.48,cloche('E6',2,.5),.3),(.42,tambour(.6,70,.6,.4),0),rev=.6), porte=lambda:st((0,archet(58,1.1,1.,vib=.05,rug=.5,som=700),-.1),(1.1,tambour(1.1,40,1.4,.7),0),rev=.9), voile=lambda:st((0,souf(1.1,250,900,1.),-.4),(.2,archet(95,.4,.35,vib=.08,rug=.6,som=600),.3),(.5,souf(.8,500,2600,.5),.4),rev=.3))
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n in AMB: ecrire('amb-'+n,AMB[n](),'80k',True)
        else: ecrire('fx-'+n.replace('_','-'),SFX[n](),'80k')
