"""premiere serie des portraits grecs (24). python3 dieux.py [id ...] : ecrit avatars et clins dans le dossier d'attente"""
from tetes import *
def zeus(v):
    fond(v,'noires');foudre(v,21,76,.95);v.T=(103,80,1,0);nuque(v,'neige','long')
    profil(v,'hale','or','neige',nez=(1,.6),sourcil=.7,epais=1.4);barbe(v,'neige',2,6);toupet(v,'neige',2,7);laurier(v,'orr');v.T=None;buste(v,'himation','lin2',r2='azur',cx=100,y=128)
def hera(v):
    fond(v,'vin');paon(v,27,44);v.T=(92,78,1,0);nuque(v,'chatain','long',1)
    visage(v,'ivoire','brun','chatain',1,sourcil=.5,lourd=1,menton=1);chignon(v,'chatain',1);diademe(v,'orr',1,20);voile(v,'pourpre',1);v.T=None;buste(v,'chiton','pourpre',cx=92,y=134);v.T=(92,78,1,0);collier(v,1,'ivoir2')
def poseidon(v):
    fond(v,'mer');trident(v,20,22);v.T=(102,80,1,0);nuque(v,'bleunuit','long')
    profil(v,'hale','mer','bleunuit',nez=(1.4,1),sourcil=1,epais=1.5);barbe(v,'bleunuit',2,8,'ondes')
    toupet(v,'bleunuit',2,7)
    bandeau(v,'orr',2,5.4);v.T=None;buste(v,'chlamyde','mer2',cx=98,y=130);v.T=(102,80,1,0)
    for i in range(3): onde(v,(18+6*i,8),(16+16*i,66-8*i),9,'bleunuit',3.4,1.4,3.4-.3*i,i)
def hades(v):
    fond(v,'rouges');cle(v,23,40);v.T=(92,84,1,0);nuque(v,'jais','court',0)
    for e in(-1,1): [onde(v,(e*(29+3*i),-6),(e*(30+7*i),58-6*i),11,'jais',2.6,1.5,3-.3*(e>0)-.2*i,i+e) for i in(1,0)]
    visage(v,'lune','violet','jais',0,masc=1,sourcil=1.2,epais=1.4,joue=0,maigre=.3,lourd=1,rouge='grenat');barbe(v,'jais',0,3);toupet(v,'jais',0,6.6)
    v.f([(-37,-20),(-35,-38),(-26,-32),(-22,-48),(-12,-39),(0,-56),(12,-39),(22,-48),(26,-32),(35,-38),(37,-20),(20,-29),(0,-33),(-20,-29)],'orr',7,False,amb=2.6);[v.d(x,y,2.6,'grenat' if x else 'raisin2',3) for x,y in((0,-39),(-19,-35),(19,-35))]
    v.T=None;buste(v,'himation','ombre',r2='pourpre',cx=90,y=136)
def athena(v):
    fond(v,'noires');v.T=(100,82,.98,0);nuque(v,'chatain','long');profil(v,'ivoire','gris','chatain',masc=0,joue=.8,sourcil=.4,nez=(-.6,0))
    for i in range(4): v.r([(-39+9*i,-25+3.4*i),(-33+9*i,-29+3*i),(-26+9*i,-19+4.4*i)],8,4.6,'chatain',3.6-.2*i,brins=1)
    masse(v,[(4,-14),(20,-16),(32,-6),(33,12),(22,22),(12,18),(9,4)],'chatain',[[(8,-14),(28,-8),(30,14)],[(6,-6),(12,4),(16,18)]]);casque(v,'orr','carmin',2,'bronze2');pendant(v,0,17)
    v.T=None;buste(v,'chiton','lin2',cx=98,y=132);egide(v);chouette(v,27,126,.9)
def egide(v):
    T=v.T;v.T=(98,132,1,0);v.f([(-52,16),(-32,5),(-23,16),(-6,27),(12,26),(27,10),(34,2),(54,14),(56,30),(40,36),(28,46),(-24,46),(-36,34),(-52,30)],'ecaille',12,amb=2)
    for j in range(4):
        for i in range(15): x=-50+7.4*i+3.7*(j%2);y=20+7*j-.2*abs(x)*(j<2)+(12*math.exp(-(x/22)**2)*(j<2));m=v.ell(x,y,4,4.4);v.ton(v.ell(x,y+1.6,3.6,3.8)&~v.ell(x,y-.2,3.4,3.6),'ecaille',-1.4);v.ton(v.ell(x-1,y-1,1.3,1.3),'ecaille',1)
    v.d(2,37,9,'orr',2.8);[v.d(2+e*3,35.6,1.3,'ombre',1,0) for e in(-1,1)];v.l([(-2,41),(2,42),(6,41)],'3a1408',1.2);v.r([(-23,14),(-6,26),(12,25),(27,9)],3.4,3.4,'orr',3.4,ventre=0);v.T=T
