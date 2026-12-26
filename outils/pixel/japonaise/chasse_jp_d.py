from chasse_jp import *
from chasse_jp_b import bonhomme,lune,crane
from boss_a import croco
def bulles(s,f,n=26,seed=5):
    for a,c,d in rr(seed).random((n,3)): u=(c+f/8)%1;x,y=W*a+2*math.sin(u*9+a*7),100*(1-u);r=.8+1.8*d;q=np.hypot(xx-x,yy-y);s.pose((q<r)&(q>r-.7),'ecume',5,0)
def algue(s,x,y,h,f,r='jade',ton=0):
    d=3*S(f,x*.2);s.meche((x,y),(x-5+d,y-h*.5),(x+4-d,y-h),4.4,1.2,r,2.4+ton)
# ---- WANI : le monstre de la mer qui ramene Hoori
def wan_f(f):
    s=ciel('mer',1.6,5.2,100);[s.c.__setitem__(m,np.clip(s.c[m]*1.25+np.array([6,18,20]),0,255).astype(np.uint8)) for m in [((xx+yy*.5-x)%400<w)&(BB>-.3)&(yy<78) for x,w in((36,9),(84,14),(150,8),(196,12))]]
    crete(s,92,10,'orage',2.,5,8);
    for x,y,k in((150,80,1),(162,84,.8),(24,84,.9)): # palais au loin et coraux
        pass
    toit(s,166,58,20,8,'jade',-.4,'or',4.);s.forme([(152,66),(180,66),(180,84),(152,84)],'laque',3,lisse=False,amb=1.6);toit(s,166,70,28,8,'jade',-.4,'or',4.);s.forme([(146,79),(186,79),(186,94),(146,94)],'laque',3,lisse=False,amb=1.6);[s.forme([(x-2.4,83),(x+2.4,83),(x+2.4,91),(x-2.4,91)],'or',2,lisse=False,amb=3.4) for x in(153,166,179)]
    sol(s,92,'orage',3.);[algue(s,x,98,h,f,r) for x,h,r in((8,34,'jade'),(15,24,'mousse'),(22,30,'jade'),(188,26,'jade'),(140,18,'mousse'))]
    g=rr(4);[(s.forme([(x-3,y),(x,y-1.6),(x+3,y),(x+5.4,y-2),(x+5.4,y+2),(x+3,y),(x,y+1.6)],r,2,lisse=False,amb=3,cont=1)) for x,y,r in((40+2*S(f),18,'or'),(52+2*S(f),24,'laque'),(34+2*S(f,1),28,'or'),(176+2*S(f,2),30,'soie'),(166+2*S(f,2),24,'soie'))];return s
