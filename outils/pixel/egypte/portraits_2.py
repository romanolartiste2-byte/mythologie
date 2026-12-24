"""portraits egyptiens, lot 2. python3 portraits_2.py [ids] : exporte ; python3 portraits_2.py --vue fichier.png [ids] : planche
Pieces nouvelles : profil humain a l'egyptienne (oeil de face), betes de profil (belier, lionne, taureau, ane, cheval), oiseaux entiers, serpent de face."""
import sys
from tetes import *
def pret(s): return s,s.c.copy()
def fin(s,a,**k): b=s.c[:,-6:].copy();lisere(s,a,**k);s.c[:,-6:]=b;return s
def nu(r,x=42,y=40,ton=1.,ec=2.6):
    s=Toile(W,H);s.a[:]=True;s.pose(yy>-1,r,np.clip(ton+ec*np.clip(1-np.hypot((xx-x)/52,(yy-y)/48),0,1)+BB*.9,1,5),0);return s
# ================================================================= profil humain
def profil(s,x,y,k=1,sx=1,peau='cuivre',iris='brunf',fard='turquoise',levres='cornaline',nez=0,busque=0,menton=0,lev=0,front=0,age=0,barbe=None,sourcil=1,eh=1,boucle=None):
    """visage de profil, oeil dessine de face comme sur les reliefs ; +X vers le nez"""
    X,Y,F=loc(x,y,k,sx);n=R['noir'][0];g=(xx-x)/k
    P=[(-7,-17.4),(1,-18.4),(7.6,-15.6),(10.4+front,-10.6),(10.8+front,-6.6),(10,-3.8),(11.6+busque,-1),(13.4+busque*.9+nez*.7,1.6),(15.2+nez,4),(14.6+nez,5.5),(11.6,6),(11.6,7),(13.2+lev,8.2),(12.8+lev,9.4),(11.3,9.9),(12.6+lev,11),(12+lev*.6,12.5),(10.4,13.5),(11.2+menton,15.4),(10.2+menton,17.6),(7,18.6),(1,15.8),(-5,10.6),(-9,6),(-12,-2),(-11.4,-12)]
    m=f(s,F(P),peau,8*k,2.75,3.6)
    module(s,m&ell(X,Y,5.4,7,3.2,2.6),peau,.7);module(s,m&(X<3.4)&(Y>10.4)&(Y>13-.55*X),peau,-.8);module(s,m&ell(X,Y,5.6,-11.6,4,2.6),peau,.6)
    pli(s,F([(11,3),(10.2,4.6),(11.2,5.8)]),peau,.6*k,1.2);s.pose(m&ell(X,Y,12.6+nez*.5,5.3,.9,.45),peau,.6,0)
    L=[tuple(int(a*.7+b*.3) for a,b in zip(p,q)) for p,q in zip(R[levres],R[peau])];b=np.clip((X-6.6)/3,0,1)
    s.pose(m&(X>6.8)&(Y>9.7-1.9*b**.8)&(Y<=9.8),L,2.7,0);s.pose(m&(X>7.2)&(Y>9.8)&(Y<9.8+2.4*b**.7),L,3.8,0);s.c[m&(X>6)&(np.abs(Y-9.8+.12*(9-X)*0)<.3)]=R[peau][0]
    if age: pli(s,F([(9.8,6),(7.4,8.4),(6.6,11.6)]),peau,.6*k,1.2*age);pli(s,F([(1.6,3.4),(4,4.6),(7,4)]),peau,.5*k,age)
    u=(X-5.4)/4;b=np.clip(1-np.abs(u)**2,0,1);ht=-1.9*eh*b**.7-.8;bs=1.35*eh*b**.8-.8
    if fard: s.pose(m&(np.abs(u)<1.1)&(Y<ht)&(Y>ht-2),fard,3.3,0)
    o=(np.abs(u)<1)&(Y>ht)&(Y<bs)
    if FERME[0]: s.pose(o,fard or peau,3.8,0);s.c[(np.abs(u)<1)&(Y>bs-.5)&(Y<bs+.5)]=n
    else:
        s.pose(o,'lin',4.7,0);ci=np.hypot(X-6,Y+.9);s.pose(o&(ci<1.8),iris,3+1.5*(Y>-.7),0);s.c[o&(ci<.95)]=n;s.px([x+sx*6*k-.8*k],[y-1.7*k],R['lin'][6],2)
    s.c[(np.abs(u)<1.05)&(Y<=ht+.25)&(Y>ht-.7)&m]=n;s.c[(np.abs(u)<1)&(Y>=bs-.05)&(Y<bs+.5)&m]=n;s.c[(X<1.9)&(X>-3.6)&(np.abs(Y+.7-.03*(1.9-X))<.72-.05*(1.9-X))]=n
    s.c[m&(X<9.9)&(X>-3)&(np.abs(Y+5.9-.07*(X-5)**2*.55)<(.45+.055*(X+3))*sourcil*.8)]=n
    if barbe:
        r,c=barbe;s.ligne(spl(F([(8.4,17.4),(2,14),(-3.4,4)]),20),R[r][1],1)
        Q=spl(F([(8.8,17.6),(9.2,24),(10+c*1.6,30),(11+c*5,33-c)]),50);t=np.full(SH,-1.);q=np.zeros(SH,bool)
        for i,a in enumerate(Q): e=np.hypot(xx-a[0],yy-a[1])<(2.7-.9*(i/50)**2)*k;q|=e;t[e]=i
        s.pose(q,r,s.vol(q,2.5*k,amb=2.6)-1.2*((t/5)%1<.28),1)
    return m
def oreille_p(s,x,y,k,sx,peau,boucle=None):
    X,Y,F=loc(x,y,k,sx);f(s,F([(-2.4,-3.4),(-4.6,-5),(-7,-3.6),(-7,.4),(-4.6,4.4),(-2.8,3.4)]),peau,2*k,2.7);s.ligne(spl(F([(-3.4,-2.8),(-5.4,-3),(-5.4,0),(-3.8,1.6)]),12),R[peau][1],1)
    if boucle: disque_(s,*F([(-4,6.8)])[0],2.4*k,boucle,2.8)
def perruque_p(s,x,y,k=1,sx=1,r='jais',st='longue',bout='or',tresse=0,b=31):
    """longue : retombe dans le dos et sur la poitrine ; courte : s'arrete a la nuque"""
    X,Y,F=loc(x,y,k,sx)
    P=[(10.6,-9.6),(4,-8.6),(-.6,-5.6),(-1.4,1),(-1,8),(2.4,15),(3.6,b),(-17,b),(-18,10),(-17,-8),(-10.6,-19),(0,-22.4),(7.6,-19.6),(10.8,-14)] if st=='longue' else [(10.6,-9.6),(4,-8.6),(-.6,-6),(-2,-2),(-2.6,4),(-5,8),(-12,9),(-15.6,5),(-15.4,-8),(-9.6,-18.6),(0,-21.4),(7.6,-18.8),(10.8,-14)]
    m=s.masque(F(P));t=s.vol(m,6*k,amb=2.3,force=4);A=np.arctan2(X+2,-(Y-4))*13;g=np.where(Y<-2,A,X+.04*Y*Y*(Y<8)*0);p=2.6 if tresse else 1.8;w=(g/p)%1
    if st!='longue':
        v=np.hypot(X+2,(Y+3))/2.5;a=np.arctan2(X+2,-(Y+3))*np.floor(v)*1.05+.5*np.floor(v);t=t+.9*(np.hypot(a%1-.45,v%1-.45)<.34)-1*(v%1<.18)
    elif tresse: v=(Y+.5*np.floor(g/p))/2.2%1;t=t-1.2*(w<.16)+.8*(np.hypot(w-.45,v-.45)<.28)-.7*(v<.16)
    else: t=t-1.1*(w<.3)+.6*((w>.45)&(w<.72))
    s.pose(m,r,t,1)
    if bout and st=='longue': q=m&(Y>b-7)&(Y<b-1.5);s.pose(q&(np.abs(((Y-b)/2.75)%1-.5)<.33),bout,3.4-.05*X*sx,0)
    return m