def apollo(v):
    fond(v,'blanc');lyre(v,27,92,1.02);v.T=(96,80,1,0);nuque(v,'blond','long',1);visage(v,'doree','bleu','blond',1,masc=.5,joue=.4,epais=.9);toupet(v,'blond',1,6.4);laurier(v,'laurier',1,15)
    v.T=None;buste(v,'chlamyde','safran',cx=94,y=132);v.T=(96,80,1,0)
    for i in range(3): onde(v,(31+3*i,-4+2*i),(20+11*i,62-6*i),8,'blond',3.4,1.7,3.6-.3*i,i,6,2,3)
def artemis(v):
    fond(v,'rouges');arc_(v,22,86,64,'argentt');v.T=None;carquois(v,146,96);v.T=(100,80,1,0);profil(v,'rosee','vert','roux2',masc=0,joue=.9,nez=(-1.4,-.3),sourcil=.6,oeil=1.02);chignon(v,'roux2');bandeau(v,'argentt',2,5)
    m=v.ell(-14,-49,12,12)&~v.ell(-14,-55,11.4,11.4);v.pose(m,'argentt',v.vol(m,4,amb=4),1);v.T=None;buste(v,'chlamyde','laurier','argentt',cx=98,y=132)
def aphrodite(v):
    fond(v,'mer');v.T=(94,78,1,0);nuque(v,'blond','long',1);visage(v,'ivoire','mer','blond',1,oeil=1.02,levres=.95,lourd=.5,sourire=.6);chignon(v,'blond',1)
    for i in range(7): u=i/6;fleur(v,-26+56*u,-27-14*math.sin(u*2.6)+16*u*u,5.6-.8*abs(u-.4),'neige' if i%2 else 'roselle')
    pendant(v,31,17,'orr','ivoir2');v.T=None;buste(v,'chiton','roselle',cx=94,y=133);v.T=(94,78,1,0);[onde(v,(32+3*i,-2),(20+10*i,66-7*i),8,'blond',3.2,1.7,3.6-.3*i,i,7,2,3) for i in range(2)];collier(v,1,'ivoir2');v.T=None;colombe(v,28,124,1.05)
R['roselle']=hx(Q+' 7c2038 b03c50 dc6474 f4949c ffc4c4 fff0ea')
def fleur(v,x,y,q,r='neige',c='orr'): [v.d(x+q*.62*math.cos(a),y+q*.62*math.sin(a),q*.52,r,3.2,3) for a in np.arange(5)*1.257-1.57];v.d(x,y,q*.34,c,3.6,0)
def ares(v):
    fond(v,'rouges');lance(v,24,8);v.T=(95,84,1,0);nuque(v,'jais','court',1);visage(v,'bronzee','braise','jais',1,masc=1,sourcil=2.2,epais=1.8,joue=0,larg=1,menton=1,oeil=.95)
    barbe(v,'jais',1,-9);casque(v,'bronze2','carmin',1,'orr');v.T=None;buste(v,'cuirasse','bronze2','orr',cx=95,y=136)
def hephaestus(v):
    fond(v,'rouges',(255,120,40));marteau(v,24,58);v.T=(104,82,1,0);nuque(v,'chatain');profil(v,'bronzee','braise','chatain',nez=(.6,1.2),epais=1.6,sourcil=.4,age=0,larg=4);barbe(v,'chatain',2,8,'ondes');v.f([(-8,-12),(6,-12),(10,2),(9,16),(20,20),(33,8),(35,-12),(20,-18)],'chatain',9,amb=1.8);rang(v,[(-6,-8),(8,-6),(20,-6),(32,-8)],5,5.4,'chatain');rang(v,[(12,8),(22,8),(32,2)],3,5.4,'chatain');rang(v,[(15,18),(24,16)],2,5,'chatain')
    pilos(v,'azur','bois2');v.T=None;epaules(v,'bronzee',100,136);T=v.T;v.T=(100,136,1,0);v.f([(16,50),(24,24),(32,2),(46,3),(62,14),(78,30),(80,50)],'terre2',12,amb=2.6);[v.pli([(36+3*i,4+2*i),(34+7*i,24),(28+11*i,48)],'terre2',1.4) for i in range(5)];v.d(37,6,5,'orr',2.6);v.T=T
