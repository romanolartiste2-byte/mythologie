"""Les dieux de la grotte : Omoikane, Uzume, Tajikarao. Meme nuit sans soleil ; la lumiere de la grotte grandit d'une image a l'autre."""
from kami2 import *
R.update({
'neige':hx('141020 4c4864 7c7894 aca8bc d4d0d8 f0ecec ffffff'),
'vieux':hx('180c0c 5c3a2c 8e6248 bc8c68 dcb490 f0d4b4 fff0dc'),
'bronzee':hx('140606 4a1c12 7c3820 ac5c34 d08650 ecb078 ffdca4'),
'feuille':hx('040e08 0c2c18 18482a 2c6c3c 4c9850 88c868 d8f0a0'),
'roc':hx('06050c 14121e 24202e 383240 504858 706878 9c94a0'),
})
def feu(s,x,y,k=1,g=0):
    """feu de camp, halo trame"""
    d=np.hypot(X-x,(Y-y+6*k)*1.1);q=(d<34*k)&(B>d/(34*k)*1.05-.55);s.c[q]=np.clip(s.c[q].astype(float)*1.15+np.array([44,16,2]),0,255)
    for a,b in((-9,4),(9,4),(-6,6),(6,6)): s.meche((x-a*k,y+b*k*.6),(x,y+1),(x+a*k,y-1),3.4*k,2.4*k,'bois',3.4)
    for a,b,c,w,t in(((-4,2),(-10,-8),(-3,-19),7,2.6),((4,2),(10,-7),(5,-16),6.4,2.6),((0,2),(-4,-12),(2,-26-g),8,3),((0,2),(3,-7),(-1,-15),5,4.6)): s.meche((x+a[0]*k,y+a[1]*k),(x+b[0]*k,y+b[1]*k),(x+c[0]*k,y+c[1]*k),w*k,1,'braise',t,2)
    rg=np.random.default_rng(int(x));
    for _ in range(int(9*k)): u,v=rg.integers(-14,15),rg.integers(24,58);s.px([int(x+u*k)],[int(y-v*k)],R['braise'][4+int(rg.integers(2))])
def nuit(gx,gy,lum,graine=3):
    """nuit sans soleil : etoiles faibles, colline, grotte fermee dont la fente brille ; lum = 0..1"""
    s=Toile(N,N);rg=np.random.default_rng(graine);d=np.hypot(X-gx,Y-gy)
    ciel(s,'03040e 070a1c 0e122c 181a40 2a2454 503060 8c4a50 d08840',1.4+.9*(Y/160)+(1.6+3.2*lum)*np.exp(-(d/(24+46*lum))**2)+.7*np.sin(Y/9.+X/40.)*.4)
    for _ in range(60): x,y=rg.integers(0,N),rg.integers(0,90);s.c[y,x]=[(120,124,170),(200,204,236),(70,74,120)][rg.integers(3)]
    return s
def grotte(s,x,y,w,h,lum):
    """rocher avec une fente de lumiere"""
    s.forme([(x-w,y+h*.6),(x-w*.86,y-h*.1),(x-w*.5,y-h*.62),(x-w*.1,y-h),(x+w*.4,y-h*.8),(x+w*.8,y-h*.24),(x+w,y+h*.6)],'roc',16,lisse=False,amb=1.7,force=3.4,grain=.35)
    for a in((-.5,-.2,-.62,.5),(.44,-.5,.62,.4),(-.24,-.7,-.34,.1),(.2,-.6,.3,.1)): s.ligne([(x+w*a[0],y+h*a[1]),(x+w*a[2],y+h*a[3])],R['roc'][1])
    m=s.masque([(x-w*.22,y+h*.56),(x-w*.24,y-h*.2),(x,y-h*.52),(x+w*.24,y-h*.2),(x+w*.22,y+h*.56)]);s.pose(m,'roc',s.vol(m,6,amb=2.3,force=2.6),1)
    l=.6+3.4*lum;f=s.masque([(x+w*.18-l,y+h*.55),(x+w*.2-l*.8,y-h*.1),(x+w*.12,y-h*.4),(x+w*.22+l*.7,y-h*.14),(x+w*.2+l,y+h*.55)],False)
    hal=nd.gaussian_filter(f.astype(float),2+5*lum)*(3+4*lum);q=(hal+B*.5>.5)&~f&(Y<y+h*.7);s.c[q]=np.clip(s.c[q]*.6+np.array([96,56,14]),0,255).astype(np.uint8);s.pose(f,'braise',5.6,0)
