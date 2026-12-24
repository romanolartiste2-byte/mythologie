"""premier lot nordique : 24 portraits. python3 lot1.py [id ...] -> avatars/, clins/ ; sans argument, tout + la planche"""
from tetes import *
from tetes import _i,_j
R['nidh']=hx('04040c 0c1030 181e4e 283274 4452a0 7484c8 b8c4f0');R['orpale']=hx('140e0a 5a4024 9c7a40 d0ae68 f0d898 fcf0c4 ffffff');R['hale2']=hx('0c0608 47282a 78463a a86e52 cc9672 e8c09a fbe4c6')
E1=os.environ.get('SORTIE','sortie')
def corbeau(s,x,y):
    F=lambda P:[(x+a,y+b) for a,b in P]
    facette(s,F([(-8,22),(-8,10),(-4,2),(6,3),(11,14),(13,40),(0,40)]),'corbeau',1.6,1)
    [meche(s,*F([(1+2*i,9+3*i),(4+2*i,18+4*i),(8+i,32+2*i)]),6,1.6,'corbeau',3.4-.4*i) for i in range(4)]
    [fente(s,F([(-7+3*j,13+4*i+j),(-5+3*j,15+4*i+j)]),'corbeau',4) for i in range(4) for j in range(2)]
    facette(s,F([(-9,1),(-8,-6),(-3,-10),(4,-9),(8,-3),(6,6),(-3,7)]),'corbeau',2.4,1);facette(s,F([(-8,-5),(-3,-9),(3,-8),(-1,-5),(-7,-3)]),'corbeau',4.6)
    facette(s,F([(-8,-5),(-14,-4),(-18,0),(-18,5),(-12,3.6),(-7,4)]),'noir',3,1);fente(s,F([(-17,1.6),(-8,.6)]),'noir',0);fente(s,F([(-14,-3),(-9,-3.8)]),'noir',6)
    disc(s,x-3.5,y-2.5,1.8,'orpur',5);pts(s,F([(-4,-3)]),(8,8,10))
@portrait('odin','ase',graine=5)
def odin(s,clos):
    cheveux_dos(s,42,37,'acier',44)
    epaules(s,'nuit',64,'loup');hampe(s,8,22,r='bois2');facette(s,[(3,22),(8,1),(8,25)],'fer',5,1);facette(s,[(8,1),(13,22),(8,25)],'fer',2.6,1);fente(s,[(8,4),(8,22)],'fer',6)
    q=visage(s,42,37,'tanne',age=2,yeux='dur',iris='glace',so='argent',nez='casse',clos=clos,borgne=1)
    # l'oeil laisse au puits de Mimir : paupiere fermee par le temps
    facette(s,[(44,34),(48,32),(56,33),(57,38),(52,41),(46,40)],'tanne',2);fente(s,[(45,37),(50,38.4),(56,36.6)],'tanne',0);fente(s,[(46,36),(50,37.2),(55,35.4)],'tanne',4);[fente(s,[(a,37.5),(a,40)],'tanne',1) for a in(48,51,54)]
    barbe(s,q,'argent','longue')
    for d in(-1,1): meche(s,(42+d*16,26),(42+d*21,36),(42+d*18,52),6,1.6,'acier',3)
    corbeau(s,73,48)
    # le grand chapeau de voyageur, pointe cassee
    facette(s,[(27,20),(29,9),(36,2),(47,0),(58,3),(63,9),(54,9),(57,20)],'laine',3,1);facette(s,[(30,17),(32,9),(38,4),(47,2),(40,9),(39,18)],'laine',4.4);facette(s,[(47,2),(58,4),(62,8),(54,8),(48,6)],'laine',2);facette(s,[(48,8),(54,9),(56,18),(49,18)],'laine',1.8);fente(s,[(44,6),(50,8),(55,8)],'laine',0)
    facette(s,[(28,16),(56,16),(58,20),(27,20)],'cuir',3,1);pts(s,[(32+4*i,17.6) for i in range(6)],R['argent'][5])
    facette(s,[(3,24),(14,19),(28,19),(42,21),(57,19),(70,18),(81,22),(72,28),(57,28),(42,30),(27,29),(12,29)],'laine',3,1);facette(s,[(3,24),(14,19),(28,19),(42,21),(42,24),(27,23),(14,22)],'laine',4.6);facette(s,[(12,28),(27,27),(42,28.6),(57,27),(72,27),(57,28.6),(42,30.4),(27,29.6)],'laine',1)
    fibule(s,20,75)
@portrait('thor','ase',graine=8)
def thor(s,clos):
    cheveux_dos(s,42,33,'feu',46,22)
    epaules(s,'sang',62,'ours')
    q=visage(s,42,33,'rougeaud',age=1,yeux='dur',iris='glace',so='feu',nez='casse',fo=(1.04,1.06,1.16,1.3,1),clos=clos,front=1)
    barbe(s,q,'feu','tresses');cheveux(s,42,33,'feu','arriere')
    # Mjollnir, manche court
    hampe(s,12,52,80,'cuir',2.4);[fente(s,[(9.6,56+4*i),(14.4,54+4*i)],'cuir',5) for i in range(6)]
    facette(s,[(0,34),(3,30),(22,30),(25,34),(25,46),(21,52),(3,52),(0,46)],'fer',3,1);facette(s,[(3,30),(22,30),(24,34),(1,34)],'fer',5.4);facette(s,[(1,46),(24,46),(21,51),(3,51)],'fer',1.8);facette(s,[(19,35),(24,35),(24,46),(19,46)],'fer',2)
    for a in range(4,20,5): fente(s,[(a,37),(a+2.5,43),(a+5,37)],'orpur',5);fente(s,[(a,43),(a+2.5,37),(a+5,43)],'orpur',3)
    eclair(s,[(3,27),(8,20),(5,17),(11,8)]);eclair(s,[(15,27),(18,22),(15,19),(19,14)])
@portrait('freyja','vane',graine=4)
def freyja(s,clos):
    cheveux_dos(s,42,33,'ble',46,20)
    epaules(s,'sang',62)
    for rang in range(3): # manteau de plumes de faucon
        for i in range(4):
            for d in(-1,1): x=42+d*(16+6.4*i);y=62+rang*6+i*1.6;meche(s,(x,y),(x+d*3,y+6),(x+d*2,y+12),7,2,'ours',3.4-.4*(d>0)+.3*(i%2));pts(s,[(x+d*2,y+7)],R['os'][5])
    q=visage(s,42,33,'clair','f',yeux='f_grand',iris='vert',so='chatain',nez='f',bouche='ferme',clos=clos,tour=.4,regard=-1,arc=1,fo=(1,1.02,.98,.95,.98))
    cheveux(s,42,33,'ble','cote');tresse(s,[(62,40),(65,56),(61,74)],9.6,'ble','orpur')
    a=q['T']([(-9,6)])[0];pts(s,[(a[0],a[1]-1),(a[0],a[1]),(a[0],a[1]+2)],R['orpur'][5]);pts(s,[(a[0],a[1]+1),(a[0]-1,a[1]+1)],R['orpur'][6])   # larme d'or rouge
    pencher(s,-.05)
    for i in range(9): u=i/4-1;disc(s,42+u*14,75-7*u*u,3 if i%2==0 else 2.3,'orpur' if i%2==0 else 'sang',4)   # Brisingamen
    s.forme([(42,73),(47,78),(42,84),(37,78)],'orpur',4,lisse=False,amb=2.8);disc(s,42,78.4,2,'lave',4)
