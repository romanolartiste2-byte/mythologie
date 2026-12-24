"""portraits egyptiens, troisieme lot. python3 portraits_3.py [ids] : exporte ; python3 portraits_3.py --vue fichier.png [ids] : planche
Pieces nouvelles : visage_p (profil humain de bas-relief), perruque_p, couronne_p, felin_p, belier_p, cobra_p, et des fonds propres au lot"""
import sys
from tetes import *
def pret(s): return s,s.c.copy()
def fin(s,a,**k): lisere(s,a,**k);return s
def nu(r='lapis',x=42,y=38,ton=1.,g=2.3):
    s=Toile(W,H);s.a[:]=True;s.pose(yy>-1,r,np.clip(ton+g*_lum(x,y)+BB*.9,1,5),0);return s
def _lum(x,y,rx=52,ry=46): return np.clip(1-np.hypot((xx-x)/rx,(yy-y)/ry),0,1)
# ================================================================= profil humain
P0=dict(nez=0,busque=0,lev=0,men=0,front=0,fuite=0,joue=0,ew=1,eh=1,et=0,sb=1,se=1,h=1)
def visage_p(s,x,y,k=1,sx=1,peau='cuivre',iris='brunf',fard='turquoise',levres='cornaline',age=0,barbe=None,crane=1,cou=1,oreille_=1,boucle=None,**kw):
    """visage de profil, oeil de face comme sur les reliefs ; (x,y) : centre du crane a hauteur des yeux ; reperes : nez vers +14, menton 18"""
    v={**P0,**kw};X,Y,F=loc(x,y,k,sx);n=R['noir'][0];N,B,L_,M_,Fr,C_=v['nez'],v['busque'],v['lev'],v['men'],v['front'],v['joue']
    if cou: f(s,F([(-9,6),(-9.4,16),(-11,28),(8,28),(5,20),(4,13)]),peau,7*k,2.2)
    if cou: module(s,(X>-7)&(X<6)&(Y>17-.35*X)&(Y<19.6-.3*X),peau,-1)
    dos=[(-12.6,-1),(-12.8,-9),(-7,-16.4),(0,-18)] if crane else [(-10,-1),(-10,-9),(-6,-14),(0,-16)]
    P=[(2,16.4+M_*.4),(-3,13.4+C_),(-7,9),*dos,(5.4,-16.4+Fr*.2),(9.2+Fr-v['fuite'],-11),(10+Fr*.6,-5.6),(9.6+B*.4,-2.6),(11.6+N*.4+B,1.6),(14.2+N,5.2),(13.6+N,7),(10.9,7.7),(11.2,8.8),(12.6+L_,10.4),(11.2,11.7),(12.3+L_,13.2),(10.4,15),(11+M_,17),(9.4+M_,19.4+.3*M_),(6,19.4+.2*M_)]
    m=s.masque(F([(a,b*v['h'] if b>0 else b) for a,b in P]));t=np.full(SH,4.)+BB*.35;g=X*sx
    t-=(g>4.)*.9;t-=(g>10)*.6;t+=1*ell(X,Y,4,-11,4,3)*(1 if sx<0 else .6);t+=.9*ell(X,Y,5,5.6,2.8,1.8);t-=.9*ell(X,Y,1.5,11,3.4,3.6);t-=(Y>16.2-.25*X)*(X<8);t+=ell(X,Y,12.6+N*.8,4,1.1,2.2);t-=.9*ell(X,Y,9.2,-2.4,1.8,1.6);t-=.8*ell(X,Y,10.4,14.8,1.8,.8);t+=.7*ell(X,Y,9,17,1.6,1.3)
    if age:
        for Q in([(7,7),(8,9.6),(7.4,12.6)],[(1,1.6),(3.6,3),(6.4,2.8)],[(3,-12),(7,-12.6),(9.4,-11.4)],[(3.4,-9.4),(7,-10),(9.6,-8.8)]): t-=1.3*age*trait(s,F(Q),.5)
    s.pose(m,peau,t,1)
    s.pose(m&ell(X,Y,11.2+N*.8,6.2,1.7,1.3),peau,3.4 if sx<0 else 2.8,0);s.pose(m&ell(X,Y,11.8+N*.8,7.,.9,.5),peau,1,0)
    LV=[tuple(int(a*.6+b*.4) for a,b in zip(p,q)) for p,q in zip(R[levres],R[peau])];s.pose(m&(X>7.9)&(Y>9.1+.12*(13-X))&(Y<11.8),LV,2.8,0);s.pose(m&(X>8.3)&(Y>=11.8)&(Y<13.9-.2*(12-X)),LV,3.9,0);s.ligne(F([(7.4,11.3),(9.6,11.8),(12,11.7)]),R[peau][1],1)
    # oeil : amande de face, trait de khol vers la tempe
    ew,eh=3.6*v['ew'],2.*v['eh'];u=(X-5.3)/ew;yc=Y+1.+v['et']*-u;b=np.clip(1-np.abs(u)**2.1,0,1);ht,bs=-eh*b**.75,eh*.62*b**.8;o=(np.abs(u)<1)&(yc>ht)&(yc<bs)&m
    if fard: s.pose((np.abs(u)<1.1)&(yc<ht)&(yc>ht-2)&m,fard,3.4,0)
    if FERME[0]: s.pose(o,fard or peau,4,0);s.c[(np.abs(u)<1.02)&(yc>bs-.45)&(yc<bs+.55)&m]=n
    else:
        s.pose(o,'lin',4.9-.8*(yc<ht+.8),0);ci=np.hypot(X-5.9,yc+.3);s.pose(o&(ci<1.8),iris,3+1.7*(yc>.1),0);s.c[o&(ci<.9)]=n;s.px([x+sx*5*k],[y-1.9*k],R['lin'][6],2 if k>.7 else 1)
    s.c[(np.abs(u)<1.05)&(yc<=ht+.28)&(yc>ht-.75)&m]=n;s.c[(np.abs(u)<1)&(yc>=bs-.05)&(yc<bs+.55)&m]=n;s.c[(u<-.85)&(u>-2.2)&(np.abs(yc+.05-.2*(u+1))<.75+.22*(u+1))&m]=n
    s.c[(X>-1.6)&(X<9.7)&(np.abs(Y+6.1+v['sb']*np.sin(np.clip((X+1.6)/11,0,1)*math.pi)-.05*X)<.72*v['se'])&m]=n if age<.8 else R['argent'][3]
    if oreille_: f(s,F([(-3.6,-3.4),(-1.6,-4),(-.2,-2),(-.8,2),(-2.2,4.6),(-3.6,3),(-4.4,-.6)]),peau,2*k,2.8);s.ligne(F([(-2.6,-2.4),(-1.6,-1),(-2.4,1.8)]),R[peau][2],1);(disque_(s,*F([(-2.4,6.6)])[0],1.8*k,boucle,2.7) if boucle else 0)
    if barbe is not None: X2,Y2,G=loc(x+sx*8.6*k,y+18*k*v['h'],k,sx);m=s.masque(G([(-2,-.6),(2.4,-.8),(3.4,8),(4.8+barbe*2,14),(3.4+barbe*3.4,16.6),(1.2+barbe*1.6,16),(-.6,12)]));s.pose(m,'jais',s.vol(m,2.6*k,amb=2.5)-1.3*((Y2/2)%1<.3),1);s.ligne(F([(6,17),(1,8),(-1.6,1)]),R['jais'][1],1)
def perruque_p(s,x,y,k=1,sx=1,r='jais',st='tripartite',bout='or',bas=31,dos=0,p=1.75):
    """perruque de profil. dos=1 avant le visage (tombant arriere) ; puis dos=0 (calotte et pan avant, oreille degagee). st : tripartite, courte, bouclee"""
    X,Y,F=loc(x,y,k,sx)
    if dos:
        if st=='tripartite': m=f(s,F([(-10,-14),(-16.6,-4),(-17.6,10),(-17,bas-4),(-6,bas-3),(-5,0)]),r,5*k,2);s.pose(m&(((X+.1*Y)/p)%1<.3),r,1.4,0)
        return
    if st=='tripartite': P=[(9.8,-9.4),(9,-15.6),(3,-20.6),(-5,-20.8),(-13,-16.4),(-17,-7),(-17.4,3),(-8,6),(-5.6,-1),(-4.2,-6),(0,-7.4)]
    else: P=[(9.8,-8.8),(8.6,-15.6),(3,-20.2),(-5,-20.6),(-13,-16),(-16.4,-7),(-15.6,4),(-12,9),(-6,8),(-5.4,-1),(-4,-5.8),(1,-6.6)]
    m=s.masque(F(P));t=s.vol(m,7*k,amb=2.3,force=4);A=np.arctan2(X+3,-(Y-3))
    if st=='bouclee':
        for j in range(-9,5):
            for i in range(-8,6): a,b=(i+.5*(j%2))*2.7,j*2.4;q=F([(a,b)])[0];z=np.hypot(xx-q[0],yy-q[1])<1.45*k;s.pose(z&m,r,3.3-.08*a*sx-.05*b-1.1*((xx-q[0])+(yy-q[1]))/k,0)
        e=nd.binary_dilation(m)&~m;s.c[e]=R[r][0]
    else: g=np.where(Y<2,A*9,X)/p;w=g%1;s.pose(m,r,t-1.15*(w<.3)+.6*((w>.45)&(w<.72)),1)
    if st=='tripartite':
        m=s.masque(F([(-6.4,3),(-1.2,8),(3.4,15),(4.4,bas-1),(-6.4,bas),(-8,14)]));w=(X/p)%1;s.pose(m,r,s.vol(m,4*k,amb=2.4)-1.1*(w<.3)+.5*(w>.6),1)
        if bout: s.pose(m&(Y>bas-7)&(Y<bas-1.4)&(np.abs(((Y-bas)/2.75)%1-.5)<.33),bout,3.6-.08*X*sx,0)