def tetes(s,L,c='roc'):
    """dieux qui regardent : ombres bordees par la lueur du feu"""
    for x,y,k,co in L:
        s.forme([(x-11*k,y+26*k),(x-10*k,y+12*k),(x-4*k,y+7*k),(x+4*k,y+7*k),(x+10*k,y+12*k),(x+11*k,y+26*k)],c,5*k,amb=1.0,force=2.4)
        s.forme([(x-5*k,y+2*k),(x-4.6*k,y-4*k),(x,y-6.4*k),(x+4.6*k,y-4*k),(x+5*k,y+2*k),(x+2.6*k,y+7*k),(x-2.6*k,y+7*k)],c,4*k,amb=1.2,force=2.6)
        if co: 
            for q in(-1,1): disque(s,x+q*6*k,y,2.4*k,c,1.6)
        else: disque(s,x,y-8*k,2.6*k,c,1.6)
        s.ligne([(x-2*k,y+3*k),(x,y+4.4*k),(x+2*k,y+3*k)],R['braise'][3])
def coq(s,x,y,k=1,sx=1):
    """coq qui chante, tourne vers sx"""
    p=lambda a,b:(x+sx*a*k,y+b*k);q=lambda L:[p(*a) for a in L]
    for a,b,c,w,r,t in(((-6,0),(-17,-8),(-17,6),4.4,'feuille',2.2),((-6,-2),(-18,-16),(-21,-2),4.4,'feuille',2.8),((-5,-3),(-14,-20),(-20,-11),4,'orage',3.4),((-5,-3),(-9,-19),(-15,-18),3.4,'feuille',3.6)): s.meche(p(*a),p(*b),p(*c),w*k,1,r,t)
    for a in(-1,3): s.ligne([p(a,7),p(a,13)],R['or'][4]);s.ligne([p(a-2,13),p(a+3,13)],R['or'][4])
    s.forme(q([(-8,-3),(-3,-4),(2,-8),(3,-15),(6,-18),(9,-16),(10,-9),(9,0),(4,7),(-3,7),(-8,3)]),'braise',6*k,amb=1.6,force=2.8)
    for i in range(4): s.meche(p(5+i*.8,-15+i*2),p(4+i,-8+i),p(2+i*2,-2+i*.6),2.4*k,1,'or',3.4-.3*i,0)
    s.forme(q([(-6,-2),(2,-3),(3,2),(-3,5),(-8,2)]),'laque',4*k,amb=2)
    s.forme(q([(8,-16.4),(13.6,-19),(9.4,-13.8)]),'or',2,lisse=False,amb=3);s.forme(q([(9,-13.4),(13,-14.6),(9,-12)]),'or',2,lisse=False,amb=2.4)
    s.forme(q([(2,-17),(1.6,-22),(4,-20),(5,-24),(7,-20.4),(9.4,-22.4),(9,-17)]),'laque',2.4,lisse=False,amb=3);s.forme(q([(8.4,-12.6),(10.4,-10),(8.8,-7.6),(7.6,-10)]),'laque',2,amb=3)
    u=p(7,-16);s.px([int(u[0])],[int(u[1])],(10,4,4))
def paume(s,x,y,sx=1,r='porc'):
    """main ouverte vers le haut, doigts vers l'exterieur (sx=-1 : gauche)"""
    f=lambda a,b:(x+sx*a,y+b)
    s.forme([f(*q) for q in((-9,0),(0,-1.4),(3,3),(-1,8),(-9,7.4))],r,4,amb=2.6)
    for k,(a,b) in enumerate(((14,-3.4),(12.6,-7.4),(9,-9.6))): s.forme(capsule(f(2.8-k*2.2,2.6-k*.8),f(a,b),2,1.3),r,2.2,amb=2.9)
    s.forme(capsule(f(-5,1),f(-4,-7),2.1,1.4),r,2.2,amb=3)
# ---------------------------------------------------------------- Omoikane
def omoi_fond():
    s=nuit(146,84,.15);grotte(s,143,92,32,44,.16);s.pose(Y>116+2*np.sin(X/9.),'roc',1.5+B*.9,0);tetes(s,[(132,116,.8,1),(154,118,.85,0)]);feu(s,150,148,.8);feu(s,14,146,.8);return s