@portrait('loki','geant',graine=6)
def loki(s,clos):
    cheveux_dos(s,42,33,'feu',34,20)
    epaules(s,'sapin',62);facette(s,[(33,62),(51,62),(42,76)],'noir',2,1)
    q=visage(s,42,33,'clair',age=0,yeux='vif',iris='vert',so='feu',nez='fin',bouche='narquois',fo=(1,1.03,.96,.82,.98),clos=clos,tour=.7,front=.6,ep=.6,arc=.8,regard=1,doux=True)
    for u,v in((-2.6,14.6),(.6,14.4),(3.6,13.8)): pts(s,q['T']([(u,v)]),R['clair'][3])   # traces du fil de Brokk
    cheveux(s,42,33,'feu','cote');tresse(s,[(23,36),(22,50),(24,62)],7,'feu','argent');pencher(s,.09)
    torque(s,64,'argent',13)
def sanglier(s,x,y):
    """Gullinbursti, hure de profil, soies d'or dressees"""
    F=lambda P:[(x+a,y+b) for a,b in P]
    for i in range(9): u=i/8;meche(s,*F([(-1+20*u,-7+5*u*u),(1+23*u,-14+6*u*u),(6+22*u,-20+9*u*u)]),4.6,1,'orpur',4.6)
    facette(s,F([(-15,3),(-9,-2),(-4,-9),(4,-11),(13,-8),(20,0),(20,22),(5,22),(0,13),(-8,11),(-15,10)]),'orpur',3,1)
    facette(s,F([(-14,3),(-9,-1),(-3,-8),(4,-10),(8,-8),(0,-2),(-6,3)]),'orpur',5);facette(s,F([(0,12),(8,4),(20,4),(20,22),(6,22)]),'orpur',2)
    facette(s,F([(-18,1),(-14,1),(-13,11),(-17,11)]),'terre2',4,1);pts(s,F([(-16.5,4),(-16.5,7)]),R['terre2'][0])
    fente(s,F([(-13,9),(-6,8),(-1,9)]),'orpur',0);meche(s,*F([(-7,9),(-11,5),(-9,-1)]),3.4,1.2,'os',5.4)
    facette(s,F([(5,-9),(10,-18),(14,-7),(9,-3)]),'orpur',4,1);facette(s,F([(8,-9),(10,-14),(12,-7)]),'terre2',3)
    facette(s,F([(-4,-5),(1,-6),(2,-2),(-3,-1)]),'noir',1);pts(s,F([(-2,-4),(-1,-4)]),(255,110,50))
@portrait('freyr','vane',graine=12)
def freyr(s,clos):
    cheveux_dos(s,42,32,'ble',40,20)
    epaules(s,'sapin',61);facette(s,[(33,61),(51,61),(42,74)],'os',4,1)
    q=visage(s,42,32,'clair',age=0,yeux='noble',iris='vert',so='ble',nez='droit',bouche='douce',fo=(1,1.02,1.08,1.2,.96),clos=clos,tour=-.4,arc=.6,ep=.8,ec=.4,doux=True)
    barbe(s,q,'ble','courte');cheveux(s,42,32,'ble','arriere');bandeau_metal(s,42,32,'orpur','sapin',-14,3.4,17);tresse(s,[(60,34),(63,48),(61,62)],7,'ble','orpur');pencher(s,.05)
    for i in range(3): # ble mur
        a=66+7*i;fente(s,[(a-2,84),(a,62),(a+i,46+i*3)],'orpur',2);[meche(s,(a+i*.8,58+i*2-4*j),(a+i*.8+e*3,56+i*2-4*j),(a+i*.8+e*2.4,52+i*2-4*j),2.6,1,'orpur',4.2) for j in range(4) for e in(-1,1)]
    sanglier(s,16,72)
@portrait('frigg','ase',graine=14)
def frigg(s,clos):
    s.forme([(16,82),(17,40),(20,20),(30,8),(42,4),(54,8),(64,20),(67,40),(68,82)],'blanc',12,lisse=False,amb=1.4,force=2.8)   # voile de lin
    epaules(s,'prune',64)
    q=visage(s,42,36,'clair','f',age=1,yeux='f_las',iris='bleu',so='chatain',nez='f_long',bouche='triste',fo=(1,.97,1.06,1.15,1.05),clos=clos,tour=-.5,regard=-1,front=-.8)
    cheveux(s,42,36,'ble','bandeau')
    for d in(-1,1):
        facette(s,[(42,6),(42+d*13,11),(42+d*21,24),(42+d*22,46),(42+d*20,80),(42+d*12,80),(42+d*17,48),(42+d*17,30),(42+d*11,18),(42,13)],'blanc',4.6 if d<0 else 3,1);fente(s,[(42+d*6,9),(42+d*15,17),(42+d*20,32),(42+d*20,62)],'blanc',3 if d<0 else 2);fente(s,[(42+d*18.6,50),(42+d*16,80)],'blanc',2)
    bandeau_metal(s,42,36,'orpur','bleu',-17,3.4,15.4);pencher(s,-.04);ovales(s,75,'orpur',('blanc','bleu','orpur'),15)
    hampe(s,8,14,86);s.forme([(5,16),(11,16),(15,28),(12,43),(4,43),(1,28)],'os',6,amb=2.3);[fente(s,[(1+abs(i-2),21+5*i),(8,24+5*i),(15-abs(i-2),20+5*i)],'os',2) for i in range(4)];fente(s,[(12,42),(17,56),(15,72)],'os',5);facette(s,[(4,17),(12,17),(12,20),(4,20)],'sang',4,1)   # quenouille
@portrait('sif','ase',graine=15)
def sif(s,clos):
    halo(s.fond,42,40,46,46,(255,200,70),.8)
    cheveux_dos(s,42,33,'orpur',50,24,3)
    epaules(s,'bleu',63)
    q=visage(s,42,33,'clair','f',yeux='f',iris='bleu',so='ble',nez='f',bouche='sourire',fo=(1.02,1.06,1.04,1.15,.94),clos=clos,ec=.5,arc=.5)
    cheveux(s,42,33,'orpur','couronne')
    for d in(1,-1):
        for i in range(4): meche(s,(42+d*(18+i*.4),32+9*i),(42+d*(28-i),39+9*i),(42+d*(19+i*.6),48+9*i),9,3,'orpur',3.5-.3*(d>0))
    for a,b in((20,30),(65,44),(17,58),(30,9),(60,16)): fente(s,[(a-2,b),(a+2,b)],(255,255,236));fente(s,[(a,b-2),(a,b+2)],(255,255,236))
    ovales(s,76,'argent',('orpur','bleu','orpur'),14)
