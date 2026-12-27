# Sons du Japon : musiques douces, boss et effets (mêmes outils que egypte.py).
# Instruments : koto (cithare), shamisen et biwa (luths), shakuhachi et shinobue (flûtes de bambou), sho (orgue à bouche),
# taiko et shime-daiko (tambours), kane (petit gong), hyoshigi (claquoirs), suzu (grelots des sanctuaires), cloche de temple.
# Les mélodies sont inventées pour l'appli, sur deux gammes japonaises de cinq notes :
# miyako-bushi (ré mib sol la sib) et min'yo (ré fa sol la do).
# Usage : python3 japon.py jap_foyer fx_j_hit ...   (écrit les fichiers dans le dossier courant)
import synth
from egypte import *
def pli(y,i0,d,demi):  # la main gauche appuie sur la corde : la note glisse
    n=len(y); t=np.arange(n)/SR; r=2**(demi/12*np.clip((t-i0)/d,0,1)); return np.interp(np.cumsum(r)-1,np.arange(n),y,right=0)
def koto(f,d=2.6,v=1.,br=.66,glisse=0):  # soie et onglet d'ivoire : attaque claire, longue résonance
    y=corde(f,d,v,br,.9974,.09,2100+2900*v); y=y+.4*reso(y,240,3)+.3*reso(y,520,4)
    if glisse: y=pli(y,.22,.12,glisse)
    k=int(.012*SR); y[:k]+=filt(rng.standard_normal(k),[1800,5200],'band')*np.linspace(1,0,k)**2*.12; return filt(y,4400,o=1)*v*1.
def bourdonne(y,q,g):  # sawari : la corde frise contre le bois
    z=np.tanh(y*q); return y+g*filt(z-y*q*.55,[1500,6500],'band')
def shamisen(f,d=.9,v=1.,glisse=0):  # sec, avec le coup du plectre sur la peau
    y=corde(f,min(d,1.1),v,.68,.9905,.07,3200+3000*v); y=bourdonne(y,3.5,.09)+.5*reso(y,480,3)+.35*reso(y,1050,4)
    if glisse: y=pli(y,.05,.07,glisse)
    k=int(.05*SR); t=np.arange(k)/SR; y[:k]+=(.55*np.sin(2*np.pi*310*t)*np.exp(-t/.012)+.3*filt(rng.standard_normal(k),[600,3600],'band')*np.exp(-t/.006)); return filt(y,3900,o=1)*v*.72
def biwa(f,d=2.4,v=1.,glisse=0):  # luth des conteurs : grave, bourdonnant
    y=corde(f,d,v,.6,.9962,.12,2200+2600*v); y=bourdonne(y,4.5,.24)+.6*reso(y,170,3)+.4*reso(y,410,4)
    if glisse: y=pli(y,.15,.18,glisse)
    k=int(.07*SR); t=np.arange(k)/SR; y[:k]+=.8*np.sin(2*np.pi*190*t)*np.exp(-t/.016)+.25*filt(rng.standard_normal(k),[500,3000],'band')*np.exp(-t/.007); return filt(y,5200,o=1)*v*.72
def shaku(f,d,v=1.,bas=1.):  # shakuhachi : la note monte dans le souffle, puis vibre
    f=hz(f); n=int((d+.16)*SR); t=np.arange(n)/SR; w=-.055*bas*np.exp(-t/.075)+.009*np.clip((t-.45)/.8,0,1)*np.sin(2*np.pi*(4.4+.5*np.clip(t/3,0,1))*t)-.018*np.clip((t-d+.12)/.2,0,1); ph=2*np.pi*np.cumsum(f*(1+w))/SR
    b=filt(rng.standard_normal(n),[f*.95,min(f*2.2,9000)],'band'); a=1+.12*np.clip((t-.45)/.8,0,1)*np.sin(2*np.pi*4.4*t+1)
    y=(np.sin(ph)+.30*np.sin(2*ph)+.17*np.sin(3*ph)+.05*np.sin(4*ph))*a+b*(.42+1.1*np.exp(-t/.06)); return filt(y,4800)*env(n,.09,.15,.84,.2)*v*.40
