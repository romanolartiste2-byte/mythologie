"""quatrieme serie des portraits grecs (27). python3 dieux_4.py [id ...] : ecrit avatars et clins comme dieux.py.
Pieces ajoutees ici : voile de face, raie, couronnes, ailes, coupe, fiole, hydrie, tablette, buche, pelote, ruche, mouton, remparts."""
from tetes import *
from dieux import fleur,etoile
for _k,_c in {'eau':'0c3440 185868 2c8490 54b0b0 98dccc e4fcf0','nuit':'0e1230 1c2250 303a78 505ca0 8490c8 c8d0f0','ecorce':'2a180e 4a2c18 6e4826 94683a bc9458 e4c88c','bure':'2c2420 4a3c34 6c5a4c 8e7a66 b4a088 dcccb0','rouille':'3c140c 64240e 943c16 bc5c24 dc8840 f8bc74','creme':'8c7050 b49870 d8c094 f0e0b8 fcf4dc ffffff'}.items(): R[_k]=hx(Q+' '+_c)
# ---- cheveux et coiffes
def raie(v,r,base=3.6,bas=2,n=4):
    """cheveux de face, raie au milieu, bandeaux ondules vers les tempes"""
    v.f([(-33,bas),(-29,-12),(-21,-24),(-8,-31),(0,-33),(8,-31),(21,-24),(29,-12),(33,bas),(38,-14),(31,-40),(12,-53),(-12,-53),(-31,-40),(-38,-14)],r,16,amb=1.3)
    for e in(-1,1):
        for i in range(n): v.r([(e*1,-50+5.4*i),(e*(15-1*i),-47+6*i),(e*(27-1.2*i),-34+6*i),(e*(32-.7*i),-17+5*i),(e*(35-1.2*i),bas+2*i-2)],9,5,r,base-.22*i-(.3 if e>0 else 0),brins=2)
def voile_face(v,r,bord='orr',avant=0):
    """voile de face : le fond d'abord (avant=0), le bord apres les cheveux (avant=1)"""
    if not avant:
        v.f([(-70,100),(-60,58),(-46,22),(-45,-16),(-35,-46),(-14,-62),(14,-62),(35,-46),(45,-16),(46,22),(60,58),(70,100)],r,18,amb=1.5);return
    D=[(18,-61),(38,-46),(48,-16),(48,22),(62,60),(70,100),(34,100),(36,62),(36,22),(37,-12),(28,-36),(12,-48)]
    v.f([(0,-63)]+D+[(0,-50)]+[(-x,y) for x,y in D[::-1]],r,11,amb=2.7,lisse=False)
    for e in(-1,1):
        for i in range(3): v.pli([(e*(6+3*i),-60+3*i),(e*(33-1*i),-43+4*i),(e*(45-3*i),-10),(e*(45-3*i),22),(e*(60-8*i),92)],r,1.3,1.5)
        v.r([(0,-49),(e*13,-47),(e*28,-35),(e*37,-12),(e*36,22),(e*36,60),(e*34,98)],3.4,3.4,bord,3.5,0,ventre=0)
def royale(v,r='orr',vue=2,h=9,n=7,p='grenat'):
    """bandeau royal a pointes basses en feuilles"""
    T=v.T;P=bandeau(v,r,vue,6);C=v.courbe(P);v.T=None
    for i in range(n): q=C[int((i+.5)/n*(len(C)-1))];feuille(v,q[0],q[1]-2,-1.57+(.18 if vue==2 else .5*(i/(n-1)-.5)),h+4*(i%2),r,7,3.5)
    for i in range(n): q=C[int((i+.5)/n*(len(C)-1))];v.d(q[0],q[1],1.8,p if i%2 else 'ivoir2',3.4,0)
    v.T=T
def tours(v,vue=1,r='orr'):
    """couronne murale de la mere des dieux"""
    v.f([(-29,-24),(-31,-50),(-12,-57),(12,-58),(32,-46),(34,-18),(22,-29),(4,-36),(-14,-34)],r,16,amb=2.6)
    for x,y in((-28,-50),(-15,-56),(0,-59),(15,-57),(28,-49)): v.f([(x-5,y-7),(x-1.6,y-7),(x-1.6,y-4),(x+1.6,y-4),(x+1.6,y-7),(x+5,y-7),(x+5.4,y+15),(x-5.4,y+17)],r,5,False,amb=3);v.f([(x-1.7,y+13),(x-1.7,y+6),(x,y+3.6),(x+1.7,y+6),(x+1.7,y+13)],'ombre',2,False,cont=0,amb=1)
    v.r([(-30,-25),(-14,-34),(4,-36),(22,-29),(34,-17)],5,5,'bronze2',3.4,ventre=0)
def meches_front(v,r,n=6,vue=1,q=9):
    for i in range(n): v.r([(-27+8.4*i,-25-3*math.sin(i)),(-23+9*i,-28),(-21+9.8*i,-14+1.6*i)],q,3,r,3.7-.18*i,brins=1)
def court2(v,r,q=5,haut=1):
    """cheveux courts : rangs de petites boucles, profil"""
    v.f([(-41,-22),(-38,-38),(-22,-50),(2,-53),(23,-44),(35,-26),(35,-6),(26,13),(15,18),(8,8),(3,-8),(-8,-15),(-24,-22)],r,18,amb=1.7)
    criniere(v,(6,-32),[(-39,-24),(-31,-22),(-22,-20),(-13,-15),(-6,-8),(0,-3),(7,1),(12,9),(16,18),(24,17),(31,7),(35,-4),(36,-16),(33,-29),(26,-40),(16,-48),(4,-52),(-9,-52),(-21,-48),(-32,-41),(-39,-32)],q*1.75,r,((.6,1.),(.32,.8),(.12,.58),(.0,.36)))
# ---- attributs
def aile(v,x,y,k=1.,r='neige',r2=None,a0=-1.75,ouv=.95,n=8,e=1):
    """grande aile : trois rangs de plumes en eventail ; e=1 vers la droite"""
    T=v.T;v.T=(x,y,k,0)
    for j,(l,w) in enumerate(((78,13),(54,11.5),(32,10))):
        for i in range(n-1,-1,-1):
            a=a0+ouv*2*i/(n-1);L=l*(1-.045*i);c,d=math.cos(a)*e,math.sin(a);v.r([(c*6,d*6+2*i),(c*L*.55+5*d*e,d*L*.55-4),(c*L,d*L)],w*.75,w*.5,r if j!=1 else (r2 or r),3.5-.14*i+.2*j,3,1,ventre=.5,bout=.05)
    v.T=T
def coupe(v,x,y,k=1.,r='bronze2',liq=None):
    """kylix a deux anses"""
    T=v.T;v.T=(x,y,k,0)
    for e in(-1,1): v.r([(e*16,-3),(e*28,-8),(e*27,3),(e*14,8)],3.4,2.8,r,3.2,ventre=0)
    v.f([(-3,12),(3,12),(4,25),(13,30),(-13,30),(-4,25)],r,5,amb=2.7);v.f([(-21,-5),(21,-5),(17,8),(7,15),(-7,15),(-17,8)],r,12,amb=2.7);v.pose(v.ell(0,-5,21,5),r,3.8,1,0);v.pose(v.ell(0,-4.6,18,3.4),liq or 'grenat',2.6+v.loc()[0]*-.06,0)
    for i in range(6): v.l([(-13+5*i,3),(-10.6+5*i,0),(-8.4+5*i,3)],R[r][6],1,False)
    v.T=T
def fumee(v,x,y,r='vigne',h=44):
    halo(v,x,y-h*.4,h*.8,(150,220,110),.5);v.r([(x+3,y),(x-9,y-h*.22),(x+9,y-h*.48),(x-5,y-h*.74),(x+3,y-h)],9,1,r,3.4,3,1,ventre=.5,bout=-.2);v.r([(x-8,y),(x-14,y-h*.18),(x-7,y-h*.34),(x-13,y-h*.55)],5,1,r,4,3,ventre=.4,bout=-.2);v.r([(x+10,y),(x+13,y-h*.16),(x+9,y-h*.26),(x+15,y-h*.42)],5,1,r,4,3,ventre=.4,bout=-.2)
