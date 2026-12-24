"""26 portraits egyptiens (lot 4). python3 portraits_4.py [ids] : exporte ; python3 portraits_4.py --vue fichier.png [ids] : planche
Pieces propres au lot : profil() (visage humain de profil, oeil de face comme sur les reliefs), perruque_p, faucon_face, vache_p, lionceau male, emblemes de Seshat, Nefertoum, Hatmehit, Anouket."""
import sys
from tetes import *
for _n,_c in {'p_noir':'04050a 10121c 1d2032 2e344c 485274 7480a4 b4c0dc','p_ebene':'080405 1e0e0c 38190f 56291a 7c4028 aa6440 dca274','p_spectre':'0a1220 2a4058 47687c 6c94a0 9cc0c0 ccE4dc f8fff8'.lower(),'p_maga':'0a0406 2a0e14 4a1a1c 6e2c24 984834 c47a50 f0bc84',
 'p_babi':'08060c 1c1622 302638 4a3c54 6a5a74 9484a0 ccc0d4','p_sang':'14040a 48101a 7a1c26 aa3436 d45c50 f09880 ffd4bc','p_mehen':'0a0c06 28300e 48581a 6e8028 9cac3c d0d468 fcfcb8','p_gris':'0c0c10 2c2c34 4a4a54 6c6c78 9696a0 c4c4cc f0f0f4','p_vautour':'0e0a0c 36261e 5c4432 866850 b09478 d8c4a4 fcf4dc'}.items(): R[_n]=hx(_c)
def pret(s): return s,s.c.copy()
def fin(s,a,**k): lisere(s,a,**k);return s
def nu(r,a,b): s=Toile(W,H);s.a[:]=True;s.pose(yy>-1,r,np.clip(a+b*np.clip(1-np.hypot((xx-42)/52,(yy-38)/48),0,1)+BB*.9,1,5),0);return s
# ================================================================= humains
def buste(s,x=42,y=50,k=.88,peau='miel',v='serein',perr=('tripartite','jais'),tenue=None,rangs=RANGS,perles='turquoise',l=None,homme=0,oreilles=1,bout='or',raie=0,boucle=None,sur=None,couronne=None,bas=33,**kw):
    """buste_humain, avec sur(s) : piece posee sur la robe, sous le collier"""
    if perr: perruque(s,x,y,k,perr[1],perr[0],dos=1,b=bas)
    torse(s,x,y,k,peau,l or (31 if homme else 27),tenue)
    if sur: sur(s)
    if rangs: collier(s,x,y,k,rangs,perles=perles)
    visage(s,x,y,k,peau,v,homme=homme,**kw)
    if perr: perruque(s,x,y,k,perr[1],perr[0],dos=0,bout=bout,raie=raie,b=bas)
    if oreilles: oreille(s,x,y,k,peau,b=boucle)
    if couronne: couronne(s)
def profil(s,x,y,k=1,sx=1,peau='cuivre',nez=1.,bus=0.,lev=1.,ment=0.,machoire=0.,front=0.,joue=0,iris='brunf',fard=None,levres='cornaline',age=0,eh=1.,et=0.,sourcil=1.,cou=1,boucle=None,ore=1,souri=0.,sb='noir'):
    """visage humain de profil ; ment : menton avance, machoire : visage allonge vers le bas, bus : nez busque, lev : lippe"""
    X,Y,F=loc(x,y,k,sx);j=machoire;n=R['noir'][0]
    if cou: f(s,F([(-9,2),(-9.6,14),(-12,27),(9,27),(6,18),(5,10)]),peau,7*k,2,3.4)
    P=[(0,-18),(6.6,-16.4),(10-front,-11),(10.8-front*.4,-6),(10.6,-3.6),(11.7+bus,-.2),(12.9+1.3*nez,3),(13.6+1.35*nez,5),(13+.9*nez,6.6),(11.4,7.2),(12+.5*lev,8.6+j*.3),(12.4+1.3*lev,10+j*.5),(11.6,11+j*.6),(12.1+1.2*lev,12.2+j*.7),(11.2,14+j*.8),(11.8+ment,16+j),(10.4+ment,18.8+j),(6.6+ment*.6,19.4+j),(0,15+j*.6),(-4.6,10),(-9,6),(-12.6,-1),(-12.4,-9),(-8,-15.6)]
    m=f(s,F(P),peau,8*k,2.7,4.);t=lambda q,d: module(s,m&q,peau,d)
    t(ell(X,Y,5.6,7.6,3.6,2.4),1);t(ell(X,Y,2.4,11.6+j*.6,3,1.9),-.45 if not joue else .4);t(ell(X,Y,7,-3.6,3.6,1.6),-.8);t((X>9.2)&(X<11+bus)&(Y>-3)&(Y<4.6),1);t(ell(X,Y,11.4,6.2,1.5,1),-1);t(ell(X,Y,13+nez,3.8,1.3,1.5),.9);t(ell(X,Y,9.4,14.4+j*.8,2.4,.8),-1)
    if age: [pli(s,F(q),peau,.6*k,1+age*.4) for q in([(10,7),(8,9.4),(8.2,12.6)],[(9,-12.4),(5.6,-12.8),(2,-12)],[(9.8,-9.6),(6,-10),(2.4,-9.2)],[(1,2.4),(3,3.6),(6.4,3.4)])]
    # bouche
    LV=np.array(R[levres],float)*.6+np.array(R[peau],float)*.4;LV=[tuple(int(a) for a in q) for q in LV];b=11+j*.6
    s.pose(m&ell(X,Y,12.6,b-1.,3.6,1.35),LV,3,0);s.pose(m&ell(X,Y,12.4,b+1.1,3.2,1.35),LV,4,0);s.ligne(F([(13,b),(10.6,b+.1),(8.6,b+.3-souri)]),n if k>.6 else R[peau][1],1)
    s.px(*F([(12.4,5.9)])[0],n)
    # oeil de face
    u=(X-6)/3.9;yc=Y+1-et*u;b=np.clip(1-np.abs(u)**2.2,0,1);ht=-2.1*eh*b**.75;bs=1.35*eh*b**.8;o=(np.abs(u)<1)&(yc>ht)&(yc<bs)
    if fard: s.pose((np.abs(u)<1.1)&(yc<ht)&(yc>ht-2)&m,fard,3.3,0)
    if FERME[0]: s.pose(o,fard or peau,3.8,0);s.c[(np.abs(u)<1.02)&(yc>bs-.45)&(yc<bs+.55)]=n
    else:
        s.pose(o,'lin',4.8-.8*(yc<ht+.8),0);ci=np.hypot(X-6.5,yc+.3);s.pose(o&(ci<1.8),iris,3.4,0);s.c[o&(ci<.95)]=n;s.px(*F([(5.9,-2)])[0],R['lin'][6])
    s.c[(np.abs(u)<1.05)&(yc<=ht+.28)&(yc>ht-.75)&m]=n;s.c[(np.abs(u)<1)&(yc>=bs-.05)&(yc<bs+.5)&m]=n;s.c[(u<-.9)&(u>-2.2)&(np.abs(yc-.2)<.6)&m]=n
    if sourcil: s.c[m&(X>.2)&(X<10.2)&(np.abs(Y+6.1-.06*(X-6)**2)<.72*sourcil)]=R[sb][0 if sb=='noir' else 4]
    if ore: f(s,F([(-4.4,-3.4),(-2,-4.8),(.4,-3),(.2,1.4),(-1.6,4.8),(-3.6,3)]),peau,2*k,2.8);s.ligne(F([(-2.8,-2.4),(-1,-1.8),(-2,1.8)]),R[peau][2],1)
    if boucle: disque_(s,*F([(-1.8,6.8)])[0],1.9*k,boucle,2.7)
    return m