def fue(f,d,v=1.):  # shinobue : petite flûte claire, avec un petit coup de doigt
    f=hz(f); n=int((d+.1)*SR); t=np.arange(n)/SR; ph=2*np.pi*np.cumsum(f*(1+.055*np.exp(-((t-.035)/.012)**2)+.006*np.clip((t-.25)*2,0,1)*np.sin(2*np.pi*5.3*t)))/SR
    return filt(np.sin(ph)+.18*np.sin(2*ph)+.07*np.sin(3*ph)+.3*filt(rng.standard_normal(n),[f,min(f*2,9000)],'band'),5200)*env(n,.035,.08,.86,.1)*v*.36
def sho(notes,d,v=1.):  # orgue à bouche : un nuage de notes qui enfle et qui diminue
    n=int((d+1.5)*SR); t=np.arange(n)/SR; y=np.zeros(n)
    for a in notes.split():
        f=hz(a)
        for k,g in((1,1.),(2,.42),(3,.24),(4,.10),(5,.05)): y+=g*np.sin(2*np.pi*f*k*rng.uniform(.9994,1.0006)*t+rng.random()*6)
    s=np.sin(np.pi*np.clip(t/(d+1.4),0,1))**.8; return filt(y,3600)*s*v*.05
def taiko(v=1.,f=52,d=1.5,peau=.35):  # grand tambour : la peau descend un peu, le corps gronde
    n=int(d*SR); t=np.arange(n)/SR; y=np.sin(2*np.pi*np.cumsum(f*(1+.55*np.exp(-t/.035)))/SR)*np.exp(-t/(d*.24))+.42*np.sin(2*np.pi*np.cumsum(f*1.62*(1+.3*np.exp(-t/.03)))/SR)*np.exp(-t/(d*.12))+.2*np.sin(2*np.pi*f*2.3*t)*np.exp(-t/.07)
    return np.tanh((y+peau*filt(rng.standard_normal(n),[160,1700],'band')*np.exp(-t/.02)*1.3)*1.35)*np.clip(t/.0015,0,1)*np.clip((d-t)/.05,0,1)*v*.8
def shime(v=1.,f=310):  # petit tambour très tendu
    n=int(.2*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*np.cumsum(f*(1+.12*np.exp(-t/.01)))/SR)*np.exp(-t/.032)+.45*np.sin(2*np.pi*f*1.58*t)*np.exp(-t/.018)+.5*filt(rng.standard_normal(n),[900,4200],'band')*np.exp(-t/.009))*np.clip(t/.001,0,1)*v*.42
def bord(v=1.): return claquoir(v,720)  # coup sur le bord de bois
def kane(v=1.,ferme=.09):  # petit gong de bronze des fêtes
    n=int(.5*SR); t=np.arange(n)/SR; return filt(sum(g*np.sin(2*np.pi*f*t+i)*np.exp(-t/(ferme*q)) for i,(f,g,q) in enumerate(((1180,1,1.2),(1905,.6,1.),(2870,.4,.7),(4130,.2,.4)))),5200)*np.clip(t/.001,0,1)*v*.22
def hyoshigi(v=1.,f=1320):  # deux barres de chêne, comme au théâtre
    n=int(.3*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*f*t)*np.exp(-t/.035)+.5*np.sin(2*np.pi*f*1.93*t)*np.exp(-t/.014)+.25*filt(rng.standard_normal(n),[1200,4200],'band')*np.exp(-t/.004))*np.clip(t/.0008,0,1)*v*.42
def suzu(v=1.,d=.7,coups=9):  # grelots secoués par une danseuse de sanctuaire
    n=int(d*SR); y=np.zeros(n)
    for k in range(coups):
        i=int(rng.uniform(0,.24)*SR); t=np.arange(n-i)/SR; f=rng.uniform(2500,4300); y[i:]+=(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.47*t))*np.exp(-t/rng.uniform(.05,.13))*np.clip(t/.003,0,1)*rng.uniform(.4,1)
    return filt(y,6200)*np.clip((d-np.arange(n)/SR)/.05,0,1)*v*.055
def bonsho(f=98,d=7.,v=1.):  # grande cloche de temple : elle bat lentement
    n=int(d*SR); t=np.arange(n)/SR; y=sum(g*np.sin(2*np.pi*f*r*t+i)*np.exp(-t/(d*q))*(1+(.35*np.cos(2*np.pi*.9*t) if i<2 else 0)) for i,(r,g,q) in enumerate(((.5,.35,.3),(1,1,.28),(1.68,.5,.14),(2.34,.32,.1),(3.1,.2,.06),(4.3,.1,.03)))); k=int(.05*SR); y[:k]+=.5*filt(rng.standard_normal(k),[80,700],'band')*np.linspace(1,0,k)**2; return y*np.clip(t/.004,0,1)*np.clip((d-t)/.4,0,1)*v*.32
