"""troisieme serie des portraits grecs (27). python3 dieux_3.py [id ...] : ecrit avatars et clins dans le dossier d'attente.
Pieces en plus de tetes.py : teinte (medaillons d'autres couleurs), calque (tete a part, retournee ou non : paires et groupes),
betes de profil (chien, cheval, sanglier, lion, chevre), jarre, bonnet phrygien, epee, pomme, oiseaux."""
from tetes import *
from dieux import fleur,etoile
R.update({k:hx(Q+' '+c) for k,c in {
'azurin':'243a66 3c5c90 6488b8 94b4d4 c4dcec f4fcff','nuit2':'0c1030 181e50 2a3478 4450a4 7080cc b0bcf0','violine':'1c1040 30205c 4c3488 6c50b0 9880d4 d0c0f4',
'cuivre':'401008 6c1c0c 9c3414 c85824 e88c48 ffc890','sable':'5c4020 84602c b08844 d4b068 ecd498 fff0cc','sang':'2c0810 50101c 7c1c28 a83038 d05c54 f0a08c',
'noirci':'14101c 241c2c 382e40 544858 786a78 a898a4','martin':'08304c 0c4c74 1478a4 28a8cc 74d8e4 d0fcf8','orange2':'6c2408 a03c0c d4641c f49438 ffc070 ffe8b8','sauge':'243c38 3c5c54 5c8478 84ac9c b0d0bc e0f0e0'}.items()})
FD={'nuit':('060a24 0a1032 121a46 1c265c 2c3a78 465698','d8b468','8c6c3c'),'violet':('180c2c 241240 321a56 44266c 5c3a88 7c58a4','e8b878','9c6448'),'ciel':('2c6080 3c7898 5494b0 74b0c4 9cccd4 c8e8e4','fff0d0','2c5470'),
'olive':('20280c 2c3812 3e4c1a 546426 707e38 909c54','f4dc98','a89450'),'ocre':('8c5410 a86818 c48020 dc9c34 ecb858 f8d488','401c10','804010'),'gris':('201c22 2c282e 3c363c 4e464a 645a5c 80746f','e4a470','94603c'),
'sang':('300808 440e0c 5c1812 78241a 943828 b05440','f8cc84','b87040'),'jade':('062420 0c342e 14483e 205e50 347a68 549c84','f0d090','ac8850'),'rose':('5c2438 78344a 94485c b06474 c88890 e0acac','fff0dc','6c2c3c')}
def teinte(v,nom):
    """fond de coupe dans une autre couleur, meme trame et memes meandres"""
    fond(v,'mer');a=hx('0a2230 0e3040 144254 1c586a 2a7280 448f98');r,m,_=FD[nom];b=hx(r);o=v.c.copy()
    for x,y in list(zip(a,b))+[(C1('f0c890'),C1(m))]: v.c[(o==np.array(x)).all(2)]=y
def astres(v,L,col='fff0c0'):
    for x,y,q in L:
        if q>2: etoile(v,x,y,q)
        else: v.c[int(y),int(x)]=C1(col)