def fiole(v,x,y,k=1.,r='eau'):
    """aryballe de verre : la drogue de Cronos"""
    T=v.T;v.T=(x,y,k,0);v.d(0,8,15,r,2.8);v.f([(-4,-8),(-4,-17),(-9,-20),(-8,-24),(8,-24),(9,-20),(4,-17),(4,-8)],'orr',4,False,amb=2.8);v.r([(8,-21),(17,-14),(11,-2)],3,2.6,'orr',3.2,ventre=0);v.r([(-14.4,5),(0,9),(14.4,5)],3,3,'orr',3.6,0,ventre=0);v.ton(v.ell(-6,1,3,4,.5),r,2);v.T=T
def hydrie(v,x,y,k=1.):
    """hydrie de bronze des offrandes"""
    T=v.T;v.T=(x,y,k,0);v.r([(8,-24),(21,-22),(17,-5)],4,4,'bronze2',3,ventre=0);v.f([(-6,-14),(6,-14),(18,-4),(20,8),(13,26),(7,34),(10,39),(-10,39),(-7,34),(-13,26),(-20,8),(-18,-4)],'rouille',16,amb=2.6);v.f([(-5,-13),(-6,-24),(-11,-27),(-11,-31),(11,-31),(11,-27),(6,-24),(5,-13)],'ombre',6,False,amb=2.6)
    v.r([(-18.6,-2),(0,2),(18.6,-2)],3,3,'ombre',2,0,ventre=0);v.r([(-18,14),(0,18),(18,14)],3,3,'ombre',2,0,ventre=0);[v.l([(-14+6*i,11),(-14+6*i,6),(-10.6+6*i,6),(-10.6+6*i,9)],'2a1410',1.2,False) for i in range(5)]
    for e in(-1,1): v.r([(e*17,4),(e*25,1),(e*23,10),(e*17,11)],3.4,3,'ombre',2.8,ventre=0)
    v.T=T
def pelote(v,x,y,q=15,r='carmin'):
    v.d(x,y,q,r,2.7);T=v.T
    for a,s in((.5,.55),(.5,.0),(.5,-.55),(-.8,.5),(-.8,-.1),(2.1,.72)):
        c,d=math.cos(a),math.sin(a);v.T=(x,y,1,a);w=q*math.sqrt(1-s*s)*.93;v.pli([(-w,s*q),(0,s*q+q*.24),(w,s*q)],r,1.1,1.7)
    v.T=T
def tablette(v,x,y,k=1.,a=-.12):
    """la tablette pliee de Proetos : signes funestes graves dans la cire"""
    T=v.T;v.T=(x,y,k,a);v.f([(-20,-29),(-1,-25),(-1,27),(-20,31)],'bois2',5,False,amb=3.2);v.f([(1,-25),(20,-29),(20,31),(1,27)],'bois2',5,False,amb=2.5)
    for e in(-1,1):
        v.f([(e*4,-19),(e*16.6,-22),(e*16.6,24),(e*4,21)],'creme',4,False,amb=2.6);[v.l([(e*6,-13+7*i),(e*(14.6-3*(i%3==1)),-14.4+7.4*i)],'4a2414',1.2,False) for i in range(5)]
    for y_ in(-16,18): v.r([(-3,y_),(3,y_)],4,4,'orr',3.2,ventre=0)
    v.T=T
def buche(v,x,y,k=1.,a=-1.2):
    """le tison de Meleagre, a demi brule"""
    halo(v,x+14*math.cos(a)*k,y+20*math.sin(a)*k,48,(255,130,50),.7);T=v.T;v.T=(x,y,k,a)
    v.f([(-46,-9),(4,-10),(6,10),(-46,9)],'ecorce',10,False,amb=2.7);[v.pli([(-42,-5+5*i),(-20,-6+5.4*i),(2,-5+5*i)],'ecorce',1.3,1.7) for i in range(3)];v.f([(-40,-9),(-44,-18),(-35,-17),(-31,-9)],'ecorce',4,False,amb=3);v.d(-46,0,8.6,'creme',2.6,3,9);v.ton(v.ell(-46,0,5,6)&~v.ell(-46,0,3.6,4.6),'creme',-1.4)
    v.f([(2,-10),(20,-9),(34,-6),(38,0),(33,7),(18,9),(3,10),(7,3),(2,-3)],'ombre',8,False,amb=1.7)
    for P in([(4,-6),(10,-2),(6,4),(12,8)],[(14,-8),(18,0),(14,5)],[(24,-6),(27,1),(22,6)],[(32,-4),(33,2)]): v.l(P,'ff9430',1.6);v.l(P,'ffe08c',.8)
    v.T=T;c,d=math.cos(a),math.sin(a)
    for q,h,w in((16,24,8),(28,32,10),(36,26,7)): X,Y=x+c*q*k,y+d*q*k;[v.r([(X+s*w*.4,Y),(X+s*w+2,Y-h*f*.45),(X-s*3,Y-h*f)],w*f,1,'feu',b,g,ventre=1.1,bout=-.2) for s,f,b,g in((1,1,2.8,1),(-1,.75,3.4,1),(0,.6,4.8,0))]
def abeille(v,x,y,k=1.,a=0.):
    T=v.T;v.T=(x,y,k,a);[v.f([(0,-2),(e*3-2,-10),(e*7+2,-11),(e*5+3,-4)],'creme',3,amb=3.8) for e in(-1,1)];v.d(1,1,5.6,'safran',3.4,1,3.8);[v.l([(q,-2),(q+.4,4)],'2a1408',1.6,False) for q in(-1,2.6)];v.d(-5.4,0,2.8,'terre2',2.4);v.T=T
def ruche(v,x,y,k=1.):
    """ruche d'osier"""
    T=v.T;v.T=(x,y,k,0)
    for i in range(6): w=(24,25,24,21,16,9)[i];v.r([(-w,26-9*i),(0,29-9*i),(w,26-9*i)],10.5,10.5,'safran',3.1+.1*i,ventre=0);[v.l([(-w+3+q*6,30-9*i),(-w+6+q*6,24-9*i)],R['safran'][2],1,False) for q in range(int(w/3.1))]
    v.d(0,18,6,'ombre',1.2);v.T=T
def mouton(v,x,y,k=1.,r='neige',p='creme',corne=1):
    """tete de belier de trois quarts, tournee a gauche"""
    T=v.T;v.T=(x,y,k,0);v.f([(0,0),(20,-14),(38,0),(46,50),(2,50),(-6,24)],r,16,amb=2.)
    for j in range(5):
        for i in range(4): boucle(v,4+10*i+5*(j%2),46-9.6*j,6.4,r,1 if (i+j)%2 else -1,2.6-.2*i)
    v.f([(-6,-14),(6,-17),(14,-8),(10,6),(0,18),(-12,26),(-22,24),(-24,16),(-16,2)],p,11,amb=3.);v.l([(-23,18),(-19,19),(-17,22)],'3a1c14',1.2);v.l([(-22,23),(-14,22)],'3a1c14',1);v.f([(9,-8),(22,-10),(27,-3),(16,1)],p,5,amb=2.8)
    if v.ferme and 0: pass
    v.d(-4.6,-2.4,2.5,'ombre',1,0);v.c[v.ell(-5.2,-3.2,.9,.9)]=(255,255,255)
    for a,b in((-6,-17),(2,-21),(10,-18),(16,-12),(-1,-14),(7,-12)): boucle(v,a,b,5.6,r,1,3.2)
    if corne: v.r([(8,-15),(18,-24),(29,-17),(28,-3),(18,2),(13,-5),(18,-9)],9,3,'bronze2' if r=='orr' else 'ivoir2',3.2);[v.pli([(12+4*i,-24+2.2*abs(i-1)),(14+3*i,-15+2*abs(i-1))],'bronze2' if r=='orr' else 'ivoir2') for i in range(4)]
    v.T=T
