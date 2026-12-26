from chasse_jp import *
from chasse_jp_b import bonhomme,lune,crane
# ---- MIKABOSHI : l'etoile qui ne se soumet pas
def mik_f(f):
    s=ciel('pourp',3.,1.,100,(C,36),110,2.2);etoiles(s,120,96,'soie',40);g=rr(9)
    for i in range(24): a=i*2*math.pi/24;m=s.masque([(C,36),(C+150*math.cos(a-.035),36+150*math.sin(a-.035)),(C+150*math.cos(a+.035),36+150*math.sin(a+.035))],False);s.c[m]=np.clip(s.c[m]*1.0+np.array([46,38,66]),0,255).astype(np.uint8)
    for a,c,d in g.random((9,3)): etoile5(s,W*a,60*c,2.4+1.6*d,'or',5)
    nuage_or(s,22,88,60,4);nuage_or(s,176,92,54,4);return s
def mik(f,h=0):
    s=Toile(W,H);b=1.1*S(f);cx=C;e=0
    # grande etoile derriere la tete
    P=[(cx+(46 if i%2==0 else 24)*math.sin(i*math.pi/8),32+b*.5-(46 if i%2==0 else 24)*.8*math.cos(i*math.pi/8)) for i in range(16)];m=s.masque(P,False);d=np.hypot(xx-cx,yy-32);s.pose(m,'or',5.4-d/15+BB*.6,1);s.pose(m&(np.abs((np.arctan2(yy-32,xx-cx)/(math.pi/8))%1-.5)>.46),'or',2,0)
    # bras et epaules : cuirasse de fer rivetee
    bras(s,[(cx-38,70+b),(cx-62,72+b),(cx-68,50+b)],'indigo',(10,9,6.4),.4);bras(s,[(cx+38,70+b),(cx+60,82+b),(cx+44,92+b)],'indigo',(10,9,7))
    s.forme([(cx-34,104),(cx-34,70+b),(cx-22,60+b),(cx+22,60+b),(cx+34,70+b),(cx+34,104)],'fer',16,amb=1.7,force=4.2)
    for j in range(5): y=66+8*j+b;s.pose((np.abs(yy-y)<.6)&(np.abs(xx-cx)<33),'fer',1,0);[s.px([cx-28+8*i],[y+4],R['or'][5]) for i in range(8)]
    for i in range(-3,5): s.ligne([(cx+8*i-4+4*(1),66+b),(cx+8*i,103)],R['fer'][2])
    for q in(-1,1):
        for j in range(4): s.forme([(cx+q*26,60+7*j+b),(cx+q*(44+2*j),62+7*j+b),(cx+q*(47+2*j),70+7*j+b),(cx+q*27,69+7*j+b)],'laque' if j%2 else 'fer',4,lisse=False,amb=2.4+(q<0)*.4)
    # collier de magatama
    for i in range(11): u=math.pi*(i+.5)/11;x,y=cx-21*math.cos(u),60+14*math.sin(u)+b;s.forme([(x-1.8,y-2),(x+2,y-2),(x+2.4,y+1.4),(x-.6,y+3.8),(x-2,y+3),(x+.2,y+.8)],'jade' if i%2 else 'or',2,amb=3)
    s.forme([(cx-8,46+b),(cx+8,46+b),(cx+10,62+b),(cx-10,62+b)],'pale',6,amb=1.8)
    # cheveux en boucles mizura
    for q in(-1,1): s.forme([(cx+q*13,26+b),(cx+q*23,30+b),(cx+q*25,42+b),(cx+q*21,54+b),(cx+q*14,52+b),(cx+q*13,40+b)],'jais',6,amb=2.4);s.forme([(cx+q*13,39+b),(cx+q*25,39+b),(cx+q*25,43+b),(cx+q*13,43+b)],'laque',3,lisse=False,amb=2.8)
    minois(s,cx,34+b,1.02,'pale','glace',lev='rouge',so='jais',ferme=h,dur=2,masc=1,cou=0,lueur=1)
    s.forme([(cx-18,30+b),(cx-17,18+b),(cx-8,10+b),(cx+8,10+b),(cx+17,18+b),(cx+18,30+b),(cx+10,20+b),(cx,18+b),(cx-10,20+b)],'jais',6,amb=2.6)
    s.forme([(cx-17,21+b),(cx,15+b),(cx+17,21+b),(cx+17,25+b),(cx,19.6+b),(cx-17,25+b)],'or',2,lisse=False,amb=2.8);etoile5(s,cx,11+b,8,'or',5);s.pose(np.hypot(xx-cx,yy-11-b)<2.6,'glace',5,1)
    # lance
    s.meche((cx-60,104),(cx-68,50),(cx-74,-4),2.4,2.2,'bois',4,1,False);s.meche((cx-72.6,10),(cx-75,-2),(cx-77,-16),7,1,'argent',4);s.forme([(cx-76,47+b),(cx-62,45+b),(cx-61,55+b),(cx-74,57+b)],'pale',5,amb=2.6);[s.ligne([(cx-75,48+2.4*i+b),(cx-67,47.6+2.4*i+b)],R['pale'][2]) for i in range(1,4)]
    s.forme([(cx+36,87+b),(cx+48,86+b),(cx+50,96+b),(cx+37,98+b)],'pale',5,amb=2.6);[s.ligne([(cx+37,89.6+2.4*i+b),(cx+45,89+2.4*i+b)],R['pale'][2]) for i in range(3)];return s
