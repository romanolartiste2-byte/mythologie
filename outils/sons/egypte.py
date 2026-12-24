# Sons de l'Égypte : musiques douces, boss et effets (mêmes outils que musiques.py et ambiances.py).
# Instruments attestés par les tombes et les objets : harpe arquée, luth à long manche, double chalumeau,
# flûte oblique, tambour sur cadre, sistre, claquoirs, mains. Les mélodies antiques sont perdues :
# celles-ci sont inventées pour l'appli, sur des gammes de cinq ou six notes.
# Usage : python3 egypte.py egy_foyer fx_e_hit ...   (écrit les fichiers dans le dossier courant)
import synth
from musiques import *
from ambiances import st, souf, suite
def corde(f,d,v,br,tenue,pince,brill):  # corde pincée en boyau
    f=hz(f); n=int((d+.4)*SR); per=SR/f-(1-br); e=filt(np.r_[rng.standard_normal(int(per)),np.zeros(8)],brill); k=max(1,int(per*pince)); e=e-np.r_[np.zeros(k),e[:-k]]
    y=ks(e*.5,n,per,tenue**(110/f*.6+.4),br)*np.exp(-np.arange(n)/SR/(d*.8)); a=int(.003*SR); y[:a]*=np.linspace(0,1,a); y[-2000:]*=np.linspace(1,0,2000); return y
def harpe(f,d=2.8,v=1.,br=.55):  # harpe arquée : ronde, grave, caisse couverte de peau
    y=corde(f,d,v,br,.9972,.34,1500+2300*v); return filt(y+.5*reso(y,165,3)+.3*reso(y,330,4),5200,o=1)*v*1.05
def luth(f,d=1.4,v=1.,br=.6):  # luth à long manche : plus sec, un peu boisé
    y=corde(f,min(d,1.7),v,br,.9935,.15,2200+2200*v); return filt(y+.55*reso(y,390,3)+.35*reso(y,820,4),4600,o=1)*v*.95
def perle(f,d=2.6,v=1.):  # harmonique de harpe : une goutte claire
    f=hz(f); n=int(d*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*f*t)*np.exp(-t/(d*.24))+.22*np.sin(4*np.pi*f*t)*np.exp(-t/(d*.1))+.06*np.sin(6*np.pi*f*t)*np.exp(-t/(d*.05)))*np.clip(t/.004,0,1)*np.clip((d-t)/.05,0,1)*v*.34
def nay(f,d,v=1.): return filt(flute(f,d,v,souffle=.24),4200)  # flûte oblique, avec du souffle
def chalumeau(f,d,v=1.):  # deux tuyaux parallèles, à peine désaccordés
    f=hz(f); a=aulos(f*1.0018,d,1.); b=aulos(f*.9978,d,1.); return filt(a+.85*b,2300)*env(len(a),.06,.1,.9,.1)*v*.75
def cadre(v=1.,f=82,d=.8,peau=.25):  # tambour sur cadre
    n=int(d*SR); t=np.arange(n)/SR; y=sum(a*np.sin(2*np.pi*np.cumsum(f*r*(1+.35*np.exp(-t/.03)))/SR)*np.exp(-t/(d*q)) for r,a,q in((1,1,.26),(1.59,.45,.15),(2.14,.25,.1),(2.65,.12,.07))); return np.tanh((y+peau*filt(rng.standard_normal(n),[250,2200],'band')*np.exp(-t/.018))*1.2)*np.clip(t/.002,0,1)*v*.72
def sistre(v=1.,d=.4,coups=3):  # tringles de métal, secouées de loin
    n=int(d*SR); y=np.zeros(n)
    for k in range(coups):
        i=int((k*.055+rng.uniform(0,.012))*SR); t=np.arange(n-i)/SR; g=sum(np.sin(2*np.pi*fr*rng.uniform(.98,1.02)*t+rng.random()*6)*np.exp(-t/q) for fr,q in((2350,.07),(3180,.06),(4120,.045),(5300,.03))); y[i:]+=(g*.3+filt(rng.standard_normal(n-i),[2600,6500],'band')*np.exp(-t/.03)*.5)*np.clip(t/.004,0,1)*(1-.22*k)
    return filt(y,5800)*np.clip((d-np.arange(n)/SR)/.04,0,1)*v*.3
