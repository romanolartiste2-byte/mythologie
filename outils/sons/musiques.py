import sys,subprocess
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
def nord_voyage():  # la carte : départ des langskips
    bt=60/92; T=128*bt; p=Piste(T); C1="D4:1 D4:.5 E4:.5 F4:1 A4:1 G4:1.5 F4:.5 E4:2 F4:1 F4:.5 G4:.5 A4:1 C5:1 A4:4"; C2="D5:1.5 C5:.5 A4:1 G4:1 F4:1 G4:.5 F4:.5 E4:2 C4:1 D4:.5 E4:.5 F4:1 E4:1 D4:4"
    for b in range(32):
        t=b*4*bt
        for q,v,f in((0,.8,55),(1.5,.45,66),(2,.62,58),(3,.4,70),(3.5,.42,70)): 
            if b>=4 or q in(0,2): p.pose((b*4+q)*bt,tambour(v*(.8 if b<8 else 1),f,.8,.45),(-.2 if f<60 else .25),.28)
        if b>=8:
            for q in range(8): p.pose((b*4+q*.5)*bt,chaine(.22 if q%2 else .34),.45,.2)
        r='D2 D2 F2 C2 D2 D2 C2 D2'.split()[b%8]; p.pose(t,archet(r,4*bt,.75,vib=.001,som=1500),-.3,.3); p.pose(t,archet(hz(r)*1.5,4*bt,.45,vib=.001,som=1500),.3,.3)
        if b>=16 or b<4: p.pose(t,choeur(hz(r)*2,4*bt,.42,a=.6),0,.6)
        for q in range(8): p.pose((b*4+q*.5)*bt+rng.normal(0,.006),lyre(hz(r)*([2,3,4,3,2,3,4.7568,4][q] if q!=6 else 4),1.1,.42 if q%2 else .55),.4,.25)
    melodie(p,archet,C1,16*bt,bt,pan=-.1,rev=.45,v=.7); melodie(p,archet,C2,32*bt,bt,pan=-.1,rev=.45,v=.7)
    melodie(p,flute,C1,64*bt,bt,pan=.22,rev=.6,v=.45); melodie(p,archet,C1,64*bt,bt,pan=-.2,rev=.45,v=.5); melodie(p,archet,C2,80*bt,bt,pan=-.1,rev=.45,v=.72); melodie(p,flute,C2,80*bt,bt,pan=.22,rev=.6,v=.4)
    for t,n in((0,'D3'),(4,'A3'),(8,'D3'),(12,'A3'),(48,'D3'),(52,'F3'),(56,'A3'),(60,'D4'),(100,'D3'),(104,'A3'),(112,'D4'),(116,'A3')): p.pose(t*bt,cor(n,3.4*bt,.85),.1,.7)
    return p.fin(salle(2.2,4200,2),-17)