def oreille_p(s,x,y,k,sx,peau): X,Y,F=loc(x,y,k,sx);f(s,F([(-4.4,-3.4),(-2,-4.8),(.4,-3),(.2,1.4),(-1.6,4.8),(-3.6,3)]),peau,2*k,2.8);s.ligne(F([(-2.8,-2.4),(-1,-1.8),(-2,1.8)]),R[peau][2],1)
def perruque_p(s,x,y,k=1,sx=1,r='jais',bas=30,p=1.7,P=None,bout='or',tresse=0):
    """perruque de profil, degageant l'oreille ; P : contour libre"""
    X,Y,F=loc(x,y,k,sx);m=s.masque(F(P or [(10.4,-10.6),(9,-15.6),(3,-20.4),(-6,-20.8),(-14,-15.4),(-17,-5),(-17.4,10),(-16.6,bas),(-3.6,bas),(-3.4,12),(-5,5),(-5,-3),(-2,-7),(4,-9.6)]));t=s.vol(m,6*k,amb=2.3)
    g=np.where(Y<-2,np.arctan2(X+3,-(Y-4))*14,X);w=(g/p)%1;t=t-1.15*(w<.3)+.6*((w>.45)&(w<.72))
    if tresse: v=(Y+.5*np.floor(g/p))/2.1%1;t=t-.9*(v<.22)
    s.pose(m,r,t,1)
    if bout: s.pose(m&(Y>bas-7)&(Y<bas-1.5)&(np.abs(((Y-bas)/2.75)%1-.5)<.33),bout,3.5,0)
    return m
def barbe_p(s,x,y,k=1,sx=1,r='jais',courbe=1,dy=0):
    X,Y,F=loc(x,y+dy*k,k,sx);m=s.masque(F([(7.6,17),(12.4,17),(13.2,25),(14+courbe*2.4,31),(12.4+courbe*2,33),(9.6+courbe,30),(8,24)]));s.pose(m,r,s.vol(m,2.4*k,amb=2.6)-1.2*(((Y+X*.4)/2)%1<.28),1);s.ligne(F([(8,17.6),(2,10),(-1.6,4)]),R[r][1],1)
def blanche_p(s,x,y,k=1,sx=1,h=1.):
    """couronne blanche de profil, penchee vers l'arriere"""
    X,Y,F=loc(x,y,k,sx);m=f(s,F([(11,-9.6),(11.4,-14),(8,-23*h),(2.6,-33*h),(1,-38*h),(1,-42*h),(-3,-45*h),(-7.4,-42.6*h),(-7.6,-38*h),(-9.6,-30*h),(-14.6,-18),(-15,-6),(-12,3),(-6.6,5),(-6,-3),(-1,-7.4)]),'lin',9*k,2.7,3.6);s.ligne(spl(F([(11,-9.6),(-1,-7.2),(-5.8,-3),(-6.4,4.6)]),24),R['or'][4],2);return m
def bras(s,P,w,r,q=None): s.meche(*P,w,w*.8,r,3,1,False);poing_e(s,*P[2],(q or w/11),r)
def ondes(s,y,r='crue',t=2.2): s.pose(yy>y+.8*np.sin(xx*.3),r,np.clip(t+BB*.5+1.8*(np.sin((yy-y)*1.5+1.2*np.sin(xx*.23+yy*.4))>.7)+1.2*(yy<y+2),1,6),1)
# ================================================================= betes propres au lot
def faucon_face(s,x,y,k=1,r='brunf',clair='creme'):
    """faucon de face : oeil droit d'or (soleil), oeil gauche d'argent (lune)"""
    X,Y,F=loc(x,y,k);m=f(s,F(sym([(6,-15),(13,-10),(15.6,-2),(14,6),(9,13),(4,16.4)])),clair,9*k,2.8);g=.7*np.sin(X*1.7);A=np.abs(X)
    s.pose(m&(Y<-4.6+.42*np.abs(A-5)+g*.6),r,s.vol(m,9*k,amb=2.6,mat='loup')-1*((np.floor((X+Y)/2.1)+np.floor((X-Y)/2.1))%3<1),0);s.pose(m&(A>12.4+.4*np.sin(Y)),r,2.4,0)
    for q in(-1,1):
        G=loc(x,y,k,q)[2];f(s,G([(5,-1),(10.6,-1),(10.4,4),(8.6,11),(6.6,14),(6.4,7)]),r,3*k,2,cont=0);oeil_b(s,*G([(7.6,-3)])[0],k*1.15,'or' if q<0 else 'argent',-q,-.12,3.3,2.7,None,2,pau=r);s.meche(*G([(2.4,-4.4),(7,-8.6),(13.6,-6.4)]),3.4*k,1,r,3.4 if q<0 else 2.8)
    [s.meche(*F([(a,10+abs(b)),(a+b*.2,13),(a+b*.3,15.6)]),1.6*k,.5,r,2.4,0) for a,b in((-4,-1),(4,1),(-1.6,2),(1.6,2))]
    f(s,F([(-4.6,-3),(0,-5.6),(4.6,-3),(4.4,1.4),(0,3),(-4.4,1.4)]),'or',3*k,2.8);f(s,F([(-3.6,-.6),(0,-2),(3.6,-.6),(4,4),(2.4,8.6),(0,13),(-2.4,8.6),(-4,4)]),'chacal',3.4*k,3,4.6);[s.px(*F([(q*2.6,-2.4)])[0],R['noir'][0],2) for q in(-1,1)]