def couronne_p(s,x,y,k=1,sx=1,quoi='double',h=1):
    """couronnes de profil ; (x,y) comme visage_p. blanche, rouge, double"""
    X,Y,F=loc(x,y,k,sx);bord=[(10.2,-8),(4,-10.4),(-4,-8.4),(-5,-2),(-8,4),(-13,3)]
    if quoi in('double','rouge'): f(s,F([(-10,-14),(-14.4,-26),(-17,-40*h),(-13,-41*h),(-8.4,-22)]),'cornaline',3*k,2.3)
    if quoi in('double','blanche'):
        T=-26 if quoi=='double' else -20;m=f(s,F([*bord,(-14.4,-6),(-13,-16),(-8,T-6),(-6.6,T-13),(-7.4,T-17),(-4.6,T-20),(-1.6,T-17),(-2,T-13),(3,T-3),(9.6,-16)]),'lin',8*k,2.6,3.6)
    if quoi in('double','rouge'): m=f(s,F([*bord,(-15,-8),(-15.4,-19),(-12,-21),(0,-19.4),(9.6,-20.4),(12,-18.6)]),'cornaline',7*k,2.4);s.pose(m&(Y<-18.2),'cornaline',4.5,0);_sp(s,x+sx*1*k,y-18*k,k*.95,sx)
    s.ligne(spl(F(bord),30),R['or'][4],2);uraeus(s,*F([(10,-12)])[0],.72*k)
from tetes import _spirale as _sp
def tresse_p(s,x,y,k=1,sx=1,r='jais'):
    """meche de l'enfance de profil, enroulee au bout"""
    F=loc(x,y,k,sx)[2];[f(s,F([(-7+.3*i,-9+4*i),(-4.4,-11+4*i),(-1.4-.1*i,-8.6+4*i),(-4,-3.6+4*i)]),r,3*k,2.9) for i in range(8)];f(s,F([(-8,24),(-2,23.6),(-2.4,28),(-6,31.4),(-11,30.6),(-12.6,27),(-10,25.6),(-8.4,27.6),(-6.4,27)]),r,2.4*k,2.8);f(s,F([(-8.4,-9.6),(-1.4,-11),(-.8,-8),(-8,-6.4)]),'or',2*k,2.8,lisse=False)
def epaules_p(s,x,y,k,peau,tenue=None,l=29,rangs=RANGS,perles='turquoise'): torse(s,x,y,k,peau,l,tenue,cou=0);(collier(s,x,y+2.6*k,k,rangs,perles=perles) if rangs else 0)
# ================================================================= A : profils humains
@portrait('atum')
def _():
    s=nu('sethien',42,60,1.2,2.6);disque_(s,60,52,21,'cornaline',3);halo(s,60,52,34,34,(255,150,60),.45);crete(s,71,16,'jais',1.5,4,8,1);s,a=pret(s)
    f(s,[(9,20),(11.6,19.4),(12.6,90),(9.6,90)],'or',1.6,2.6);f(s,[(6.6,20),(8,16),(14,15.4),(14.4,19.6)],'or',2,2.8)
    x,y,k=43,53,.84;perruque_p(s,x,y,k,-1,'lapis',dos=1,bas=26);epaules_p(s,x+1,y,k,'cuivre',l=30);visage_p(s,x,y,k,-1,'cuivre',age=.85,barbe=1,nez=1,busque=.8,men=.2,eh=.86,fard='or',se=1.2);couronne_p(s,x,y,k,-1,'double',.95);return fin(s,a)
def cataracte():
    s=nu('turquoise',42,30,1,1.8)
    s.pose((yy>22+1.2*np.sin(xx*.5))&(yy<70),'crue',np.clip(2.2+1.3*np.sin(xx*1.15+.5*np.sin(yy*.16))+.7*np.sin(xx*2.7+1)+BB*.6-.012*yy,1,5),1);s.pose((yy>22+1.2*np.sin(xx*.5))&(yy<25+1.6*np.sin(xx*1.1)),'lin',4,0);s.pose(yy>66+1.4*np.sin(xx*.7),'crue',np.clip(3+1.6*np.sin(yy*1.7+np.sin(xx*.4))+BB*.6,1,5),0)
    for P,b in(([(-4,20),(10,14),(16,26),(13,42),(17,60),(-4,66)],2),([(88,16),(76,12),(69,24),(73,40),(67,58),(88,64)],1.7),([(-4,62),(8,57),(20,66),(24,90),(-4,90)],2.2),([(88,60),(77,58),(66,70),(62,90),(88,90)],1.9)): f(s,P,'corne',7,b,mat='pierre')
    for a,b,c in rr(8).random((70,3)):
        i,j=84*a,58+26*b;s.pose(np.hypot((xx-i)/1.6,yy-j)<.4+.7*c,'lin',4+c,0)
    return s
@portrait('satet')
def _():
    s,a=pret(cataracte());x,y,k=40,54,.84;perruque_p(s,x,y,k,1,'jais',dos=1,bas=29);epaules_p(s,x,y,k,'sable','cornaline',26);visage_p(s,x,y,k,1,'sable',nez=-.6,men=-.4,lev=.3,fard='verre',et=.35,ew=1.05,boucle='or');perruque_p(s,x,y,k,1,'jais',bas=29)
    for q,b in((1,3),(-1,2.6)):
        F=loc(x-1.6,y-13*k,k,q)[2];s.meche(*F([(8,2),(20,-12),(11,-34)]),4*k,1.2,'corne',b);Q=spl(F([(8.6,1),(13.6,-8),(14.4,-18),(12,-28)]),40);[s.px(*Q[i],R['corne'][1],2) for i in range(4,38,5)]
    couronne_p(s,x,y,k,1,'blanche');return fin(s,a)
def sig_hu(s,x,y,k): F=loc(x,y,k)[2];s.meche(*F([(-6,0),(1,-3),(5,-11)]),5.4*k,1.4,'corne',3.4)
def sig_sia(s,x,y,k):
    X,Y,F=loc(x,y,k);m=f(s,F([(-5,0),(-5,-9),(5,-9),(5,0)]),'turquoise',3*k,2.7,lisse=False);s.pose(m&(np.abs(Y+6)<.8),'or',4,0);[s.ligne(F([(a,-9),(a,-12)]),R['or'][4],2) for a in(-4,-1.4,1.4,4)]
@portrait('hu-and-sia')
def _():
    s=nu('nuitee',42,16,1,2.6);etoiles(s,30,30,'or');halo(s,42,14,26,24,(255,190,90),.5);c_disque(s,42,23,1,10,'cornaline',serpent=0);s,a=pret(s)
    for q,p,w,g,kw in((-1,'cuivre','lapis',sig_sia,dict(nez=.9,busque=.7,men=.2,fard='or',barbe=.9)),(1,'acajou','jais',sig_hu,dict(nez=-.4,lev=.8,men=-.4,fard='turquoise',barbe=0,h=.97))):
        x,y,k=42-q*21,50,.74;perruque_p(s,x,y,k,q,w,dos=1);torse(s,x-q*2,y,k,p,22,None,cou=0);collier(s,x,y+1,k*.9,RANGS[:5]);visage_p(s,x,y,k,q,p,**kw);perruque_p(s,x,y,k,q,w);g(s,x-q*2,y-20*k,1)
    m=f(s,[(-4,79),(20,80),(42,81),(64,80),(88,79),(88,90),(-4,90)],'or',6,2.4);s.pose(m&(np.abs(yy-83)<.7),'lapis',3,0);return fin(s,a)