def hermes(v):
    fond(v,'noires');caducee(v,25,24,'cyan');v.T=(94,84,.98,0);nuque(v,'chatain','court',1);visage(v,'hale','mer','chatain',.8,masc=1,joue=0,epais=1.1,sourire=1,larg=0)
    for i,(a,b) in enumerate([((34,-14),(37,22)),((29,-18),(31,14))]): onde(v,a,b,10-2*i,'chatain',2.6,1.2,2.6+.5*i,i)
    onde(v,(-28,-16),(-31,18),8,'chatain',2,1.2,3.2)
    for i in range(6): u=i/5;v.r([(-4+4*u-20*(1-u)+22*u,-28+2*u),(-24+48*u,-24),(-27+52*u,-15+6*abs(u-.4))],9,3,'chatain',3.7-.3*i*.5,brins=1)
    ailettes(v,31,-37,1,1.15);v.f([(-25,-26),(-22,-44),(-8,-55),(8,-56),(24,-46),(30,-26),(4,-33)],'orr',18,amb=2.4,force=4.4);v.pli([(2,-55),(0,-44),(1,-32)],'orr',1.4);v.r([(-25,-30),(2,-37),(30,-29)],6,6,'bronze2',3.6,ventre=0);v.f([(-46,-22),(-30,-31),(0,-35),(32,-31),(48,-20),(40,-17),(24,-23),(0,-27),(-24,-24),(-38,-19)],'orr',6,amb=2.8);ailettes(v,-25,-37,-1,1.15)
    v.T=None;buste(v,'chlamyde','azur',cx=92,y=132)
R['cyan']=hx(Q+' 0c5468 1690a4 36c8d4 7cecec c4fcf8 ffffff')
def dionysus(v):
    fond(v,'vin');v.T=(92,84,1,0);nuque(v,'jais','court',0)
    for e in(-1,1): [onde(v,(e*(27+4*i),-10),(e*(26+11*i),62-6*i),12,'jais',3,1.6,(3.2 if e<0 else 2.8)-.2*i,i+(e>0)*3) for i in(2,1,0)]
    visage(v,'rosee','violet','jais',0,masc=.4,lourd=1.2,sourire=1.4,joue=1.2,epais=.9,rouge='grenat')
    v.f([(-31,-8),(-27,-22),(-10,-31),(0,-29),(10,-31),(27,-22),(31,-8),(36,-22),(26,-46),(0,-55),(-26,-46),(-36,-22)],'jais',14,amb=1.6);[[v.r([(e*(1+6*i),-31+1.4*i*i*.7),(e*(6+6.6*i),-36+2*i),(e*(11+5.4*i),-26+1.5*i*i)],8,4,'jais',3.6-.2*i,brins=1) for i in range(3)] for e in(-1,1)]
    for i,(x,y,a) in enumerate([(-30,-24,2.5),(30,-24,.64),(-22,-36,-2.4),(22,-36,-.74),(-11,-43,-1.95),(11,-43,-1.19),(0,-42,-1.57)]): lierre(v,x,y+5,a,17,'vigne',.2*(i%2))
    for x,y in((-17,-33),(-4,-37),(6,-38),(17,-33),(-26,-23),(26,-23)): v.d(x,y,3.4,'raisin2',2.8)
    v.T=None;buste(v,'chiton','raisin2',cx=90,y=136);grappe(v,24,108)
def demeter(v):
    fond(v,'rouges');[epi(v,x,y,a) for x,y,a in((13,66,-.2),(38,66,.16),(26,52,0))];v.T=(100,80,1,0);profil(v,'rosee','vert','blond',masc=0,joue=.8,nez=(0,.3),menton=1,lourd=.8,age=0);chignon(v,'blond')
    for i in range(5): u=i/4;x,y=-40+52*u,-27-8*math.sin(u*2.4)+12*u*u;[feuille(v,x,y,a,17,'orr' if j!=1 else 'safran',6) for j,a in enumerate((-2.3,-1.7,-1.1))];v.d(x+4,y,2.8,'carmin',3)
    voile(v,'vigne',2);v.T=None;buste(v,'chiton','vigne',cx=98,y=132);v.T=(100,80,1,0);pendant(v,0,17)