def vache_p(s,x,y,k=1,sx=1,r='creme',tache='lapis'):
    """vache celeste de profil, robe semee de trefles"""
    X,Y,F=loc(x,y,k,sx);m0=f(s,F([(-10,-4),(-20,6),(-30,18),(-52,20),(-52,60),(16,60),(12,34),(8,20),(6,8)]),r,12*k,2.4,3.8,mat='loup')
    None
    m=f(s,F([(-12,2),(-11,-9),(-4,-14.6),(5,-14.4),(11,-9),(17,0),(22.6,8),(25,13),(24,18.4),(19,20.6),(13,18.4),(6,15),(-2,16),(-9,12)]),r,8*k,2.8,4.2,mat='loup')
    for a,b,q in((-26,30,1.2),(-10,24,1.1),(0,36,1.2),(-18,42,1.2),(-40,34,1.2),(8,48,1.2),(-6,8,1),(-3,-9.6,.8),(-14,16,1.1),(-22,40,1.2),(-32,46,1.2),(-10,52,1.2)):
        for i in range(3): u=-math.pi/2+i*2*math.pi/3;s.pose(ell(X,Y,a+1.9*q*math.cos(u),b+1.9*q*math.sin(u),1.8*q,1.8*q)&(m|m0),tache,3.1,0)
    f(s,F([(20,8),(25.4,12),(25,18),(19.6,21),(15,18.6),(17,13)]),'rosee',4*k,2.7,cont=0);s.pose(ell(X,Y,22.4,12.4,1.5,1.1),'noir',1,0);_b=[(23.4,17.4),(18,17.2),(13.6,14.6)];s.ligne(spl(F(_b),20),R['noir'][0],1)
    f(s,F([(-8,-6),(-15,-9.6),(-24,-7),(-26.6,-2.6),(-19,.6),(-10,0)]),r,3*k,2.9);f(s,F([(-12,-4.4),(-18,-6),(-23,-3.4),(-17,-1.4)]),'rosee',2*k,2.2,cont=0)
    oeil_b(s,*F([(6,-3)])[0],k*1.05,'lapis',sx,.3,3.8,2.4,None,4.4,pau=r);s.meche(*F([(1,-8),(6,-9.4),(11,-5)]),2.4*k,.8,'brunf',2.4)
def lion_m(s,x,y,k=1,r='fauve',cr='brunf'):
    """tete de lion male : collerette de criniere derriere la face"""
    for j in(2,1,0):
        for i in range(22): u=math.radians(-205+i*230/21*1.09+j*5);a,b=math.cos(u),math.sin(u);s.meche(*loc(x,y,k)[2]([((10+j)*a,(11+j)*b),((17+2.4*j)*a+1.4*b,(18+2.4*j)*b),((19.6+3.4*j)*a,(21.6+3.6*j)*b)]),6*k,1.2,cr,2.9-.6*a-.35*j)
    lionne(s,x,y,k,r,'creme','or',.25,0);X,Y,F=loc(x,y,k)
    [s.meche(*F([(a*.6,16.5),(a,20),(a*.7,25-abs(a)*.5)]),4*k,1,cr,3.2-.1*a) for a in(-6,6,-3,3,0)]
def jackal_couche(s,x,y,k=1,r='chacal'):
    """canide couche sur son socle, corps de profil"""
    X,Y,F=loc(x,y,k);s.meche(*F([(-29,-5),(-38,2),(-36,26)]),5*k,2.4,r,2.6,1);f(s,F([(-31,-1),(-29,-10),(-18,-13.6),(-4,-13),(8,-19),(15,-20),(18,-9),(16,0)]),r,8*k,2.4,4.4,mat='loup');f(s,F([(-31,0),(-31,-9),(-24,-13.6),(-15,-9),(-12,0)]),r,7*k,2.7,4.4,mat='loup')
    f(s,F([(-24,0),(-22,-3.6),(-4,-3.8),(-1,-1.4),(-1,0)]),r,2.4*k,2.9);f(s,F([(6,0),(7,-7),(14,-8),(20,-4),(32,-3.4),(35,-1.4),(35,0)]),r,3*k,2.9);[s.ligne(F([(a,-2.6),(a+1,-.4)]),R[r][1],1) for a in(31,33,-3.4)]
    chacal(s,*F([(10,-29)])[0],k*.72,1,r);
# ================================================================= emblemes
def e_seshat(s,x,y,k=1):
    """rosace a sept branches sous des cornes renversees ; y : bas de la hampe"""
    X,Y,F=loc(x,y,k);s.forme(F([(-1,0),(1,0),(1,-12),(-1,-12)]),'or',1.4,lisse=False,amb=2.7)
    for i in range(7): u=-math.pi/2+i*2*math.pi/7;s.meche(*F([(1*math.cos(u),-15+1*math.sin(u)),(5*math.cos(u+.05),-15+5*math.sin(u+.05)),(8.6*math.cos(u),-15+8.6*math.sin(u))]),3.4*k,1.4,'or',3.7)
    disque_(s,*F([(0,-15)])[0],2.4*k,'cornaline',3)
    for q in(-1,1): s.forme(loc(x,y,k,q)[2]([(0,-27.6),(5,-27.4),(10,-23.6),(12.6,-16),(12.4,-8),(10.6,-14),(8,-20.6),(4,-24.2),(0,-24.8)]),'corne',2.4*k,amb=3)
def e_lotus(s,x,y,k=1):
    """lotus bleu ouvert, deux plumes et contrepoids menat de Nefertoum"""
    for q in(-1,1): plume_droite(s,x+q*3.4*k,y-12*k,17*k,3.*k,1,a=q*.05);X,Y,F=loc(x,y,k,q);f(s,F([(9,-8),(13,-8),(14,2),(15.6,6),(11,8),(8.6,5),(10,1)]),'turquoise',2.4*k,2.6)
    X,Y,F=loc(x,y,k);f(s,F([(-2,0),(2,0),(1.6,-4),(-1.6,-4)]),'verre',2*k,2.6,lisse=False)
    for a in(-1,1,-.72,.72,-.44,.44,-.2,.2,0): s.meche(*F([(a*2.4,-2),(a*11,-5-4*(1-abs(a))),(a*14,-9-8*(1-abs(a)))]),5.4*k,.8,('azur','lotus','lin')[0 if abs(a)>.8 else 1 if abs(a)>.3 else 2],3.3)
    for a in(-1,-.4,.4,1): s.meche(*F([(a*2,-.6),(a*8,-2.4),(a*12,-6)]),3*k,.6,'verre',3)