def calque(v,f,flip=0):
    """dessine f sur une toile vide puis la pose, retournee ou non, avec son ombre"""
    w=Vase(v.ferme);f(w);c,a=w.c,w.a
    if flip: c,a=c[:,::-1],a[:,::-1]
    for d in(4,3,2,1): e=np.zeros_like(a);e[d:,d//2+1:]=a[:-d,:-(d//2+1)];e&=~a;v.c[e]=(v.c[e]*.8).astype(np.uint8)
    v.c[a]=c[a];v.a|=a
def oeil_b(v,x,y,a,b,col='feu',peau='taureau',fente=0,ang=0):
    """oeil de bete, qui se ferme"""
    K=C1('140a0c');z=v.ell(x,y,a,b,ang)
    if v.ferme: v.c[z]=np.array(R[peau])[2];v.l([(x-a-1,y),(x,y+b*.8),(x+a+1,y-.4)],K,1.6);return
    v.d(x,y,a+.4,'ombre',1,0,b+.4);v.c[z]=np.array(R[col])[4];v.c[z&(v.loc()[1]<y-b*.3)]=np.array(R[col])[3];v.c[v.ell(x,y,1 if fente else a*.45,b*.9 if fente else b*.55)]=K;v.c[v.ell(x-a*.35,y-b*.4,.9,.9)]=(255,255,255);v.l([(x-a-1.6,y-.4),(x-a*.2,y-b-.8),(x+a+1.6,y-.2)],K,1.9)
# ---- objets
def jarre(v,x,y,k=1.,ouverte=0,ruban=None):
    T=v.T;v.T=(x,y,k,0);r='bronze2'
    for e in(-1,1): v.r([(e*10,-22),(e*21,-20),(e*19,-6)],4,4,r,3,ventre=0)
    v.f([(-10,-22),(-20,-6),(-22,12),(-14,34),(-7,46),(7,46),(14,34),(22,12),(20,-6),(10,-22)],r,18,amb=2.4,force=4.2)
    for y0,y1 in((-4,3),(16,20)):
        m=v.m([(-26,y0),(0,y0+3),(26,y0),(26,y1),(0,y1+3),(-26,y1)],False)&v.ell(0,10,21,38);v.ton(m,r,-2)
    for i in range(6): v.l([(-17+6*i,12),(-14+6*i,6),(-11+6*i,12)],R[r][1],1,False)
    if ouverte: v.d(0,-25,14,r,3.4,1,5);v.c[v.ell(0,-25.4,10.6,3)]=C1('1c0a0a')
    else: v.f([(-13,-28),(13,-28),(12,-21),(-12,-21)],r,4,False,amb=3.2);v.f([(-13,-28),(-8,-35),(8,-35),(13,-28)],r,5,amb=3);v.d(0,-37,3.6,r,3)
    if ruban: v.r([(-13,-19),(0,-16),(13,-19)],5,5,ruban,3.2,ventre=0);v.r([(0,-16),(-10,-10),(-8,4)],4,3,ruban,3.4);v.r([(0,-16),(9,-8),(7,8)],4,3,ruban,3);v.r([(0,-17),(-9,-25),(-11,-15),(0,-17)],3.6,3.6,ruban,3.8);v.r([(0,-17),(9,-25),(11,-15),(0,-17)],3.6,3.6,ruban,3.2);v.d(0,-17,3,ruban,3.4)
    v.T=T
def epee(v,x,y,a=0,k=1.,l=86,croc=0):
    """xiphos, pointe en haut ; croc : la harpe de Persee, lame droite et ergot courbe"""
    T=v.T;v.T=(x,y,k,a)
    if croc: v.r([(3,-l*.5),(17,-l*.62),(19,-l*.86),(10,-l*1.02)],9,1.6,'argentt',3.2)
    v.f([(-4.4,0),(-6,-l*.5),(-5.4,-l*.78),(0,-l),(5.4,-l*.78),(6,-l*.5),(4.4,0)],'argentt',5,False,amb=2.8,force=5);v.pli([(0,-3),(0,-l+9)],'argentt',1,1.4)
    v.f([(-12,-3),(12,-3),(9,5),(-9,5)],'orr',4,False,amb=2.8);v.f([(-3,5),(3,5),(3,22),(-3,22)],'ivoir2',3,False,amb=2.8);v.d(0,25,5,'orr',2.8);v.T=T
def pomme(v,x,y,q=11):
    v.f([(x-q,y-q*.2),(x-q*.7,y-q*.9),(x-q*.1,y-q*.7),(x+q*.6,y-q*.95),(x+q,y-q*.2),(x+q*.7,y+q*.8),(x,y+q*.95),(x-q*.7,y+q*.8)],'orr',q,amb=2.8,force=4.4);v.r([(x,y-q*.7),(x+1,y-q-1),(x+4,y-q-5)],2.4,1.6,'bois2',2.6,ventre=0);feuille(v,x+2,y-q-1,-.35,q,'laurier');v.d(x-q*.42,y-q*.3,q*.17,'orr',6,0)
def phiale(v,x,y,k=1.):
    T=v.T;v.T=(x,y,k,0);v.f([(-25,-5),(-20,5),(-8,11),(8,11),(20,5),(25,-5)],'orr',11,amb=2.6);v.d(0,-5,25,'orr',3.4,1,5.4);m=v.ell(0,-4.6,21,3.4);v.c[m]=C1('5c0c1c');v.c[v.ell(-4,-4,12,1)]=C1('b83040')
    for i in range(5): v.pli([(-16+8*i,1),(-11+5.4*i,8)],'orr')
    v.T=T
def phrygien(v,r='carmin',b='orr',pan=1,vue=2):
    """bonnet oriental a pointe rabattue en avant"""
    if vue==2:
        if pan: v.r([(26,-6),(36,18),(30,44),(38,64)],15,9,r,2.8,brins=1);v.r([(12,4),(20,24),(12,48)],10,7,r,3.2,brins=1)
        v.f([(-43,-21),(-42,-38),(-36,-52),(-42,-60),(-43,-71),(-34,-79),(-20,-77),(-2,-68),(20,-54),(34,-32),(38,-8),(32,10),(22,8),(12,-8),(-4,-19),(-22,-24)],r,20,amb=2.4,force=4.2)
        for P in([(-34,-54),(-22,-58),(-8,-56)],[(-30,-66),(-14,-62),(2,-52)],[(14,-48),(26,-28),(30,-4)]): v.pli(P,r,1.4,1.4)
        v.r([(-44,-24),(-22,-27),(-3,-21),(13,-9),(23,8),(32,11)],5.4,5.4,b,3.4,ventre=0)
    else:
        if pan: v.r([(35,0),(40,24),(32,46),(40,66)],14,8,r,2.7,brins=1);v.r([(-29,-4),(-34,18),(-30,40)],8,6,r,3,brins=1)
        v.f([(-32,-14),(-34,-34),(-28,-50),(-34,-60),(-30,-74),(-14,-78),(6,-70),(26,-54),(38,-32),(41,-4),(36,8),(30,-6),(22,-22),(6,-30),(-14,-28)],r,20,amb=2.4,force=4.2)
        for P in([(-26,-52),(-12,-58),(2,-54)],[(-22,-68),(-6,-62),(8,-50)],[(20,-48),(32,-28),(35,-6)]): v.pli(P,r,1.4,1.4)
        v.r([(-32,-13),(-14,-28),(6,-30),(23,-21),(31,-6),(36,9)],5.4,5.4,b,3.4,ventre=0)
def boucles(v,r,vue=1,q=5.4):
    """cheveux courts en petites boucles serrees"""
    if vue==2:
        v.f([(-39,-26),(-24,-24),(-10,-14),(-6,-2),(4,-10),(12,2),(12,18),(24,18),(34,6),(37,-14),(28,-38),(6,-51),(-20,-50),(-38,-40)],r,14,amb=1.4)
        for P,n in(([(4,-50),(24,-38),(34,-18),(33,4),(20,19)],7),([(-34,-42),(-14,-49),(8,-42),(22,-26),(24,-6),(18,10)],8),([(-38,-34),(-20,-39),(0,-33),(13,-18),(15,2)],7),([(-38,-26),(-24,-27),(-10,-20),(-1,-10),(8,-6)],6)): rang(v,P,n,q,r,amb=2)
    else:
        v.f([(-31,-6),(-28,-22),(-10,-31),(10,-30),(24,-20),(30,4),(38,8),(40,-14),(32,-36),(10,-52),(-14,-51),(-31,-36)],r,14,amb=1.4)
        for P,n in(([(-24,-44),(-4,-52),(18,-47),(34,-30),(38,-6),(35,8)],8),([(-31,-34),(-12,-44),(10,-42),(27,-27),(32,-8)],8),([(-31,-18),(-22,-29),(-4,-35),(14,-31),(25,-18),(29,-4)],8)): rang(v,P,n,q,r,amb=2)
def aile(v,x,y,e,k=1.,r='noirci',n=7,a0=-1.9,da=.23):
    """aile deployee, attache en (x,y), e=1 vers la droite"""
    for i in range(n): a=a0+da*i;l=(62-4*i)*k;v.r([(x,y),(x+e*l*.5*math.cos(a-.15),y+l*.5*math.sin(a-.15)),(x+e*l*math.cos(a),y+l*math.sin(a))],10*k,3*k,r,3.3-.12*i,brins=1,ventre=.5)
    for i in range(n-1): a=a0+da*(i+.5);l=(32-2*i)*k;v.r([(x,y),(x+e*l*math.cos(a),y+l*math.sin(a))],9*k,3*k,r,3.9-.15*i,ventre=.5)
# ---- betes de profil, l'oeil a l'origine, tournees a gauche
def chien(v,r='taureau',ouvert=1,oeil='feu',cou_=1,poils=1):
    if cou_:
        v.f([(6,-20),(26,-20),(42,0),(54,40),(60,96),(-4,96),(-6,56),(-6,28)],r,24,amb=2.2)
        if poils: [meche(v,(18+5*i+3*(j%2),-14+17*i+9*j),(16+8*i+3*j,8+17*i+9*j),11,r,3.1-.35*j,1 if i%2 else -1) for j in(2,1,0) for i in range(4)]
    v.f([(14,-14),(19,-42),(30,-28),(30,-8)],r,7,amb=1.6)
    if ouvert:
        v.f([(6,16),(-10,26),(-30,34),(-41,33),(-41,39),(-30,44),(-10,42),(6,34),(14,22)],r,8,amb=2.2);v.pose(v.m([(-42,17),(-24,14),(-6,14),(2,20),(-10,30),(-30,36),(-40,34)]),'sang',2,1,0);v.r([(-8,24),(-24,28),(-38,29),(-45,38)],8,5,'carmin',4,3,1)
        for x in(-38,-31,-24,-17): v.f([(x-2,33.4-(x+38)*.16),(x+2.4,33.4-(x+38)*.2),(x,25.6-(x+38)*.16)],'ivoir2',2,False,amb=4.4,ombre=0)
    v.f([(-51,6),(-47,-2),(-28,-5),(-16,-12),(-4,-22),(12,-24),(26,-12),(26,8),(12,24),(-4,19),(-26,17),(-44,19),(-52,13)],r,17,amb=2.6,force=4.4)
    if ouvert:
        for x,l in((-44,13),(-37,6),(-30,7),(-23,6),(-16,7)): v.f([(x-2.4,16.6),(x+2.4,16.4),(x,16+l)],'ivoir2',2,False,amb=4.4,ombre=0)
    else: v.l([(-50,14),(-36,16),(-20,15),(-6,18)],Q,1.6)
    v.d(-48,4,5.4,'noirci',2.4,1,4.6);v.pli([(-40,3),(-28,6),(-18,2)],r,1.2,1.3);v.pli([(-36,-1),(-24,1),(-17,-3)],r,1.2,1.3);v.pli([(2,8),(8,14),(4,22)],r,1.2,1.3)
    v.f([(12,-20),(8,-46),(14,-49),(26,-30),(27,-14)],r,8,amb=2.8);v.f([(16,-22),(13,-40),(22,-28),(22,-18)],'sang',4,cont=0,amb=2)
    oeil_b(v,-9,-4,4.6,3.6,oeil,r,ang=.15);v.r([(-20,-6),(-10,-13),(3,-9)],5,2.4,r,4,3)
# ---- portraits
def uranus(v):
    """le Ciel, sous son voile gonfle d'etoiles (cuirasse d'Auguste, reliefs de Caelus)"""
    teinte(v,'nuit');astres(v,[(40,36,1),(132,44,1),(28,70,1),(140,92,1)])
    v.r([(22,150),(20,96),(34,46),(84,21),(134,46),(148,96),(146,150)],12,12,'nuit2',3.3,brins=2,ventre=.3);v.T=(87,96,.9,0);nuque(v,'azurin','court',1)
    for e,x in((1,30),(1,24),(-1,-27)): onde(v,(x,-10),(x+e*(20 if x>25 else 8),62),12,'azurin',3.4,1.6,3-.2*(x>25),x)
    visage(v,'lune','bleu','azurin',.9,masc=1,joue=0,sourcil=.4,epais=1.5,larg=1.5,lourd=.5);barbe(v,'azurin',1,5,'ondes');toupet(v,'azurin',1,6.8)
    v.T=None;buste(v,'himation','nuit2','argentt','violine',cx=88,y=140);astres(v,[(25,66,7),(50,32,7),(84,19,10),(118,32,7),(143,66,7),(20,104,6),(148,104,6),(56,156,6),(116,154,7)])
def themis(v):
    """rameau de laurier et phiale, voilee : coupe du peintre de Codros"""
    fond(v,'blanc')
    v.r([(30,150),(27,100),(30,44)],3.4,2,'bois2',3,ventre=0)
    for i in range(6): [feuille(v,28,122-13*i-5*(e>0),-math.pi/2+e*(.95-.06*i),21-1.2*i,'laurier',6.6,3.4 if e<0 else 2.8) for e in(-1,1)];v.d(28+(4 if i%2 else -4),120-13*i,2,'raisin2',3)
    feuille(v,29,48,-1.5,18,'laurier',6.6,3.6);v.T=(102,80,1,0);profil(v,'hale','brun','jais',masc=0,joue=.4,nez=(.2,.5),sourcil=.2,lourd=1,menton=1,epais=1.2);chignon(v,'jais');bandeau(v,'lin2',2,6);voile(v,'sauge',2);v.T=None;buste(v,'chiton','lin2',cx=100,y=132);v.T=(102,80,1,0);pendant(v,0,17,'orr','laurier');v.T=None;main(v,30,140,'hale',.9)
def epimetheus(v):
    """celui qui comprend trop tard, et la jarre offerte, encore close"""
    teinte(v,'ocre');v.T=(103,80,1,0);nuque(v,'terre2');profil(v,'hale','brun','terre2',nez=(1.6,-.8),sourcil=-1.5,epais=1.3,oeil=1.12,levres=1.2);barbe(v,'terre2',2,-8);boucles(v,'terre2',2,5.8);v.T=None;buste(v,'chlamyde','terre2','bronze2',cx=100,y=132);jarre(v,27,131,.98,ruban='carmin')
def helios(v):
    """tete radiee aux boucles soulevees : monnaies de Rhodes"""
    teinte(v,'ciel');halo(v,88,72,86,(255,226,120),.75)
    for i in range(13): a=-math.pi*1.13+i/12*math.pi*1.26;c,s=math.cos(a),math.sin(a);x,y=90,72;l=78 if i%2==0 else 66;v.f([(x+36*c-5*s,y+36*s+5*c),(x+l*c,y+l*s),(x+36*c+5*s,y+36*s-5*c)],'orr',4,False,amb=3.2)
    v.T=(90,82,.98,.05);nuque(v,'orange2','court',1);[onde(v,(28,-14+8*i),(56-4*i,4+20*i),12,'orange2',3.6,1.3,3.2-.2*i,i) for i in(2,1,0)];[onde(v,(-24,-14+9*i),(-50+5*i,0+18*i),11,'orange2',3.6,1.3,3.4-.2*i,i) for i in(1,0)]
    visage(v,'doree','or','orange2',.85,masc=.6,joue=.7,levres=1.05,oeil=1.08,sourire=.9,epais=.9);toupet(v,'orange2',1,7);bandeau(v,'orr',1,5);v.T=None;buste(v,'chlamyde','carmin',cx=90,y=134)
def hecate(v):
    """l'Hecate a trois corps des carrefours, polos et torches"""
    teinte(v,'violet')
    for x in(15,153): baton(v,x,56,'bois2',2.6);flamme(v,x,56,34,11)
    def cote(w): w.T=(70,84,.78,0);nuque(w,'jais');profil(w,'lune','violet','jais',masc=0,joue=.4,rouge='grenat',cou_=1);chignon(w,'jais',2,0);polos_(w,2)
    calque(v,cote);calque(v,cote,1);v.T=(84,92,.86,0);nuque(v,'jais','court',0);[onde(v,(e*29,-8),(e*34,62),11,'jais',2.4,1.6,3.3-.3*(e>0),e+1) for e in(-1,1)]
    visage(v,'lune','violet','jais',0,joue=.5,rouge='grenat',lourd=.7,sourcil=.5)
    for e in(-1,1): v.f([(0,-34),(e*12,-31),(e*24,-20),(e*30,0),(e*35,-2),(e*36,-24),(e*22,-44),(0,-48)],'jais',10,amb=2.2);[v.pli([(e*2,-36-4*i),(e*20,-30-3*i),(e*(32+i),-8)],'jais') for i in(0,2)]
    polos_(v,0);v.T=None;buste(v,'chiton','violine','argentt',cx=84,y=142,l=.92)
def polos_(v,vue):
    if vue: P=[(-37,-30),(-41,-58),(24,-66),(30,-38),(12,-32),(-14,-37)]
    else: P=[(-26,-34),(-31,-62),(0,-66),(31,-62),(26,-34),(0,-40)]
    v.f(P,'orr',14,False,amb=2.4);a=P[0];b=P[4]
    if vue: v.pli([(-38,-39),(-8,-45),(27,-45)],'orr');v.pli([(-40,-52),(-8,-58),(25,-59)],'orr')
    else:
        v.pli([(-27,-42),(0,-47),(27,-42)],'orr');v.pli([(-30,-56),(0,-60),(30,-56)],'orr');[v.d(x,-52+abs(x)*.12,2.6,'raisin2',3.4) for x in(-20,-10,0,10,20)]
def erinyes(v):
    """trois soeurs qui courent de front, serpents dans les cheveux, ailes noires"""
    teinte(v,'sang');aile(v,118,96,1,1.15,'noirci',8,-1.75,.24);aile(v,64,70,-1,.8,'noirci',7,-1.6,.22);baton(v,15,72,'bois2',2.6);flamme(v,15,72,36,12)
    for i,(x,y,p,c,ir,s) in enumerate([(76,60,'argile','gris','braise',('vigne','olive')),(97,80,'lune','jais','or',('ecaille','bleunuit')),(117,101,'rosee','cuivre','vert',('noirci','vigne'))]):
        def tete(w):
            w.T=(x,y,.74,0);nuque(w,c,'long');profil(w,p,ir,c,masc=0,nez=(.6*(i==0)-.4,.9-.6*i),sourcil=1.5-.2*i,joue=0,rouge='grenat',epais=1.2,maigre=.3*(i==0));chignon(w,c,2,0)
            for j,(a,b) in enumerate([((-26,-40),(-46,-50)),((-6,-48),(-20,-66)),((14,-46),(18,-68)),((30,-28),(50,-44)),((34,-6),(60,-10))]):
                if j<(5 if i==0 else 4): d_=np.array(b)-np.array(a);n=np.array([-d_[1],d_[0]])*.35;m=(np.array(a)+np.array(b))/2;serpent(w,[a,tuple(m+n*(1 if j%2 else -1)),tuple(m+d_*.15-n*(.5 if j%2 else -.5)),b],7.4,s[j%2])
            w.T=None;w.f([(x-47,y+62),(x+43,y+62),(x+43,176),(x-47,176)],('sang','violine','noirci')[i],20,False);buste(w,'chiton',('sang','violine','noirci')[i],'orr',cx=x-4,y=y+38,l=.74)
        calque(v,tete)
def cerberus(v):
    """trois tetes de trois couleurs, comme sur l'hydrie de Caere"""
    fond(v,'noires')
    def t(x,y,k,r,a,op,oe='feu'): return lambda w:(setattr(w,'T',(x,y,k,a)),chien(w,r,op,oe))
    calque(v,t(78,50,.88,'gris',.02,0,'orr'))
    for a,s in(([(98,84),(112,56),(130,48),(122,30),(138,22)],'vigne'),([(112,96),(128,72),(144,72),(142,54),(156,48)],'ecaille')): serpent(v,a,8.4,s)
    calque(v,t(57,86,.9,'cuivre',-.04,1),1);calque(v,t(61,108,.96,'noirci',0,1));v.T=None
    for a,s in(([(104,164),(116,150),(102,138),(112,122)],'ecaille'),([(128,166),(140,152),(130,142),(142,130)],'vigne')): serpent(v,a,8.4,s)
def scylla_charybdis(v):
    """la femme de la mer, ses six cous et ses gueules ; au pied, le tourbillon"""
    fond(v,'mer')
    def cou6(a,b,c,k,fl,rr):
        def f(w):
            w.r([a,b,c],15,9,rr,3.1,brins=0,ventre=.1)
            P=w.courbe([a,b,c])
            for j in range(4,len(P)-6,5): w.ton(w.ell(P[j][0],P[j][1],1.6,1.6),rr,1.2)
            w.T=(c[0]-4,c[1]-2,k,0);chien(w,rr,1,'orr',cou_=0)
        calque(v,f,fl)
    for a,b,c in(((74,110),(66,40),(58,34)),((70,122),(38,96),(36,74)),((66,130),(44,134),(34,112))):
        for fl in(1,0): cou6(a,b,c,.5,fl,'violine' if (fl+(c[1]>60))%2 else 'bleunuit')
    v.T=(84,82,.74,0);[onde(v,(e*(24+4*i),-14),(e*(34+9*i),66-4*i),13,'mer2',4,1.6,3-.2*i,i+e) for e in(-1,1) for i in(1,0)];nuque(v,'mer2','court',0);visage(v,'rosee','mer','mer2',.0,lourd=.4,sourcil=.9,joue=.5)
    for e in(-1,1): v.f([(0,-34),(e*12,-31),(e*24,-20),(e*30,0),(e*35,-2),(e*36,-24),(e*22,-46),(0,-50)],'mer2',10,amb=2.2);[v.pli([(e*2,-38-4*i),(e*20,-31-3*i),(e*(32+i),-8)],'mer2') for i in(0,1,2)]
    v.T=None
    m=v.ell(84,158,76,28);v.pose(m,'mer2',3+0*XX,1);d=np.sqrt(((XX-84)/76)**2+((YY-158)/28)**2);an=np.arctan2((YY-158)/28,(XX-84)/76);w=np.sin(an*2+d*26);v.ton(m&(w>.45),'mer2',1.6);v.ton(m&(w>.86),'mer2',1.4);v.ton(m&(w<-.5),'mer2',-1.2);v.ton(m&(d<.3),'mer2',-2)
def perseus(v):
    """bonnet aile d'Hades et harpe a ergot : vases attiques"""
    fond(v,'noires');epee(v,24,136,-.04,1,100,1);v.T=(102,82,1,0);nuque(v,'chatain');profil(v,'hale','bleu','chatain',nez=(-.6,.2),sourcil=.7,epais=1.1,joue=.3);boucles(v,'chatain',2,6);
    phrygien(v,'azur','orr',0);ailettes(v,8,-34,1,1.35);v.T=None;buste(v,'chlamyde','carmin',cx=98,y=132)
def cheval(v,r='neige',c='gris',bride='orr'):
    """Pegase, l'oeil a l'origine"""
    v.f([(8,-32),(30,-28),(52,4),(64,60),(66,120),(-4,120),(8,70),(14,34),(10,0)],r,24,amb=2.6)
    v.f([(16,-22),(19,-50),(27,-36),(27,-20)],r,6,amb=1.8)
    v.f([(14,-30),(0,-22),(-13,-2),(-26,20),(-39,40),(-45,53),(-39,63),(-27,62),(-20,54),(-6,40),(12,36),(26,20),(29,-6),(24,-24)],r,18,amb=3,force=4.2)
    v.f([(8,-24),(8,-51),(19,-41),(21,-22)],r,6,amb=3.2);v.pli([(13,-26),(12,-42)],r,1.4,1.4)
    v.pli([(-18,16),(-26,30),(-34,42)],r,1.2,1);v.pli([(14,6),(15,20),(4,31),(-8,33)],r,1.4,1);v.c[v.ell(-37,50,2.4,3.4,.5)]=C1('4a3038');v.l([(-42,58),(-34,56),(-27,52)],R[r][1],1.2)
    for i in range(6): meche(v,(17+6*i,-32+13*i),(36+7*i,-14+17*i),13,c,3.6-.15*i,1 if i%2 else -1,2)
    for i in range(3): meche(v,(12+2*i,-34),(-4-3*i,-14+3*i),9,c,3.8,1 if i%2 else -1)
    for P in([(14,-20),(8,8),(-10,42)],[(-29,22),(-17,30),(-9,42)],[(-4,-20),(8,-14),(22,-12)]): v.r(P,4,4,bride,3.4,ventre=0)
    v.d(-10,41,4.4,bride,2.8);v.d(12,-15,4,bride,2.8);v.r([(-10,42),(6,60),(30,72),(60,74)],3.4,3.4,bride,3.2,ventre=0);oeil_b(v,-2,-2,4,3.6,'terre2',r,ang=.4)
def bellerophon(v):
    """le cavalier et Pegase brides d'or"""
    fond(v,'mer');aile(v,92,96,1,1.15,'neige',8,-1.9,.24);v.T=(49,68,.86,0);cheval(v)
    def h(v):
        v.T=(114,88,.84,0);nuque(v,'terre2','court',1);visage(v,'bronzee','vert','terre2',1,masc=1,joue=.3,sourcil=.5,epais=1.3,larg=.5,menton=1);boucles(v,'terre2',1,5.6)
        v.f([(-26,-30),(-20,-48),(0,-60),(20,-52),(30,-32),(4,-37)],'sable',16,amb=2.6);v.f([(-46,-24),(-28,-35),(2,-39),(34,-34),(48,-20),(38,-19),(20,-26),(0,-29),(-24,-26),(-38,-20)],'sable',6,amb=2.8);v.r([(-26,-34),(2,-41),(31,-34)],4.6,4.6,'carmin',3.2,ventre=0)
        v.T=None;buste(v,'chlamyde','carmin',cx=112,y=138,l=.86)
    calque(v,h)
def pandora(v):
    """couronne d'or et fleurs (Hesiode) ; la jarre ouverte, les maux s'envolent, l'Espoir reste au bord"""
    teinte(v,'rose')
    for i,P in enumerate([[(28,102),(14,86),(30,68),(16,48),(24,30)],[(30,102),(42,84),(30,64),(42,44),(36,22)],[(26,102),(8,96),(8,74),(20,66)]]): v.r(P,11,1.6,('noirci','violine','noirci')[i],2.8+.3*i,brins=2,ventre=.6)
    for x,y in((24,29),(36,21),(20,65)): v.d(x,y,4.4,'noirci',3);v.c[int(y),int(x)-2]=C1('ffd070');v.c[int(y),int(x)+1]=C1('ffd070')
    v.T=(98,78,1,0);[onde(v,(32+4*i,-4),(26+12*i,78-7*i),11,'cuivre',3.6,1.8,3.5-.3*i,i) for i in(2,1,0)];nuque(v,'cuivre','court',1);visage(v,'rosee','mer','cuivre',1,oeil=1.12,levres=.85,sourcil=-1.1,joue=1.4);chignon(v,'cuivre',1);diademe(v,'orr',1,17,'mer2')
    for x,y,q,r in((-26,-19,6,'neige'),(-17,-26,5.4,'roselle'),(26,-17,6.4,'neige'),(33,-9,5.6,'roselle')): fleur(v,x,y,q,r)
    v.T=None;buste(v,'chiton','argentt','orr',cx=98,y=134);v.T=(98,78,1,0);collier(v,1,'orr');v.T=None;jarre(v,28,130,1.02,1)
    halo(v,34,100,14,(255,230,140),.7);T=v.T;v.T=(33,98,1.25,0)
    for e in(-1,1): v.r([(e*2,-3),(e*9,-11),(e*13,-6)],5,2,'neige',4,1)
    v.f([(-3.6,-3),(3.6,-3),(5,7),(-5,7)],'safran',4,amb=3.6);v.d(0,-7,3.8,'rosee',3.4);v.T=T
def ariadne(v):
    """princesse de Crete, coiffee comme sur les fresques ; sa couronne au ciel et la pelote"""
    teinte(v,'nuit');halo(v,32,46,28,(150,170,255),.4);[etoile(v,32+17*math.cos(a),46+17*math.sin(a),5.4 if i%2 else 7) for i,a in enumerate(np.arange(8)*math.pi/4)]
    v.T=(103,80,1,0);[onde(v,(20+4.6*i,6),(12+11*i,84-5*i),10,'jais',4,2,3.6-.25*i,i*.8) for i in(4,3,2,1,0)];profil(v,'ivoire','brun','jais',masc=0,joue=1,nez=(1.4,-1.2),levres=1.3,oeil=1.22,epais=1.7,front=1);chignon(v,'jais',2,0)
    for a,b in(((-28,-42),(-44,-25)),((-20,-36),(-30,-17)),((-9,-27),(-15,-7)),((2,-16),(-6,16))): meche(v,a,b,9,'jais',3.9,-1)
    v.r([(-39,-37),(-18,-43),(8,-38),(26,-22),(34,-4)],4.6,4.6,'azur',3.4,ventre=0);P=v.courbe([(-39,-37),(-18,-43),(8,-38),(26,-22),(34,-4)]);T=v.T;v.T=None;[v.d(P[i][0],P[i][1],2.6,'orr',3.6) for i in range(3,len(P),7)];v.T=T
    v.T=None;buste(v,'chiton','carmin','orr',cx=100,y=133);v.T=(103,80,1,0);pendant(v,0,17,'orr','azur');v.T=None;pelote(v,30,132,20)
def pelote(v,x,y,q):
    v.r([(x+8,y+16),(x+30,y+22),(x+44,y+12),(x+60,y+30)],2.4,2.4,'carmin',3.6,ventre=0);m=v.d(x,y,q,'carmin',2.7)
    for a,n in((.5,4),(-.6,4),(1.5,3)):
        for i in range(-n,n+1): c,s=math.cos(a),math.sin(a);u=i*q/(n+.6);h=math.sqrt(max(0,q*q-u*u))*.86;b=q*.16;P=[(x+u*c+h*s,y+u*s-h*c),(x+(u+b)*c,y+(u+b)*s),(x+u*c-h*s,y+u*s+h*c)];(v.pli(P,'carmin',1,1.1) if (i+n)%2==0 and (a==.5 or abs(i)>1) else None)
def medea(v):
    """la Colchidienne au bonnet oriental ; fiole et serpent du char du Soleil"""
    teinte(v,'jade');v.r([(34,170),(8,150),(18,118),(40,104)],12,10,'ecaille',3.1,ventre=.1);serpent(v,[(36,108),(44,84),(20,74),(16,52),(34,40)],10,'ecaille');[v.d(x,y,1.6,'orr',4,0) for x,y in((13,146),(20,120),(38,92),(20,74),(18,56))]
    v.T=(98,84,1,0);[onde(v,(30+4*i,-2),(24+11*i,72-6*i),12,'jais',4,1.8,3.2-.3*i,i) for i in(2,1,0)];onde(v,(-28,-4),(-34,58),10,'jais',3,1.6,3);nuque(v,'jais','court',1);visage(v,'doree','vert','jais',1,sourcil=1.9,epais=1.5,levres=1.1,joue=.5,lourd=.9,rouge='grenat',maigre=.2)
    for i in range(4): v.r([(-14+8*i,-34),(-22+13*i,-28),(-28+18.6*i,-14+3*(i%2))],9,3,'jais',3.6-.2*i,brins=1)
    phrygien(v,'violine','orr',1,1);T=v.T;v.T=None;soleil3(v,98,40);v.T=None;buste(v,'chiton','violine','orr',cx=98,y=136);fiole(v,40,140)
def soleil3(v,x,y,q=6): [v.f([(x+q*1.1*math.cos(a-.24),y+q*1.1*math.sin(a-.24)),(x+q*2*math.cos(a),y+q*2*math.sin(a)),(x+q*1.1*math.cos(a+.24),y+q*1.1*math.sin(a+.24))],'orr',3,False,amb=3.4) for a in np.arange(10)*math.pi/5];v.d(x,y,q,'orr',3)
def fiole(v,x,y):
    for P in([(x,y-22),(x-7,y-32),(x+4,y-40),(x-3,y-52)],): v.r(P,5,1,'jade_',3.6,3)
    v.f([(x-4,y-20),(x+4,y-20),(x+4,y-8),(x+13,y+4),(x+11,y+18),(x-11,y+18),(x-13,y+4),(x-4,y-8)],'jade_',12,amb=2.8,force=4.4);v.r([(x-6,y-20),(x+6,y-20)],4,4,'orr',3.4,ventre=0);v.r([(x-12,y+6),(x,y+9),(x+12,y+6)],3,3,'orr',3.4,ventre=0);v.c[v.ell(x-6,y+2,1.6,3,.5)]=C1('f0fff0')
R['jade_']=hx(Q+' 0c4830 148050 30b874 70e09c b0f8c0 f0fff0')
def paris(v):
    """le berger de l'Ida au bonnet phrygien, la pomme, l'arc"""
    teinte(v,'ciel');arc_(v,24,66,54,'bois2');v.T=(102,84,1,0);[onde(v,(14+5*i,4),(10+11*i,56-4*i),11,'cuivre',3.6,1.6,3.6-.3*i,i) for i in(2,1,0)];profil(v,'rosee','vert','cuivre',nez=(-1.8,-.4),masc=0,joue=.7,levres=1.05,epais=1.4,menton=1.6,lourd=.6,larg=4)
    for i in range(4): v.r([(-34+10*i,-26+4*i),(-30+9*i,-24+4*i),(-37+11*i,-14+5*i)],8,3,'cuivre',3.8-.2*i,brins=1)
    phrygien(v,'carmin','orr',1,2);[v.d(x,y,2.4,'orr',3.8,3) for x,y in((-24,-44),(-6,-52),(12,-40),(4,-28),(24,-22),(-12,-34),(-26,-66))];v.T=None;buste(v,'chlamyde','azur',cx=99,y=134);main(v,27,142,'rosee',1.02);pomme(v,27,124,13)
def sisyphus(v):
    """le ruse contre son rocher"""
    teinte(v,'gris');v.T=(114,78,.96,-.1);nuque(v,'ombre');profil(v,'cendre','or','ombre',nez=(2.6,2.6),sourcil=1.1,epais=1.5,age=1,maigre=.6,lourd=1.4,larg=3);barbe(v,'ombre',2,3);boucles(v,'ombre',2,5.4);v.r([(-40,-24),(-20,-28),(4,-20),(22,-10),(34,2)],4,4,'bois2',3,ventre=0)
    v.T=None;epaules(v,'cendre',114,130,.96);rocher(v,26,96,45);v.f([(92,142),(70,132),(56,122),(50,132),(62,150),(84,168),(112,168)],'cendre',12,amb=3);T=v.T
    for x,y in((52,116),(44,136)):
        v.f([(x+14,y+2),(x+4,y-6),(x-6,y-5),(x-8,y+8),(x+2,y+12),(x+14,y+12)],'cendre',7,amb=3.4)
        for i in range(4): v.r([(x+2,y-5+4.6*i),(x-8,y-8+4.8*i),(x-16+abs(i-1.4),y-8+5*i)],5,4,'cendre',4.4,3)
def rocher(v,x,y,q):
    rg=np.random.default_rng(8);P=[(x+q*(1+.1*rg.normal())*math.cos(a),y+q*(1+.08*rg.normal())*math.sin(a)) for a in np.arange(0,6.28,.52)];m=v.f(P,'roche',q*.7,False,amb=2.5,force=4.6)
    for a,b,c,t in((-24,-20,16,.9),(4,-26,14,.7),(18,4,15,-.7),(-10,14,18,-.6),(-28,8,12,.4),(8,30,12,-.9)): e=v.m([(x+a+c*math.cos(k+a),y+b+c*.8*math.sin(k+a)) for k in np.arange(0,6.2,1.25)],False)&m;v.ton(e,'roche',t)
    for L in([(-6,-40),(-2,-20),(-14,-6),(-8,14)],[(-2,-20),(14,-10),(26,-14)],[(-8,14),(8,20),(14,36)],[(-14,-6),(-32,0)]): v.pli([(x+a,y+b) for a,b in L],'roche',1.4,1.8)
def harmonia(v):
    """la mariee de Thebes et le collier maudit aux deux serpents"""
    fond(v,'vin');v.T=(92,78,1,0);nuque(v,'sable','court',1);visage(v,'rosee','violet','sable',.75,oeil=1.04,levres=1.1,sourcil=-.2,lourd=.7,larg=1,joue=1,sourire=1);chignon(v,'sable',1);v.r([(-26,-24),(-10,-33),(8,-33),(24,-24),(35,-8)],3,3,'laurier',2.4,ventre=0)
    for u in range(7): x=-24+9.4*u;y=-27-9*math.sin(u/6*2.7)+(u/6)**2*13;[feuille(v,x,y,-1.57+a,11,'laurier',4.6,3.6) for a in(-.6,.6)];v.d(x,y,2.6,'neige',4)
    pendant(v,31,17,'orr','jade_');v.T=None;buste(v,'chiton','roselle','orr',cx=92,y=136)
    halo(v,92,150,34,(120,255,160),.35)
    for e in(-1,1): serpent(v,[(92+e*36,133),(92+e*31,143),(92+e*22,149),(92+e*13,149)],7.6,'orr')
    for i in range(4):
        for e in(-1,1): v.f([(92+e*(16+5.6*i)-2.4,154-3.2*i),(92+e*(16+5.6*i)+2.4,154-3.2*i),(92+e*(16+5.6*i),163-3.2*i)],'grenat',3,False,amb=3.4)
    v.f([(92,151),(98,157),(92,167),(86,157)],'jade_',7,False,amb=3,force=4.6)
def polynices(v):
    """l'exile sous le casque, le bouclier au lion"""
    fond(v,'rouges');v.T=(103,84,1,0);nuque(v,'ombre');profil(v,'hale','vert','ombre',nez=(.8,1.8),sourcil=1.8,epais=1.5,larg=5,menton=1);barbe(v,'ombre',2,-12);casque(v,'argentt','violine',2,'orr');v.T=None;buste(v,'cuirasse','bronze2','orr','violine',cx=100,y=136);bouclier(v,26,144,31)
def bouclier(v,x,y,q):
    v.d(x,y,q,'bronze2',2.8);v.d(x,y,q-5,'carmin',2.6);T=v.T;v.T=(x+1,y,q/34,0);r='orr'
    for i in range(11): a=i*.571-1.5;v.r([(12*math.cos(a),12*math.sin(a)),(19*math.cos(a+.1),19*math.sin(a+.1)),(24*math.cos(a+.35),24*math.sin(a+.35))],9,2,r,3-.8*math.sin(a),3)
    v.f([(-12,-9),(-6,-14),(6,-14),(12,-9),(11,4),(7,14),(0,17),(-7,14),(-11,4)],r,12,amb=3.4)
    for e in(-1,1): v.d(e*12,-12,4,r,3);v.l([(e*9,-5),(e*5,-3),(e*3,-1)],Q,2);v.l([(e*.6,9),(e*5,12),(e*7,9)],Q,1.4)
    v.f([(-4,3),(4,3),(0,8)],'taureau',3,False,amb=2);v.T=T
def pelops(v):
    """l'epaule d'ivoire et le char d'or de Poseidon"""
    fond(v,'mer');v.T=(27,76,.96,0);v.f(px.arc(0,0,29,31,0,359,6),'orr',6,False,amb=2.6)
    for i in range(6): a=i*math.pi/3+.3;v.r([(5*math.cos(a),5*math.sin(a)),(27*math.cos(a),29*math.sin(a))],4,3.4,'orr',3.2,ventre=0)
    v.d(0,0,7,'orr',2.8);v.T=(98,80,1,0);[onde(v,(30+4*i,-4),(24+12*i,64-6*i),11,'jais',3.6,1.6,3.5-.3*i,i) for i in(2,1,0)];nuque(v,'jais','court',1);visage(v,'bronzee','or','jais',1,masc=.7,joue=.4,epais=1.3,oeil=1.05,levres=1.1,sourire=.8);toupet(v,'jais',1,7.4);v.r([(-30,-19),(-16,-28),(6,-31),(24,-23),(36,-8)],7,7,'carmin',3.2,ventre=0);v.r([(-30,-19),(-16,-28),(6,-31),(24,-23),(36,-8)],2,2,'orr',4,0,ventre=0)
    v.T=None;epaules(v,'bronzee',96,136);m=v.f([(22,186),(24,164),(36,149),(54,142),(66,146),(70,156),(62,172),(58,186)],'ivoir2',16,amb=3.6,force=3.6);v.r([(54,141),(66,146),(70,156),(62,172),(58,186)],3.6,3.6,'orr',3.6,ventre=0);v.r([(90,170),(112,150),(130,138)],12,16,'mer2',3.2,brins=2);v.d(128,140,5,'orr',2.8)
def ombre_de(v,f,r):
    """silhouette fantome : f dessinee puis ramenee aux tons sombres de r"""
    w=Vase(v.ferme);f(w);g=w.c.mean(2)/255;rr=np.array(R[r]);t=np.clip((g*5.2),0,4.6).astype(int);a=w.a;v.c[a]=rr[t[a]]
def orestes(v):
    """le visage de face, comme les vases le font pour l'egarement ; une Furie derriere lui"""
    fond(v,'rouges')
    def furie(w):
        w.T=(134,72,.8,.06);nuque(w,'jais','long');profil(w,'lune','or','jais',masc=0,sourcil=1.8,nez=(1,1));chignon(w,'jais',2,0)
        for a,b in(((-26,-40),(-46,-54)),((-4,-48),(-14,-70)),((16,-44),(24,-68)),((30,-26),(46,-44))): m=((a[0]+b[0])/2+6,(a[1]+b[1])/2);serpent(w,[a,m,b],7.4,'ecaille')
        w.T=None;w.f([(96,150),(110,134),(132,128),(176,132),(176,176),(96,176)],'noirci',14)
    ombre_de(v,furie,'fantome');epee(v,22,138,-.05,1,104);v.T=(80,88,.96,0);nuque(v,'ombre','court',0);visage(v,'cendre','gris','ombre',0,masc=.8,joue=0,sourcil=-1.3,epais=1.5,oeil=1.16,maigre=.7,lourd=.3)
    v.ton(v.ell(-13,6.4,8,2)|v.ell(13,6.4,8,2),'cendre',-.8)
    v.f([(-32,-2),(-28,-20),(-12,-30),(0,-27),(12,-30),(28,-20),(32,-2),(36,-16),(28,-40),(0,-50),(-28,-40),(-36,-16)],'ombre',12,amb=1.8)
    for i in range(9): x=-28+7*i;v.r([(x*.8,-44+.012*x*x),(x*1.04+2,-34+.012*x*x),(x*1.02-1,-22+.016*x*x+3*(i%2))],8,1.6,'ombre',3.5-.12*i,brins=1)
    v.T=None;buste(v,'chlamyde','sauge','bronze2',cx=80,y=138)
R['fantome']=hx('180808 3a1014 561a1c 782a26 9c4032')
def alcyoneus(v):
    """le Geant de Pergame, renverse, aile ; sa terre lui rend la vie"""
    teinte(v,'olive');[aile(v,84+e*30,112,e,1.4,'terre2',8,-1.85,.23) for e in(1,-1)]
    v.T=(86,86,1.1,.15);nuque(v,'roux2','court',1);[onde(v,(e*(30-3*(e<0)),-10+8*i),(e*(50-2*i),24+18*i),14,'roux2',4,1.4,3.2-.3*i,i+e) for i in(1,0) for e in(1,-1)]
    visage(v,'argile','vert','roux2',1,masc=1,joue=0,sourcil=-1.5,epais=2,larg=4,menton=2.6,oeil=1.06,levres=1.15);toupet(v,'roux2',1,8);v.T=None;epaules(v,'argile',88,142,1.15)
    v.f([(-4,176),(-4,158),(14,150),(34,156),(58,150),(84,158),(110,151),(136,157),(156,149),(172,156),(172,176)],'terre2',10,amb=2.4);[v.pli([(x,154),(x+5,162),(x+1,168)],'terre2',1.3,1.6) for x in(22,48,74,100,128,150)]
    for x,h in((12,22),(18,15),(40,17),(62,13),(104,14),(124,18),(148,22),(156,14)): [feuille(v,x,156,-math.pi/2+a,h,'vigne',4.6,3.4-a) for a in(-.5,.5,0)]
def sanglier(v,r='taureau'):
    v.f([(20,-22),(50,-20),(76,10),(80,60),(10,60),(6,30)],r,20,amb=2.2)
    for i in range(9): u=i/8;x,y=-6+66*u,-19-10*math.sin(u*2.6)+10*u;v.r([(x,y+8),(x+3,y-3),(x+9,y-13)],8,1.4,'cuivre',3.4-.1*i,brins=1)
    v.f([(-46,20),(-44,6),(-30,0),(-12,-12),(6,-22),(28,-18),(38,8),(28,36),(4,38),(-16,33),(-38,31)],r,18,amb=2.6,force=4.2);[v.pli([(14+7*i,-6+7*j),(17+7*i,2+7*j)],r,1.2,1.2) for i in range(4) for j in range(4)]
    v.f([(8,-16),(16,-38),(26,-26),(26,-12)],r,6,amb=3);v.d(-46,18,5,'roselle',2,1,9.6);[v.d(-47,18+e*3.6,1.4,'noirci',1,0,2) for e in(-1,1)]
    v.l([(-42,27),(-26,27),(-10,22)],Q,1.8);v.r([(-22,27),(-33,24),(-37,12),(-32,4)],7,1.6,'ivoir2',3.8);v.r([(-14,26),(-20,22),(-21,15)],5,1.4,'ivoir2',3.6);[v.pli([(-34+6*i,5-2*i),(-31+6*i,13-2*i)],r,1.2,1.2) for i in range(3)];oeil_b(v,-4,-3,3.8,3.2,'feu',r)
def meleager(v):
    """tete renversee a la Scopas, l'epieu et le sanglier de Calydon"""
    fond(v,'noires');lance(v,20,14);v.T=(104,76,.98,.09);nuque(v,'chatain','court',1);visage(v,'bronzee','brun','chatain',1,masc=1,joue=.2,sourcil=-.7,epais=1.4,larg=.6,menton=1,levres=1.1);boucles(v,'chatain',1,6.2);v.T=None;buste(v,'chlamyde','violine',cx=102,y=130)
    def s(w): w.T=(42,143,.74,0);sanglier(w)
    calque(v,s)
def chevre(v,r='sable'):
    v.f([(6,-12),(24,-4),(44,70),(0,70),(-2,20)],r,14,amb=2.2);[meche(v,(12+5*i,2+13*i),(8+7*i,20+15*i),10,r,3.4-.2*i,1 if i%2 else -1) for i in range(3)]
    v.r([(10,-14),(20,-42),(44,-46),(56,-26)],10,2.4,'terre2',2.6);v.f([(-39,22),(-36,10),(-20,0),(-8,-14),(6,-19),(17,-8),(15,10),(1,23),(-16,29),(-32,31)],r,14,amb=2.8);[v.r([(-22+6*i,27-2*i),(-24+6*i,40-2*i),(-19+6*i,52-5*i)],8,1.6,r,3.6-.3*i,brins=1) for i in range(3)]
    v.r([(2,-15),(6,-46),(32,-58),(50,-42)],12,2.6,'terre2',3.4);[v.pli([(-1+1.4*i,-23-7*i),(10+1.4*i,-22-6*i)],'terre2',1.2,1.5) for i in range(3)]
    v.f([(12,-8),(30,-7),(39,3),(28,6),(14,3)],r,5,amb=3);v.l([(-37,25),(-26,25),(-16,22)],Q,1.4);v.c[v.ell(-34,16,2.4,1.4,.4)]=C1('3a1c14');oeil_b(v,-5,-2,3.8,3.2,'orr',r,1)
def lion_(v,r='lion2',cr='cuivre'):
    for e,(l,n) in enumerate(((52,15),(40,13))):
        for i in range(n): a=-2.15+3.9*i/(n-1);c,s=math.cos(a),math.sin(a);v.r([(12+16*c,4+18*s),(12+(l*.7)*c-4*s,6+(l*.78)*s+4*c),(14+l*c,8+(l*1.12)*s)],16-3*e,3,cr,2.5+.7*e-.8*s*0-.05*i,brins=2)
    v.f([(8,16),(-8,30),(-26,38),(-35,42),(-36,51),(-24,57),(-4,51),(14,36)],r,10,amb=2.3);[v.r([(-28+9*i,52-2*i),(-28+10*i,62-3*i),(-22+10*i,70-6*i)],10,2,cr,3.3-.2*i,brins=1) for i in range(4)]
    v.pose(v.m([(-42,20),(-20,18),(2,18),(4,26),(-8,36),(-26,43),(-37,42)]),'sang',1.8,1,0);v.r([(-4,28),(-20,34),(-36,36)],10,6,'carmin',4,3,1)
    for x,y,l in((-34,43,13),(-24,40,7),(-15,37,7)): v.f([(x-3,y),(x+3,y-1),(x,y-l)],'ivoir2',2.4,False,amb=4.4,ombre=0)
    v.f([(12,-20),(10,-38),(22,-42),(32,-30),(28,-14)],r,8,amb=3);v.f([(16,-22),(16,-33),(24,-34),(26,-22)],'cuivre',5,cont=0,amb=1.6)
    v.f([(-50,10),(-50,-6),(-38,-12),(-22,-16),(-6,-27),(12,-26),(25,-12),(24,10),(8,25),(-8,21),(-26,24),(-42,23),(-49,18)],r,18,amb=2.7,force=4.4)
    for x,l in((-41,17),(-30,8),(-21,8),(-12,9)): v.f([(x-3,20.6),(x+3,20.4),(x,20+l)],'ivoir2',2.4,False,amb=4.4,ombre=0)
    v.f([(-54,-3),(-49,-10),(-39,-10),(-41,-2),(-48,4)],'taureau',4,amb=2.4);v.f([(-51,6),(-42,0),(-28,2),(-19,11),(-24,22),(-38,24),(-49,20)],'sable',9,amb=3,cont=3);[v.d(-44+7*i+3*(j%2),9+5*j,1,'taureau',2,0) for i in range(3) for j in range(2)];v.pli([(-30,-6),(-20,-1),(-18,6)],r,1.3,1.4);v.pli([(8,2),(10,12),(2,20)],r,1.3,1.3)
    oeil_b(v,-9,-5,5,4,'feu',r,ang=.2);v.r([(-22,-7),(-11,-15),(4,-10)],7,3,r,4.2,3)
def chimera(v):
    """lion devant, chevre au dos, serpent derriere : le bronze d'Arezzo"""
    fond(v,'rouges',(255,120,40))
    serpent(v,[(116,174),(146,156),(152,130),(138,106),(144,84),(157,70),(152,55),(138,54)],14,'ecaille')
    def c(w): w.T=(80,52,.8,0);chevre(w,'ivoir2')
    calque(v,c)
    def l(w): w.T=(66,108,.86,0);lion_(w)
    calque(v,l);halo(v,18,140,36,(255,160,60),.6)
    for a,b,w_,t in(((34,136),(4,166),16,1),((36,136),(-4,140),15,2.4),((36,138),(24,172),14,2.4),((36,135),(8,152),11,4.4)): m=((a[0]+b[0])/2+4,(a[1]+b[1])/2+5);v.r([a,m,b],w_*.7,2,'feu',t+.6,1 if t<4 else 0,ventre=1.1,bout=-.2)
def corbeau(v,x,y,k=1.):
    """le corbeau d'Apollon, blanc qui devient noir"""
    T=v.T;v.T=(x,y,k,0);v.r([(14,16),(24,32),(28,48)],14,9,'noirci',2.4,brins=2);v.f([(-11,-14),(-15,2),(-9,20),(6,27),(20,18),(17,2),(6,-10),(3,-20)],'noirci',13,amb=2.6)
    v.f([(-14,-20),(-12,-31),(-2,-35),(7,-28),(7,-14),(0,-6),(-10,-9)],'noirci',10,amb=3);v.f([(-12,-28),(-22,-27),(-30,-20),(-20,-20),(-12,-19)],'ombre',4,amb=2);v.l([(-27,-21.6),(-13,-23)],Q,1)
    for i in range(5): v.r([(1+2*i,-6+4*i),(12+3*i,4+5*i),(22+3*i,24+5*i)],8,2,'neige' if i in(0,1,2) else 'argentt' if i==3 else 'noirci',(4,3.6,2.4,3.4,2.8)[i],brins=1)
    for i in range(3): v.r([(-9+4*i,-6+2*i),(-9+4*i,4+2*i),(-6+4*i,10+2*i)],6,2,'neige' if i==1 else 'noirci',3.6,3)
    oeil_b(v,-7,-26,2.2,2.2,'orr','noirci')
    for e in(-3,5): v.r([(e,25),(e-1,34)],2.6,2,'terre2',3,ventre=0)
    v.T=T
def coronis(v):
    """la princesse au sakkos brode, et l'oiseau qui rapporte"""
    teinte(v,'rose');v.T=(100,82,1,0);nuque(v,'jais');profil(v,'rosee','gris','jais',masc=0,joue=.9,nez=(-.8,1.),oeil=1.05,levres=.95,lourd=.4,menton=-.5);chignon(v,'jais',2,0)
    v.f([(-20,-49),(4,-55),(26,-45),(40,-24),(50,0),(46,18),(32,22),(20,12),(10,-8),(-4,-26),(-18,-36)],'ivoir2',20,amb=2.6)
    P0,P1=[(-16,-44),(4,-36),(18,-14),(28,12)],[(-8,-52),(20,-46),(36,-20),(44,6)]
    for u,w,r in((-.12,5,'carmin'),(.5,2.4,'violine'),(.78,2.4,'carmin')): v.r([tuple(np.array(a)*(1-u)+np.array(b)*u) for a,b in zip(P0,P1)],w,w,r,3.3,3 if u>0 else 1,ventre=0)
    T=v.T;C=v.courbe([tuple(np.array(a)*.8+np.array(b)*.2) for a,b in zip(P0,P1)]);v.T=None;[v.d(C[i][0]+1,C[i][1],2.2,'azur',3.2,3) for i in range(5,len(C)-3,9)];v.T=T;v.d(47,20,3.6,'carmin',3)
    for a,b in(((-34,-34),(-41,-20)),((-26,-32),(-29,-14)),((-16,-26),(-19,-8)),((-7,-16),(-11,6))): meche(v,a,b,8,'jais',3.7,-1)
    v.T=None;buste(v,'himation','roselle','orr','laurier',cx=98,y=133);v.T=(100,82,1,0);pendant(v,0,17,'orr','raisin2');v.T=None;calque(v,lambda w:corbeau(w,147,143,.98),1)
def psyche(v):
    """ailes de papillon, et la lampe qui trahit"""
    teinte(v,'violet');halo(v,20,96,62,(255,190,90),.75)
    def ailes(w,dx,dy,t):
        for P,Z,r in(([(110,150),(126,118),(152,112),(164,128),(154,152),(134,162)],(146,134),'violine'),([(108,128),(108,84),(124,40),(148,14),(164,22),(166,54),(156,88),(134,118)],(142,58),'orange2')):
            P=[(x+dx,y+dy) for x,y in P];m=w.f(P,'noirci',10,amb=2.4);c=np.mean(P,0);w.f([(c[0]+(x-c[0])*.8,c[1]+(y-c[1])*.84) for x,y in P],r,14,amb=2.5+t,cont=0)
            for q in P[1:]: w.l([P[0],tuple((np.array(P[0])+np.array(q))/2+np.array([2,2])),q],R['noirci'][2],1.1)
            w.d(Z[0]+dx,Z[1]+dy,9 if r=='orange2' else 6,'noirci',2,0);w.d(Z[0]+dx,Z[1]+dy,6 if r=='orange2' else 4,'cyan' ,3.4,0)
            for a,b in zip(P[2:-1],P[3:]): [w.d(c[0]+(a[0]+(b[0]-a[0])*u-c[0])*.92,c[1]+(a[1]+(b[1]-a[1])*u-c[1])*.92,1.7,'neige',4,0) for u in(.2,.55,.9)]
    ailes(v,-16,8,-.8);ailes(v,0,0,.3);v.T=(98,82,.96,0);profil(v,'rosee','violet','chatain',masc=0,joue=1.1,nez=(-2.2,-1.),levres=.9,oeil=1.18,sourcil=-.9);chignon(v,'chatain');bandeau(v,'argentt',2,4);[v.d(x,y,2.4,'ivoir2',4) for x,y in((-34,-28),(-22,-30.6),(-9,-30),(4,-28))]
    v.T=None;buste(v,'chiton','lin2','orr',cx=95,y=132);lampe(v,28,126)
def lampe(v,x,y):
    flamme(v,x-15,y-3,28,9);v.f([(x-20,y-4),(x-9,y-4),(x-4,y-8),(x+12,y-7),(x+17,y+2),(x+10,y+12),(x-4,y+12),(x-12,y+4),(x-19,y+2)],'bronze2',10,amb=2.8,force=4.4);v.f(px.arc(x+20,y+1,7,8,0,359,3.4),'bronze2',3,False,amb=2.8);v.r([(x-3,y-8),(x+11,y-8)],3.6,3.6,'orr',3.4,ventre=0);v.d(x+4,y-11,2.6,'orr',3.4);v.r([(x-4,y+13),(x+10,y+13)],4,4,'orr',3,ventre=0);v.pli([(x-8,y+2),(x+3,y+4),(x+13,y+1)],'bronze2');main(v,x+3,y+26,'rosee',.95)
def crane(v,p):
    P=[(-37,-32),(-28,-43),(-8,-50),(12,-46),(27,-31),(32,-12),(27,8),(12,12),(2,-4)];m=v.m(P);v.pose(m,p,lisser(5.8+taches(v,[(-14,-38,16,9,.2,1.5),(28,-6,10,26,0,-1.8),(14,-20,14,12,0,-.4)]),m,8),1);return m
def chene(v,x,y,a,l):
    T=v.T;P=v.M([(x,y)])[0];v.T=(P[0],P[1],l/20*v.k(),a);v.f([(0,0),(3,-3),(4,-6),(7,-4),(9,-8),(12,-4),(15,-7),(17,-3),(22,0),(17,3),(15,7),(12,4),(9,8),(7,4),(4,6),(3,3)],'laurier',7,amb=3);v.pli([(1,0),(19,0)],'laurier',1,1.3);v.T=T
def tilleul(v,x,y,a,l):
    T=v.T;P=v.M([(x,y)])[0];v.T=(P[0],P[1],l/20*v.k(),a);v.f([(1,0),(-1,-5),(4,-9),(12,-7),(23,0),(12,7),(4,9),(-1,5)],'vigne',8,amb=3);v.pli([(1,0),(20,0)],'vigne',1,1.3);v.T=T
def baucis_philemon(v):
    """les deux vieux epoux face a face, le chene et le tilleul deja dans leurs cheveux, la coupe toujours pleine"""
    fond(v,'noires')
    def philemon(w):
        w.T=(125,82,.74,0);m=crane(w,'hale');profil(w,'hale','bleu','neige',nez=(2,1.8),sourcil=-.4,epais=1.7,age=1,lourd=1.2,maigre=.3);e=w.m([(-39,-31),(-28,-42),(-8,-49),(12,-45),(26,-30),(30,-12),(24,4),(12,-4),(-6,-24),(-26,-26)]);w.pose(e,'hale',lisser(5.9+taches(w,[(-14,-38,16,8,.2,1.5),(28,-6,10,26,0,-1.8),(-20,-24,16,3,0,-.5)]),e,8),0)
        w.f([(6,-14),(18,-22),(31,-14),(34,2),(27,16),(14,18),(9,4)],'neige',8,amb=2);rang(w,[(8,-10),(20,-16),(32,-10)],4,6,'neige');rang(w,[(14,4),(24,4),(33,2)],3,6,'neige');rang(w,[(15,15),(26,13)],2,6,'neige');barbe(w,'neige',2,-2)
        for x,y,a,l in((22,-22,-1.1,20),(14,-26,-1.9,24),(28,-14,-.3,18),(19,-26,-1.5,30)): chene(w,x,y,a,l)
        w.T=None;buste(w,'himation','terre2','orr','sauge',cx=122,y=121,l=.74)
    def baucis(w):
        w.T=(125,86,.72,0);nuque(w,'neige');profil(w,'argile','brun','gris',masc=0,nez=(.4,-1.4),sourcil=-.9,age=1,joue=1.1,lourd=1.3,levres=.7);chignon(w,'neige',2,0);voile(w,'ivoir2',2,'carmin')
        for x,y,a,l in((-8,-50,-2.2,20),(8,-55,-1.1,20),(-1,-53,-1.6,27),(16,-51,-.5,18)): tilleul(w,x,y,a,l)
        w.T=None;buste(w,'chiton','roselle','orr',cx=122,y=124,l=.74)
    calque(v,baucis,1);calque(v,philemon);v.f([(-4,154),(172,154),(172,174),(-4,174)],'bois2',6,False,amb=2.8);[v.pli([(0,y),(60,y+1),(168,y-1)],'bois2',1,1.2) for y in(159,164)];phiale(v,84,145,1.05)
def hippomenes(v):
    """le coureur aux trois pommes d'or"""
    teinte(v,'jade');v.T=(100,80,1,0);nuque(v,'blond','court',1);visage(v,'hale','brun','blond',.9,masc=.8,joue=.6,epais=1.2,sourire=2,levres=1.15,oeil=1.02,nez=1.2,larg=.4);boucles(v,'blond',1,6);v.r([(-31,-17),(-16,-27),(6,-30),(24,-23),(36,-8)],5.4,5.4,'carmin',3.6,ventre=0);v.r([(37,-6),(46,8),(42,24),(52,38)],6,4,'carmin',3.2,ventre=0);v.r([(36,-6),(40,12),(36,30)],6,4,'carmin',3.7,ventre=0)
    v.T=None;epaules(v,'hale',98,134);v.r([(64,176),(80,154),(112,142),(134,136)],15,15,'safran',3.2,brins=2,ventre=0);v.d(131,138,5,'bronze2',3);main(v,30,148,'hale',1.12);pomme(v,17,130,12.5);pomme(v,43,130,12.5);pomme(v,30,112,13)
def alcedo(v,x,y,k=1.):
    """martin-pecheur"""
    T=v.T;v.T=(x,y,k,0);v.r([(16,14),(26,22),(32,30)],10,5,'martin',2.8,brins=1);v.f([(-8,-14),(-14,2),(-8,17),(6,22),(18,14),(14,-2),(4,-16)],'orange2',12,amb=2.8)
    v.f([(-13,-20),(-9,-32),(4,-35),(13,-26),(11,-13),(0,-8),(-9,-11)],'martin',10,amb=3);v.f([(-12,-26),(-26,-22),(-38,-17),(-24,-17),(-11,-17)],'noirci',4,amb=2.6);v.l([(-34,-17.6),(-12,-20)],Q,1);v.f([(-10,-15),(-2,-17),(4,-11),(-3,-7)],'neige',4,amb=3.8,cont=3);v.f([(2,-21),(10,-22),(11,-15),(5,-15)],'orange2',3,amb=3.2,cont=3)
    for i in range(4): v.r([(3+2*i,-8+4*i),(13+3*i,2+4*i),(22+3*i,15+4*i)],7.4,2,'martin',4-.35*i,brins=1)
    [v.d(a,b,1,'martin',6,0) for a,b in((-3,-29),(3,-30),(8,-26),(0,-25))];oeil_b(v,-4,-22,2.3,2.4,'terre2','martin');v.T=T
def alcyone(v):
    """la reine des jours calmes : ses epaules se couvrent deja de plumes"""
    fond(v,'blanc');v.T=(98,80,1,0)
    for i in(3,2,1,0): onde(v,(28+2*i,-30+12*i),(62-3*i,-18+26*i),13,'chatain',4,1.5,3.5-.25*i,i*1.1)
    nuque(v,'chatain','court',1);visage(v,'ivoire','mer','chatain',1,oeil=1.06,levres=.92,sourcil=-1.4,lourd=1.1,joue=.8,larg=-.8);chignon(v,'chatain',1);bandeau(v,'martin',1,4.6);[feuille(v,31+2*i,-14+3*i,-.9+.35*i,24-2*i,'martin',7,4-.3*i) for i in range(4)]
    v.T=None;buste(v,'chiton','argentt','orr',cx=96,y=134)
    for j in(2,1,0):
        for i in range(6): feuille(v,104+10*i+5*(j%2),133+3*i*(i>1)+8*j,1.25+.06*i,17,'martin' if (i+2*j)%5 else 'orange2',9,3.6-.3*j)
    m=v.m([(-2,152),(12,146),(26,152),(40,147),(54,153),(66,150),(74,172),(-4,172)]);v.pose(m,'mer2',v.vol(m,8,amb=3));[v.pli([(0,158+5*i),(16,155+5*i),(32,160+5*i),(50,156+5*i),(64,160+5*i)],'mer2',1.3,-1.4) for i in range(2)];alcedo(v,34,128,1.05)
IDS='uranus themis epimetheus helios hecate erinyes cerberus scylla-charybdis perseus bellerophon pandora ariadne medea paris sisyphus harmonia polynices pelops orestes alcyoneus meleager chimera coronis psyche baucis-philemon hippomenes alcyone'.split()
D_=set('uranus epimetheus helios perseus medea polynices pelops coronis hippomenes meleager'.split()) # regardent a droite
T={i:(globals()[i.replace('-','_')],int(i in D_)) for i in IDS if i.replace('-','_') in globals()}
if __name__=='__main__': sortir(T,seul=sys.argv[1:])