def wan(f,h=0):
    s=Toile(W,H);b=1.4*S(f);d=2.4*S(f,1);r='wani';v='soie'
    # queue de requin et corps
    s.meche((186,40+d),(192,24),(188,4+d),13,2,r,2.6);s.meche((184,46+d),(194,56),(192,72+d),10,2,r,2.2)
    corps(s,[(188,42+d),(170,46+d*.6),(146,54+b),(116,58+b),(86,52+b)],6,23,r,v,-1,n=150)
    s.forme([(116,40+b),(124,20+b),(138,8+b),(142,14+b),(141,30+b),(150,44+b)],r,8,amb=2.4);[s.ligne([(126+4*i,38+b),(133+2.4*i,16+4*i+b)],R[r][2]) for i in range(3)]
    for q,x,y in((0,104,72),(1,80,74)): s.forme([(x-8,y+b),(x+12,y-3+b),(x+30,y+14+d),(x+36,y+23+d),(x+16,y+18+d),(x-2,y+10+b)],r,7,amb=2.5+q*.3);[s.ligne([(x+2+4*i,y+4+b),(x+20+3*i,y+17-2*i+d)],R[r][2]) for i in range(3)]
    for i in range(5): s.ligne([(94-3.2*i,48+b),(90-3.2*i,56+b),(93-3.2*i,65+b)],R[r][0],2);s.ligne([(95-3.2*i,48+b),(91-3.2*i,56+b),(94-3.2*i,65+b)],R[r][5])
    croco(s,72,46+b,1.5,-1,.0 if h else .62+.12*S(f,1),h,r,v,0,f)
    for i in range(6): s.meche((84+9*i,36+b+1.6*abs(i-2)),(88+9*i,28+b+1.6*abs(i-2)),(95+9*i,27+b+1.6*abs(i-2)),6,1,r,3.4)
    # Hoori assis sur le dos, et le poignard passe au cou du monstre
    x,y=106,38+b;s.forme([(x-8,y-16),(x+3,y-17),(x+7,y-4),(x+4,y+4),(x-13,y+4),(x-14,y-2),(x-6,y-3)],'soie',5,amb=2.6);s.forme([(x-8,y-8),(x+5,y-8),(x+5.4,y-5.6),(x-8,y-5.6)],'laque',2,lisse=False,amb=2.8);s.ligne([(x-5,y-12),(x-14,y-6)],R['porc'][4],4);s.forme(capsule((x-3,y-22),(x-3,y-20),4.4,4),'porc',4,amb=3.1);s.forme([(x-7,y-23),(x-6,y-28),(x,y-29),(x+3,y-24),(x+1,y-21),(x-1,y-25)],'jais',3,amb=2.6);s.forme(capsule((x+1.6,y-21),(x+1.4,y-17),2.2,2.2),'jais',2,amb=2.8);s.px([x-5.6],[y-21.4],R['noir'][0]);[s.pose(np.hypot(xx-x-a,yy-y-c)<1.2,'jade' if i%2 else 'or',4.6,1) for i,(a,c) in enumerate(((-6.4,-16),(-4,-14.6),(-1.4,-14.4),(1,-15.6)))]
    s.meche((84,30+b),(94,54+b),(86,78+b),2,2,'laque',3.6,1,False);s.meche((86,72+b),(83,78+b),(79,85+b),4,1,'argent',4.4);s.forme([(83,71+b),(90,73+b),(89,76+b),(82,74+b)],'or',2,lisse=False,amb=3);return s
def wan_d(s,f): bulles(s,f)
# ---- LES HUIT TONNERRES DE YOMI
def ton_f(f):
    s=ciel('pourp',2.2,1.,100,(C,56),110,1.8);g=rr(8)
    for i in range(15): x=i*14+5*g.random();s.forme([(x-8,-3),(x+8,-3),(x+3,6+10*g.random()),(x,12+18*g.random()),(x-3,8)],'pierre',5,lisse=False,amb=1.4)
    for i in range(24): a,c,d=g.random(3);rond(s,W*a+2*S(f,i),34+54*c,17+9*d,6+4*d,'encre',7,cont=0,amb=1.6+d,force=2.4)
    k=f%4
    if k==1: eclair(s,[(48,30),(40,46),(50,52),(42,76),(48,80),(40,98)],'or','or')
    if k==2: eclair(s,[(146,28),(154,44),(145,50),(152,74),(146,78),(156,98)],'or','or')
    if k==3: eclair(s,[(96,60),(88,74),(97,78),(90,98)],'soie')
    sol(s,92,'pierre',2.);[crane(s,x,y,k_,q) for x,y,k_,q in((18,94,.7,1),(176,95,.75,-1))];return s
