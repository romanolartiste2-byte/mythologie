import re,sys,subprocess
from synth import *
from scipy.io import wavfile
def ecrire(nom,y,br='96k',boucle=False):
    if boucle: y=np.concatenate([y,y[:,:int(.6*SR)]],1)
    wavfile.write(f'{nom}.wav',SR,(np.clip(y.T,-1,1)*32767).astype(np.int16)); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{nom}.wav','-c:a','libmp3lame','-b:a',br,f'{nom}.mp3'],check=True)
    p=np.abs(y).max(); print(nom,round(y.shape[1]/SR,1),'s crête',round(float(p),2),'rms dB',round(20*np.log10(np.sqrt((y**2).mean())),1),flush=True)
# ---------- NORD ----------
A1="D4:2 F4:1 E4:1 D4:3 C4:1 A3:2 C4:1 D4:1 E4:4"; A2="D4:2 F4:1 G4:1 A4:3 G4:1 F4:1 E4:1 C4:1 E4:1 D4:4"
B1="A4:2 C5:1 B4:1 A4:2 G4:2 F4:1 G4:1 A4:1 F4:1 E4:4"; B2="F4:2 E4:1 D4:1 C4:2 A3:2 C4:1 D4:1 E4:1 C4:1 D4:4"
def nord_foyer():  # la halle au coin du feu
    bt=60/63; T=96*bt; p=Piste(T); 
    for k in range(12):
        t=k*8*bt; p.pose(t,archet('D2',8*bt,.55,vib=.002,som=1300),-.25,.35); p.pose(t+.05,archet('A2',8*bt,.42,vib=.002,som=1300),.25,.35)
    arp=["D3 A3 D4 F4","C3 G3 C4 E4","A2 E3 A3 C4","D3 A3 E4 D4","D3 A3 D4 F4","F3 C4 F4 A4","C3 G3 E4 C4","D3 A3 D4 A3"]
    for b in range(24):
        ns=arp[(b if b<16 else b+4)%8].split()
        for i,q in enumerate((0,1,2,2.5,3)): p.pose((b*4+q)*bt+rng.normal(0,.009),lyre(ns[min(i,3)] if i<4 else ns[1],2.6,.55 if i else .75),.35-.12*i,.35)
    melodie(p,archet,A1+' '+A2,16*bt,bt,pan=-.12,rev=.5,v=.62); melodie(p,flute,B1+' '+B2,48*bt,bt,pan=.2,rev=.7,v=.42); melodie(p,archet,A1.replace('4:','3:').replace('3:3','3:3') if 0 else A2,80*bt,bt,pan=-.12,rev=.5,v=.6)
    for b in range(4,24):
        p.pose(b*4*bt,tambour(.34,58,1.1,.25),0,.3)
        if b%2: p.pose((b*4+2.5)*bt,tambour(.2,72,.7,.3),.1,.3)
    return p.fin(salle(2.4,3600),-19)
def nord_voyage_doux():  # la carte : une barque au petit matin (version douce)
    bt=60/66; T=96*bt; p=Piste(T,6); C1="D4:1 D4:.5 E4:.5 F4:1 A4:1 G4:1.5 F4:.5 E4:2 F4:1 F4:.5 G4:.5 A4:1 C5:1 A4:4"; C2="D5:1.5 C5:.5 A4:1 G4:1 F4:1 G4:.5 F4:.5 E4:2 C4:1 D4:.5 E4:.5 F4:1 E4:1 D4:4"
    for b in range(24):
        t=b*4*bt; r='D2 D2 F2 C2 D2 D2 C2 D2'.split()[b%8]; h=hz(r)
        p.pose(t,archet(r,4.3*bt,.42,vib=.001,som=1000),-.25,.45); p.pose(t+.05,archet(h*1.5,4.3*bt,.26,vib=.001,som=1000),.25,.45)
        for q in range(8): p.pose((b*4+q*.5)*bt+rng.normal(0,.012),lyre(h*[2,3,4,3,4,6,4,3][q],2.4,.34 if q%2 else .44,br=.56),.35,.45)
        if b%2==0: p.pose(t,choeur(h*2,7.5*bt,.2,a=1.6),0,.8)
        if b>=4: p.pose(t,tambour(.26,55,1.2,.12),0,.4)
    melodie(p,flute,C1,16*bt,bt,pan=.15,rev=.7,v=.4); melodie(p,flute,C2,32*bt,bt,pan=.15,rev=.7,v=.38); melodie(p,archet,C1,56*bt,bt,pan=-.15,rev=.6,v=.42,som=1700); melodie(p,flute,C2,72*bt,bt,pan=.15,rev=.7,v=.38)
    return p.fin(salle(2.8,3400,2),-19.5)