def buste_profil(s,x=42,y=52,k=.88,sx=1,peau='cuivre',perr=('longue','jais',0),tenue=None,rangs=RANGS,perles='turquoise',l=30,boucle=None,couronne=None,bout='or',oreille=1,**kw):
    """epaules de face, tete de profil : la convention des reliefs"""
    torse(s,x,y,k,peau,l,tenue,cou=0);X,Y,F=loc(x,y,k,sx);f(s,F([(-9,3),(-8.6,16),(-9.6,27),(8.6,27),(6.4,18),(5.4,10)]),peau,6*k,2.2,3.4)
    if rangs: collier(s,x,y,k,rangs,perles=perles)
    profil(s,x,y,k,sx,peau,**kw)
    if perr: perruque_p(s,x,y,k,sx,perr[1],perr[0],bout,perr[2] if len(perr)>2 else 0)
    if oreille: oreille_p(s,x,y,k,sx,peau,boucle)
    if couronne: couronne(s)
def bandeau_p(s,x,y,k,sx,r='or',e=2.4,ruban_=None):
    X,Y,F=loc(x,y,k,sx)
    if ruban_: [s.meche(*F([(-14.6,-6),(-19-2*i,0),(-18-4*i,11+3*i)]),3*k,1.8,ruban_,3) for i in(0,1)]
    m=(X<11.4)&(X>-16)&(np.abs(Y+11-.35*np.clip(-X-2,0,20)*.9)<e/2);s.pose(m,r,3.8-.07*X*sx,1)
def coiffe_vautour_p(s,x,y,k=1,sx=1):
    """depouille de vautour de profil : aile sur la tempe, queue dans la nuque, tete au front"""
    X,Y,F=loc(x,y,k,sx);m=s.masque(F([(11.4,-9.4),(5,-9),(0,-6.6),(1,3),(3.6,12),(.4,18.6),(-5,14),(-9,6),(-14,4),(-20,8),(-22,2),(-17.6,-8),(-10.6,-20),(0,-23.4),(8,-20.4),(11.6,-14)]))
    t=s.vol(m,5*k,amb=2.6);D=np.hypot(X-4,(Y+16)*.92);n=np.floor(D/3.3).astype(int);A=np.arctan2(Y+16,X-4);w=(A*(n+1.)*1.35+.5*(n%2))%1;v=(D/3.3)%1;s.pose(m,'or',t,1)
    for i,c in enumerate(('or','lapis','turquoise','cornaline')): s.pose(m&(n%4==i),c,t-1.4*(w<.18)-1.1*(v>.84)+.5*(v<.3),0)
    f(s,F([(8,-12),(9.6,-18),(13,-19.4),(16,-17),(17,-12.4),(15,-13.6),(13.4,-15),(12.6,-11),(11.6,-8.6)]),'or',2.4*k,2.9);s.px(*F([(13,-17)])[0],R['noir'][0],2)
def khepresh_p(s,x,y,k=1,sx=1):
    """casque bleu de profil"""
    X,Y,F=loc(x,y,k,sx);m=f(s,F([(12,-8),(12.6,-13),(10.6,-19),(5,-23),(0,-28),(-8,-34.6),(-14.6,-35.4),(-18.6,-30),(-20,-20),(-17.6,-9),(-13,2),(-8.4,7),(-6.6,2),(-6,-5),(-1,-7.4),(5,-8.6)]),'lapis',8*k,2.6);c=((X+1.35*(np.floor(Y/2.4)%2))%2.7)-1.35,(Y%2.4)-1.2;s.pose(m&(np.hypot(*c)<.64),'or',4.1-.06*X*sx,0)
    s.ligne(spl(F([(0,-27.6),(-6,-22),(-13,-15),(-17.6,-9)]),24),R['lapis'][0],2);s.ligne(spl(F([(0,-28.6),(-5.4,-23),(-12.6,-16),(-17,-10)]),24),R['lapis'][5],1)
    b=m&(Y>-11.4+.05*np.clip(-X,0,20))&(X>-3)|m&(Y>3);s.pose(b,'or',3.6-.05*X*sx,0);[s.meche(*F([(-12,2),(-18-2*i,8),(-17-3*i,19+3*i)]),2.8*k,1.8,'cornaline',3) for i in(0,1)]
    uraeus(s,*F([(12.4,-13.6)])[0],1.1*k)
# ================================================================= betes de profil
def belier_p(s,x,y,k=1,sx=1,r='belier',iris='or',laine='creme',cornes=1,cou=1):
    X,Y,F=loc(x,y,k,sx)
    f(s,F([(-6,-3),(-13,-3),(-20,2),(-22,7),(-15,7),(-7,3)]),r,3*k,2.6);f(s,F([(-9,-1),(-14,-.4),(-19,4),(-13,4.4)]),'rosee',2*k,2,cont=0)
    m=f(s,F([(-10,4),(-10,-6),(-4,-12),(4,-12.6),(10,-8.6),(16,-2),(20.4,5),(21,9.6),(18.6,13),(13,13.6),(7,11.4),(2,13.6),(-5,14)]),r,8*k,2.7,4.4,mat='loup')
    module(s,m&ell(X,Y,2,7,4.4,3),r,-.7);module(s,m&(np.abs(Y-1.05*X+13.6)<1.4)&(X>9)&(X<18),r,.8);s.pose(ell(X,Y,18.6,7,1.3,.8),'noir',1,0);_b=spl(F([(20,11),(16,10.4),(11.6,8.6)]),20);s.ligne(_b,R['noir'][0],2)
    for j in range(3):
        for i in range(5-j): disque_(s,*F([(-7+3.4*i+1.4*j,-10.6-1.*i*(i<3)-2.*j+(i-2)*(i>2)*1.2)])[0],2.4*k,laine,2.9-.1*i)
    s.meche(*F([(2,-7),(6,-9),(10,-6)]),2.8*k,1,r,3.6);oeil_b(s,*F([(6,-4.4)])[0],k,iris,sx,.3,3.2,2.2,'h',3,pau=r)
def lionne_p(s,x,y,k=1,sx=1,r='fauve',clair='creme',iris='or',gueule=1,cou=1):
    X,Y,F=loc(x,y,k,sx)
    if gueule: f(s,F([(-4,8),(8,9),(15,12),(17,16),(12,19.6),(4,18.6),(-6,13)]),clair,5*k,2.3);f(s,F([(3,8),(17,8),(15.4,14.6),(9,14.6)]),'rouge',4*k,1.2,force=2,cont=0);f(s,F([(6,13),(11,11.6),(15.4,13.6),(10,15.4)]),'rosee',2*k,2.8,cont=0)
    m=f(s,F([(-13,6),(-14,-4),(-9,-12),(0,-14.6),(6,-11.4),(10.6,-7),(17.4,-4),(20.6,-1),(20.8,3),(19.6,8),(14,10),(8,8.6),(4,12.6),(-4,16.6),(-10,14)]),r,9*k,2.7,4.4,mat='lionne')
    f(s,F([(10,2),(15,.4),(20,3.6),(19,8.4),(13,9.6),(8.6,7)]),clair,3.4*k,2.9,cont=0);f(s,F([(17,-4),(20.6,-2.4),(21.4,.6),(19,1.6),(17.6,-.6)]),'noir',2*k,2.4);[s.px(*F([(12+2*i,4.4+1.4*(i%2))])[0],R['noir'][1],1) for i in range(3)]
    s.ligne(spl(F([(20,8),(15,9.4),(9,8.2),(4.6,9)]),20),R['noir'][0],2);[s.ligne(spl(F([(13,4+1.4*i),(7,3+2.4*i),(1,4+3.4*i)]),14),R['lin'][5],1) for i in range(3)]
    if gueule: s.meche(*F([(17.6,8.6),(18,11),(17,13.6)]),2.8*k,.6,'lin',5);s.meche(*F([(11,8.6),(11.2,10),(10.6,11.4)]),2*k,.6,'lin',4.4);s.meche(*F([(15.6,15),(16,13),(15.6,11.6)]),2.2*k,.6,'lin',4.6)
    f(s,F([(-9,-9),(-13,-15),(-11.6,-20),(-6,-21),(-1.6,-17),(-1.4,-11)]),r,3.4*k,2.8);f(s,F([(-8,-10.6),(-10.6,-15),(-8.6,-18),(-5,-17.4),(-3.4,-12.4)]),'brunf',2.4*k,1.7,cont=0);[s.meche(*F([(-8+1.6*i,-9),(-8+1.7*i,-12),(-8.6+1.9*i,-15.6)]),1.9*k,.6,clair,3.8,0) for i in range(3)]
    s.meche(*F([(12,-4.6),(6,-9.4),(0,-7.4)]),3.2*k,1,r,3.6);oeil_b(s,*F([(7,-4)])[0],k*1.05,iris,sx,.16,3.4,2,None,3.4,2,pau=r)