def demon(s,cx,cy,k,r,h,f,cornes=2,g=1.,ch='encre',oe='or',i0=0):
    """tete de tonnerre : cheveux de flamme, cornes, crocs"""
    F=lambda P:[(cx+a*k,cy+c*k) for a,c in P];M=lambda q,P:F([(q*a,c) for a,c in P]);e=fermes(h);G=(6+1.6*S(f,i0))*g
    for q in(-1,1):
        for i in range(8): u=math.radians(-96+22*i);s.meche(*F([(q*15*math.cos(u),15*math.sin(u)-2),(q*(22*math.cos(u)+1),21*math.sin(u)-5),(q*(28*math.cos(u)+2*S(f,i+i0)),27*math.sin(u)-13)]),8*k,1,ch,2.7+(q<0)*.5)
    for q in((-1,1) if cornes==2 else (0,)): x=q*9;s.meche(*F([(x,-13),(x+q*5+(q==0)*1.5,-20),(x+q*4,-31)]),6.4*k,1,'os',3.2)
    if G>.6: s.forme(F([(-9,9),(9,9),(8.4,14+G),(4,18+G),(-4,18+G),(-8.4,14+G)]),r,5*k,amb=1.9);s.forme(F([(-7.4,10),(7.4,10),(6.4,13+G),(3,15.4+G),(-3,15.4+G),(-6.4,13+G)]),'noir',4*k,amb=.8,force=1);s.forme(F([(-3.6,12+G*.4),(3.6,12+G*.4),(2.6,15.4+G),(-2.6,15.4+G)]),'babou',3*k,cont=0,amb=2.6);[s.meche(*M(q,[(5.2,14+G),(5.6,10+G),(5,7+G)]),2.8*k,.7,'os',4.6) for q in(-1,1)]
    s.forme(F([(-10,-15),(0,-17),(10,-15),(15.4,-6),(14.6,4),(11,11),(4,13.4),(-4,13.4),(-11,11),(-14.6,4),(-15.4,-6)]),r,10*k,amb=2.4,force=4.5)
    for q in(-1,1):
        s.forme(M(q,[(2.4,-3),(6,-6.6),(12.6,-6),(13,-.6),(8,2),(4,1)]),'noir',3,cont=0,amb=.8,force=1);x,y=cx+q*7.8*k,cy-2.2*k
        if e: s.ligne(M(q,[(3.6,-1.6),(8,-.4),(12.6,-2.6)]),R['or'][4])
        else: d=np.hypot((xx-x)*.86,yy-y);s.pose(d<3*k,oe,4.8+BB*.5,0);s.pose(d<1.1*k,'noir',1,0);s.px([x-1.3*k],[y-1.3*k],R['lin'][6])
        s.meche(*M(q,[(1.4,-3.4),(7,-10.6),(16,-9.6)]),5*k,1.4,ch if k>.6 else r,3.6 if k<=.6 else 3.3);s.ligne(M(q,[(5,3),(9,6.4),(9.4,10.6)]),R[r][1]);s.meche(*M(q,[(5.4,11),(6.2,16),(5,20)]),3.2*k,.7,'os',4.9)
    s.forme(F([(-2.4,-3),(2.4,-3),(4,4),(5.4,7),(0,9),(-5.4,7),(-4,4)]),r,3*k,cont=0,amb=3.1,force=3.4);s.ligne(F([(-10,11),(-5,10),(0,11),(5,10),(10,11)]),R['noir'][0]);[s.meche(*F([(a,11),(a,12.6),(a,14)]),1.9*k,1,'os',4.6,0) for a in(-2.8,-.9,.9,2.8)]
def tambour(s,x,y,k,a=0):
    s.forme([(x-9*k,y-5*k),(x+9*k,y-5*k),(x+9*k,y+5*k),(x-9*k,y+5*k)],'laque',5*k,lisse=False,amb=2.4) if 0 else None;rond(s,x,y,8*k,8*k,'laque',5*k,amb=2.4);rond(s,x,y,6.2*k,6.2*k,'os',9,amb=3);[s.pose(np.hypot(xx-x-3*k*math.cos(u),yy-y-3*k*math.sin(u))<1.5*k,'laque',3,0) for u in(.4,2.5,4.6)];[s.px([x+7*k*math.cos(u)],[y+7*k*math.sin(u)],R['or'][5]) for u in np.linspace(0,6.28,11)[:-1]]