def e_poisson(s,x,y,k=1,sx=1):
    """schilbe de Mendes : petite tete, epine dorsale, longue nageoire anale ; pose sur un support"""
    X,Y,F=loc(x,y,k,sx);f(s,F([(-3,0),(3,0),(2,-5),(-2,-5)]),'or',2*k,2.7,lisse=False)
    f(s,F([(-14,-11),(-22,-18),(-20.4,-11),(-22,-3.4)]),'lapis',2.4*k,2.8);f(s,F([(7,-15),(5.4,-24),(2.4,-22),(-1,-15)]),'cornaline',2*k,2.8);f(s,F([(5,-6),(0,-3),(-13,-4.6),(-15,-9.6),(0,-9)]),'cornaline',2*k,2.5);[s.ligne(F([(3-2.6*i,-6),(1.6-2.8*i,-4)]),R['cornaline'][1],1) for i in range(6)]
    m=f(s,F([(17,-11),(13,-15),(5,-17.6),(-5,-15.4),(-15,-12),(-15,-9.6),(-4,-7),(6,-5),(13,-7.4)]),'argent',4.6*k,2.7);ecailles(s,m&(X<9),'argent',X+40,Y+40,2.5,.9);s.pose(m&(Y<-13.4+.0*X)&(X<9),'lapis',3.6,0);s.ligne(spl(F([(9,-15.6),(7.6,-11),(9,-6.6)]),14),R['lapis'][2],1)
    disque_(s,*F([(12.4,-12)])[0],1.7*k,'or',3.4);s.px(*F([(12.6,-12)])[0],R['noir'][0],2);[s.ligne(spl(F([(16,-9.6),(18,-7+i),(17,-4+2*i)]),10),R['argent'][4],1) for i in(0,1)]
def c_anouket(s,x,y,k=1,h=26):
    """haute couronne de plumes d'autruche serrees dans un ruban"""
    for i in(-3,3,-2,2,-1,1,0): plume_autruche(s,x+i*3.7*k,y-4*k,(h-abs(i)*1.3)*k,1,-1 if i<0 else 1,'lin' if i%2==0 else 'turquoise',abs(i)*.085,3.1*k)
    X,Y,F=loc(x,y,k);m=f(s,F([(-12.6,1.4),(-13.2,-7),(0,-8.6),(13.2,-7),(12.6,1.4),(0,-2)]),'cornaline',5*k,2.6);[s.pose(m&(np.abs(Y-b-.01*X*X)<.7),'or',4,0) for b in(-6.4,-1)];[disque_(s,*F([(a,-4.6+.01*a*a)])[0],1.2*k,'turquoise',3) for a in(-9,-4.5,0,4.5,9)]
def lance(s,x,y0,k=1,r='brunf',a=0): s.meche((x-a,y0),(x,50),(x+a,90),2.2,2.2,r,3,1,False);X,Y,F=loc(x-a,y0,k);f(s,F([(0,-13),(3.4,-5),(2,2),(-2,2),(-3.4,-5)]),'fer',2.4*k,3)
def bouclier(s,x,y,k=1,cuir='taureau_n'):
    """bouclier egyptien en peau de boeuf, sommet arrondi"""
    X,Y,F=loc(x,y,k);P=[(-11,24),(-11,-10),(-8,-18),(0,-21),(8,-18),(11,-10),(11,24)];m=f(s,F(P),'or',3*k,2.4);i=nd.binary_erosion(m,iterations=int(2*Z*k));s.pose(i,'creme',s.vol(i,9*k,amb=2.6,mat='loup'),0);[s.pose(i&ell(X,Y,a,b,c,d),cuir,2.7,0) for a,b,c,d in((-5,-9,5,6),(6,1,5,7),(-6,12,4,6),(3,-15,3,3))];disque_(s,x,y,2.6*k,'or',3)
# ================================================================= portraits
@portrait('ogdoad')
def _():
    s=fond_soleil(42,16,'lotus');disque_(s,42,13,9,'or',3);halo(s,42,13,30,24,(255,200,90),.5);s,a=pret(s)
    for i,x in enumerate((11,31.6,52.4,73)):
        torse(s,x,38,.44,('cuivre','miel','acajou','ambre')[i],24,('cornaline','turquoise','lapis','lotus')[i],cou=0);cobra(s,x,33,.5,('or','turquoise','p_mehen','argent')[i],motif=('lapis','cornaline','or'),langue=0)
    ondes(s,73,'lapis')
    for i,x in enumerate((11,31.6,52.4,73)): torse(s,x,60,.5,('verre','crue','limon','verdure')[i],19,None,cou=0);collier(s,x,58,.44,('or','cornaline','lapis'),perles='or');grenouille(s,x,60,.5,('verre','crue','limon','verdure')[i])
    ondes(s,70,'lapis',2.4);return fin(s,a)
@portrait('mehet-weret')
def _():
    s,a=pret(fond_etoiles(46,30,'azur',13,.6));x,y,k=45,45,.92
    vache_p(s,x,y,k,1);c_disque(s,x-3*k,y-12.6*k,k,9.4,'cornaline','corne',serpent=0);X,Y,F=loc(x,y,k)
    for i,c in enumerate(('or','turquoise','cornaline','or')): s.meche(*F([(-22+1.*i,9+2.6*i),(-8,22+3*i),(10+.6*i,19+3*i)]),2.6,2.4,c,3.2,1,False)
    ondes(s,75,'crue');lotus(s,75,76,.7);return fin(s,a)
@portrait('haroeris')
def _():
    s,a=pret(fond_soleil(42,34,'turquoise'));buste_animal(s,faucon_face,y=55,k=.88,dx=0,kt=1.02,lp=18,peau='cuivre',cou='creme',perr='cornaline',tenue=None);c_double(s,42,43,.88);return fin(s,a)
@portrait('seshat')
def _():
    s,a=pret(fond_mur(42,38,'lapis','cornaline'));buste(s,y=55,k=.84,peau='acajou',v='losange',perr=('tressee','jais'),tenue='lin',fard='or',boucle='or',l=28,sur=lambda s:leopard(s,42,55,.84),couronne=lambda s:(bandeau(s,42,46.4,.84),e_seshat(s,42,39.4,1.12)))
    s.meche((75,86),(72,72),(66,60),2.2,1.2,'papier',3.6,1,False);poing_e(s,71,75,.8,'acajou');return fin(s,a)