def persephone(v):
    fond(v,'blanc');v.T=(94,80,1,0);nuque(v,'roux2','long',1);visage(v,'ivoire','vert','roux2',1,levres=.88,oeil=1.06,sourcil=-.3,rouge='grenat');chignon(v,'roux2',1);diademe(v,'argentt',1,12,'grenat')
    for x,y,q,r in((-24,-24,7,'pourpre'),(-13,-30,6,'neige'),(1,-31,7,'roselle'),(14,-27,6,'neige'),(25,-17,7,'pourpre')): fleur(v,x,y,q,r)
    v.T=None;buste(v,'chiton','ombre',cx=94,y=134);v.T=(94,80,1,0);[onde(v,(32+3*i,-2),(22+11*i,68-7*i),8,'roux2',3.4,1.7,3.6-.3*i,i,8,2,3) for i in range(2)];collier(v,1,'grenat');v.T=None;grenade(v,29,124,18)
def kronos(v):
    fond(v,'noires');harpe(v,22,112);v.T=(106,82,1,0);nuque(v,'gris');profil(v,'argile','brun','gris',nez=(1.6,2),sourcil=1.3,epais=1.6,age=1,maigre=.5,lourd=1);barbe(v,'gris',2,14,'ondes');toupet(v,'gris',2,5.8);voile(v,'raisin2');v.T=None;buste(v,'himation','raisin2',r2='raisin2',cx=102,y=134)
def gaia(v):
    fond(v,'noires');v.T=(90,82,1,0)
    for i in range(5): onde(v,(28+5*i,-10),(26+13*i,82-6*i),14,'chatain',4,1.8,3-.2*i,i)
    for i in range(3): onde(v,(-26-3*i,-12),(-34-12*i,76-6*i),12,'chatain',4,1.8,3.3-.2*i,i)
    nuque(v,'chatain','court',1);visage(v,'argile','vert','chatain',1,joue=.6,levres=1.1,larg=1.5,lourd=.9,menton=1);chignon(v,'chatain',1)
    for i in range(9): u=i/8;x,y=-30+66*u,-26-17*math.sin(u*2.5)+18*u*u;feuille(v,x,y,-2.6+1.9*u,19,'vigne' if i%2 else 'laurier',8,3.2)
    for x,y,r,q in((-22,-30,'grenat',5),(-14,-36,'raisin2',4.4),(-6,-39,'raisin2',4.4),(-10,-31,'raisin2',4.4),(6,-38,'safran',6),(18,-33,'grenat',5),(28,-24,'raisin2',4.4),(31,-16,'raisin2',4.4)): v.d(x,y,q,r,2.6)
    v.T=None;buste(v,'chiton','terre2',cx=90,y=136);v.T=(90,136,1,0)
    for x,y,a in((-52,20,-2),(-40,14,-1.2),(-26,18,-.4),(-10,30,-.2),(8,31,-.2),(24,20,-.9),(38,12,-1.4),(54,18,-.6)): lierre(v,x,y+6,a,15,'vigne')
def prometheus(v):
    fond(v,'rouges');ferule(v,25,66);v.T=(96,80,1,0);nuque(v,'chatain','court',1);visage(v,'hale','braise','chatain',1,masc=1,joue=0,sourcil=-.4,epais=1.3);barbe(v,'chatain',1,-3);toupet(v,'chatain',1,6.6);v.T=None;epaules(v,'hale',94,139)
    for i in range(9):
        x,y=52+11*i,153+7*math.sin(i/8*math.pi);v.f(px.arc(x,y,8,5.4,0,359,3) if i%2==0 else capsule((x-6,y),(x+6,y),2,2),'argentt',3,False,amb=2.6)