def ton(f,h=0):
    s=Toile(W,H);n=0
    L=((20,30,.56,'jade','laque',1),(52,18,.54,'indigo','soie',2),(140,18,.54,'prune','braise',2),(172,30,.56,'tigre','encre',1),(26,68,.68,'terre','laque',2),(168,68,.68,'orage','soie',2),(60,62,.62,'os','encre',1))
    for i in range(11): u=math.radians(190+16*i);tambour(s,C+58*math.cos(u),54+46*math.sin(u)+S(f,i)*.5,.72)
    for i,(x,y,k,r,ch,co) in enumerate(L): demon(s,x,y+1.2*S(f,i),k,r,h,f,co,0 if h else 1,ch,'or',i)
    b=1.2*S(f,3);cx=C+4;s.forme([(cx-40,104),(cx-36,82+b),(cx-20,74+b),(cx+20,74+b),(cx+36,82+b),(cx+40,104)],'laque',14,amb=1.9,force=4.4)
    for q in(-1,1): s.forme(capsule((cx+q*27,86+b),(cx+q*33,98+b),9,8),'laque',9,cont=0,amb=2.5);s.ligne([(cx+q*20,92+b),(cx+q*15,99),(cx+q*3,101)],R['laque'][1],2)
    s.forme([(cx-40,104),(cx-38,92+b),(cx-28,79+b),(cx-20,79+b),(cx-6,104)],'tigre',5,amb=2.6);[s.meche((cx-36+6*i,86+b+3*(i%2)),(cx-32+6*i,92+b),(cx-31+6*i,99+b),2.6,.6,'jais',2.4) for i in range(4)] # peau de tigre
    for i in range(9): u=math.pi*(i+.5)/9;rond(s,cx-25*math.cos(u),78+17*math.sin(u)+b,3.6,3.6,'jade' if i%2 else 'or',3,amb=3)
    demon(s,cx,46+b,1.42,'laque',h,f,2,0 if h else 1,'encre','or',3);return s
def ton_d(s,f): halo(s,C,60,100,50,(150,110,255),.35 if f%4 in(1,2) else .0);braises(s,20,f,'pourp',33)
# ---- LA CHAMBRE DES SERPENTS
def cha_f(f):
    s=ciel('bois',4.4,2.4,80);s.pose(yy<84,'bois',2.4+.9*((xx%16)<.9)*-1+.8*(bruit(6,3,.8,SH)>1.2)+BB*.5,0);[s.forme([(x-5,-2),(x+5,-2),(x+5,88),(x-5,88)],'bois',5,lisse=False,amb=2.6) for x in(10,182)];s.forme([(-2,-2),(194,-2),(194,9),(-2,9)],'bois',5,lisse=False,amb=2.7)
    # la porte ouverte sur la lune
    s.forme([(66,14),(126,14),(126,84),(66,84)],'noir',4,lisse=False,amb=1);z=s.masque([(70,18),(122,18),(122,84),(70,84)],False);s.pose(z,'indigo',2.6+BB*.7+yy*.012,0);s.pose(z&(np.hypot(xx-112,yy-28)<6),'os',5.6,0)
    s.meche((66,16),(C,25),(126,16),5,5,'os',3.4,1,False);[s.ligne([(68+7*i,16+7*math.sin(math.pi*i/8)),(70+7*i,21+7*math.sin(math.pi*i/8))],R['os'][1]) for i in range(9)];sol(s,84,'platre',3.);[s.ligne([(x,84),(x*1.4-C*.4,102)],R['platre'][1]) for x in(20,58,96,134,172)];return s