@portrait('si-osire')
def _():
    s=fond_douat(42,40,'crue');s,a=pret(s);x,y,k=42,41,.95;epaules_p(s,x,y,k,'miel','lin',23,('or','cornaline','or','lapis'),None);visage_p(s,x,y,k,-1,'miel',nez=-1.7,men=-1,lev=.4,front=.6,joue=.4,ew=1.14,eh=1.2,sb=1.2,se=.8,fard=None,h=.93)
    X,Y,F=loc(x,y,k,-1);m=s.masque(F([(8.4,-10.6),(6,-16.8),(0,-18.4),(-7,-16.8),(-13,-9),(-12.6,-2),(-9,1),(-5.4,-6),(0,-9)]));s.pose(m,'jais',3.2+BB*1.4-.05*X,0);tresse_p(s,x,y,k,-1)
    X,Y,F=loc(28,71,1,1,-.1);f(s,F([(-13,-6),(13,-6),(13,6),(-13,6)]),'papier',4,2.7,lisse=False);[s.ligne(F([(-13,b),(13,b)]),R['papier'][2],1) for b in(-2.6,2.6)];s.ligne(F([(0,-6),(0,6)]),R['cornaline'][2],2);disque_(s,*F([(0,0)])[0],3.4,'cornaline',2.8);poing_e(s,41,76,.8,'miel',1);return fin(s,a)
# ================================================================= B : betes
def felin_p(s,x,y,k=1,sx=1,r='fauve',clair='creme',iris='or',mu=0,taches=None,gueule=0,larme='noir'):
    """felin de profil, sans criniere ; mu : museau raccourci ; taches : rampe des mouchetures ; gueule : ouverture"""
    X,Y,F0=loc(x,y,k,sx);F=lambda P:F0([(a-mu*max(0,a-8)/11,b) for a,b in P]);J=lambda P:[(a,b+gueule*max(0,a-2)/14) for a,b in P]
    f(s,F([(1,-11),(3,-18),(7,-18.6),(9,-14),(7,-8)]),r,3*k,1.9)
    if gueule: f(s,F([(2,6),(18,5)]+J([(17,8),(10,9),(3,9)])),'rouge',4*k,1.3,force=1.6)
    f(s,F(J([(-6,6),(4,7.4),(12,7.4),(17,6.8),(17.6,9.6),(14,12.6),(6,14),(-4,16)])),r,4*k,2.1);f(s,F(J([(8,8),(16.8,7.2),(17.2,9.6),(13.6,12),(7,12.8)])),clair,3*k,2.5,cont=0)
    m=f(s,F([(-13,8),(-13.4,-4),(-9,-12),(-2,-15),(4,-13.6),(8.4,-9),(12.4,-5),(18,-2.8),(20.4,.4),(19.4,3.4),(18,7),(12,7.8),(6,7),(0,12),(-7,16)]),r,9*k,2.6,4.4,mat='lionne')
    f(s,F([(10.6,1),(15,-.2),(18.8,2.6),(17.8,6.8),(12.6,7.4),(9.4,5)]),clair,3.4*k,2.8,cont=0);f(s,F([(16.6,-3),(19.4,-2.4),(21,.4),(19.6,2.4),(17.4,.6)]),'rosee' if r=='fauve' else 'noir',2*k,2.7)
    _q=[(19,2.6),(17.8,5),(13.6,6.4),(9.4,6.2),(7,4)];s.ligne(spl(F(_q),30),R['noir'][0],2 if k>.8 else 1);pli(s,F([(-3,-2),(-1,5),(4,9)]),r,.7*k,1.1)
    f(s,F([(-10,-9),(-12,-15),(-9,-20.4),(-4,-21),(-.6,-17),(-1,-11)]),r,3.4*k,2.9);f(s,F([(-8.6,-10.6),(-9.4,-15),(-7.6,-18),(-4,-18.4),(-2.8,-15),(-3.4,-10.8)]),'brunf',2.6*k,1.9,cont=0);[s.meche(*F([(-3+-1.4*i,-9.4),(-4-1.4*i,-13),(-6.4-.8*i,-15.6)]),1.8*k,.5,clair,3.6,0) for i in range(3)]
    if taches:
        for a,b,c in rr(12).random((95,3)):
            u,w=-13+26*a,-14+28*b;q=F([(u,w)])[0]
            if (u>4 and w>-9) or (u<-1 and w<-9) or (u>1 and w>4): continue
            s.pose(m&(np.hypot(xx-q[0],yy-q[1])<(.6+.45*c)*k),taches,2,0)
    s.c[m&(np.abs(X-(7.6+.55*(Y+1)))<.75)&(Y>-2)&(Y<5.4)]=R[larme][0]
    [s.px(*F([(12.4+1.9*i,3.4+.9*(i%2))])[0],R['noir'][1],1) for i in range(3)];[s.ligne(spl(F([(13,4.4+.8*i),(8,5+1.8*i),(3,4.4+2.8*i)]),14),R['lin'][5],1) for i in range(3)]
    if gueule:
        for p,l in((15.8,5),(11,2.6)): s.meche(*F([(p,5.6),(p+.3,5.6+l*.5),(p-.6,5.6+l)]),2.2*k,.6,'lin',5)
        s.meche(*F(J([(15,8),(15.4,5.6),(14.8,3.8)])),1.9*k,.6,'lin',4.6)
    oeil_b(s,*F([(6.6,-4)])[0],k,iris,sx,.18,3.2,2.1,None,3.4,0,pau=r)
@portrait('tefnut')
def _():
    s=nu('crue',50,34,1,2.2)
    for a,b,c in rr(21).random((60,3)): i,j=84*a,84*b;s.meche((i+1.4,j-3-3*c),(i+.7,j-1.5),(i,j),.7,1.5,'turquoise',3.2+c,0)
    s,a=pret(s);buste_animal(s,felin_p,x=37,y=51,k=.9,dx=1,kt=1.04,sx=1,r='sable',clair='lin',peau='cuivre',cou='sable',perr='turquoise',tenue='verre',lp=17.6,rangs=('or','turquoise','lapis','turquoise','or','verre','turquoise'),perles='lapis');c_disque(s,36,36,.9,12.4,'cornaline');return fin(s,a)
@portrait('mafdet')
def _():
    s=nu('sethien',42,40,1.3,2.6);s.pose(yy>-1,'cornaline',0,0) if 0 else 0;s,a=pret(s)
    f(s,[(10.4,8),(13.4,8),(13.4,90),(10.4,90)],'bois',2,3.4,lisse=False);f(s,[(12,14),(24,9),(30,14),(27,22),(20,20),(13,23)],'fer',5,2.7);s.ligne([(13,23),(20,20),(27,22),(30,14)],R['fer'][6],1);[f(s,[(9,b),(15,b-1.4),(15,b+1),(9,b+2.4)],'papier',1.6,2.8,lisse=False) for b in(12,15.4,18.8,22.2)]
    x,y,k=40,48,1.02;corps(s,[(84,14),(74,30),(76,44),(64,53)],3.6,4.4,'verre',None,1,amb=2);torse(s,x-2,y,k,'fauve',25,None,cou=0);f(s,loc(x,y,k)[2]([(-13,4),(-14,34),(9,34),(8,8)]),'fauve',9,2.1,mat='lionne');M=loc(x,y,k)
    for u,w,c in rr(3).random((60,3)):
        q=M[2]([(-26+50*u,17+20*w)])[0];d=np.hypot(xx-q[0],yy-q[1]);s.pose((d<1.5)&np.all(np.isin(s.c,np.array(R['fauve'][1:])),2),'brunf',2,0)
    collier(s,x-2,y+1,.9,('or','cornaline','or','lapis','or'),perles='or');felin_p(s,x,y,k,1,'fauve','creme','or',.55,'brunf',gueule=5)
    corps(s,[(66,51),(56,55),(50,63),(58,72),(70,72)],4,3.6,'verre',None,1,amb=2.3);serpent(s,70,71,.5,sx=1,r='verre',iris='cornaline',g=.8);felin_dents(s,x,y,k);return fin(s,a)
def felin_dents(s,x,y,k):
    F=loc(x,y,k)[2];[s.meche(*F([(p,5.8),(p+.3,8.4),(p-.5,11)]),2.4*k,.6,'lin',5) for p in(10.6,13.4)]
def belier_p(s,x,y,k=1,sx=1,r='creme',iris='or',cornes=0):
    X,Y,F=loc(x,y,k,sx);m=f(s,F([(-9,-7),(-3,-12.6),(4,-12),(10,-7.4),(15.4,0),(19.6,7),(20,11),(17,13.8),(11,13),(6,11.6),(0,14),(-8,12),(-11,2)]),r,7*k,2.6,4.4,mat='loup');module(s,m&(Y>7+.1*(X-10))&(X>6)&(Y>.7*X),r,-1);module(s,m&(np.abs(Y-.95*(X-10)-1.2+3)<1.2)&(X>5),r,.8)
    f(s,F([(17,6.4),(19.8,7.4),(20,10),(17.6,10)]),'rosee',2*k,2.2,cont=0);s.px(*F([(18.6,8.4)])[0],R['noir'][0],2);s.ligne(spl(F([(19.4,11.6),(15,11),(11.6,9.8)]),20),R['noir'][0],1)
    f(s,F([(-3,-6),(-8,-8),(-15,-4),(-17,1),(-11,1.6),(-4,-1)]),r,3*k,2.6);f(s,F([(-5,-4.8),(-9,-5.4),(-14,-2),(-10,-.4)]),'rosee',2*k,2.1,cont=0)
    for i in range(5): q=F([(-5.4+3.1*i,-11.4-1.4*math.sin(i*.8)+.9*max(0,i-2))])[0];disque_(s,*q,2.3*k,'lin',2.8)
    oeil_b(s,*F([(6,-4)])[0],k,iris,sx,.25,3.1,2.1,'h',3,pau=r)