def nord_combat():
    bt=60/132; T=128*bt; p=Piste(T); R="D4:.5 D4:.5 F4:.5 D4:.5 G4:.5 F4:.5 E4:.5 C4:.5"; M="D5:1 C5:.5 A4:.5 C5:1 A4:.5 G4:.5 F4:1 G4:.5 A4:.5 G4:1 E4:1 D5:1 E5:.5 F5:.5 E5:1 C5:1 D5:3 A4:1"
    for b in range(32):
        for q,v,f in((0,1,50),(.75,.5,62),(1.5,.7,54),(2,.9,50),(2.5,.4,75),(3,.6,62),(3.5,.55,75)): p.pose((b*4+q)*bt,tambour(v,f,.55,.7),(-.25 if q%1 else .15),.22)
        for q in range(8): p.pose((b*4+q*.5)*bt,chaine(.42 if q%2==0 else .24,.1),.5 if q%2 else -.5,.15)
        r='D2 D2 C2 C2 F2 G2 D2 D2'.split()[b%8]
        for q in range(8): p.pose((b*4+q*.5)*bt,archet(r if q%4!=3 else hz(r)*1.5,.42*bt,.95,vib=0,rug=.12,som=2200),-.25,.2)
        if b%2==0: p.pose(b*4*bt,choeur(hz(r)*2,7*bt,.55,((520,1.),(1000,.7),(2600,.15)),.15),0,.5)
        if b%4==3: p.pose((b*4+3)*bt,tambour(.9,90,.35,1.1),.3,.3); p.pose((b*4+3.5)*bt,tambour(1,80,.35,1.1),-.3,.3)
    for s in(4,6): melodie(p,archet,' '.join([R]*2),s*8*bt/2*1,bt,pan=.2,rev=.3,v=.7,vib=0)
    for s in(32,80): melodie(p,archet,M,s*bt,bt,pan=.05,rev=.4,v=.85); melodie(p,cor,M.replace('5:','4:') ,s*bt,bt,pan=-.2,rev=.5,v=.6)
    for s in(48,64,96,112): melodie(p,archet,' '.join([R]*4),s*bt,bt,pan=.25,rev=.3,v=.62,vib=0)
    for t,n in((0,'D3'),(4,'D3'),(8,'A3'),(12,'F3'),(64,'D3'),(68,'F3'),(72,'G3'),(76,'A3')): p.pose(t*bt,cor(n,3.6*bt,1),-.1,.6)
    return p.fin(salle(1.6,5000,3),-15.5)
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
def grec_foyer():  # d'après l'épitaphe de Seikilos (Ier-IIe siècle), la plus ancienne mélodie complète connue
    bt=60/132; T=48*4*bt; p=Piste(T); S=' '.join((S1,S2,S3,S4))
    for c in range(4):
        t0=c*48*bt
        if c in(0,2,3): melodie(p,lyre,S,t0,bt*1,pan=-.15,rev=.35,v=.85,art=2.2)
        if c in(1,3): melodie(p,flute,S,t0,bt,pan=.2,rev=.6,v=.36)
        for m in range(16):
            r=['A2','A2','G2','A2'][m//2%4] if m%8<6 else 'E2'; h=hz(r)
            for q,k in((0,2),(2,3),(3,4),(5,3)): p.pose(t0+(m*3+q)*bt/1 if 0 else t0+(m*3+q*.5)*bt+rng.normal(0,.008),lyre(h*k/1,1.8,.34 if q else .5),.35,.35)
            if c>0 and m%2==0: p.pose(t0+m*3*bt,tambour(.28,88,.5,.35),.1,.3); p.pose(t0+(m*3+4)*bt,tambour(.16,130,.3,.5),-.1,.3)
            if c==3 and m%2: p.pose(t0+(m*3+2)*bt,cliq(.35),.5,.3)
    return p.fin(salle(1.9,5200,6),-19)
def grec_voyage():  # 7/8 : la mer Égée
    bt=60/208; T=7*56*bt/1; p=Piste(T)
    V="E5:3 F5:2 E5:2 D5:3 C5:2 B4:2 C5:3 D5:2 E5:2 B4:7"; W="A4:3 B4:2 C5:2 D5:3 E5:2 F5:2 E5:3 D5:2 C5:2 E5:7"; X_="G5:3 F5:2 E5:2 F5:3 E5:2 D5:2 E5:2 D5:1 C5:2 B4:2 E5:7"
    for m in range(56):
        t=m*7*bt; r='E2 E2 F2 E2 A2 A2 D2 E2'.split()[(m//1)%8]; h=hz(r)
        for q,k in((0,2),(1,3),(2,4),(3,3),(4,4),(5,3),(6,4)): p.pose(t+q*bt+rng.normal(0,.005),lyre(h*k,1.2,.55 if q in(0,3,5) else .36),.3,.25)
        if m>=8:
            for q,v,f in((0,.62,72),(3,.42,100),(5,.42,100)): p.pose(t+q*bt,tambour(v,f,.5,.6),-.15,.25)
            for q in(1,2,4,6): p.pose(t+q*bt,chaine(.2,.08),.5,.2)
        if m>=24:
            for q in(2,6): p.pose(t+q*bt,cliq(.4,2500),-.5,.25)
        if m%8==0 and m>=16: p.pose(t,choeur('E3',26*bt,.3,((600,1.),(1100,.6)),1),0,.7)
    for m,i,x,v,pn in((8,lyre,V,.9,-.2),(12,lyre,W,.9,-.2),(16,aulos,V,.75,.15),(20,aulos,W,.75,.15),(24,aulos,X_,.8,.15),(28,aulos,V,.75,.15),(36,flute,W,.45,.2),(40,aulos,X_,.8,.1),(40,lyre,X_,.7,-.3),(44,aulos,V,.8,.1),(44,flute,V,.35,-.2),(48,lyre,W,.9,-.2),(52,lyre,V,.8,-.2)): melodie(p,i,x,m*7*bt,bt,pan=pn,rev=.4,v=v,**(dict(art=1.6) if i is lyre else {}))
    return p.fin(salle(1.8,5200,7),-17)
def grec_combat():  # 5/8 : pyrrhique, la danse en armes
    bt=60/276; T=5*96*bt; p=Piste(T); V="E5:2 F5:1 G5:2 F5:2 E5:3 D5:2 E5:1 F5:2 E5:5 A5:2 G5:1 F5:2 G5:2 F5:3 E5:2 D5:1 C5:2 B4:5"; Z="E4:1 F4:1 G#4:1 A4:1 B4:1 C5:2 B4:3 A4:1 G#4:1 F4:1 E4:2 E4:5"
    for m in range(96):
        t=m*5*bt; h=hz('E2 E2 F2 E2 A2 G2 F2 E2'.split()[m//2%8])
        for q,v,f in((0,1,58),(2,.75,74),(3,.5,110),(4,.35,110)): p.pose(t+q*bt,tambour(v,f,.42,.8),(-.2 if q==0 else .25),.2)
        for q in(0,2,3): p.pose(t+q*bt,chaine(.36,.09),-.5,.15); p.pose(t+q*bt,cliq(.34,2100+300*q),.5,.2)
        for q,k in((0,2),(1,2),(2,3),(3,4),(4,3)): p.pose(t+q*bt,lyre(h*k,.7,.65),.3,.18)
        if m%4==0: p.pose(t,choeur(h*2,18*bt,.4,((650,1.),(1150,.6)),.2),0,.5)
        if m%16 in(0,2): p.pose(t,cor(['E3','B3'][m%16//2],9*bt,1),-.1,.5)
    for m,i,x in((8,aulos,V),(16,aulos,V),(28,aulos,Z),(32,aulos,Z),(40,aulos,V),(40,flute,V),(52,aulos,Z),(56,aulos,Z),(64,aulos,V),(72,aulos,V),(72,flute,V),(84,aulos,Z),(88,aulos,Z)): melodie(p,i,x,m*5*bt,bt,pan=.1 if i is aulos else -.2,rev=.35,v=.95 if i is aulos else .4)
    return p.fin(salle(1.4,5600,8),-15.5)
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