def chm(f,h=0):
    s=Toile(W,H);b=1.2*S(f);c=1.2*S(f,2);g=0 if h else .75
    corps(s,[(180,6),(168,22),(182,40),(166,56),(150,52+c)],4,6.6,'laque','tigre',1,n=150);tete_serp(s,146,47+c,.86,-1,g,h,'laque','tigre',4,f=f)
    corps(s,[(14,4),(28,20),(12,36),(28,50),(44,46+b)],4,6.6,'verre','peste',-1,n=150);tete_serp(s,50,40+b,.86,1,g,h,'verre','peste',4,f=f)
    corps(s,[(30,-4),(48,8),(40,20),(56,20+c)],3,4.4,'prune','fleur',-1,n=120);tete_serp(s,60,17+c,.56,1,g,h,'prune','fleur',8,f=f);corps(s,[(162,-4),(142,6),(150,18),(134,20+b)],3,4.4,'tigre','os',1,n=120);tete_serp(s,130,17+b,.56,-1,g,h,'tigre','os',8,f=f)
    corps(s,[(196,86),(170,78),(148,92),(120,82),(108,92)],7,9,'indigo','soie',-1,n=200);corps(s,[(-4,88),(24,78),(48,92),(74,82),(88,92)],7,9,'tanuki','os',1,n=200)
    corps(s,[(136,100),(122,90),(C,95),(64,98),(58,86),(82,76),(118,76),(122,66),(C,60+b)],6,12.4,'encre','laque',1,n=260)
    face_serp(s,C,46+b,1.34,h,0 if h else .7+.14*S(f,1),'encre','laque','or',f,.3);[s.meche((C-4+4*i,30+b),(C-6+6*i,20+b),(C-8+8*i,13+b),3.4,.9,'laque',3.4) for i in range(3)];return s
def chm_d(s,f):
    # l'echarpe de Suseri : on l'agite trois fois
    s.forme(capsule((-6,104),(18,90),7,5),'soie',6,amb=2.8);s.forme(capsule((18,90),(28,82),4.4,3.6),'porc',4,amb=2.9);[s.forme(capsule((27+1.6*i,82-1.6*i),(32+1.4*i,79-1.8*i),1.7,1.5),'porc',2,amb=3.1) for i in range(3)]
    d=5*S(f);Q=spl([(30,80),(46,66+d),(64,76-d),(82,64+d),(104,74-d),(126,66+d)],110);m=np.zeros(SH,bool)
    for i,(x,y) in enumerate(Q): m|=(np.abs(xx-x)<1)&(yy>y-4.6+i*.01)&(yy<y+4.6-i*.01)
    s.pose(m,'fleur',4.3+1.2*np.sin(xx*.2+f*math.pi/4)+BB*.4,1);[s.texte(x-1.5,y-1.5,'.a.\naoa\n.a.',{'a':R['lin'][6],'o':R['or'][4]}) for x,y in Q[8::15]];[s.ligne([(Q[-1][0],Q[-1][1]+a),(Q[-1][0]+4,Q[-1][1]+a+S(f,a))],R['fleur'][4]) for a in(-3,-1,1,3)]
# ---- NINGYO : prise dans le filet, au canal de Horie
def nin_f(f):
    s=ciel('aube',5.4,2.2,40);disque(s,150,26,12,'laque',4.6);halo(s,150,26,60,40,(255,150,90),.5);nuage_or(s,46,12,60);nuage_or(s,176,40,40);crete(s,46,9,'pourp',3,4,8);vagues(s,44,f,'mer',2.8,9);pin(s,176,60,40,.8,-1,-.2,6);s.forme([(140,58),(196,52),(196,72),(150,72)],'pierre',8,amb=2.);return s