@portrait('tyr','ase',graine=16)
def tyr(s,clos):
    cheveux_dos(s,42,33,'ours',26,19)
    epaules(s,'laine',61,'loup')
    q=visage(s,42,33,'tanne',age=1,yeux='dur',iris='gris',so='ours',nez='large',bouche='dure',fo=(1.06,1,1.16,1.6,.94),clos=clos,tour=-.6,regard=-1,ep=1.1)
    barbe(s,q,'ours','courte')
    for d in(-1,1): meche(s,(42+d*13,30),(42+d*17,34),(42+d*15,46),4,1.6,'ours',3-.3*d)
    cheveux(s,42,33,'ours','arriere')
    [cicatrice(s,42,33,L) for L in([(8,-14),(10,-9)],[(10,4),(13,11)],[(-13,2),(-9,8)])];pencher(s,-.03)
    # le poignet donne au loup
    s.forme([(3,86),(5,58),(17,58),(22,86)],'tanne',7,lisse=False,amb=2.3);facette(s,[(4,60),(5,44),(9,40),(14,40),(18,44),(19,60)],'os',4,1);facette(s,[(13,41),(18,44),(19,60),(13,60)],'os',2.6)
    for a in range(4): fente(s,[(4.6,45+4*a),(11,48+4*a),(18,44+4*a)],'os',2)
    facette(s,[(8,41),(14,41),(13,45),(9,46)],'sang',3);facette(s,[(2,62),(21,61),(22,67),(2,68)],'cuir',3,1);pts(s,[(5+4*i,64.6) for i in range(5)],R['argent'][5])
@portrait('baldr','ase',graine=17)
def baldr(s,clos):
    halo(s.fond,42,36,50,50,(255,236,170),1.2)
    for i in range(14):
        a=i/14*2*math.pi+.1;facette(s.fond,[(42+24*math.cos(a-.06),36+24*math.sin(a-.06)),(42+58*math.cos(a),36+58*math.sin(a)),(42+24*math.cos(a+.06),36+24*math.sin(a+.06))],'orpur',5)
    cheveux_dos(s,42,33,'orpale',38,20,3)
    epaules(s,'blanc',62);facette(s,[(33,62),(51,62),(42,74)],'orpur',4,1)
    q=visage(s,42,33,'clair',age=0,yeux='noble',iris='bleu',so='blanc',nez='droit',bouche='douce',fo=(1,.98,1,1,1),clos=clos,tour=.3,ep=.7,arc=1,front=-.5,doux=True)
    cheveux(s,42,33,'orpale','milieu',3.4);bandeau_metal(s,42,33,'orpur',None,-15,3);pencher(s,-.07)
    meche(s,(6,86),(12,68),(9,46),2.4,1.4,'mousse2',3);[meche(s,(9.5,76-8*i),(9+e*5,72-8*i),(9+e*9,75-8*i),4.6,1.6,'sapin' if (i+e)%3 else 'mousse2',4) for i in range(4) for e in(-1,1)];[disc(s,9+a,b,2.1,'blanc',4.6) for a,b in((-1,54),(4,62),(-3,68),(2,76))]   # le gui
    fibule(s,66,73,'orpur')
@portrait('heimdall','ase',graine=18)
def heimdall(s,clos):
    d=np.hypot(xx-42,(yy-86)*1.02)   # Bifrost
    for i,c in enumerate(((190,50,50),(236,130,50),(246,212,90),(80,180,110),(70,130,210),(130,90,190))): m=abs(d-(80-2.6*i))<1.4;s.fond.c[m]=c
    cheveux_dos(s,42,33,'blanc',40,20)
    epaules(s,'nuit',62);facette(s,[(33,62),(51,62),(42,80)],'fer',3,1)
    q=visage(s,42,33,'neige',age=1,yeux='vif',iris='or',so='blanc',nez='long',fo=(.98,1.02,1.04,1.1,1.02),clos=clos,tour=.8,regard=1,ep=.7,doux=True)
    barbe(s,q,'blanc','courte');a,b=q['T']([(0,16.4)])[0];a,b=int(a),int(b)   # demi-sourire ferme, trois dents d'or
    facette(s,[(a-5,b-1),(a+6,b-2),(a+7,b+2),(a+3,b+5),(a-3,b+5),(a-5,b+2)],'neige',4);fente(s,[(a-4,b+2),(a+2,b+2),(a+5,b),(a+6,b-2)],'neige',0);pts(s,[(a,b+1),(a+1,b+1),(a+2,b+1),(a+3,b)],R['orpur'][4]);pts(s,[(a+1,b+1),(a+3,b)],R['orpur'][6]);fente(s,[(a-2,b+4),(a+2,b+4)],'neige',2)
    cheveux(s,42,33,'blanc','milieu',3.3)   # dents d'or
    bandeau_metal(s,42,33,'orpur',None,-14,3)
    s.meche((16,84),(-4,66),(8,36),6,16,'os',3.2,1,False)   # Gjallarhorn
    m=((xx-9)/8.6)**2+((yy-35)/3.6)**2<1;s.pose(m,'orpur',4.4,1);m=((xx-9)/6)**2+((yy-35.2)/2)**2<1;s.pose(m,'noir',1.,0)
    for a,b,w in((5,48,7),(7,62,5.4)): facette(s,[(a-w,b),(a+w,b-1),(a+w,b+3),(a-w,b+4)],'orpur',4,1);[pts(s,[(a+i,b+1)],R['orpur'][1]) for i in(-4,-1,2,5) if abs(i)<w-1]
    fibule(s,66,73,'orpur')
@portrait('bragi','ase',graine=19)
def bragi(s,clos):
    cheveux_dos(s,42,33,'terre2',34,19)
    epaules(s,'prune',62)
    q=visage(s,42,33,'tanne',age=2,yeux='las',iris='brun',so='terre2',nez='long',bouche='douce',fo=(1.06,1.04,.96,1,.98),clos=clos,tour=.5,regard=-1,front=-1.2,arc=1)
    barbe(s,q,'terre2','longue')
    for d in(1,-1): [meche(s,(42+d*(12-4*i),13-i),(42+d*(19-2*i),14+4*i),(42+d*18,34+5*i),6,1.8,'terre2',3.2-.3*(d>0)) for i in(1,0)]
    pencher(s,.05)
    facette(s,[(1,80),(3,34),(9,28),(22,34),(22,39),(10,35),(8,40),(8,72),(19,76),(18,84),(3,86)],'chatain',4,1);fente(s,[(3,78),(4.6,37),(9.6,31),(20,36)],'chatain',6);facette(s,[(17,36),(22,36),(20,80),(15,80)],'chatain',3,1)
    [fente(s,[(9.6+2*i,38+i),(9.6+2*i,74+i)],'orpur',6) for i in range(4)];disc(s,8,30,3,'orpur',4);disc(s,8,78,2,'orpur',4)