def taureau_p(s,x,y,k=1,sx=1,r='taureau_n',iris='or',cornes='corne',cou=1,mufle='rosee'):
    X,Y,F=loc(x,y,k,sx);f(s,F([(1,-13),(6,-19),(12,-21),(15.6,-28),(12.6,-32),(13,-26),(8,-22.6),(1,-19),(-2,-14)]),cornes,2.6*k,2.2)
    m=f(s,F([(-12,8),(-12,-6),(-6,-14),(3,-15.6),(9,-11),(14,-3),(20,6),(23.6,12),(23,18.6),(17.6,21),(11,18),(5,15.6),(-2,18),(-10,18)]),r,8*k,2.7,4.4,mat='loup');module(s,m&ell(X,Y,1,8,5,5),r,-.8);module(s,m&(np.abs(Y-1.25*X+13.6)<1.2)&(X>10)&(X<18),r,.8)
    f(s,F([(17,8),(21,8.4),(24,12.6),(23.4,18),(18,20.6),(14.4,17),(15,11.6)]),mufle,4*k,2.5);s.pose(ell(X,Y,21,12.4,1.5,1.),'noir',1,0);s.ligne(spl(F([(23,17),(18.6,17),(14,14.6)]),16),R['noir'][0],2)
    f(s,F([(-3,-10),(-10,-11.4),(-17,-8),(-21,-3),(-14,-2.4),(-6,-4.4)]),r,3*k,3);f(s,F([(-6,-8.4),(-11,-8.6),(-17,-4.8),(-10,-4.8)]),'rosee',2*k,2,cont=0)
    f(s,F([(-3,-12),(-6,-19),(-4,-27),(1.6,-32.6),(-.6,-26),(.4,-20),(4.4,-14.4)]),cornes,2.8*k,2.9);[s.meche(*F([(1+1.8*i,-14),(3+1.8*i,-12),(3.4+2*i,-8+.8*i)]),2.4*k,.7,r,3.6,1) for i in range(3)]
    s.meche(*F([(3,-6),(7,-8.6),(11,-5)]),2.6*k,1,r,3.8);oeil_b(s,*F([(7,-3)])[0],k*1.05,iris,sx,.35,3.2,2.3,None,2.6,pau=r)
def equide(s,x,y,k=1,sx=1,r='argent',ane=1,clair='lin',crin='noir'):
    """tete d'ane (longues oreilles, museau blanc) ou de cheval harnache"""
    X,Y,F=loc(x,y,k,sx);f(s,F([(-3,-8),(-9,2),(-17,18),(-20,60),(10,60),(4,26),(5,12)]),r,8*k,2.2,mat='loup')
    h=16 if ane else 8;f(s,F([(1,-9),(1.6,-9-h*.6),(5,-11-h),(7.4,-10-h*.5),(6,-8)]),r,2.4*k,2.2)
    m=f(s,F([(-6,6),(-6,-6),(0,-11.6),(6,-10),(11,-3),(16.6,7),(21,15),(20.4,21),(15,23),(10.4,19.6),(6,14),(0,13)]),r,7*k,2.8,4.4,mat='loup');module(s,m&ell(X,Y,1,7,3.6,3.6),r,-.7)
    f(s,F([(15.4,11.6),(19,13),(21.2,17),(20,21.6),(15,22.8),(12,18.4)]),clair,4*k,2.7,cont=0);s.pose(ell(X,Y,19,16,1.,1.5),'noir',1,0);s.ligne(spl(F([(20,20),(16.6,19.6),(13.6,17)]),14),R['noir'][0],1)
    f(s,F([(-4,-8),(-5,-10-h*.5),(-1.6,-11.6-h),(2.6,-10-h*.5),(2.4,-8)]),r,2.6*k,2.8);f(s,F([(-2,-10),(-2.8,-10-h*.5),(-1,-9-h),(1,-10-h*.4),(.8,-9.6)]),'rosee',1.8*k,1.9,cont=0)
    [s.meche(*F([(-3-1.7*i,-9+4*i),(-8-1.6*i,-8+4*i),(-11-1.4*i,-2+4.6*i)]),3.6*k,1,crin,2.6) for i in range(6 if not ane else 5)]
    if not ane: s.ligne(spl(F([(-2,-7),(4,-7.6),(8,-7)]),10),R['cornaline'][4],2);s.ligne(F([(0,-7),(6,8),(15,11)]),R['cornaline'][4],2);s.ligne(F([(6,8),(10,18)]),R['cornaline'][4],2);disque_(s,*F([(6,8)])[0],1.8*k,'or',3)
    if ane: s.pose(m&(np.hypot(X-5.6,(Y+2.6)*1.1)<4.6),clair,3.4,0)
    oeil_b(s,*F([(5.6,-2.6)])[0],k*.95,'brunf',sx,.5,3,2.2,None,1.4,pau=r)
# ================================================================= oiseaux et serpents
def heron(s,x,y,k=1,sx=1,r='argent'):
    """heron cendre, l'oiseau benou ; (x,y) : tete"""
    X,Y,F=loc(x,y,k,sx)
    [s.forme([tuple(p) for p in F([(a-.9,44),(a+.9,44),(a+1.1,62),(a-.8,62)])],'cornaline',1.2*k,amb=2.6) for a in(-13,-6)]
    f(s,F([(-34,46),(-28,34),(-16,26),(-4,26),(2,33),(0,42),(-8,48),(-20,49)]),r,8*k,2.5)
    Q=spl(F([(-4,36),(4,30),(5,22),(-3,14),(-5,5),(0,0)]),90);m=np.zeros(SH,bool)
    for i,a in enumerate(Q): m|=np.hypot(xx-a[0],yy-a[1])<(5.6-2.2*min(1,i/55))*k
    s.pose(m,'lin',s.vol(m,3.6*k,amb=2.7),1);[s.px(*F([(3.6-.1*i*i*.4,31-2.6*i)])[0],R['chacal'][3],2) for i in range(6)]
    [s.meche(*F([(-2-1.4*i,30+1.4*i),(-14-2*i,31+2.6*i),(-27-2.6*i,42+2.4*i)]),6*k,1.6,('argent','chacal','argent','chacal','argent')[i],3.2-.1*i) for i in range(5)];[s.meche(*F([(1-i*1.4,33),(2-i,39),(-1-i*2,45)]),2.4*k,.6,'lin',4) for i in range(4)]
    for i in(0,1): s.meche(*F([(-3,-3+i),(-14,-7+3*i),(-26+3*i,2+7*i)]),2.6*k,.7,'chacal',2.6)
    f(s,F([(4,-2.6),(14,-1.6),(27,2),(14,3.4),(4,3.4)]),'or',2.4*k,2.9);s.ligne(F([(5,.8),(25,1.8)]),R['or'][1],1)
    f(s,F([(-6,1),(-4.6,-4.6),(0,-6),(5,-3.6),(6.6,0),(4.6,3.6),(-1,4.6)]),'lin',4*k,2.9);f(s,F([(-7,-1),(-4.6,-5.4),(0,-6.6),(4.6,-4),(0,-2.6)]),'chacal',2*k,2.6,cont=0);oeil_b(s,*F([(2.4,-.8)])[0],k*.75,'or',sx,0,2.6,2.2,None,2,pau='argent')
