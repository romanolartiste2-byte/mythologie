"""troisieme lot nordique : 28 portraits (dieux mineurs, geants, betes, heros des sagas), meme style que lot1 (voir tetes.py).
python3 lot3.py [id ...] -> avatars/, clins/ et une vue agrandie ; sans argument, tout + la planche avant/apres"""
import sys;sys.dont_write_bytecode=True
import lot1
from lot1 import *
from tetes import _i,_j
MIENS=[]
def P3(i,t,**k): MIENS.append(i);return portrait(i,t,**k)
R.update(crin=hx('090a10 262c38 485262 727e90 a0acb8 ccd6dc f6fafa'),aigle=hx('0a0506 24120e 442416 6c3e20 98602c c48c48 f0c880'),ecureuil=hx('0c0504 3a120a 6e2410 a43e16 d4641e f09440 ffcc84'),
 follet=hx('02100e 063c38 0c7468 22b498 6ce8c0 b8fce0 ffffff'),greve=hx('06100e 142c2a 28504a 447468 6c9c88 9cc4a8 d8ecd0'),fauve=hx('0a0605 2a180e 503018 7c4e26 aa763c d4a464 f8dca4'),bitume=hx('050408 14121a 24222e 3a3846 565666 7e808e b8bcc4'),
 pierreux=hx('08080c 20242c 3a424c 586470 7e8c94 a8b6b8 dce4e0'),bouleau=hx('0c0a0c 34302e 5e5650 8c8278 b8ae9e dcd4c2 fffaf0'))
# ---------------------------------------------------------------- aides du lot
def rep(x,y,k=1.,q=1,a=0.):
    """repere local : k echelle, q miroir, a rotation (radians)"""
    c,z=math.cos(a),math.sin(a);return lambda P:[(x+k*q*(u*c-v*z),y+k*(u*z+v*c)) for u,v in P]
def flammes(s,x0,x1,y,h,r='lave',n=8,ton=3.6,g=1):
    e=np.random.default_rng(g)
    for i in range(n):
        x=x0+(x1-x0)*i/max(1,n-1);l=h*(.6+.4*e.random());d=(-1)**i;meche(s,(x,y),(x+d*5,y-l*.5),(x+d*1.5,y-l),(x1-x0)/n*1.5+2,1,r,ton)
        meche(s,(x,y),(x+d*3,y-l*.3),(x+d,y-l*.55),(x1-x0)/n*.7+1,1,r,ton+1.6,0)
def rune(s,x,y,col):
    fente(s,[(x,y),(x,y+6)],col);fente(s,[(x,y+1),(x+2,y+3)],col)
def epee(s,x,y0,y1,garde='orpur',lame='fer',w=4,bas=86):
    """lame dressee, pointe en y0, garde en y1"""
    facette(s,[(x-w,y1),(x-w,y0+8),(x,y0),(x,y1)],lame,5.4,1);facette(s,[(x,y0),(x+w,y0+8),(x+w,y1),(x,y1)],lame,3,1);fente(s,[(x,y0+6),(x,y1-1)],lame,2)
    facette(s,[(x-9,y1),(x+9,y1),(x+9,y1+5),(x-9,y1+5)],garde,4,1);[fente(s,[(x-7+4*i,y1+4),(x-5+4*i,y1+1)],garde,1) for i in range(4)]
    if bas>y1+6: hampe(s,x,y1+6,bas,'cuir',2.2)
def canide(s,x,y,r,k=1.,q=1,a=0.,ouv=8,oreille='droite',oe='orpur',clos=False,gorge='sang',pele=3.):
    """tete de loup ou de chien, de profil, museau a gauche (q=-1 : a droite), l'oeil en (x,y)"""
    F=rep(x,y,k,q,a);o=ouv;g=.4 if q>0 else -.4
    for i in range(7): meche(s,*F([(9+1.4*i,-9+4.6*i),(22+i,-15+5.6*i),(33-i*.6,-5+7*i)]),8*k,1.2,r,pele-.4-.12*i)
    for i in range(5): meche(s,*F([(5+2*i,8+4*i),(14+2*i,14+5*i),(12+3*i,27+5*i)]),8*k,1.2,r,pele-.1-.15*i)
    facette(s,F([(8,8),(-6,9+o*.6),(-19,8+o),(-23,10+o),(-21,14+o),(-8,16+o*.7),(6,19),(12,14)]),r,2,1)
    facette(s,F([(8,5),(-22,6),(-20,9+o),(-6,10+o*.6),(6,10)]),gorge,1.4,1);meche(s,*F([(5,9),(-8,6+o*.7),(-21,3+o*.8)]),4.6*k,1.6,gorge,4.6)
    for u,l in((-19,7),(-14,4),(-10,3.6),(-6,3.4)): meche(s,*F([(u,10+o-(u+20)*o*.026),(u-.4,8+o*.94),(u+.6,9.4+o-(u+20)*o*.026-l)]),3*k,1,'os',5)
    m=facette(s,F([(-28,1),(-26,-3),(-15,-5),(-9,-7),(-5,-12),(3,-15),(12,-11),(18,-1),(17,12),(8,13),(0,8),(-14,7),(-25,7),(-28,5)]),r,pele,1)
    facette(s,F([(-26,-3),(-15,-5),(-9,-7),(-5,-12),(3,-15),(10,-12),(1,-9),(-5,-4),(-15,-1),(-26,0)]),r,pele+1.8);facette(s,F([(-25,7),(-14,7),(0,8),(8,13),(15,12),(12,4),(2,3),(-12,3.4),(-26,3.4)]),r,pele-1.1)
    for u,v in((4,0),(8,4),(4,6),(11,-3),(13,3),(9,9),(-2,4)): fente(s,F([(u,v),(u+3,v+2)]),r,1);fente(s,F([(u,v-1.4),(u+3,v+.6)]),r,5 if q>0 else 4)
    for u in(-22,-19,-16): pts(s,F([(u,3.4+(u%2)*.8)]),R[r][0])
    for u,l in((-23,9),(-18,4),(-14,4),(-10,4),(-6,5),(-2,3.6)): meche(s,*F([(u,6),(u-.3,8),(u+.8,6.4+l)]),3.3*k,1,'os',5.4)
    facette(s,F([(-31,-2),(-27,-5),(-22,-4),(-23,0),(-28,3)]),'noir',2.4,1);pts(s,F([(-28,-3),(-27,-3)]),R['noir'][6])
    if oreille=='droite': facette(s,F([(2,-12),(8,-29),(13,-22),(16,-7)]),r,pele+.6,1);facette(s,F([(6,-13),(9,-24),(12,-11)]),'sang',1.4)
    else: facette(s,F([(2,-13),(10,-16),(18,-8),(21,8),(16,19),(10,13),(8,0)]),r,pele-.9,1);facette(s,F([(4,-12),(10,-15),(16,-8),(12,-3),(8,-4)]),r,pele+.8);fente(s,F([(13,0),(16,13)]),r,1)
    if clos: fente(s,F([(-6,0),(0,1),(5,-3)]),r,0,2)
    else: facette(s,F([(-7,0),(-3,-5),(4,-6),(3,-1),(-2,1)]),oe,4.6,1);X,Y=F([(-1,-2.4)])[0];s.pose((abs(xx-X)<1.1)&(abs(yy-Y)<2*k+.6),'noir',1.,0);pts(s,F([(-3.4,-3.4)]),(255,255,255));halo(s,X,Y,7,5,(255,170,40),.3)
    facette(s,F([(-9,-2),(-4,-8),(5,-9),(9,-6),(3,-5.6),(-3,-4.4)]),r,pele+1.2,1);return F
# ================================================================ les dieux
@P3('nanna','ase',graine=41)
def nanna(s,clos):
    flammes(s.fond,2,82,86,48,n=12,g=4);halo(s.fond,42,80,60,50,(255,130,40),.6)
    cheveux_dos(s,40,35,'chatain',48,20,2.6)
    epaules(s,'blanc',64);facette(s,[(33,64),(51,64),(42,75)],'orpur',4,1)
    q=visage(s,40,35,'neige','f',age=1,yeux='f_las',iris='gris',so='chatain',nez='f',bouche='triste',fo=(.98,.98,.96,.92,1.03),clos=clos,tour=-.75,regard=-1,front=-1.6,arc=.4)
    for u,v in((-7.6,5),(-7.8,8),(-7.4,11),(8.4,5),(8.8,9)): x,y=q['T']([(u,v)])[0];pts(s,[(x,y),(x,y+1)],(150,220,250));pts(s,[(x,y)],(240,252,255))
    cheveux(s,40,35,'chatain','bandeau',3.);tresse(s,[(23,40),(21,56),(24,72)],8,'chatain','orpur');pencher(s,.13)
    # l'anneau d'or pour Fulla, tenu devant elle
    for d in range(3): s.forme(capsule((62+d*4,86),(61+d*4.4,75+d),2.3,2.1),'neige',3,amb=2.6)
    m=(abs(np.hypot(xx-64,(yy-68)*1.05)-7.4)<2.3);s.pose(m,'orpur',4.4-.12*((xx-64)+(yy-68)),1);pts(s,[(59,63),(60,62),(61,61)],R['orpur'][6]);s.forme(capsule((56,84),(57.6,73),2.4,2.2),'neige',3,amb=2.8)