def oroshi(p,t0,d,v,f=52,n=17):  # roulement qui part lentement et s'accélère
    x=np.cumsum(np.linspace(1,.16,n)); x=np.r_[0,x[:-1]]/x[-1]
    for k,a in enumerate(x): p.pose(t0+a*d,taiko(v*(.45+.55*k/n),f,1.1,.3),rng.uniform(-.12,.12),.45)
def glissando(p,t0,notes,pas,v,pan=.3):
    for k,a in enumerate(notes.split()): p.pose(t0+k*pas,koto(a,2.4,v*(1-.03*k)),pan-.05*k,.7)
def joue(p,bt,liste):
    for t,i,x,v,pn in liste: melodie(p,i,x,t*bt,bt,pan=pn,rev=.7,v=v,**(dict(art=2.2) if i in(koto,biwa) else {}))
def oct_(x,k): return re.sub(r'(\d):',lambda m:str(int(m[1])+k)+':',x)
MA=((330,1.),(700,.4),(2300,.04))
def jap_foyer():  # le sanctuaire le soir : koto et shakuhachi
    bt=60/66; T=112*bt; p=Piste(T,7); R='D3 D3 G2 A2 Eb3 D3 G2 D3'.split()
    A="A4:1.5 Bb4:.5 A4:1 G4:1 Eb4:3 D4:1 G4:1 A4:1 Bb4:1 D5:1 A4:4 D5:1.5 Eb5:.5 D5:1 Bb4:1 A4:2 G4:1 Eb4:1 G4:1 Eb4:1 D4:6"
    B="D5:3 Eb5:1 D5:2 Bb4:2 A4:5 -:1 G4:1 A4:1 Bb4:3 A4:1 G4:2 Eb4:2 D4:6 -:2"
    for b in range(28):
        t=b*4*bt; h=hz(R[b%8])
        for q,k,v in((0,1,.5),(.5,1.5,.27),(1,2,.32),(2,3,.34),(2.5,2,.25),(3,1.5,.26)): p.pose(t+q*bt+rng.normal(0,.013),koto(h*k,3.4,v,.6),.32-.1*q,.5)
        if b%4==0: p.pose(t,sho('D5 G5 A5 D6' if b%8 else 'G4 A4 D5 A5',14*bt,.42),.1,.9)
        if b>=4 and b%2==0: p.pose(t,taiko(.2,56,1.6,.08),-.1,.5)
        if b%8==7: glissando(p,t+2.6*bt,'D5 Bb4 A4 G4 Eb4 D4',.075,.3)
        if b%4==3: p.pose(t+3*bt,suzu(.4),.5,.8)
    joue(p,bt,((16,koto,A,.66,-.2),(48,shaku,B,.36,.2),(80,koto,A,.6,-.2),(80,shaku,oct_(B,-1),.24,.25)))
    return p.fin(salle(3.0,3700,41),-19.5)
def jap_voyage_doux():  # la carte : la vieille route au bord de la mer
    bt=60/92; T=160*bt; p=Piste(T,6); R='D3 D3 C3 G2 D3 F3 G2 D3'.split()
    V="A4:1 C5:.5 A4:.5 G4:1 F4:.5 G4:.5 A4:3 -:1 D5:1 C5:.5 D5:.5 F5:1 D5:.5 C5:.5 A4:3 -:1 C5:1 A4:.5 G4:.5 F4:1 G4:1 A4:1 G4:.5 F4:.5 D4:2 F4:1 G4:1 A4:.5 G4:.5 F4:1 D4:4"
    W="D5:1.5 F5:.5 G5:2 F5:.5 D5:.5 C5:1 D5:2 A4:1 C5:1 D5:1 C5:.5 A4:.5 G4:4 A4:1.5 C5:.5 D5:1 F5:1 D5:1 C5:.5 A4:.5 G4:2 F4:1 G4:.5 A4:.5 G4:1 F4:1 D4:4"
    for b in range(40):
        t=b*4*bt; h=hz(R[b%8])
        for q,k in enumerate((1,2,3,2,1.5,2,3,4)): p.pose(t+q*.5*bt+rng.normal(0,.011),koto(h*k,2.3,.44 if q==0 else .26,.6),.3 if q%2 else .1,.42)
        if b%4==0: p.pose(t,sho('D5 G5 A5' if b%8 else 'C5 D5 G5',14*bt,.3),0,.9)
        if b>=4: p.pose(t,taiko(.22,58,1.3,.1),-.1,.4); p.pose(t+2.5*bt,taiko(.12,84,.8,.12),.1,.4)
        if b>=12:
            for q in(1,3): p.pose(t+q*bt,shime(.13),.35,.45)
        if b%4==2: p.pose(t+3*bt,suzu(.4),-.5,.7)
    joue(p,bt,((16,shamisen,V,.62,-.2),(48,fue,oct_(W,0),.38,.22),(80,koto,V,.66,-.15),(80,shaku,oct_(W,-1),.24,.25),(112,fue,V,.38,.22),(128+16,shamisen,"D4:1 F4:.5 G4:.5 A4:1 G4:.5 F4:.5 D4:4 D4:1 F4:.5 G4:.5 A4:1 C5:1 D5:4",.5,-.2)))
    return p.fin(salle(2.6,3800,42),-19.5)