@portrait('banebdjedet')
def _():
    s,a=pret(fond_papyrus(42,38,'lapis',((5,40,1),(79,36,1))));torse(s,42,52,.9,'acajou',29,None,cou=0);f(s,[(29,34),(55,34),(60,60),(54,72),(30,72),(24,60)],'creme',12,2.2,mat='loup')
    for j in range(6):
        for i in range(-5,6): b=30+6.6*j;disque_(s,42+(i+.5*(j%2))*4.4,b+4,2.7,'creme',2.4) if abs(i+.5*(j%2))*4.4<10+j*1.4 else 0
    collier(s,42,58,.98);cornes_belier(s,42,23.4,1,'corne',36)
    for q in(-1,1): belier_p(s,42+q*12.6,32.6,.76,q,'papier' if q>0 else 'lin','cornaline')
    for q in(-1,1): belier_p(s,42+q*16,54,.98,q,'creme','or')
    f(s,[(35,24.6),(49,24.6),(48,20),(36,20)],'or',3,2.6,lisse=False);c_disque(s,42,20,.8,9.6,'cornaline',serpent=1);return fin(s,a)
def capuchon(s,x,y,k,r,motif,ventre='papier',mat='or'):
    """capuchon de cobra dresse, sans tete ; y : base de la tete"""
    X,Y,F=loc(x,y,k);m=f(s,F(sym([(6,-6),(15,-2),(21,8),(21.6,20),(17,32),(13,46)])),r,9*k,2.4,mat=mat);A=np.abs(X);c=m&(A<6.4-.02*Y);s.pose(c,ventre,3.7-.1*X-1.5*((Y%3.2)<.7),0);s.c[m&(np.abs(A-6.8+.02*Y)<.4)]=R['noir'][0];v=(Y+.5*A)/3.8;n=np.floor(v).astype(int);z=nd.binary_erosion(m,iterations=int(1.9*Z*k))&(A>7.8)
    for i,q in enumerate(motif): s.pose(z&(n%len(motif)==i)&(v%1>.18),q,3.6-.07*X-.9*(v%1>.8),0)
    return m
@portrait('meretseger')
def _():
    s=nu('lotus',42,60,.9,1.6);etoiles(s,34,50,'or');m=f(s,[(-6,70),(8,54),(20,46),(26,26),(40,3),(56,25),(66,45),(78,52),(92,68),(92,92),(-6,92)],'terre',26,2,3,mat='pierre',lisse=False)
    for i,b in enumerate((22,34,47,60)): module(s,m&(np.abs(yy-b-2*np.sin(xx*.35+i)-.02*(xx-42)**2*.4)<.8),'terre',-1)
    s,a=pret(s);capuchon(s,42,44,1.52,'fauve',('cornaline','or','lapis'),mat='or');perruque(s,42,42,.8,'jais','enveloppante',dos=1,b=22);visage(s,42,42,.8,'acajou','losange',iris='or',fard='or',homme=0,pa=.5,mc=0,mf=1.05,mw=.86,se=.9);perruque(s,42,42,.8,'jais','enveloppante',dos=0,b=22,bout='or');bandeau(s,42,33.6,.8,'or','cornaline');uraeus(s,42,31.6,.95);return fin(s,a)
@portrait('wadjet')
def _():
    s,a=pret(fond_papyrus(42,38,'verdure',((8,26,1),(75,22,1.1))))
    corps(s,[(46,76),(62,75),(74,69),(76,58),(69,51),(64,56),(68,61)],5,1.,'verre',None,1,amb=2.4);capuchon(s,40,44,1.08,'verre',('turquoise','or','lapis'),mat='or')
    serpent(s,41,38,.98,sx=1,r='verre',ventre='papier',iris='cornaline',g=.05,crochets=0);s.ligne([(66,39),(72,40),(74,38)],R['cornaline'][4],1);s.ligne([(72,40),(74,42)],R['cornaline'][4],1)
    x,y,k=40,32,.74;X,Y,F=loc(x,y,k);f(s,F([(-10,-10),(-13,-20),(-16,-33),(-11,-34),(-7,-18)]),'cornaline',3,2.3);m=f(s,F([(-14,3),(-15.6,-12),(-12,-14),(0,-12.4),(11,-14),(13.4,-12),(11.4,0),(0,-2.4)]),'cornaline',7,2.4);s.pose(m&(Y<-11.6),'cornaline',4.6,0);s.ligne(spl(F([(-14,2.6),(0,-2),(11.4,0)]),20),R['or'][4],2);_sp(s,x+2,y-9,.72)
    m=f(s,[(14,77),(70,77),(64,86),(54,92),(30,92),(20,86)],'or',6,2.6);v=((xx+yy*.4)/4)%1;s.pose(m&(yy>79.5)&(v<.5),'lapis',3-.04*(xx-42),0);s.pose(m&(yy>79.5)&(v>.5)&(v<.75),'cornaline',3.2-.04*(xx-42),0);return fin(s,a)
@portrait('wepwawet')
def _():
    s,a=pret(fond_desert(56,34,'cuivre','brunf',0));f(s,[(8.6,30),(11,30),(11,90),(8.6,90)],'or',1.4,2.7,lisse=False);f(s,[(1,27),(22,27),(22,30.4),(1,30.4)],'or',1.6,2.7,lisse=False)
    F=loc(12,26,.98,1)[2];f(s,F([(-9,-2),(-9.6,-8),(-5,-10.6),(2,-10),(4,-14.6),(4.6,-19.4),(6.4,-15.6),(11,-13),(10.6,-11.4),(6.6,-10.4),(6,-6),(6.4,.6),(4,.6),(3,-5),(-4,-5.4),(-5,.6),(-7.4,.6)]),'argent',2.6,2.8);s.meche(*F([(-8.6,-8),(-12,-4),(-11,2)]),2,.9,'argent',2.6);uraeus(s,22,25.4,.62)
    buste_animal(s,chacal,x=43,y=53,k=.94,dx=-1,kt=1.02,sx=1,r='argent',peau='cuivre',cou='argent',perr='cornaline',bout='or',tenue='lin',lp=17,rangs=('or','turquoise','lapis','or','turquoise','or','lapis'),perles='or',iris='or');return fin(s,a)
@portrait('ammit')
def _():
    s=fond_mur(36,40,'papier','turquoise',0);s,a=pret(s);f(s,[(-6,58),(4,46),(18,44),(26,60),(24,92),(-6,92)],'hippo',12,2.2,mat='pierre')
    x,y,k=32,46,1;f(s,[(16,56),(34,58),(50,66),(56,90),(8,90)],'fauve',12,2.4,mat='lionne')
    for j in range(4):
        for i in range(12): u=math.radians(60+i*200/11);c,d=math.cos(u),math.sin(u);s.meche((x-1+(9+j*0)*c,y+6-9*d),(x-3+(15+2.4*(3-j))*c-1,y+8-(14+2*(3-j))*d),(x-5+(19+4*(3-j))*c-2,y+13-(16+4*(3-j))*d),6.4,1.4,'roux' if (i+j)%3 else 'brun',2.1+.25*j-.5*c)
    f(s,loc(x,y,1.04)[2]([(-2,6),(8,4),(27,3),(25,14),(16,16),(4,13)]),'rouge',6,1.4,force=2)
    crocodile(s,x,y,1.04,sx=1,r='croco',iris='or',g=17,cou=0);F=loc(x,y,1.04)[2]
    f(s,F([(8,8),(18,5.4),(31,4.6),(31,16),(22,17),(10,14.6)]),'rouge',5,1.5,force=1.6,cont=0) if 0 else 0
    m=f(s,[(15,28),(23,33),(19,48),(22,62),(26,74),(12,76),(7,60),(8,42)],'lapis',3,2.7);s.pose(m&(((yy+.3*xx)%4.4)<2.2),'or',3.6-.05*xx,0);s.ligne([(66,10),(66,14)],R['or'][4],1)
    f(s,[(44,11),(84,7),(84,9.6),(44,13.4)],'or',1.4,2.6,lisse=False);[s.ligne([(66,11),(q,21)],R['or'][4],1) for q in(57,75)];f(s,[(55,21),(77,21),(72,25.6),(60,25.6)],'or',2.4,2.7);f(s,[(62,22),(60,18.4),(60.4,14),(63.6,12.6),(63.4,10),(68.6,10),(68.4,12.6),(71.6,14),(72,18.4),(70,22)],'cornaline',4,2.7);[f(s,ell(xx,yy,66+q*6.6,14.4,1.7,1.5),'cornaline',1.4,2.8) for q in(-1,1)];s.pose((np.abs(xx-66)<2.6)&(np.abs(yy-10.6)<.7),'or',4,0);return fin(s,a)