def claquoir(v=1.,f=980):  # deux lames d'os ou d'ivoire
    n=int(.14*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*f*t)*np.exp(-t/.018)+.5*np.sin(2*np.pi*f*1.72*t)*np.exp(-t/.011)+.3*filt(rng.standard_normal(n),[700,3200],'band')*np.exp(-t/.006))*np.clip(t/.001,0,1)*v*.4
def mains(v=1.):  # quelques personnes qui frappent des mains
    n=int(.22*SR); y=np.zeros(n)
    for k in range(4): i=int(rng.uniform(0,.018)*SR); t=np.arange(n-i)/SR; c=rng.uniform(800,1500); y[i:]+=filt(rng.standard_normal(n-i),[c*.6,c*1.8],'band')*np.exp(-t/.022)*np.clip(t/.0015,0,1)
    return y*v*.32
VOIX=((380,1.),(760,.5),(2300,.05))
CORDES=(harpe,luth)
def chants(p,bt,liste):
    for t,i,x,v,pn in liste: melodie(p,i,x,t*bt,bt,pan=pn,rev=.7,v=v,**(dict(art=2.) if i in CORDES else {}))
def egy_foyer():  # la maison au bord du Nil, la nuit : harpe et luth
    bt=60/70; T=120*bt; p=Piste(T,6); R='G2 G2 F2 C2 G2 D2 F2 G2'.split()
    A="D4:1.5 C4:.5 D4:1 F4:1 G4:3 F4:1 D4:1 C4:1 A3:1 C4:1 D4:4 F4:1.5 G4:.5 A4:1 G4:1 F4:1 D4:1 C4:2 A3:1 C4:1 D4:1 A3:1 G3:4"
    B="G4:2 A4:1 C5:1 D5:3 C5:1 A4:1.5 G4:.5 F4:1 G4:1 A4:4 C5:2 A4:1 G4:1 A4:1 F4:1 D4:2 F4:1 G4:1 F4:.5 D4:.5 C4:1 D4:1 G4:3"
    for b in range(30):
        t=b*4*bt; h=hz(R[(b-4)%8] if b<28 else 'F2 G2'.split()[b-28])
        for q,k,v in((0,1,.5),(.5,2,.3),(1,3,.32),(2,4,.36),(2.5,4.5,.26),(3,3,.28)): p.pose(t+q*bt+rng.normal(0,.011),harpe(h*k,3.2,v),.3-.1*q,.45)
        if b%2==0: p.pose(t,choeur(h*2,7*bt,.15,VOIX,1.8),0,.8)
        if b>=4: p.pose(t,cadre(.24,76,.9,.1),-.1,.35)
        if b>=12: p.pose(t+2.5*bt,cadre(.12,118,.5,.15),.15,.35)
        if b%4==3: p.pose(t+3*bt,sistre(.1),.5,.7)
    chants(p,bt,((16,luth,A,.62,-.2),(48,nay,B,.36,.2),(80,luth,A,.58,-.2),(80,nay,A,.16,.25)))
    for t,n in zip((2,9,13,45,78,110,114,117),'D5 G5 A5 D5 G5 A5 F5 D5'.split()): p.pose(t*bt,perle(n,2.8,.22),rng.uniform(-.5,.5),1.)
    return p.fin(salle(2.7,3600,31),-19.5)