@portrait('idunn','ase',graine=20)
def idunn(s,clos):
    cheveux_dos(s,42,32,'chatain',44,21,2.8)
    epaules(s,'sang',61)
    q=visage(s,42,32,'clair','f',yeux='f_grand',iris='vert',so='chatain',nez='f_court',bouche='sourire',fo=(1.03,1.1,1.04,1,.88),clos=clos,tour=-.3,ec=.4,arc=1.4,front=-.9)
    for d in(-1,1): a,b=q['T']([(d*9.5,7)])[0];halo(s,a,b,5,3.4,(255,60,60),.22);pts(s,[(a-2,b),(a+1,b),(a,b+2)],R['clair'][3])
    cheveux(s,42,32,'chatain','couronne')
    for a in(-14,-8,0,8,14): disc(s,42+a,14.6+abs(a)*.28,1.9,'blanc',4.6);pts(s,[(42+a,14.6+abs(a)*.28)],R['orpur'][4])
    pencher(s,.07)
    for a,b in((24,70),(36,67),(48,67),(60,70),(30,73),(42,72),(54,73)): # les pommes dans le coffret de frene
        disc(s,a,b,6,'orpur',3.9);pts(s,[(a-2.6,b-2.6),(a-1.6,b-3)],R['orpur'][6]);fente(s,[(a,b-5),(a+1,b-7)],'bois2',2)
    meche(s,(43,64),(47,61),(50,64),3.4,1,'mousse2',4.4)
    facette(s,[(13,75),(71,75),(69,86),(15,86)],'os',2.6,1);fente(s,[(14,76),(70,76)],'os',5);[fente(s,[(18+8*i,83),(22+8*i,79),(26+8*i,83)],'os',1) for i in range(6)];[facette(s,[(a,75),(a+4,75),(a+4,86),(a,86)],'argent',3.6,1) for a in(13,67)]
@portrait('skadi','geant',graine=21)
def skadi(s,clos):
    s.meche((70,86),(90,46),(66,4),4.4,2,'bois2',3.4);fente(s,[(70,84),(66,5)],'os',5)   # l'arc
    s.forme([(16,80),(15,40),(18,18),(30,6),(42,3),(54,6),(66,18),(69,40),(68,80)],'laine',12,lisse=False,amb=1.,force=2)
    epaules(s,'laine',64,'loup')
    q=visage(s,42,35,'neige','f',age=1.5,yeux='f_dur',iris='glace',so='corbeau',nez='f_long',bouche='dure',fo=(1,1.08,1.1,1.1,1.02),clos=clos,front=1.4,tour=.5,regard=1)
    cicatrice(s,42,35,[(9,-10),(12,-4)],'neige')
    for d in(-1,1): L=q['T']([(d*7,8),(d*14,6)]);halo(s,*L[0],5,3.4,(255,70,80),.22);fente(s,L,'bleu',4)
    cheveux(s,42,35,'corbeau','bandeau',3.2);pendantes(s,42,35,'corbeau',12,42,18,8)
    for i in range(19): u=i/18*2-1;a=math.pi/2*(1+u*1.25);X,Y=42-21*math.cos(a),34-26*math.sin(a);meche(s,(X,Y),(X-4*math.cos(a),Y-5*math.sin(a)),(X-3*math.cos(a)+3*u,Y-8*math.sin(a)+4),6.6,1.6,'blanc',3.4-.7*u)
    facette(s,[(3,86),(4,14),(7,6),(12,8),(11,16),(12,86)],'bois2',4,1);fente(s,[(7.6,14),(7.6,84)],'bois2',2);[fente(s,[(5,20+7*i),(7.6,23+7*i),(10,20+7*i)],'bois2',6) for i in range(4)]   # le ski
@portrait('njord','mer',graine=22)
def njord(s,clos):
    cheveux_dos(s,42,33,'acier',44,21,2.8)
    epaules(s,'mer',63,'corbeau')
    q=visage(s,42,33,'hale2',age=1,yeux='noble',iris='glace',so='argent',nez='droit',clos=clos,regard=1)
    barbe(s,q,'argent','tresses','orpur')
    for d in(1,-1): [meche(s,(42+d*(2+6*i),8+i),(42+d*(16+i),9+4*i),(42+d*18.4,30+7*i),7,2,'argent',3-.3*(d>0)) for i in(1,0)]
    bandeau_metal(s,42,33,'orpur','glace',-15,4.4)
    for d in(-1,1): disc(s,42+d*24,69,5,'orpur',4);pts(s,[(42+d*24,69)],R['orpur'][1]);[disc(s,42+d*(24-5*i),74+2.4*i,2,('lave','glace','blanc')[i-1],4) for i in(1,2)]
    # mouette de Noatun
    facette(s,[(69,50),(74,44),(80,46),(85,56),(85,66),(77,66),(71,60)],'blanc',5,1);facette(s,[(75,52),(85,57),(85,66),(79,62)],'acier',4,1);facette(s,[(66,42),(69,37),(75,37),(78,42),(77,50),(71,51)],'blanc',5.4,1);facette(s,[(61,44),(67,41),(67,46),(62,47)],'orpur',4,1);pts(s,[(70,41)],(10,10,16));pts(s,[(61,47)],R['lave'][3])
@portrait('hel','mort',graine=23,braise=False)
def hel(s,clos):
    cheveux_dos(s,42,33,'corbeau',50,21,2.4)
    epaules(s,'aile2',63)
    visage(s,42,33,'clair','f',age=1.5,yeux='f_las',iris='gris',so='corbeau',nez='f_long',bouche='ferme',fo=(1,1.02,.98,.95,1.04),clos=clos,front=.8)
    # la moitie bleu-noir : memes plans, autre rampe
    D=xx>42.6
    for r in('clair','levre'):
        M=[D&(s.c==np.array(R[r][k])).all(2) for k in range(7)]
        for k in range(7): s.c[M[k]]=R['bleui'][max(0,k-(k>2))]
    if not clos: facette(s,[(46,31),(53,30),(55,34),(51,36),(46,35)],'bleui',1);pts(s,[(49,33),(50,33),(49,32),(50,32)],(214,255,250));pts(s,[(48,32),(51,33),(48,33),(51,32)],(90,190,200))
    facette(s,[(50,40),(57,38),(56,46),(52,50)],'bleui',1.4);[fente(s,[(51+1.6*i,42+i*.6),(50.4+1.6*i,48)],'bleui',4) for i in range(3)];fente(s,[(46,16),(49,22),(47,27)],'bleui',1)
    cheveux(s,42,33,'corbeau','bandeau',3)
    for a in(-14,-8,0,8,14): meche(s,(42+a,17.6-(1-(a/17)**2)*3),(42+a*1.08,11-(a==0)*2),(42+a*1.16,6+abs(a)*.25-(a==0)*4),4.4,1,'os',4 if a<1 else 3)
    bandeau_metal(s,42,33,'fer',None,-15,4)
    fente(s,[(30,66),(36,71)],'argent',4);fente(s,[(54,66),(48,71)],'argent',3);disc(s,42,74,4.6,'argent',4);disc(s,42,74,2.4,'banquise',4)