def jap_combat_doux():  # les portes : on réfléchit, le grand tambour bat lentement
    bt=60/84; T=128*bt; p=Piste(T,6); R='D3 D3 Eb3 D3 G2 G2 A2 D3'.split()
    M="A4:1.5 Bb4:.5 A4:1 G4:1 Eb4:3 D4:1 G4:1 A4:1 Bb4:.5 A4:.5 G4:1 A4:4 D5:1.5 Eb5:.5 D5:1 Bb4:1 A4:2 G4:2 Bb4:1 A4:.5 G4:.5 Eb4:1 G4:1 D4:4"
    for b in range(32):
        t=b*4*bt; h=hz(R[b%8]); plein=8<=b<16 or b>=24
        for q,v,f in((0,.33,50),(.75,.15,50),(2.5,.2,66)): p.pose(t+q*bt+rng.normal(0,.005),taiko(v,f,1.5,.14),0,.42)
        for q,k in enumerate((1,2,3,2,1.5,2,3,1.5)): p.pose(t+q*.5*bt+rng.normal(0,.008),koto(h*k,1.7,.44 if q%4==0 else .29,.6),.32 if q%2 else -.28,.38)
        if b%2==0: p.pose(t,biwa(h,3.4,.42),-.12,.45)
        if plein:
            for q in(1,2,3,3.5): p.pose(t+q*bt,shime(.17 if q<3.5 else .1),.35,.4)
        if b%4==0: p.pose(t,choeur(h,14*bt,.2,MA,1.8),0,.8)
        if b%8==7: p.pose(t+3*bt,hyoshigi(.2),.45,.8); p.pose(t+3.5*bt,hyoshigi(.14),.45,.8)
    joue(p,bt,((32,shaku,M,.38,.2),(64,shamisen,oct_(M,-1),.6,-.18),(96,shaku,M,.36,.2),(96,koto,M,.42,-.2)))
    return p.fin(salle(2.6,3700,43),-19.5)
def jap_yomi():  # les pages de révision : une grotte, une cloche de temple au loin
    bt=60/50; T=80*bt; p=Piste(T,9); R='D3 D3 Eb3 D3 G2 A2 Bb2 A2 G2 D3'.split(); S=('D5 G5 A5','A4 D5 G5 A5','G4 Bb4 D5 A5','A4 D5 A5')
    for k,r in enumerate(R):
        t=k*8*bt; h=hz(r); p.pose(t,choeur(h/2 if h>120 else h,8*bt,.42,MA,2.4),-.1,.9); p.pose(t+1,sho(S[k%4],7.5*bt,.6),.2,1.)
        for q,j in((0,1),(1.5,1.5),(3,2),(4.5,3),(6,2)): p.pose(t+q*bt+rng.normal(0,.03),koto(h*j,4.2,.42 if q==0 else .28,.57),.35-.12*q,.85)
        p.pose(t,taiko(.26,44,2.,.06),0,.7)
        if k in(0,4,7): p.pose(t+.1,bonsho(98,8.,.5),-.35,1.)
    melodie(p,shaku,"A4:4 Bb4:1 A4:3 G4:2 Eb4:2 D4:5 -:2 G4:2 A4:6",9*bt,bt,pan=-.25,rev=1.1,v=.40); melodie(p,koto,"D5:2 Eb5:1 D5:3 Bb4:2 A4:4 G4:1 A4:1 Eb4:2 D4:5",40*bt,bt,pan=.15,rev=.95,v=.55,art=2.6); melodie(p,shaku,"D4:3 Eb4:1 G4:4 A4:2 G4:1 Eb4:1 D4:5",60*bt,bt,pan=.25,rev=1.1,v=.40)
    for t,n in zip((5,14,31,37,55,59,77),'D6 A5 G5 D6 A5 Bb5 D6'.split()): p.pose(t*bt,perle(n,3.6,.2),rng.uniform(-.6,.6),1.1)
    return p.fin(salle(4.8,2800,44),-19.5)