def egy_voyage_doux():  # la carte : une barque qui descend le fleuve, à la rame (6/8 lent)
    bt=60/160; T=6*48*bt; p=Piste(T,6); R='F2 F2 D2 D2 C2 C2 G2 F2'.split()
    V="A4:3 G4:1 A4:2 C5:4 A4:2 D5:3 C5:1 A4:2 F4:4 G4:2 G4:3 E4:1 G4:2 A4:2 G4:4 D4:2 G4:1 A4:3 F4:6"
    W="C5:3 D5:1 C5:2 F5:4 D5:2 D5:3 C5:1 A4:2 A4:6 G4:3 A4:1 C5:2 E5:2 D5:4 B4:2 A4:1 G4:3 F4:6"
    for m in range(48):
        t=m*6*bt; h=hz(R[(m-4)%8])
        for q,k in enumerate((2,3,4,4.5,4,3)): p.pose(t+q*bt+rng.normal(0,.012),harpe(h*k,2.4,.42 if q==0 else .27),.3 if q%2 else .1,.45)
        if m%2==0: p.pose(t,harpe(h,3.6,.42),-.1,.4)
        if m%4==0: p.pose(t,choeur(h*2,11*bt,.15,VOIX,1.6),0,.9)
        if m>=4: p.pose(t,cadre(.26,72,.9,.1),-.1,.4)
        if m>=12: p.pose(t+3*bt,cadre(.13,108,.5,.15),.1,.4)
        if m>=12 and m%2: p.pose(t+3*bt,claquoir(.1),.4,.6)
        if m%4==2: p.pose(t+3*bt,sistre(.1),-.5,.7)
    chants(p,bt,((24,luth,V,.6,-.2),(72,nay,W,.34,.2),(144,chalumeau,V.replace('5:','4_').replace('4:','3:').replace('4_','4:'),.34,-.2),(192,harpe,W,.6,-.15),(240,nay,V,.33,.2)))
    return p.fin(salle(2.7,3700,32),-19.5)
def egy_combat_doux():  # les portes : on réfléchit, le tambour bat lentement
    bt=60/84; T=128*bt; p=Piste(T,6); R='C2 C2 Eb2 F2 C2 C2 Bb1 C2'.split()
    M="G4:1.5 F4:.5 Eb4:1 F4:1 G4:3 Eb4:1 Bb4:1 G4:1 F4:.5 Eb4:.5 G4:1 F4:4 Eb4:1.5 F4:.5 G4:1 Bb4:1 C5:2 Bb4:1 G4:1 F4:1 G4:.5 F4:.5 D4:1 Bb3:1 C4:4"
    for b in range(32):
        t=b*4*bt; h=hz(R[b%8]); plein=8<=b<16 or b>=24
        for q,v,f in((0,.4,66),(1.5,.2,96),(3,.22,96)): p.pose(t+q*bt+rng.normal(0,.005),cadre(v,f,.9,.12),0,.4)
        for q,k in enumerate((2,3,4,3,2,3,4.5,3)): p.pose(t+q*.5*bt+rng.normal(0,.008),luth(h*k,1.3,.42 if q%4==0 else .3),.35 if q%2 else -.3,.35)
        p.pose(t,harpe(h,3.6,.5),-.1,.35)
        if plein: p.pose(t+2*bt,mains(.12),.3,.5)
        if b%4==0: p.pose(t,choeur(h*2,14*bt,.19,VOIX,1.8),0,.8)
        if b%4==3: p.pose(t+3.5*bt,sistre(.11),.5,.6)
    chants(p,bt,((32,nay,M,.38,.2),(64,harpe,M,.62,-.15),(96,chalumeau,re.sub(r'(\d):',lambda m:str(int(m[1])-1)+':',M),.36,.15)))
    return p.fin(salle(2.5,3700,33),-19.5)
def egy_tombe():  # les pages de révision : une chambre peinte, fraîche et calme
    bt=60/52; T=80*bt; p=Piste(T,8); R='A2 A2 G2 C2 A2 D2 C2 G2 E2 A2'.split()
    for k,r in enumerate(R):
        t=k*8*bt; h=hz(r); p.pose(t,choeur(h,8*bt,.5,((330,1.),(660,.45),(2300,.03)),2.4),-.1,.9); p.pose(t+1,choeur(h*1.5,6.5*bt,.2,((400,1.),(760,.35)),2.8),.3,.9)
        for q,j in((0,1),(1.5,2),(3,3),(4,4),(5.5,4.5),(6.5,3)): p.pose(t+q*bt+rng.normal(0,.025),harpe(h*j,4.,.42 if q==0 else .3),.35-.12*q,.8)
        p.pose(t,cadre(.32,58,1.5,.08),0,.7); p.pose(t+4*bt,cadre(.18,58,1.4,.08),0,.7)
        if k%3==2: p.pose(t+7*bt,sistre(.09,.5,4),rng.uniform(-.6,.6),1.1)
    melodie(p,nay,"E4:3 D4:1 C4:2 A3:4 -:2 C4:2 D4:2 E4:2 G4:3 E4:7",9*bt,bt,pan=-.25,rev=1.1,v=.38); melodie(p,harpe,"A4:2 G4:1 E4:3 D4:2 C4:2 D4:1 E4:5 G4:2 E4:1 D4:1 C4:1 D4:3",40*bt,bt,pan=.15,rev=.9,v=.55,art=2.6); melodie(p,nay,"B3:2 D4:2 E4:4 D4:1 C4:1 A3:6",64*bt,bt,pan=.25,rev=1.1,v=.36)
    for t,n in zip((3,6,30,35,38,58,62,69,76),'E5 A4 D5 G5 E5 C5 A5 E5 D5'.split()): p.pose(t*bt,perle(n,3.6,.24),rng.uniform(-.6,.6),1.1)
    return p.fin(salle(4.6,2800,34),-19.5)