def mik_d(s,f):
    # l'etoffe du dieu tisserand qui se referme sur lui
    d=1.6*S(f);Q=spl([(196,64+d),(160,84),(120,98-d),(70,92),(30,99+d),(-6,86)],160)
    for k,(w,r,t) in enumerate(((7,'soie',4.6),(4.6,'fleur',3.6),(1.6,'laque',3.4))):
        m=np.zeros(SH,bool)
        for x,y in Q: m|=(np.abs(xx-x)<1.6)&(np.abs(yy-y)<w)
        s.pose(m,r,t+.9*np.sin(xx*.22+f*math.pi/4)+BB*.4,k==0)
    for x,y in Q[8::14]: s.texte(x-1,y-6,'.a.\naaa\n.a.',{'a':R['indigo'][4]})
# ---- LE CHIEN DU CIEL : 637
def chi_f(f):
    s=ciel('indigo',4.2,1.,84);etoiles(s,110,80,'soie',50);crete(s,78,14,'jais',2.6,52,9);sol(s,90,'jais',2.6);toit(s,30,72,24,10,'jais',.6,'or',4.);s.forme([(12,83),(48,83),(48,94),(12,94)],'laque',3,lisse=False,amb=2.);toit(s,30,80,30,8,'jais',.6,'or',4.);[s.forme([(x-3,88),(x+3,88),(x+3,94),(x-3,94)],'or',2,lisse=False,amb=3.6) for x in(18,30,42)];toit(s,74,82,18,8,'jais',.4,'or',4.);s.forme([(62,91),(86,91),(86,96),(62,96)],'laque',2,lisse=False,amb=2.);return s