@P3('vidar','ase',graine=42)
def vidar(s,clos):
    cheveux_dos(s,46,33,'corbeau',48,22,2.4)
    epaules(s,'sapin',62,'ours')
    q=visage(s,46,33,'tanne',age=1,yeux='dur',iris='vert',so='corbeau',nez='droit',bouche='dure',fo=(1.02,1.04,1.2,1.5,1.06),clos=clos,ec=.4,front=.5,ep=1.15)
    barbe(s,q,'corbeau','large');cheveux(s,46,33,'corbeau','milieu',3.2)
    for i in range(9): x=54+4*i;meche(s,(x,88),(x+1+i*.3,70),(x+5-(i%3)*3,52+(i*7)%11),3.6,1,'mousse2',3.8-.2*(i%3))   # l'herbe haute de Landvidi
    # la chaussure epaisse, faite de toutes les chutes de cuir
    B=[(3,42),(17,42),(17,56),(22,61),(33,62),(39,66),(41,72),(40,77),(2,77),(2,60)];facette(s,B,'cuir',3,2);M=poly(s,B)
    for A,r,t in(([(0,40),(10,40),(10,52),(0,53)],'terre2',5),([(10,40),(20,40),(20,53),(10,52)],'sang',4),([(0,53),(10,52),(13,64),(0,66)],'cuir',5),([(10,52),(20,52),(24,62),(13,65)],'ours',5),([(0,66),(13,64),(16,80),(0,80)],'sang',3),([(13,64),(24,60),(30,66),(28,80),(16,80)],'terre2',4.4),([(24,58),(44,60),(44,80),(28,80),(30,66)],'cuir',4)): s.pose(poly(s,A)&M,r,t,0)
    for L in([(3,52.6),(17,52)],[(10,43),(10,52)],[(3,65.6),(13,64.6),(22,61)],[(10,53),(13,64)],[(13,65),(16,76)],[(23,61),(30,67),(28,76)]):
        for a,b in zip(L,L[1:]):
            a,b=np.array(a,float),np.array(b,float);n=max(1,int(np.hypot(*(b-a))/2.6))
            fente(s,[a,b],'noir',0)
            for k in range(n+1): p=a+(b-a)*k/n;pts(s,[p],R['os'][6])
    fente(s,[(23,62),(33,63),(38,67)],'cuir',6)
    facette(s,[(0,77),(41,77),(42,84),(0,84)],'fer',3,1);fente(s,[(1,78),(41,78)],'fer',5);[facette(s,[(2+7*i,84),(6+7*i,84),(4+7*i,88)],'fer',5,1) for i in range(6)]
    [meche(s,(3+4*i,42),(2+4*i,38),(4+4.2*i,35),5,1.2,'loup',4) for i in range(4)]
@P3('forseti','ase',graine=43)
def forseti(s,clos):
    f=s.fond;facette(f,[(0,18),(42,-6),(84,18),(84,26),(42,3),(0,26)],'argent',4,1);[fente(f,[(42+q*(5+7*i),2+4*i),(42+q*(5+7*i),7+4*i)],'argent',2) for i in range(6) for q in(-1,1)]   # Glitnir : toit d'argent, piliers d'or
    for x in(7,77):
        m=abs(xx-x)<5.6;s.pose(m&(yy>24),'orpur',4.6-1.9*(xx-x+5)/10-.9*(((xx-x)*.7+yy)%9<2),1);facette(s,[(x-8,22),(x+8,22),(x+6,30),(x-6,30)],'orpur',4.6,1);fente(s,[(x-7,24),(x+6,24)],'orpur',6)
    cheveux_dos(s,42,34,'ble',30,19,2.8)
    epaules(s,'bleu',63,larg=33);facette(s,[(34,63),(50,63),(42,80)],'blanc',4,1)
    q=visage(s,42,34,'clair',age=1,yeux='noble',iris='gris',so='ble',nez='long',bouche='douce',fo=(1.08,.98,.98,1.1,1.08),clos=clos,arc=1.2,ep=.6,front=-1.4,ec=.4)
    barbe(s,q,'ble','courte')
    cheveux(s,42,34,'ble','milieu',3.3)
    bandeau_metal(s,42,34,'argent',None,-14,3);fibule(s,42,80,'argent')
@P3('hermod','ase',graine=44)
def hermod(s,clos):
    f=s.fond;d=np.hypot(xx-46,(yy-96)*1.05);m=abs(d-76)<3.4;f.c[m]=R['orpur'][4];f.c[abs(d-79)<1]=R['orpur'][6];f.c[abs(d-72)<1]=R['orpur'][1]   # Gjallarbru, le pont couvert d'or
    for a in np.linspace(-2.6,-.5,13): x,y=46+82*math.cos(a),96+80*math.sin(a);fente(f,[(x,y),(x,y+6)],'orpur',4,2)
    for i in range(7): meche(s,(48,18+5*i),(66,14+7*i),(84-3*(i%2),24+8*i+(i%2)*4),8,1.4,'chatain',2.8-.1*i)   # cheveux au vent de la course
    for i in range(5): meche(s,(48,64+4*i),(68,56+6*i),(90,60+7*i),11,3,'sang',3.2-.2*i)
    epaules(s,'sang',62,larg=33);[pts(s,[(33+2*i+(j%2),65+3*j)],R['fer'][5-(i+j)%2]) for j in range(6) for i in range(10-j)]
    q=visage(s,40,34,'tanne',age=1,yeux='vif',iris='bleu',so='chatain',nez='droit',bouche='dure',fo=(1,.96,1.06,1.2,1.06),clos=clos,tour=-1,regard=-1,front=.6,ep=.8)
    barbe(s,q,'chatain','rase');moustache(s,q,'chatain',9,4,4)
    for u,v in((-8,17),(-6,19),(6,18),(8,16),(-3,14),(4,14)): pts(s,q['T']([(u,v)]),(214,236,244))   # givre des neuf nuits
    # casque a bosse, sans nasal, donne par Odin (Hyndluljod)
    facette(s,[(20,27),(21,15),(28,6),(39,2),(51,5),(58,14),(60,27),(49,23),(38,21.6),(28,23)],'argent',3.4,1);facette(s,[(23,21),(24,14),(30,8),(38,4),(35,20),(28,21)],'argent',5.4);facette(s,[(47,6),(54,12),(58,24),(49,21)],'argent',2)
    facette(s,[(19,28),(20,24),(28,20.6),(38,19.4),(50,21),(61,25),(61,30),(50,26),(38,24.4),(28,25.6)],'fer',2.6,1);[pts(s,[(22+4.6*i,25.6-abs(i-3.6)*-.55-1.6)],R['argent'][6]) for i in range(9)]
    fente(s,[(36,4),(33,19)],'fer',2);facette(s,[(21,28),(24,28),(25,46),(21,42)],'argent',4,1);facette(s,[(56,28),(60,28),(59,44),(55,47)],'argent',2.4,1)
    fibule(s,54,70)
@P3('borr','ase',graine=45)
def borr(s,clos):
    epaules(s,'ours',61,'loup')
    for q in(-1,1): [meche(s,(42+q*13,16+4*i),(42+q*(24+i),20+5*i),(42+q*(20+2*i),34+7*i),8,1.6,'acier',2.8-.3*q) for i in range(4)]
    q=visage(s,42,33,'hale2',age=2,yeux='las',iris='bleu',so='blanc',nez='large',bouche='ferme',fo=(1.1,1.12,1.14,1.1,.88),clos=clos,ec=.6,arc=-.6,ep=1.25,regard=1,tour=.25)
    barbe(s,q,'acier','large')
    for x,l,b in((31,80,'orpur'),(42,83,'orpur'),(53,80,'orpur')): tresse(s,[(x,56),(x+(x-42)*.12,l-6)],8.4,'acier',b)   # trois nattes, trois fils
    for u in(-.9,-.3,.35,.9): meche(s,(42+u*8,15),(42+u*13,11),(42+u*17,17),3,1,'acier',4)
    fente(s,[(33,18),(50,17.4)],'hale2',2)
# ================================================================ les geants
def oeil_etoile(s,x,y):
    fente(s,[(x-5,y),(x+5,y)],(120,200,255));fente(s,[(x,y-5),(x,y+5)],(120,200,255));fente(s,[(x-2,y),(x+2,y)],(255,255,255));fente(s,[(x,y-2),(x,y+2)],(255,255,255))
@P3('thjazi','geant',graine=46)
def thjazi(s,clos):
    for q in(-1,1): # ailes levees, leurs pointes prennent feu au mur d'Asgard
        for i in range(6): x=42+q*(20+3.6*i);meche(s,(42+q*18,80),(x+q*10,56-4*i),(x+q*3,24-3*i+(i>3)*8),10,3,'aigle',2.7-.35*q);meche(s,(x+q*4,31-3*i+(i>3)*8),(x+q*8,20-3*i),(x+q*2,7-2*i+(i>2)*7),6,1,'lave',4)
    for r in range(4):
        for i in range(7-r%2): x=42+(i-3+(r%2)*.5)*8;meche(s,(x,50+8*r),(x+1,57+8*r),(x,64+8*r),9,2.4,'aigle',3.2-.06*(x-42))
    # tete, de profil
    for i in range(8): meche(s,(52+i*.8,14+5*i),(64+i*.4,16+6*i),(69-i*.8,27+6.4*i),9,1.4,'aigle',3-.12*i)
    facette(s,[(24,26),(30,16),(42,11),(54,13),(62,24),(63,42),(56,56),(42,60),(33,54),(28,44)],'aigle',3.4,1)
    facette(s,[(25,25),(31,16),(42,11),(53,13),(48,19),(34,21)],'aigle',5.4);facette(s,[(48,34),(62,28),(63,42),(56,56),(44,59),(42,48)],'aigle',2.4)
    for a,b in((44,22),(50,20),(56,26),(50,29),(57,36),(51,38),(45,46),(52,48),(47,54),(40,52)): meche(s,(a,b),(a+3,b+3),(a+4,b+8),4,1,'aigle',3.6)
    facette(s,[(31,26),(20,25),(9,30),(3,40),(3,53),(8,49),(12,44),(20,45),(30,46),(35,40)],'orpur',3.4,1);facette(s,[(31,27),(20,26),(10,31),(5,39),(14,34),(30,33)],'orpur',5.4);facette(s,[(3,53),(4,43),(9,42),(8,49)],'pierre2',2);fente(s,[(12,43),(22,42),(34,44)],'orpur',0)
    facette(s,[(13,46),(22,46),(33,47),(34,52),(24,53),(15,50)],'orpur',2.6,1);facette(s,[(22,29),(26,29),(25,32),(21,32)],'orpur',1);facette(s,[(30,25),(35,24),(38,42),(33,47),(30,38)],'orpur',4,1)
    if clos: fente(s,[(35,33),(41,35),(47,31)],'aigle',0,2)
    else: disc(s,41,32,5,'orpur',5);disc(s,40.6,32,2.2,'noir',1,0);oeil_etoile(s,40,31)
    facette(s,[(29,28),(37,24),(50,23),(54,27),(44,28.4),(34,31)],'aigle',4,1)