def nin(f,h=0):
    s=Toile(W,H);b=1.3*S(f);d=2.6*S(f,1);r='or';cy=48+b
    # queue
    for a,c in((-26,-12),(-30,4),(-22,18)): s.meche((170,58+d),(184,58+a*.6+d),(196+0*c,58+a+d*1.4),13,3,'fleur',3);
    for i in range(7): s.ligne([(172,58+d),(192,34+7*i+d)],R['laque'][3])
    corps(s,[(174,58+d),(156,72+d*.4),(130,78),(104,70+b*.5),(80,64+b)],5,20,r,'fleur',-1,n=200,crete_='laque')
    s.forme([(104,54+b),(116,36+b),(134,30+b),(146,36+b),(140,52+b),(132,60+b)],'laque',7,amb=2.5);[s.ligne([(110+6*i,54+b),(120+6*i,36+b)],R['laque'][5]) for i in range(4)]
    for q,(x,y) in((-1,(62,80)),(1,(96,82))): s.forme([(x-6,y-6+b),(x+7,y-8+b),(x+20,y+6+d),(x+12,y+16+d),(x-2,y+13+d),(x-10,y+4+b)],'laque',7,amb=2.6);[s.ligne([(x+i*2,y-2+b),(x-4+7*i,y+13+d)],R['laque'][5]) for i in range(3)]
    # cou et cheveux longs
    for i in range(9): s.meche((74+2*i,26+b),(94+3*i,36+3*i+b),(98+5*i,62+3*i+d*.5),8,1.4,'jais',2.3+(i%3)*.5)
    s.forme([(58,58+b),(84,56+b),(88,78+b),(56,78+b)],r,9,amb=2.5);ecailles(s,s.masque([(58,66+b),(86,64+b),(88,78+b),(56,78+b)]),r,xx,yy,2.8,1)
    s.forme([(62,54+b),(80,54+b),(82,68+b),(70,72+b),(60,68+b)],'porc',7,amb=2.3)
    minois(s,70,40+b,1.06,'claire','jade',lev='rouge',so='jais',ferme=h,dur=0,masc=0,cou=0)
    for q in(-1,1): s.meche((70+q*4,20+b),(70+q*21,24+b),(70+q*19,56+b),9,3,'jais',2.7+(q<0)*.4);s.meche((70+q*16,40+b),(70+q*25,36+b),(70+q*30,30+b),6,1,'laque',3.4);[s.ligne([(70+q*17,41+b-i),(70+q*27,33+b+3*i)],R['laque'][5]) for i in range(2)]
    s.forme([(50,30+b),(53,18+b),(62,11+b),(78,11+b),(87,18+b),(90,30+b),(80,22+b),(70,20.6+b),(60,22+b)],'jais',7,amb=2.6);[s.ligne([(70+q*2,12+b),(70+q*(8+3*i),18+1.6*i+b)],R['jais'][5]) for q in(-1,1) for i in range(3)]
    for i in range(5): s.meche((62+4*i,13+b),(61+4.6*i,5+b),(60+5*i,-1+b+abs(i-2)*2),4,1,'fleur' if i%2 else 'laque',3.4) # branche de corail
    [s.pose(np.hypot(xx-60-4*i,yy-16-b)<1.5,'lin',5.4,1) for i in range(6)];return s
def nin_d(s,f):
    vagues(s,86,f,'mer',3,11);d=1.2*S(f)
    # le filet : mailles tendues, flotteurs
    A=[(4+20*i,30+30*math.sin(math.pi*min(1,i/9.4))+d) for i in range(10)]
    for t in range(-7,20): 
        for q in(-1,1):
            P=[(x,y) for x,y in((t*12+q*u*1.1+(60 if q<0 else 0),40+u) for u in range(0,60,3)) if y>62+16*math.sin(x*.032+.4)+d]
            if len(P)>1: s.ligne(P,R['os'][5 if q>0 else 4])
    Q=spl([(x,62+16*math.sin(x*.032+.4)+d) for x in range(-4,200,12)],160);[s.ligne([Q[i],Q[i+1]],R['os'][5],3) for i in range(159)];[s.forme(capsule((x-2.4,y),(x+2.4,y),2.4,2.4),'cuir',2.4,amb=3) for x,y in Q[8::18]]
A4={'wani':(wan_f,wan,wan_d),'eight-thunders':(ton_f,ton,ton_d),'room-of-snakes':(cha_f,chm,chm_d),'ningyo':(nin_f,nin,nin_d)}
if __name__=='__main__': monter({k:A4[k] for k in sys.argv[2:] or A4},sys.argv[1],3)