def chi(f,h=0):
    s=Toile(W,H);b=1.6*S(f);e=fermes(h);r='indigo';g=rr(6)
    # queue de comete, d'est en ouest
    for c,(n,l,w,ra,t) in enumerate(((16,120,15,'laque',2.6),(15,96,12,'braise',3.),(12,72,9,'braise',4.6),(8,46,7,'soie',5.6))):
        for i in range(n): u=(i+.5)/n;y=26+46*u+b;L=l*(.7+.4*g.random())*(1+.08*math.sin(f*math.pi/2+i*2));s.meche((104,y),(104+L*.5,y-16+5*math.sin(f*math.pi/4+i)),(104+L,y-34+4*math.sin(f*math.pi/4+i*1.7)),w,1,ra,t-.3*(i%2),1 if c==0 else 0)
    # corps lance en avant
    s.forme([(66,54+b),(88,34+b),(122,34+b),(146,44+b),(150,58+b),(128,70+b),(96,76+b),(74,72+b)],r,18,amb=2.4,force=4.6)
    for i in range(60): a,c,d=g.random(3);x,y=80+64*a,38+b+30*c;s.meche((x,y),(x+5,y-1),(x+10,y+1),3.4,.8,r,2.4+2*d-1.*c,0)
    for P,w in(([(84,66+b),(66,78+b),(44,76+b)],7),([(100,70+b),(86,86+b),(64,88+b)],6.6),([(140,58+b),(156,72+b),(172,68+b)],7),([(128,64+b),(140,82+b),(158,82+b)],6.4)):
        s.forme(capsule(P[0],P[1],w,w*.7),r,w,amb=2.5);s.forme(capsule(P[1],P[2],w*.7,w*.5),r,w*.7,amb=2.7);x,y=P[2];q=-1 if x<100 else 1;s.forme([(x-5,y-4),(x+5,y-4),(x+6*q+2,y+3),(x-4,y+4)],r,4,amb=3);[s.meche((x+q*4,y-2+2.2*i),(x+q*8,y-2+2.4*i),(x+q*10,y+2.6*i),2.4,.7,'os',4.6) for i in range(3)]
    # criniere de feu
    for i in range(18): u=math.radians(-120+13*i);s.meche((70+14*math.cos(u),44+b+16*math.sin(u)),(80+20*math.cos(u),40+b+22*math.sin(u)),(94+26*math.cos(u)+2*S(f,i),32+b+28*math.sin(u)),8,1,'braise' if i%2 else 'laque',3.4,1)
    # tete : renard ou chien, gueule ouverte vers l'ouest
    k=1.36;G=0 if h else 20;U=tourne(58,46+b,k,-1,-6-G*.5);L=tourne(58,46+b,k,-1,-6+G+2*S(f,1))
    s.forme(L([(-8,4),(4,5),(16,4.6),(27,4),(28,6.6),(22,9.6),(8,11.6),(-6,12)]),r,5*k,amb=2.2)
    if G: s.forme(U([(-6,3),(8,3),(24,3.6)])+L([(25,4.4),(10,5),(-4,6)]),'gueule',6,amb=1.7);s.forme(U([(-3,4),(8,5)])+L([(8,3),(-2,4)]),'noir',4,cont=0,amb=.8,force=1);s.meche(*L([(2,4.4),(14,1),(25,4)]),5,2.4,'babou',3);[s.meche(*L([(a,5),(a+.4,3),(a-.6,5-c)]),2.8,.7,'os',4.7) for a,c in((25,6),(20,3),(15,3),(10,3))]
    for q,a in((0,-3),(1,5)): s.forme(U([(-9+a,-8),(-15+a,-24),(-6+a,-19),(0+a,-9)]),r,4,amb=2.4+q*.5);s.forme(U([(-8+a,-10),(-12.4+a,-20),(-6+a,-17),(-2.6+a,-10)]),'gueule',3,cont=0,amb=1.7)
    s.forme(U([(-14,8),(-17,-2),(-11,-10),(-3,-12.4),(5,-10),(11,-5),(21,-3.6),(29,-2.4),(31,1),(28,4.4),(16,4.6),(6,5),(-3,9)]),r,9*k,amb=2.5,force=4.6)
    for i in range(12): a,c,d=g.random(3);s.meche(*U([(-8-6*a,-6+13*c),(-13-6*a,-6+14*c),(-19-7*a,-4+17*c)]),4.6,.9,r,3+1.4*d-c)
    s.forme(U([(27,-3.4),(32,-3),(33,0),(29,1.6),(26.6,0)]),'noir',2.4,amb=2.4);s.ligne(U([(28,3.6),(16,3.4),(6,4)]),R['noir'][0]);[s.meche(*U([(a,3.6),(a+.4,6),(a-.6,3.6+c)]),2.8,.7,'os',4.8) for a,c in((26,7),(21,3),(17,3),(13,3),(9,3))]
    p=U([(5,-4.4)])[0];s.forme(U([(-1,-3),(4,-8),(10,-6),(11,-2.6),(5,-1.4)]),'noir',3,cont=0,amb=.8,force=1)
    if e: s.ligne(U([(0,-3),(5,-3),(10,-4)]),R['or'][5],2)
    else: d=np.hypot(xx-p[0],yy-p[1]);s.pose(d<3.3,'or',5.4,0);s.pose((np.abs(xx-p[0])<.9)&(d<3.1),'laque',1,0);s.px([p[0]-1.6],[p[1]-1.6],R['lin'][6])
    s.meche(*U([(-3,-5),(3,-11.4),(12,-6)]),4.6,1.4,'braise',4.4)
    return s