def faucon_entier(s,x,y,k=1,sx=1,r='brunf',clair='creme'):
    """faucon pose, ailes closes ; (x,y) : tete"""
    X,Y,F=loc(x,y,k,sx);[f(s,F([(-10+4*i,38),(-19+3*i,52),(-14+3*i,54),(-5+4*i,40)]),r,2*k,2.3) for i in(0,1)]
    m=f(s,F([(-7,3),(-14,14),(-15,28),(-9,40),(2,42),(10,33),(12,20),(8,8),(5,3)]),clair,9*k,2.7)
    for j in range(9):
        for i in range(-6,7): a,b=F([(i*2.8+1.4*(j%2),12+3*j)])[0];s.pose(m&(np.abs(np.hypot(xx-a,yy-b)-1.4*k)<.45*k)&(yy>b),r,2.4,0)
    [f(s,F([(a,38),(a+5,39),(a+4,45),(a+.6,45)]),clair,2*k,2.6) for a in(-3,3)];[s.meche(*F([(a,45),(a+2,46),(a+4.4,48)]),2.4*k,1,'or',3.4) for a in(-2,1,4,7)]
    f(s,F([(-7,7),(-1,12),(0,24),(-6,36),(-15,48),(-20,46),(-18,30),(-15,14)]),r,5*k,2.5)
    for j in range(4): [s.meche(*F([(-3-3*i,11+6*j+i),(-5-3*i,15+6*j+i),(-8.6-2.8*i,20+7*j+i)]),3.8*k,1,('turquoise','lapis',r,r)[j],3.1-.2*i) for i in range(4)]
    faucon(s,x,y,k*.72,sx,r,clair,cou=0)
def barque(s,x,y,l=30,h=9,k=1,r='papier',bouts='turquoise'):
    """barque de papyrus aux extremites relevees ; y : pont"""
    X,Y,F=loc(x,y,k);m=f(s,F([(-l,-h),(-l*.86,-1),(-l*.5,2.4),(0,3.4),(l*.5,2.4),(l*.86,-1),(l,-h),(l*.98,2),(l*.62,8),(0,9.6),(-l*.62,8),(-l*.98,2)]),r,4*k,2.7);[s.pose(m&(np.abs(X-a)<.7),'cornaline',3,0) for a in np.linspace(-l*.8,l*.8,9)]
    module(s,m&(np.abs(((Y-.0045*-X*X)/2.2)%1-.5)>.4),r,-1)
    for q in(-1,1): G=loc(x,y,k,q)[2];f(s,G([(l*.98,-h+2),(l-3,-h-4),(l-6,-h-6.6),(l+1,-h-8),(l+5,-h-4),(l+2,-h+2)]),bouts,2.4*k,2.8)
def serpent_face(s,x,y,k=1,r='limon',ventre='papier',iris='braise'):
    """tete de serpent sans capuchon, de face, gueule ouverte"""
    X,Y,F=loc(x,y,k);f(s,F(sym([(12,8),(13,18),(9,27),(3,30)])),r,5*k,2.1);f(s,F(sym([(10,7),(10.4,18),(7,24.6),(2.4,27)])),'rouge',5*k,1.2,force=2.2);f(s,F(sym([(3,17),(5,21),(2,25.6)])),'rosee',2*k,2,cont=0)
    for q in(-1,1): G=loc(x,y,k,q)[2];s.meche(*G([(6.4,8),(7.4,14),(5.6,20.6)]),3.4*k,.6,'lin',5);s.meche(*G([(6.6,25.6),(7,23),(6.2,20.6)]),2*k,.6,'lin',4.6)
    s.ligne(spl(F([(0,20),(1,26),(-1,31),(0,35)]),16),R['cornaline'][4],2);[s.ligne(F([(0,35),(q*3,39)]),R['cornaline'][4],1) for q in(-1,1)]
    m=f(s,F(sym([(6,-17),(13,-12),(18,-3),(17.6,5),(12,9),(5,8.6)])),r,9*k,2.7,4.6);ecailles(s,m&(Y<3-.02*X*X),r,X+40,Y+40,3,1);f(s,F(sym([(3,-6),(5.4,2),(6,7),(3,8.8)])),r,3.6*k,3.2,cont=0);[s.pose(ell(X,Y,q*2.7,4.4,.9,1.2),'noir',.6,0) for q in(-1,1)]
    for q in(-1,1): G=loc(x,y,k,q)[2];oeil_b(s,*G([(10.4,-3)])[0],k*1.2,iris,-q,-.5,3.6,2.3,'v',1.4,pau=r);f(s,G([(3.4,-4.6),(9,-9.6),(17,-9),(18.6,-6.4),(11,-6.4)]),r,2.6*k,3.2)
def couteau(s,x,y,k=1,a=0,sx=1):
    """couteau rituel plante, lame vers le bas"""
    X,Y,F=loc(x,y,k,sx,a);f(s,F([(-2.6,-2),(3.4,-2),(4.6,8),(1,17),(-2,8)]),'fer',2.4*k,3.4);f(s,F([(-2,-13),(2.4,-13),(2.8,-2),(-2.4,-2)]),'brunf',2*k,2.8,lisse=False);[s.ligne(F([(-2.2,b),(2.6,b)]),R['or'][4],1) for b in(-10,-7,-4)]