@portrait('mimir','norne',graine=24)
def mimir(s,clos):
    halo(s.fond,42,70,50,40,(60,220,230),1)
    cheveux_dos(s,42,33,'blanc',40,22,2.6)
    q=visage(s,42,33,'cendre',age=2,yeux='las',iris='or',so='blanc',nez='crochu',bouche='douce',fo=(1.1,1,.94,1,1),clos=clos,cou=False,tour=-.4,front=-.8)
    barbe(s,q,'blanc','large')
    for d in(1,-1): [meche(s,(42+d*(13-3*i),12),(42+d*(20-i),16+3*i),(42+d*20,38+6*i),6,1.8,'blanc',3.4-.4*(d>0)) for i in(1,0)]
    cheveux(s,42,33,'blanc','milieu',3.2)
    for i,(u,v) in enumerate(((-6,-12),(-2,-13.4),(2,-13.4),(6,-12))): fente(s,[(41+u,33+v),(41+u,36+v)],(90,230,220));pts(s,[(42+u,33+v+(i%2))],(90,230,220))
    for d in(-1,1): [meche(s,(42+d*(12+3*i),70),(42+d*(17+4*i),62-3*i),(42+d*(21+3*i),52-2*i),4,1,'mousse2',3.6-.4*(d>0)) for i in range(4)]   # herbes qui le gardent
    # la margelle et l'eau, l'oeil d'Odin au fond
    m=((xx-42)/40)**2+((yy-76)/9)**2<1;s.pose(m,'abime',4.2-.9*np.sin(np.hypot((xx-42)/40,(yy-76)/9)*13)+BB*.5,1);m=(((xx-42)/41)**2+((yy-77)/10)**2>1)&(((xx-42)/46)**2+((yy-79)/14)**2<1)&(yy>76);s.pose(m,'pierre2',3.4-.8*(xx>42)-1.4*(xx%8<1),1)
    disc(s,42,77,4.6,'blanc',5);disc(s,42,77,2.6,'glace',4);disc(s,42,77,1.2,'noir',1,0);pts(s,[(40.6,75.4)],(255,255,255))
@portrait('ymir','geant',graine=25,braise=False)
def ymir(s,clos):
    for q in(-1,1): facette(s,[(42+q*16,86),(42+q*22,52),(42+q*34,46),(42+q*42,56),(42+q*42,86)],'pierre2',3.4 if q<0 else 2.2,1);facette(s,[(42+q*24,54),(42+q*34,47),(42+q*41,56),(42+q*30,60)],'banquise',6 if q<0 else 5)
    for u in np.linspace(-1,1,9): meche(s,(42+u*22,24+8*u*u),(42+u*28,8+14*u*u),(42+u*34,-4+26*u*u),12,1.4,'banquise',2.9-.6*u)
    visage(s,42,33,'banquise',age=2,yeux='dur',iris='glace',so='blanc',nez='large',bouche='dure',fo=(1.05,1.08,1.2,1.5,.95),k=1.32,clos=clos,cou=False)
    for L in([(24,14),(29,20),(27,25),(31,29)],[(58,12),(54,18),(57,22)],[(61,40),(56,45),(59,52)],[(22,42),(27,47)]): fente(s,L,'banquise',1);fente(s,[(a+1,b) for a,b in L],'banquise',6)
    for u in(-1,1,-.7,.7,-.4,.4,-.1,.2): meche(s,(42+u*21,18+4*u*u),(42+u*25,6+5*u*u),(42+u*29,-6+16*u*u),9,1.2,'banquise',4-.8*u)
    for i in sorted(range(11),key=lambda i:-abs(i-5)): u=i/5-1;L=(60+20*(1-abs(u)**1.3)+3*(i%2));meche(s,(42+u*20,49-8*abs(u)**1.6),(42+u*21,58),(42+u*17,L+4),7,1,'banquise',3.6-.6*u)
    [meche(s,(42+q*1,49),(42+q*11,48),(42+q*18,60),7,1,'blanc',3.4-.4*q) for q in(1,-1)]
    if not clos: [halo(s,42+q*10,33,7,4,(120,240,255),.7) for q in(-1,1)]
@portrait('surt','feu',graine=26,neige=False)
def surt(s,clos):
    halo(s.fond,42,50,60,50,(255,110,20),.9)
    for q in(-1,1): facette(s,[(42+q*12,86),(42+q*18,60),(42+q*32,56),(42+q*42,66),(42+q*42,86)],'basalte',3.4 if q<0 else 2.4,1);fente(s,[(42+q*22,62),(42+q*27,70),(42+q*24,76),(42+q*30,86)],'lave',4)
    for u in(-1,1,-.75,.75,-.5,.5,-.25,.25,0): meche(s,(42+u*17,22+6*u*u),(42+u*25,6+9*u*u),(42+u*22+3,-4+20*u*u),9,1.2,'lave',3.6);meche(s,(42+u*16,23+6*u*u),(42+u*20,14+9*u*u),(42+u*20+2,6+14*u*u),4.6,1,'lave',5,0)
    q=visage(s,42,35,'basalte',age=2,yeux='dur',iris='braise',so='lave',nez='casse',bouche='dure',fo=(1.04,1.04,1.2,1.4,1),k=1.14,clos=clos,front=1.4,cou=False)
    for L in([(28,18),(33,22),(31,26)],[(53,17),(50,22),(54,26)],[(24,41),(29,45),(27,51)],[(60,40),(56,46),(58,50)],[(40,17),(43,21)]): fente(s,L,'lave',3);pts(s,L[1:2],R['lave'][5])
    for u in(-1,1,-.6,.6,-.2,.25): meche(s,(42+u*17,20+3*u*u),(42+u*20,12+3*u*u),(42+u*21+4,2+7*u*u),7,1,'lave',4)
    barbe(s,q,'lave','flammes')
    for i in range(9): meche(s,(8,70-7*i),(8+(-1)**i*9,64-7*i),(8+(-1)**i*7,54-7*i),6,1,'lave',3.6)   # l'epee qui flambe
    facette(s,[(5,74),(5,10),(8,2),(8,74)],'lave',6,1);facette(s,[(8,2),(11,10),(11,74),(8,74)],'lave',4.6);facette(s,[(0,73),(17,73),(17,77),(0,77)],'fer',3,1);hampe(s,8,77,86,'cuir',2)