def nord_combat_doux():  # les portes : concentration, un coeur qui bat lentement (version douce)
    bt=60/80; T=96*bt; p=Piste(T,6); M="D5:1 C5:.5 A4:.5 C5:1 A4:.5 G4:.5 F4:1 G4:.5 A4:.5 G4:1 E4:1 D5:1 E5:.5 F5:.5 E5:1 C5:1 D5:3 A4:1"; bas=lambda x: re.sub(r'(\d):',lambda m:str(int(m[1])-1)+':',x)
    for b in range(24):
        t=b*4*bt; r='D2 D2 C2 C2 F2 G2 D2 D2'.split()[b%8]; h=hz(r)
        for q,v in((0,.4),(.75,.24),(2,.3)): p.pose(t+q*bt,tambour(v,48,1.,.1),0,.4)
        p.pose(t,archet(r,4.3*bt,.45,vib=.001,som=900),-.2,.4)
        for q in range(8): p.pose((b*4+q*.5)*bt+rng.normal(0,.008),lyre(h*[2,3,4,3,2,3,4,3][q],1.6,.4 if q%4 else .52,br=.55),.35 if q%2 else -.35,.35)
        if b%4==0: p.pose(t,choeur(h*2,15*bt,.24,((420,1.),(850,.5)),1.8),0,.8)
    melodie(p,archet,bas(M),16*bt,bt,pan=-.1,rev=.6,v=.46,som=1600); melodie(p,flute,bas(M),32*bt,bt,pan=.2,rev=.7,v=.42); melodie(p,archet,bas(M),56*bt,bt,pan=-.1,rev=.6,v=.44,som=1600); melodie(p,flute,M,72*bt,bt,pan=.2,rev=.8,v=.26)
    return p.fin(salle(2.6,3400,3),-19.5)
def nord_racines():  # sous les racines : Hel, le puits, les énigmes
    bt=60/50; T=80*bt; p=Piste(T,8)
    for k in range(10):
        t=k*8*bt; r=['D2','D2','Bb1','C2','D2','Eb2','D2','C2','Bb1','D2'][k]; p.pose(t,choeur(r,8.5*bt,.75,((320,1.),(640,.5),(2300,.05)),2.5),-.1,.9); p.pose(t+1,choeur(hz(r)*1.4983,7*bt,.35,((400,1.),(750,.4)),3),.3,.9); p.pose(t,archet(r,8*bt,.4,vib=.001,som=700),.1,.7)
    for t,n in zip((3,7,12,17,22,26,33,37,43,48,53,58,63,69,74),'A4 D5 F4 E5 A4 Bb4 D5 G4 F5 E4 A4 D5 Eb5 C5 A4'.split()): p.pose(t*bt,cloche(n,5,.28),rng.uniform(-.6,.6),1.0)
    melodie(p,flute,"A3:3 Bb3:1 A3:4 -:4 F3:2 E3:2 D3:6",10*bt,bt,pan=-.3,rev=1.1,v=.5); melodie(p,archet,"D3:4 Eb3:2 D3:2 C3:4 D3:6",40*bt,bt,pan=.3,rev=1.,v=.45); melodie(p,flute,"D4:2 C4:1 Bb3:1 A3:4 G3:2 A3:6",58*bt,bt,pan=-.2,rev=1.1,v=.45)
    for k in range(20): p.pose(k*4*bt+rng.normal(0,.05),tambour(.42 if k%2==0 else .25,41,1.8,.1),0,.7)
    return p.fin(salle(5.5,2400,4),-19.5)