def jap_boss():  # grands tambours, shamisen rapide, flûte et biwa
    bt=60/132; T=192*bt; p=Piste(T,6); R='D3 D3 D3 Eb3 G2 G2 A2 D3'.split()
    M="D5:1 D5:.5 Eb5:.5 D5:1 Bb4:1 A4:1.5 Bb4:.5 A4:2 G4:1 A4:.5 Bb4:.5 A4:1 G4:1 Eb4:1 G4:.5 Eb4:.5 D4:2"; N="A4:1 Bb4:.5 D5:.5 Eb5:2 D5:1 Eb5:.5 D5:.5 Bb4:2 G5:1 Eb5:.5 D5:.5 Bb4:1 A4:1 G4:.5 A4:.5 Bb4:1 A4:2"
    RIF=((0,1),(.5,1),(.75,1),(1,2),(1.5,1.5),(2,1),(2.5,1),(2.75,1),(3,2),(3.5,8/3))  # galop du shamisen
    for b in range(48):
        t=b*4*bt; h=hz(R[b%8]); calme=b<4 or 24<=b<28; fort=(8<=b<24 or b>=32); g=1. if fort else .72
        if b in(3,27): oroshi(p,t-4*bt,7.8*bt,.5)
        elif b not in(2,26):
            for q,v,f in((0,.56,48),(1.5,.31,48),(2,.44,48),(3,.31,72),(3.5,.34,72)): p.pose(t+q*bt+rng.normal(0,.004),taiko(v*g,f,1.2,.42),-.08 if f<50 else .14,.32)
        if not calme:
            for q in range(8): p.pose(t+q*.5*bt+rng.normal(0,.003),shime((.42 if q in(0,3,6) else .24)*g),.36,.25)
            if fort: p.pose(t+3.75*bt,shime(.22),.36,.25)
            for q,k in RIF: p.pose(t+q*bt+rng.normal(0,.004),shamisen(h*k,.5,.6 if q in(0,1,2,3) else .42),-.3,.22)
        if fort:
            for q in(1,3): p.pose(t+q*bt,kane(.5),-.45,.35)
        if b%2==0: p.pose(t,biwa(h/2 if h>140 else h,2.6,.6),.05,.35); p.pose(t,choeur(h,7*bt,.36 if fort else .22,((420,1.),(850,.55),(2400,.05)),.5),0,.7)
        if b%8==7: p.pose(t+3*bt,hyoshigi(.45),.45,.6)
        if b in(8,16,32,40): p.pose(t,suzu(.8,.9,14),-.3,.6)
    joue(p,bt,((32,shamisen,M,.95,.05),(48,shamisen,N,.95,.05),(64,fue,M,.74,.18),(64,shamisen,oct_(M,-1),.6,.05),(80,fue,N,.74,.18),(80,shamisen,oct_(N,-1),.6,.05),(97,shaku,"A4:3 Bb4:1 A4:2 G4:1 Eb4:1 D4:5",.62,.1),(112,koto,M,.8,.1),(128,shamisen,N,.95,.05),(144,fue,N,.74,.18),(144,shamisen,oct_(N,-1),.6,.05),(160,fue,M,.76,.18),(160,shamisen,oct_(M,-1),.65,.05),(176,shamisen,M,.95,.05),(176,fue,oct_(M,0),.4,.2)))
    return p.fin(salle(2.1,3900,45),-17.5)