def omoi(cl=0,g=0):
    s=Toile(N,N);cx=84;r='prune';O=R['or'];W=R['neige']
    # cheveux blancs sur les epaules
    for sx in(-1,1):
        for k in range(4): s.meche((cx+sx*(10+k),30),(cx+sx*(17+k*1.4),48),(cx+sx*(17+k*3),76+k*3),5,2,'neige',2.7-.25*k-.5*(sx>0))
    s.forme([(cx-17,60),(cx+17,60),(cx+33,68),(cx+38,98),(cx+36,170),(cx-36,170),(cx-38,98),(cx-33,68)],r,14,amb=2.0,force=4.2)
    cou(s,cx,1,'vieux',6);cols(s,cx,1,['nacre','or','nacre',r],3,6,7.6,.98)
    s.forme([(cx-30,120),(cx+30,120),(cx+31,129),(cx-31,129)],'or',4,lisse=False,amb=2)
    for x in range(-28,30,7): s.texte(cx+x,122,'..p..\n.p.p.\np...p\n.p.p.\n..p..',{'p':R['prune'][2]})
    q=[]
    # manche droite de l'image, main dans la barbe
    for i,c in enumerate(('or','nacre')): d=(2-i)*2.6;s.forme([(cx+17-d,104),(cx+30,112),(cx+52,130),(cx+44,158+d),(cx+26,158+d),(cx+15-d,130)],c,3,amb=2.1)
    q.append((s.forme([(cx+18,62),(cx+33,66),(cx+46,82),(cx+55,108),(cx+54,136),(cx+42,152),(cx+27,150),(cx+20,128),(cx+17,106),(cx+27,98)],r,12,amb=1.9,force=4.4),1))
    # manche gauche de l'image, bras tendu
    for i,c in enumerate(('or','nacre')): d=(2-i)*2.6;s.forme([(26-d,96),(36,92),(54,124),(52,152+d),(38-d*.5,154+d),(27-d,128)],c,3,amb=2.8)
    q.append((s.forme([(cx-18,62),(cx-32,66),(cx-45,79),(36,91),(28,99),(28,126),(38,152),(52,150),(60,130),(cx-24,102)],r,12,amb=2.5,force=4.4),-1))
    plis(s,[((cx-34,75),(cx-43,98),(cx-38,142),2.1),((cx-27,82),(cx-30,104),(cx-28,126),2),((36,97),(35,116),(42,144),2.2)],r);plis(s,[((cx+34,74),(cx+44,98),(cx+44,140),1.5),((cx+28,82),(cx+33,108),(cx+36,142),1.5)],r)
    # broderies : spirales de pensee
    for m,sx in q:
        av,al=s.c.copy(),s.a.copy()
        for x,y,k in((37,88,1),(46,112,1.2),(33,126,1),(45,136,1.1),(27,74,.8)):
            x=cx+sx*x
            for i in range(26): u=i*.42;l=(.6+i*.17)*k;s.px([int(round(x+l*math.cos(u)))],[int(round(y+l*math.sin(u)))],O[4 if sx<0 else 3])
        s.c[~m]=av[~m];s.a[~m]=al[~m]
    paume(s,24,93,-1,'vieux')
    # tete : front haut, meches blanches
    for sx in(-1,1): s.forme(capsule((cx+sx*13,37),(cx+sx*13.2,43),2,2.6),'vieux',2.6,amb=2.4-.4*(sx>0))
    ovale(s,cx,0,'vieux',12.8);yeux(s,cx,27,"""
........................
........................
.......n........n.......
.....nnnnn....nnnnn.....
........................
.wwww..............wwww.
wwwwwww..........wwwwwww
.uuwwwww........wwwwwuu.
.....uuu........uuu.....
.n....................n.
n.kkkkkk........kkkkkk.n
...kwIiqk......kqiIwk...
n...qqqq........qqqq...n
.n..n..............n..n.
....nnnn...d....nnnn....
...........d............
...........d............
.........nddddn.........""" if not cl else """
........................
........................
.......n........n.......
.....nnnnn....nnnnn.....
........................
.wwww..............wwww.
wwwwwww..........wwwwwww
.uuwwwww........wwwwwuu.
.....uuu........uuu.....
.n....................n.
n......................n
..kk....kk....kk....kk..
n...kkkk........kkkk...n
.n..n..............n..n.
....nnnn...d....nnnn....
...........d............
...........d............
.........nddddn.........""",((88,40,120),(220,150,255)),'vieux',{'w':W[6],'u':W[3]})
    s.forme([(cx-13.4,36),(cx-14.8,26),(cx-10,17),(cx,13.6),(cx+10,17),(cx+14.8,26),(cx+13.4,36),(cx+12,29),(cx+7,23.6),(cx,22),(cx-7,23.6),(cx-12,29)],'neige',8,amb=2.2,force=3.4)
    for sx in(-1,1):
        for k in range(4): s.meche((cx+sx*(1+k*.6),14.6+k*1.6),(cx+sx*(10-k),17+k*1.6),(cx+sx*(13.4-k*1.2),30-k*2),2.6,1.4,'neige',3.6-.3*k-.5*(sx>0),0)
        s.meche((cx+sx*13,28),(cx+sx*16,42),(cx+sx*13.6,60),4.6,1.6,'neige',3-.5*(sx>0))
    # petit chignon et epingle d'or
    s.forme([(cx-5,14),(cx-6,7),(cx,2.6),(cx+6,7),(cx+5,14)],'neige',5,amb=2.4);s.forme([(cx-6,12),(cx+6,12),(cx+6,16),(cx-6,16)],'or',2.4,lisse=False,amb=2.7);disque(s,cx,14,2,'jade',3.4)
    s.forme([(cx-16,8),(cx+15,7),(cx+15,9.2),(cx-16,10.2)],'or',1.8,lisse=False,amb=2.8)
    for x in(cx-17,cx+17): disque(s,x,8.6,2.3,'jade',3.2)
    collier(s,cx,60,[(18,6),(16.8,12),(14,18)],1)
    # barbe jusqu'a la poitrine
    s.forme([(cx-10,46),(cx-6,49),(cx,48),(cx+6,49),(cx+10,46),(cx+12,56),(cx+13,74),(cx+9,94),(cx+2,112),(cx-3,108),(cx-10,92),(cx-13,72),(cx-12,56)],'neige',9,amb=2.3,force=3.6)
    for i,(x,x1,x2,h) in enumerate(((-9,-13,-11,84),(-5,-8,-6,98),(0,-1,0,110),(5,8,5,100),(9,13,10,86),(-2,-4,-3,104),(3,4,3,106))): s.meche((cx+x,52),(cx+x1,70),(cx+x2,h),3.4,1,'neige',3.5-.12*i-.4*(x>0),0)
    s.ligne([(cx-3,50),(cx,51),(cx+4,49)],R['laque'][2])
    for sx in(-1,1): s.meche((cx+sx*.6,46.4),(cx+sx*8,46.6),(cx+sx*15,58),3.6,1,'neige',4-.5*(sx>0))
    # main qui lisse la barbe
    s.forme(capsule((cx+18,113),(cx+11,106),4.8,4.4),'vieux',5,amb=2.3)
    for k in range(4): s.forme(capsule((cx+11+k*.4,98+k*3.4),(cx+2+k*.9,96+k*3.6),1.9,1.5),'vieux',2.4,amb=2.8)
    s.forme(capsule((cx+12,97),(cx+7,91),1.9,1.4),'vieux',2.3,amb=2.8)
    # le plan : objets relies par un fil d'or
    P=[(24,88),(20,60),(36,40),(26,20)]
    for t in np.linspace(0,1,46):
        a=(1-t)**3;b=3*t*(1-t)**2;c=3*t*t*(1-t);d=t**3;s.px([int(24*a+2*b+52*c+30*d)],[int(88*a+66*b+40*c+8*d)],O[5 if int(t*46)%3 else 3])
    d=np.hypot(X+.5-20,Y+.5-68);q=(d<17)&(d>12)&(B>.05);s.c[q]=(150,110,40);s.a|=q
    s.pose(d<11.6,'bronze',3.6-(X+Y-88)/12,1);s.pose(d<8.6,'riz',4.4-(X+Y-88)/8+B*.6,1);s.pose((d<8)&(np.abs(X+Y-85)<1.6),'riz',6,0)
    for i in range(8): u=i*math.pi/4;s.px([int(20+10*math.cos(u))],[int(68+10*math.sin(u))],R['jade'][5])
    for i,(x,y) in enumerate(((42,53),(49,47),(37,46))): magatama(s,x,y,1 if i%2 else -1,('jade','glace','laque')[i],.95)
    coq(s,27,27,.92,1)
    return s