def fond_eau():
    s=nu('scarabee',42,18,1.1,2.8)
    for a,w in((6,8),(26,5),(46,10),(68,6)): s.pose((np.abs(xx-a-.35*(yy))<w*(.35+yy/120))&(yy<70),'scarabee',np.clip(2.5+1.8*_lum(42,10,50,56)+BB*.8,1,5),0)
    for a,b,c in rr(15).random((26,3)): (disque_(s,84*a,70*b,.7+1.1*c,'scarabee',3.6),s.px([84*a-.4],[70*b-.5],R['lin'][6],1)) if c>.35 else None
    for a in range(0,90,5): s.meche((a,90),(a+3*math.sin(a),76),(a+5*math.sin(a*2),66+6*math.sin(a*1.3)),3,.7,'verre',1.7,1)
    return s
@portrait('undying-serpent')
def _():
    s,a=pret(fond_eau())
    for q in(-1,1):
        P=[(42+q*8,84),(42+q*26,81),(42+q*36,68),(42+q*33,52),(42+q*22,47),(42+q*8,56)];corps(s,P,6,3 if 0 else 4.6,'turquoise','papier',q,amb=2.1)
        for (c,d),(e,g) in(((q*36,57),(q*3,-1)),): f(s,[(42+q*30,60),(42+q*43,57),(42+q*43,61),(42+q*30,64)],'or',2,3)
    x,y,k=42,34,1.18;cobra(s,x,y,k,'crue','or',('turquoise','scarabee','crue'),langue=0);X,Y,F=loc(x,y,k)
    f(s,F(sym([(4.6,-5),(4.4,-1),(2.6,2.4)])),'rouge',3,1.6,force=1.8);[s.meche(*loc(x,y,k,q)[2]([(3,-5),(3.3,-1),(2.8,3.4)]),2.4,.7,'lin',5) for q in(-1,1)];s.ligne(F([(0,0),(0,6)]),R['cornaline'][4],2);[s.ligne(F([(0,6),(q*2.4,9.4)]),R['cornaline'][4],1) for q in(-1,1)]
    for q in(-1,1): s.meche(*loc(x,y,k,q)[2]([(1.6,-9),(5.4,-14.4),(9.4,-14.6)]),3,.8,'crue',2.6)
    m=np.hypot((X)/19,(Y-24)/99)<1;v=np.abs(Y-23-.8*np.sin(X*1.4));b=np.abs(X)<17.2;s.pose(b&(v<1.9),'papier',3.9-.05*X+BB*.8,1);s.pose(b&(v<.45),'or',2,0)
    f(s,[(17,70),(67,70),(67,92),(17,92)],'fer',5,2.2,lisse=False);f(s,[(21,74),(63,74),(63,92),(21,92)],'bronze',4,2.6,lisse=False);f(s,[(26,78),(58,78),(58,92),(26,92)],'or',4,2.8,lisse=False);f(s,[(33,82),(51,82),(51,86.4),(33,86.4)],'papier',2,3,lisse=False);[f(s,[(p,81),(p+3,81),(p+3,87.4),(p,87.4)],'cornaline',2,2.8,lisse=False) for p in(31,50)]
    return fin(s,a)
# ================================================================= C : dieux et groupes
R['boue']=hx('080608 1c1412 32241c 4c382a 6c5440 988064 d0bc94');R['fleuve']=hx('04141c 0c3444 145868 208088 48a8a0 88d0bc d4f4e0')
@portrait('tatenen')
def _():
    s=nu('crue',42,34,1.1,2.4);f(s,[(-8,92),(-6,72),(8,60),(24,54),(60,54),(76,60),(90,72),(92,92)],'boue',14,1.9,mat='pierre');s.pose(yy>79+1.2*np.sin(xx*.3),'scarabee',2+1.4*(np.sin(yy*2+np.sin(xx*.3))>.5)+BB*.5,1)
    for a,b in((6,63),(14,59),(72,60),(79,65)): [s.meche((a,b+3),(a+q*1.5,b-4),(a+q*4,b-8),2,.6,'verre',3) for q in(-1,0,1)]
    s,a=pret(s);k=.84
    for q in(-1,1): plume_autruche(s,42+q*5,31,27,1,q,'lin',.05,5)
    buste_humain(s,y=51,k=k,peau='boue',v='carre',perr=('tripartite','crue'),homme=1,barbe=('jais',1),fard='verre',iris='verre',levres='terre',l=29,rangs=('or','verre','or','cornaline','turquoise','or'),couronne=lambda s:(cornes_belier(s,42,32,1,'corne',30),bandeau(s,42,41.6,k,'or',None),c_disque(s,42,33,.9,8,'or',serpent=0)))
    for q in(-1,1): s.meche((42+q*22,74),(42+q*21,66),(42+q*25,63),2,.6,'verre',3.4)
    return fin(s,a)
@portrait('hapi')
def _():
    s=nu('papier',42,20,1.6,2.6);s.pose(yy>50+.8*np.sin(xx*.4),'fleuve',np.clip(2+1.7*(np.sin(yy*1.9+1.6*np.sin(xx*.2+yy*.5))>.5)+BB*.7,1,5),1)
    for a,b in((5,54),(79,56)): lotus(s,a,b,1.1)
    s,a=pret(s);x,y,k=42,37,.68
    for u,h,w in((-.5,19,.62),(.5,19,.62),(-.25,24,.72),(.25,24,.72),(0,27,.8)): X,Y,F=loc(x,y-12,1,1,u);s.ligne(F([(0,0),(0,-h*.6)]),R['verre'][3],2);q=F([(0,-h*.42)])[0];s.meche(F([(0,0)])[0],F([(0,-h*.3)])[0],q,2,1.6,'verre',2.8);X,Y,G=loc(*q,w,1,u);m=f(s,G([(-1.4,2),(-4,-3),(-9,-8),(-8,-10),(0,-11.4),(8,-10),(9,-8),(4,-3),(1.4,2)]),'verre',4,2.8);s.pose(m&(np.abs((np.arctan2(X,3-Y)*7)%1-.5)>.34),'verre',2,0);s.pose(m&(Y<-8.4),'or',3.6,0)
    perruque(s,x,y,k,'lapis',dos=1,b=27)
    f(s,sym_x(x,[(5,44),(9,52),(20,53.6),(24,60),(23.6,72),(18,90)]),'fleuve',9,2.4);f(s,sym_x(x,[(6,62),(16,66),(19.6,76),(16,92)]),'fleuve',11,3,cont=1)
    for q in(-1,1): f(s,ell(xx,yy,x+q*9.6,64,7.4,7.6),'fleuve',6,3 if q<0 else 2.5);s.pose(ell(xx,yy,x+q*11,67.6,1.5,1.2),'fleuve',1.6,0)
    collier(s,x,y+1,k*.92);visage(s,x,y,k,'fleuve','rond',iris='or',fard='or',homme=1,barbe=('jais',0),levres='lotus',ma=1.18,me=1.25);perruque(s,x,y,k,'lapis',dos=0,b=27);oreille(s,x,y,k,'fleuve')
    f(s,[(8,77),(76,77),(73,82),(11,82)],'or',3,2.6,lisse=False)
    for a,c in((17,'cornaline'),(24,'verre'),(60,'verre'),(67,'cornaline')): disque_(s,a,74,3.6,c,2.6)
    for q in(-1,1): poing_e(s,x+q*28,80,.72,'fleuve',q);ankh(s,x+q*9,77,.0001) if 0 else 0
    f(s,[(34,77),(36,70),(35,66),(49,66),(48,70),(50,77)],'turquoise',4,2.7);return fin(s,a)
def sym_x(x,P): return [(x+a,b) for a,b in P]+[(x-a,b) for a,b in P[::-1]]
@portrait('aten')
def _():
    s=nu('gres_',42,26,1.6,2.8);g=bruit(41,2,2,SH);s.pose(yy>-1,'gres_',np.clip(1.8+2.6*_lum(42,24,60,60)+BB*.7+.2*g,1,5),0);halo(s,42,24,40,36,(255,220,110),.55);s,a=pret(s)
    for i in range(13):
        u=math.radians(6+i*168/12);c,d=math.cos(u),math.sin(u);L=28+13*max(0,d)**2
        p,e=(42+15*c,26+15*d),(42+L*c,26+L*d);n=(-d,c);f(s,[(p[0]+n[0]*.8,p[1]+n[1]*.8),(e[0]+n[0]*1.7,e[1]+n[1]*1.7),(e[0]-n[0]*1.7,e[1]-n[1]*1.7),(p[0]-n[0]*.8,p[1]-n[1]*.8)],'or',2,4.6,lisse=False,cont=0);X,Y,F=loc(*e,.92,1 if c<0 else -1,(u-math.pi/2)*(1 if c<0 else -1))
        s.meche(*F([(1,1.6),(3.4,3),(3.2,6.6)]),1.7,.9,'cuivre',3.4);f(s,F([(-1.5,-.6),(1.5,-.6),(2.2,3),(1.9,6),(1.1,9.6),(-1.2,10),(-2.2,6),(-2.2,3)]),'cuivre',2,3.2);s.ligne(F([(0,5.4),(0,9)]),R['cuivre'][2],1)
        if i in(2,6,10): ankh(s,42+(L+14)*c,26+(L+14)*d,.72,'turquoise')
    disque_(s,42,26,18,'or',2.5);m=np.hypot(xx-42,yy-26)<15.6;s.pose(m,'cornaline',s.vol(m,15,amb=3.2,force=3),0);uraeus(s,42,44,1.15);return fin(s,a)