def fx_j_triomphe():
    p=Piste(6.2,2.5); bt=.24
    for q,v in((0,.7),(1.5,.5),(2,.6),(3,.6),(4,.8),(5.5,.55),(6,.8),(7,.6),(8,1.15)): p.pose(q*bt,taiko(v,52,1.3,.4),0,.4); p.pose(q*bt,shime(.6*v),.3,.35)
    for q in(1,3,5,7): p.pose(q*bt,kane(.5),-.4,.4)
    melodie(p,fue,"D5:1.5 F5:.5 G5:1 F5:1 G5:1.5 A5:.5 G5:1 A5:1 D6:7",0,bt,pan=.15,rev=.7,v=.72); melodie(p,shamisen,"D4:1 D4:.5 F4:.5 G4:1 F4:1 G4:1 G4:.5 A4:.5 G4:1 A4:1 D5:4",0,bt,pan=-.2,rev=.5,v=1.)
    for a in('D2','D3','A3'): p.pose(8*bt,choeur(a,2.2,.5,((480,1.),(920,.7),(2500,.08)),.25),0,.9)
    glissando(p,8*bt,'D4 F4 G4 A4 C5 D5 F5 G5 A5 D6',.07,.6,.45); p.pose(8*bt,sho('D5 G5 A5 D6',2.6,.8),0,.8); p.pose(8*bt,suzu(1.2,1.1,18),.4,.6)
    y=p.fin(salle(2.4,4000,46),-16); y[:,-int(1.2*SR):]*=np.linspace(1,0,int(1.2*SR)); return y
def renard(v=1.):  # un renard, la nuit
    n=int(.42*SR); t=np.arange(n)/SR; f=np.interp(t,(0,.07,.2,.42),(520,980,860,560))*(1+.02*np.sin(2*np.pi*31*t)); ph=2*np.pi*np.cumsum(f)/SR; return filt(np.sin(ph)+.5*np.sin(2*ph)+.25*np.sin(3*ph)+.35*filt(rng.standard_normal(n),[700,2600],'band'),2900)*env(n,.03,.08,.7,.2)*v*.42
SFXJ=dict(
 hit=lambda:st((0,shamisen('D4',.6,1.1),0),(0,shime(1.),.2),(0,taiko(.6,88,.6,.5),-.1)),
 crit=lambda:st((0,souf(.13,900,3800,.8),-.3),(.1,hyoshigi(.9),.2),(.1,shamisen('A4',.8,1.1),.2),(.17,shamisen('D5',.9,1.1),-.2),(.1,taiko(1.,58,1.,.6),0)),
 faux=lambda:st((0,biwa('D3',.6,.9),-.1),(.04,biwa('Eb3',.6,.8),.1),(0,taiko(.55,58,.6,.2),0)),
 clic=lambda:st((0,hyoshigi(.55,1500),0),rev=.1),
 victoire=lambda:st(*suite(koto,['D4','F4','G4','A4','C5','D5'],.08,.9),(.52,fue('D5',1.2,.9),.2),(.52,koto('G4',2,.8),-.2),(.52,koto('D3',2,1.),0),(.52,suzu(1.1,.9,14),.3),(.52,taiko(.7,58,1.,.3),0),rev=.5),
 niveau=lambda:st(*suite(koto,['D4','F4','G4','A4','C5','D5','F5'],.07,.9),(.46,sho('D5 G5 A5 D6',1.4,1.3),0),(.46,suzu(1.2,1.,16),.2),(0,taiko(.55,60,1.,.2),0),rev=.7),
 succes=lambda:st(*suite(koto,['D5','G5','A5'],.11,1.),(.22,perle('D6',1.5,.4),.3),(.22,suzu(.9),-.2),rev=.5),
 defaite=lambda:st((0,shaku('Bb4',.6,1.),-.1),(.62,shaku('A4',.6,1.),.1),(1.24,shaku('D4',1.5,1.),0),(1.24,biwa('D3',1.8,.8),0),(1.24,taiko(.6,50,1.1,.15),0),rev=.8),
 decouvre=lambda:st(*suite(koto,['D4','G4','A4','D5','G5'],.06,.8),(.32,perle('A5',2.3,.45),.3),(.3,suzu(1.,.9,14),-.3),(0,souf(.8,300,1500,.25),0),rev=.9),
 gong=lambda:st((0,taiko(.8,52,1.2,.5),0),(.22,taiko(.6,52,1.,.4),.1),(.42,taiko(1.1,48,1.5,.5),0),(.42,hyoshigi(.7),.3),(.42,biwa('D2',2,1.),-.2),(.42,kane(.7,.2),.3),rev=.7),
 bete=lambda:st((0,renard(),.3),(.5,renard(.75),.25),(1.05,renard(.35),-.3),rev=.8))
if __name__=='__main__':
    for n in sys.argv[1:]:
        semence(n); fx=n.startswith('fx_j_')
        ecrire(n.replace('_','-'),SFXJ[n[5:]]() if fx and n[5:] in SFXJ else globals()[n](),'96k' if not fx or n=='fx_j_triomphe' else '80k',boucle=not fx)