@portrait('min')
def _():
    s=fond_papyrus(42,40,'verdure',());s,a=pret(s);x,y,k=46,55,.86
    [s.meche((x-10,40+2*i),(x-20,52),(x-22-3*i,86),3.4,2,'cornaline',3) for i in(0,1)]
    s.meche((34,82),(22,86),(11,79),11,8,'p_noir',2.8,1,False);s.meche((11,80),(9,62),(16,47),8.4,5.4,'p_noir',3.1,1,False);[s.meche((14,38),(26,24+2*i),(33+i*3.4,34+3*i),1.8,2.6,('or','lapis','cornaline')[i],3.4) for i in range(3)];s.meche((16,50),(15,42),(13,34),2.4,2.2,'or',3.6,1,False);poing_e(s,16,44,.9,'p_noir')
    torse(s,x,y,k,'p_noir',30,None,cou=0);profil(s,x,y,k,1,'p_noir',lev=1.1,nez=1.1,levres='cornaline',iris='or',ore=1);collier(s,x-1,y,k)
    X,Y,F=loc(x,y,k);f(s,F([(-14,-1),(-14.6,-12),(-14,-19),(11.4,-19),(11.4,-10),(0,-8),(-6,-4),(-6,3),(-11,4)]),'cornaline',7*k,2.5);s.ligne(spl(F([(11.4,-10),(0,-7.8),(-5.8,-3.6),(-6,3)]),20),R['or'][4],2);oreille_p(s,x,y,k,1,'p_noir');barbe_p(s,x,y,k)
    [plume_droite(s,x+a,y-18*k,33,4.6,.98,('turquoise','or','cornaline')) for a in(-5.6,3.2)];disque_(s,x-1,y-20*k,3.8,'or');return fin(s,a)
@portrait('nefertem')
def _():
    s,a=pret(fond_nil(42,34,'lotus'));buste(s,y=56,k=.84,peau='ambre',v='adolescent',perr=('tripartite','lapis'),homme=1,barbe=('jais',1),fard='lotus',levres='rouge',iris='lapis',l=28,couronne=lambda s:(bandeau(s,42,47.4,.84,'or','cornaline'),e_lotus(s,42,42,1.3)));return fin(s,a)
@portrait('khentiamentiu')
def _():
    s=fond_desert(42,34,'cornaline','brunf',1);disque_(s,24,36,13,'or',3.2,0);halo(s,24,36,40,34,(255,170,60),.6);crete(s,60,10,'brunf',1.6,11,6,1);s,a=pret(s)
    s.forme([(4,66),(80,66),(77,90),(7,90)],'lapis',5,lisse=False,amb=2);[s.pose((np.abs(xx-b)<2.4)&(yy>72),('cornaline','turquoise','or')[i%3],3,0) for i,b in enumerate(range(12,78,6))];s.forme([(1,62),(83,62),(80,69),(4,69)],'or',3,lisse=False,amb=2.6)
    jackal_couche(s,40,62,1.04);return fin(s,a)
@portrait('anuket')
def _():
    s,a=pret(fond_nil(42,40,'crue'));buste(s,y=56,k=.84,peau='cuivre',v='coeur',perr=('ronde','jais'),tenue='or',rangs=('or','turquoise','or','cornaline','or','lin'),fard='turquoise',levres='cornaline',boucle='turquoise',iris='or',couronne=lambda s:c_anouket(s,42,47,.9,37));return fin(s,a)
@portrait('shai')
def _():
    s,a=pret(fond_douat(46,40,'crue',0));x=50
    buste(s,x=x,y=43,k=.94,peau='cuivre',v='carre',perr=('enveloppante','jais'),homme=1,barbe=('jais',1),fard=None,rangs=('or','cornaline','or','turquoise','or'),tenue=None,l=30)
    s.forme([(6,82),(28,82),(28,66),(6,66)],'terre',5,lisse=False,amb=2.4);s.forme([(8,66),(26,66),(24,62),(10,62)],'terre',3,lisse=False,amb=3);visage(s,17,54,.5,'ambre','serein',homme=0);perruque(s,17,54,.5,'lapis','ronde',dos=0);[signe(s,11+6*i,74,q,'lin',4) for i,q in enumerate((3,6,3))];return fin(s,a)
@portrait('ihy')
def _():
    s,a=pret(fond_papyrus(42,40,'cornaline',((8,26,1),(78,20,1.1))));x,y,k=40,45,1.04;sistre(s,71,46,1.15)
    torse(s,x,y+1,k,'miel',22,None,cou=0);profil(s,x,y,k,1,'miel',nez=-.1,lev=.7,machoire=-3.2,front=-1,joue=1,eh=1.2,sourcil=.8,souri=.8,iris='turquoise',boucle='or');X,Y,F=loc(x,y,k);collier(s,x-1,y-1,k,('or','turquoise','or','cornaline'))
    f(s,F([(-3,-7),(2,-14),(5,-17.4),(0,-18.6),(-8,-16.4),(-13,-9),(-12.6,0),(-8,5),(-5.4,1)]),'jais',5*k,2.5);[f(s,F([(-11-.3*i,-2+4.6*i),(-8,-4.4+4.6*i),(-5,-1+4.6*i),(-8,4.6+4.6*i)]),'jais',3*k,3) for i in range(6)];f(s,F([(-11.6,25),(-5.6,25),(-4.6,30),(-9,33),(-12.6,29)]),'jais',3*k,2.8);f(s,F([(-12,24),(-5,24),(-5,26.4),(-12,26.4)]),'or',2*k,2.7,lisse=False);oreille_p(s,x,y,k,1,'miel');disque_(s,*F([(-1.8,7)])[0],1.9,'or')
    s.ligne(spl(F([(10,-11.4),(0,-13),(-11,-9)]),16),R['or'][5],3);uraeus(s,*F([(9.6,-14.6)])[0],.8)
    s.meche((18,88),(40,84),(54,67),7,5,'miel',3,1,False);f(s,F([(9.6,14),(13,11.4),(14.4,12),(14,16),(16,20),(13,25),(8,23)]),'miel',3*k,3);poing_e(s,71,68,.8,'miel');return fin(s,a)
@portrait('hatmehit')
def _():
    s,a=pret(fond_nil(42,34,'azur'));buste(s,y=54,k=.88,peau='sable',v='rond',perr=('tripartite','crue'),tenue='azur',rangs=('argent','lapis','argent','turquoise','argent','cornaline','argent'),fard='azur',boucle='argent',iris='turquoise',bout='argent',couronne=lambda s:(bandeau(s,42,44.4,.88,'argent','lapis'),e_poisson(s,42,37.5,1.4)));return fin(s,a)