# ---------------------------------------------------------------- Uzume
def uzu_fond():
    s=nuit(26,74,.5,5);grotte(s,24,88,38,46,.5);s.pose(Y>112+2*np.sin(X/8.),'roc',1.6+B*.9,0)
    # sakaki, arbre sacre avec ses papiers blancs
    s.meche((146,132),(144,100),(148,60),6,3,'bois',2.6)
    for x,y,w in((146,60,18),(136,76,14),(156,78,14),(147,90,16),(140,48,12),(155,50,12)): s.forme([(x-w,y+3),(x-w*.6,y-6),(x,y-10),(x+w*.6,y-6),(x+w,y+3),(x,y+8)],'feuille',7,amb=1.2,force=2.6,grain=.7)
    tetes(s,[(10,120,1,1),(34,128,1.05,0),(152,124,1,1),(130,132,.9,0)]);feu(s,12,152,.9);feu(s,150,154,1.05,1);return s
def uzu(cl=0,g=0):
    s=Toile(N,N);cx=80;O=R['or'];F='feuille';r='nacre'
    # cheveux en mouvement, vers la gauche
    for i,(a,b,c,w) in enumerate((((74,24),(44,24),(26,52),10),((72,32),(46,44),(34,76),10),((72,40),(54,60),(50,96),10),((86,30),(104,50),(98,84),9),((86,40),(100,66),(110,92),8),((70,26),(40,14),(18,30),8))): s.meche(a,b,c,w,1.4,'jais',2.7-.15*i)
    # jupe rouge qui tourne
    s.forme([(cx-20,112),(cx+18,110),(cx+34,124),(cx+48,146),(cx+58,170),(cx-54,170),(cx-46,148),(cx-32,126)],'laque',14,amb=1.9,force=4)
    for i,(a,c) in enumerate(((-15,-44),(-10,-28),(-4,-12),(3,4),(9,20),(14,36))): s.meche((cx+a,113),(cx+(a+c)/2-6,136),(cx+c,168),2.6,2,'laque',1.3,0);s.meche((cx+a+3,113),(cx+(a+c)/2-1,136),(cx+c+7,168),1.8,1.4,'laque',4.2-.3*(i>2),0)
    # torse blanc, legerement tourne
    s.forme([(cx-17,60),(cx+17,58),(cx+27,65),(cx+24,86),(cx+19,112),(cx-20,114),(cx-26,88),(cx-29,68)],r,12,amb=2.3,force=4)
    cou(s,cx,0);cols(s,cx,0,['laque',F,'laque',r],2.6,6.4,6.6,.86)
    s.forme([(cx-21,108),(cx+20,106),(cx+21,116),(cx-22,118)],F,4,lisse=False,amb=2.4)
    for x in range(-18,20,7): s.texte(cx+x,109+(x<0),'.o.\nooo\n.o.',{'o':O[5]})
    s.meche((cx-8,116),(cx-22,130),(cx-20,152),5,3,F,3);s.meche((cx-5,117),(cx-6,136),(cx-14,158),5,3,F,2.6)
    # bras droit de l'image leve : manche remontee, avant-bras nu
    s.forme([(cx+17,60),(cx+30,57),(cx+45,56),(cx+53,62),(cx+52,72),(cx+44,78),(cx+38,90),(cx+30,84),(cx+24,76)],r,9,amb=2.1,force=4.2);plis(s,[((cx+26,64),(cx+36,66),(cx+42,74),1.8),((cx+24,70),(cx+30,76),(cx+36,84),1.8)],r)
    s.forme([(cx+45,57),(cx+53,62),(cx+52,72),(cx+45,77),(cx+48,67)],'laque',2.4,amb=2.4)
    s.forme(capsule((cx+48,64),(cx+50,34),5,3.4),'porc',5,amb=2.2,force=3.6)
    # bras gauche de l'image tendu
    s.forme([(cx-19,61),(cx-32,64),(cx-44,72),(cx-51,82),(cx-47,91),(cx-39,95),(cx-36,106),(cx-28,98),(cx-24,82)],r,9,amb=2.6,force=4.2);plis(s,[((cx-30,70),(cx-38,76),(cx-42,86),2.2),((cx-26,76),(cx-31,86),(cx-33,98),2.1)],r)
    s.forme([(cx-44,72),(cx-52,81),(cx-48,92),(cx-41,95),(cx-44,86)],'laque',2.4,amb=2.8)
    s.forme(capsule((cx-46,83),(cx-61,66),5,3.3),'porc',5,amb=2.7,force=3.4)
    # liane qui retient les manches, croisee sur le torse
    for a,b,c in(((cx-25,67),(cx-14,92),(cx+19,104)),((cx+24,65),(cx+13,90),(cx-19,105))):
        P=[((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0],(1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]) for t in np.linspace(0,1,12)];tube(s,P,2.2,2,F,2.2)
        for k in range(1,11,2):
            (x,y),q=P[k],1 if k%4==1 else -1;s.meche((x,y),(x+q*2.4,y-2.6),(x+q*5.4,y-1.6*q-1),3,1,F,3.8);s.meche((x,y),(x-q*1.4,y+2),(x-q*1,y+5),2.6,1,F,3.2)
        disque(s,*P[4],1.4,'laque',3.6)
    # main gauche ouverte, paume dehors
    x,y=cx-63,63;s.forme([(x-4,y+4),(x-4.4,y-3),(x+1,y-5.6),(x+5,y-1),(x+4.6,y+4)],'porc',4,amb=2.8)
    for a,b in(((-3.4,-3),(-9,-9)),((-1.4,-4.6),(-4.6,-13)),((1,-5),(.6,-14)),((3,-3.4),(5.4,-11.4)),((-3.6,2),(-10.4,-.6))): s.forme(capsule((x+a[0],y+a[1]),(x+b[0],y+b[1]),1.8,1.2),'porc',2.2,amb=3)
    # bouquet de feuilles de bambou nain
    x,y=cx+51,30
    for i,(dx,dy) in enumerate(((-26,-14),(-19,-24),(-7,-31),(6,-32),(18,-25),(26,-13),(28,2),(-24,0),(-12,-18),(12,-18),(0,-22))): s.meche((x,y),(x+dx*.5-dy*.12,y+dy*.6-3),(x+dx,y+dy+4),5.4,1,F,(3.6,3,3.9,3.3,2.7,2.5,2.2,3,3.7,2.9,4.1)[i]);s.ligne([(x+dx*.15,y+dy*.2-1),(x+dx*.6,y+dy*.7-1)],R[F][5])
    s.meche((x,y+4),(x-1,y+10),(x-3,y+16),3.6,2.6,F,2.2)
    s.forme(capsule((x-.6,y+3),(x-1,y),4.4,4.2),'porc',5,amb=2.5)
    for k in range(4): s.forme(capsule((x-5,y-4+k*3.1),(x+3,y-4.4+k*3.1),1.8,1.6),'porc',2.3,amb=2.9)
    # rubans d'or et grelots
    s.meche((x-2,y+10),(x+16,y+22),(x+8,y+44),3,1.4,'laque',3);s.meche((x-3,y+11),(x+6,y+26),(x+17,y+38),2.6,1.2,'or',3)
    for a,b in((x+8,y+45),(x+18,y+39)): disque(s,a,b,2.4,'or',3)
    for i,(x,h) in enumerate(((13.4,3),(11.4,8.6),(8,13),(4,15.6))):
        for sx in(-1,1): disque(s,cx+sx*x,58+h,1.8,'jade',3.2-.4*(sx>0))
    magatama(s,cx-.6,76,1,'jade',1.15)
    # tete : grand rire
    ovale(s,cx,0);yeux(s,cx,30,"""
......................
...BBBB........BBBB...
..bBBBBBb....bBBBBBb..
......................
......................
......................
...kkkk........kkkk...
.kkkkkkk......kkkkkkk.
kk.kIiwk......kIiwk.kk
...wIIik......wIIik...
....qqq........qqq....
......................
.gg.................gg
gggg......dd......gggg
ggg......nddn......ggg
......................
......kkkkkkkkkk......
......kwwwwwwwwk......
.......krrrrrrk.......
........kRRRRk........
.........kkkk.........
......................""" if not cl else """
......................
...BBBB........BBBB...
..bBBBBBb....bBBBBBb..
......................
......................
......................
....kkk........kkk....
..kkkkkkk....kkkkkkk..
.kk....kk....kk....kk.
......................
......................
......................
.gg.................gg
gggg......dd......gggg
ggg......nddn......ggg
......................
......kkkkkkkkkk......
......kwwwwwwwwk......
.......krrrrrrk.......
........kRRRRk........
.........kkkk.........
......................""",((96,46,26),(230,150,80)));cheveux_front(s,cx,0,'haniwa')
    # couronne de feuilles et de baies
    for i in range(13):
        u=math.pi*(1.04+.92*i/12);x=cx+16*math.cos(u);y=29+13.6*math.sin(u);v=u+(-.5 if i<6 else .5);s.meche((x,y),(x+4*math.cos(u),y+4*math.sin(u)-1),(x+9*math.cos(v),y+9*math.sin(v)),5,1,F,3.3-.08*i+.4*(i%2))
    for i in range(6): u=math.pi*(1.1+.8*i/5);disque(s,cx+16*math.cos(u),29+13*math.sin(u),1.9,'laque',3.4)
    disque(s,cx,15,3,'or',3)
    return s