def medusa(v):
    fond(v,'noires');v.T=(84,88,1,0)
    for e in(-1,1): [v.r([(e*20,30+4*i),(e*(46+2*i),8+9*i),(e*(80-3*i),-16+15*i)],13,3,'orr',3.6-.3*i,brins=1) for i in(3,2,1,0)]
    S=[[(20,-34),(26,-46),(36,-54),(46,-50),(52,-58),(62,-58)],[(26,-22),(38,-32),(48,-32),(56,-24),(68,-28)],[(29,-6),(40,-13),(50,-10),(54,0),(68,0)],[(28,10),(40,10),(46,18),(44,30),(56,34)],[(22,24),(32,34),(34,46),(30,56),(42,60)],[(8,-40),(8,-54),(16,-62),(26,-62),(32,-70)]]
    nuque(v,'ecaille','court',0)
    for j in(5,0,1,2,3,4):
        for e in(-1,1): serpent(v,[(e*x+(2 if j%2 else -1)*(e>0),y+(3 if e>0 else 0)) for x,y in S[j]],9.4,('ecaille','vigne')[(j+(e>0))%2])
    visage(v,'gorgone','or','jais',vue=0,sourcil=1.7,larg=1.5,joue=0,epais=1.3,levres=1.05,rouge='grenat',lueur=('ff9c1c','ffe878'),lourd=.4)
    for e in(-1,1): v.f([(e*5.6,28.8),(e*8.6,28.4),(e*7.6,34.6)],'ivoir2',2,False,amb=4.4,ombre=0)
    for x,r in((-26,'vigne'),(26,'ecaille'),(-13,'ecaille'),(13,'vigne'),(0,'ecaille')): v.r([(x*1.12,-10-26*(1-abs(x)/30)**.6),(x*1.05+3,-24-14*(1-abs(x)/30)),(x*.8-3,-36-10*(1-abs(x)/30)),(x*.5+2,-50)],11,7,r,3.2,1,0);[v.pli([(x*1.05-4,-20-15*(1-abs(x)/30)-5*j),(x*1.05+4,-21-15*(1-abs(x)/30)-5*j)],r,1,1) for j in range(3)]
    v.T=None;buste(v,'chiton','orr','ecaille',cx=84,y=142)
def heracles(v):
    fond(v,'rouges');massue(v,22,46);v.T=(104,84,1,0);nuque(v,'chatain');profil(v,'bronzee','vert','chatain',nez=(0,.6),epais=1.6,sourcil=.8,larg=6,menton=1);barbe(v,'chatain',2,-1);lion(v);v.T=None;epaules(v,'bronzee',100,131,1.04)
    for a in([(120,120),(108,138),(92,148),(84,150)],[(66,136),(74,146),(86,150),(94,152)]): v.r(a,15,10,'lion2',3.2,brins=2)
    v.d(88,150,8,'lion2',3);[v.r([(80+5*i,155),(79+5*i,163),(82+5*i,168)],3.4,1,'ivoir2',4) for i in range(4)]
def lion(v):
    """depouille du lion de Nemee : la gueule sert de casque (monnaies d'Alexandre)"""
    for i in range(12): u=i/11;a=-1.9+2.75*u;x,y=2+27*math.cos(a),-20+29*math.sin(a)+14*u;v.r([(x,y),(x+15*math.cos(a),y+15*math.sin(a)+5),(x+22*math.cos(a+.35),y+25*math.sin(a+.35)+6)],14,3,'roux2',3.3-.8*u,brins=2)
    v.r([(16,-8),(26,16),(20,40),(10,54)],24,16,'lion2',2.8,brins=3)
    v.f([(-52,-24),(-57,-33),(-54,-44),(-42,-50),(-30,-52),(-18,-62),(4,-62),(20,-50),(28,-30),(26,-8),(16,6),(6,4),(2,-10),(-10,-18),(-26,-22),(-40,-22)],'lion2',18,amb=2.8)
    v.f([(-58,-37),(-55,-45),(-47,-46),(-46,-40),(-52,-35)],'taureau',5,amb=2.4);v.pli([(-51,-33),(-44,-32),(-38,-37),(-36,-44)],'lion2',1.4)
    v.f([(-35,-47),(-24,-51),(-14,-46),(-22,-41),(-31,-42)],'roux2',5,amb=1.2);v.d(-25,-45.6,3.4,'feu',4,0);v.c[v.ell(-25,-45.6,1.1,2.4)]=C1('140a0c');v.r([(-37,-49),(-25,-54.6),(-12,-48)],4.4,2,'lion2',2.4)
    v.f([(2,-50),(0,-62),(8,-70),(17,-64),(18,-52),(10,-46)],'lion2',7,amb=3);v.f([(6,-53),(6,-61),(11,-64),(14,-57),(11,-51)],'roux2',5,cont=0,amb=1.4)
    v.r([(-52,-24),(-40,-21),(-26,-21),(-10,-17),(2,-9),(8,4)],4,4,'carmin',2.2,ventre=0)
    for x,y,l in((-49,-22,13),(-42,-20,7),(-36,-20,7),(-29,-20,9),(-22,-19,7),(-15,-17,7)): v.f([(x-2.8,y-2),(x+2.8,y-2),(x+.4,y+l)],'ivoir2',3,False,amb=4)