def remparts(v,y=110,r='terre2',porte=(24,)):
    """murs crenelles dans le fond de la coupe"""
    D=np.hypot(XX-84,YY-84)<65
    def g(P,a): m=v.m(P,False)&D;v.pose(m,r,v.vol(m,9,amb=a,force=2.4),1,0)
    for i in range(12): g([(14+13*i,y-9),(21+13*i,y-9),(21+13*i,y+3),(14+13*i,y+3)],2.6)
    g([(8,y),(160,y),(160,168),(8,168)],2.5)
    for x in(34,134):
        g([(x-14,y-26),(x+14,y-26),(x+12,168),(x-12,168)],3);[g([(x-15+11*i,y-35),(x-8+11*i,y-35),(x-8+11*i,y-24),(x-15+11*i,y-24)],3) for i in range(3)]
    for j in range(7):
        im=v.m([(8,y+8*j+6),(160,y+8*j+6),(160,y+8*j+7),(8,y+8*j+7)],False)&D;v.ton(im,r,-1);[v.ton((np.abs(XX-(12+12*i+6*(j%2)))<.6)&(YY>y+8*j-1)&(YY<y+8*j+6)&D,r,-1) for i in range(13)]
def lange(v,x,y,k=1.,a=-.3):
    """la pierre emmaillotee que Rhea tend a Cronos"""
    T=v.T;v.T=(x,y,k,a);v.f([(-14,-24),(0,-32),(14,-24),(18,-4),(14,20),(4,32),(-6,32),(-15,18),(-18,-4)],'lin2',16,amb=3.1)
    v.f([(-10,-20),(0,-26),(10,-20),(11,-9),(0,-3),(-11,-9)],'roche',9,amb=2.9);v.pli([(-4,-20),(0,-15),(-2,-10)],'roche');v.pli([(5,-18),(6,-12)],'roche')
    for i in range(3): v.r([(-17+1.4*i,2+9*i),(0,8+9*i),(17-2*i,-1+9*i)],4,4,'azur',3.3,3,ventre=0);v.r([(-16+1.6*i,-1+9*i),(0,10+7*i),(16-2*i,4+9*i)],2.4,2.4,'lin2',4,3,ventre=0)
    v.T=T
def sceptre(v,x,y,aigle=1):
    baton(v,x,y+16,'orr',2.4)
    if aigle:
        for e in(-1,1): [v.r([(x+e*2,y+8+2*i),(x+e*11,y-3+4*i),(x+e*(17-2*i),y+4+7*i)],6,2,'orr',3.7-.3*i,brins=1) for i in range(3)]
        v.f([(x-5,y+2),(x+5,y+2),(x+4,y+17),(x-4,y+17)],'orr',5,amb=2.8);v.f([(x-9,y-2),(x-5,y-8),(x+3,y-7),(x+4,y+3),(x-4,y+3)],'orr',4,amb=3.2);v.f([(x-7,y-4),(x-13,y),(x-7,y+1)],'bronze2',2,amb=3);v.d(x-3.4,y-3,1,'ombre',1,0)
    v.d(x,y+20,4.6,'orr',2.8)
def epingle(v,x,y,x1,y1):
    """longue epingle d'or"""
    v.r([(x,y),(x1,y1)],3.8,1.4,'orr',3.6,ventre=0);d=np.array([x-x1,y-y1]);d=d/np.hypot(*d);v.d(x+d[0]*5,y+d[1]*5,6.4,'orr',2.8);v.d(x+d[0]*5-.6,y+d[1]*5-.6,2.6,'grenat',3.4);v.d(x-d[0]*4,y-d[1]*4,3,'orr',3)
# ---- les personnages
def rhea(v):
    fond(v,'noires');v.T=(97,80,1,0);nuque(v,'terre2','long',1);visage(v,'rosee','brun','terre2',1,masc=0,larg=1.4,menton=1.4,lourd=1.2,levres=1.05,sourcil=-.4,joue=1);chignon(v,'terre2',1);voile(v,'azur',1);tours(v)
    v.T=None;buste(v,'himation','lin2',r2='azur',cx=97,y=134);v.T=(97,80,1,0);collier(v,1,'orr');v.T=None;lange(v,33,122,1.05)
def mnemosyne(v):
    fond(v,'rouges');v.T=(101,84,1,-.05);nuque(v,'jais');profil(v,'ivoire','violet','jais',masc=0,nez=(.6,.7),joue=.7,lourd=1.6,oeil=.96,menton=.5,levres=.9);chignon(v,'jais');bandeau(v,'argentt',2,4)
    v.r([(4,-28),(16,-14),(26,6)],4,4,'argentt',3.2,ventre=0);voile(v,'nuit',2,'argentt');pendant(v,0,17,'argentt','azur');v.T=None;buste(v,'himation','nuit','argentt',r2='nuit',cx=99,y=134)
    for i in range(9): a=math.radians(128+i*17.6);etoile(v,84+54*math.cos(a),84+54*math.sin(a),7.4 if i%2 else 9)
def metis(v):
    fond(v,'mer');v.T=(94,80,1,.04)
    for i in range(5): onde(v,(28+5*i,-12),(24+14*i,84-7*i),13,'eau',5,2,3.2-.25*i,i)
    nuque(v,'eau','court',1);visage(v,'ivoire','mer','bleunuit',1,oeil=1.05,sourcil=.5,levres=.88,larg=-1,sourire=1.4,lourd=.8,menton=-1);chignon(v,'eau',1);bandeau(v,'ivoir2',1,3)
    for i in range(7): u=i/6;P=v.courbe([(-29,-20),(-16,-29),(6,-32),(24,-24),(36,-9)]);p=P[int(u*(len(P)-1))];T=v.T;v.T=None;v.d(p[0],p[1],3.6 if i!=2 else 1,'neige',3.2);v.T=T
    v.f([(-16,-30),(-24,-41),(-17,-50),(-8,-53),(2,-51),(8,-43),(1,-31),(-8,-27)],'roselle',10,amb=2.8);[v.pli([(-8,-30),(-8+d,-49+abs(d)*.4)],'roselle',1.2,1.7) for d in(-11,-5.5,0,5.5,11)]
    v.T=None;buste(v,'chiton','mer2',cx=94,y=134);v.T=(94,80,1,0);[onde(v,(32+3*i,-2),(20+11*i,68-7*i),8,'eau',3.4,1.9,3.8-.3*i,i,8,2,3) for i in range(2)];pendant(v,31,17,'orr','ivoir2');v.T=None;fiole(v,28,124,1.05,'vigne')
def hestia(v):
    fond(v,'noires');v.T=(92,84,1,0);voile_face(v,'creme');nuque(v,'chatain','court',0);visage(v,'rosee','brun','chatain',0,masc=0,lourd=1.4,larg=.6,menton=.6,sourire=.8,joue=1.1,sourcil=-.4,oeil=.96);raie(v,'chatain',3.6,4);voile_face(v,'creme','carmin',1)
    v.T=None;buste(v,'chiton','lin2','carmin',cx=92,y=140);foyer(v,27,138)
def foyer(v,x,y):
    flamme(v,x,y,44,17);v.f([(x-20,y-3),(x+20,y-3),(x+18,y+5),(x-18,y+5)],'lin2',4,False,amb=2.8);v.f([(x-15,y+5),(x+15,y+5),(x+15,172),(x-15,172)],'lin2',10,False,amb=2.6);v.f([(x-23,y-7),(x-17,y-9),(x-15,y-2),(x-21,y-1)],'orr',3,amb=3);v.f([(x+23,y-7),(x+17,y-9),(x+15,y-2),(x+21,y-1)],'orr',3,amb=3);[v.l([(x-11.5,y+q),(x+11.5,y+q)],'9c3820',1.4,False) for q in(9.5,22.5)];[v.l([(x-10+8*i,y+19.5),(x-10+8*i,y+12.5),(x-4+8*i,y+12.5),(x-4+8*i,y+17),(x-7+8*i,y+17)],'9c3820',1.3,False) for i in range(3)]