@portrait('sigurd','homme',graine=27)
def sigurd(s,clos):
    cheveux_dos(s,42,33,'chatain',38,21)
    epaules(s,'sang',62);facette(s,[(32,62),(52,62),(42,78)],'fer',3,1);[pts(s,[(36+2*i+(j%2),65+3*j)],R['fer'][1]) for j in range(4) for i in range(7-j) if abs(36+2*i-42)<9-2.4*j]
    q=visage(s,42,33,'clair',age=0,yeux='vif',iris='bleu',so='chatain',nez='droit',bouche='douce',fo=(1.02,1,1.12,1.3,1),clos=clos,front=.6,tour=.6,regard=1,ec=-.3,doux=True)
    barbe(s,q,'chatain','rase');cheveux(s,42,33,'chatain','cote')
    cicatrice(s,42,33,[(-10,6),(-6,11)],'clair');pencher(s,.04)
    # Gram, encore rouge du sang de Fafnir
    facette(s,[(4,64),(4,8),(9,0),(9,64)],'fer',5.4,1);facette(s,[(9,0),(14,8),(14,64),(9,64)],'fer',3,1);fente(s,[(9,6),(9,62)],'fer',2)
    facette(s,[(4,8),(9,0),(14,8),(14,22),(12,30),(10,20),(8,26),(6,18),(4,20)],'sang',3.6);fente(s,[(6,8),(6,16)],'sang',5);facette(s,[(0,64),(19,64),(19,69),(0,69)],'orpur',4,1);[fente(s,[(2+4*i,68),(4+4*i,65)],'orpur',1) for i in range(4)];hampe(s,9,70,86,'cuir',2.4)
    # la mesange qui parle
    x,y=68,54;facette(s,[(x-5,y+2),(x-1,y-3),(x+5,y-1),(x+11,y+9),(x+6,y+10),(x-1,y+9)],'bleu',4,1);facette(s,[(x-5,y+2),(x-1,y+2),(x+3,y+9),(x-1,y+9)],'orpur',5);facette(s,[(x-7,y),(x-6,y-5),(x-1,y-7),(x+3,y-4),(x+2,y+1),(x-3,y+2)],'blanc',5,1);facette(s,[(x-6,y-5),(x-1,y-7),(x+3,y-4),(x-1,y-4)],'bleu',4);fente(s,[(x-10,y-2),(x-7,y-2)],'orpur',2);fente(s,[(x-6,y-2),(x+1,y-2)],'noir',1);pts(s,[(x-4,y-3)],(255,255,255))
    fibule(s,60,73,'orpur')
@portrait('brynhild','homme',graine=28)
def brynhild(s,clos):
    for i in range(12): x=3+7*i;meche(s.fond,(x,86),(x+4*(-1)**i,60),(x+2,40-9*(i%3)-abs(i-5.5)*3),9,1,'lave',3.2)
    halo(s.fond,42,76,60,46,(255,120,30),.7)
    cheveux_dos(s,42,36,'ble',46,20)
    epaules(s,'fer',64);[fente(s,[(6+4*i+(j%2)*2,72+3*j),(8+4*i+(j%2)*2,73+3*j)],'fer',1) for j in range(5) for i in range(18)]
    visage(s,42,36,'clair','f',yeux='f_dur',iris='bleu',so='chatain',nez='f',bouche='dure',fo=(1,1,1.08,1.08,1),clos=clos,front=1,tour=-.5,regard=-1)
    cheveux(s,42,36,'ble','bandeau');pendantes(s,42,36,'ble',10,40,20,9,'orpur')
    # casque de fer a cretes de bronze, sans cornes
    facette(s,[(22,28),(23,16),(30,6),(42,1),(54,6),(61,16),(62,28),(52,22),(42,20),(32,22)],'fer',3.6,1);facette(s,[(25,22),(26,15),(32,8),(40,3),(38,19),(32,20)],'fer',5);facette(s,[(48,4),(54,8),(60,17),(60,25),(52,20),(47,19)],'fer',2.2)
    facette(s,[(39,2),(42,0),(45,2),(45,20),(39,20)],'orpur',4,1);[fente(s,[(40,5+4*i),(44,5+4*i)],'orpur',2) for i in range(4)]
    facette(s,[(21,29),(22,24),(32,19),(42,18),(52,19),(62,24),(63,29),(52,24),(42,22.6),(32,24)],'orpur',4,1);[pts(s,[(42+u,20.6+abs(u)*.27)],R['orpur'][1]) for u in(-18,-14,-10,-6,6,10,14,18)]
    meche(s,(70,80),(74,64),(72,46),3.4,1,'noir',4);[meche(s,(72.4,72-9*i),(72+e*4,69-9*i),(72+e*7,66-9*i),2.4,.8,'noir',4.4) for i in range(3) for e in(-1,1)]   # l'epine du sommeil
@portrait('nornes','norne',graine=29)
def nornes(s,clos):
    def une(cx,cy,k,peau,cap,ch,**kw):
        w=20*k
        s.forme([(cx-w*1.5,88),(cx-w*1.15,cy+4*k),(cx-w*.95,cy-14*k),(cx-9*k,cy-25*k),(cx,cy-30*k),(cx+9*k,cy-25*k),(cx+w*.95,cy-14*k),(cx+w*1.15,cy+4*k),(cx+w*1.5,88)],cap,9*k,lisse=False,amb=1.6,force=2.8)
        visage(s,cx,cy,peau,'f',k=k,clos=clos,**kw)
        for d in(1,-1): meche(s,(cx+d*.4,cy-20*k),(cx+d*13*k,cy-19*k),(cx+d*18*k,cy+12*k),7*k,2,ch,3.3-.3*d)
        for d in(-1,1): facette(s,[(cx,cy-29*k),(cx+d*10*k,cy-25*k),(cx+d*20*k,cy-12*k),(cx+d*22*k,cy+8*k),(cx+d*20*k,cy+34*k),(cx+d*15*k,cy+34*k),(cx+d*18*k,cy+6*k),(cx+d*15.4*k,cy-11*k),(cx+d*8*k,cy-20*k),(cx,cy-23*k)],cap,4.6 if d<0 else 3,1)
    une(20,29,.7,'cendre','acier','blanc',age=2,yeux='p_las',iris='glace',so='blanc',nez='f_long',bouche='triste',levres='sang')
    une(64,29,.7,'clair','sang','ble',yeux='p',iris='vert',so='chatain',nez='f',bouche='ferme')
    une(42,44,.84,'clair','abime','chatain',age=1.5,yeux='f_las',iris='bleu',so='chatain',nez='f',bouche='ferme')
    # le bois ou elles gravent les destins
    facette(s,[(8,74),(76,72),(77,82),(9,84)],'os',4,1);fente(s,[(9,75),(76,73)],'os',6)
    for i,L in enumerate(([(0,0),(0,6)],[(0,0),(0,6),(3,3)],[(0,6),(0,0),(3,2),(0,4)],[(0,0),(0,6),(-2,2)],[(0,0),(3,6)],[(0,6),(0,0),(3,2)],[(0,0),(0,6)],[(3,0),(0,3),(3,6)],[(0,6),(0,0),(3,6)])): fente(s,[(14+7*i+a,75.4-.2*i+b) for a,b in L],'sang',3)