def achilles(v):
    fond(v,'mer');lance(v,23,6);v.T=(95,84,1,0);nuque(v,'blond','long',1);visage(v,'hale','bleu','blond',1,masc=1,joue=0,sourcil=1.3,epais=1.3,larg=1,menton=1.5,oeil=.96);[v.r([(-26+8*i,-24-3*math.sin(i)),(-22+9*i,-27),(-19+9.6*i,-15+1.6*i)],9,3,'blond',3.8-.2*i,brins=1) for i in range(6)];casque(v,'orr','azur',1,'argentt');v.T=None;buste(v,'cuirasse','argentt','orr','azur',cx=95,y=136);v.T=(95,84,1,0);[onde(v,(31+4*i,4),(22+11*i,58-6*i),8.4,'blond',3.2,1.4,3.6-.3*i,i,6,2,3) for i in range(2)];v.T=None;soleil(v,97,160)
def soleil(v,x,y): [v.f([(x+9*math.cos(a-.2),y+9*math.sin(a-.2)),(x+17*math.cos(a),y+17*math.sin(a)),(x+9*math.cos(a+.2),y+9*math.sin(a+.2))],'orr',3,False,amb=3) for a in np.arange(12)*math.pi/6];v.d(x,y,7,'orr',2.8)
def odysseus(v):
    fond(v,'mer');arc_(v,24,88,68,'bois2');v.T=(103,84,1,0);nuque(v,'roux2');profil(v,'hale','mer','roux2',nez=(.8,.2),epais=1.3,sourcil=.2,lourd=.5);barbe(v,'roux2',2,0);v.f([(-8,-12),(6,-12),(10,2),(9,16),(20,20),(33,8),(35,-12),(20,-18)],'roux2',9,amb=1.8);rang(v,[(-34,-20),(-22,-17),(-10,-11)],4,4.6,'roux2');rang(v,[(-6,-6),(8,-6),(20,-6),(32,-8)],5,5.6,'roux2');rang(v,[(12,8),(22,8),(32,2)],3,5.6,'roux2');rang(v,[(14,18),(24,16)],2,5,'roux2')
    pilos(v,'ivoir2','olive');v.T=None;buste(v,'chlamyde','olive',cx=99,y=132)
def helen(v):
    fond(v,'vin');v.T=(96,82,1.04,0);profil(v,'ivoire','bleu','blond',masc=0,joue=1.1,nez=(-1.8,-.6),levres=1.2,oeil=1.1,sourcil=-.3);chignon(v,'blond');diademe(v,'orr',2,8,'azur');pendant(v,0,17,'orr','azur')
    v.T=None;buste(v,'chiton','pourpre',cx=94,y=134);v.T=(96,82,1.04,0);v.r([(20,14),(30,34),(22,54),(28,74)],10,5,'blond',3.4,brins=2);v.T=None;etoile(v,30,56,11);etoile(v,148,40,7);etoile(v,20,96,6)
def etoile(v,x,y,q):
    """astre a huit rais : Helene, soeur des Dioscures"""
    for a in np.arange(8)*math.pi/4: l=q if int(round(a/(math.pi/4)))%2==0 else q*.6;v.f([(x+q*.2*math.cos(a-1.2),y+q*.2*math.sin(a-1.2)),(x+l*math.cos(a),y+l*math.sin(a)),(x+q*.2*math.cos(a+1.2),y+q*.2*math.sin(a+1.2))],'orr',2,False,cont=0,amb=4)