def chi_d(s,f):
    braises(s,34,f,'braise',21,84);bonhomme(s,104,98,.9,'prune',-1,'chignon');bonhomme(s,118,99,.94,'or',-1,'x');s.ligne([(100,86),(94,80)],R['porc'][4],3)
# ---- LE DRAGON AU JOYAU DE CINQ COULEURS
def dra_f(f):
    s=ciel('orage',3.4,1.2,70);g=rr(3)
    for i in range(26): a,c,d=g.random(3);x,y=W*a+2*S(f,i),30*c;rond(s,x,y,18+10*d,6+4*d,'encre',7,cont=0,amb=1.9+d,force=2.6)
    if f in(1,2,5): eclair(s,[(22,14),(30,30),(24,36),(36,56),(31,60),(38,74)],'lin')
    if f in(1,6): eclair(s,[(180,12),(172,28),(178,34),(168,54)],'lin')
    crete(s,82,12,'indigo',2.6,int(4),7);vagues(s,76,f,'indigo',2.3,11);return s
def dra(f,h=0):
    s=Toile(W,H);b=1.3*S(f);e=fermes(h);r='jade';v='tigre';kw=dict(n=230)
    corps(s,[(196,30),(176,16),(148,22),(138,42),(152,60),(178,62)],7,10,r,v,1,crete_='laque',**kw);corps(s,[(186,104),(192,82),(176,62),(148,58),(120,76),(96,96),(66,100)],10,12,r,v,-1,crete_='laque',**kw)
    corps(s,[(40,106),(28,84),(36,60),(60,48+b),(86,44+b)],12,11,r,v,1,crete_='laque',n=200)
    # patte griffue
    s.forme(capsule((44,70),(62,84),6,4.6),r,5,amb=2.4);s.forme(capsule((62,84),(78,78),4.6,3.6),r,4,amb=2.7);[s.meche((78,78),(88+2*i,72+6*i),(92-1*i,80+7*i),4,1,'or',3.4) for i in range(3)]
    # tete tournee vers la droite
    x,y=92,36+b;k=1.5;G=0 if h else 15;U=tourne(x,y,k,1,-4-G*.5);L=tourne(x,y,k,1,-4+G+1.6*S(f,1))
    for i in range(11): u=math.radians(110+17*i);p=(x-8+14*math.cos(u),y+2-13*math.sin(u));s.meche(p,(p[0]-12,p[1]-6*math.sin(u)-3),(p[0]-26+2*S(f,i),p[1]-10*math.sin(u)+3*S(f,i)),8,1,'laque' if i%2 else 'braise',2.9)
    for a,c in((-4,0),(2,1)): P=U([(a-3,-8),(a-12,-14),(a-24,-15)]);s.meche(*P,4.6,1.4,'os',3.4);s.meche(P[1],U([(a-15,-18)])[0],U([(a-20,-20)])[0],3,.8,'os',3.8)
    s.forme(L([(-9,3),(4,4),(16,3.4),(26,2.4),(28.6,5),(24,9),(10,11),(-6,11)]),r,5*k,amb=2.2);s.forme(L([(-6,7),(10,8),(24,6),(23,9),(10,11),(-6,11)]),v,3*k,cont=0,amb=2.4)
    if G: s.forme(U([(-6,3),(8,3),(23,3)])+L([(24,3),(10,4),(-4,5)]),'gueule',6,amb=1.8);s.forme(U([(-4,4),(7,5)])+L([(7,2),(-2,3)]),'noir',4,cont=0,amb=.8,force=1);s.meche(*L([(2,4),(15,-1),(28,3)]),5.4,1.4,'babou',3);[s.meche(*L([(a,4),(a+.4,2),(a-.8,4-c)]),2.8,.7,'os',4.7) for a,c in((25,6.6),(20,3.4),(15.6,3),(11,3))]
    m=s.forme(U([(-13,7),(-15,-2),(-10,-9),(-2,-12),(6,-10),(11,-6),(18,-5.6),(24,-8.6),(29.6,-6),(31,-1),(28,3.6),(18,3.4),(6,4),(-4,8)]),r,8*k,amb=2.5,force=4.7);ecailles(s,m&(xx<x+10),r,xx,yy,2.6,.9)
    s.pose(((xx-U([(26.6,-4.6)])[0][0])/2)**2+((yy-U([(26.6,-4.6)])[0][1])/1.5)**2<1,'noir',1,1);s.ligne(U([(29,2.6),(18,2.2),(6,3)]),R['noir'][0]);[s.meche(*U([(a,2.6),(a+.4,5),(a-.6,2.6+c)]),2.8,.7,'os',4.8) for a,c in((27,7),(22,3.4),(18,3),(14,3),(10,3))]
    for q in(0,1): s.meche(U([(27,-2)])[0],U([(38+3*q,-14+16*q+2*S(f,q))])[0],U([(52-2*q,-6+16*q+3*S(f,q+1))])[0],2.4,.8,'or',4)
    p=U([(6,-4.6)])[0];s.forme(U([(0,-2),(4,-8),(11,-6),(12,-2.6),(6,-1)]),'noir',3,cont=0,amb=.8,force=1)
    if e: s.ligne(U([(1,-3),(6,-3),(11,-4)]),R['or'][5],2)
    else: d=np.hypot(xx-p[0],yy-p[1]);s.pose(d<3.5,'or',5+.6*(yy>p[1]),0);s.pose((np.abs(xx-p[0])<.9)&(d<3.3),'noir',1,0);s.px([p[0]-1.6],[p[1]-1.6],R['lin'][6])
    for i in range(4): s.meche(*U([(-2+3.4*i,-6),(-2+3.6*i,-11),(-6+3.6*i,-15+i)]),4.4,1,'braise' if i%2 else 'laque',3.8)
    # le joyau, au cou
    X,Y=66,70+b;halo(s,X,Y,1,1,(0,0,0),0)
    for i in range(12): a=i*math.pi/6+f*math.pi/48;s.meche((X+8*math.cos(a),Y+8*math.sin(a)),(X+12*math.cos(a+.1),Y+12*math.sin(a+.1)),(X+(18 if i%2 else 14)*math.cos(a),Y+(18 if i%2 else 14)*math.sin(a)),3,.7,'or',5,0)
    d=np.hypot(xx-X,yy-Y);z=d<9.4;s.pose(z,'soie',4.6,1);u=((np.arctan2(yy-Y,xx-X)/(2*math.pi)+d/40+f/40)%1)*5
    for i,(c,t) in enumerate((('laque',4.2),('or',4.8),('jade',4.2),('indigo',4.6),('soie',5.6))): s.pose((d<8.6)&(np.floor(u)==i),c,t-d*.14+BB*.6,0)
    s.pose(((xx-X+3)/2.6)**2+((yy-Y+3.6)/1.6)**2<1,'lin',6,0);return s