R['gres_']=hx('140c0c 4c3024 7a5236 a87a4c cca06a e8c890 fcecc0')
@portrait('meskhenet')
def _():
    s=nu('lotus',42,34,1,2.6);s,a=pret(s);flammes(s,4,10,34,12,1,4,3);flammes(s,74,80,34,12,1,4,5)
    for b in(7,77): f(s,[(b-5,34),(b+5,34),(b+2,38),(b-2,38)],'or',2,1.8,lisse=False);f(s,[(b-.8,38),(b+.8,38),(b+.8,90),(b-.8,90)],'or',1,1.8,lisse=False)
    x,y,k=42,38,.94;perruque(s,x,y,k,'jais','tressee',dos=1,b=27);f(s,loc(x,y,k)[2](sym([(6.2,8),(6,24)])),'ambre',5,2.6)
    m=f(s,[(13,59),(71,59),(71,92),(13,92)],'terre',7,2.6,lisse=False,mat='pierre');f(s,[(13,59),(18,55.6),(66,55.6),(71,59)],'terre',4,4.2,lisse=False);i=(xx>16)&(xx<68)&(yy>63);s.pose(i&(yy<65.4),'turquoise',3.6,0);s.pose(i&(yy>66)&(yy<67.4),'or',4,0)
    for j,u in enumerate((21,28,35,42,49,56,63)): lotus(s,u,78,.62,'turquoise' if j%2 else 'lin')
    s.pose(i&(yy>81)&(yy<82.2),'cornaline',4,0)
    visage(s,x,y,k,'ambre','rond',iris='brunf',fard='turquoise',homme=0,mc=1.1,mf=1.1,sb=1.6);perruque(s,x,y,k,'jais','tressee',dos=0,b=22);oreille(s,x,y,k,'ambre',b='or');bandeau(s,x,28.2,k,'cornaline',None,2.6);collier(s,x,y+1,k*.7,('or','turquoise','cornaline'),perles=None);return fin(s,a)
@portrait('tayt')
def _():
    s=nu('cuivre',42,34,1.2,2)
    s.pose((np.abs((xx/2.1)%1-.5)<.27),'lin',np.clip(2+1.6*_lum(42,34)+BB*.6,1,4),0);[f(s,[(-4,b),(88,b),(88,b+3.6),(-4,b+3.6)],'bois',2,3.4,lisse=False) for b in(3,60)]
    v=(yy>44)&(yy<60);s.pose(v,'lin',2.6+1*(((np.floor(xx/1.05)+np.floor(yy/1.))%2)>0)+BB*.4,0);[s.pose(v&(np.abs(yy-b)<.8),c,3,0) for b,c in((47,'lapis'),(50,'cornaline'))]
    s,a=pret(s);x,y,k=41,43,.92;perruque_p(s,x,y,k,1,'brunf',dos=1,bas=22);m=f(s,[(2,92),(8,70),(24,60),(36,57),(54,62),(68,68),(78,92)],'lin',12,2.9,mat='lin')
    [pli(s,[(12+9*i,90),(20+7*i,76),(30+4*i,62)],'lin',.8,1.3) for i in range(6)];visage_p(s,x,y,k,1,'ambre',nez=-.9,men=-.2,lev=0,fard='lapis',boucle='or',sb=1.4,joue=.6);perruque_p(s,x,y,k,1,'brunf','courte');collier(s,x+3,y+4,k*.78,('or','lapis','or','cornaline'),perles=None)
    m=f(s,loc(x,y,k)[2]([(8,-13),(2,-20.6),(-7,-21),(-15.6,-15),(-20,-4),(-21,12),(-18,26),(-9,24),(-9,8),(-9,-4),(-3,-11)]),'lin',6,2.9);[pli(s,loc(x,y,k)[2]([(4-3*i,-17+.4*i),(-10-1.6*i,-12+2*i),(-13-1.2*i,12)]),'lin',.7,1.2) for i in range(4)];s.ligne(spl(loc(x,y,k)[2]([(8,-13),(-3,-11),(-9,-4),(-9,8),(-9,24)]),40),R['or'][4],2)
    for i in range(3): f(s,[(56-i*.6,71+4.6*i),(80,69+4.6*i),(82,73+4.6*i),(57-i*.6,75.4+4.6*i)],'lin',2,3.1-.2*i,lisse=True)
    poing_e(s,58,80,.86,'ambre',1);return fin(s,a)
@portrait('qetesh')
def _():
    s=nu('cornaline',42,36,1.,2.6);s.pose(((xx/6)%1<.12)|((yy/6)%1<.12),'cornaline',3.4,0) if 0 else 0
    for j in range(8):
        for i in range(9): u,w=i*11+(j%2)*5.5-2,j*11.5+2;m=(np.abs(xx-u)/1.8+np.abs(yy-w)/2.6)<1;s.pose(m,'or',2.6,0)
    s,a=pret(s);x,y,k=42,43,.74;P='sable'
    for q in(-1,1): s.meche((x+q*17,64),(x+q*31,68),(x+q*32,50),7.6,5.6,P,3 if q<0 else 2.5);anneau(s,x+q*32,57,3.4)
    F=lambda *z:[(x-32+c,d) for c,d in z]
    for e,h in((-5,24),(4,20),(0,12)): s.meche((x-32,50),(x-32+e*.3,40),(x-32+e,h+6),1.7,1.3,'verre',3);lotus(s,x-32+e,h+2,.62)
    for e in(0,5): P2=[(x+31+e*.6,54),(x+28+e*1.4,42),(x+34+e*.6,33),(x+27+e*1.5,23),(x+30+e*1.4,16)];corps(s,P2,1.5,1.3,'verre' if e else 'or',None,1,amb=2.6);f(s,ell(xx,yy,P2[-1][0]-.6,14.6,2.1,2.8),'verre' if e else 'or',2,3);s.px(P2[-1][0]-1.4,14,R['noir'][0],1)
    perruque(s,x,y,k,'jais','enveloppante',dos=1,b=22);torse(s,x,y,k,P,26);collier(s,x,y,k*1.16);visage(s,x,y,k,P,'coeur',iris='verre',fard='turquoise',homme=0,mf=1.3);perruque(s,x,y,k,'jais','enveloppante',dos=0,b=19,bout='or')
    for q in(-1,1): poing_e(s,x+q*32,52,.66,P,q);f(s,ell(xx,yy,x+q*12.8,59,3.4,3.4),'jais',3,2.8);s.pose(ell(xx,yy,x+q*12.8,59,1.4,1.4),'or',3.6,0)
    bandeau(s,x,34.8,k,'or','cornaline');c_lune(s,x,31,.92);return fin(s,a)
@portrait('seven-hathors')
def _():
    s=nu('turquoise',42,42,1,2.4);etoiles(s,40,40,'or');s,a=pret(s)
    L=[(10,36,.42,'miel','fin','jais'),(74,36,.42,'acajou','rond','lapis'),(27,28,.44,'cuivre','losange','brunf'),(57,28,.44,'sable','serein','jais'),(16,60,.52,'acajou','coeur','jais'),(68,60,.52,'ambre','long','brunf'),(42,57,.64,'cuivre','plein','lapis')]
    for i,(x,y,k,p,v,w) in enumerate(L):
        perruque(s,x,y,k,w,'enveloppante' if i%2==0 else 'tripartite',dos=1);torse(s,x,y,k,p,25,'cornaline' if i%2 else 'lin');collier(s,x,y,k,('or','lapis','cornaline','or'),perles=None)
        visage(s,x,y,k,p,v,iris='brunf',fard=('turquoise','lapis','or')[i%3],homme=0,nb=0,nw=.95);perruque(s,x,y,k,w,'enveloppante' if i%2==0 else 'tripartite',dos=0);bandeau(s,x,y-11*k,k,'cornaline',None,3);c_disque(s,x,y-18.6*k,k*.86,8.6,'cornaline','corne',serpent=0)
    for q in(-1,1): u,w=42+q*22,79;disque_(s,u,w,7.6,'bois',4);disque_(s,u,w,6.2,'papier',3);[disque_(s,u+7*math.cos(z),w+7*math.sin(z),1.,'or',3.4) for z in np.linspace(math.pi,2*math.pi,6)];poing_e(s,u+q*6,w+3,.5,'cuivre' if q<0 else 'ambre',q)
    return fin(s,a)