# ---------- GRÈCE ----------
S1="A4:1 E5:2 E5:3 C#5:1 D5:1 E5:1 D5:3"; S2="C#5:1 D5:1 E5:1 D5:2 C#5:1 B4:1 A4:2 B4:2 G4:1"; S3="A4:1 C#5:1 E5:1 D5:1 C#5:1 D5:1 C#5:1 A4:2 B4:2 G4:1"; S4="A4:1 C#5:1 B4:1 D5:1 E5:2 C#5:1 A4:1 A4:1 A4:1 F#4:1 E4:1"
def grec_foyer_doux():  # d'après l'épitaphe de Seikilos (Ier-IIe siècle), la plus ancienne mélodie complète connue
    bt=60/112; T=48*4*bt; p=Piste(T); S=' '.join((S1,S2,S3,S4))
    for c in range(4):
        t0=c*48*bt
        if c in(0,2,3): melodie(p,lyre,S,t0,bt*1,pan=-.15,rev=.6,v=.62,art=2.4)
        if c in(1,3): melodie(p,flute,S,t0,bt,pan=.2,rev=.6,v=.36)
        for m in range(16):
            r=['A2','A2','G2','A2'][m//2%4] if m%8<6 else 'E2'; h=hz(r)
            for q,k in((0,2),(2,3),(3,4),(5,3)): p.pose(t0+(m*3+q)*bt/1 if 0 else t0+(m*3+q*.5)*bt+rng.normal(0,.008),lyre(h*k/1,2.4,.28 if q else .4,br=.56),.35,.45)
            if c>0 and m%2==0: p.pose(t0+m*3*bt,tambour(.2,70,.8,.14),.1,.3)
    return p.fin(salle(2.6,3800,6),-19.5)
def grec_voyage_doux():  # 7/8 : la mer Egee par temps calme (version douce)
    bt=60/150; T=7*40*bt; p=Piste(T,6)
    V="E5:3 F5:2 E5:2 D5:3 C5:2 B4:2 C5:3 D5:2 E5:2 B4:7"; W="A4:3 B4:2 C5:2 D5:3 E5:2 F5:2 E5:3 D5:2 C5:2 E5:7"
    for m in range(40):
        t=m*7*bt; h=hz('E2 E2 F2 E2 A2 A2 D2 E2'.split()[m%8])
        for q,k in((0,2),(1,3),(2,4),(3,3),(5,4),(6,3)): p.pose(t+q*bt+rng.normal(0,.012),lyre(h*k,2.2,.46 if q==0 else .32,br=.57),.3,.45)
        if m>=4: p.pose(t,tambour(.24,70,.8,.14),-.1,.4)
        if m>=12 and m%2: p.pose(t+3*bt,tambour(.13,96,.5,.2),.1,.4)
        if m%4==0: p.pose(t,choeur('E3',26*bt,.17,((600,1.),(1100,.4)),2),0,.9)
    for m,i,x,v,pn in((4,lyre,V,.62,-.2),(8,lyre,W,.62,-.2),(14,flute,V,.34,.2),(18,flute,W,.34,.2),(24,lyre,V,.6,-.2),(28,flute,W,.34,.2),(34,lyre,V,.55,-.2)): melodie(p,i,x,m*7*bt,bt,pan=pn,rev=.65,v=v,**(dict(art=2.) if i is lyre else {}))
    return p.fin(salle(2.6,3800,7),-19.5)
def grec_combat_doux():  # 5/8 : la pyrrhique, au ralenti (version douce)
    bt=60/200; T=5*64*bt; p=Piste(T,6); V="E5:2 F5:1 G5:2 F5:2 E5:3 D5:2 E5:1 F5:2 E5:5 A5:2 G5:1 F5:2 G5:2 F5:3 E5:2 D5:1 C5:2 B4:5"; Z="E4:1 F4:1 G#4:1 A4:1 B4:1 C5:2 B4:3 A4:1 G#4:1 F4:1 E4:2 E4:5"; V=re.sub(r'(\d):',lambda m:str(int(m[1])-1)+':',V)
    for m in range(64):
        t=m*5*bt; h=hz('E2 E2 F2 E2 A2 G2 F2 E2'.split()[m//2%8])
        for q,v in((0,.36),(2,.2)): p.pose(t+q*bt,tambour(v,54,.9,.12),0,.4)
        for q,k in((0,2),(1,3),(2,4),(3,3),(4,4)): p.pose(t+q*bt+rng.normal(0,.007),lyre(h*k,1.5,.48 if q in(0,2) else .34,br=.56),.3,.35)
        if m%4==0: p.pose(t,choeur(h*2,18*bt,.2,((500,1.),(950,.4)),1.6),0,.8)
    for m,i,x,v in((8,flute,V,.42),(20,lyre,Z,.62),(24,lyre,Z,.62),(32,flute,V,.42),(44,lyre,Z,.6),(48,lyre,Z,.6),(54,flute,V,.38)): melodie(p,i,x,m*5*bt,bt,pan=.15 if i is flute else -.2,rev=.6,v=v,**(dict(art=2.) if i is lyre else {}))
    return p.fin(salle(2.4,3800,8),-19.5)
def grec_enfers():
    bt=60/54; T=84*bt; p=Piste(T,8)
    for k in range(12):
        t=k*7*bt; r='E2 E2 F2 E2 D2 E2 C2 D2 E2 F2 F2 E2'.split()[k]; p.pose(t,choeur(r,7.6*bt,.6,((500,1.),(900,.6),(2600,.08)),2.4),.1,1.); p.pose(t+1,choeur(hz(r)*2,6*bt,.26,((700,1.),(1200,.5)),2.6),-.3,1.)
        for q,j in((0,2),(1.5,3),(3,4),(4.5,3)): p.pose(t+q*bt+rng.normal(0,.03),lyre(hz(r)*j,3.6,.4),.3-.15*q,.8)
    melodie(p,aulos,"B4:3 C5:1 B4:3 A4:2 G4:1 F4:1 E4:6",9*bt,bt,pan=-.2,rev=1.,v=.45); melodie(p,lyre,"E5:2 F5:1 E5:2 D5:1 C5:2 B4:4 E5:2 D5:1 C5:1 B4:1 A4:1 B4:5",34*bt,bt,pan=.1,rev=.9,v=.7,art=2.5); melodie(p,flute,"E4:3 F4:1 G4:2 F4:1 E4:3 D4:2 E4:6",62*bt,bt,pan=.25,rev=1.1,v=.4)
    for t,n in zip((5,13,20,27,31,45,52,57,71,78),'E5 B4 C5 G5 B4 F5 E5 D5 B5 E5'.split()): p.pose(t*bt,cloche(n,6,.2),rng.uniform(-.7,.7),1.1)
    for k in range(12): p.pose(k*7*bt,tambour(.4,46,1.6,.12),0,.7)
    return p.fin(salle(5.0,2900,9),-19.5)
if __name__=='__main__':
    for n in sys.argv[1:]: ecrire(n.replace('_','-'),globals()[n](),boucle=True)