def serpent(s,x,y,r,ventre,k=1.,ouv=8,oe='or',crin='sang',clos=False,q=1):
    """tete de dragon de profil, museau a gauche (q=-1 : a droite), oeil en amande d'Urnes, levre enroulee"""
    F=lambda P:[(x+a*k*q,y+b*k) for a,b in P];o=ouv
    for i in range(6): meche(s,*F([(12+i*1.6,-14+4.4*i),(24+i,-22+5*i),(33-i*1.2,-14+7*i)]),6.4*k,1.2,crin,3.6-.25*i)
    facette(s,F([(18,3),(4,6),(-8,8+o*.7),(-20,7+o),(-25,9+o),(-24,14+o),(-14,16+o),(0,15+o*.7),(13,14),(22,9)]),r,2.6,1);facette(s,F([(-23,13+o),(-14,15.6+o),(0,14.6+o*.7),(13,13),(10,10),(-2,11+o*.7),(-14,12+o)]),ventre,3.4)
    facette(s,F([(14,2),(-20,3),(-19,7+o),(-8,8+o*.7),(6,6)]),'sang',1.4,1);meche(s,*F([(6,6),(-8,4+o*.6),(-22,4+o*.5)]),4*k,1.4,'sang',4.4)
    for a,l in((-20,5),(-15,4),(-10,4),(-5,3.4),(0,3)): meche(s,*F([(a,8+o*.85+a*.02-(a+20)*o*.018),(a-.6,5+o*.8),(a+.6,8+o*.8-l)]),2.8*k,1,'os',4.8)
    m=facette(s,F([(24,4),(20,-10),(10,-18),(-1,-17),(-9,-10),(-20,-9),(-28,-6),(-30,0),(-26,4),(-10,3),(2,5),(12,8),(20,9)]),r,3.2,1)
    facette(s,F([(-28,-5),(-20,-8),(-9,-9),(-1,-16),(9,-17),(14,-13),(2,-11),(-8,-4),(-27,-2)]),r,5);facette(s,F([(-26,3),(-10,2),(2,4),(12,7),(20,8),(23,3),(12,1),(0,-1),(-12,-1)]),r,2)
    ec=m&(((xx-x)*q/k)>7);u,v=(xx-x)/2.6/k,(yy-y)/2.6/k;s.c[ec&(np.hypot(u-np.floor(u)-.5,v+.5*(np.floor(u)%2)-np.floor(v+.5*(np.floor(u)%2))-.2)>.62)]=R[r][1]
    for a,l in((-25,7),(-20,5.6),(-14,5),(-8,5),(-2,4.4),(4,4)): meche(s,*F([(a,2.4),(a-.4,5),(a+1,2.6+l)]),3.2*k,1,'os',5.2)
    meche(s,*F([(-26,-5),(-32,-10),(-25,-13)]),5*k,1.6,r,4.4);facette(s,F([(-26,-3),(-23,-4),(-22,-2),(-25,-1)]),r,0)
    if clos: fente(s,F([(-6,-7),(0,-5),(7,-7)]),r,0);fente(s,F([(-6,-9),(0,-7.4),(7,-9)]),r,2)
    else:
        facette(s,F([(-8,-6),(-2,-11),(5,-11),(10,-7),(3,-3),(-3,-3)]),oe,4.6,1);facette(s,F([(-6,-7),(-2,-10),(4,-10),(2,-8)]),oe,6);facette(s,F([(-.6,-11),(1.6,-11),(1.6,-3),(-.6,-3)]),'noir',1);pts(s,F([(-3,-8)]),(255,255,255))
    facette(s,F([(-10,-7),(-4,-13),(6,-15),(15,-10),(5,-11.6),(-3,-9.6)]),r,4.6,1)
@portrait('fenrir','bete',graine=30)
def fenrir(s,clos):
    # criniere en meches taillees
    for rang in range(3):
        for i in sorted(range(15),key=lambda i:-abs(i-7)):
            u=i/7-1;a=math.pi*.5*(1+u*1.35);R0=21-4*rang;X,Y=42-R0*math.cos(a),44-R0*math.sin(a)*.98;l=24-4*rang;meche(s,(X,Y),(X-l*.6*math.cos(a)+3*u,Y-l*.5*math.sin(a)+3),(X-l*math.cos(a),Y-l*.72*math.sin(a)+9),9,1.4,'loup',2.6+.3*rang-.7*u)
    for i in range(9): u=i/4-1;meche(s,(42+u*26,58),(42+u*32,72),(42+u*30,90),11,2,'loup',2.6-.6*u)
    for q in(-1,1): # oreilles
        facette(s,[(42+q*8,20),(42+q*15,2),(42+q*21,-1),(42+q*26,12),(42+q*25,28)],'loup',3.6 if q<0 else 2.6,1);facette(s,[(42+q*13,20),(42+q*18,5),(42+q*22,14),(42+q*21,24)],'sang',1.4)
        for i in range(3): meche(s,(42+q*(12+3*i),24),(42+q*(14+3*i),17),(42+q*(17+2*i),10+2*i),3.4,1,'loup',4-q*.4)
    # crane
    facette(s,[(20,32),(24,22),(34,16),(42,18),(50,16),(60,22),(64,32),(62,44),(54,54),(30,54),(22,44)],'loup',3,1)
    facette(s,[(24,23),(34,17),(41,19),(40,34),(30,30),(22,32)],'loup',4.4);facette(s,[(50,17),(60,23),(62,32),(54,30),(45,33),(43,19)],'loup',3)
    for a,b in((29,24),(34,21),(38,26),(50,22),(55,25),(46,26)): fente(s,[(a,b),(a+(42-a)*.12,b+4)],'loup',1)
    for q in(-1,1): facette(s,[(42+q*20,36),(42+q*8,42),(42+q*10,54),(42+q*20,48)],'loup',4.4 if q<0 else 2.6);[meche(s,(42+q*(13+2.4*i),42+3*i),(42+q*(20+2*i),46+4*i),(42+q*(21+2*i),55+4*i),6,1.2,'loup',4-.5*i-.5*q) for i in(2,1,0)]
    # gueule ouverte
    facette(s,[(28,56),(56,56),(54,72),(48,79),(36,79),(30,72)],'loup',2,1);facette(s,[(30,56),(54,56),(51,70),(46,75),(38,75),(33,70)],'sang',1,1);meche(s,(42,60),(43,68),(42,77),10,5,'sang',4.6);fente(s,[(42,64),(42,73)],'sang',2)
    for a,l in((34,7),(38,4),(46,4),(50,7)): meche(s,(a,75-abs(a-42)*.2),(a,72),(a+(42-a)*.1,75-l),3.2,1,'os',5)
    # museau
    facette(s,[(35,30),(49,30),(52,44),(57,54),(54,61),(46,59),(42,61),(38,59),(30,61),(27,54),(32,44)],'loup',4,1);facette(s,[(35,30),(42,30),(41,48),(31,48),(33,42)],'loup',5.4);facette(s,[(45,31),(49,30),(52,44),(57,54),(54,60),(47,57)],'loup',2.6)
    for q in(-1,1): [fente(s,[(42+q*5,40+4*i),(42+q*10,38+4*i)],'loup',1) for i in range(3)];[pts(s,[(42+q*(8+2*i),53+i%2)],R['loup'][0]) for i in range(3)]
    for a,l in((31,11),(35,5),(39,4),(45,4),(49,5),(53,11)): meche(s,(a,58),(a,60),(a+(42-a)*.06,58+l),3.6,1,'os',5.4)
    facette(s,[(34,45),(50,45),(49,51),(44,54),(40,54),(35,51)],'noir',2.6,1);facette(s,[(36,46),(44,46),(41,48),(37,48)],'noir',6);pts(s,[(38,51),(46,51)],R['noir'][0])
    # yeux
    for q in(-1,1):
        if clos: fente(s,[(42+q*8,35),(42+q*17,30)],'loup',0,2)
        else:
            facette(s,[(42+q*7,36),(42+q*10,31),(42+q*18,28),(42+q*16,34),(42+q*11,37)],'orpur',4.6,1);X=42+q*12;s.pose((abs(xx-X)<1.2)&(abs(yy-33)<3),'noir',1.,0);pts(s,[(X-2,31.6)],(255,255,255));halo(s,X,33,7,5,(255,170,40),.35)
        facette(s,[(42+q*4,33),(42+q*8,28),(42+q*20,23),(42+q*20,28),(42+q*10,31.4),(42+q*6,35)],'loup',3.6 if q<0 else 2.4,1)
    # Gleipnir, le ruban, encore autour du cou
    for d,c in((0,3),(2,5),(4,2)): s.ligne([(8,68+d),(22,80+d),(32,84+d)],R['violet'][c]);s.ligne([(52,84+d),(62,80+d),(76,68+d)],R['violet'][c])
