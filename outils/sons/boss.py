# Musiques de boss et fanfares de victoire (mêmes instruments que musiques.py, plus tendues).
from musiques import *
def nord_boss():  # tambours de guerre, corde frottée et choeur grave
    bt=60/126; T=128*bt; p=Piste(T,6); R='D2 D2 F2 C2 D2 D2 Bb1 C2'.split()
    M="D4:1.5 D4:.5 F4:1 E4:1 D4:1.5 C4:.5 A3:2 D4:1 F4:1 G4:1 A4:1 G4:.5 F4:.5 E4:1 D4:2"; N="A4:1.5 A4:.5 C5:1 A4:1 G4:1.5 F4:.5 E4:2 F4:1 G4:.5 F4:.5 E4:1 C4:1 D4:4"
    for b in range(32):
        t=b*4*bt; r=R[b%8]; h=hz(r); fort=8<=b<16 or b>=20
        for q,v in((0,.85),(1.5,.5),(2,.7),(3,.45),(3.5,.4)): p.pose(t+q*bt+rng.normal(0,.004),tambour(v*(1 if fort else .75),50 if q in(0,2) else 66,1.,.4),0,.3)
        if fort:
            for q in range(8): p.pose(t+q*.5*bt,chaine(.32 if q%2 else .16),.4 if q%2 else -.4,.15)
        for q in range(8): p.pose(t+q*.5*bt+rng.normal(0,.004),archet(h*(2 if q in(0,3,6) else 1),.42*bt,.5,vib=.001,rug=.09,som=1500),-.25,.2)
        if b%2==0: p.pose(t,choeur(h*2,7*bt,.42 if fort else .26,((420,1.),(850,.6)),.5),0,.7)
        if b in(8,16,20,28): p.pose(t,cor(r.replace('2','3').replace('1','2'),3.5*bt,.9),.2,.7)
    for t0,i,x,v,pn in((16,archet,M,.62,-.1),(32,archet,M,.72,-.1),(48,archet,N,.7,.1),(64,flute,M,.4,.2),(80,archet,N,.72,-.1),(96,archet,M,.72,.1),(112,cor,N,.75,.1)): melodie(p,i,x,t0*bt,bt,pan=pn,rev=.5,v=v,**(dict(som=2100) if i is archet else {}))
    return p.fin(salle(2.0,3600,13),-17.5)
def grec_boss():  # 7/8 (3+2+2) rapide : aulos, lyre et tambours, mode phrygien
    bt=60/290; T=7*64*bt; p=Piste(T,6); R='E2 E2 F2 E2 A2 G2 F2 E2'.split()
    V="E5:3 F5:2 G5:2 F5:3 E5:2 D5:2 E5:3 C5:2 D5:2 E5:7"; W="A5:3 G5:2 F5:2 G5:3 F5:2 E5:2 F5:2 E5:1 D5:2 C5:2 E5:7"; Z="E4:1 F4:1 G#4:1 A4:2 B4:2 C5:3 B4:2 A4:2 G#4:3 F4:2 G#4:2 E4:7"
    for m in range(64):
        t=m*7*bt; h=hz(R[m//2%8]); fort=16<=m<32 or m>=40
        for q,v,f in((0,.8,52),(3,.55,64),(5,.5,64)): p.pose(t+q*bt+rng.normal(0,.004),tambour(v*(1 if fort else .7),f,.8,.45),0,.3)
        if fort:
            for q in(1,2,4,6): p.pose(t+q*bt,tambour(.24,118,.3,.6),.35,.2); 
            for q in(0,3,5): p.pose(t+q*bt,cliq(.35),-.35,.25)
        for q,k in enumerate((2,3,4,3,2,4,3)): p.pose(t+q*bt+rng.normal(0,.004),lyre(h*k,.9,.62 if q in(0,3,5) else .42,br=.66),-.3,.25)
        if m%4==0: p.pose(t,choeur(h*2,22*bt,.36 if fort else .2,((500,1.),(950,.6)),.6),0,.7)
        if m%16==0 and m: p.pose(t,cor(h*2,10*bt,.9),.2,.7)
    for m,i,x,v in((8,lyre,Z,.8),(12,lyre,Z,.8),(16,aulos,V,.85),(20,aulos,W,.85),(24,aulos,V,.85),(28,aulos,W,.85),(32,lyre,Z,.8),(36,flute,V,.42),(40,aulos,W,.85),(44,aulos,V,.85),(48,lyre,Z,.85),(52,aulos,V,.85),(56,aulos,W,.85),(60,aulos,V,.8)): melodie(p,i,x,m*7*bt,bt,pan=.15,rev=.5,v=v,**(dict(art=1.6) if i is lyre else {}))
    return p.fin(salle(1.9,4000,14),-17.5)
def fanfare(notes,basse,instr,seed,cloches):
    p=Piste(6.2,2.5); bt=.24
    for q,v in((0,.7),(.5,.5),(1,.6),(2,.8),(4,1.),(4.5,.6),(5,.7),(6,.9),(8,1.15)): p.pose(q*bt,tambour(v,50,1.2,.4),0,.4)
    for x,v,pn in notes: melodie(p,instr,x,0,bt,pan=pn,rev=.7,v=v)
    for a in basse: p.pose(8*bt,choeur(a,2.2,.55,((500,1.),(950,.7),(2600,.15)),.25),0,.9)
    for k,c in enumerate(cloches): p.pose(8*bt+k*.11,cloche(c,3,.34),-.5+k*.25,.7)
    y=p.fin(salle(2.4,4200,seed),-16); y[:,-int(1.2*SR):]*=np.linspace(1,0,int(1.2*SR)); return y
def fx_n_triomphe(): return fanfare([("D4:1 D4:.5 D4:.5 F4:1 A4:1 G4:1 A4:1 C5:2 D5:8",1.,-.15),("A3:1 A3:.5 A3:.5 C4:1 F4:1 E4:1 F4:1 G4:2 A4:8",.8,.2)],['D2','D3','A3'],cor,15,'D5 A5 D6 F#6 A6'.split())
def fx_g_triomphe(): return fanfare([("E4:1 E4:.5 E4:.5 A4:1 C#5:1 B4:1 C#5:1 D5:2 E5:8",1.,-.15),("C#4:1 C#4:.5 C#4:.5 E4:1 A4:1 G#4:1 A4:1 B4:2 C#5:8",.8,.2)],['A2','A3','E3'],cor,16,'A5 C#6 E6 A6 C#7'.split())
if __name__=='__main__':
    for n in sys.argv[1:]: ecrire(n.replace('_','-'),globals()[n](),'96k',boucle=not n.startswith('fx'))