def muses(v):
    fond(v,'blanc');T=(135,55,.66,.04);v.T=T
    [onde(v,(28+5*i,-10),(26+8*i,70),13,'jais',4,1.8,3-.2*i,i) for i in range(3)];nuque(v,'jais','court',1);visage(v,'hale','brun','jais',1,joue=.6,larg=-.6,lourd=.8,sourcil=.3);chignon(v,'jais',1);bandeau(v,'orr',1,5.4);v.T=None;buste(v,'chiton','raisin2',cx=135,y=94,l=.8)
    v.T=(62,62,.68,0);nuque(v,'roux2');profil(v,'ivoire','vert','roux2',masc=0,joue=1,nez=(-1.4,-.5),oeil=1.06);chignon(v,'roux2');laurier(v,'vigne',2,14,7);v.T=None;buste(v,'chiton','azur',cx=58,y=99,l=.8)
    for a,b,r in((-4,84,'azur'),(100,172,'raisin2')): m=v.m([(a,126),(b,126),(b,174),(a,174)],False);v.pose(m,r,2.6,0);[v.pli([(a+9*i,126),(a+3+9*i,172)],r,1.4,1.5) for i in range(1,9)]
    v.T=(87,102,.77,0);nuque(v,'blond','long',1);visage(v,'rosee','bleu','blond',1,oeil=1.06,levres=.95,sourire=1,joue=1);chignon(v,'blond',1);[fleur(v,-26+13.4*i,-23-13*math.sin(i*.7)+2.2*i,6,'roselle' if i%2 else 'neige') for i in range(5)];pendant(v,31,17);v.T=None;buste(v,'chiton','carmin',cx=87,y=142,l=.84);v.T=(87,102,.77,0);collier(v,1,'orr');v.T=None;lyre(v,27,120,.86)
def typhon(v):
    fond(v,'rouges',(255,90,30));v.T=None;aile(v,122,134,1.2,'grenat','rouille',-1.42,.62,8);v.T=(98,84,1.,0)
    for i,P in enumerate([[(30,-20),(44,-34),(40,-50),(50,-62),(38,-68)],[(16,-36),(20,-54),(8,-62),(2,-72),(-10,-70)]]): serpent(v,P,10,('ecaille','vigne')[i%2])
    nuque(v,'grenat','court');profil(v,'cendre','braise','grenat',nez=(2.4,2.6),sourcil=2.4,epais=2,larg=6,menton=2,maigre=.6,rouge='grenat');barbe(v,'grenat',2,14,'ondes')
    toupet(v,'grenat',2,7);v.f([(-3,-2),(4,-20),(10,-28),(9,-8),(6,8),(0,14),(-4,9)],'cendre',5,amb=3.2);v.pli([(1,2),(5,-10),(8,-20)],'cendre')
    v.T=None;epaules(v,'cendre',98,136,1.05);v.T=None
    for i,P in enumerate([[(60,170),(50,146),(28,150),(16,130),(26,112),(16,100)],[(124,172),(128,150),(146,146),(150,128),(140,118)]]): serpent(v,P,12,('vigne','ecaille')[i])
def pegasus(v):
    fond(v,'mer');r='neige';
    for i in range(7): u=i/6;v.r([(96+34*u,34+70*u),(116+36*u,34+60*u),(120+40*u,62+58*u),(112+40*u,84+56*u)],13,3,'bleunuit',3.6-.12*i,brins=2)
    v.f([(80,52),(100,36),(122,62),(140,104),(156,172),(66,172),(70,140),(64,112)],r,30,amb=2.6,force=4.);[v.pli([(112+6*i,72+8*i),(120+5*i,110),(116+12*i,166)],r,1.4,1.2) for i in range(3)];v.pli([(84,116),(92,134),(84,166)],r,1.4,1.3)
    B=[(122,16),(134,20),(144,29),(152,41),(158,55),(162,71),(164,88),(165,106)]
    for i in range(7,-1,-1): x,y=B[i];v.r([(118+2*i,140-1*i),(112+5.4*i-6+3*i*.6,96+3.4*i),(x-5,y+26),(x,y)],10,8.5,'neige',3.9-.16*i,brins=1,ventre=.35,bout=.02)
    for i in range(6,-1,-1): v.r([(116+3*i,142),(113+6*i,112+2.4*i),(119+6.6*i,76+8*i)],9.6,7,'azur',4.3-.2*i,brins=1,ventre=.35,bout=.02)
    for i in range(5,-1,-1): v.r([(112+4*i,150),(110+6.4*i,132),(115+7.4*i,108+5.4*i)],10,7,'neige',4.1-.15*i,brins=1,ventre=.35,bout=.02)
    v.r([(108,96),(104,122),(112,146),(130,154),(150,152)],7,4,'neige',4.2,ventre=.2)
    v.f([(97,40),(104,20),(110,16),(113,34),(108,46)],r,5,amb=2.4)
    v.f([(84,40),(98,42),(110,56),(111,78),(103,96),(88,103),(74,106),(64,116),(54,125),(42,126),(32,119),(31,106),(40,92),(54,74),(68,52)],r,20,amb=3.1,force=4.)
    v.f([(82,44),(82,24),(87,16),(94,28),(96,42),(90,48)],r,6,amb=3.2);v.f([(85,40),(86,26),(88,23),(91,32),(91,41)],'roselle',4,cont=0,amb=2)
    v.f([(32,107),(39,99),(49,103),(53,113),(46,124),(38,125),(32,118)],'creme',9,cont=0,amb=2.9);v.f([(35,108),(40,104),(43,108),(40,113),(36,113)],'terre2',4,cont=0,amb=1);v.l([(34,119),(44,117),(54,112),(58,108)],'50505e',1.7);v.pli([(100,62),(107,78),(98,94),(84,98)],r,1.4,1.7);v.pli([(66,72),(58,88),(50,98)],r,1.2,1);v.pli([(74,62),(84,60),(90,66)],r,1.2,1.2)
    z=v.m([(69,70),(74,64),(82,65),(86,71),(79,75),(72,75)]);v.ton(v.ell(77,66,11,6),r,-1)
    if v.ferme: v.ton(z,r,-1);v.l([(68,70),(77,76),(87,71)],'1a1420',2)
    else: v.c[z]=C1('38507c');v.c[v.ell(76,70,3.2,4)&z]=C1('100c18');v.c[v.ell(74.6,67.6,1.4,1.4)]=(255,255,255);v.l([(67,71),(74,63),(82,64),(88,71)],'1a1420',2.2);v.l([(69,72),(77,76),(87,72)],'1a1420',1.2)
    G='orr';v.r([(43,95),(52,100),(59,108),(60,116)],4.6,4.6,G,3.5,ventre=0);v.r([(52,100),(74,90),(100,68),(104,54)],4,4,G,3.5,ventre=0);v.r([(75,46),(86,51),(98,53),(107,52)],4.6,4.6,G,3.6,ventre=0);v.r([(59,112),(84,134),(118,130),(150,146)],3.8,3.8,G,3.3,ventre=0);v.d(59,110,5,G,2.8);v.d(103,55,4.6,G,2.8);v.d(87,51,2.4,'azur',3.4)
    for i in range(4): v.r([(94+1*i,38+2*i),(82-2*i,34+3*i),(74-1*i,43+3*i),(64+1*i,52+3*i)],9,2.4,'bleunuit',4-.2*i,brins=1)
