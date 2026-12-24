"""Babi, Ammit, le serpent qui ne meurt pas"""
from boss_base import *
import boss_a;from boss_a import croco,bras,torse
# ---- BABI : babouin hamadryas devant les portes du ciel, qu'il tient par le verrou
def babi_f(f):
    s=ciel('duat',4.6,1.4,100);etoiles(s,60,96,'or',5)
    for q in(-1,1): # vantaux dores
        x0=C+q*2;s.forme([(x0,-4),(C+q*66,-4),(C+q*66,104),(x0,104)],'cuivre',10,lisse=False,amb=1.5,force=2.6)
        for i in range(4):
            y=2+25*i;s.forme([(C+q*7,y),(C+q*60,y),(C+q*60,y+20),(C+q*7,y+20)],'duat',4,lisse=False,amb=2.2,force=2.4)
            for a in range(6): etoile5(s,C+q*(14+8.4*a),y+(6 if a%2 else 14),2.6,'or',4 if (a+i)%3 else 5)
        [rond(s,C+q*(3.6 if k%2 else 63),1+12.4*(k//2),1.5,1.5,'or',amb=2.6) for k in range(18)]
        colonne(s,C+q*80,8,104,9,'sable',-.3);signes(s,C+q*80,36,96,('ra','plume','oeil','eau','djed') if q<0 else ('ankh','maison','vip','roseau','pain'),R['sable'][2],1)
    s.pose(yy<4,'lapis',2.4+BB,1);lisiere(s,3);return s
def babouin(s,cx,cy,k,h=0,g=1.,f=1,r='babou',po='camail'):
    """babouin hamadryas de face : crane bas, arcade forte, yeux rapproches, long museau nu, canines, favoris en ailes"""
    F=lambda P:[(cx+a*k,cy+b*k) for a,b in P];M=lambda q,P:F([(q*a,b) for a,b in P]);G=14*g;n=rr(4);h=fermes(h)
    for j in range(4): # favoris
        for q in(-1,1):
            for i in range(10):
                u=math.radians(-64+13.5*i);a=13-1.5*j;L=30-4.6*j-5*abs(math.sin(u*.8))+n.normal(0,1);s.meche(F([(q*a*math.cos(u),-2+a*math.sin(u))])[0],F([(q*(a+L*.55)*math.cos(u*.86),-4+(a+L*.5)*math.sin(u*.9))])[0],F([(q*(a+L)*math.cos(u*.92+.1),1+(a+L*.86)*math.sin(u*.92+.14))])[0],8.4*k,1.2,po,2.1+.45*j+(q<0)*.35-.04*i)
    for i in range(9): u=i/4-1;s.meche(*F([(u*9,-12),(u*13,-19+2*abs(u)),(u*17,-23+5*abs(u))]),6*k,1.4,po,2.9-.3*u)
    for q in(-1,1): s.forme(M(q,[(12,-5),(15.4,-8),(18,-5),(17,1),(13,2)]),r,3*k,amb=2);s.forme(M(q,[(13.6,-4),(15.4,-5.6),(16.4,-3),(15,-.6)]),'noir',2,cont=0,amb=1.6)
    # gueule
    if g>.05:
        s.forme(F([(-9.4,16),(9.4,16),(9.6,22+G),(6,28+G),(0,29.4+G),(-6,28+G),(-9.6,22+G)]),r,6*k,amb=1.9);s.forme(F([(-7.8,16),(7.8,16),(7.4,21+G),(3.8,24+G),(-3.8,24+G),(-7.4,21+G)]),'noir',4*k,amb=.8,force=1)
        s.forme(F([(-6.6,18),(6.6,18),(5.6,22+G*.3),(-5.6,22+G*.3)]),'sang',4*k,cont=0,amb=2.2);s.forme(F([(-4.2,24+G*.15),(0,22.6+G*.15),(4.2,24+G*.15),(4,22+G),(0,23.6+G),(-4,22+G)]),'babou',4*k,cont=0,amb=2.8);s.ligne(F([(0,24+G*.3),(0,22+G)]),R['babou'][2])
        for q in(-1,1): s.meche(*M(q,[(5.8,22.4+G),(6.2,17+G),(5.8,12.6+G)]),2.9*k,.8,'lin',4.4)
        for a in(-3.4,-1.1,1.1,3.4): s.forme(F([(a-1,24+G),(a-1,20.4+G),(a+1,20.4+G),(a+1,24+G)]),'lin',1.4,lisse=False,amb=3)
    # crane, arcade
    s.forme(F([(-11,-9),(-5,-13.6),(5,-13.6),(11,-9),(14,-2),(12.6,5),(10.6,14),(10.4,19),(6,22),(0,22.8),(-6,22),(-10.4,19),(-10.6,14),(-12.6,5),(-14,-2)]),r,10*k,amb=2.1,force=4.5)
    for i in range(7): u=i/3-1;s.meche(*F([(u*9,-11.6+1.4*abs(u)),(u*9.6,-15+1.4*abs(u)),(u*11,-19+3*abs(u))]),4.4*k,1,po,2.6)
    for q in(-1,1): # os du museau, stries
        s.forme(M(q,[(3.4,0),(7.4,1),(9.4,8),(8.8,14),(5,14.6),(3.8,8)]),r,3*k,cont=0,amb=3+(q<0)*.4,force=3.6);[pli(s,M(q,[(4.8+.5*i,2.2+3*i),(7.6+.3*i,3.4+3*i),(9.4,6+2.6*i)]),r,.5*k,1.4) for i in range(4)]
        E=M(q,[(1.6,-2),(4.4,-4.4),(9,-6),(11.4,-5.4),(9,-1),(4.4,-.4)]);s.forme(E,'noir',3,cont=0,amb=.8,force=1)
        x,y=cx+q*6.1*k,cy-2.8*k
        if h: s.ligne(M(q,[(2.6,-2.6),(6,-1.6),(10,-3)]),R[r][4])
        else: m=((xx-x)/(2.9*k))**2+((yy-y)/(1.75*k))**2<1;s.pose(m,'or',4.4+1.4*(yy>y),0);s.pose(m&(np.hypot(xx-x,yy-y)<1.05*k),'noir',1.,0);s.px([x-1.2*k],[y-1.2*k],R['lin'][6])
    s.forme(F([(-13,-6.4),(-10,-10),(-4,-9),(0,-7),(4,-9),(10,-10),(13,-6.4),(8,-5.8),(3.4,-3.4),(0,-2.2),(-3.4,-3.4),(-8,-5.8)]),r,3*k,amb=2.7,force=4.2)
    s.forme(F([(-3,-4),(3,-4),(4.2,8),(4.6,14),(-4.6,14),(-4.2,8)]),r,4.4*k,cont=0,amb=3.1,force=3.4);[s.ligne(M(q,[(3,-1),(4.2,8),(4.6,13)]),R[r][2]) for q in(-1,1)]
    s.forme(F([(-6,13.4),(-3,12),(3,12),(6,13.4),(6.6,17),(3,18.4),(-3,18.4),(-6.6,17)]),r,4*k,amb=2.8);[s.pose(((xx-cx-q*3*k)/(1.8*k))**2+((yy-cy-15.2*k)/(1.5*k))**2<1,'noir',1.,0) for q in(-1,1)];s.ligne(F([(0,13),(0,18)]),R[r][1])
    s.ligne(F([(-9.6,18.6),(-5,20.4),(0,19.6),(5,20.4),(9.6,18.6)]),R[r][1])
    for q in(-1,1): s.meche(*M(q,[(6.6,20),(7.3,27),(6.4,35 if g>.05 else 27)]),4*k,.8,'lin',4.9)
    if g>.05: [s.forme(F([(a-1.1,20.4),(a+1.1,20.4),(a+1,24.4),(a-1,24.4)]),'lin',1.4,lisse=False,amb=3.4) for a in(-3.6,-1.2,1.2,3.6)]
def babi(f,h=0):
    s=Toile(W,H);b=1.2*S(f);n=rr(9)
    s.forme([(30,104),(34,70+b),(52,50+b),(C,42+b),(140,50+b),(158,70+b),(162,104)],'camail',22,amb=1.4)
    for j in range(5): # camail argente
        for i in range(18):
            u=(i+.5*(j%2))/17.5*2-1
            if abs(u)<=1: x=C+u*(60-4*j);y=48+8.6*j-10*(1-u*u)+16*u*u+b;s.meche((x,y),(x+u*6,y+11),(x+u*8+n.normal(0,1.4),y+23+5*n.random()),9.4,1.4,'camail',1.8+.36*j-.5*u)
    for q in(-1,1): s.forme(capsule((C+q*50,76+b),(C+q*48,96),10.4,9),'camail',9,amb=1.8+(q<0)*.4);[s.meche((C+q*(41+5*i),68+2*i+b),(C+q*(41+5.4*i),78+2*i),(C+q*(40+5.2*i),89+i),7,1.2,'camail',2.5+(q<0)*.5) for i in range(5)]
    babouin(s,C,34+b,1.3,h,.1 if h else .62+.12*S(f,1),f)
    # verrou du ciel : barre d'or
    y=90;s.forme([(20,y-4),(172,y-4),(172,y+5),(20,y+5)],'or',4.6,lisse=False,amb=2.2,force=4.4);s.ligne([(22,y-2),(170,y-2)],R['or'][6])
    for q in(-1,1): s.forme([(C+q*70,y-7),(C+q*78,y-7),(C+q*78,y+8),(C+q*70,y+8)],'or',4,lisse=False,amb=2.6);rond(s,C+q*74,y+.5,2.6,2.6,'carn',amb=2.8)
    for q in(-1,1):
        x=C+q*46;s.forme([(x-10,y-9),(x+10,y-9),(x+11,y),(x-11,y)],'noir2',5,amb=2.4)
        for i in range(4): X=x-7.4+4.9*i;s.forme(capsule((X,y-6),(X+.2,y+6),2.7,2.3),'noir2',3,amb=2.7);s.meche((X,y+5),(X,y+8),(X+.2,y+10),3,1.2,'silex',2.4);pli(s,[(X-1.6,y-1),(X+1.6,y-1)],'noir2',.5,1)
        s.forme(capsule((x-q*11,y-4),(x-q*8,y+4),2.8,2.4),'noir2',3,amb=2.6)
    return s
# ---- AMMIT : salle des Deux Maat, balance
def amm_f(f):
    s=Toile(W,H);s.a[:]=True;s.pose(yy>0,'pap',2.5+1.4*np.clip(1-np.hypot((xx-120)/110,(yy-36)/60),0,1)+BB*.8,0)
    s.pose(yy<13,'lapis',2.2+BB*.8,0);plafond(s,3,13,11);lisiere(s,13)
    for i in range(12): # les juges assis, plume sur la tete
        x=9+16*i;c=('carn','turq','lapis')[i%3];s.forme([(x-4.4,34),(x-4,27),(x-1,24.6),(x+2,26),(x+3,29),(x+5.6,30),(x+5.6,34)],c,3,amb=2.4);rond(s,x-.4,22.6,2.1,2.3,'cuivre',2,amb=2.4);s.forme([(x-1.2,20),(x+1.6,20.2),(x+1.,21.6),(x-.6,22),(x-.4,26.6),(x-3.4,26.6),(x-3.4,22)],'noir',2,cont=0,amb=2.4,lisse=False);s.meche((x-.6,20.6),(x-1,18),(x+1,16.8),2,1.2,'lin',4,0)
    s.pose((yy>35)&(yy<36.4),'or',4+BB,1)
    for x,c in((44,('eau','oeil','plume','vip')),(56,('ankh','pain','roseau','ra')),(166,('djed','maison','eau','ankh')),(178,('plume','ra','oeil','pain'))): s.ligne([(x-6,38),(x-6,82)],R['pap'][2]);signes(s,x,40,80,c,R['carn'][2])
    lisiere(s,79);s.pose(yy>84,'sable',2.6-.04*(yy-84)+BB*.8+.9*(((np.floor((xx-C)/(2.4+.36*(yy-80)))+np.floor(np.clip(yy-84,0,99)**.7))%2)),1)
    colonne(s,6,2,96,9,'sable',.1);halo(s,150,40,60,50,(255,200,110),.35);return s
def balance(s,x,y,f,h=0):
    d=1.6*S(f)*(1 if not h else 0)+1.6
    s.forme([(x-1.6,y),(x+1.6,y),(x+2.2,y+62),(x-2.2,y+62)],'or',2,lisse=False,amb=2.4);s.forme([(x-10,y+62),(x+10,y+62),(x+12,y+67),(x-12,y+67)],'or',3,lisse=False,amb=2.4)
    P=[(x-27,y+4+d),(x-14,y+4+d*.4),(x,y+3),(x+14,y+4-d*.4),(x+27,y+4-d)];s.forme([(a,c-1.4) for a,c in P]+[(a,c+1.4) for a,c in P[::-1]],'or',2,amb=2.6)
    m=s.masque([(x-2.6,y),(x-2.8,y-6),(x,y-8.6),(x+2.8,y-6),(x+2.6,y)]);s.pose(m,'cuivre',3.4+BB*.5,1);s.meche((x,y-8),(x-1,y-14),(x+2.4,y-17),3,1.6,'lin',3.8)
    for q,c in((-1,d),(1,-d)):
        X,Y=x+q*27,y+5+c;[s.ligne([(X,Y),(X+a,Y+21)],R['or'][3]) for a in(-9,0,9)];s.forme([(X-11,Y+21),(X+11,Y+21),(X+7,Y+26),(X-7,Y+26)],'or',3,amb=2.6)
        if q<0: # le coeur : signe ib, petit vase
            s.forme([(X-4.4,Y+13),(X-6.4,Y+11),(X-5,Y+15),(X-3.4,Y+20),(X,Y+21.4),(X+3.4,Y+20),(X+5,Y+15),(X+6.4,Y+11),(X+4.4,Y+13),(X+3,Y+10.4),(X-3,Y+10.4)],'carn',4,amb=2.4);s.forme([(X-3,Y+8),(X+3,Y+8),(X+2.6,Y+11),(X-2.6,Y+11)],'or',2,lisse=False,amb=2.8)
        else: s.meche((X-1,Y+22),(X-3,Y+11),(X+3,Y+1),6.4,3,'lin',3.4);s.ligne([(X-1,Y+22),(X-1.6,Y+13),(X+1,Y+4)],R['lin'][2])
def ammit(f,h=0):
    s=Toile(W,H);b=1.1*S(f);n=rr(3)
    # arriere-train d'hippopotame
    s.meche((143,58+b),(151,60+b),(150,70+b),5,2.4,'hippo',2.6)
    s.forme([(82,56+b),(104,50+b),(126,47+b),(142,54+b),(150,68+b),(148,82),(138,88),(100,88),(84,80)],'hippo',19,amb=2.,force=4.6)
    s.forme([(100,76),(118,76),(118,96),(100,96)],'hippo',8,amb=1.5) # patte du fond
    s.forme([(120,62+b),(136,60+b),(147,70+b),(147,82),(143,96),(124,96),(122,84),(116,76)],'hippo',12,amb=2.4,force=4.4)
    for x in(126.4,131.8,137.2,142): s.forme(capsule((x,95),(x-.6,96.4),2.6,2.4),'hippo',2.6,amb=2.8);s.px([x-1.4,x-.4],[97,97],R['lin'][5])
    for P in([(128,52+b),(134,60+b),(133,70+b)],[(122,78),(130,82),(140,80)],[(140,60+b),(144,68+b),(143,76)],[(100,84),(112,86),(120,83)]): pli(s,P,'hippo',.8,1.4)
    # avant-train de lion
    s.forme([(66,54+b),(88,52+b),(104,58+b),(108,74),(100,86),(70,86)],'fauve',14,amb=2.)
    s.forme([(86,72),(98,72),(97,88),(102,92),(102,96.6),(84,96.6)],'fauve',6,amb=1.6)
    s.forme([(64,64+b),(82,66+b),(82,84),(83,91),(82,97),(58,97),(57,93),(64,88)],'fauve',8,amb=2.4,force=4.3)
    for x in(60,65.4,71): s.forme(capsule((x+1,92.6),(x,95),3.1,2.7),'fauve',3,amb=2.9);s.meche((x-1,95),(x-3,95.6),(x-3.6,98.4),2.6,.8,'silex',4)
    for x in(87,92): s.forme(capsule((x+1,93),(x,95),2.8,2.4),'fauve',3,amb=2)
    pli(s,[(82,68+b),(84,78),(82,88)],'fauve',.8,1.4)
    # criniere : meches fauves, puis pan de coiffe raye
    s.forme([(74,20+b),(90,22+b),(104,36+b),(110,54+b),(106,72+b),(90,80+b),(74,72+b)],'terre',14,amb=1.6)
    for j in range(6):
        for i in range(8-(j%2)): v=(i+.5*(j%2))/7.5;a=math.radians(-70+138*v);R_=40-6.4*j;x=66+R_*math.cos(a)*1.02;y=48+R_*math.sin(a)*.86+b;s.meche((x-3,y-3),(x+3.4+n.normal(0,.6),y+2),(x+2.4,y+10+n.normal(0,1)),6.6,1,'terre' if j%2 or j<2 else 'fauve',2.3+.22*j-.1*(a>.4))
    P=[(66,24+b),(80,20+b),(92,28+b),(95,44+b),(92,64+b),(74,68+b),(72,50+b)];m=s.forme(P,'lapis',8,amb=2.);z=np.hypot(xx-62,(yy-30-b)*.9);s.pose(m&((z%4.6)<1.5),'or',s.vol(m,8,amb=2.5),0)
    s.forme([(73,66+b),(93,62+b),(93.4,67+b),(73.6,71.4+b)],'or',3,lisse=False,amb=2.6)
    croco(s,72,38+b,1.06,-1,.1 if h else .5+.12*S(f,1),h,f=f,ton=.1)
    balance(s,153,24,f);return s
def amm_d(s,f): flammes(s,2,40,101,13,f,7,5,'braise');halo(s,20,96,44,24,(255,130,50),.5)
# ---- LE SERPENT QUI NE MEURT PAS : sous le fleuve de Coptos
def und_f(f):
    s=ciel('eau',1.4,4.4,96)
    for i in range(6): # rais de lumiere
        x=16+34*i+3*S(f,i);m=np.abs(xx-x-(yy*.36))<4+yy*.06;s.pose(m,'eau',np.clip(4.6+(1.6-4.6)*0-.034*yy+.9-.5*(np.abs(xx-x-yy*.36)>2.6+yy*.04)+BB*.9,1,6),0)
    s.pose(yy<4+1.4*np.sin(xx*.2+f*math.pi/4),'eau',5.4+BB,0);crete(s,86,16,'eau',1.8,31,8);crete(s,94,10,'eau',1.2,33,8)
    for x,l,q in((10,44,1),(20,30,-1),(178,48,-1),(186,34,1),(168,22,1)): [s.meche((x+a,100),(x+a+q*5+2*S(f,x),100-l*.5),(x+a-q*3+4*S(f,x+1),100-l+abs(a)*2),3.4,1,'mousse',1.9+.2*a,1) for a in(-4,0,4)]
    return s
def cobra(s,cx,cy,k,h=0,g=1.,r='cobra',v='pap',f=1):
    """cobra d'Egypte de face, capuchon ouvert"""
    F=lambda P:[(cx+a*k,cy+b*k) for a,b in P];M=lambda q,P:F([(q*a,b) for a,b in P]);G=8*g;h=fermes(h)
    m=s.forme(F([(-9,-6),(-19,1),(-27,13),(-29,27),(-24,41),(-15,52),(-10,62),(10,62),(15,52),(24,41),(29,27),(27,13),(19,1),(9,-6)]),r,11*k,amb=2.1,force=4.2);X=(xx-cx)/k;Y=(yy-cy)/k
    ecailles(s,m,r,xx+60,yy+X*X*.012*k,3.1*k,1.05)
    vm=m&(np.abs(X)<9.4+4*np.sin(np.clip((Y+4)/60,0,1)*math.pi))&(Y>2);s.pose(vm,v,s.vol(m,14*k,amb=3)+.7-1.9*(((Y+X*X*.014)%6.2)<1.3)-.9*(np.abs(X)>8.6+4*np.sin(np.clip((Y+4)/60,0,1)*math.pi)-1.6),1)
    for y,h_ in((15,3.6),(27,2.6)): q=m&~vm&(np.abs(Y-y-X*X*.006)<h_);module(s,q,r,-1.7)
    for q in(-1,1): s.meche(*M(q,[(17,2),(24,11),(26.6,25)]),1.6*k,.8,r,5.4,0)
    # tete large et plate
    if g>.05:
        s.forme(F([(-9,4),(9,4),(8,11+G),(4,15+G),(-4,15+G),(-8,11+G)]),v,5*k,amb=2.2);s.forme(F([(-7.6,4),(7.6,4),(6.6,10+G),(3,12.6+G),(-3,12.6+G),(-6.6,10+G)]),'sang',4*k,amb=1.9);s.forme(F([(-2.4,6+G*.4),(2.4,6+G*.4),(2,10+G),(-2,10+G)]),'babou',2*k,cont=0,amb=2.4)
    s.forme(F([(-6,-17),(0,-18.4),(6,-17),(11.4,-11),(13.4,-4),(12,3),(8,7),(3,8.6),(-3,8.6),(-8,7),(-12,3),(-13.4,-4),(-11.4,-11)]),r,9*k,amb=2.4,force=4.6)
    for q in(-1,1): # plaques de la tete
        for P in([(1,-16),(5,-15),(6,-9),(1,-8)],[(6.4,-14),(10,-9.4),(9.6,-6),(6.8,-8)],[(1,-7),(5.4,-8),(5.6,-3),(1.6,0)]): s.forme(M(q,P),r,2.6*k,amb=2.9+(q<0)*.5,force=3.4,lisse=False)
        E=M(q,[(4.6,-4.8),(8,-8),(13,-7),(13,-2),(9,.4),(5.4,-1)]);s.forme(E,'noir',3,amb=.8,force=1);x,y=cx+q*9*k,cy-3.8*k
        if h: s.ligne(M(q,[(5.4,-3.6),(9,-2.4),(12.6,-4)]),R['or'][4])
        else: mm=((xx-x)/(3.1*k))**2+((yy-y)/(2.5*k))**2<1;s.pose(mm,'braise',4.6+1.4*(yy>y),0);s.pose(mm&(np.abs(xx-x)<.7*k),'noir',1.,0);s.px([x-1.6*k],[y-1.4*k],R['lin'][6])
        s.meche(*M(q,[(3.4,-4),(8,-9.4),(13.8,-8)]),3.2*k,1.2,r,3.9+(q<0)*.3)
        s.pose(((xx-cx-q*3.2*k)/(1.2*k))**2+((yy-cy-3*k)/(.9*k))**2<1,'noir',1.,0);[s.ligne(M(q,[(4.4+2.4*i,3+.0*i),(4.8+2.3*i,6.6-.9*i)]),R[r][1]) for i in range(3)]
        if g>.05: s.meche(*M(q,[(4.4,6.4),(5.4,12),(4.2,19)]),2.9*k,.7,'lin',4.9)
    s.ligne(F([(-11,4),(-5,7.4),(0,6),(5,7.4),(11,4)]),R[r][0])
    if g>.05:
        w=2*S(f,1);s.ligne(F([(0,10+G*.6),(w*.5,18+G),(w,23+G)]),R['carn'][4]);[s.ligne(F([(w,23+G),(w+q*3,28+G)]),R['carn'][4]) for q in(-1,1)]
R['cobra']=hx('04100e 0a3230 12564c 1f8268 48b088 9cdca4 f0f8c0')
def couture(s,x,y,a,l,w=3.4):
    """corps tranche puis recolle : bague de sable et de lumiere"""
    c,q=math.cos(a),math.sin(a);u=(xx-x)*c+(yy-y)*q;v=-(xx-x)*q+(yy-y)*c;m=(np.abs(u)<w/2+.5*np.sin(v*1.7))&(np.abs(v)<l);s.pose(m,'or',4.6+BB*1.4-.8*(np.abs(v)>l*.6),2)
def und(f,h=0):
    s=Toile(W,H);b=1.1*S(f)
    # anneaux derriere le coffre
    corps(s,[(188,66),(170,48+b),(146,54+b),(140,72),(154,88),(178,92),(198,84)],8,8,'cobra','pap',1,n=200)
    corps(s,[(-6,72),(14,56-b),(40,54-b),(54,70),(42,88),(18,92),(-8,88)],8,8,'cobra','pap',-1,n=200)
    couture(s,28,53-b,-.1,8.6);couture(s,166,49.6+b,.5,8.6);couture(s,28,91,.1,8.6);couture(s,166,91,.2,8.6)
    # corps dresse puis tete
    corps(s,[(C+30,104),(C+22,92),(C+6,84+b),(C,70+b)],11,11,'cobra','pap',1,n=80)
    cobra(s,C,23+b,1.02,h,.1 if h else .8+.12*S(f,1),f=f);couture(s,C,65+b,math.pi/2,17,3.6)
    # coffre du Livre, boites emboitees
    y=77
    for i,(l,t,r) in enumerate(((36,0,'silex'),(31,3.4,'cuivre'),(26.6,6,'bois'),(22.6,8.2,'argent'),(18.6,10,'or'))): s.forme([(C-l,y+t),(C+l,y+t),(C+l-1,104),(C-l+1,104)],r,3.4,lisse=False,amb=2.1+.15*i)
    s.forme([(C-15,y+12.6),(C+15,y+12.6),(C+14,104),(C-14,104)],'noir',4,lisse=False,amb=1.,force=1)
    s.forme(capsule((C-10,y+17),(C+10,y+17),3.6,3.6),'pap',3.4,amb=3.);[rond(s,C+q*12.4,y+17,1.8,4,'or',amb=2.8) for q in(-1,1)];rond(s,C,y+17,1.7,2.4,'carn',amb=3)
    for q in(-1,1): [rond(s,C+q*33.4,y+4+7*i,1.1,1.1,'or',amb=2.8) for i in range(3)]
    return s
def scorpion(s,x,y,k,q=1,r='noir2'):
    F=lambda P:[(x+q*a*k,y+c*k) for a,c in P]
    for i in range(4): s.ligne(F([(-2+2*i,1),(-3+2.6*i,4),(-5+3*i,6)]),R[r][3])
    for i,(a,c) in enumerate(((-6,-1),(-9,-3.4),(-10.6,-6.6),(-10,-10),(-7.4,-12.4))): rond(s,*F([(a,c)])[0],2.1*k,1.8*k,r,amb=2.8)
    s.meche(*F([(-7,-13),(-4,-13.6),(-3.6,-10)]),2*k,.7,'carn',3.4);s.forme(F([(-5,0),(-3,-3),(3,-3),(6,-1),(6,2),(2,3),(-4,2.6)]),r,3*k,amb=2.6)
    for c in(-1,1): s.meche(*F([(5,0),(9,-1+3*c),(11,-3+2*c)]),2*k,1.6,r,3);s.forme(F([(10,-3+2*c),(13,-6+2*c),(15,-4+2*c),(12.6,-3.6+2*c),(15,-1.6+2*c),(12,-1+2*c)]),r,2*k,lisse=False,amb=3)
def und_d(s,f):
    halo(s,C,90,60,30,(255,210,110),.4);scorpion(s,44,95,.82,1);scorpion(s,150,95,.82,-1)
    for i,(a,c,d) in enumerate(rr(12).random((22,3))): u=(c+f/8)%1;x,y=a*W+2*S(f,i),96-94*u;m=np.hypot(xx-x,yy-y)<1+1.3*d;s.pose(m&(np.hypot(xx-x,yy-y)>.4+1.*d),'eau',5.4,0);s.px([x-.4],[y-.6*d-.4],R['lin'][6])
B_={'babi':(babi_f,babi,rien),'ammit':(amm_f,ammit,amm_d),'undying-serpent':(und_f,und,und_d)}
if __name__=='__main__': monter({k:B_[k] for k in sys.argv[2:]} if len(sys.argv)>2 else B_,sys.argv[1],5,cols=1)