# ================================================================= decors et objets
def eaux(r='crue',x=42,y=44):
    s=nu(r,x,y,1,2.4)
    for j in range(13):
        b=4+j*6.6;s.ligne([(a,b+(1.5 if (a//3)%2 else -1.5)) for a in range(-3+(j%2)*3,90,3)],R['turquoise' if j%3 else 'azur'][2 if j%2 else 3],1)
    return s
def ble(s,x,y,h=60,k=1):
    s.ligne(spl([(x,y+h),(x+1,y+h*.5),(x,y)],20),R['or'][3],1)
    for i in range(6): [s.meche((x,y+3.2*k*i),(x+q*3*k,y-1+3.2*k*i),(x+q*3.4*k,y-5*k+3.2*k*i),2.8*k,.7,'or',3.3-.3*q) for q in(-1,1)]
    s.meche((x,y),(x,y-4*k),(x,y-8*k),2*k,.6,'or',4)
def pyramide(s,x,y,l,h,r='creme',degres=0,pointe=1):
    if degres:
        for i in range(degres): w=l*(1-i/degres*.86);b=y-h*i/degres;s.pose((np.abs(xx-x)<w)&(yy<b)&(yy>b-h/degres),r,3.4-1.3*(xx>x+w*.35)-.8*((yy-b)%2.4<.5)+BB*.4+.8*(yy<b-h/degres+1),1)
        return
    u=(yy-(y-h))/h;m=(u>0)&(yy<y)&(np.abs(xx-x)<l*u);d=xx>x+l*.28*u;s.pose(m,r,4-1.7*d-.5*((yy*1.)%3<.5)+BB*.4,1)
    if pointe: s.pose(m&(u<.16),'or',4.4-1.6*d,0)
def lance(s,x0,y0,x1,y1,k=1,r='brunf'):
    a=math.atan2(y1-y0,x1-x0)-math.pi/2;n=np.array([math.cos(a),math.sin(a)])*1.1*k;p,q=np.array([x0,y0]),np.array([x1,y1]);s.forme([tuple(p-n),tuple(p+n),tuple(q+n),tuple(q-n)],r,1.2,lisse=False,amb=2.8);X,Y,F=loc(x1,y1,k,1,a);f(s,F([(-1.4,-3),(1.4,-3),(3.8,3),(0,14),(-3.8,3)]),'fer',2.4*k,3.4);f(s,F([(-1.8,-5),(1.8,-5),(1.8,-2),(-1.8,-2)]),'or',1.4*k,3,lisse=False)
def bras_leve(s,P,peau,w=8.4,k=1):
    Q=spl(P,60);m=np.zeros(SH,bool)
    for i,a in enumerate(Q): m|=np.hypot(xx-a[0],yy-a[1])<(w-3*i/60)/2*k*1.1
    s.pose(m,peau,s.vol(m,3.6*k,amb=2.7),1);i=16;s.ligne([tuple(Q[46]+np.array([-3,0])),tuple(Q[46]+np.array([3,0]))],R['or'][5],2)
def ras(s,x,y,k=1,r='argent',front=-10.6):
    """cheveux ras"""
    X,Y,F=loc(x,y,k);m=s.masque(F([(0,-18.8)]+sym([(7,-17.6),(12,-11.6),(13.2,-3),(12,-1),(11,-6),(7,front+.6)])));s.pose(m,r,s.vol(m,7*k,amb=2.4)-.9*((np.floor(X*1.4)+np.floor(Y*1.4))%2),1)
def boucles(s,x,y,k=1,r='jais'):
    """cheveux courts et boucles, au naturel"""
    X,Y,F=loc(x,y,k);ras(s,x,y-.6*k,k*1.05,r)
    for j in range(6):
        n=9-(j<2)-2*(j<1)
        for i in range(n):
            u=i/(n-1)*2-1;a,b=u*(7+1.5*j),-19.4+2.5*j+5.5*u*u*(1-j*.05)
            if abs(a)>10.6-.0*j or b<-10.4+.6*(i%2): q=F([(a,b)])[0];disque_(s,q[0],q[1],1.75*k,r,3-.5*u,0);s.px([q[0]+.7*k],[q[1]+.9*k],R[r][0],1)
# ================================================================= les 26 portraits
@portrait('nun')
def _():
    s,a=pret(eaux());P='crue'
    for q in(-1,1): bras_leve(s,[(42+q*26,84),(42+q*36,62),(42+q*31,44),(42+q*24,30)],'turquoise',10)
    buste_humain(s,y=60,k=.84,peau='turquoise',v='plein',perr=('tripartite','lapis'),homme=1,barbe=('jais',1),fard='or',iris='or',levres='lapis',age=.4,rangs=('or','cornaline','or','lapis','or'))
    c_disque(s,42,27.6,1,8.6,'cornaline',serpent=0);barque(s,42,27,30,9,1,'papier','lapis')
    for q in(-1,1): poing_e(s,42+q*24,34,.72,'turquoise',q)
    return fin(s,a)
@portrait('bennu')
def _():
    s=nu('sethien',50,30,1.4,3);disque_(s,50,27,23,'or',3);disque_(s,50,27,21,'cornaline',2.7);s,a=pret(s)
    f(s,[(-2,88),(20,70),(46,70),(72,88)],'papier',8,2.8,lisse=False);[s.ligne([(20-8*i,70+6*i),(46+8*i,70+6*i)],R['papier'][2],1) for i in(1,2)]
    heron(s,50,21,.98);return fin(s,a)
@portrait('shu')
def _():
    s=nu('azur',42,44,2.2,2);s.pose(yy<13+4*np.sin(xx/W*math.pi)*-1+3,'nuitee',1.6+BB*.8,1)
    for i in range(9): x,y=5+9.4*i,6-1.6*math.sin((5+9.4*i)/W*math.pi)+(i%2)*3-1;[s.ligne([(x,y),(x+2.2*math.cos(-math.pi/2+n*1.2566),y+2.2*math.sin(-math.pi/2+n*1.2566))],R['or'][5],1) for n in range(5)]
    [s.meche((a,b),(a+14,b-3),(a+30,b+1),2.6,.8,'azur',5,0) for a,b in((-6,34),(56,28),(60,52),(-10,60))];s,a=pret(s)
    plume_autruche(s,46,44,40,1,1,'lin',.05,6.4);buste_profil(s,42,57,.92,-1,'miel',('courte','jais'),barbe=('jais',1),fard='lapis',busque=.2,menton=.4,rangs=('or','turquoise','or','lapis','turquoise'),couronne=lambda s:bandeau_p(s,42,57,.92,-1,'cornaline',ruban_='cornaline'));return fin(s,a)
@portrait('mut')
def _():
    s,a=pret(fond_mur(42,40,'lotus','cornaline',0));buste_profil(s,42,62,.96,-1,'miel',('longue','jais',1),tenue='cornaline',fard='turquoise',levres='rouge',oreille=0,nez=-.8,busque=-.4,menton=-.6,l=26,couronne=lambda s:(c_double(s,45,45,.9),coiffe_vautour_p(s,42,62,.96,-1),disque_(s,43.4,74,2.4,'or',3)));return fin(s,a)
@portrait('heka')
def _():
    s,a=pret(fond_douat(42,42,'verdure',0));k=.86
    for q in(-1,1): corps(s,[(42+q*8,92),(42+q*30,82),(42+q*22,66),(42+q*34,52),(42+q*27,38),(42+q*32,28)],4.2,3,'or' if q<0 else 'cornaline','papier',q,n=110)
    buste_humain(s,y=56,k=k,peau='acajou',v='losange',mf=.95,perr=('tressee','jais'),homme=1,barbe=('jais',1),fard='or',iris='verre',sb=1.3,couronne=lambda s:bandeau(s,42,46.6,k,'or',None))
    X,Y,F=loc(42,39,1.05);f(s,F(sym([(9,0),(11.6,-5),(11,-14),(12.4,-19),(10.6,-22),(8.6,-20.6),(7.6,-14),(7.4,-6),(5,-3.4)])),'or',3,2.8);[pli(s,F([(q*8,-15),(q*11,-15.4)]),'or',.5,1.2) for q in(-1,1)]
    for h in range(4): b=-6-4.6*h;q=np.hypot(X/2.5,(Y-b)/2.9);m=(q<1)&(q>.36);s.pose(m,'lin',s.vol(m,1.2,amb=3),1)
    [s.meche(*F([(q*.6,-3.6),(q*2,-2),(q*3.6,.6)]),2,1,'lin',3.4) for q in(-1,1)]
    for q in(-1,1): serpent(s,42+q*32,24,.62,-q,'or' if q<0 else 'cornaline',g=.8,iris='verre');poing_e(s,42+q*27,74,.9,'acajou',q)
    return fin(s,a)
@portrait('montu')
def _():
    s,a=pret(fond_desert(42,34,'papier','brunf',0));[plume_droite(s,39+q*4.6,30,29,4.8,1,('cornaline','lin','cornaline')) for q in(-1,1)]
    X,Y,F=loc(12,50,1);f(s,F([(-1.5,40),(-1.5,-2),(1.5,-2),(1.5,40)]),'brunf',1.4,3,lisse=False);f(s,F([(-1.6,-1),(-1.8,-9),(-6,-13),(-8.6,-22),(-4,-32),(5,-37),(9,-34),(8,-33),(2,-31),(-2.4,-24),(-1,-16),(2.4,-10),(1.8,-1)]),'bronze',2.6,3.6);_=[s.ligne(F([(-1.6,b),(1.6,b)]),R['or'][5],1) for b in(4,8,12)]
    buste_animal(s,faucon,x=41,y=58,k=.86,dx=3,kt=1.08,lp=17,sx=1,bec='argent',peau='acajou',cou='creme',perr='cornaline',r='chacal',clair='creme',mous='chacal',iris='cornaline',rangs=('or','lapis','or','turquoise','or','lapis','or'));c_disque(s,40,44,.9,11,'cornaline',serpent=0);[uraeus(s,40+q*4,44.6,.72) for q in(-1,1)];return fin(s,a)
@portrait('sokar')
def _():
    s=nu('nuitee',42,42,.6,.8);m=ell(xx,yy,42,48,38,43);s.pose(m,'papier',np.clip(1.1+2.4*np.clip(1-np.hypot((xx-42)/40,(yy-42)/44),0,1)+BB*1.1+.3*bruit(5,2,2,SH),1,4),1)
    for q in(-1,1): [disque_(s,42+q*39.4*math.cos(u),48-44*math.sin(u),1.2,'or',3.4) for u in np.linspace(-.6,1.45,13)]
    s,a=pret(s);torse(s,42,47,1,'cuivre',29,'momie',cou=0);X,Y,F=loc(42,47,1);f(s,F([(-10,6),(-13,30),(13,30),(10,6)]),'lin',8,2.4);collier(s,42,52,1,('or','lapis','argent','lapis','or'),perles='lapis');[pli(s,F([(-12,10+4*i),(0,14+4*i),(12,10+4*i)]),'lin',.6,1.3) for i in range(4)];collier(s,42,54,1,('or','lapis','argent','lapis','or'),perles='lapis');faucon(s,45,36,1.3,-1,'ibis','argent','cornaline','or',0,'ibis')
    return fin(s,a)
@portrait('onuris')
def _():
    s,a=pret(fond_mur(42,44,'turquoise','cornaline'));x,y,k=39,63,.84;lance(s,70,92,62,16,1.1)
    [plume_droite(s,x-9+6*i,y-20*k+1,34-1.4*abs(i-1.5),3.9,1,('lin','lapis') if i%2 else ('cornaline','lapis'),(i-1.5)*.05) for i in(0,3,1,2)]
    buste_profil(s,x,y,k,1,'acajou',('courte','jais'),tenue='fauve',barbe=('jais',0),fard=None,nez=.8,busque=.9,menton=.9,sourcil=1.4,couronne=lambda s:(bandeau_p(s,x,y,k,1,'or'),uraeus(s,x+10.6*k,y-12*k,.9)));poing_e(s,68.6,76,1,'acajou',-1);return fin(s,a)
@portrait('heket')
def _():
    s=nu('lotus',42,40,1,2.4);[lotus(s,a,b,k) for a,b,k in((9,50,1.3),(75,50,1.3),(12,24,.8),(72,24,.8))];[ s.ligne([(a,b),(a,90)],R['verre'][3],2) for a,b in((9,52),(75,52),(12,26),(72,26))];s,a=pret(s)
    buste_animal(s,grenouille,y=46,k=.98,dx=0,dy=-3,kt=1.26,peau='verre',cou='verre',perr='lapis',tenue='turquoise',iris='or',r='verre');ankh(s,14,74,1.2);return fin(s,a)
@portrait('renenutet')
def _():
    s=nu('acajou',42,34,1.2,2.8);[ble(s,a,b,60,1.1) for a,b in((4,30),(80,30),(13,22),(71,22),(22,34),(62,34))];s,a=pret(s)
    [plume_droite(s,42+q*3.6,16,14,3.4,1,('turquoise','lapis')) for q in(-1,1)];torse(s,42,52,.9,'cuivre',29,'verdure',cou=0);cobra(s,42,40,.98,'verdure','or',('or','cornaline','turquoise'));c_disque(s,42,22.6,.8,8,'cornaline','corne',serpent=0);return fin(s,a)
@portrait('heryshaf')
def _():
    s,a=pret(fond_nil(42,34,'verdure'));x,y,k=40,58,.88;buste_animal(s,belier_p,x=x,y=y,k=k,dx=1,dy=-2,kt=1.08,sx=1,peau='cuivre',cou='belier',perr='cornaline',tenue=None,cornes=0)
    c_atef(s,x-1,y-15.4*k,.9,.92,0);cornes_belier(s,x-1,y-17*k,1.1,'corne',28);return fin(s,a)
@portrait('pakhet')
def _():
    s=nu('nuitee',42,30,.8,2.4);etoiles(s,30,34,'or');[s.forme(P,'sethien',9,lisse=False,amb=1.7) for P in([(-2,90),(-2,22),(8,20),(13,30),(18,33),(20,50),(27,56),(30,90)],[(86,90),(86,12),(76,14),(70,26),(66,30),(62,48),(54,54),(52,90)])];s,a=pret(s)
    buste_animal(s,lionne_p,x=46,y=50,k=.96,dx=-1,kt=1.18,sx=-1,peau='sable',cou='fauve',perr='jais',tenue='sethien',l=29);c_disque(s,47,32,.9,11.5,'cornaline')
    X,Y,F=loc(13,66,1.05);f(s,F([(-5,30),(-7,4),(-8,-4),(-2,-8),(6,-6),(8,0),(6,8),(6,30)]),'fauve',6,2.8,mat='lionne');[f(s,ell(X,Y,-6+4.2*i,-5-1.6*(i in(1,2)),2.7,3.6),'fauve',2.4,3) for i in range(4)];[s.meche(*F([(-6+4.2*i,-7-1.6*(i in(1,2))),(-7+4.2*i,-11-1.6*(i in(1,2))),(-5.4+4.2*i,-14.6-1.6*(i in(1,2)))]),2.4,.6,'lin',5) for i in range(4)];return fin(s,a)
@portrait('bat')
def _():
    s,a=pret(fond_etoiles(42,44,'verdure',13,.8));k=1.06;x,y=42,50
    for q in(-1,1):
        X,Y,F=loc(x,y,k,q);Q=spl(F([(4,-17),(12,-20),(19,-27),(20,-36),(14,-41),(8.6,-37),(10.4,-32)]),110);m=np.zeros(SH,bool);v=np.zeros(SH)
        for i,p in enumerate(Q): e=np.hypot(xx-p[0],yy-p[1])<(3.6-2.3*i/110)*k;m|=e;v[e]=i
        s.pose(m,'corne',s.vol(m,2.6,amb=2.9)-1*((v/9)%1<.24),1)
    torse(s,x,y,k,'miel',22,'lin');collier(s,x,y+1,k,('or','turquoise','cornaline','or','lapis'),perles='cornaline');oreilles_vache(s,x,y,k*1.06,'miel');visage(s,x,y,k,'miel','coeur',iris='turquoise',fard='verre',levres='cornaline',homme=0,ew=1.2,eh=1.2,nw=1.1,po=1.1,me=.95,ma=.95)
    X,Y,F=loc(x,y,k);m=s.masque(F([(-12.6,-6),(-11,-14),(0,-19.6),(11,-14),(12.6,-6),(6,-11),(0,-12.4),(-6,-11)]));s.pose(m,'jais',s.vol(m,5,amb=2.4)-1.1*(np.abs((X/2)%1-.5)>.34),1)
    for u,v in((42,8),(24,18),(60,18)): [s.meche((u,v),(u+2.4*math.cos(-math.pi/2+n*1.2566),v+2.4*math.sin(-math.pi/2+n*1.2566)),(u+4.4*math.cos(-math.pi/2+n*1.2566),v+4.4*math.sin(-math.pi/2+n*1.2566)),2.4,.7,'or',4,1) for n in range(5)]
    return fin(s,a)
@portrait('astarte')
def _():
    s,a=pret(fond_desert(40,40,'azur','fauve',0));lance(s,8,92,8,20,1.1);equide(s,63,46,1.12,1,'corne',0,'rosee','brunf');[plume_autruche(s,60+3*i,33,15,1,-1,('cornaline','turquoise')[i%2],-.35+.3*i,3) for i in range(3)]
    x,y,k=35,55,.86;buste_humain(s,x=x,y=y,k=k,peau='sable',v='losange',perr=('enveloppante','brunf'),bout=None,raie=1,tenue='violet',fard='lapis',iris='verre',levres='rouge',boucle='or',ma=1,rangs=('or','cornaline','or','turquoise','or'),l=25)
    [s.meche(*loc(x,y-13*k,k,q)[2]([(5,0),(15,-3),(14,-15)]),4.4,1,'corne',3) for q in(-1,1)];c_blanche(s,x,y-12*k,.84,.86,.8);return fin(s,a)
@portrait('serqet')
def _():
    s,a=pret(fond_douat(42,42,'acajou'));x,y,k=42,58,.9;torse(s,x,y,k,'or',26,'lin');collier(s,x,y,k,('lapis','or','cornaline','or','lapis','turquoise'),perles='or')
    X,Y,F=loc(x,y,k);f(s,F(sym([(6,-20),(13,-16),(16,-4),(19,8),(18,17),(8,14)])),'lapis',5,1.4);visage(s,x,y,k,'or','fin',iris='noir',fard=None,levres='or',homme=0,po=1,ma=.95,eh=1.05,et=.4)
    m=s.masque(F(sym([(5,-21),(12,-18),(15.4,-9),(17,0),(20,10),(20.4,17),(15,19),(12,11),(12.4,-2),(10.8,-8)])+[(0,-10.6)]));s.pose(m,'lapis',s.vol(m,6,amb=2.7),1);bandeau(s,x,y-10.4*k,k,'cornaline',None,2.8,12.6);oreille(s,x,y,k,'or',11)
    scorpion(s,41,23.4,1.02,'cornaline');return fin(s,a)
@portrait('sons-of-horus')
def _():
    s,a=pret(fond_mur(42,40,'lapis','or',0))
    def jarre(x,y,k,r='creme'):
        X,Y,F=loc(x,y,k);m=f(s,F(sym([(9,0),(15,3),(18,10),(17,24),(13,50)])),r,8*k,2.8,mat='pierre');f(s,F(sym([(10,-2),(11,2)])),'or',2*k,2.8,lisse=False);s.pose(m&(np.abs(X)<6)&(Y>12)&(Y<34),'papier',3.6-.06*X,1);[signe(s,x+q*2.6*k,y+(16+7*j)*k,(j*3+int(x)+(q>0)*2)%8,('lapis','cornaline','noir')[j%3],2.6) for j in range(3) for q in(-1,1)]
    f(s,[(-2,44),(86,44),(86,88),(-2,88)],'acajou',5,2,lisse=False)
    jarre(23,34,.62,'belier');chacal(s,24,21,.72,-1,'chacal',cou=1);jarre(61,34,.62,'belier');faucon(s,59,20,.82,1,'brunf','creme',cou=1);jarre(23,34,.62,'belier');jarre(61,34,.62,'belier')
    jarre(20,69,.74);babouin(s,20,56,.72,face='sable');jarre(62,69,.74)
    k=.74;perruque(s,62,55,k,'jais','tripartite',dos=1,b=19);X,Y,F=loc(62,55,k);visage(s,62,55,k,'cuivre','serein',homme=1,fard='turquoise');perruque(s,62,55,k,'lapis','tripartite',dos=0,b=19);oreille(s,62,55,k,'cuivre');fausse_barbe(s,62,68,k*.6,'jais');return fin(s,a)
@portrait('nemty')
def _():
    s,a=pret(fond_nil(42,30,'violet'));barque(s,42,65,33,16,1.05,'papier','or');s.forme([(9,40),(11,39.4),(20,74),(24,90),(15,90),(17,75)],'brunf',1.6,lisse=False,amb=2.8)
    faucon_entier(s,42,22,1.04,1,'fauve','creme');s.pose((yy>78),'crue',2+1.6*(np.sin(yy*2.1+1.7*np.sin(xx*.25))>.6)+BB*.5,0);return fin(s,a)
@portrait('mnevis')
def _():
    s,a=pret(fond_soleil(46,30,'fauve'));B=f(s,[(28,42),(46,26),(64,26),(90,34),(110,60),(100,110),(26,110),(30,66)],'ibis',12,2.5,mat='loup');[pli(s,[(56+6*i,44+4*i),(52+6*i,60+4*i),(48+6*i,80)],'ibis',.8,1) for i in range(4)]
    D=np.hypot(xx-22,(yy-52)*.9);[s.pose(B&(D>40+4*j)&(D<43.7+4*j),c,3.4-.02*(yy-30)-1.2*(D>42.8+4*j)-.8*((c!='or')&((yy/2.2)%1<.25)),1) for j,c in enumerate(('or','lapis','cornaline','or'))]
    taureau_p(s,42,50,1.2,-1,'ibis');X,Y,F=loc(38.6,33,1.);disque_(s,34,17.6,10,'or',2.6);disque_(s,34,17.6,8.4,'cornaline',2.8);uraeus(s,33,33,1.05);return fin(s,a)
@portrait('nehebkau')
def _():
    s,a=pret(fond_douat(42,40,'azur',0));corps(s,[(70,96),(82,76),(60,66),(40,72),(26,86),(44,92)],8,7,'scarabee','or',1);corps(s,[(20,96),(54,84),(62,60),(52,42),(40,28)],11,9,'scarabee','or',1,amb=2)
    for d,w in((0,0),(9,1)): bras_leve(s,[(56-w*4,56+d),(44-w*6,66+d),(30-w*6,58+d*.6),(20-w*1,47+d*.4)],'cuivre',7.4)
    for u,v in((22,43),(12,47)): f(s,[(u-5,v-3),(u+5,v-3),(u+5.4,v+1),(u+2.6,v+5),(u-2.6,v+5),(u-5.4,v+1)],'argent',3,2.8);f(s,[(u-4,v-5.6),(u+4,v-5.6),(u+4,v-3),(u-4,v-3)],'or',1.4,2.8,lisse=False)
    serpent(s,44,24,1.3,-1,'scarabee','or','cornaline',g=.12,crochets=0);plume_droite(s,54,12,0.1,.1) if 0 else 0;return fin(s,a)
@portrait('neha-her')
def _():
    s=nu('suie',42,40,.6,2.4);crete(s,72,7,'papier',1.7,4,8,1);s,a=pret(s)
    corps(s,[(-6,78),(18,84),(44,88),(74,82),(84,62),(72,46),(80,28),(66,14),(44,12)],11,7,'peste','papier',1,amb=1.9);corps(s,[(-6,56),(8,44),(4,28),(16,14),(36,12)],8,8,'peste','papier',-1,amb=2);serpent_face(s,41,41,1.42,'peste');
    for x,y,k,q in((74,50,1.05,-.5),(12,30,1.05,.6),(66,16,.9,-.2),(20,80,1.05,.35),(66,82,1.05,-.35)): couteau(s,x,y-6,k,q)
    return fin(s,a)
@portrait('khufu')
def _():
    s=nu('azur',42,34,2.4,2);[pyramide(s,*P) for P in((74,66,24,34,'papier',0,0),(16,66,34,52,'creme'))];crete(s,66,2,'papier',3,3,6,1);s,a=pret(s)
    x,y,k=43,56,.94;buste_humain(s,x=x,y=y,k=k,peau='cuivre',v='plein',perr=None,homme=1,fard=None,levres='cuivre',L=.95,po=1.08,mc=-.35,mf=.95,age=.55,nw=1.3,se=1.1,rangs=('or','lapis','or'),perles=None,l=30,oreilles=0)
    for q in(-1,1): X,Y,F=loc(x,y,k,q);f(s,F([(11.4,-4),(15,-7),(18,-4.6),(17,1.4),(13,5),(11.4,3)]),'cuivre',2.4,2.8 if q<0 else 2.1);pli(s,F([(13,-3.4),(15.6,-3.8),(14.4,1)]),'cuivre',.6,1.4)
    c_rouge(s,x,y-10.6*k,1.02);X,Y,F=loc(66,76,1);s.forme(F([(-2,14),(1,14),(9,-14),(6.6,-15)]),'or',1.4,lisse=False,amb=2.8);[s.meche(*F([(7.6,-14),(11+2*i,-10),(10+3.4*i,-1)]),2.6,1.8,('cornaline','lapis','or')[i],3) for i in range(3)];poing_e(s,66,80,1,'cuivre',-1);return fin(s,a)
@portrait('imhotep')
def _():
    s=nu('nuitee',42,40,1,2.6);etoiles(s,40,50,'or');pyramide(s,42,66,46,50,'papier',6);crete(s,66,2,'sethien',1.6,3,6,1);s,a=pret(s)
    x,y,k=42,45,1.0;buste_humain(s,x=x,y=y,k=k,peau='mate',v='maigre',ma=1.02,me=1.15,perr=None,homme=1,fard=None,iris='brunf',levres='mate',tenue='lin',age=.5,mc=.5,eh=1,rangs=None,l=28,couronne=lambda s:calotte(s,x,y,k,'jais'))
    X,Y,F=loc(42,77,1);f(s,F([(-22,-6),(22,-6),(22,10),(-22,10)]),'papier',5,3.2,lisse=False);[s.ligne([(26+3*i,74+0*i),(26+3*i,84)],R['noir'][2],1) for i in range(12)];[signe(s,27.5+6*i,78,(i*5+2)%8,('noir','cornaline')[i%3==1],1.4) for i in range(6)]
    for q in(-1,1): disque_(s,42+q*23,70,2.6,'brunf',3);f(s,[(42+q*23-2.6,70),(42+q*23+2.6,70),(42+q*23+2.6,90),(42+q*23-2.6,90)],'papier',2.4,2.8,lisse=False);poing_e(s,42+q*23,79,.92,'mate',q)
    return fin(s,a)
@portrait('ramesses')
def _():
    s,a=pret(fond_mur(42,42,'sethien','turquoise'));x,y,k=41,60,1.04;buste_profil(s,x,y,k,1,'cuivre',None,tenue='lin',nez=.9,busque=1.3,menton=.7,lev=.2,fard='lapis',levres='cornaline',sourcil=1.2,l=29,barbe=('jais',0),oreille=0);khepresh_p(s,x,y,k,1);oreille_p(s,x,y,k,1,'cuivre')
    X,Y,F=loc(70,70,1);Q=[(0,24),(0,-10),(1,-17),(6,-18.6),(8,-14),(6,-10)];q=spl(F(Q),80);m=np.zeros(SH,bool);v=np.zeros(SH)
    for i,p in enumerate(q): e=np.hypot(xx-p[0],yy-p[1])<1.5;m|=e;v[e]=i
    t=s.vol(m,1.4,amb=2.8);s.pose(m,'or',t,1);s.pose(m&((v/9)%1<.45),'lapis',t,0);poing_e(s,70,77,1,'cuivre',-1);return fin(s,a)
@portrait('tabubu')
def _():
    s=nu('cornaline',42,42,.7,1.8);[s.pose((np.abs(xx-c)<5.4),'turquoise',2.2-.1*(xx-c)-.9*(np.abs(((xx-c)/2.7)%1-.5)>.36),1) for c in(5,79)];[s.pose((np.abs(xx-c)<7)&(np.abs(yy-b)<1.4),'or',3.4,1) for c in(5,79) for b in(12,17)];s,a=pret(s)
    x,y,k=43,53,.96;buste_profil(s,x,y,k,-1,'ambre',('longue','jais',1),tenue='lotus',fard='verre',levres='rouge',iris='lapis',boucle='cornaline',nez=-.7,busque=-.6,menton=-.8,lev=.5,sourcil=.8,l=25,rangs=('or','cornaline','or','turquoise','or','lotus'),perles='or',couronne=lambda s:bandeau_p(s,x,y,k,-1,'or',2.6))
    X,Y,F=loc(x,y,k,-1);f(s,F([(-5,-20),(-3,-28),(1,-31),(5,-27),(7,-19)]),'creme',4,2.9);s.ligne(spl(F([(2,-20),(9,-22),(14,-17)]),14),R['verre'][3],2);p=F([(15,-14)])[0];lotus(s,p[0],p[1],.8);return fin(s,a)
@portrait('bata')
def _():
    s,a=pret(nu('verre',42,34,1,2.2));s.meche((82,90),(76,50),(66,14),11,6,'brunf',2.4);[s.meche((70,30+6*i),(56-6*i,16+4*i),(30-8*i,14+5*i),3.6,1.4,'brunf',2.4) for i in range(2)]
    g=rr(12)
    for u,v,w in g.random((150,3)): X_,Y_=u*84,v*24-2;s.meche((X_,Y_),(X_+3,Y_-1.6),(X_+6*(w-.3),Y_+1.4),3,1,'verre' if w>.4 else 'mousse',2.6+w,0)
    lotus(s,72,24,.95,'rosee');a=a
    taureau_p(s,17,56,.86,-1,'fauve',cornes='corne');x,y,k=47,49,.96;buste_humain(s,x=x,y=y,k=k,peau='cuivre',v='adolescent',perr=None,homme=1,fard=None,levres='cuivre',iris='brunf',ma=1.12,me=1.25,L=1.02,se=1.2,rangs=None,l=30,couronne=lambda s:boucles(s,x,y,k,'brunf'))
    X,Y,F=loc(x,y,k);s.ligne(spl(F([(-9,23),(-4,32),(0,35),(4,32),(9,23)]),24),R['cuir'][4] if 'cuir' in R else R['brunf'][4],2);f(s,F([(0,33),(3,35),(2.4,39),(0,41.6),(-2.4,39),(-3,35)]),'cornaline',2,3);return fin(s,a)
@portrait('khunanup')
def _():
    s,a=pret(fond_desert(42,36,'crue','papier',0));equide(s,19,42,1.05,-1,'loup',1,'lin','noir');x,y,k=48,48,1.
    buste_humain(s,x=x,y=y,k=k,peau='acajou',v='maigre',perr=None,homme=1,fard=None,kohl=0,levres='acajou',iris='brunf',age=.79,mc=-.5,se=1.5,si=.5,nw=1.25,po=1.04,rangs=None,tenue=None,l=29,oreilles=1,couronne=lambda s:ras(s,x,y,k,'loup'))
    X,Y,F=loc(x,y,k);m=(np.abs(X)<11)&(Y>9.6+.03*np.clip(11-np.abs(X),0,99)**1.2)&(np.abs(X)<11.6-.12*np.clip(Y-8,0,99)**1.5*.6)&(Y<17.6)&~((np.abs(X)<4.6)&(Y>10)&(Y<14.6));s.pose(m&((np.floor(X*2)+np.floor(Y*2))%2>0),'loup',1.4,0)
    m=f(s,F([(-31,27),(-18,24),(6,36),(20,48),(-40,48)]),'papier',6,2.6);[pli(s,F([(-26+6*i,27+2*i),(-14+6*i,34+2*i),(-4+6*i,46)]),'papier',.7,1) for i in range(3)];return fin(s,a)
if __name__=='__main__':
    A=sys.argv[1:]
    if A[:1]==['--vue']: planche(A[2:] or list(PORTRAITS),A[1])
    else: print(exporter(A))