# ---------------------------------------------------------------- Tajikarao
def taji_fond():
    s=Toile(N,N);cx,cy=82,62;d=np.hypot(X-cx,(Y-cy)*.9)
    ciel(s,'2c1024 5c1c30 983830 d06a30 f0a040 ffd468 fff0a8 fffdf0',7.4-d/15)
    for i in range(20): u=i*math.pi/10+.1;p=lambda q,e=0:(cx+q*math.cos(u+e),cy+q*math.sin(u+e));s.meche(p(30),p(60),p(112),1.4,5,'riz',5.6 if i%2 else 4.6,0)
    # rochers ecartes, bord dore
    for sx,P in((-1,[(-4,-4),(35,-4),(40,14),(36,34),(41,56),(37,82),(42,108),(38,136),(44,166),(-4,166)]),(1,[(166,-4),(130,-4),(125,16),(130,40),(124,64),(128,92),(123,118),(127,142),(121,166),(166,166)])):
        m=s.masque(P,False);s.pose(m,'roc',s.vol(m,20,amb=1.6,force=3,grain=.35),1);e=m&~nd.binary_erosion(m,iterations=3,border_value=1);s.pose(e,'or',3.6+B*1.4,0);e=m&~nd.binary_erosion(m,iterations=1,border_value=1);s.pose(e,'riz',6,0)
    for L in([(12,-2),(16,22),(8,44),(14,70)],[(26,60),(20,84),(27,112),(20,140)],[(150,-2),(142,26),(151,52)],[(140,84),(150,110),(142,146)],[(4,96),(10,120),(3,150)]): s.ligne(L,R['roc'][0]);s.ligne([(x+1,y) for x,y in L],R['roc'][4])
    # corde sacree rompue et papiers sur la porte
    for i in range(6): s.meche((-2+i*6,16+i*1.4),(2+i*6,17+i*1.6),(6+i*6,21+i*1.4),5,3.6,'riz',2.8)
    s.meche((34,25),(40,34),(37,46),3.6,1,'riz',2.8);s.meche((33,26),(34,36),(31,44),3,1,'riz',2.6)
    for x in(4,19): s.texte(x,26,'kkkkkk...\nkwwwwk...\nkwwwwkk..\nkkkwwwwk.\n..kwwwwk.\n.kkwwwkk.\nkwwwwk...\nkwwwwkkk.\nkkkwwwwwk\n..kwwwwwk\n..kkkkkkk',{'k':R['soie'][0],'w':R['soie'][5]})
    return s