def polyphemus(v):
    fond(v,'noires');v.T=(97,84,1.06,0);nuque(v,'terre2','court',0);[onde(v,(e*30,-14),(e*42,56),13,'terre2',3,1.4,2.6-.3*(e>0),e) for e in(-1,1)]
    visage(v,'hale','vert','terre2',0,masc=1.6,larg=4,menton=3,joue=0,nez=1.5,epais=.01,rouge='carmin');oeil_unique(v,'hale','mer');barbe(v,'terre2',0,2)
    v.f([(-35,0),(-32,-22),(-15,-36),(0,-39),(15,-36),(32,-22),(35,0),(40,-14),(33,-40),(12,-54),(-12,-54),(-33,-40),(-40,-14)],'terre2',18,amb=1.3)
    B=[(5,-39),(13,-38),(22,-34),(30,-26),(36,-13),(38,3),(42,10),(45,-6),(43,-24),(35,-40),(23,-51),(9,-58)];criniere(v,(0,-46),B+[(-x,y) for x,y in B[::-1]],12.5,'terre2')
    v.T=None;epaules(v,'hale',97,142,1.1);v.T=(97,142,1.1,0);v.f([(18,50),(22,22),(30,0),(46,0),(66,14),(82,50)],'bure',12,amb=2.4);[boucle(v,28+11*i+4*(j%2),8+11*j,6.4,'bure',1 if i%2 else -1,2.4) for j in range(4) for i in range(5) if 8+11*j>3*i-4 ];v.T=None;mouton(v,31,124,.84)
def oeil_unique(v,p,col):
    """efface les deux yeux et ouvre celui du Cyclope a la racine du nez"""
    X,Y=v.loc();m=v.ell(-15,-4,17,15)|v.ell(15,-4,17,15)|v.ell(0,-10,16,14);m&=np.abs(X)<29.5+.05*Y
    t=5.7+taches(v,[(-4,-20,15,13,0,.8),(0,6,5,10,0,1.),(29,8,9,34,.05,-2.2),(17,13,8,5,-.4,.8),(-16,12,6,5,.4,.8),(-8,7,4,6,0,-.8),(8,7,4,6,0,-1.2)]);v.pose(m,p,t,0);pc=R[p]
    z=v.m([(-19,-6),(-11,-14.6),(0,-17.4),(11,-14.6),(19,-6),(10,.4),(0,2.6),(-10,.4)]);K=C1('1a0c0e');v.ton(v.ell(0,-7,24,14),p,-1)
    if v.ferme: v.ton(z,p,1);v.l([(-19,-6),(0,1.6),(19,-6)],K,2.4);v.l([(-15,-11),(0,-15),(15,-11)],pc[3],1.2)
    else: v.c[z]=C1('fffaf0');v.c[z&(Y<-12.4)]=C1('c8b4ac');iris_(v,0,-7.4,8.4,8.8,col,z);v.l([(-20,-5.6),(-11,-15),(0,-17.8),(11,-15),(20,-5.6)],K,2.8);v.l([(-18,-5),(-10,.6),(0,2.8),(10,.6),(18,-5)],pc[1],1.4)
    v.r([(-25,-13),(-12,-22),(0,-23.6),(12,-22),(25,-13)],6,4,'terre2',2.6,brins=1,ventre=0)
def theseus(v):
    fond(v,'noires');v.T=(102,81,1,0);profil(v,'bronzee','bleu','chatain',nez=(-.4,-.2),sourcil=.6,epais=1.1,menton=.6,larg=2,rouge='carmin',levres=1.1);court2(v,'chatain',5.4);bandeau(v,'carmin',2,4.4);[v.r([(33,-6),(42,4+5*i),(39+5*i,20)],4,3,'carmin',3.2) for i in range(2)]
    v.T=None;buste(v,'chlamyde','raisin2',cx=100,y=133);v.l([(28,130),(46,146),(36,156),(56,160),(70,150),(92,164)],'5a1010',3.4);v.l([(28,130),(46,146),(36,156),(56,160),(70,150),(92,164)],'e8503c',1.8);pelote(v,28,122,18)
    v.f([(20,22),(24,11),(28,22),(28.6,68),(19.4,68)],'argentt',4,False,amb=2.8);v.l([(24,16),(24,66)],'4a5a68',1,False);v.f([(12,68),(36,68),(36,73),(12,73)],'orr',3,False,amb=3);v.f([(21,73),(27,73),(27,84),(21,84)],'ivoir2',3,False,amb=3);v.d(24,87,4.4,'orr',3)
def hector(v):
    fond(v,'mer');remparts(v,92,'creme');v.T=(97,86,1,0);nuque(v,'terre2');profil(v,'hale','brun','terre2',nez=(.6,.8),sourcil=-.2,epais=1.4,larg=3,menton=1);barbe(v,'terre2',2,-5);casque_troyen(v);v.T=None;buste(v,'cuirasse','bronze2','argentt','carmin',cx=95,y=136)
def casque_troyen(v):
    """casque brillant d'Hector : calotte ouverte, couvre-joue releve, haut cimier de crin blanc et noir"""
    for i in range(21):
        u=i/20;a=math.radians(205+u*196);x,y=0+37*math.cos(a),-24+36*math.sin(a);v.r([(x,y),(x+14*math.cos(a+.05),y+15*math.sin(a+.05)),(x+25*math.cos(a+.32),y+24*math.sin(a+.32))],7.8,5,'neige' if i%4<2 else 'ombre',3.8-.8*u,brins=1)
    v.r([(0+37*math.cos(math.radians(a)),-24+37*math.sin(math.radians(a))) for a in range(202,400,16)],5,5,'azur',3.2,ventre=0)
    v.f([(-41,-23),(-39,-42),(-26,-55),(-4,-60),(16,-54),(31,-38),(36,-16),(40,10),(46,18),(36,20),(24,12),(14,6),(8,-8),(-4,-17),(-22,-21)],'bronze2',20,amb=2.7,force=5)
    v.f([(-46,-20),(-42,-34),(-26,-44),(-12,-42),(2,-30),(-8,-22),(-26,-23)],'orr',7,amb=2.7);v.r([(-46,-20),(-26,-23.4),(-4,-18),(8,-8),(15,6),(26,13),(38,20)],3.8,3.4,'orr',3.6,ventre=0)
    v.f([(2,-14),(12,-16),(18,-4),(15,14),(4,28),(-7,30),(-5,18),(1,8)],'bronze2',8,amb=2.9);v.r([(1,-10),(1,8),(-6,20),(-7,29),(4,27),(14,14)],2.2,2.2,'orr',3.8,0,ventre=0);v.d(9,-7,3.4,'orr',3)
    lierre(v,14,-34,3.5,17,'orr',.4);v.pli([(18,-30),(26,-20),(28,-6)],'bronze2',1.2)
def semele(v):
    fond(v,'vin',(255,220,140));T=None
    Z=[(20,8),(38,34),(28,37),(46,62),(33,65),(44,104),(18,68),(29,64),(12,42),(23,39),(8,14)];halo(v,28,56,60,(255,236,150),.75);v.f(Z,'feu',7,False,amb=4.2);v.l([(16,14),(30,36),(20,40),(37,63),(27,66),(37,88)],'fffce0',2,False)
    v.T=(97,82,1,-.1)
    for i in range(5): onde(v,(30+4*i,-10),(34+13*i,66-14*i),12,'chatain',5,1.8,3.4-.2*i,i)
    nuque(v,'chatain','court',1);visage(v,'rosee','vert','chatain',1,oeil=1.1,levres=.94,larg=-.6,sourcil=-1.1,joue=1.3,menton=-.6);chignon(v,'chatain',1);[v.r([(-29+0*i,-20-4*i),(-10,-34-5*i),(12,-34-5*i),(37,-12-7*i)],3,3,'orr',3.6,ventre=0) for i in(0,1)];pendant(v,31,17)
    v.T=None;buste(v,'chiton','rouille',cx=96,y=134);[[v.r([(x+s*w*.3,172),(x+s*w,172-h*f*.5),(x-s*2,172-h*f)],w*f,1,'feu',b,g,ventre=1.1,bout=-.2) for s,f,b,g in((1,1,2.8,1),(-1,.75,3.4,1),(0,.6,4.8,0))] for x,h,w in((20,44,12),(48,26,10),(142,32,12),(158,50,12),(120,20,9))]