@P3('utgarda-loki','geant',graine=47)
def utgarda(s,clos):
    # l'illusion : deux images de lui-meme glissent dans la brume
    def tete(t,c):
        cheveux_dos(t,44,33,'bitume',40,22,2.4);epaules(t,'violet',62,'corbeau')
        q=visage(t,44,33,'hale2',age=2,yeux='mince',iris='violet',so='bitume',nez='crochu',bouche='narquois',fo=(1.04,1.12,1.1,1.1,1.0),clos=c,tour=.35,regard=-1,front=-.4,arc=1.8,ep=.8)
        barbe(t,q,'bitume','natte','fer');facette(t,q['T']([(-5,16.4),(4,16.4),(8,14),(5,18.4),(-3,18.6)]),'os',5);[fente(t,q['T']([(u,16),(u,18)]),'os',1) for u in(-3,0,3)];fente(t,q['T']([(-6,16.4),(4,16),(9,13)]),'hale2',0)
        cheveux(t,44,33,'bitume','arriere')
        for u in(-1,-.5,0,.5,1): facette(t,[(44+u*17-3,17-3*(1-u*u)),(44+u*18,5-3*(1-u*u)),(44+u*17+3,17-3*(1-u*u))],'fer',4-.9*u,1)
        bandeau_metal(t,44,33,'fer','violet',-15,5)
    t=Toile(N,N);tete(t,False);a=t.a[::2,::2];L=(t.c.astype(float).sum(2)/765)[::2,::2]
    for x0,y0,c in((-9,14,(110,220,230)),(50,8,(190,140,255))):
        for y in range(42):
            for x in range(42):
                if a[y,x] and 0<=x+x0<N and (y<34 or (x+y)%2): s.fond.c[y+y0,x+x0]=(np.array(c)*(.12+1.25*L[y,x])).clip(0,255)
    tete(s,clos)
    # la corne dont le bout trempe dans la mer
    s.meche((10,55),(8,82),(44,80),14,4,'os',3.4,1,False);m=((xx-10)/9.4)**2+((yy-54)/3.8)**2<1;s.pose(m,'argent',4.6-.1*(xx-10),1);m=((xx-10)/6.4)**2+((yy-54)/2)**2<1;s.pose(m,'mer',4,1);[fente(s,[(4,63+d),(16,65+d)],'argent',5-d//2,1) for d in(0,2)];fente(s,[(21,74),(26,84)],'argent',5,2)
    for i in range(7): X=22+10*i;meche(s,(X-4,88),(X,79),(X+7,81+(i%2)*2),7,1.4,'mer' if i%2 else 'abime',4.4);pts(s,[(X+3,79),(X+5,79),(X+6,80)],(236,250,252))
@P3('ran','mer',graine=48)
def ran(s,clos):
    for q in(1,-1): [meche(s,(42+q*(6+3*i),12+3*i),(42+q*(30+2*(i%2)),30+6*i),(42+q*(19+4*i),66+5*(i%3)),10,2.4,'greve',2.7-.3*(q>0)-.05*i) for i in range(6)]
    epaules(s,'abime',63)
    q=visage(s,42,34,'cendre','f',age=2,yeux='f_dur',iris='glace',so='greve',nez='f_long',bouche='dure',fo=(1.,1.12,1.02,1.05,1.06),clos=clos,front=1,ec=.6,regard=1,arc=1.2,levres='bleui')
    cheveux(s,42,34,'greve','milieu',3.3)
    for i,(a,b) in enumerate(((26,14),(34,11),(42,10),(50,11),(58,14))): disc(s,a,b,3.2 if i==2 else 2.6,('lave','os','orpur','os','lave')[i],4.4);pts(s,[(a,b)],R['terre2'][1])   # ambre et coquilles
    for q in(-1,1): meche(s,(42+q*17,24),(42+q*24,40),(42+q*17,62),4.4,2,'mousse2',3.6);[meche(s,(42+q*(19+(i%2)*2),32+7*i),(42+q*(25+(i%2)),33+7*i),(42+q*27,39+7*i),4,1,'mousse2',4) for i in range(3)]
    # le filet, lourd de noyes
    m=(yy>62+5*np.cos((xx-42)/13.4))&(yy<90);u=(xx+(yy-62)*1.05)%9;v=(xx-(yy-62)*1.05)%9;om=m&((u<2.6)|(v<2.6));co=m&((u<1.5)|(v<1.5));s.c[om]=(10,12,14);s.a|=om;s.c[co]=R['bouleau'][5];n=m&(u<1.6)&(v<1.6);s.c[n]=R['bouleau'][6]
    L=[(x,62+5*math.cos((x-42)/13.4)) for x in range(0,86,3)];tresse(s,L,4.4,'bouleau',None,False)
    for x in(10,28,56,74): disc(s,x,63+5*math.cos((x-42)/13.4),2.8,'pierre2',4)
    s.forme(capsule((64,88),(65,78),4,4),'bleui',4,amb=3.4);[s.forme(capsule((61+3*i,78),(60+3.6*i,70+abs(i-1.4)*1.4),1.5,1.4),'bleui',2,amb=3.6) for i in range(4)]
@P3('farbauti','geant',graine=49)
def farbauti(s,clos):
    for u in(-1,1,-.7,.7,-.35,.35,0): meche(s,(44+u*18,22+6*u*u),(44+u*30,6+10*u*u),(44+u*36+4,2+24*u*u),12,1.4,'feu',2.7-.3*u)
    epaules(s,'pierreux',66,'ours')
    q=visage(s,44,35,'pierreux',age=2,yeux='dur',iris='braise',so='feu',nez='casse',bouche='dure',fo=(.96,1.12,1.3,1.8,.98),k=1.2,clos=clos,front=1.6,tour=-.3,cou=False)
    for L in([(56,18),(59,25),(57,30)],[(30,42),(35,47),(33,54)],[(58,44),(62,50)],[(40,14),(43,19)]): fente(s,L,'pierreux',1);fente(s,[(a+1,b) for a,b in L],'pierreux',6)
    for d in(-1,1): [meche(s,(44+d*20,38+5*i),(44+d*(25-i),50+6*i),(44+d*(16-4*i),66+5*i),8,1.4,'feu',3-.4*d) for i in range(3)]
    for i in(-1.5,-.5,.5,1.5): meche(s,(44+i*4,63),(44+i*5,71),(44+i*3,81-abs(i)*2),6,1.2,'feu',3.2-.2*i)
    moustache(s,q,'feu',13,8,6);cheveux(s,44,31,'feu','court')
    # la massue du cruel frappeur, et l'eclair
    s.forme([(5,86),(4,52),(0,34),(1,14),(9,6),(18,12),(20,32),(15,52),(14,86)],'bois2',8,lisse=False,amb=2.4)
    for a,b in((5,18),(14,16),(9,27),(3,32),(16,30),(9,39)): facette(s,[(a-2.6,b),(a,b-3.4),(a+2.6,b),(a,b+3)],'fer',5,1)
    eclair(s,[(24,2),(19,10),(24,12),(17,22)]);main(s,10,68,'pierreux')
@P3('magni','ase',graine=50)
def magni(s,clos):
    cheveux_dos(s,42,50,'feu',18,17,2.8)
    epaules(s,'terre2',74)
    q=visage(s,42,50,'rougeaud',age=0,yeux='vif',iris='bleu',so='feu',nez='large',bouche='douce',fo=(1.1,1.16,1.06,1.1,.8),k=.92,clos=clos,front=.4,arc=.6,ep=.8,ec=.5,doux=True)
    x,y=q['T']([(0,16)])[0];facette(s,[(x-5,y-2),(x+6,y-2),(x+4,y+2),(x-3,y+2)],'os',6,1);fente(s,[(x-6,y-2),(x+7,y-2)],'rougeaud',0)
    for u,v in((-10,6),(-7,7),(-11,9),(9,6),(11,8),(7,8),(-2,4),(2,5)): pts(s,q['T']([(u,v)]),R['rougeaud'][3])
    cheveux(s,42,51,'feu','herisse')
    # la jambe de pierre de Hrungnir, soulevee d'un coup
    facette(s,[(-2,4),(58,0),(62,-2),(70,-2),(82,8),(82,22),(76,27),(60,25),(-2,27)],'pierre2',3,1);facette(s,[(-2,4),(58,0),(70,-2),(80,7),(62,9),(-2,12)],'pierre2',5.2);facette(s,[(-2,20),(58,19),(80,18),(76,26),(60,25),(-2,27)],'pierre2',1.8)
    for i in range(4): facette(s,[(74+(i%2),3+6*i),(84,3+6*i),(84,8+6*i),(75,8+6*i)],'pierre2',4.6-.7*i,1)
    for L in([(10,6),(14,12),(11,17),(16,24)],[(32,4),(30,10),(35,15)],[(52,8),(49,14),(53,22)],[(64,4),(66,12)]): fente(s,L,'pierre2',0);fente(s,[(a+1,b) for a,b in L],'pierre2',5)
    for x,q in((13,1),(66,-1)):
        s.forme([(x-6,86),(x-6,50),(x-5,34),(x+5,34),(x+7,52),(x+7,86)],'rougeaud',7,lisse=False,amb=2.3);[s.forme(capsule((x-6+4*i,23),(x-6+4*i,33),2,2.2),'rougeaud',2,amb=3) for i in range(4)];facette(s,[(x-7,45),(x+7,45),(x+7,50),(x-7,50)],'fer',4,1);fente(s,[(x-6,46),(x+6,46)],'fer',6)
@P3('fenja-menja','geant',graine=51)
def fenja(s,clos):
    for cx,cy,r,p,ir,so,t,nz,fo in((24,31,'corbeau','cendre','glace','corbeau',-.3,'f_long',(1,1.0,1.3,1.6,1.08)),(61,29,'feu','clair','vert','feu',.3,'f',(1.02,1.16,1.34,1.5,.94))):
        k=.88;cheveux_dos(s,cx,cy,r,40,18,2.6)
        s.forme([(cx-24,86),(cx-22,62),(cx-10,54),(cx+10,54),(cx+22,62),(cx+24,86)],'laine' if cx<40 else 'terre2',10,lisse=False,amb=1.8)
        visage(s,cx,cy,p,'f',age=2 if cx<40 else 1.5,yeux='f_las' if cx<40 else 'f_dur',iris=ir,so=so,nez=nz,bouche='dure',fo=fo,k=k,clos=clos,tour=t,front=.8,regard=1 if cx<40 else -1,levres='sang' if cx>40 else None)
        cheveux(s,cx,cy+1.5,r,'bandeau' if cx<40 else 'milieu',3.);[facette(s,[(cx-9,55),(cx+9,55),(cx+8,59),(cx-8,59)],'fer',4,1),fente(s,[(cx-8,56),(cx+7,56)],'fer',6)]   # collier de servitude
        for d in(-1,1):
            if (cx<40)==(d<0): tresse(s,[(cx+d*17,cy+8),(cx+d*19,cy+22),(cx+d*17,cy+34)],8,r,'fer')
    # la meule Grotti : l'or qui coule
    m=((xx-42)/38)**2+((yy-78)/9)**2<1;c=(abs(xx-42)<38)&(yy>=78);s.pose(c,'pierre2',2.6-1.2*(xx>46)-.9*(xx%7<1),1);s.pose(m,'pierre2',4.6-.8*(xx>46)-1.3*((np.arctan2((yy-78)*4,xx-42)*5/math.pi*2%2)<.24),1);m=((xx-42)/6)**2+((yy-78)/2)**2<1;s.pose(m,'noir',1,1)
    hampe(s,42,60,78,'bois2',2.4);[s.forme(capsule((42+q*6,64+3*(q>0)),(42-q*3,64+3*(q>0)),3,2.6),'cendre' if q<0 else 'clair',3,amb=2.8) for q in(1,-1)]
    e=np.random.default_rng(4);[disc(s,x,y,1.7,'orpur',4.6) for x,y in zip(e.uniform(26,58,24),e.uniform(82,85,24))]
# ================================================================ nains
@P3('brokk-eitri','feu',graine=52,neige=False)
def brokk(s,clos):
    halo(s.fond,42,84,60,60,(255,120,30),.9)
    def nain(cx,cy,k,peau,r,**kw):
        s.forme([(cx-25,88),(cx-23,cy+34),(cx-10,cy+25),(cx+10,cy+25),(cx+23,cy+34),(cx+25,88)],'cuir',9,lisse=False,amb=1.6);return visage(s,cx,cy,peau,so=r,k=k,clos=clos,**kw)
    # Eitri, chauve, couvert de suie
    q=nain(61,28,.88,'hale2','acier',age=2,yeux='mince',iris='braise',nez='crochu',fo=(1.16,1.06,1.,1,.86),tour=-.4,regard=-1,front=-.6,ep=1.2)
    for d in(-1,1): meche(s,(61+d*13,19),(61+d*21,26),(61+d*18,42),7,1.6,'acier',2.8)
    barbe(s,q,'acier','natte','fer');[fente(s,L,'hale2',2) for L in([(50,20),(55,22)],[(68,34),(73,32)],[(66,16),(70,19)])]
    # Brokk, la paupiere piquee par la mouche
    q=nain(24,38,1.,'rougeaud','ours',age=1,yeux='dur',iris='brun',nez='large',fo=(1.04,1.14,1.2,1.2,.86),front=1.2,tour=.3,regard=1,borgne=1)
    X,Y=q['T']([(7.4,0)])[0];facette(s,[(X-6,Y-1),(X-1,Y-4),(X+5,Y-3),(X+6,Y+1),(X,Y+4),(X-5,Y+2)],'sang',4.4,1);fente(s,[(X-5,Y+1),(X,Y+2),(X+5,Y+.6)],'sang',0);pts(s,[(X-1,Y-2),(X,Y-2)],R['sang'][6]);fente(s,[(X+1,Y+3),(X+2,Y+9)],'sang',3)
    barbe(s,q,'ours','tresses','orpur');cheveux(s,24,38,'ours','court');bandeau_metal(s,24,38,'cuir',None,-13,3)
    # Mjollnir encore rouge, manche trop court
    hampe(s,64,72,86,'cuir',2.4);facette(s,[(48,58),(51,54),(77,54),(81,58),(81,68),(76,73),(52,73),(48,68)],'lave',3.6,1);facette(s,[(51,54),(77,54),(80,58),(49,58)],'lave',5.4);facette(s,[(49,68),(80,68),(76,72),(52,72)],'lave',2);[fente(s,[(54+6*i,66),(57+6*i,60),(60+6*i,66)],'lave',6) for i in range(4)]
    for a,b in((46,52),(43,59),(83,50),(58,49),(72,48)): pts(s,[(a,b),(a+1,b-1)],R['lave'][5])
# ================================================================ betes
@P3('sleipnir','bete',graine=53)
def sleipnir(s,clos):
    # huit jambes : les quatre de devant, au galop, l'une sur l'autre
    def jambe(a,b,c,r):
        s.forme(capsule(a,b,5,3.4),r,4,amb=2.2);s.forme(capsule(b,c,3.2,2.3),r,3,amb=2.4);d=np.array(c,float)-b;d/=np.hypot(*d);n=np.array([-d[1],d[0]]);c=np.array(c,float);facette(s,[c+n*2.8,c-n*2.8,c-n*4+d*5.4,c+n*4+d*5.4],'noir',4,1);fente(s,[c+n*2.6,c-n*2.6],'argent',6)
    jambe((50,68),(13,63),(6,73),'loup');jambe((52,72),(25,67),(18,77),'crin')
    s.forme([(56,8),(66,10),(76,26),(84,50),(86,88),(34,88),(40,66),(52,46)],'crin',13,lisse=False,amb=1.8)
    jambe((43,71),(37,70),(31,79),'loup');jambe((55,74),(50,73),(45,81),'crin')
    for i in range(9): meche(s,(54+2.6*i,5+6*i),(70+2.4*i,4+7*i),(74+1.6*i,20+8*i),9,1.6,'bitume',3-.1*i)
    F=rep(43,24)
    facette(s,F([(6,-15),(-3,-13),(-9,-2),(-18,13),(-26,22),(-28,29),(-23,34),(-16,34),(-10,28),(-1,22),(9,21),(17,9),(15,-7)]),'crin',3.2,1)
    facette(s,F([(4,-14),(-3,-13),(-9,-2),(-18,13),(-26,22),(-21,22),(-11,10),(-3,-3)]),'crin',5.6);facette(s,F([(16,-4),(17,9),(9,20),(-1,21),(-4,13),(4,6),(10,8)]),'crin',2.3);facette(s,F([(4,6),(10,8),(9,17),(1,18)]),'crin',4)
    facette(s,F([(-26,22),(-20,22),(-15,27),(-16,33),(-23,34),(-28,29)]),'bitume',4);fente(s,F([(-26,30),(-20,29),(-16,26)]),'bitume',0);facette(s,F([(-25,23),(-22,22),(-22,25),(-24,26)]),'noir',1)
    for a,b in((-12,6),(-14,12),(-8,12),(-6,18)): fente(s,F([(a,b),(a+3,b+3)]),'crin',2)
    for u in(3,10): facette(s,F([(u-3,-11),(u,-24),(u+4,-21),(u+5,-9)]),'crin',4.4 if u<5 else 3,1);facette(s,F([(u,-12),(u+1.6,-20),(u+3,-10)]),'bitume',2)
    meche(s,*F([(8,-16),(-3,-13),(-5,3)]),6,1.4,'bitume',3.4);meche(s,*F([(8,-17),(0,-10),(1,2)]),5,1.2,'bitume',2.8)
    if clos: fente(s,F([(-4,-1),(0,1),(5,-1)]),'crin',0,2)
    else: facette(s,F([(-5,0),(-1,-4),(5,-3),(6,1),(1,3)]),'noir',2,1);facette(s,F([(-2,-2),(2,-3),(3,1),(-1,2)]),'glace',4);pts(s,F([(0,-1),(1,-1),(0,0),(1,0)]),(8,8,14));pts(s,F([(-1,-2)]),(255,255,255))
    fente(s,F([(-6,-4),(0,-6),(6,-5)]),'crin',1)
    for L in([(-17,12),(-9,22)],[(-10,20),(12,10)],[(12,10),(9,-12)]): fente(s,F(L),'cuir',1,4);fente(s,F(L),'cuir',4,2)   # bride d'Odin
    for u,v in((-9,21),(11,10)): x,y=F([(u,v)])[0];disc(s,x,y,2.8,'argent',4)
@P3('audhumla','bete',graine=54,braise=False)
def audhumla(s,clos):
    s.forme([(56,14),(76,20),(88,40),(88,90),(44,90),(48,60)],'blanc',14,lisse=False,amb=1.6);[meche(s,(62+4*i,30+7*(i%3)),(68+4*i,46),(64+4*i,66+4*(i%2)),8,1.6,'blanc',2.6) for i in range(6)]
    for q in(-1,1): # cornes en lyre, oreilles velues
        s.meche((51+q*12,16),(51+q*30,16),(51+q*25,-2),7,1.4,'os',3.4);meche(s,(51+q*14,21),(51+q*26,19),(51+q*31,28),9,2,'blanc',3.2-.4*q);meche(s,(51+q*16,22),(51+q*25,21),(51+q*28,27),4,1,'rougeaud',4,0)
    F=lambda P:[(x-.16*(y-14),y) for x,y in P]   # la tete penche vers la pierre
    facette(s,F([(37,16),(44,10),(58,10),(65,16),(68,30),(65,44),(64,58),(58,66),(46,66),(40,58),(39,44),(35,30)]),'blanc',3.4,1);facette(s,F([(38,17),(45,11),(53,11),(52,48),(43,48),(41,34)]),'blanc',5);facette(s,F([(60,14),(65,18),(67,30),(64,46),(58,48),(59,30)]),'blanc',2.6)
    facette(s,F([(41,50),(62,50),(66,57),(63,66),(56,70),(47,70),(40,66),(38,57)]),'rougeaud',4,1);facette(s,F([(42,51),(56,51),(54,56),(41,57)]),'rougeaud',5.4)
    for q in(-1,1): facette(s,F([(52+q*4,56),(52+q*9,54),(52+q*10,58),(52+q*6,60)]),'rougeaud',1,1)
    fente(s,F([(41,64),(52,66),(63,64)]),'rougeaud',1)
    for q in(-1,1):
        X,Y=F([(52+q*11,29)])[0]
        if clos: fente(s,[(X-4,Y),(X,Y+2),(X+4,Y)],'blanc',0,2)
        else: facette(s,[(X-5,Y),(X-1,Y-4),(X+4,Y-3),(X+5,Y+1),(X,Y+3)],'noir',2,1);facette(s,[(X-2,Y-2),(X+2,Y-3),(X+3,Y+1),(X-1,Y+2)],'chatain',3);pts(s,[(X-1,Y-2),(X,Y-2),(X-1,Y-1)],(255,255,255))
        fente(s,[(X-5,Y-4),(X,Y-6),(X+5,Y-4)],'blanc',2);[pts(s,[(X+a,Y-5-(a==0))],R['blanc'][0]) for a in(-3,0,3)]
    for u in(-1,1,-.6,.6,-.2,.25): meche(s,(51+u*8,9),(50+u*13,14),(48+u*13,27-3*abs(u)),7,1.4,'blanc',4-.3*u)
    # Buri, leche hors du sel et du givre
    facette(s,[(-2,60),(3,48),(14,42),(27,46),(35,58),(38,86),(-2,86)],'banquise',3,1);facette(s,[(0,59),(4,49),(14,43),(24,46),(10,52)],'banquise',5.4);facette(s,[(29,52),(35,59),(37,86),(30,86)],'banquise',2)
    visage(s,17,67,'tanne',age=1,yeux='p_las',iris='bleu',so='ble',nez='droit',k=.56,clos=clos,cou=False);[meche(s,(17+u*8,57),(17+u*13,58),(17+u*12,70),4.4,1.2,'ble',3.6-.4*u) for u in(-1,1,-.5,.5)];[meche(s,(17+u*6,77),(17+u*7,82),(17+u*5,88),4,1,'ble',3.4-.4*u) for u in(-1,1,0)]
    for L in([(3,66),(6,74),(3,82)],[(31,64),(28,70),(32,80)]): fente(s,L,'banquise',6)
    s.meche((43,66),(36,72),(25,56),8,5,'rougeaud',4.6,1);fente(s,[(40,68),(34,67),(28,60)],'rougeaud',2)
@P3('ratatosk','bete',graine=55,braise=True)
def ratatosk(s,clos):
    r='ecureuil'
    for i in range(9): # la queue en panache
        a=-1.0+i*.3;meche(s,(58,80-3*i),(76+5*math.cos(a),62-6*i),(64+16*math.sin(i*.5+.4),46-6.4*i),13,1.8,r,3.2-.1*i)
    for i in range(6): meche(s,(64,66-7*i),(74,52-6*i),(80-2*i,36-6*i),8,1.4,r,4.2-.2*i)
    s.forme([(22,88),(20,68),(28,56),(48,56),(56,68),(56,88)],r,10,lisse=False,amb=2);facette(s,[(31,58),(45,58),(48,72),(46,88),(30,88),(28,72)],'os',5);[fente(s,[(33+4*i,64+5*(i%2)),(35+4*i,70+5*(i%2))],'os',3) for i in range(4)]
    s.forme([(-2,-2),(9,-2),(11,20),(8,40),(12,62),(10,88),(-2,88)],'bois2',8,lisse=False,amb=2.2);[fente(s,L,'bois2',1) for L in([(4,0),(6,24),(3,46),(6,86)],[(8,6),(8,30)])]
    for q in(-1,1): # oreilles a pinceaux
        facette(s,[(38+q*6,24),(38+q*9,8),(38+q*15,5),(38+q*18,14),(38+q*16,28)],r,3.8-.5*q,1);facette(s,[(38+q*10,22),(38+q*12,11),(38+q*15,15),(38+q*14,24)],'chatain',2);[meche(s,(38+q*(11+2*i),9),(38+q*(13+2*i),3),(38+q*(12+4*i),-4+2*i),3,1,r,2.6) for i in range(3)]
    facette(s,[(20,32),(25,21),(33,17),(43,17),(51,21),(56,32),(56,44),(49,53),(38,57),(27,53),(20,44)],r,3.4,1)
    facette(s,[(22,31),(26,22),(33,18),(40,18),(37,33),(30,30)],r,5);facette(s,[(42,18),(50,22),(55,32),(47,31),(41,36)],r,4)
    for q in(-1,1): facette(s,[(38+q*17,40),(38+q*8,43),(38+q*6,53),(38+q*11,52),(38+q*17,45)],'os',5.4 if q<0 else 4);[fente(s,[(38+q*(12+2*i),44+2*i),(38+q*(15+2*i),46+2*i)],r,2) for i in range(2)]
    facette(s,[(33,35),(43,35),(47,44),(42,50),(34,50),(29,44)],'os',5.4,3);facette(s,[(35,37),(41,37),(38.4,41)],'noir',2.4,1);pts(s,[(36,37.4)],R['noir'][6])
    facette(s,[(31,46),(45,46),(43,54),(38,57),(33,54)],'sang',1.4,1);facette(s,[(34,52),(42,52),(38,56)],'sang',5);facette(s,[(35.6,46),(38,46),(38,51.6),(35.6,51)],'blanc',6,1);facette(s,[(38,46),(40.6,46),(40.6,51),(38,51.6)],'blanc',5);fente(s,[(29,45),(38,44),(47,45)],'os',1)   # il crie ses insultes
    for q in(-1,1):
        X=38+q*11
        if clos: fente(s,[(X-4,33),(X,35),(X+4,33)],r,0,2)
        else: disc(s,X,33,4.6,'noir',1.6,0);disc(s,X+.6,34,2,'chatain',3.4,0);pts(s,[(X-2,30.6),(X-1,30.6),(X-2,31.6),(X-1,31.6)],(255,255,255))
        facette(s,[(38+q*4,30),(38+q*9,26.4),(38+q*16,25),(38+q*10,28.2)],r,2);[fente(s,[(38+q*9,46+2*i),(38+q*21,43+4*i)],'os',6) for i in range(2)]
    s.forme(capsule((24,66),(12,60),4.4,3),r,3.6,amb=2.6);[s.forme(capsule((12,57+3*i),(6,56+4*i),1.5,1),'chatain',2,amb=2.6) for i in range(3)];s.forme(capsule((50,66),(54,56),4.2,3),r,3.6,amb=2);[s.forme(capsule((52+2.6*i,54),(52+3.4*i,48),1.4,1),'chatain',2,amb=2.6) for i in range(3)]
@P3('garm','mort',graine=56)
def garm(s,clos):
    f=s.fond;[meche(f,(8*i,-2),(8*i+3,8),(8*i+2,16+7*((i*5)%3)),9,1.4,'pierre2',2.6) for i in range(12)]   # la gueule de Gnipahellir
    s.forme([(34,50),(58,30),(80,36),(90,88),(26,90)],'bitume',14,lisse=False,amb=1.8);[meche(s,(36+7*i,54+4*(i%2)),(38+7*i,70),(33+7*i,86),9,2,'bitume',3-.15*i) for i in range(7)]
    canide(s,46,36,'bitume',1.08,1,.5,11,'tombante','lave',clos,pele=3)
    for i in range(7): meche(s,(32+4.4*i,64+(i%2)*3),(34+4*i,74),(31+4.6*i,83+(i*5)%6),7,1.4,'sang',3.6-.2*i)   # le poitrail en sang
    [pts(s,[(a,b),(a,b+1)],R['sang'][4]) for a,b in((30,88),(27,70),(25,76))]
    L=[(32,58),(42,64),(54,64),(65,57),(73,46)];facette(s,[(30,54),(42,61),(54,61),(65,53),(72,42),(77,46),(69,59),(56,68),(41,68),(28,60)],'cuir',3,1)
    for x,y in L: meche(s,(x,y+1),(x+(x-50)*.05,y+4),(x+(x-50)*.16,y+9),4.6,1,'fer',4.6)
    for i in range(5): x,y=58+6*i,72+3.4*i;m=(abs(np.hypot((xx-x)/1.3,yy-y)-3)<1.2);s.pose(m,'fer',4.6-.3*(xx-x),1)   # la chaine
@P3('skoll-hati','bete',graine=57)
def skoll(s,clos):
    f=s.fond;[pts(f,[(a,b)],(230,240,255)) for a,b in((42,4),(36,12),(48,14),(40,72),(46,80),(6,46),(78,42))]
    halo(f,8,14,34,34,(255,190,60),1.3);halo(f,76,64,32,32,(120,170,255),1.1)
    for i in range(12): a=i/12*2*math.pi;facette(s,[(7+10*math.cos(a-.2),16+10*math.sin(a-.2)),(7+(17+3*(i%2))*math.cos(a),16+(17+3*(i%2))*math.sin(a)),(7+10*math.cos(a+.2),16+10*math.sin(a+.2))],'orpur',4.6,1)
    disc(s,7,16,10.4,'orpur',5)
    disc(s,77,66,11,'argent',4.8);[disc(s,a,b,c,'argent',3.4,0) for a,b,c in((74,63,2.4),(80,69,2),(75,71,1.4))]
    canide(s,41,58,'corbeau',.98,-1,-.02,9,'droite','glace',clos,pele=3)
    canide(s,43,21,'fauve',.98,1,.02,9,'droite','lave',clos,pele=3.2)
@P3('fafnir','feu',graine=58,neige=False)
def fafnir(s,clos):
    f=s.fond;f.c[:]=(f.c*.6).astype(np.uint8);halo(f,42,84,60,40,(255,190,40),.8);r='terre'
    m=abs(np.hypot((xx-42)/1.08,yy-44)-33)<8.6;e=np.hypot((xx-42)/1.08,yy-44)-33;s.pose(m,r,3-.18*e-.5*(xx>46),1);module(s,m&(np.hypot((np.arctan2(yy-44,xx-42)*9)%1.6-.8,(e%4.4-2.2)/2.6)>.92),r,-1.2)
    for a in np.linspace(math.pi*.95,math.pi*2.05,13): X,Y=42+44*math.cos(a),44+40*math.sin(a);meche(s,(X,Y),(X+3*math.cos(a),Y+4*math.sin(a)),(X+6*math.cos(a+.3),Y+6*math.sin(a+.3)),6,1,'sang',3.6)
    for q in(-1,1): [meche(s,(42+q*18,30+7*i),(42+q*(30-i),24+8*i),(42+q*(35-2*i),32+9*i),8,1.4,'sang',3.2-.4*q) for i in range(4)]
    # machoire basse, gueule
    facette(s,[(24,52),(60,52),(55,72),(48,79),(36,79),(29,72)],r,2,1);facette(s,[(27,53),(57,53),(52,69),(46,75),(38,75),(32,69)],'sang',1.2,1);facette(s,[(36,58),(48,58),(46,73),(42,70),(38,73)],'verre',4)
    [meche(s,(a,74-abs(a-42)*.3),(a,71),(a+(42-a)*.1,74-l),3.4,1,'os',5) for a,l in((32,10),(37,6),(47,6),(52,10))]
    # crane en coin, plaques taillees
    facette(s,[(21,24),(31,16),(53,16),(63,24),(65,38),(58,46),(56,56),(50,62),(34,62),(28,56),(26,46),(19,38)],r,3.2,1)
    facette(s,[(33,30),(42,28),(41,56),(33,54),(30,46)],r,5);facette(s,[(43,28),(51,30),(54,46),(51,54),(43,56)],r,3.6);facette(s,[(53,44),(64,37),(58,46),(56,56),(51,61)],r,2);facette(s,[(31,44),(20,37),(26,46),(28,56),(33,61)],r,4)
    for j in range(5): fente(s,[(35+j*.3,33+4*j),(42,35.6+4*j),(49-j*.3,33+4*j)],r,1)
    for q in(-1,1):
        facette(s,[(42+q*3,55),(42+q*8,51),(42+q*12,55),(42+q*8,59)],r,4.4-.8*q,1);facette(s,[(42+q*5,55),(42+q*8,53),(42+q*9,56),(42+q*6,57)],'noir',1)
        meche(s,(42+q*9,53),(42+q*22,50),(42+q*20,60),4,1,'verre',4.4)   # l'haleine de venin
        if clos: fente(s,[(42+q*8,40),(42+q*13,39),(42+q*19,34)],r,0,2)
        else: facette(s,[(42+q*7,41),(42+q*10,35),(42+q*19,31),(42+q*18,37),(42+q*12,41)],'orpur',5,1);X=42+q*13;s.pose((abs(xx-X)<1.2)&(abs(yy-36.6)<3.6),'noir',1.,0);pts(s,[(X-3,35.4)],(255,255,255));halo(s,X,36,8,6,(255,190,40),.35)
        [fente(s,[(42+q*(18+i),41+4*i),(42+q*(14+i),45+4*i)],r,1) for i in range(3)]
    for a,l in((28,8),(32,12),(37,6),(42,5),(47,6),(52,12),(56,8)): meche(s,(a,58+(4-abs(a-42)*.2)*.8),(a,63),(a+(42-a)*.06,60+l),3.8,1,'os',5.4)
    # le heaume de terreur
    facette(s,[(17,33),(19,16),(28,6),(42,2),(56,6),(65,16),(67,33),(58,27),(47,31),(42,39),(37,31),(26,27)],'fer',3,1);facette(s,[(20,28),(22,16),(30,8),(40,4),(38,27),(27,24)],'fer',5);facette(s,[(48,5),(56,9),(63,18),(64,28),(57,24),(47,27)],'fer',2)
    for a in range(8): t=a*math.pi/4;c,z=math.cos(t),math.sin(t);fente(s,[(42,16),(42+10*c,16+9*z)],'orpur',5);X,Y=42+7*c,16+6.4*z;fente(s,[(X-2.4*z,Y+2.4*c),(X+2.4*z,Y-2.4*c)],'orpur',5)
    disc(s,42,16,2,'lave',5)
    e=np.random.default_rng(8);[disc(s,x,83-7*(abs(x-42)/42)**2*1.6+y,2.8,'orpur',4.4) for x,y in zip(e.permutation(np.linspace(1,83,34)),e.uniform(-3,4,34))];m=abs(np.hypot((xx-68),(yy-74)*1.4)-5)<1.6;s.pose(m,'lave',5,1)
# ================================================================ les sagas
@P3('signy','homme',graine=59)
def signy(s,clos):
    halo(s.fond,42,70,60,60,(255,110,30),.7)
    cheveux_dos(s,43,33,'ours',30,18,2.4)
    epaules(s,'prune',62)
    q=visage(s,43,33,'clair','f',age=2,yeux='f_dur',iris='ambre',so='ours',nez='f_long',bouche='dure',fo=(.96,1.08,1.16,1.3,1.03),clos=clos,front=1.8,tour=.7,regard=1,ec=-.3)
    cheveux(s,43,33,'ours','couronne',3.2)
    for i,(a,b) in enumerate(((30,24),(27,29),(56,22),(59,28))): meche(s,(a,b),(a+(a-43)*.4,b+8),(a+(a-43)*.2,b+20),2.6,1,'ours',3.4)
    pencher(s,.04);torque(s,64,'orpur',12)
    flammes(s,20,82,87,24,n=9,g=3);halo(s,52,84,40,24,(255,120,30),.35)
    # le bol de miel envoye dans la foret
    facette(s,[(1,62),(25,62),(23,76),(17,82),(8,82),(3,76)],'bois2',3.4,1);fente(s,[(4,69),(22,69)],'bois2',6);[fente(s,[(4+4*i,73),(6+4*i,71),(8+4*i,73)],'bois2',1) for i in range(5)]
    m=((xx-13)/11)**2+((yy-62)/3.4)**2<1;s.pose(m,'orpur',4.6-.1*(xx-13),1);[meche(s,(a,63),(a+.6,68),(a,63+l),4,2.4,'orpur',4.4,1) for a,l in((6,9),(11,14),(19,7))];pts(s,[(8,61),(9,61),(10,61),(10,72)],R['orpur'][6])
@P3('gunnar','homme',graine=60)
def gunnar(s,clos):
    cheveux_dos(s,40,33,'corbeau',36,20,2.5)
    epaules(s,'violet',62,'loup')
    q=visage(s,40,33,'clair',age=1,yeux='mince',iris='brun',so='corbeau',nez='crochu',bouche='dure',fo=(.98,.98,.94,.9,1.12),clos=clos,tour=.55,regard=-1,arc=1.4,ep=.7,front=-.8)
    moustache(s,q,'corbeau',12,10,4.6);[meche(s,(q['cx']+a,q['me']-5+abs(a)*.3),(q['cx']+a*.8,q['me']+3),(q['cx']+a*.2,q['me']+l),4,1.2,'corbeau',3.4-.2*a) for a,l in((-3,8),(3,8),(0,12))]
    cheveux(s,40,33,'corbeau','cote');bandeau_metal(s,40,33,'orpur','sang',-15,5,18);[disc(s,40+u*17,14-3*(1-u*u),2.2,'orpur',4.6) for u in(-.9,-.45,.45,.9)];pencher(s,-.05)
    # la harpe jouee dans la fosse
    [fente(s,[(60+3*i,48+1.4*i),(60+3*i,82-i)],'orpur',6) for i in range(6)];s.meche((56,84),(55,60),(60,44),4.4,3.4,'bois2',4.4,1,False);s.meche((58,45),(68,56),(82,44),4.4,4,'bois2',4.6,1,False);s.meche((56,84),(72,82),(82,46),5,3.6,'bois2',3.4,1,False);disc(s,82,44,3,'orpur',4)
    # les serpents
    def vip(P,r,tx,ty,q):
        L=[np.array(p,float) for p in P];X=[]
        for a,b,c in zip(L[::2],L[1::2],L[2::2]):
            for t in np.linspace(0,1,14): X.append((1-t)**2*a+2*t*(1-t)*b+t*t*c)
        d=np.min([np.hypot(xx-p[0],yy-p[1]) for p in X],0);k=np.argmin([np.hypot(xx-p[0],yy-p[1]) for p in X],0);s.pose(d<3.6,r,4.4-1.1*d+1.0*(d<1.2)-1.8*((k%6<2)&(d<2.4)),1)
        G=rep(tx,ty,1,q);facette(s,G([(4,-4),(-2,-4),(-9,0),(-9,2),(-2,4),(4,4)]),r,4.4,1);fente(s,G([(-9,1),(-1,1.6)]),r,0);pts(s,G([(-3,-2)]),(255,230,90));fente(s,G([(-10,1),(-13,1)]),'lave',3);pts(s,G([(-14,0),(-14,2)]),R['lave'][3])
    vip([(10,88),(-6,72),(10,62),(24,52),(12,40)],'sapin',12,38,-1);vip([(26,88),(18,76),(34,74),(50,74),(50,86)],'terre2',27,75,1)
@P3('volund','homme',graine=61)
def volund(s,clos):
    for q in(-1,1): # les ailes qu'il s'est faites
        for i in range(7): meche(s,(42+q*14,74),(42+q*(26+3*i),52-5*i),(42+q*(24+3.4*i),13-2*i+(i>3)*(i-3)*9),9,2.6,'blanc',2.9-.4*q);
        for i in range(5): meche(s,(42+q*18,76),(42+q*(28+3*i),66-4*i),(42+q*(27+4*i),42-2*i+(i>2)*(i-2)*7),8,2.4,'crin',3.2-.4*q)
    epaules(s,'cuir',62,larg=31);facette(s,[(32,62),(52,62),(48,86),(36,86)],'laine',3,1)
    q=visage(s,42,33,'neige',age=1,yeux='mince',iris='ambre',so='corbeau',nez='fin',bouche='narquois',fo=(1.02,1.02,.9,.8,1.05),clos=clos,front=1.,regard=1,arc=1.2,ep=.75,tour=-.35)
    barbe(s,q,'corbeau','rase');meche(s,(q['cx'],q['me']-4),(q['cx']-2,q['me']+2),(q['cx'],q['me']+8),6,1.2,'corbeau',3)
    [fente(s,q['T'](L),'noir',2) for L in([(-13,8),(-9,10)],[(9,-14),(12,-12)],[(11,9),(9,12)])]   # suie
    cheveux(s,42,33,'corbeau','arriere');meche(s,(50,16),(60,22),(57,40),3.4,1,'corbeau',3.6);bandeau_metal(s,42,33,'cuir',None,-14,3)
    # les anneaux d'or rouge enfiles sur un lien de tille
    fente(s,[(24,64),(30,76),(42,81),(54,76),(60,64)],'os',4)
    for x,y in((26,69),(31,75),(37,79),(43,80),(49,78),(55,73),(59,67)): m=abs(np.hypot(xx-x,yy-y)-3.2)<1.3;s.pose(m,'lave',4.4-.22*((xx-x)+(yy-y)),1)
    hampe(s,9,56,86,'bois2',2);facette(s,[(-1,46),(3,43),(17,43),(22,48),(17,56),(3,56),(-1,53)],'fer',3.4,1);facette(s,[(3,43),(17,43),(21,47),(0,47)],'fer',5.4);main(s,9,74,'neige')
@P3('angantyr','mort',graine=62,braise=False)
def angantyr(s,clos):
    f=s.fond;f.c[:]=(f.c*.7).astype(np.uint8);flammes(f,0,84,88,66,'follet',11,3,5);halo(f,42,60,60,60,(40,220,180),.7)   # les feux du tertre
    cheveux_dos(s,42,32,'loup',44,21,2.2)
    epaules(s,'fer',62,'loup')
    q=visage(s,42,32,'cendre',age=2,yeux='dur',iris='mort',so='loup',nez='casse',bouche='dure',fo=(1.02,1.1,.96,1.1,1.04),clos=clos,front=1.2,ep=1.2)
    for d in(-1,1): facette(s,q['T']([(d*14,8),(d*7,11),(d*9,18),(d*12,17)]),'cendre',1.4);[fente(s,q['T']([(d*(8+1.6*i),10.6),(d*(8.6+1.4*i),16)]),'cendre',3) for i in range(3)]
    if not clos: [halo(s,q['T']([(d*7.6,0)])[0][0],32,6,4,(80,255,200),.8) for d in(-1,1)]
    barbe(s,q,'loup','courte');[meche(s,(42+a,58),(42+a*1.1,66),(42+a*1.2,72+3*(i%2)),4,1,'loup',2.8) for i,a in enumerate((-9,-4.5,0,4.5,9))]
    for u in(-1,1,-.6,.6,-.2,.25): meche(s,(42+u*7,9),(42+u*17,8+4*u*u),(42+u*18,30+4*abs(u)),7,1.4,'loup',3.-.3*u)
    cicatrice(s,42,32,[(-3,-15),(-6,-8),(-4,-4)],'cendre')
    # Tyrfing, garde d'or, serree sur la poitrine
    a=.0;G=rep(18,46)
    facette(s,[(12,44),(12,8),(18,0),(18,44)],'argent',5.6,1);facette(s,[(18,0),(24,8),(24,44),(18,44)],'argent',3.4,1);fente(s,[(18,6),(18,43)],'argent',2);[rune(s,17.4,10+9*i,'follet') for i in range(4)]
    facette(s,[(5,44),(31,44),(29,50),(7,50)],'orpur',4,1);[fente(s,[(9+5*i,49),(11+5*i,45.6)],'orpur',1) for i in range(4)];hampe(s,18,50,76,'orpur',2.4);disc(s,18,78,4.4,'orpur',4.4);disc(s,18,78,1.6,'sang',4);[main(s,18,y,'cendre') for y in(58,)];[fente(s,[(14,55+3*i),(20,54.6+3*i)],'cendre',5) for i in range(3)]
@P3('helgi','homme',graine=63,braise=False)
def helgi(s,clos):
    f=s.fond;halo(f,42,20,50,40,(90,140,230),.7)
    # sa flotte : une voile rayee et une proue
    facette(s,[(60,6),(86,3),(86,46),(58,44)],'os',4,1);[facette(s,[(60+i*7,6-i*.8),(63.6+i*7,5.6-i*.8),(62+i*7,45),(58.4+i*7,44.6)],'sang',3.8) for i in range(4)];hampe(s,72,-2,60,'bois2',1.2)
    cheveux_dos(s,40,33,'fauve',40,20,2.6)
    epaules(s,'bleu',62,'crin')
    q=visage(s,40,33,'neige',age=0,yeux='noble',iris='glace',so='fauve',nez='droit',bouche='ferme',fo=(1.04,1.02,1.12,1.3,1.02),clos=clos,tour=-.55,regard=-1,front=-.6,ep=.9,doux=True)
    barbe(s,q,'fauve','rase');cheveux(s,40,33,'fauve','milieu',3.2)
    for a,b in((26,16),(31,12),(37,10),(44,11),(51,14),(55,20),(24,24),(22,32),(57,30),(21,42),(58,40),(24,50),(56,50)): pts(s,[(a,b),(a+1,b),(a+2,b+2),(a-1,b+3)],(200,230,244));pts(s,[(a,b)],(255,255,255))   # les cheveux pleins de givre
    [meche(s,(a,b),(a,b+4),(a+.4,b+l),2.6,1,'banquise',5) for a,b,l in((22,48,9),(26,54,8),(57,48,9),(53,55,7))]
    for L in([(-10,-12),(-9,-6)],[(9,4),(8,11)],[(-6,8),(-7,14)],[(3,-15),(4,-11)]): fente(s,q['T'](L),'sang',4);pts(s,q['T'](L[1:]),R['sang'][5])   # rosee des tues
    facette(s,[(33,64),(51,64),(43,80)],'fer',3,1);[pts(s,[(38+2*i,66+3*j)],R['fer'][5]) for j in range(3) for i in range(6-j)];facette(s,[(41,70),(48,68),(45,79)],'sang',4,1);pencher(s,-.03)
    s.forme([(0,88),(1,66),(6,54),(4,46),(8,38),(16,36),(20,42),(17,47),(12,46),(15,56),(14,70),(20,88)],'bois2',6,lisse=False,amb=2.4);disc(s,12.4,42,3,'orpur',4.4);pts(s,[(12,42)],(10,10,14));[fente(s,[(3+i*.6,60+6*i),(12,57+6*i)],'orpur',4) for i in range(5)];fente(s,[(18,43),(23,45)],'lave',3)
@P3('starkad','homme',graine=64)
def starkad(s,clos):
    fd=s.fond;halo(fd,42,20,50,40,(120,150,170),.5)
    for d in(-1,1): [meche(s,(43+d*13,17+4*i),(43+d*(23+i),24+6*i),(43+d*(20-i),46+7*i),7,1.4,'blanc',2.7-.3*d) for i in range(4)]
    epaules(s,'terre2',63,'ours')
    q=visage(s,43,34,'tanne',age=2,yeux='mince',iris='gris',so='blanc',nez='casse',bouche='dure',fo=(1.02,1.16,1.3,1.7,1.06),clos=clos,front=.4,ep=1.35,tour=.45,regard=1,ec=.4)
    for L in([(-12,-15),(-8,-6),(-11,3),(-7,12)],[(4,-19),(1,-10)],[(8,8),(13,14)],[(-9,18),(-5,23)],[(10,-14),(13,-9)]): cicatrice(s,q['cx'],34,L)
    fente(s,[(33,30),(37,31)],'tanne',1)
    moustache(s,q,'blanc',14,16,6);barbe(s,q,'acier','rase');[meche(s,(43+u*7,14),(43+u*10,9),(43+u*17,13),3.4,1,'blanc',4) for u in(-1,.1,.8)]
    # le roseau qui devient lance
    m=(abs(xx-9)<2)&(yy>40);s.pose(m,'mousse2',4.6-(xx-8)*.6-2*((yy%11)<1.4),1);hampe(s,9,26,42,'bois2',1.8);facette(s,[(4,24),(9,0),(9,29)],'fer',5.6,1);facette(s,[(9,0),(14,24),(9,29)],'fer',2.8,1);[meche(s,(9,60+9*i),(9+e*5,54+9*i),(9+e*9,56+9*i),3.4,1,'mousse2',4.4) for i in range(3) for e in((-1)**i,)]
    # la corde de Vikar
    tresse(s,[(74,-2),(74,24)],4.6,'os',None,False);m=abs(np.hypot((xx-74)/.78,yy-38)-11)<2.2;s.pose(m,'os',4-.9*((xx+yy)%5<1.8)-.05*(xx-74),1);facette(s,[(71,20),(77,20),(77.6,29),(70.4,29)],'os',4,1);[fente(s,[(71,22+2.6*i),(77,21+2.6*i)],'os',1) for i in range(3)]
@P3('bodvar-bjarki','homme',graine=65)
def bodvar(s,clos):
    r='ours'
    # son esprit, un ours immense, se dresse au-dessus de lui
    for i in range(13): u=i/6-1;a=math.pi*.5*(1+u*1.3);X,Y=42-28*math.cos(a),36-28*math.sin(a);meche(s,(X,Y),(X-9*math.cos(a),Y-7*math.sin(a)+3),(X-14*math.cos(a),Y-9*math.sin(a)+10),12,1.6,r,2.8-.5*u)
    for q in(-1,1): disc(s,42+q*24,9,8,r,3.2-.4*q);disc(s,42+q*23.4,10,4,'chatain',2.4)
    facette(s,[(12,26),(18,10),(32,3),(52,3),(66,10),(72,26),(70,44),(14,44)],r,3,1);facette(s,[(14,25),(20,11),(33,4),(41,4),(38,22),(24,24)],r,4.4);facette(s,[(44,4),(52,4),(64,11),(70,25),(58,23),(46,22)],r,3.4)
    for a,b in((22,18),(28,12),(34,16),(50,14),(56,12),(62,19),(18,30),(66,30)): fente(s,[(a,b),(a+(42-a)*.1,b+4)],r,1);fente(s,[(a-1,b),(a-1+(42-a)*.1,b+4)],r,5)
    facette(s,[(31,14),(53,14),(58,26),(54,34),(30,34),(26,26)],'terre2',4,1);facette(s,[(32,15),(42,15),(41,27),(28,27)],'terre2',5.2);facette(s,[(35,20),(49,20),(48,26),(42,29),(36,26)],'noir',2.6,1);fente(s,[(37,21),(43,21)],'noir',6)
    for q in(-1,1):
        X=42+q*18
        if clos: fente(s,[(X-4,20),(X+4,20)],r,0,2)
        else: disc(s,X,20,2.8,'lave',5);pts(s,[(X-1,19)],(255,255,230));halo(s,X,20,8,6,(255,150,40),.4)
        fente(s,[(42+q*13,17),(42+q*18,15.4),(42+q*24,17)],r,1,2)
    for a,l in((29,9),(34,5),(50,5),(55,9)): meche(s,(a,32),(a,35),(a,32+l),4,1,'os',5.4)
    cheveux_dos(s,42,54,'chatain',26,17,2.6);epaules(s,'laine',76)
    # lui, immobile, les yeux mi-clos
    q=visage(s,42,53,'hale2',age=1,yeux='las',iris='ambre',so='chatain',nez='large',bouche='ferme',fo=(1.06,1.08,1.16,1.3,.86),k=.86,clos=clos,front=-.6,ec=.3)
    barbe(s,q,'chatain','courte');cheveux(s,42,53.5,'chatain','court')
    for a,l in((29,9),(34,5),(50,5),(55,9)): meche(s,(a,32),(a,35),(a,33+l),4,1,'os',5.4)
@P3('skuld-of-lejre','mort',graine=66,braise=False)
def skuld(s,clos):
    f=s.fond;halo(f,42,40,60,60,(150,70,230),.8)
    for x,y,k in((11,38,.62),(73,36,.62)): # les morts qu'elle releve
        s.forme([(x-17,88),(x-15,y+22),(x-6,y+13),(x+6,y+13),(x+15,y+22),(x+17,88)],'loup',6,lisse=False,amb=1.2);visage(s,x,y,'cendre',age=2,yeux='p',iris='mort',so='loup',nez='casse',bouche='dure',k=k,clos=False,sourcils=True)
        facette(s,[(x-11,y-3),(x-10,y-11),(x,y-17),(x+10,y-11),(x+11,y-3),(x,y-6)],'fer',2.6,1);fente(s,[(x-8,y-9),(x-1,y-14)],'fer',4);[halo(s,x+d*4.6,y,4.4,3.4,(200,90,255),1.1) for d in(-1,1)]
    cheveux_dos(s,42,33,'noir',48,19,2.8)
    epaules(s,'violet',63,'noir',larg=30)
    q=visage(s,42,33,'neige','f',yeux='f',iris='violet',so='noir',nez='f_long',bouche='sourire',fo=(1.02,1.04,.84,.7,1.1),clos=clos,front=1.4,arc=2,regard=-1,tour=.2,levres='prune',ec=.3)
    cheveux(s,42,33,'noir','bandeau',3.2)
    for q_ in(-1,1): facette(s,[(42+q_*17,32),(42+q_*25,24),(42+q_*21,38)],'neige',4-.7*q_,1)   # sang d'elfe
    bandeau_metal(s,42,33,'argent','violet',-14,3.4,17);[meche(s,(42+a,17-2*(1-(a/16)**2)),(42+a,13),(42+a*1.1,8+abs(a)*.3),3.4,1,'argent',4.6) for a in(-13,-7,7,13)]
    # le baton de seidr
    hampe(s,26,58,86,'fer',1.6);s.forme([(26,38+18),(30,60),(31,66),(28,72),(24,72),(21,66),(22,60)],'violet',4,amb=2.8,lisse=False);[fente(s,[(26+a*.4,55),(26+a,64),(26+a*.4,73)],'fer',5) for a in(-5,-2,2,5)];halo(s,26,64,11,12,(200,110,255),.8)
@P3('thora','homme',graine=67)
def thora(s,clos):
    # le petit serpent devenu si grand qu'il fait le tour de la maison
    f=s.fond;d=np.hypot((xx-42),yy-40);e=d-34;th=np.arctan2(yy-40,xx-42);m=abs(e)<7.6;s.pose(m,'sapin',3.7-.17*e*np.where(xx+yy<82,-1,1)+.6*(1-abs(e)/7),1);module(s,m&(np.hypot((th*7.4+.5*(np.floor(e/3.4)%2))%1-.5,(e/3.4)%1-.5)>.56),'sapin',-1.4);v=m&(e<-3.8);s.pose(v,'orpur',4.2-1.6*((th*13)%1<.24),0)
    cheveux_dos(s,42,36,'ble',44,18,3)
    epaules(s,'sang',64,larg=32)
    q=visage(s,42,36,'clair','f',yeux='f_grand',iris='bleu',so='ble',nez='f_court',bouche='ferme',fo=(1.06,1.08,1.02,.9,.92),clos=clos,tour=.65,regard=1,front=-1.2,arc=.8,k=.95)
    x,y=q['T']([(9,7)])[0];halo(s,x,y,4,3,(255,70,70),.2)
    cheveux(s,42,36.6,'ble','milieu',3.5);bandeau_metal(s,42,36,'orpur','sapin',-13,3.4,16.6);tresse(s,[(26,44),(23,58),(26,72)],8.4,'ble','orpur');pencher(s,-.06)
    for x0 in(-1,1): [fente(s,[(42+x0*(5+5*i),68+2*i),(42+x0*(8+5*i),72+2*i),(42+x0*(5+5*i),76+2*i),(42+x0*(2+5*i),72+2*i),(42+x0*(5+5*i),68+2*i)],'orpur',5) for i in range(5)];pts(s,[(42+x0*(5+5*i),72+2*i) for i in range(5)],R['orpur'][6])   # la robe brodee d'or
    G=rep(66,64,1.05,1,.12);facette(s,G([(16,-8),(4,-9),(-6,-7),(-15,-1),(-16,3),(-8,6),(4,8),(16,8)]),'sapin',3.4,1);facette(s,G([(15,-8),(4,-9),(-6,-7),(-15,-1),(-6,-2),(5,-4),(15,-4)]),'sapin',5);facette(s,G([(-15,3),(-8,6),(4,8),(16,8),(15,5),(4,4)]),'orpur',4);fente(s,G([(-15,2),(-4,3),(5,1)]),'sapin',0)
    [fente(s,G([(6+4*i,-6+4*j+(i%2)*2),(8+4*i,-4+4*j+(i%2)*2)]),'sapin',1) for i in range(3) for j in range(3)];fente(s,G([(-16,2),(-21,3),(-24,1)]),'lave',3);fente(s,G([(-21,3),(-24,5)]),'lave',3)
    if clos: fente(s,G([(-6,-2),(0,-3)]),'sapin',0,2)
    else: disc(s,*G([(-3,-2.6)])[0],2.6,'lave',5);x,y=G([(-3,-2.6)])[0];fente(s,[(x,y-2),(x,y+2)],'noir',1)
    e=np.random.default_rng(5);[disc(s,x,83-1.5*y,2.4,'orpur',4.4) for x,y in zip(np.linspace(48,83,13),e.random(13))]
@P3('grettir','homme',graine=68)
def grettir(s,clos):
    f=s.fond;f.c[:]=(f.c*.45).astype(np.uint8);disc(f,67,14,9,'argent',5);[disc(f,a,b,c,'argent',3.6,0) for a,b,c in((64,12,2),(70,17,1.6))]
    facette(f,[(46,22),(58,10),(63,12),(74,18),(80,11),(84,16),(84,24),(60,24)],'nuit',2)
    # les yeux de Glam, dans le noir
    for q in(-1,1): X=73+q*6;facette(f,[(X-4.6,34-q*1.6),(X,31),(X+4.6,34+q*1.6),(X,37)],'follet',5,1);fente(f,[(X,32),(X,35)],'noir',0);halo(f,X,34,11,9,(90,255,210),.9)
    cheveux_dos(s,35,36,'feu',24,18,2.4)
    epaules(s,'laine',64)
    q=visage(s,35,36,'hale2',age=1,yeux='vif',iris='bleu',so='feu',nez='large',bouche='dure',fo=(1.1,1.12,1.18,1.4,.9),clos=clos,front=-1.4,tour=.9,regard=1,ec=.8,ep=.95)
    for u,v in((-11,6),(-8,8),(-12,9),(-6,6),(9,6),(12,8),(6,8),(-2,4),(2,6),(-4,-12),(5,-11),(0,-15),(9,-13)): pts(s,q['T']([(u,v)]),R['hale2'][3])   # taches de rousseur
    barbe(s,q,'feu','rase');cheveux(s,35,36,'feu','cote',2.9);[meche(s,(35+a,14),(35+a*1.4,9),(35+a*1.7+3,11),4,1,'feu',3.6) for a in(-8,-2,5)]
    cicatrice(s,q['cx'],36,[(-7,-15),(-10,-9)],'hale2')
    [meche(s,(35+u*20,66+3*u*u),(35+u*24,73),(35+u*22,82),9,1.6,'laine',2.8-.5*u) for u in(-1,1,-.6,.6,-.2,.3)]
    # la courte epee du tertre de Kar : un seul tranchant
    facette(s,[(62,72),(62,50),(66,43),(70,52),(70,72)],'fer',5,1);facette(s,[(67,46),(70,52),(70,72),(67,72)],'fer',2.4);fente(s,[(64,51),(64,70)],'fer',6);facette(s,[(58,71),(74,71),(74,76),(58,76)],'orpur',4,1);hampe(s,66,76,86,'cuir',2.6);main(s,66,82,'hale2')
def vue3(L,f,k=4,col=5):
    li=(len(L)+col-1)//col;o=Image.new('RGB',(col*84*k,li*(84*k+68)),(24,22,30))
    for j,(i,d,a) in enumerate(L): im=Image.fromarray(a);x,y=j%col*84*k,j//col*(84*k+68);o.paste(im.resize((84*k,)*2,0),(x,y));o.paste(im.resize((168,168),0).resize((64,64),Image.LANCZOS),(x+4,y+84*k+2))
    o.save(f)
if __name__=='__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)));A=sys.argv[1:];L=[ecrire(i) for i in(A or MIENS)];print([(i,d) for i,d,_ in L])
    if A: vue3(L,f'{E1}/w/vn3.png')
    else: planche(MIENS,f'{E1}/vue-visages-nord-3.png');[vue3(L[i:i+10],f'{E1}/w/vn3-{i//10}.png') for i in range(0,len(L),10)]