def egy_boss():  # 12/8 : tambours sur cadre, mains, double chalumeau
    bt=60/312; T=12*40*bt; p=Piste(T,6); R='G2 G2 F2 G2 C2 C2 D2 G2'.split()
    M="D4:3 F4:2 G4:1 G4:3 F4:3 D4:2 C4:1 Bb3:3 C4:2 D4:1 D4:3 F4:3 G4:2 A4:1 C5:3 A4:3 G4:9 -:3"; N="C5:3 Bb4:2 A4:1 G4:3 C5:3 D5:3 C5:2 Bb4:1 G4:6 A4:3 F4:2 A4:1 D5:3 C5:3 Bb4:2 A4:1 G4:9"
    for b in range(40):
        t=b*12*bt; h=hz(R[b%8]); fort=16<=b<24 or b>=32
        for q,v,f in((0,.85,58),(3,.5,84),(5,.36,84),(6,.7,58),(9,.5,84),(11,.4,84)): p.pose(t+q*bt+rng.normal(0,.004),cadre(v*(1 if fort else .75),f,.9,.35),-.1 if f<60 else .15,.3)
        for q in((3,9) if b>=8 else ()): p.pose(t+q*bt,mains(.42 if fort else .22),.35,.35)
        if fort:
            for q in(2,5,8,11): p.pose(t+q*bt,claquoir(.2),-.4,.25)
        for q in((0,6) if fort else (6,)): p.pose(t+q*bt,sistre(.24),.45,.35)
        for q,k in enumerate((2,2,3,4,3,2,2,3,4,4.5,4,3)): p.pose(t+q*bt+rng.normal(0,.004),luth(h*k,.8,.6 if q%3==0 else .38),-.3,.25)
        for q in(0,6): p.pose(t+q*bt,harpe(h,1.6,.8),0,.25)
        if b%2==0: p.pose(t,choeur(h*2,22*bt,.36 if fort else .22,((420,1.),(850,.55),(2400,.06)),.6),0,.7)
    chants(p,bt,((96,luth,M,.9,.1),(144,luth,N,.9,.1),(192,chalumeau,M,.66,.15),(240,chalumeau,N,.66,.15),(288,nay,M,.46,.2),(336,nay,N,.46,.2),(384,chalumeau,M,.66,.15),(432,chalumeau,N,.66,.15),(384,luth,M,.6,-.2),(432,luth,N,.6,-.2)))
    return p.fin(salle(2.0,3700,35),-17.5)
def fx_e_triomphe():
    p=Piste(6.2,2.5); bt=.24
    for q,v in((0,.7),(1.5,.5),(2,.6),(3,.6),(4,.8),(5.5,.55),(6,.8),(7,.6),(8,1.1)): p.pose(q*bt,cadre(v,60,1.1,.35),0,.4); p.pose(q*bt,mains(.45*v),.3,.4)
    for x,v,pn in(("G4:1.5 A4:.5 C5:1 A4:1 C5:1.5 D5:.5 C5:1 D5:1 G5:7",.8,-.15),("D4:1.5 D4:.5 G4:1 D4:1 G4:1.5 A4:.5 G4:1 A4:1 D5:7",.65,.2)): melodie(p,chalumeau,x,0,bt,pan=pn,rev=.7,v=v); melodie(p,harpe,x,0,bt,pan=-pn,rev=.7,v=v,art=2.)
    for a in('G2','G3','D4'): p.pose(8*bt,choeur(a,2.2,.55,((480,1.),(920,.7),(2500,.1)),.25),0,.9)
    for k,c in enumerate('G4 A4 C5 D5 G5 A5 D6'.split()): p.pose(8*bt+k*.09,harpe(c,2.4,.6),-.5+k*.16,.7)
    for k in range(5): p.pose((8+k*1.5)*bt,sistre(.4-.06*k),.4,.6)
    y=p.fin(salle(2.4,4000,36),-16); y[:,-int(1.2*SR):]*=np.linspace(1,0,int(1.2*SR)); return y