def daedalus(v):
    fond(v,'blanc');aile(v,128,138,1.1,'creme','terre2',-1.9,.7,8);v.T=(98,80,1,0);v.f([(2,-24),(20,-32),(35,-22),(36,-4),(27,12),(14,20),(0,14)],'gris',18,amb=2.);profil(v,'argile','gris','gris',nez=(1.6,.4),sourcil=.1,epais=1.5,age=1,maigre=.7,lourd=.9)
    barbe(v,'gris',2,1)
    v.f([(4,-18),(16,-24),(33,-22),(35,-4),(27,14),(15,20),(8,8),(3,-6)],'gris',9,amb=1.8);v.pose(v.m([(-37,-36),(-16,-49),(2,-53),(14,-51),(26,-43),(34,-25),(14,-20),(2,-20),(-20,-24)]),'argile',lisser(6.1+taches(v,[(-16,-38,14,8,-.2,1),(18,-30,10,9,.4,-1.2)]),v.m([(-37,-36),(-16,-49),(2,-53),(14,-51),(26,-43),(34,-25),(14,-20),(2,-20),(-20,-24)]),8),0)
    rang(v,[(6,-14),(16,-19),(28,-22),(33,-14)],4,6.4,'gris');rang(v,[(8,-2),(18,-6),(32,-6)],4,6,'gris');rang(v,[(12,10),(22,8),(32,2)],3,6,'gris');rang(v,[(15,20),(24,16)],2,5.6,'gris');rang(v,[(-2,-9),(3,0)],2,4.6,'gris')
    v.r([(-41,-27),(-20,-31),(4,-28),(22,-18),(34,-6)],3.6,3.6,'bois2',3.2,ventre=0)
    v.T=None;epaules(v,'argile',98,136);T=v.T;v.T=(98,136,1,0);v.f([(-14,50),(-4,28),(20,8),(32,0),(46,2),(62,14),(78,50)],'lin2',12,amb=2.5);[v.pli([(34+3*i,3+2*i),(22+9*i,24),(4+15*i,48)],'lin2',1.4) for i in range(5)];v.r([(-34,2),(-20,24),(6,44)],6,6,'bois2',3.2,ventre=0);v.r([(30,-1),(40,16),(44,46)],6,6,'bois2',3.2,ventre=0);v.T=None
    # equerre et compas de bronze
    v.r([(26,64),(16,128)],6,2.4,'bronze2',3.4,ventre=0);v.r([(26,64),(41,126)],6,2.4,'bronze2',3,ventre=0);v.r([(20,103),(27,107),(35,102)],3,3,'orr',3.4,ventre=0);v.d(26,62,6,'orr',2.8)
def eurydice(v):
    fond(v,'rouges');v.T=(98,82,1,.05);nuque(v,'roux2');profil(v,'lune','mer','roux2',masc=0,joue=.4,nez=(-1.2,.2),sourcil=-1,lourd=1.4,levres=1.05,rouge='roselle');chignon(v,'roux2')
    for i in range(6): fleur(v,-37+12*i,-30-8*math.sin(i*.62)+1.8*i*(i>2),5.4,'neige','safran')
    voile(v,'argentt',2,'neige');v.T=None;buste(v,'chiton','lin2','argentt',cx=97,y=134);serpent(v,[(60,172),(34,160),(16,142),(34,126),(44,112),(28,100),(20,86),(32,76)],9,'vigne')
def agamemnon(v):
    fond(v,'vin');sceptre(v,24,30);v.T=(96,82,1.02,0);nuque(v,'terre2','court',0);[onde(v,(e*(31+2*i),-6),(e*(31+7*i),52-6*i),11,'terre2',2.4,1.4,2.9-.3*(e>0)-.2*i,i+e) for e in(-1,1) for i in(1,0)]
    visage(v,'hale','or','terre2',0,masc=1.2,larg=1.6,sourcil=1.9,epais=1.8,joue=0,age=1,lourd=1,menton=1,nez=1.2);barbe(v,'terre2',0,4,'ondes')
    for e in(-1,1): v.r([(e*2,22),(e*10,21),(e*19,25),(e*23,18)],5.4,1.6,'terre2',4 if e<0 else 3.5,3,1)
    toupet(v,'terre2',0,6);v.f([(-36,-14),(-37,-32),(-20,-45),(0,-50),(20,-45),(37,-32),(36,-14),(20,-27),(0,-32),(-20,-27)],'orr',8,amb=2.7,force=4.6)
    for x,y,q in((0,-41,5.4),(-14,-38,4.4),(14,-38,4.4),(-26,-31,3.8),(26,-31,3.8)): v.d(x,y,q,'orr',3);T=v.T;v.pli([(x+(q-1.6)*math.cos(a),y+(q-1.6)*math.sin(a)) for a in np.linspace(0,6,12)],'orr',1,1.6);v.T=T
    v.T=None;buste(v,'himation','grenat',r2='carmin',cx=96,y=138);v.T=(96,82,1.02,0)
def circe(v):
    fond(v,'noires');v.T=(96,82,1,0)
    for i in range(13): a=math.radians(188+i*14.5);v.f([(2+44*math.cos(a-.09),-10+44*math.sin(a-.09)),(2+(70 if i%2 else 60)*math.cos(a),-10+(70 if i%2 else 60)*math.sin(a)),(2+44*math.cos(a+.09),-10+44*math.sin(a+.09))],'orr',4,False,amb=3.2)
    for i in range(5): onde(v,(28+4*i,-14),(24+13*i,80-8*i),13,'blond',5,2.2,3.4-.25*i,i)
    nuque(v,'blond','court',1);visage(v,'doree','or','blond',1,oeil=1.08,sourcil=1.2,levres=1.08,lourd=1,sourire=1.6,joue=.8,rouge='grenat',epais=1.2);chignon(v,'blond',1);diademe(v,'orr',1,9,'raisin2')
    v.T=None;buste(v,'chiton','raisin2',cx=95,y=134);v.T=(96,82,1,0);[onde(v,(32+3*i,-2),(21+11*i,68-7*i),8,'blond',3.4,2,3.8-.3*i,i,8,2,3) for i in range(2)];collier(v,1,'orr','raisin2');v.T=None;fumee(v,29,112,'vigne',58);coupe(v,30,124,.98,'rouille','vigne');v.r([(8,166),(56,72)],3.4,2.2,'bois2',3.4,ventre=0);etoile(v,57,70,9)
def jocasta(v):
    fond(v,'noires');v.T=(101,82,1,0);nuque(v,'terre2');profil(v,'ivoire','gris','terre2',masc=0,joue=.5,nez=(1,1.2),age=0,sourcil=-.9,lourd=1,menton=1,levres=.9,rouge='grenat');chignon(v,'terre2');royale(v,'orr',2,9,7);voile(v,'grenat',2);pendant(v,0,17,'orr','grenat')
    v.T=None;buste(v,'chiton','pourpre',cx=99,y=134);epingle(v,16,82,40,146);epingle(v,38,76,30,146)
def eteocles(v):
    fond(v,'vin');remparts(v,100,'terre2');lance(v,25,10,'bronze2');v.T=(97,82,1,0);nuque(v,'jais','court',1);visage(v,'hale','vert','jais',1,masc=1,joue=0,sourcil=1.7,epais=1.3,larg=-.6,menton=.4,sourire=-.6)
    ombre_barbe(v,'jais');toupet(v,'jais',1,5.2);royale(v,'orr',1,7,7,'azur');v.T=None;buste(v,'cuirasse','argentt','orr','raisin2',cx=96,y=135)
def ombre_barbe(v,r,vue=1):
    """barbe courte et fine de jeune homme, trois quarts"""
    for e in(-1,1):
        P=[(28,14),(24,25),(16,34),(6,40),(-6,42)] if e>0 else [(-23,24),(-20,32),(-15,38),(-7,42)];rang(v,P,7 if e>0 else 4,3.7,r)
    rang(v,[(-14,38),(-9,39),(-3,38)],3,3,r);v.r([(-11,23),(-5,23.4),(1,29)],2.8,1.2,r,3.2,3);v.r([(-12,23),(-17,24),(-19.6,28)],2.6,1,r,3.2,3)