@portrait('maahes')
def _():
    s,a=pret(fond_mur(42,40,'cornaline','jais',1));x=40;torse(s,x,55,.88,'cuivre',31,None,cou=0);collier(s,x,57,.88);lion_m(s,x,55,.86);c_atef(s,x,42.4,.8,.86);X,Y,F=loc(73,66,1,1,.12);f(s,F([(-2,8),(-3.6,-10),(-2,-26),(3,-32),(5,-18),(3.4,8)]),'fer',3,3);s.meche((73,74),(72,82),(71,90),4,4,'brunf',3,1,False);poing_e(s,72,79,.95,'cuivre');return fin(s,a)
@portrait('anat')
def _():
    s,a=pret(fond_desert(42,36,'lotus','terre'));lance(s,11,20,1.1,'brunf',1)
    def c(s):
        [plume_droite(s,44+q*9.6,43,26,4.6,.95,('cornaline','or','lapis'),q*.2) for q in(-1,1)];c_blanche(s,44,44.8,.82,.92,.9);uraeus(s,44,40,.8)
    buste(s,x=44,y=54,k=.86,peau='miel',v='fin',et=.8,si=.8,se=1.4,mc=-.3,perr=('enveloppante','brunf'),tenue='rouge',fard='lapis',levres='rouge',boucle='or',rangs=('or','cornaline','or','lapis','or'),perles='or',couronne=c);bouclier(s,72,72,.84);poing_e(s,11,72,.85,'miel');return fin(s,a)
@portrait('reshef')
def _():
    s,a=pret(fond_desert(42,30,'nuitee','cornaline'));x,y,k=38,52,.86
    s.meche((x-10,22),(x-24,40),(x-20,76),3.4,1.6,'or',3.4);s.meche((x-9,24),(x-18,40),(x-13,76),3,1.6,'cornaline',3)
    s.meche((x+18,84),(76,86),(77,70),9,7.4,'sable',2.7,1,False);s.meche((77,72),(78,60),(70,47),7,5,'sable',3.1,1,False)
    torse(s,x,y,k,'sable',30,'terre',cou=0);X,Y,F=loc(x,y,k);[s.meche(*F([(-3-1.7*i,2),(-8-1.8*i,14),(-6-2.6*i,27)]),4.4*k,1.6,'brunf',2.5) for i in range(5)]
    profil(s,x,y,k,1,'sable',nez=1.3,bus=.9,lev=.8,sourcil=1.3);collier(s,x-1,y,k,('or','cornaline','or','lapis'))
    m=f(s,F([(-3.6,4),(1,8.6),(5.6,11.6),(8,13.6),(11.4,14),(13.4,17),(13.6,23),(11,30),(7.4,26),(2,18),(-3,11)]),'brunf',5*k,2.5);module(s,m&(np.abs(((X*.9-Y*.35)/2.1)%1-.5)>.34),'brunf',-1);s.meche(*F([(13.4,8),(10,8),(7.4,12)]),2.2*k,.9,'brunf',2.6)
    blanche_p(s,x,y,k,1,.92);oreille_p(s,x,y,k,1,'sable')
    G=loc(x+10*k,y-15*k,.86)[2];[s.meche(*G([(1,-4),(-1+3*q,-10),(4+2*q,-16)]),2,.7,'corne',3) for q in(0,1)];f(s,G([(-3,2),(-2,-5),(3,-6),(8,-2),(12,2),(10,5),(4,3.6),(0,6)]),'fauve',3,2.9);f(s,G([(-2,-3),(-6,-6),(-7,-3),(-3,-.6)]),'fauve',2,2.6);s.px(*G([(4,-2)])[0],R['noir'][0],2)
    s.meche((67,56),(69,36),(70,12),2.8,2.6,'brunf',3,1,False);f(s,[(66,9),(71,6),(77,9),(80,17),(77,25),(71,24),(66,20)],'bronze',4,2.9);s.ligne([(66,14.6),(79,16)],R['bronze'][1],2);poing_e(s,69,46,.95,'sable');return fin(s,a)
@portrait('nekhbet')
def _():
    s,a=pret(fond_soleil(42,46,'lapis'));ailes_e(s,42,58,1.02,('p_vautour','cornaline','p_vautour'),44,46,10)
    m=f(s,sym([(9,58),(14,70),(13,90)]) and [(33,54),(28,68),(29,90),(55,90),(56,68),(51,54)],'p_vautour',9,2.6);[s.meche((30+4.4*i+2.2*(j%2),60+6*j),(30+4.4*i+2.2*(j%2),64+6*j),(30+4.4*i+2.2*(j%2),68+6*j),4.6,1.6,'p_vautour' if j%2 else 'creme',2.8-.1*i) for j in range(4) for i in range(6)]
    vautour(s,39,45,1.2,1);c_blanche(s,38,36,.66,1.,.92);X=[anneau(s,q,76,6.4) for q in(13,71)];[s.forme([(q-7,82),(q+7,82),(q+7,84),(q-7,84)],'or',1.4,lisse=False,amb=2.8) for q in(13,71)];return fin(s,a)
@portrait('mehen')
def _():
    s=nu('nuitee',.7,1.2);braises(s,30,1,'or',ym=84);s,a=pret(s);cx,cy=42,45
    m=np.hypot(xx-cx,yy-cy)<20;s.pose(m,'cornaline',np.clip(1.4+2.6*(1-np.hypot(xx-cx,yy-cy)/20)+BB*.8,1,5),1);halo(s,cx,cy-6,20,20,(255,190,80),.7)
    torse(s,cx,46,.5,'verdure',24,None,cou=0);collier(s,cx,47,.5,('or','lapis','or','cornaline'));perruque(s,cx,46,.5,'lapis',plein=1);belier(s,cx,45,.52,'torses','verdure',l=26);c_disque(s,cx,37.5,.6,8,'cornaline',serpent=0)
    P=[(cx+r*math.cos(t),cy+r*.98*math.sin(t)) for i in range(29) for t in[math.radians(70+i*30)] for r in[48-i*.8]];corps(s,P,6.4,5.4,'p_mehen','papier',1,amb=2.2,n=340)
    serpent(s,40,14,.98,1,'p_mehen',iris='cornaline',g=.35);return fin(s,a)
@portrait('apis')
def _():
    s,a=pret(fond_papyrus(42,40,'crue',((6,34,1),(78,30,1))));k=1.12;f(s,[(20,50),(8,62),(2,90),(82,90),(76,62),(64,50)],'p_noir',12,2.2,mat='loup');taureau_e(s,42,50,k);c_disque(s,42,33.6,1,11.4,'or');collier(s,42,50,1.1,('or','lapis','or','cornaline','or','turquoise','or'));taureau_e(s,42,49,k,'p_noir');uraeus(s,42,29.6,.8);return fin(s,a)