@portrait('jormungand','mer',graine=31)
def jormungand(s,clos):
    # Midgard au milieu de l'anneau : la mer, une ile, l'arbre
    f=s.fond;m=np.hypot(xx-43,yy-36)<30;f.c[m]=R['nuit'][1];halo(f,43,40,30,18,(120,220,220),.9)
    facette(f,[(22,46),(29,33),(34,39),(42,27),(50,38),(55,32),(64,46)],'pierre2',2.6);facette(f,[(38,33),(42,27),(46,33),(43,35),(41,32)],'blanc',5);facette(f,[(26,38),(29,33),(32,37)],'blanc',4.6)
    f.c[m&(yy>45)]=R['abime'][3];[fente(f,[(a,b),(a+6,b)],'abime',5) for a,b in((24,47),(38,49),(52,47),(30,52),(50,53))]
    # le corps, un anneau d'ecailles
    d=np.hypot(xx-43,yy-37);th=np.arctan2(yy-37,xx-43);ep=8.4;e=(d-31)/ep;c=(abs(e)<1);li=np.cos(th-.9*0)*(-.55)+np.sin(th)*(-.75)
    s.pose(c,'abime',3.6+1.5*li*np.sign(e)*abs(e)**.6+.9*(1-abs(e)),1);a=th*31/4.2;b=e*2.2+.5*(np.floor(a)%2);ro=np.hypot(a-np.floor(a)-.5,b-np.floor(b)-.5);module(s,c&(e>-.55),'abime',np.where(ro>.56,-1.5,np.where(ro<.2,.7,0)));v=c&(e<-.55);s.pose(v,'os',3.4-1.6*(((th*31)%4)<1.2),0)
    for i in range(16):
        t=-2.9+i*.34
        if not .5<t%(2*math.pi)<2.7: X,Y=43+39*math.cos(t),37+39*math.sin(t);meche(s,(X,Y),(X+3*math.cos(t),Y+3*math.sin(t)),(X+5*math.cos(t+.5),Y+5*math.sin(t+.5)),5,1,'sang',3.6)
    # la queue entre ses propres dents
    serpent(s,46,60,'abime','os',1.05,9,'orpur','sang',clos)
    meche(s,(4,40),(6,66),(30,69),9,3,'abime',3.2);[fente(s,[(9+4*i,58+2.4*i),(12+4*i,64+1.4*i)],'abime',1) for i in range(5)]
    for a in(20,27): meche(s,(a,62.6),(a-.4,66),(a+1,71),3.4,1,'os',5.2)
@portrait('nidhogg','mort',graine=32,braise=False)
def nidhogg(s,clos):
    # ailes de plumes noires, un mort dans les pennes
    for i in range(7): meche(s,(60+i*2,66-3*i),(80,50-8*i),(66+5*i,2+4*i-(i<2)*4),9,2,'aile2',2.4+.3*(i%2))
    for i in range(6): meche(s,(56,84),(76+2*i,66+4*i),(92,46+9*i),11,4,'aile2',2.6-.2*i)
    s.forme([(46,30),(66,32),(76,50),(78,88),(40,88),(48,66)],'nidh',13,lisse=False,amb=1.6);[facette(s,[(47-i*.6,60+5*i),(58-i,59+5*i),(57-i,63+5*i),(45-i*.6,64+5*i)],'cendre',4-.3*i,1) for i in range(6)]
    # racine d'Yggdrasil
    s.forme([(-2,40),(10,44),(24,52),(34,64),(40,88),(20,88),(16,72),(8,62),(-2,58)],'bois2',9,lisse=False,amb=2.1);[fente(s,L,'bois2',1) for L in([(0,45),(12,50),(24,60),(30,84)],[(0,50),(10,55),(19,66),(25,86)])];[fente(s,L,'bois2',5) for L in([(0,43),(12,48),(25,57)],[(2,53),(12,60),(18,72)])]
    serpent(s,42,36,'nidh','cendre',1.16,11,'verre','aile2',clos)
    for a,b,c in((14,52,1),(20,50,0),(26,54,1),(10,60,0)): meche(s,(a,b),(a-2,b-5),(a-5+4*c,b-10),2.6,1,'bois2',5)
    [pts(s,[(a,b)],R['verre'][5]) for a,b in((30,66),(31,69),(25,72))]
def planche(ids,f):
    k=170;o=Image.new('RGB',(8*k,((len(ids)+7)//8)*2*k),(18,16,24))
    for n,i in enumerate(ids):
        x,y=n%8*k,n//8*2*k;o.paste(Image.open(f'../../../img/avatars/{i}.webp').convert('RGB'),(x+1,y+1));o.paste(Image.open(f'{E1}/portraits-nordique/avatars/{i}.webp').convert('RGB'),(x+1,y+k+1))
    o.save(f)
def ecrire(i):
    D=f'{E1}/portraits-nordique';[os.makedirs(f'{D}/{x}',exist_ok=True) for x in('avatars','clins')]
    a,b=rendu(i),rendu(i,True);Image.fromarray(a).resize((168,168),0).save(f'{D}/avatars/{i}.webp',quality=90,method=6)
    d=np.any(a!=b,2)
    if d.any(): Image.fromarray(np.dstack([np.where(d[...,None],b,0),d*255]).astype(np.uint8),'RGBA').save(f'{D}/clins/{i}.webp',lossless=True,method=6)
    return i,int(d.sum()),a
def vue(L,f,k=5):
    n=len(L);o=Image.new('RGB',(n*84*k,84*k+70),(24,22,30))
    for j,(i,d,a) in enumerate(L): im=Image.fromarray(a);o.paste(im.resize((84*k,)*2,0),(j*84*k,0));o.paste(im.resize((168,168),0).resize((64,64),Image.LANCZOS),(j*84*k+4,84*k+3))
    o.save(f)
if __name__=='__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)));A=sys.argv[1:];L=[ecrire(i) for i in(A or PORTRAITS)];print([(i,d) for i,d,_ in L])
    if A: vue(L,f'{E1}/w/vn.png')
    else: planche(list(PORTRAITS),f'{E1}/vue-visages-nord-1.png')