def atreus(v):
    fond(v,'rouges');v.T=(101,82,1,0);nuque(v,'gris','long');profil(v,'argile','braise','ombre',nez=(1.8,3),sourcil=2.2,epais=1.8,age=1,maigre=1,menton=1);barbe(v,'ombre',2,2);toupet(v,'ombre',2,5.6)
    for a,b in(((2,-8),(-2,16)),((8,-10),(6,14)),((-3,-14),(-6,4))): meche(v,a,b,7,'gris',3.6)
    v.f([(-43,-22),(-46,-44),(-34,-37),(-27,-55),(-16,-42),(0,-56),(9,-37),(26,-42),(25,-24),(35,-6),(20,-16),(0,-25),(-22,-28)],'orr',8,False,amb=2.6);[v.d(x,y,2.4,'grenat',3.2) for x,y in((-34,-31),(-16,-34),(2,-31),(18,-24))]
    v.T=None;buste(v,'himation','ombre',r2='grenat',cx=99,y=135);mouton(v,30,136,.86,'orr','safran')
def electra(v):
    fond(v,'blanc');v.T=(101,86,1,-.12);nuque(v,'chatain');profil(v,'ivoire','brun','chatain',masc=0,joue=.4,nez=(0,-.4),sourcil=-1.5,lourd=1.8,maigre=.4,levres=.9,oeil=1.);court2(v,'chatain',5.8);bandeau(v,'ombre',2,3.4)
    v.T=None;buste(v,'himation','ombre','argentt',r2='ombre',cx=99,y=134);hydrie(v,30,120,1.12);[v.r([(30+q*5,97),(30+q*13,106),(30+q*8,118),(30+q*13,134)],5,3,'carmin',3.4-.3*q,brins=1) for q in(-1,1)];v.r([(22,95),(30,97),(38,95)],5,5,'carmin',3.6,ventre=0);v.d(30,97,3.4,'carmin',3.4)
def porphyrion(v):
    fond(v,'rouges',(255,130,40));chene(v,24,70);v.T=(101,84,1.04,0);nuque(v,'rouille','long');profil(v,'bronzee','vert','rouille',nez=(1,2),sourcil=2.6,epais=2.2,larg=8,menton=3,lourd=.2,levres=1.1);barbe(v,'rouille',2,8);toupet(v,'rouille',2,7.6);royale(v,'bronze2',2,10,7,'feu')
    v.T=None;epaules(v,'bronzee',100,136,1.08);v.T=(100,136,1.08,0);v.f([(-30,50),(-6,30),(20,8),(34,-2),(48,2),(66,16),(78,50)],'lion2',13,amb=2.7);[v.pose(v.ell(x,y,3,2.4),'terre2',1.6,0) for x,y in((30,10),(42,12),(54,16),(22,20),(35,23),(48,27),(60,30),(12,30),(26,34),(40,38),(54,42),(4,42),(18,44),(66,42))];v.T=None
def chene(v,x,y):
    """chene en feu brandi par le Geant"""
    v.r([(x+10,172),(x+4,130),(x,y)],12,8,'ecorce',3,brins=2,ventre=0);v.r([(x+3,122),(x+16,104),(x+18,90)],6,4,'ecorce',3,ventre=0);flamme(v,x,y+4,52,17);flamme(v,x+18,92,26,9)
    for X,Y,a in((x-2,108,2.6),(x+6,134,.2),(x-1,124,3.4),(x+20,102,-.2),(x-4,84,3)): feuille_chene(v,X,Y,a)
def feuille_chene(v,x,y,a,l=17):
    T=v.T;v.T=(x,y,l/20,a);v.f([(0,0),(4,-5),(7,-4),(9,-8),(13,-5),(16,-6),(22,0),(16,6),(13,5),(9,8),(7,4),(4,5)],'laurier',6,False,amb=3);v.pli([(1,0),(18,0)],'laurier');v.T=T
def althaea(v):
    fond(v,'vin',(255,130,50));v.T=(97,82,1,.06);nuque(v,'rouille','court',1);visage(v,'rosee','gris','rouille',1,age=1,sourcil=-1.6,lourd=1.1,larg=1,menton=.8,levres=.96,joue=.5,maigre=.5);chignon(v,'rouille',1)
    v.f([(-22,-43),(-6,-55),(16,-57),(36,-46),(49,-28),(50,-8),(42,8),(35,8),(33,-10),(24,-26),(6,-36),(-12,-37)],'carmin',16,amb=2.6);[v.pli([(-16+7*i,-42-3*i),(12+7*i,-47+4*i),(42-2*i,-4+2*i)],'carmin',1.3,1.5) for i in range(4)];v.r([(-23,-41),(-10,-36),(8,-35),(25,-25),(34,-9),(36,8)],4,4,'orr',3.5,ventre=0);pendant(v,31,17)
    v.T=None;buste(v,'himation','safran',r2='carmin',cx=96,y=134);buche(v,30,124,1.,-1.32)
def iobates(v):
    fond(v,'mer');v.T=(107,84,1,0);nuque(v,'neige');profil(v,'bronzee','brun','neige',nez=(1.8,2.2),sourcil=-.3,epais=1.7,age=1,lourd=1.4);barbe(v,'neige',2,9)
    # bonnet lycien a fanons
    v.f([(4,-14),(20,-18),(34,-8),(40,16),(44,48),(28,52),(20,26),(8,10)],'pourpre',10,amb=2.4);[v.pli([(14+7*i,-10+3*i),(20+6*i,16),(26+5*i,46)],'pourpre',1.3) for i in range(3)]
    v.f([(-43,-20),(-42,-38),(-32,-54),(-24,-68),(-34,-74),(-38,-68),(-44,-72),(-38,-82),(-22,-82),(-8,-72),(16,-58),(32,-36),(37,-8),(20,-12),(-2,-19),(-24,-23)],'pourpre',18,amb=2.6,force=4.2);v.pli([(-28,-68),(-16,-58),(-14,-40)],'pourpre',1.4);v.pli([(-18,-74),(4,-56),(14,-30)],'pourpre',1.4)
    for x,y in((-28,-42),(-12,-44),(4,-40),(18,-32),(-18,-56),(0,-55)): v.d(x,y,2.4,'orr',3.4)
    v.r([(-44,-23),(-22,-27),(2,-22),(22,-13),(37,-7)],7.4,7.4,'orr',3.4,ventre=0);[v.d(-36+12*i,-25+1.4*i*i*.6,2,'azur',3.4,0) for i in range(6)]
    v.T=None;buste(v,'himation','azur',r2='pourpre',cx=105,y=138);tablette(v,28,126,.92)
def chiron(v):
    fond(v,'rouges')
    # corps de cheval derriere l'homme
    [v.r([(148,106+3*i),(162+i,92+6*i),(170-2*i,120),(158-1*i,150),(166-3*i,172)],13,5,'ombre',3.4-.3*i,brins=2) for i in range(3)];v.f([(80,172),(88,128),(106,106),(130,92),(149,97),(159,118),(157,150),(150,172)],'terre2',26,amb=2.9);[v.pli(P,'terre2',1.4,1.3) for P in([(126,106),(142,118),(146,142),(138,168)],[(112,120),(122,140),(118,170)])]
    v.T=(88,78,1,0);nuque(v,'gris','court',1);visage(v,'hale','bleu','gris',.9,masc=1.2,joue=0,age=1,sourcil=-.8,epais=1.5,lourd=1.2,larg=1,nez=1.2,sourire=.8);barbe(v,'gris',1,9,'ondes');toupet(v,'gris',1,6.4);laurier(v,'laurier',1,14)
    v.f([(30,8),(33,-5),(42,-18),(45,-7),(41,6),(34,12)],'terre2',6,amb=3);v.f([(35,3),(38,-5),(42,-10),(41.6,-3),(38.6,4)],'terre2',4,cont=0,amb=1.8)
    v.T=None;epaules(v,'hale',80,137,.9);v.r([(40,172),(28,120),(18,52)],5,3.4,'bois2',3.2,ventre=0)
    for i in range(9): y=50+11*i;x=17.4+.18*(y-50);[feuille(v,x,y+4,-1.57+e*.75,17,'vigne',6,3.5 if e<0 else 3) for e in(-1,1)]
    feuille(v,17,56,-1.7,18,'vigne',6,3.8)