@portrait('babi')
def _():
    s=nu('p_sang',.6,1.6);flammes(s,0,84,86,30,1,11,5);s,a=pret(s);
    f(s,[(22,50),(4,58),(-6,90),(90,90),(80,58),(62,50)],'p_babi',12,2,mat='loup')
    for j in(2,1,0):
        for i in range(17): u=math.radians(-205+i*230/16+j*6);c,d=math.cos(u),math.sin(u);s.meche((42+18*c,40+16*d),(42+(31+3*j)*c+2*d,40+(27+3*j)*d),(42+(36+5*j)*c,44+(33+5*j)*d),9,1.4,'p_babi',2.6-.6*c-.3*j)
    babouin(s,42,43,1.22,'p_babi','p_sang','braise',1);[s.meche((42+q*(17+3*i),32+6*i),(42+q*(27+2*i),36+8*i),(42+q*(31+i),52+9*i),8,1.2,'p_babi',3.2 if q<0 else 2.4) for q in(-1,1) for i in range(4)]
    return fin(s,a,col=(255,130,60))
@portrait('maga')
def _():
    s=nu('p_noir',.8,1.6);disque_(s,64,18,11,'p_sang',3.4,0);halo(s,64,18,36,30,(255,60,40),.5);ondes(s,58,'nuitee',1.6);s,a=pret(s)
    X,Y,F=loc(27,42,1.32);f(s,F([(-26,50),(-24,6),(-14,-6),(4,-4),(8,12),(4,50)]),'p_maga',11,2.2);[f(s,F([(-22+3.6*i,2-2.4*i),(-21+3.6*i,-7-1.6*i),(-16+3.6*i,-1-1.8*i)]),'p_maga',2,3) for i in range(4)]
    crocodile(s,27,42,1.32,1,'p_maga','corne','braise',13,1);ondes(s,76,'nuitee',1.8);return fin(s,a,col=(255,110,80))
@portrait('menes')
def _():
    s,a=pret(fond_mur(42,40,'turquoise','cornaline'));x,y,k=41,58,.92;torse(s,x,y,k,'acajou',31,'lin',cou=0);profil(s,x,y,k,1,'acajou',nez=1.2,bus=.7,lev=1.3,ment=.6,sourcil=1.3,joue=0);blanche_p(s,x,y,k,1,1.06);oreille_p(s,x,y,k,1,'acajou');barbe_p(s,x,y,k,courbe=0)
    s.meche((70,90),(70,70),(68,54),2.6,2.4,'brunf',3,1,False);f(s,[(61,55),(61,47),(66,43.6),(73,44),(77,49),(76,56),(69,58)],'lin',5,2.8);poing_e(s,70,76,.95,'acajou');return fin(s,a)
@portrait('ruddedet')
def _():
    s,a=pret(fond_mur(42,34,'crue','or',0));buste(s,y=40,k=.94,peau='ambre',v='rond',perr=('tressee','brunf'),bas=15,bout=None,oreilles=0,raie=1,tenue='lin',rangs=('turquoise','cornaline','turquoise'),perles=None,fard='verre',levres='rouge',age=.35,pa=.5,l=27,couronne=lambda s:(bandeau(s,42,29,.94,'argent',None,2.8,17.6),[(disque_(s,q,29.4+.02*(q-42)**2,2.5,'cornaline',3),disque_(s,q,29.4+.02*(q-42)**2,1,'or',4)) for q in(32,42,52)]))
    for i,x in enumerate((19,65,42)):
        y=70+2*(i==2);f(s,[(x-10,y+22),(x-9.4,y+3),(x,y-1),(x+9.4,y+3),(x+10,y+22)],('lin','lin','papier')[i],6,2.6);[pli(s,[(x-9,y+7+4*j),(x,y+10+4*j),(x+9,y+6+4*j)],'lin',.6,1) for j in range(3)]
        X,Y,F=loc(x,y,.5);m=f(s,F(sym([(8,-16),(14,-8),(14,2),(9,11),(3,13)])),'miel',7,2.9);p=m&(Y<-6+.03*X*X);s.pose(p,'lapis',s.vol(m,7,amb=2.8),0);s.pose(m&(np.abs(Y+6-.03*X*X)<1.1),'or',4.4,0);[s.ligne(spl(F([(q*3,1),(q*6,2.6),(q*9.4,1)]),8),R['noir'][0],1) for q in(-1,1)];s.ligne(F([(-2,8),(2,8)]),R['cornaline'][3],1);s.px(*F([(0,4.6)])[0],R['miel'][2])
    return fin(s,a)
@portrait('akhenaten')
def _():
    s=nu('terre',1.6,1.8);cx,cy=13,11
    for i in range(9): u=math.radians(-4+i*12.6);l=(66,60,40,27,30,37,56,54,52)[i];s.ligne([(cx,cy),(cx+l*math.cos(u),cy+l*math.sin(u))],R['or'][4],2)
    s,a=pret(s);disque_(s,cx,cy,10,'or',3.2);uraeus(s,cx,cy+9,.6);x,y,k=52,46,.94
    torse(s,x,y+3,k,'cuivre',26,None,cou=0);profil(s,x,y,k,-1,'cuivre',nez=1.25,lev=2,ment=2.2,machoire=5.6,front=2,eh=.72,et=.7,sourcil=.8,cou=1,levres='rouge',ore=1);collier(s,x+1,y+4,k,('or','turquoise','or','lapis','or'))
    X,Y,F=loc(x,y,k,-1);m=f(s,F([(10,-9),(12.6,-16),(9,-26),(0,-31),(-10,-29.6),(-18,-22),(-21,-12),(-16,-2),(-12,5),(-7,5),(-6,-3),(-1,-7.4)]),'lapis',10*k,2.4);c=((X+1.4*(np.floor(Y/2.6)%2))%2.8)-1.4,(Y%2.6)-1.3;s.pose(m&(np.hypot(*c)<.66),'or',4,0);pli(s,F([(-6,-29),(-9,-16),(-15,-4)]),'lapis',.8,1.6);s.ligne(spl(F([(10.4,-9.4),(-1,-7),(-5.8,-3),(-6.6,4.6)]),24),R['or'][4],3);uraeus(s,*F([(11.4,-13)])[0],.95);oreille_p(s,x,y,k,-1,'cuivre')
    for i,l in((3,25),(4,28),(5,35),(6,56),(7,54),(8,52)):
        u=math.radians(-4+i*12.6);X,Y,G=loc(cx+l*math.cos(u),cy+l*math.sin(u),.62,1,u);s.ligne([(cx+9*math.cos(u),cy+9*math.sin(u)),G([(0,0)])[0]],R['or'][5],2);f(s,G([(-1,-2),(3,-2.6),(8,-1.6),(8,1.6),(3,2.4),(-1,2)]),'or',2,3.4);s.meche(*G([(1,-2),(3,-4.4),(5.6,-4.4)]),1.4,.7,'or',3.6)
    return fin(s,a)