@portrait('medjed')
def _():
    s=Toile(W,H);s.a[:]=True;s.pose(yy>-1,'papyrus_',np.clip(3.+1.3*_lum(42,40,60,56)+BB*.6+.5*(((xx/2.4)%1)<.16)-.6*(((yy/3.1)%1)<.14)+.3*bruit(44,3,3,SH),1,5),0)
    [s.pose((np.abs(xx-q)<.5),'cornaline',2,0) for q in(4,6.4,78,80.4)];[signe(s,c,8+10*j,(j*3+c)%8,'noir',2) for c in(11,73) for j in range(3)];s.pose(yy>76,'cornaline',2.2+BB*.5,1)
    s,a=pret(s)
    for q in(-1,1): f(s,[(42+q*8-3,66),(42+q*8+3,66),(42+q*8+3,75),(42+q*8+(9 if q>0 else 5),78),(42+q*8+9 if q>0 else 42-8+5,80),(42+q*8-4,80),(42+q*8-3,74)],'cuivre',3,2.7)
    m=f(s,[(42,8),(52,10.6),(60,19),(64.6,34),(66.6,52),(68,68),(56,70.4),(42,71),(28,70.4),(16,68),(17.4,52),(19.4,34),(24,19),(32,10.6)],'lin',18,3.1,3.2);[pli(s,[(42+q*(7+7*i),69),(42+q*(6.4+6*i),58),(42+q*(5+5*i),50+2*i)],'lin',.8,1.2) for q in(-1,1) for i in range(3)]
    b=m&(np.abs(yy-52-.006*(xx-42)**2)<2);s.pose(b,'cornaline',3.6-.05*(xx-42),1);f(s,ell(xx,yy,42,52,3.4,3),'cornaline',3,3);[s.meche((42+q*2,53),(42+q*5,58),(42+q*4,64),3,1.6,'cornaline',3) for q in(-1,1)]
    n=R['noir'][0]
    for q in(-1,1):
        X,Y,F=loc(42+q*9.6,31,1.28,q);u=X/6;h=np.clip(1-u*u,0,1);o=(np.abs(u)<1)&(Y>-3.2*h**.7)&(Y<2.6*h**.8);s.c[nd.binary_dilation(o,iterations=2)]=n
        if FERME[0]: s.pose(o,'lin',3.4,0);s.c[(np.abs(u)<1)&(Y>1.6*h)&(Y<2.8*h**.8)]=n
        else: s.pose(o,'lin',5.4,0);c=np.hypot(X+.4,Y+.2);s.c[o&(c<2.9)]=n;s.px([42+q*9.6-1.4],[29.6],R['lin'][6],2)
        s.c[(X>4.6)&(X<8.4)&(np.abs(Y-.5-.2*(X-5))<.5)]=n;s.c[(np.abs(X)<6.8)&(np.abs(Y+6.4+1.4*np.cos(X*.24))<.75)]=n
    return fin(s,a,k=.5)
R['papyrus_']=hx('140c08 5a3c1c 8c682e b08a48 ccaa66 e4c88c fcecb8')
@portrait('shezmu')
def _():
    s=nu('lotus',42,38,.9,1.5);f(s,[(-4,2),(30,5),(56,3),(90,6),(90,8.4),(56,5.6),(30,7.6),(-4,4.8)],'bois',2,3)
    def grappe(x,y,n):
        for j in range(n): [disque_(s,x+(i-(n-j-1)/2)*4,y+3.4*j,2.4,'cornaline' if 0 else 'vin',2.7) for i in range(n-j)]
        [s.meche((x,y-3),(x+q*5,y-8),(x+q*9,y-1),5,1.4,'verre',2.8) for q in(-1,1)]
    for u,w,n in((9,13,4),(75,14,4),(24,9,3),(61,9,3)): grappe(u,w,n)
    s,a=pret(s);x,y,k=42,49,.96;nemes(s,x,y,k,'lin','vin',dos=1);torse(s,x,y,k,'terre',33,None);collier(s,x,y,k,('or','vin','or','cornaline','or'),perles='or');visage(s,x,y,k,'terre','plein',iris='or',fard=None,levres='rouge',homme=1,si=1.3,se=1.6,mc=-.5,pa=.5,ma=1.25);nemes(s,x,y,k,'lin','vin');oreille(s,x,y,k,'terre')
    for j in range(3): [disque_(s,x+(i-(2-j)/2)*2.6,y-13.4+2.2*j,1.6,'vin',3) for i in range(3-j)]
    X,Y,F=loc(74,60,1,1,.12);f(s,F([(-3,4),(-4,-10),(-1,-24),(4,-31),(4.6,-16),(3.6,4)]),'fer',4,2.7);f(s,F([(-3,4),(3.4,4),(3,18),(-2.4,18)]),'bois',2,3.2,lisse=False);s.meche(*F([(3.6,-20),(4.6,-12),(3.4,-2)]),1.8,1,'rouge',3,0);poing_e(s,73,70,1,'terre',-1);return fin(s,a)
R['vin']=hx('10040e 3c0c28 6c1638 a02c50 cc5674 ec94a4 ffd8d8')
# ================================================================= D : mortels
def mur_clair(r='gres_'): s=nu(r,42,38,1.3,2);[s.pose((np.abs(yy-b)<.3)|((np.abs((xx+(j%2)*10)%20-10)<.3)&(yy>b)&(yy<b+12)),r,1.6,0) for j,b in enumerate(range(4,84,12))];return s
def cheveux(s,x,y,k,r,haut=-13,l=12.8):
    """cheveux ras ; haut : ligne du front"""
    X,Y,F=loc(x,y,k);m=s.masque(F(sym([(5,-18.4),(l-1,-14),(l+.4,-6),(l,0),(l-1.6,-3),(l-2.4,-8),(5,haut)])));s.pose(m,r,2.6-.07*X+BB*1.5,1);return m
@portrait('djedi')
def _():
    s=mur_clair('corne');halo(s,58,56,24,26,(255,220,120),.4);s,a=pret(s);x,y,k=37,41,.94;torse(s,x,y,k,'cuivre',31,None);f(s,sym_x(x,[(10,76),(24,80),(25,92)]),'lin',5,2.8)
    [pli(s,[(x+q*4,68+3*i),(x+q*12,70+3*i),(x+q*20,67+3*i)],'cuivre',.8,1.2) for q in(-1,1) for i in range(2)]
    visage(s,x,y,k,'cuivre','plein',iris='brunf',fard=None,kohl=0,age=1,homme=1,nw=1.45,pa=1,eh=.85,ma=1.28,nl=1,mf=.8,mc=1.1,se=1.7);oreille(s,x,y,k,'cuivre')
    for q in(-1,1): F=loc(x,y,k,q)[2];[s.meche(*F([(11+.4*i,-9+2.8*i),(15,-10+3*i),(17.4-.3*i,-6+3.4*i)]),3.6,1,'lin',3.6-.4*(q>0)) for i in range(4)];pli(s,F([(4.6,2),(7,3.4),(10,2)]),'cuivre',.7,1.4)
    [s.meche(*loc(x,y,k)[2]([(u*8.6,14.6+1.6*(1-u*u)),(u*9,19),(u*6,23+5*(1-u*u))]),3.4,1,'lin',3.6-.5*u) for u in np.linspace(-1,1,9)]
    ligne=[(60,80),(58,72),(63,64)];f(s,[(46,78),(52,70),(62,68),(72,72),(82,66),(80,80),(66,88),(50,88)],'creme',7,2.8,mat='plume');[s.meche((60+3*i,73+i),(68+3*i,75+2*i),(78+2*i,73+3*i),5,1.4,'brunf',3) for i in range(3)]
    s.meche((55,74),(50,64),(58,56),5.6,4.2,'creme',3.2,1,False);s.pose((np.abs(yy-61.6+.4*(xx-54))<1.)&(np.abs(xx-54.6)<3.6),'or',5.4,0);f(s,[(53,56),(54,50),(59,48.6),(63,51),(63,55),(58,58)],'creme',3,3);f(s,[(62,51),(70,54.4),(62.6,55.6)],'cornaline',2,3);disque_(s,59.4,52,1.,'noir',1);
    poing_e(s,55,82,1,'cuivre',1);return fin(s,a)