def daphne(v):
    fond(v,'blanc');v.T=(95,84,1,-.06)
    for i in range(5): onde(v,(28+5*i,-10),(30+13*i,74-12*i),12,'chatain',5,1.8,3.2-.2*i,i)
    P=[(30,-22),(38,-30),(46,-20),(50,-6),(52,10),(56,24),(46,36),(60,40),(40,-12),(44,4),(66,28)]
    for i,(x,y) in enumerate(P): [feuille(v,x,y,-.5+.09*i+j*.75-.7,20,'laurier' if (i+j)%2 else 'vigne',7) for j in range(3)]
    nuque(v,'chatain','court',1);visage(v,'rosee','vert','chatain',1,oeil=1.12,levres=.9,larg=-1.4,sourcil=-.8,joue=1.2,menton=-1.4);chignon(v,'chatain',1)
    for i in range(9): u=i/8;x,y=-29+66*u,-24-18*math.sin(u*2.5)+18*u*u;[feuille(v,x,y,a+1.3*u,21-abs(i-4),'laurier' if (i+j)%2 else 'vigne',7.6,3.3) for j,a in enumerate((-2.7,-1.9,-1.2))]
    v.T=None;buste(v,'chiton','vigne','bois2',cx=94,y=136);T=(94,136,1,0)
    # l'ecorce monte le long du cou
    for x,y,x1,w in((124,140,126,11),(72,146,64,11),(116,120,121,10),(80,130,74,11),(108,132,110,10),(98,124,98,10),(89,136,86,10)): v.r([(x1,174),(x1*.7+x*.3+2,156),(x*.7+x1*.3-1,y+12),(x,y)],w,1.6,'ecorce',3.3-.012*(x-70),brins=2,ventre=.25)
    v.d(100,152,3,'terre2',1.6,3,4.4)
    # le bras devenu rameau
    v.r([(46,172),(36,140),(28,112),(24,84),(26,62)],13,3,'ecorce',3.2,brins=2,ventre=.1);v.r([(29,114),(17,98),(13,82)],5,2.4,'ecorce',3.2);v.r([(26,96),(38,84),(41,70)],5,2.4,'ecorce',3)
    for x,y,a in((26,64,-1.57),(26,68,-2.3),(26,68,-.8),(13,84,-1.7),(14,88,-2.6),(41,72,-1.4),(40,77,-.5),(24,84,-2.6),(30,120,-2.9),(34,132,-.3),(16,97,-.9),(37,86,-2.2)): feuille(v,x,y,a,17,'laurier' if int(x+y)%2 else 'vigne',6.6,3.4)
def alcestis(v):
    fond(v,'mer');v.T=(97,82,1,-.1);nuque(v,'blond','court',1);visage(v,'ivoire','bleu','blond',1,lourd=2.6,oeil=.86,sourcil=-.7,levres=.86,joue=.8,menton=.2,rouge='roselle');chignon(v,'blond',1);bandeau(v,'orr',1,3.4)
    # voile de noces rabattu, tenu devant l'epaule
    r='safran';v.f([(-30,-34),(-20,-50),(-2,-62),(22,-59),(41,-42),(49,-14),(50,22),(62,60),(70,104),(-8,104),(8,72),(26,48),(35,22),(35,-6),(26,-28),(8,-41),(-12,-42)],r,14,amb=2.7)
    for i in range(6): v.pli([(-10+5*i,-46-2.4*i+.4*i*i),(34+2.4*i,-24+1*i),(39+2*i,20),(24+8*i,60),(4+13*i,102)],r,1.4,1.6)
    v.r([(-30,-34),(-12,-41),(8,-40),(26,-27),(35,-6),(35,22),(26,48),(8,72),(-6,102)],4,4,'carmin',3.4,ventre=0)
    v.T=None;buste(v,'chiton','lin2',cx=96,y=136);v.T=(97,82,1,-.1);v.f([(28,40),(44,38),(66,60),(78,110),(-14,110),(-8,88),(10,70)],r,13,amb=2.5);[v.pli([(30+4*i,44+3*i),(18+12*i,72),(0+15*i,108)],r,1.4,1.6) for i in range(5)];v.r([(29,40),(12,69),(-6,88),(-13,108)],4,4,'carmin',3.4,ventre=0);v.T=None
    [etoile(v,x,y,q) for x,y,q in((30,62,9),(22,96,9),(42,34,9))]
def melampus(v):
    fond(v,'noires');v.T=(84,82,1,0);nuque(v,'roux2','court',0);visage(v,'hale','vert','roux2',0,masc=.8,joue=0,epais=1.2,sourcil=-.3,larg=-.6,sourire=1,oeil=1.06);barbe(v,'roux2',0,-11);toupet(v,'roux2',0,5.6);bandeau(v,'lin2',0,5)
    v.T=None;buste(v,'chlamyde','ecaille',cx=84,y=138)
    for e in(-1,1): X=lambda x:84+e*x;serpent(v,[(X(20),172),(X(38),150),(X(62),140),(X(66),120),(X(50),110),(X(48),98),(X(57),88),(X(52),76),(X(40),76)],10.6,'mer2' if e<0 else 'safran')
def aristaeus(v):
    fond(v,'noires');v.T=(97,80,1,0);nuque(v,'blond','court',1);visage(v,'bronzee','brun','blond',.95,masc=.7,joue=.5,epais=1.1,sourcil=-.4,larg=1.2,sourire=1.6,levres=1.1,menton=-.6);toupet(v,'blond',1,5.4)
    P=bandeau(v,'olive',1,2.4);C=v.courbe(P);T=v.T;v.T=None
    for i in range(9): u=(i+.3)/9;p=C[int(u*(len(C)-2))];[feuille(v,p[0],p[1],3.0+.9*u+e*.7,14,'olive' if e<0 else 'vigne',4.6,3.8) for e in(-1,1)];i%2 or v.d(p[0]+2,p[1]+3,2.9,'raisin2',2.6)
    v.T=None;buste(v,'chlamyde','bure','bronze2',cx=95,y=134);ruche(v,31,130,.98);[abeille(v,*a) for a in((18,70,1.45,.35),(40,42,1.25,-.35),(48,90,1.1,.2))]
D_=set('metis typhon daedalus circe atreus porphyrion althaea alcestis chiron hector'.split()) # regardent a droite
T={i:(globals()[i],int(i in D_)) for i in 'rhea mnemosyne metis hestia muses typhon pegasus polyphemus theseus hector semele daedalus eurydice agamemnon circe jocasta eteocles atreus electra porphyrion althaea iobates chiron daphne alcestis melampus aristaeus'.split()}
def petits_clins(ids):
    """copie des clins en 84 pixels (blocs de 2x2) dans clins-84/, au format des anciens clins"""
    import tetes;os.makedirs(tetes.OUT+'/clins-84',exist_ok=True)
    for i in ids:
        a=np.asarray(Image.open(f'{tetes.OUT}/clins/{i}.webp').convert('RGBA'));o=np.asarray(Image.open(f'{tetes.OUT}/avatars/{i}.webp').convert('RGB'));m=a[...,3:]>0
        b=lambda z:z.reshape(84,2,84,2,-1);p=b(np.where(m,a[...,:3],o).astype(float)).mean((1,3));q=b(m).any((1,3));Image.fromarray(np.dstack([np.where(q,p,0),q*255]).astype(np.uint8),'RGBA').save(f'{tetes.OUT}/clins-84/{i}.webp',lossless=True,method=6)
if __name__=='__main__': sortir(T,seul=sys.argv[1:]);petits_clins(sys.argv[1:] or T)