def dra_d(s,f):
    # le bateau du grand conseiller Otomo
    d=1.6*S(f,2);x,y=150,86+d;s.forme([(x-24,y-6),(x-14,y),(x+14,y),(x+25,y-9),(x+20,y+7),(x-15,y+7)],'laque',4,lisse=False,amb=2.8);s.ligne([(x-22,y-3),(x-14,y+2.6),(x+14,y+2.6),(x+23,y-6)],R['or'][5]);s.ligne([(x,y),(x-3,y-34)],R['bois'][5],3);s.forme([(x-17,y-31),(x+9,y-34),(x+11+d,y-20),(x+8,y-9),(x-14,y-7),(x-12+d,y-19)],'soie',6,lisse=False,amb=2.4);[s.ligne([(x-15+a*.1,y-30+a),(x+9,y-32+a)],R['soie'][2]) for a in(7,14,20)];s.forme([(x-6,y-20),(x-1,y-22),(x+3,y-20),(x-1,y-15)],'laque',2,amb=2.8);[bonhomme(s,x+a,y+2,.6,c,1,'chignon') for a,c in((-12,'indigo'),(12,'prune'))]
    vagues(s,95,f,'indigo',2.8,11);g=rr(2);[s.ligne([((a*W-3*f)%W,(100*c+13*f)%104),((a*W-3*f)%W-2.4,(100*c+13*f)%104+6)],R['orage'][5]) for a,c in g.random((40,2))]
A3={'mikaboshi':(mik_f,mik,mik_d),'heavenly-dog':(chi_f,chi,chi_d),'jewel-dragon':(dra_f,dra,dra_d)}
if __name__=='__main__': monter({k:A3[k] for k in sys.argv[2:] or A3},sys.argv[1],3)