@portrait('hatshepsut')
def _():
    s=nu('azur',42,26,2.,2.2);f(s,[(-4,44),(-4,16),(8,12),(18,17),(30,9),(44,14),(58,8),(70,16),(88,11),(88,44)],'gres_',12,2.6,mat='pierre')
    for b,h in((34,10),(52,12)):
        s.pose((yy>b)&(yy<b+h),'gres_',1.4,1);[f(s,[(u,b+1),(u+3.2,b+1),(u+3.2,b+h),(u,b+h)],'lin',1.6,3.2,lisse=False) for u in range(-1,86,7)];s.pose((yy>b-2.4)&(yy<b+.6),'lin',4,1)
    s.pose(yy>64,'gres_',3.4+BB*.6,1)
    for u in(7,77): f(s,[(u-1,56),(u+1,56),(u+1.2,72),(u-1.2,72)],'bois',1,3);[disque_(s,u+c,54+d,4,'verre',2.5) for c,d in((-3,1),(3,0),(0,-4))];f(s,[(u-4,72),(u+4,72),(u+3,79),(u-3,79)],'terre',3,2.7,lisse=False)
    s,a=pret(s);x,y,k=42,46,.98;nemes(s,x,y,k,dos=1);torse(s,x,y,k,'miel',26,None);collier(s,x,y,k);visage(s,x,y,k,'miel','coeur',iris='brunf',fard='lapis',homme=0,nl=.3,nb=.5,ma=.86,me=.7,mc=.8,mf=1,sb=1.7,et=.5,barbe=('lapis',0));nemes(s,x,y,k);oreille(s,x,y,k,'miel');uraeus(s,x,y-10*k,1.05)
    poing_e(s,24,80,.86,'miel',1);poing_e(s,60,80,.86,'miel',-1);return fin(s,a)
@portrait('setna')
def _():
    s=fond_douat(42,34,'verdure',0);halo(s,68,54,28,30,(120,255,200),.6);s,a=pret(s);x,y,k=40,45,.92;perruque(s,x,y,k,'jais','ronde',dos=1);torse(s,x,y,k,'acajou',31,'lin');leopard(s,x,y,k);collier(s,x,y,k,('or','lapis','or'),perles=None)
    visage(s,x,y,k,'acajou','royal',iris='brunf',fard=None,homme=1,nb=1.4,nl=1.2,ew=1.02,pa=.4,mc=0,si=.5);perruque(s,x,y,k,'jais','ronde',dos=0);oreille(s,x,y,k,'acajou');bandeau(s,x,y-10*k,k,'or',None,2.6,14.6);meche_enfant(s,x,y,k,'jais',-1)
    X,Y,F=loc(68,58,1,1,.1);f(s,F([(-9,-20),(9,-20),(9,17),(-9,17)]),'papier',5,3.4,lisse=False);[signe(s,*F([(c,-15+6.4*j)])[0],(j+3*i)%8,'lapis' if (i+j)%3 else 'cornaline',2) for i,c in enumerate((-4.6,4.6)) for j in range(5)];[f(s,F([(-11,b),(11,b),(11,b+4),(-11,b+4)]),'or',2,2.7,lisse=False) for b in(-23,16)];poing_e(s,60,70,.95,'acajou',1);return fin(s,a)
def levrier(s,x,y,k=1,sx=1,r='sable'):
    """tesem, levrier egyptien : museau tres fin, oreille dressee, collier"""
    X,Y,F=loc(x,y,k,sx);f(s,F([(-7,0),(-10,14),(-15,34),(6,34),(4,16),(4,5)]),r,6*k,2.3,mat='loup');f(s,F([(-9.6,10),(3.6,11),(4,16),(-11,15)]),'cornaline',2*k,2.7);[disque_(s,*F([(-7+3.6*i,12.6+.3*i)])[0],1.*k,'or',3) for i in range(4)]
    f(s,F([(0,-6),(1,-14),(4,-20),(5.6,-13),(5,-6)]),r,2.4*k,2.1);m=f(s,F([(-9,3),(-8.6,-4),(-3,-8),(4,-7.6),(10,-4),(20,-1),(27,1),(28,3.6),(25,5.6),(14,6.4),(6,9),(-3,10)]),r,6*k,2.7,4.4,mat='loup');f(s,F([(-7.6,-3),(-9,-11),(-6,-20),(-1.6,-13),(-.6,-6)]),r,2.6*k,2.9);f(s,F([(-5.6,-5),(-6.4,-11),(-5.4,-15.6),(-3,-11),(-2.4,-6)]),'rosee',2*k,2.2,cont=0)
    f(s,F([(25,.2),(27.6,.4),(29,2.2),(26.6,3.4)]),'noir',1.6*k,2.6);s.ligne(spl(F([(27,4),(18,4.4),(10,3.6)]),20),R['noir'][0],1);oeil_b(s,*F([(4.4,-2.6)])[0],k*.92,'brunf',sx,.1,2.8,2,None,1.6,pau=r)
@portrait('doomed-prince')
def _():
    s=nu('lapis',30,30,1.1,2.4);etoiles(s,36,40,'or');f(s,[(56,-4),(90,-4),(90,92),(56,92)],'pierre_',8,2.4,lisse=False);[s.pose((xx>57)&(np.abs(yy-b)<.35),'pierre_',1.4,0) for b in range(4,84,8)];f(s,[(65,24),(65,11),(71,6),(77,11),(77,24)],'or',3,2.6,lisse=False);f(s,[(67,24),(67,12),(71,8.6),(75,12),(75,24)],'braise',4,4,lisse=False)
    s,a=pret(s);x,y,k=31,40,.9;perruque(s,x,y,k,'brunf','bouclee',dos=1);torse(s,x,y,k,'cuivre',27,'azur');collier(s,x,y,k,('or','cornaline','turquoise','or'));visage(s,x,y,k,'cuivre','adolescent',iris='verre',fard=None,homme=1,mc=.2,si=-.5);perruque(s,x,y,k,'brunf','bouclee',dos=0);oreille(s,x,y,k,'cuivre');bandeau(s,x,y-9.6*k,k,'or','turquoise',2.6,14.6)
    levrier(s,58,57,.9,1,'papier');return fin(s,a)
R['pierre_']=hx('0c0c16 2a2c3e 464a60 686e84 9298a8 bcc2c8 e8ecea')
@portrait('wenamun')
def _():
    s=nu('argent',30,20,1.2,2);s.pose((bruit(33,3,12,SH)>.6)&(yy<44),'argent',1.8+BB*.8,0);f(s,[(44,45),(54,49),(76,49),(88,42),(88,60),(50,60)],'bois',4,3.6);f(s,[(64,4),(66,4),(66.6,50),(63.6,50)],'bois',1.4,3.4);f(s,[(48,9),(82,6),(84,12),(80,34),(52,37),(47,22)],'papier',9,2.7);[pli(s,[(54+7*i,9-i*.6),(53+7*i,20),(56+6*i,35)],'papier',.7,1.2) for i in range(4)];f(s,[(46,8),(83,5),(83,7),(46,10)],'bois',1.2,3.6)
    for b,q in((50,0),(58,3),(66,1)): m=yy>b+2.2*np.sin(xx*.32+q)+1.2*np.sin(xx*.8+q);s.pose(m,'mer',np.clip(2.4+.12*(b-yy)+1.6*(yy<b+2+2.2*np.sin(xx*.32+q)+1.2*np.sin(xx*.8+q))+BB*.7+1,1,6),1)
    s,a=pret(s);x,y,k=36,43,.96;torse(s,x,y,k,'terre',28,'lin');X,Y,F=loc(x,y,k);f(s,F([(-28,27),(-15,22),(-7,22),(8,30),(22,44),(-28,46)]),'terre_',6,2.6);visage(s,x,y,k,'terre','maigre',iris='brunf',fard=None,homme=1,age=.75,mc=-.7,si=-.6,se=.9,nl=1.3,pa=.8,L=1.08);oreille(s,x,y,k,'terre')
    m=(ell(X,Y,0,13,10.4,8)&(Y>10)&~ell(X,Y,0,12.6,4.6,3))&(BB+.03*np.abs(X)>.35)&np.any(np.all(s.c[...,None,:]==np.array(R['terre'][1:],np.uint8),-1),-1)&(np.abs(X)<9.6-.35*np.clip(Y-10,0,9));s.pose(m,'terre',1.8,0);[pli(s,F([(q*4,2.6),(q*6.6,3.8),(q*9,2.4)]),'terre',.6,1.3) for q in(-1,1)]
    X,Y,F=loc(66,69,1);f(s,F([(-6,15),(-6,11),(6,11),(6,15)]),'bois',2,3.4,lisse=False)
    for q in(-1,1): plume_droite(s,66+q*1.5,59,12,1.7,1,('lapis','turquoise'),bord='or')
    f(s,F(sym([(3,-11),(3.4,-7),(2.4,-4.6),(5.6,-2.6),(5,4),(4,11)])),'or',3,2.9);s.pose((np.abs(X)<4)&(np.abs(Y+1.6)<.8),'lapis',3,0);f(s,F(sym([(4.2,4),(4.6,9)])),'lin',2,3.2,cont=0,lisse=False);[s.px(66+q,60.2,R['noir'][0],1) for q in(-1.4,1.2)];s.ligne([(66,62.6),(66,65)],R['jais'][2],2);poing_e(s,63,81,.9,'terre',1);return fin(s,a)
R['terre_']=hx('0c0a10 28202c 443440 685058 94787c c0a4a0 ecd8cc')
if __name__=='__main__':
    A=sys.argv[1:]
    if A[:1]==['--vue']: planche(A[2:] or list(PORTRAITS),A[1])
    else: print(exporter(A))