def minotaur(v):
    fond(v,'noires');v.T=None;epaules(v,'argile',104,128,1.1);v.T=(98,80,1,0);r='taureau'
    v.r([(20,-26),(50,-34),(58,-54),(48,-72)],17,2.6,'ivoir2',2.8,brins=0)
    v.f([(-8,-34),(20,-40),(42,-20),(52,8),(58,50),(40,70),(4,66),(-6,44),(-4,10)],r,26,amb=2.2);[v.pli([(14+9*i,-6+4*i),(18+9*i,24),(8+11*i,58)],r,1.6) for i in range(4)]
    v.f([(26,-18),(44,-26),(58,-20),(50,-8),(34,-6)],r,7,amb=2.8);v.f([(34,-16),(46,-20),(52,-17),(42,-11)],'roselle',5,cont=0,amb=1.4)
    v.f([(-20,-38),(4,-43),(25,-32),(31,-6),(25,20),(8,36),(-12,44),(-34,47),(-49,42),(-55,30),(-52,16),(-44,4),(-37,-10),(-33,-26)],r,24,amb=2.6,force=4.2)
    v.f([(-51,12),(-40,8),(-29,14),(-24,28),(-27,41),(-40,49),(-52,45),(-58,32),(-57,20)],'terre2',12,amb=2);v.f([(-53,18),(-46,14),(-41,18),(-44,24),(-51,24)],'ombre',4,amb=1);v.pli([(-55,37),(-42,39),(-28,34),(-16,26)],'terre2',1.4,1.8);v.l([(-28,35),(-10,26)],R[r][1],1.6);v.f([(-56,26),(-60,34),(-57,43),(-50,43),(-47,37),(-50,36),(-53,38.6),(-56,34),(-53,27)],'orr',3,False,amb=3)
    [v.r([(-22+7*i,38-2*i),(-24+7*i,50-2*i),(-19+7*i,58-3*i)],8,2,r,2.6-.1*i,3,1) for i in range(5)]
    z=v.m([(-24,-4),(-14,-9),(-3,-3),(-12,2)]);v.c[z]=C1('ffe8b0')
    if v.ferme: v.c[z]=np.array(R[r])[3];v.l([(-24,-2),(-13,2),(-3,-2)],'140a0c',1.8)
    else: iris_(v,-15,-3.4,4,4.8,'braise',z);v.l([(-25,-3.4),(-14,-9.4),(-2,-3)],'140a0c',2.2);v.l([(-24,-3),(-12,2.6),(-3,-2.4)],'140a0c',1.2)
    v.r([(-34,-5),(-22,-14),(-4,-16),(8,-8)],9,4,r,3.4,1,1);[v.pli([(-40+3*i,-1+5*i),(-31+3*i,2+5*i),(-22+3*i,1+5*i)],r,1.2,1.3) for i in range(3)];v.pli([(8,6),(4,20),(-8,30)],r,1.4,1.2)
    v.r([(-12,-34),(-34,-36),(-54,-48),(-56,-70)],19,2.6,'ivoir2',3.1);[v.pli([(-22-6*i,-44-2*i),(-24-6*i,-30-2*i)],'ivoir2',1.2,1.2) for i in range(3)];v.r([(-20,-28),(-15,-37),(-10,-45)],6,6,'bronze2',3,ventre=0)
    criniere(v,(4,-46),[(-30,-20),(-22,-15),(-12,-18),(-2,-18),(8,-14),(20,-10),(30,-14),(34,-28),(24,-46),(8,-54),(-10,-50)],12,r,base=2.9)
def tiresias(v):
    fond(v,'vin');baton(v,24,16,'bois2',3,x1=30);v.r([(24,20),(18,8),(28,4),(33,13)],6,4,'bois2',3.2,ventre=0);serpent(v,[(33,140),(18,122),(38,104),(20,86),(34,68)],7,'vigne');v.T=(106,82,1,0);nuque(v,'neige','long')
    profil(v,'argile','blanc','neige',nez=(1,1),sourcil=-.6,epais=1.4,age=1,maigre=.6,vide=1,lourd=1.4,oeil=.94);barbe(v,'neige',2,16,'ondes')
    toupet(v,'neige',2,6.8);bandeau(v,'carmin',2,6);v.r([(30,-4),(40,14),(36,40),(42,60)],5,5,'carmin',3.2,ventre=0);voile(v,'lin2') if 0 else None;v.T=None;buste(v,'himation','lin2',r2='terre2',cx=102,y=134)
D_=set('poseidon artemis odysseus helen athena'.split()) # regardent a droite
T={i:(globals()[i],int(i in D_)) for i in 'zeus hera poseidon hades athena apollo artemis aphrodite ares hephaestus hermes dionysus demeter persephone kronos gaia prometheus medusa heracles achilles odysseus helen minotaur tiresias'.split()}
if __name__=='__main__': sortir(T,seul=sys.argv[1:])