def taji(cl=0,g=0):
    s=Toile(N,N);cx=82;H='bronzee';W=R[H];O=R['or'];r='bleute'
    # torse enorme, gilet ouvert
    s.forme([(cx-20,58),(cx+20,58),(cx+40,70),(cx+40,98),(cx+30,124),(cx+31,170),(cx-31,170),(cx-30,124),(cx-40,98),(cx-40,70)],H,18,amb=2.0,force=4)
    # muscles : pectoraux, abdominaux
    for sx in(-1,1):
        s.forme([(cx+sx*1.5,72),(cx+sx*14,68),(cx+sx*27,74),(cx+sx*29,88),(cx+sx*19,97),(cx+sx*5,95),(cx+sx*1.5,88)],H,11,amb=2.5-.5*(sx>0),force=3.6,cont=3)
        for k in range(3): s.forme([(cx+sx*1.4,99+k*9),(cx+sx*11,98+k*9),(cx+sx*12.4,102+k*9),(cx+sx*10,106+k*9),(cx+sx*1.4,106.4+k*9)],H,5,amb=2.4-.5*(sx>0),force=3,cont=3)
    s.ligne([(cx,70),(cx,126)],W[1])
    # gilet
    for sx in(-1,1):
        q=s.forme([(cx+sx*15,58),(cx+sx*26,60),(cx+sx*39,70),(cx+sx*37,92),(cx+sx*31,112),(cx+sx*31,132),(cx+sx*17,132),(cx+sx*21,108),(cx+sx*27,92),(cx+sx*21,74)],r,8,amb=2.2-.4*(sx>0),force=4)
        s.ligne([(cx+sx*15,60),(cx+sx*20,74),(cx+sx*26,92),(cx+sx*20,108),(cx+sx*17,130)],O[4]);plis(s,[((cx+sx*30,72),(cx+sx*33,88),(cx+sx*26,122),1.5)],r)
    # corde de paille a la taille
    s.forme([(cx-33,142),(cx+33,142),(cx+34,170),(cx-34,170)],r,10,lisse=False,amb=1.9)
    for x in range(-34,34,6): s.meche((cx+x-2,130+abs(x)*-.04),(cx+x+3,133),(cx+x+8,143),8,6.4,'riz',2.9-.3*(x>0))
    for x in(-20,-1,18): s.texte(cx+x-4,145,'kkkkkk...\nkwwwwk...\nkwwwwkk..\nkkkwwwwk.\n..kwwwwk.\n.kkwwwkk.\nkwwwwk...\nkwwwwkkk.\nkkkwwwwwk\n..kkkkkkk',{'k':R['soie'][0],'w':R['soie'][5]})
    # bras : epaule, biceps, avant-bras, mains sur le bord des rochers
    for sx,ro in((-1,38),(1,126)):
        t=2.6-.5*(sx>0);co=(cx+sx*56,106);ma=(cx+sx*46.5,58)
        s.forme(capsule((cx+sx*38,82),co,10.5,8),H,10,amb=t-.3,force=4)
        s.forme([(cx+sx*36,84),(cx+sx*45,80),(cx+sx*56,92),(cx+sx*55,102),(cx+sx*45,99)],H,8,amb=t,force=3.6,cont=3)
        s.forme([(cx+sx*47,104),(cx+sx*54,112),(cx+sx*64,109),(cx+sx*67,96),(cx+sx*62,80),(cx+sx*53,64),(cx+sx*43,66),(cx+sx*46,84)],H,9,amb=t,force=4)
        s.meche((cx+sx*62,102),(cx+sx*62,88),(cx+sx*53,72),2,1,H,t-.8,0);s.meche((cx+sx*52,102),(cx+sx*51,88),(cx+sx*48,72),2.2,1,H,t+1.2,0)
        s.forme([(cx+sx*27,60),(cx+sx*38,60),(cx+sx*49,70),(cx+sx*50,82),(cx+sx*41,88),(cx+sx*31,78)],H,10,amb=t,force=4);s.meche((cx+sx*34,64),(cx+sx*43,70),(cx+sx*45,82),2,1,H,t+1.2,0)
        # bracelet de force, jade
        s.forme([(cx+sx*42,64),(cx+sx*54,61.6),(cx+sx*58,70),(cx+sx*45,73)],'laque',3,lisse=False,amb=t-.1);s.ligne([(cx+sx*42.6,65),(cx+sx*54.4,62.6)],O[5]);s.ligne([(cx+sx*45,72),(cx+sx*57,69)],O[4]);disque(s,cx+sx*50,67.4,2.2,'jade',3.4)
        # main puissante : doigts autour du bord
        s.forme([(cx+sx*42,64),(cx+sx*40,54),(cx+sx*44,47),(cx+sx*52,47),(cx+sx*55,56),(cx+sx*53,63)],H,6,amb=t-.1)
        for k in range(4): s.forme(capsule((cx+sx*(42.4+k*.4),46+k*4.4),(cx+sx*(54-k*.3),43.6+k*4.4),2.7,2.3),H,3,amb=t+.3)
        s.forme(capsule((cx+sx*42,60),(cx+sx*37.6,51),2.8,2),H,3,amb=t+.2)
    # cou de taureau
    s.forme([(cx-11,46),(cx+11,46),(cx+14,58),(cx+24,64),(cx,74),(cx-24,64),(cx-14,58)],H,8,amb=1.7,force=3.4)
    co=(np.abs(X+.5-cx)<10)&(Y>50)&(Y<63);s.pose(co,H,np.where(X<cx-3,3,2),0);s.ligne([(cx-7,60),(cx-3,67)],W[1]);s.ligne([(cx+7,60),(cx+3,67)],W[1])
    collier(s,cx,64,[(21,1),(17,8),(11.4,13),(5.4,15.6)],1.2)
    # tete large
    for sx in(-1,1): s.forme(capsule((cx+sx*14,36),(cx+sx*14.2,42),2.2,2.8),H,2.6,amb=2.4-.4*(sx>0))
    ovale(s,cx,0,H,13.8,2.4);yeux(s,cx,28,"""
..........................
...BBBB............BBBB...
..BBBBBBBB......BBBBBBBB..
....BBBBBBBB..BBBBBBBB....
........BBBB..BBBB........
..........q....q..........
...kkkkkkk......kkkkkkk...
...kwwIikq......qkiIwwk...
....wwIIq........qIIww....
.....qqq....dd....qqq.....
..n.........hd.........n..
...n........hd........n...
....n.....n.hdD.n....n....
..........DndddDD.........
..........................
......kkkkkkkkkkkkkk......
......kwwkwwkwwkwwkk......
.......kwkwwkwwkwkk.......
........kkkkkkkkkk........
..........................""" if not cl else """
..........................
...BBBB............BBBB...
..BBBBBBBB......BBBBBBBB..
....BBBBBBBB..BBBBBBBB....
........BBBB..BBBB........
..........q....q..........
..........................
...kk....kk....kk....kk...
....kkkkkk......kkkkkk....
.....qqq....dd....qqq.....
..n.........hd.........n..
...n........hd........n...
....n.....n.hdD.n....n....
..........DndddDD.........
..........................
......kkkkkkkkkkkkkk......
......kwwkwwkwwkwwkk......
.......kwkwwkwwkwkk.......
........kkkkkkkkkk........
..........................""",((120,60,14),(255,206,90)),H)
    # favoris et barbe courte
    s.forme([(cx-14.6,38),(cx-12.4,46),(cx-8.4,48.4),(cx-6,47.6),(cx,48.6),(cx+6,47.6),(cx+8.4,48.4),(cx+12.4,46),(cx+14.6,38),(cx+15.4,50),(cx+10,58),(cx+4,63),(cx-4,63),(cx-10,58),(cx-15.4,50)],'jais',6,amb=2.1,force=3.4)
    for i in range(7): x=-12+i*4;s.meche((cx+x*.8,50),(cx+x*1.06,56),(cx+x*.9,65-abs(x)*.5),4,1,'jais',3-.3*(x>0))
    # cheveux herisses, bandeau de corde
    s.forme([(cx-14.6,36),(cx-16,25),(cx-10,15.4),(cx,12),(cx+10,15.4),(cx+16,25),(cx+14.6,36),(cx+12.6,29),(cx+6,26),(cx,25),(cx-6,26),(cx-12.6,29)],'jais',9,amb=1.9,force=3.8)
    for i,(a,c,h) in enumerate(((-12,-23,20),(-10,-20,8),(-6,-12,0),(-1,-2,-4),(4,9,-1),(9,19,7),(12,23,19))): s.meche((cx+a,20),(cx+(a+c)*.5,14+h*.2),(cx+c,h),8,1,'jais',3.1-.14*i)
    for x in range(-15,14,5): y=23+abs(x+1)*.2;s.meche((cx+x-1,y-2),(cx+x+2,y),(cx+x+6,y+3),4.4,3.4,'riz',3-.2*(x>0))
    # lumiere d'or sur les bords, comme venue de derriere
    e=s.a&~nd.binary_erosion(s.a,iterations=2)&(Y<128);s.pose(nd.binary_erosion(s.a)&e,'riz',5,0)
    return s
K.update({'omoikane':(omoi_fond,omoi),'uzume':(uzu_fond,uzu),'tajikarao':(taji_fond,taji)})
if __name__=='__main__': planche(sys.argv[2:] or ['omoikane','uzume','tajikarao'],sys.argv[1]+'/trois3.png')