def chacal(v=1.):  # un chacal au loin, dans le désert
    n=int(1.15*SR); t=np.arange(n)/SR; f=np.interp(t,(0,.22,.6,1.15),(430,640,610,470))*(1+.008*np.sin(2*np.pi*6*t)); ph=2*np.pi*np.cumsum(f)/SR; return filt(np.sin(ph)+.35*np.sin(2*ph)+.14*np.sin(3*ph)+.12*filt(rng.standard_normal(n),[500,1500],'band'),2200)*env(n,.1,.2,.85,.45)*v*.5
SFXE=dict(
 hit=lambda:st((0,luth('D4',.7,1.),0),(0,claquoir(.8),.2),(0,cadre(.6,115,.4,.4),-.1)),
 crit=lambda:st((0,souf(.14,800,2600,.6),-.3),(.1,sistre(1.1,.5,4),.2),(.1,mains(.9),-.1),(.1,luth('A4',1,.9),.2),(.17,luth('D5',1,.9),-.2),(.1,cadre(1.,68,.7,.6),0)),
 faux=lambda:st((0,harpe('D3',.5,.9),-.1),(.03,harpe('Eb3',.5,.8),.1),(0,cadre(.7,62,.5,.2),0)),
 clic=lambda:st((0,claquoir(.8,1250),0),rev=.1),
 victoire=lambda:st(*suite(harpe,['D4','G4','A4','C5','D5','G5'],.09,.9),(.55,chalumeau('D5',1.2,.9),.2),(.55,chalumeau('G4',1.2,.9),-.2),(.55,harpe('G2',1.6,1.),0),(.55,sistre(.6,.5,4),.3),(.55,mains(.6),-.2),rev=.5),
 niveau=lambda:st(*suite(harpe,['F4','G4','A4','C5','D5','F5'],.075,.9),*suite(perle,['A5','C6'],.3,.5,d=2),(.4,choeur('F3',1.3,1.,((480,1.),(920,.6)),.3),0),(.4,sistre(.5,.6,5),.2),(0,cadre(.6,70,.9,.2),0),rev=.7),
 succes=lambda:st(*suite(harpe,['D5','G5','A5'],.11,1.),(.22,perle('D6',1.5,.4),.3),(.22,sistre(.25),-.2),rev=.5),
 defaite=lambda:st((0,nay('C5',.6,1.),-.1),(.6,nay('A4',.6,1.),.1),(1.2,nay('D4',1.5,1.),0),(1.2,harpe('D2',1.8,.8),0),(1.2,cadre(.7,58,1.,.15),0),rev=.8),
 decouvre=lambda:st(*suite(harpe,['F4','G4','C5','D5','G5'],.06,.8),(.32,perle('C6',2.3,.45),.3),(.3,sistre(.35,.6,5),-.3),(0,souf(.8,300,1500,.25),0),rev=.9),
 gong=lambda:st((0,cadre(.9,60,.8,.5),0),(.2,cadre(.6,88,.6,.4),.2),(.4,cadre(1.1,56,1.2,.5),0),(.4,chalumeau('G3',1.2,1.1),-.2),(.4,chalumeau('D4',1.2,1.),.2),(.4,sistre(.8,.6,5),.3),rev=.7),
 bete=lambda:st((0,chacal(),.3),(.75,chacal(.4),-.3),rev=.8))
def semence(n): synth.rng.bit_generator.state=np.random.default_rng(sum(map(ord,n))).bit_generator.state  # chaque son se refait à l'identique, seul ou en groupe
if __name__=='__main__':
    for n in sys.argv[1:]:
        semence(n); fx=n.startswith('fx_e_')
        ecrire(n.replace('_','-'),SFXE[n[5:]]() if fx and n[5:] in SFXE else globals()[n](),'96k' if not fx or n=='fx_e_triomphe' else '80k',boucle=not fx)