@portrait('naneferkaptah')
def _():
    s=fond_douat(42,40,'p_spectre',0);halo(s,42,70,40,34,(90,255,210),.5);s,a=pret(s);buste(s,y=44,k=.94,peau='p_spectre',v='maigre',perr=('tressee','nuitee'),tenue='momie',homme=1,barbe=None,fard='nuitee',levres='nuitee',iris='verre',rangs=('or','lapis','or'),perles=None,l=28,bout='or',couronne=lambda s:bandeau(s,42,33.4,.94,'or','lapis'))
    f(s,[(14,71),(70,71),(70,84),(14,84)],'papier',6,3,lisse=False);[signe(s,22+8*i,77.6,q,'lapis' if i%2 else 'cornaline',2.4) for i,q in enumerate((5,3,2,6,0,3))];[(f(s,[(q-3.4,67),(q+3.4,67),(q+3.4,88),(q-3.4,88)],'papier',3,2.6,lisse=False),poing_e(s,q,78,.86,'p_spectre',1 if q<40 else -1)) for q in(12,72)];halo(s,42,76,34,16,(120,255,200),.35);return fin(s,a,col=(130,255,220))
@portrait('anpu')
def _():
    s=nu('limon',1.4,2);crete(s,64,8,'fauve',2.6,6,7,1);[s.meche((b,86),(b+1,72),(b+3*math.sin(b),58+4*math.sin(b*2)),2,1,'or',3,0) for b in range(-1,86,4)];s,a=pret(s);x,y,k=47,43,1.02
    lance(s,15,18,1.1,'brunf',-1);torse(s,x,y+1,k,'terre',33,None,cou=0);profil(s,x,y,k,-1,'terre',nez=1.4,bus=1.4,lev=1,ment=.8,sourcil=1.7,age=.7,eh=.86,machoire=.6,souri=-1)
    X,Y,F=loc(x,y,k,-1);m=f(s,F([(9,-13),(5,-17.6),(-3,-19),(-11,-15.6),(-14,-7),(-13,2),(-8,6),(-5.4,3),(-4.4,-4),(0,-8),(1,-11.6)]),'p_noir',6*k,2.1);module(s,m&(((np.floor(X*1.3)+np.floor(Y*1.3))%2)<1),'p_noir',.8);oreille_p(s,x,y,k,-1,'terre')
    s.meche(*F([(13,8.4),(10.6,8.6),(8.4,11)]),2.2,.8,'p_noir',2);z=(Y>11)&(X<11)&(X>-1)&(Y<20)&((np.floor(X*2)+2*np.floor(Y*2))%5<2);s.c[z&(s.c[...,0]>110)&(s.c[...,0]>s.c[...,2]*1.5)&(Y>9.6+.4*np.abs(X-8))&(X<10)]=R['terre'][2]
    s.meche((x-10*k,68),(x,76),(x+12,66),2,2,'lin',3,1,False);disque_(s,x-2,73,2.8,'turquoise');poing_e(s,15,68,1,'terre');return fin(s,a)
@portrait('sinuhe')
def _():
    s,a=pret(fond_desert(42,34,'papier','fauve',0));x,y,k=42,43,.98;X,Y,F=loc(x,y,k)
    [s.meche(*loc(x,y,k,q)[2]([(6+1.6*i,-15+1.6*i),(16+.8*i,-6+2*i),(14+1.2*i,16+2.4*i)]),6,2,'p_gris',2.5) for q in(-1,1) for i in range(5)]
    torse(s,x,y,k,'cuivre',31,'cornaline');[s.pose((np.abs(((X*q*.55+Y)/8)%1-.5)<.13)&(X*q>0)&(Y>27-.0*X)&(np.abs(X)<30)&(s.c[...,0]>70)&(s.c[...,0]>s.c[...,2]*1.8),c,3.4,0) for q,c in((-1,'lapis'),(1,'papier'))]
    visage(s,x,y,k,'cuivre','long',homme=1,age=1,iris='brunf',fard=None,kohl=1,pa=.7,mc=-.1)
    for j in(1,0): [s.meche(*F([(u*10.6,7+7*(1-u*u)+j),(u*13,16+6*(1-u*u)),(u*8.6,22+11*(1-u*u)+3*j)]),4.6,1.2,'p_gris',3.2-.7*u-.4*j) for u in np.linspace(-1,1,11)]
    [s.meche(*F([(q*.4,9.6),(q*4,9.4),(q*7.6,13)]),3,1,'p_gris',3.6) for q in(-1,1)];[s.meche(*F([(1.5*u,-19),(11*u,-18+4*abs(u)),(13.4*u,-8+5*abs(u))]),5,1.6,'p_gris',3.4-.6*u) for u in(-1,1,-.7,.7,-.35,.35,0) if abs(u)>.3];s.meche(*F([(-5,-19.6),(0,-21.4),(6,-19)]),5,3,'p_gris',3.2);bandeau(s,x,y-11.4*k,k,'cornaline',None,2.6,14);s.meche((74,90),(72,60),(75,30),2.8,3,'brunf',3,1,False);poing_e(s,73,72,1,'cuivre');return fin(s,a)
@portrait('queen-aso')
def _():
    s,a=pret(fond_etoiles(42,36,'rouge',15,.8));buste(s,y=48,k=.92,peau='p_ebene',v='royal',nw=1.2,mf=1.35,perr=('bouclee','jais'),tenue='or',rangs=('or','cornaline','or','p_noir','or','cornaline','or'),perles='or',fard='or',levres='rouge',boucle='or',iris='brunf',l=29,couronne=lambda s:(bandeau(s,42,38.6,.92,'or','cornaline',3.2,15.4),[uraeus(s,42+q*3.2,34.4,.9) for q in(-1,1)],[plume_autruche(s,42+q*5.4,28,22,.95,q,'cornaline' if q<0 else 'lin',.16,3.6) for q in(-1,1)]));return fin(s,a)
if __name__=='__main__':
    A=sys.argv[1:]
    if A[:1]==['--vue']: planche(A[2:] or list(PORTRAITS),A[1],n=7)
    else: print(exporter(A))
