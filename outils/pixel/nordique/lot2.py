"""deuxieme lot nordique : 29 portraits. python3 lot2.py [id ...] -> avatars/, clins/ ; sans argument, tout + la planche.
Aides propres a ce lot (tetes.py reste intact) : cri, aveugle, vipere, cheval, boeuf, flammes, hampe2, doigts, mailles."""
from tetes import *
from tetes import _i,_j
import lot1
from lot1 import corbeau,E1
PORTRAITS.clear()
R['roche']=hx('07080c 1e2430 38404a 58605e 7e8478 a8aa92 d6d4b8');R['givre2']=hx('0a1622 23485c 3f7890 6ea8ba a4d2da d8f0f2 ffffff')
R['noye']=hx('05070c 141c2c 26344a 3e5268 5c7486 86a0a6 bcd0cc');R['roan']=hx('0c0808 2c1c18 4c3024 744a34 a07050 c89c78 ecd4b4')
R['ecume']=hx('04141a 0c3a48 16606c 2a8c90 58b8b0 a4e4d4 f4fffa');R['poix']=hx('040406 0e0c10 1a171c 2a262c 423c42 645c5e 968c86')
R['chene']=hx('0a0807 2c2620 4a4136 6c6050 92846c b8aa8c e0d6b8');R['huile']=hx('0c0608 3a1e18 663626 8e5434 b47a4a d6a66e f2d6a2')
R['vipere']=hx('050a06 14240e 284414 48701e 7ca030 b8cc58 ecf0a4');R['hydromel']=hx('1c0408 540a14 8c1420 c02c28 e45c34 f8a048 ffe494')
R.setdefault('levre',hx('1c0a10 5c1c28 8c2e36 b84a4a d46e64 f09c8c ffd0c0'));IRIS['blanc']=('a8bcc0','dce8e8')
E2=E1
# ---------------------------------------------------------------- aides
def G_(x,y,k=1.,q=1): return lambda P:[(x+a*k*q,y+b*k) for a,b in P]
def cri(s,q,w=6,h=7,peau=None,crocs=0,rire=0,dy=0):
    """bouche ouverte, dents du haut et du bas ; rire>0 releve les coins. A poser apres barbe()"""
    x,y,k=q['cx'],q['by']+dy,q['k'];p=peau or q['peau'];w*=k;h*=k
    facette(s,[(x-w,y-1-rire),(x-w*.4,y-2),(x+w*.4,y-2),(x+w,y-1-rire),(x+w*.72,y+h*.72),(x+w*.3,y+h),(x-w*.3,y+h),(x-w*.72,y+h*.72)],'sang',1,1)
    facette(s,[(x-w*.5,y+h*.55),(x+w*.5,y+h*.55),(x+w*.3,y+h*.95),(x-w*.3,y+h*.95)],'sang',4)
    facette(s,[(x-w*.82,y-.6-rire*.6),(x+w*.82,y-.6-rire*.6),(x+w*.66,y+2*k),(x-w*.66,y+2*k)],'os',5.4)
    for a in np.arange(-w*.5,w*.6,2.6*k): pts(s,[(x+a,y),(x+a,y+1)],R['os'][3])
    if crocs: [meche(s,(x+e*w*.55,y),(x+e*w*.55,y+2),(x+e*w*.5,y+crocs*k),2.6*k,1,'os',5.4) for e in(-1,1)]
    fente(s,[(x-w*.6,y+h*.95+1),(x+w*.6,y+h*.95+1)],p,4)
def aveugle(s,cx,cy,cl=(198,212,216)):
    """voile laiteux : plus de pupille"""
    m=(s.c==(8,8,14)).all(2)&(abs(yy-cy)<5)&(abs(xx-cx)<17);s.c[m]=cl
def doigts(s,x,y,peau,n=4,pas=3.2,l=5,q=1,ep=1.6):
    """phalanges vues de face, posees sur un bord : x,y du premier doigt"""
    for i in range(n): s.forme(capsule((x+i*pas,y+abs(i-1.2)*.5),(x+i*pas+q*.6,y+l-abs(i-1.2)*.4),ep,ep),peau,2.2,amb=2.8,cont=1);pts(s,[(x+i*pas-.4,y+l-.6)],R[peau][6])
def mailles(s,y0=68,x0=4,x1=80,r='fer'):
    """cotte de mailles sur des epaules deja peintes"""
    L=(np.array(R[r])[:,None,None]==s.c[None]).all(3).any(0);m=(yy>y0)&(xx>x0)&(xx<x1)&L;z=((_j+2*(_i//2%2))%4<2)&(_i%2==1);module(s,m&z,r,-2);module(s,m&(_i%2==0)&((_j+2*(_i//2%2))%4==1),r,1)
def flammes(o,L,r='lave',t=3.4):
    """rideau de feu : L liste (x, haut, largeur)"""
    for i,(x,h,w) in enumerate(L): meche(o,(x,88),(x+5*(-1)**i,(88+h)/2),(x+2*(-1)**i,h),w,1,r,t)
    for i,(x,h,w) in enumerate(L): meche(o,(x,88),(x+3*(-1)**i,(100+h)/2),(x+1,h+16),w*.5,1,r,t+1.6,0)
def vipere(s,P,w,r,q=1,ouv=0,clos=False,langue=True,tk=1.):
    """serpent : corps epais le long de P, losanges, tete en coin a la fin (q : sens du museau)"""
    P=[np.array(p,float) for p in P];L=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        for t in np.linspace(0,1,14,False): L.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    L.append(P[-1]);n=len(L);M=np.zeros(SH,bool);T=np.zeros(SH)
    for i,p in enumerate(L):
        ww=w*(.45+.55*min(1,i/n*2.4));d=np.hypot(xx-p[0],yy-p[1]);z=d<ww/2;M|=z;v=3.4-1.3*((xx-p[0])*.5+(yy-p[1])*.8)/(ww/2);T=np.where(z,v,T)
    s.pose(M,r,T,1)
    for i in range(3,n-4,5):
        p=L[i];g=L[i+1]-p;g=g/(np.hypot(*g)+1e-6);z=[tuple(p-g*2),tuple(p+np.array([-g[1],g[0]])*w*.26),tuple(p+g*2),tuple(p-np.array([-g[1],g[0]])*w*.26)];facette(s,z,r,1)
    x,y=L[-1];F=G_(x,y,tk*w/8,q)
    if ouv: facette(s,F([(-4,2),(3,2),(12,5+ouv),(10,7+ouv),(0,6),(-5,5)]),r,2.4,1);facette(s,F([(0,0),(12,1),(11,4+ouv),(2,4)]),'sang',2);meche(s,*F([(11,1),(11.4,4),(10,7)]),2,1,'os',5.6);meche(s,*F([(8,1),(8,3),(7,5)]),1.8,1,'os',5)
    facette(s,F([(-6,-3),(-1,-6),(5,-5.4),(12,-2),(14,1),(12,3),(3,3.4),(-4,4)]),r,3.6,1);facette(s,F([(-4,-3),(0,-5.4),(5,-4.6),(12,-1.4),(4,-1.4)]),r,5)
    if clos: fente(s,F([(3,-1.6),(7,-1)]),r,0)
    else: disc(s,*F([(5,-1.6)])[0],1.5,'orpur',5);pts(s,F([(5,-1.6)]),(6,6,8))
    if langue: fente(s,F([(14,1.4),(18,2.6),(21,1.4)]),'hydromel',3);fente(s,F([(18,2.6),(21,4.6)]),'hydromel',3)
def cheval(s,x,y,k,r,crin,q=1,clos=False,bride='sang'):
    """tete de cheval de trois quarts, museau en bas a gauche (q=-1 : a droite)"""
    F=G_(x,y,k,q)
    facette(s,F([(4,-10),(14,-12),(26,0),(34,26),(34,50),(10,50),(8,24),(0,8)]),r,2.6,1)
    for i in range(7): meche(s,*F([(9+2.6*i,-12+4*i),(18+3*i,-8+5*i),(17+3*i,10+6*i)]),6*k,1.4,crin,3.6-.2*i)
    for a in(7,0): facette(s,F([(a,-10),(a+1,-21),(a+5,-15),(a+6,-8)]),r,3.6 if a else 4.6,1);fente(s,F([(a+2,-10),(a+2.6,-16)]),r,1)
    facette(s,F([(-3,-10),(8,-12),(14,-2),(12,10),(3,17),(-5,28),(-13,31),(-18,28),(-19,21),(-12,8),(-8,-2)]),r,3.4,1)
    facette(s,F([(-3,-9),(3,-10),(-2,4),(-10,18),(-17,24),(-18,21),(-11,8),(-7,-2)]),r,5);facette(s,F([(12,0),(12,10),(3,17),(-3,25),(-4,16),(5,8)]),r,2.4)
    facette(s,F([(-18,21),(-10,20),(-6,26),(-12,31),(-18,28)]),r,2.2);facette(s,F([(-16,22),(-13,21.6),(-14,24.4)]),r,0);fente(s,F([(-15,29),(-9,27)]),r,0)
    for a in range(3): meche(s,*F([(3-3*a,-12),(0-3*a,-8),(-3-2*a,0)]),3.6*k,1,crin,4)
    if bride: fente(s,F([(-15,12),(-6,14),(1,18)]),bride,4,2);fente(s,F([(1,18),(7,-2),(7,-11)]),bride,3);disc(s,*F([(1,17)])[0],2.2*k,'orpur',4.6)
    if clos: fente(s,F([(-1,0),(3,1.6),(7,0)]),r,0)
    else: facette(s,F([(-1.4,-1),(2,-3),(6.4,-1),(4,2),(0,2)]),'noir',1,1);pts(s,F([(1,-1.4)]),(255,255,255))
    fente(s,F([(-2,-4),(3,-5.4),(8,-2)]),r,1)
def boeuf(s,x,y,k,r,clos=False,q=1,anneau=False):
    """tete de boeuf de face, mufle large"""
    F=G_(x,y,k,q)
    for e in(-1,1):
        meche(s,*F([(e*9,-13),(e*25,-15),(e*22,-31)]),6.6*k,1.4,'os',4.4 if e<0 else 3.4);meche(s,*F([(e*22,-21),(e*23.6,-25),(e*22,-31)]),3*k,1,'chatain',2.6,0)
        facette(s,F([(e*11,-9),(e*22,-10),(e*25,-4),(e*18,-1),(e*11,-2)]),r,3.8 if e<0 else 2.4,1);facette(s,F([(e*14,-6.6),(e*21,-7),(e*18,-3)]),'sang',3)
    facette(s,F([(-11,-15),(11,-15),(13,-3),(9,10),(10,20),(-10,20),(-9,10),(-13,-3)]),r,3.2,1)
    facette(s,F([(-10,-14),(0,-14),(-1,8),(-7,8),(-12,-3)]),r,4.6);facette(s,F([(7,-14),(11,-14),(12.4,-3),(8,10),(4,10)]),r,2.2)
    for a in range(-3,4): meche(s,*F([(a*1.6,-18),(a*2.4,-14),(a*2.2,-7-(a%2)*2)]),4*k,1,r,4.4-.2*a)
    facette(s,F([(-10,11),(-6,8),(6,8),(10,11),(11,18),(6,23),(-6,23),(-11,18)]),'roan',4.4,1);facette(s,F([(2,9),(6,9),(10,12),(10.6,18),(6,22.6),(2,22.6)]),'roan',3)
    for e in(-1,1): facette(s,F([(e*4,13),(e*7.6,12.4),(e*8,15.4),(e*5,16)]),'roan',0)
    fente(s,F([(-6,20),(0,18.6),(6,20)]),'roan',1)
    for e in(-1,1):
        if clos: fente(s,F([(e*6,-1),(e*10,-.4)]),r,0,2)
        else: facette(s,F([(e*5.4,-1),(e*8,-3.6),(e*11,-1.4),(e*9,1.2)]),'noir',1,1);pts(s,F([(e*8-1,-2)]),(255,255,255))
        fente(s,F([(e*5,-4.6),(e*9,-5.6),(e*12,-3)]),r,1)
# ---------------------------------------------------------------- portraits
@portrait('sigyn','ase',graine=41)
def sigyn(s,clos):
    cheveux_dos(s,42,31,'chatain',44,20,2.6)
    epaules(s,'laine',62)
    q=visage(s,42,31,'clair','f',age=1.5,yeux='f_las',iris='gris',so='chatain',nez='f',bouche='triste',fo=(.98,.96,.98,.9,1.04),clos=clos,tour=.5,regard=1,front=-1.6,arc=.4)
    cheveux(s,42,31,'chatain','cote');[meche(s,(27,24+5*i),(20,36+5*i),(25,52+6*i),4,1,'chatain',3.6) for i in(0,1,2)]
    fente(s,q['T']([(-8,4),(-9,9),(-8,13)]),(170,220,236));pencher(s,.07)
    # le serpent au-dessus, goutte a goutte
    vipere(s,[(86,4),(72,-1),(66,9),(77,16),(70,24)],7,'vipere',-1,2,clos,False)
    for y,k in((37,1.6),(46,2),(55,1.5)): facette(s,[(61,y-3*k),(61+k,y),(61,y+k),(61-k,y)],'vipere',5.6,1)
    # la coupe levee, pleine de venin
    for d in(-1,1): s.forme([(42+d*40,88),(42+d*37,70),(42+d*28,66),(42+d*24,74),(42+d*28,88)],'clair',6,lisse=False,amb=2.4)
    s.forme([(11,67),(73,67),(68,80),(56,88),(28,88),(16,80)],'chene',14,lisse=False,amb=1.8,force=3.6);m=((xx-42)/31)**2+((yy-67)/5.4)**2<1;s.pose(m,'chene',4.8,1);m=((xx-42)/28)**2+((yy-67.4)/3.8)**2<1;s.pose(m,'vipere',4+.9*np.sin(np.hypot((xx-61)/5,(yy-67)/1.6)*2),1)
    [fente(s,[(17+6*i,76),(20+6*i,73),(23+6*i,76)],'chene',1) for i in range(8)]
    doigts(s,8,67,'clair',3,3.2,6);doigts(s,69,67,'clair',3,3.2,6)
@portrait('hod','ase',graine=42)
def hod(s,clos):
    cheveux_dos(s,42,33,'corbeau',24,18,2.4)
    epaules(s,'nuit',61,'ours')
    q=visage(s,42,33,'tanne',age=0,yeux='noble',iris='blanc',so='corbeau',nez='droit',bouche='ferme',fo=(1.08,1.02,1.2,1.7,1.),clos=clos,tour=-.8,front=-1.4,arc=.6,ep=1.1)
    if not clos: aveugle(s,42,33)
    barbe(s,q,'corbeau','rase');cheveux(s,42,33,'corbeau','court');[meche(s,(34+5*i,10),(31+6*i,17),(30+6*i,24+(i%2)*3),5,1.2,'corbeau',3.4-.2*i) for i in range(4)];pencher(s,-.08)
    # la pousse de gui, lancee sans savoir
    s.forme([(58,88),(62,70),(76,68),(82,88)],'tanne',7,lisse=False,amb=2.2);meche(s,(72,80),(74,52),(64,22),3,1.4,'mousse2',4)
    for i,(a,b) in enumerate(((73,56),(72,47),(70,38),(67,29))):
        for e in(-1,1): meche(s,(a,b),(a+e*6,b-6),(a+e*12,b-3-(i%2)*2),5.4-.5*i,1.6,'mousse2' if (i+e)%2 else 'verre',4.2)
        disc(s,a+2,b-1,2.2,'blanc',5);disc(s,a-2,b+2,1.8,'blanc',4.6)
    main(s,72,68,'tanne',1)
@portrait('vali','ase',graine=43)
def vali(s,clos):
    cheveux_dos(s,42,34,'chatain',32,21,2.2)
    epaules(s,'sang',63);facette(s,[(34,62),(50,62),(42,72)],'noir',2,1)
    q=visage(s,42,34,'clair',age=0,yeux='vif',iris='glace',so='chatain',nez='fin',bouche='dure',fo=(1.08,1.02,.9,.8,.9),clos=clos,tour=.3,front=1.6,ec=.4,ep=.9,doux=True)
    for P in([(-15,3),(-9,5),(-5,9),(-9,12),(-14,8)],[(5,-13),(12,-14),(11,-9),(6,-10)],[(9,8),(13,5),(12,13)]): # ni lave ni peigne
        m=poly(s,q['T'](P));module(s,m&((_i+_j)%2==0),'clair',-1.6);module(s,m,'clair',-.8)
    for i in range(13): # la tignasse
        u=i/6-1;r_=1+.25*((i*7)%3-1);meche(s,(42+u*13,20+5*u*u),(42+u*22*r_,8+8*u*u),(42+u*29*r_+4*(-1)**i,1+20*u*u+3*(i%3)),8,1,'chatain',3.2-.5*u)
    for i,u in enumerate((-.9,.85,-.6,.5,-.25,.15)): meche(s,(42+u*9,13),(42+u*18,20),(42+u*16+(-1)**i*3,30-2*(i%3)),5.6,1,'chatain',3.6-.4*u)
    # l'arc bande, la fleche au milieu
    s.meche((11,90),(-8,50),(13,8),4.6,2.4,'bois2',3.8);fente(s,[(13,9),(24,58),(12,88)],'os',6);fente(s,[(0,57),(26,57.5)],'os',3,2);facette(s,[(0,57),(6,53),(6,61)],'fer',5,1);main(s,24,59,'clair',1)
    for a in(0,1,2): meche(s,(70+4*a,84),(71+4*a,66),(72+5*a,52-3*(a%2)),2,1.4,'bois2',4);facette(s,[(69+5*a,56),(72+5*a,45-3*(a%2)),(76+5*a,54)],('blanc','sang','blanc')[a],4.4,1)
@portrait('ull','ase',graine=44)
def ull(s,clos):
    for q in(-1,1): # les skis croises derriere
        facette(s.fond,[(42-q*36,90),(42+q*26,2),(42+q*31,-2),(42+q*36,1),(42-q*27,90)],'bois2',4.4 if q>0 else 3.4,1);fente(s.fond,[(42-q*31,90),(42+q*31,1)],'bois2',2)
    cheveux_dos(s,42,35,'orpale',34,18,2.8)
    epaules(s,'sapin',63,'blanc')
    q=visage(s,42,35,'rougeaud',age=0,yeux='mince',iris='glace',so='ble',nez='droit',bouche='narquois',fo=(.96,1.02,1.06,1.2,1.04),clos=clos,tour=.7,regard=1,ep=.8,arc=.4,doux=True)
    barbe(s,q,'orpale','courte');T=q['T'];fente(s,T([(-5,16.4),(1,17),(6,15)]),'rougeaud',0)
    # bonnet de fourrure
    facette(s,[(23,26),(24,13),(32,4),(43,1),(54,5),(61,14),(62,26)],'sapin',3,1);facette(s,[(25,22),(27,12),(34,5),(42,3),(38,20)],'sapin',4.6);fente(s,[(43,2),(44,20)],'orpur',4,2)
    for i in range(11): u=i/5-1;meche(s,(42+u*20,21+5*u*u),(42+u*22,24+4*u*u),(42+u*22+1,30+4*u*u),7,1.6,'ours',3.8-.7*u)
    for d in(-1,1): [meche(s,(42+d*(20+i),30+5*i),(42+d*(23+i),38+5*i),(42+d*20,46+5*i),6,1.4,'ours',3.4-.5*d) for i in(0,1,2)]
    pencher(s,-.05)
    s.meche((76,90),(84,50),(60,34),4,2,'bois2',4)   # l'arc d'if en travers du dos
    s.meche((60,34),(52,30),(54,24),0.1,.1,'bois2',4)
    for a in(0,1,2): x=9+6*a;fente(s,[(x+3,80),(x,50+3*a)],'bois2',5,2);facette(s,[(x-3,58+3*a),(x-2,47+3*a),(x,44+3*a),(x+3,47+3*a),(x+3,58+3*a)],('os','sang','os')[a],4.4,1);fente(s,[(x,46+3*a),(x+.6,58+3*a)],'bois2',1)
    facette(s,[(6,66),(26,64),(30,88),(10,88)],'cuir',3.4,1);facette(s,[(6,66),(26,64),(27,69),(7,71)],'orpur',4,1);[fente(s,[(12+5*i,75),(14+5*i,79),(12+5*i,83)],'cuir',5) for i in range(3)]
@portrait('gerd','geant',graine=45)
def gerd(s,clos):
    f=s.fond;halo(f,42,22,60,60,(190,240,255),1.4)
    for i in range(16):
        a=i/16*2*math.pi+.2;facette(f,[(42+20*math.cos(a-.07),26+20*math.sin(a-.07)),(42+70*math.cos(a-.05),26+70*math.sin(a-.05)),(42+70*math.cos(a+.05),26+70*math.sin(a+.05)),(42+20*math.cos(a+.07),26+20*math.sin(a+.07))],'givre2',5 if i%2 else 6)
    cheveux_dos(s,42,38,'corbeau',50,21,2.6)
    epaules(s,'givre2',67)
    for d in(-1,1): # les bras leves, d'ou part la lumiere
        facette(s,[(42+d*18,88),(42+d*26,66),(42+d*31,44),(42+d*28,20),(42+d*35,17),(42+d*41,44),(42+d*40,70),(42+d*36,88)],'neige',5 if d<0 else 4,1);facette(s,[(42+d*36,20),(42+d*41,44),(42+d*40,66),(42+d*36,46)],'neige',4 if d<0 else 3)
        facette(s,[(42+d*27.4,27),(42+d*36.4,25),(42+d*37,30),(42+d*28,32)],'argent',4,1);[pts(s,[(42+d*(29+2.6*i),29)],R['bleu'][4]) for i in range(3)]
        facette(s,[(42+d*27,20),(42+d*26,11),(42+d*35,8),(42+d*36,18)],'neige',5,1)
        for i in range(4): s.forme(capsule((42+d*(27+2.8*i),12),(42+d*(27.4+3*i),2+abs(i-1.4)*1.8),1.6,1.2),'neige',2.2,amb=3)
        meche(s,(42+d*27,17),(42+d*23,13),(42+d*22,8),3.4,2,'neige',5)
    q=visage(s,42,38,'neige','f',yeux='f_grand',iris='bleu',so='corbeau',nez='f',bouche='ferme',fo=(1,1.04,.94,.82,.98),clos=clos,tour=-.3,regard=-1,arc=1.2,front=-.4)
    for u,v in((-10,8),(9,8)): halo(s,*q['T']([(u,v)])[0],5,3,(255,90,120),.22)
    cheveux(s,42,38,'corbeau','bandeau',3.2);bandeau_metal(s,42,38,'argent','glace',-16,3,15)
    tresse(s,[(24,50),(22,64),(26,80)],8,'corbeau','argent');[meche(s,(60,44+7*i),(66,56+7*i),(58,68+7*i),7,1.6,'corbeau',3-.2*i) for i in range(3)]
def grand_corbeau(s,x,y,q,k,ouv=0,clos=False,ton=0.):
    """corbeau en buste, bec epais, plumes de gorge herissees"""
    F=G_(x,y,k,q)
    for r_ in range(4): # manteau de plumes
        for i in range(6): u=i/5;meche(s,*F([(-12+30*u,16+9*r_+5*abs(u-.4)),(-15+34*u,24+9*r_),(-14+36*u,34+10*r_)]),9*k,1.6,'corbeau',2.2+.5*(i%2)-.6*u+ton)
    facette(s,F([(-13,4),(-9,-9),(1,-15),(12,-12),(18,0),(19,18),(2,22),(-12,16)]),'corbeau',2.4+ton,1)
    facette(s,F([(-10,-7),(1,-14),(10,-11),(2,-6),(-8,-3)]),'corbeau',4.4+ton);facette(s,F([(12,-10),(18,0),(18,16),(11,14),(9,0)]),'corbeau',1.4)
    for i in range(4): fente(s,F([(0+4*i,-11+1.4*i),(4+4*i,-7+3*i)]),'corbeau',1);fente(s,F([(1+4*i,2+2*i),(4+4*i,8+2*i)]),'corbeau',4)
    # barbe de plumes sous la gorge
    for i in range(6): meche(s,*F([(-10+3.4*i,8),(-13+3.4*i,16),(-11+4*i,25+(i%2)*4)]),5*k,1,'corbeau',3.6-.25*i+ton)
    if ouv: facette(s,F([(-9,4),(-20,6+ouv*.6),(-29,8+ouv),(-20,10+ouv),(-8,9)]),'fer',2,1);facette(s,F([(-9,2),(-24,3),(-19,6+ouv*.6),(-9,6)]),'sang',3)
    facette(s,F([(-8,-8),(-18,-8),(-28,-3),(-34,5),(-33,8),(-28,4),(-18,4),(-7,5)]),'fer',2.6,1);facette(s,F([(-8,-7),(-18,-7),(-27,-2.6),(-32,4),(-24,-.6),(-8,-3)]),'fer',4.6);fente(s,F([(-28,4),(-18,3.4),(-7,4.4)]),'fer',0);facette(s,F([(-15,-3),(-11,-3.4),(-12,-1)]),'fer',0)
    for i in range(4): meche(s,*F([(-5,-8+2.4*i),(-10,-8+2.2*i),(-15,-6+1.6*i)]),2.8*k,.8,'corbeau',4.2+ton)
    X,Y=F([(-2,-3)])[0]
    if clos: disc(s,X,Y,3.4*k,'corbeau',4.4);fente(s,[(X-3,Y+1),(X+3,Y+1)],'corbeau',0)
    else: disc(s,X,Y,3.4*k,'argent',4);disc(s,X,Y,2.4*k,'noir',1,0);pts(s,[(X-1.4,Y-1.4)],(255,255,255));pts(s,[(X+1,Y+1)],R['bleu'][4])
    fente(s,F([(-7,-6),(-2,-8.4),(4,-5)]),'corbeau',5)
@portrait('huginn-muninn','bete',graine=46)
def huginn(s,clos):
    f=s.fond;halo(f,42,44,60,44,(255,150,90),1.1)
    grand_corbeau(s,55,24,-1,.8,8,clos,.6)
    grand_corbeau(s,36,48,1,1.02,0,clos)
@portrait('buri','geant',graine=47,braise=False)
def buri(s,clos):
    halo(s.fond,42,30,50,50,(160,230,250),.8)
    for u in np.linspace(-1,1,7): meche(s,(42+u*30,60),(42+u*36,30+6*abs(u)),(42+u*38,4+14*abs(u)),13,2,'givre2',3-.5*u)
    cheveux_dos(s,35,35,'blanc',34,20,2.4)
    q=visage(s,35,35,'neige',age=1,yeux='noble',iris='glace',so='orpale',nez='droit',bouche='ferme',fo=(1.1,1,1.12,1.3,1.02),clos=clos,tour=-.5,regard=1,arc=.8,front=-.6,cou=False,doux=True)
    barbe(s,q,'blanc','large')
    for d in(1,-1): [meche(s,(35+d*(1+4*i),12+i),(35+d*(17+i),12+4*i),(35+d*(19-i),34+8*i),8,2,'blanc',3.4-.3*(d>0)-.2*i) for i in(2,1,0)]
    pencher(s,.04)
    # le bloc de sel et de glace dont il sort
    for P,t in(([(0,88),(0,58),(9,49),(19,56),(24,70),(22,88)],4),([(20,88),(23,68),(34,63),(43,72),(46,88)],5),([(42,88),(43,73),(53,66),(64,72),(66,88)],3.6),([(1,60),(9,50),(12,66),(5,74)],6),([(24,70),(33,64),(35,75),(27,80)],6),([(46,75),(53,67),(55,78)],5)): facette(s,P,'givre2',t,1 if P[-1][1]==88 else 0)
    for L in([(12,66),(18,74),(16,86)],[(35,75),(40,86)],[(55,78),(60,86)]): fente(s,L,'givre2',2)
    for x,y in((16,58),(28,68),(50,71),(6,56)): pts(s,[(x,y),(x+1,y),(x,y+1)],(255,255,255))
    # Audhumla : tete de profil, langue sur la tempe
    F=G_(74,30)
    meche(s,*F([(4,-14),(-4,-24),(-12,-20)]),5,1.2,'os',5);facette(s,F([(12,-18),(2,-16),(-4,-8),(-9,2),(-12,10),(-9,17),(0,19),(12,16)]),'roan',3.6,1);facette(s,F([(8,-16),(2,-15),(-3,-7),(-8,2),(-10,8),(-5,8),(2,-4)]),'roan',5.4);facette(s,F([(12,4),(6,8),(0,19),(12,16)]),'roan',2.4)
    facette(s,F([(-10,4),(-4,4),(0,11),(-2,18),(-9,17),(-13,11)]),'chair',4,1);facette(s,F([(-9,7),(-6,7),(-7,10)]),'chair',1);facette(s,F([(8,-14),(12,-15),(12,-7),(7,-9)]),'roan',2,1)
    fente(s,F([(-1,-5),(2,-6),(5,-4)]),'noir',0,2) if clos else (facette(s,F([(-2,-5),(1,-7.4),(5,-5),(2,-3)]),'noir',1,1),pts(s,F([(0,-6)]),(255,255,255)))
    s.forme(F([(-4,15),(-11,14),(-17,8),(-20,1),(-23,2),(-23,9),(-18,16),(-11,20),(-3,19)]),'levre',5,amb=2.8);fente(s,F([(-6,17),(-13,15),(-20,6)]),'levre',2)
@portrait('bestla','geant',graine=48,braise=False)
def bestla(s,clos):
    for P,t in(([(-2,60),(8,20),(16,8),(22,30),(28,60)],2.6),([(56,60),(64,26),(72,14),(80,30),(86,60)],2)): facette(s.fond,P,'pierre2',t,1);facette(s.fond,[(P[1][0]+2,18),P[2],(P[2][0]+3,20),(P[2][0]-2,24)],'blanc',5)
    cheveux_dos(s,42,33,'acier',40,24,2.4)
    epaules(s,'loup',62,'roche')
    q=visage(s,42,34,'roche','f',age=2,yeux='f_dur',iris='bleu',so='acier',nez='f_long',bouche='ferme',fo=(1.08,1.1,1.36,1.7,1.),k=1.1,clos=clos,tour=.4,regard=1,front=.4,levres='terre2')
    for L in([(-12,-13),(-8,-16),(-6,-11)],[(11,10),(13,14),(10,18)]): fente(s,q['T'](L),'roche',1)
    cheveux(s,42,33,'acier','couronne',3.2);tresse(s,[(20,30),(28,13),(42,8),(56,13),(64,30)],8,'argent',None,False)
    for d in(-1,1): tresse(s,[(42+d*22,36),(42+d*27,56),(42+d*25,76)],12,'acier','orpur')
    # ses trois fils, trois visages d'os a son collier
    fente(s,[(24,68),(34,74),(42,76),(50,74),(60,68)],'cuir',3,2)
    for i,(x,y) in enumerate(((30,73),(42,77),(54,73))):
        s.forme([(x-4.6,y-5),(x+4.6,y-5),(x+4.6,y+2),(x,y+7),(x-4.6,y+2)],'os',4,lisse=False,amb=2.8);fente(s,[(x-3,y-2),(x-1,y-1.6)],'os',0);fente(s,[(x+1,y-1.6),(x+3,y-2)],'os',0 if i!=1 else 2);fente(s,[(x,y-1),(x,y+1)],'os',2);fente(s,[(x-1.6,y+3),(x+1.6,y+3)],'os',1)
@portrait('thrym','geant',graine=49)
def thrym(s,clos):
    cheveux_dos(s,42,28,'terre2',44,27,2.)
    for q in(-1,1): facette(s,[(42+q*14,86),(42+q*20,54),(42+q*36,50),(42+q*43,62),(42+q*43,88)],'loup',3,1);[meche(s,(42+q*(18+6*i),52+abs(i-2)),(42+q*(20+7*i),58),(42+q*(20+7*i),66+3*(i%2)),9,2,'ours',3.2-.5*q) for i in range(4)]
    q=visage(s,42,29,'roche',age=2,yeux='mince',iris='ambre',so='terre2',nez='casse',bouche='narquois',fo=(.86,1.12,1.34,1.7,.98),k=1.3,clos=clos,cou=False,tour=-.6,regard=-1,ec=-.6,front=.6)
    barbe(s,q,'terre2','large');cri(s,q,7,5.6,rire=1.4,crocs=-3)
    for u in(-1,1,-.7,.7,-.35,.35,0): meche(s,(42+u*12,2+3*u*u),(42+u*22,3+8*u*u),(42+u*29,14+17*u*u),9,2,'terre2',3-.4*u)
    m=(abs(xx-41)<22)&(abs(yy-8+4*(1-((xx-41)/22)**2))<2.4);s.pose(m,'orpur',4.2-1.4*(xx>44),1);[disc(s,41+a,4.6+abs(a)*.12,2,'sang',4) for a in(-12,0,12)]
    # Mjollnir enfoui sous la terre et les racines
    facette(s,[(20,62),(24,57),(60,57),(64,62),(64,74),(20,74)],'fer',3.2,1);facette(s,[(24,57),(60,57),(63,62),(21,62)],'fer',5.4);facette(s,[(56,63),(64,63),(64,74),(56,74)],'fer',2)
    for a in range(25,56,7): fente(s,[(a,64),(a+3.5,71),(a+7,64)],'orpur',5);fente(s,[(a,71),(a+3.5,64),(a+7,71)],'orpur',3)
    s.forme([(-2,90),(-2,76),(10,71),(22,75),(32,71),(44,76),(56,70),(70,75),(86,70),(86,90)],'terre2',8,amb=1.6);[meche(s,(a,88),(a+6*e,76),(a+3*e,66),3,1,'bois2',4) for a,e in((22,1),(38,-1),(60,-1),(70,1))];[disc(s,a,b,2.4,'pierre2',4) for a,b in((12,80),(30,82),(52,79),(74,81))]
@portrait('aegir','mer',graine=50)
def aegir(s,clos):
    halo(s.fond,42,80,60,50,(255,200,70),.8)
    cheveux_dos(s,42,31,'ecume',44,23,2.2)
    epaules(s,'mer',60)
    q=visage(s,42,31,'rougeaud',age=1,yeux='mince',iris='vert',so='ecume',nez='large',fo=(1.02,1.16,1.1,1.4,.92),clos=clos,tour=.3,front=-1,arc=1.4)
    barbe(s,q,'ecume','large')
    for i in range(6): # vagues enroulees dans la barbe, creatent d'ecume
        u=i/2.5-1;x,y=42+u*18,60+4*(i%2)-5*abs(u);m=np.hypot(xx-x,yy-y)<5.4;s.pose(m,'ecume',4.2-1.2*u,1);fente(s,[(x+2,y+2),(x-2,y+2),(x-2.4,y-1),(x,y-2.4),(x+2,y-.6),(x+.4,y+.4)],'ecume',1);[pts(s,[(x+a,y-4.6+abs(a)*.4)],(255,255,255)) for a in(-3,-1,1,3)]
    cri(s,q,6,5,rire=1.6)
    for d in(1,-1):
        for i in(2,1,0): meche(s,(42+d*(2+4*i),9+i),(42+d*(20+2*i),6+6*i),(42+d*(22+i),26+9*i),8,2.4,'ecume',3.4-.4*(d>0));x,y=42+d*(22+i),28+9*i;disc(s,x,y,3,'ecume',5);pts(s,[(x,y)],R['ecume'][1])
    for a in range(-14,15,7): disc(s,42+a,14.4+a*a*.016,2.6,'os' if a%2 else 'glace',4.8)   # perles et corail
    # le chaudron de Hymir, biere debordante
    s.forme([(12,74),(72,74),(75,82),(68,92),(16,92),(9,82)],'fer',11,lisse=False,amb=1.1,force=3.4);[disc(s,14+8*i,79,1.5,'orpur',4.4) for i in range(8)]
    for i in range(12): x=12+5.4*i;disc(s,x,72-2.4*math.sin(i*1.9),4.4,'os' if i%3 else 'orpale',5.4)
    meche(s,(26,72),(26,80),(25,86),5,3.4,'orpale',5.4);meche(s,(56,72),(57,78),(56,82),4,3,'orpale',5)
@portrait('valkyries','mort',graine=51)
def valkyries(s,clos):
    f=s.fond;[facette(f,[(a,-2),(a+9,-2),(a+b+16,86),(a+b,86)],'violet',4+(a%2)*.6) for a,b in((8,-26),(38,-4),(62,16))]   # la lumiere qui jaillit d'elles
    for x,h in((5,8),(41,-2),(80,6)): hampe(s,x,h+14,88,'bois2',1.5);facette(s,[(x-4,h+14),(x,h),(x+4,h+14),(x,h+19)],'fer',5,1);facette(s,[(x,h),(x+4,h+14),(x,h+19)],'fer',3)
    def une(x,y,k,ch,peau,cimier,**kw):
        cheveux_dos(s,x,y,ch,46*k,19*k);z=20*k
        facette(s,[(x-z*1.35,88),(x-z*1.25,y+36*k),(x-z*.5,y+29*k),(x+z*.5,y+29*k),(x+z*1.25,y+36*k),(x+z*1.35,88)],'fer',3,1);mailles(s,y+33*k,x-z*1.4,x+z*1.4)
        visage(s,x,y,peau,'f',k=k,clos=clos,so=ch,**kw)
        for d in(-1,1): tresse(s,[(x+d*17*k,y+4*k),(x+d*20*k,y+24*k),(x+d*18*k,y+44*k)],8.4*k,ch,'argent')
        F=G_(x,y,k) # casque de Vendel : calotte, lunettes, sourcils de bronze
        facette(s,F([(-20,-6),(-19,-18),(-11,-27),(0,-30),(11,-27),(19,-18),(20,-6),(10,-11),(0,-9),(-10,-11)]),'fer',3.4,1);facette(s,F([(-17,-10),(-16,-19),(-8,-26),(-2,-28),(-3,-11),(-10,-13)]),'fer',5)
        v=2.4*kw.get('tour',0);facette(s,F([(-2,-31),(2,-31),(2.4+v*.6,-8),(1.4+v,4),(-1.4+v,4),(-2.4+v*.6,-8)]),cimier,4.4,1);[fente(s,F([(q*2,-6),(q*9,-10),(q*19,-7)]),cimier,5,2) for q in(-1,1)]
    une(23,33,.86,'corbeau','neige','argent',yeux='f_dur',iris='glace',nez='f_long',bouche='dure',age=1.5,tour=-.7,regard=-1)
    une(61,38,.9,'feu','clair','orpur',yeux='f_grand',iris='vert',nez='f',bouche='ferme',tour=.6,regard=1)
@portrait('kvasir','vane',graine=52)
def kvasir(s,clos):
    halo(s.fond,42,30,46,46,(200,240,170),.7)
    cheveux_dos(s,42,33,'os',40,20,2.2)
    epaules(s,'laine',62);facette(s,[(33,62),(51,62),(42,74)],'os',4,1)
    q=visage(s,42,34,'clair',age=1.5,yeux='noble',iris='violet',so='os',nez='long',bouche='douce',fo=(1.2,.96,.82,.7,1.04),clos=clos,tour=-.4,regard=-1,front=-1.2,arc=1.6,ep=.6)
    [fente(s,[(33,18.4+2*i),(41,17.4+2*i),(50,18.4+2*i)],'clair',3) for i in(0,2)]
    facette(s,q['T']([(-15,-15),(-12,-22),(-5,-27),(5,-27),(12,-22),(15,-15)]),'clair',4.2,1);facette(s,q['T']([(-13,-14),(-11,-21),(-4,-26),(1,-26),(2,-14)]),'clair',5);facette(s,q['T']([(-13.6,-18),(2,-18),(2,-10),(-12,-10)]),'clair',5);facette(s,q['T']([(2,-18),(15,-18),(14,-10),(2,-10)]),'clair',4.2);[fente(s,q['T']([(-7,-13+2.6*i),(0,-14+2.6*i),(7,-13+2.6*i)]),'clair',3) for i in(0,1)]
    barbe(s,q,'os','natte','orpur')
    for d in(1,-1): [meche(s,(42+d*(15+i),19+6*i),(42+d*(24+i),24+7*i),(42+d*(21+i),46+6*i),7,1.6,'os',3.4-.4*(d>0)) for i in(2,1,0)]
    pencher(s,.05)
    # Odrerir, Son et Bodn : son sang mele de miel
    for x,y,w,h in((15,72,12,16),(69,72,12,16),(42,79,13,10)):
        s.forme([(x-w,y),(x+w,y),(x+w*1.08,y+h*.5),(x+w*.6,y+h),(x-w*.6,y+h),(x-w*1.08,y+h*.5)],'bronze',7,lisse=False,amb=1.8);m=((xx-x)/w)**2+((yy-y)/3.6)**2<1;s.pose(m,'bronze',5,1);m=((xx-x)/(w-2))**2+((yy-y)/2.4)**2<1;s.pose(m,'hydromel',3.4+1.6*((xx-x+20)%7<2),1);[fente(s,[(x-w+3+4*i,y+7),(x-w+5+4*i,y+5),(x-w+7+4*i,y+7)],'bronze',1) for i in range(5)]
        meche(s,(x+w*.4,y+2),(x+w*.5,y+6),(x+w*.45,y+11),3,2.4,'hydromel',5)
@portrait('angrboda','geant',graine=53)
def angrboda(s,clos):
    f=s.fond;[(facette(f,[(a,88),(a+1,20),(a+b,-2),(a+b+5,-2),(a+6,22),(a+8,88)],'fer',1.4,1),fente(f,[(a+3,40),(a-7,24),(a-9,8)],'fer',1,2)) for a,b in((6,-4),(70,5))]   # la foret de fer
    cheveux_dos(s,42,29,'poix',52,24,2.6)
    epaules(s,'poix',58,'loup')
    q=visage(s,42,29,'cendre','f',age=2,yeux='f_dur',iris='ambre',so='poix',nez='f_long',bouche='dure',fo=(1,1.14,1.12,1.2,1.02),clos=clos,tour=-.4,regard=-1,front=1.8,ep=1.2,levres='sang')
    for d in(-1,1): fente(s,q['T']([(d*7,6),(d*8,13)]),'sang',2)
    for i in range(10):
        u=(i+.5)/5-1;meche(s,(42+u*8,8),(42+u*(26+3*(i%2)),5+8*abs(u)),(42+u*31,15+24*abs(u)**.8+(i%3)*4),7.6,1,'poix',3.4-.5*u)
    fente(s,[(39,8),(28,12),(22,30)],'os',4)
    # Jormungand enroule, Fenrir louveteau, Hel petite
    vipere(s,[(88,84),(72,74),(66,64),(76,58),(83,50),(76,42)],8,'abime',-1,2,clos)
    F=G_(17,68,.95)
    for i in range(7): u=i/3-1;meche(s,*F([(u*11,2),(u*18,8),(u*17,20)]),7,1.4,'loup',3-.5*u)
    for e in(-1,1): facette(s,F([(e*3,-8),(e*11,-20),(e*13,-3)]),'loup',4 if e<0 else 2.6,1);facette(s,F([(e*6,-8),(e*10,-15),(e*10.6,-5)]),'sang',2)
    facette(s,F([(-12,-4),(-5,-10),(5,-10),(12,-4),(11,6),(5,12),(4,17),(-4,17),(-5,12),(-11,6)]),'loup',3.4,1);facette(s,F([(-11,-4),(-4,-9),(0,-9),(-1,4),(-7,4)]),'loup',5);[meche(s,*F([(e*8,1),(e*14,5),(e*13,12)]),4,1,'loup',4-.6*e) for e in(-1,1)];facette(s,F([(-5,4),(5,4),(6,11),(4,15),(-4,15),(-6,11)]),'loup',5.4,3);facette(s,F([(-2.6,4),(2.6,4),(2,7),(0,8.4),(-2,7)]),'noir',1.4);fente(s,F([(0,8),(0,11)]),'loup',1);fente(s,F([(-5,11),(-2,12.4),(0,11),(2,12.4),(5,11)]),'loup',0);facette(s,F([(-1.4,12.6),(2,12.6),(1.6,17),(-.6,17)]),'sang',5,1)
    for e in(-1,1): (fente(s,F([(e*4,0),(e*8,-1)]),'loup',0) if clos else (facette(s,F([(e*3,1),(e*5,-3),(e*9,-3),(e*7,1)]),'orpur',5,1),pts(s,F([(e*5.6,-1)]),(6,6,8))))
    x,y=48,75;s.forme([(x-11,90),(x-10,y-4),(x-5,y-11),(x+4,y-11),(x+10,y-4),(x+11,90)],'corbeau',6,lisse=False,amb=2.2);P=[(x-7,y-4),(x-3,y-7),(x+3,y-7),(x+7,y-4),(x+6,y+4),(x,y+9),(x-6,y+4)]
    facette(s,P,'clair',4.6,1);facette(s,[(x,y-7),(x+3,y-7),(x+7,y-4),(x+6,y+4),(x,y+9)],'bleui',3.4);fente(s,[(x-1,y+5),(x+2,y+5)],'sang',1)
    for e in(-1,1): fente(s,[(x+e*4.4,y),(x+e*2,y)],'noir',0,1 if clos else 2);clos or pts(s,[(x+e*3-.5,y-.4)],(230,250,255))
    for e in(-1,1): meche(s,(x,y-9),(x+e*8,y-8),(x+e*8,y+6),4,1.4,'corbeau',3.4)
@portrait('laufey','geant',graine=54)
def laufey(s,clos):
    cheveux_dos(s,42,33,'feu',50,16,2.2,True)
    epaules(s,'mousse2',64,None,33)
    q=visage(s,42,33,'clair','f',age=2,yeux='f_las',iris='vert',so='feu',nez='f_long',bouche='sourire',fo=(.86,.86,.84,.72,1.14),clos=clos,tour=.9,regard=1,arc=1.4,ep=.7)
    for d in(1,-1):
        for i in(2,1,0): meche(s,(43+d*.4,11),(44+d*(16-i),11+i),(44+d*(18+i*.6),40+10*i),6,2,'acier' if i==0 else 'feu',3.4-.4*(d>0))
    for d in(1,-1): # guirlande de feuilles couchees et d'aiguilles de pin
        for i in range(6): a=(.12+.2*i)*math.pi/2*1.15;x,y=43+d*18*math.sin(a),29-17*math.cos(a);meche(s,(x,y),(x+d*5*math.cos(a),y-3+5*math.sin(a)),(x+d*(8-i*.6),y+3+i),5.4,1,'mousse2' if i%2 else 'sapin',4.4-.4*(d>0))
    for x,y in((41,10),(45,11),(43,13)): disc(s,x,y,1.8,'sang',4.4)
    pencher(s,.05)
    # Nal, l'aiguille
    s.forme([(4,88),(8,70),(22,68),(27,88)],'clair',6,lisse=False,amb=2.4);s.forme(capsule((13,69),(18,60),2.6,2),'clair',3,amb=2.8);s.forme(capsule((9,68),(12,60),2.6,2),'clair',3,amb=2.8)
    facette(s,[(13,64),(15,16),(17,10),(19,16),(17,64)],'argent',5.4,1);facette(s,[(17,11),(19,16),(17,64),(16,64)],'argent',3);facette(s,[(16,15),(18,15),(17.4,22),(16.2,22)],'noir',0)
    fente(s,[(17,18),(24,26),(20,38),(27,50),(22,66),(30,80),(26,88)],'feu',5)
@portrait('modi','ase',graine=55)
def modi(s,clos):
    cheveux_dos(s,42,32,'feu',34,20,2.)
    epaules(s,'fer',61,'ours')
    q=visage(s,42,32,'rougeaud',age=0,yeux='vif',iris='bleu',so='feu',nez='casse',fo=(1,1.06,1.2,1.5,1.04),clos=clos,tour=.5,front=2.2,ep=1.2,ec=.2)
    barbe(s,q,'feu','rase');cri(s,q,7,8,crocs=0)
    for d in(-1,1): fente(s,q['T']([(d*5,9.6),(d*10,13),(d*10.6,19)]),'rougeaud',1)
    cicatrice(s,42,32,[(-14,-11),(-10,-4)],'rougeaud');cicatrice(s,42,32,[(-12,4),(-9,9)],'rougeaud')
    for u in(-1,1,-.7,.7,-.4,.4,0): meche(s,(42+u*9,13+3*u*u),(42+u*16,1+5*u*u),(42+u*18+9,-7+20*u*u),8,1.2,'feu',3.2-.4*u)
    tresse(s,[(23,26),(20,42),(23,56)],7,'feu','argent');pencher(s,.06)
    # Mjollnir en heritage, sur l'epaule
    hampe(s,71,60,88,'cuir',2.4);[fente(s,[(68.6,64+5*i),(73.6,61+5*i)],'cuir',5) for i in range(5)]
    H=lambda P:[(a+3,b+28) for a,b in P];facette(s,H([(54,20),(58,15),(79,15),(83,20),(83,33),(79,38),(58,38),(54,33)]),'fer',3.2,1);facette(s,H([(58,15),(79,15),(82,20),(55,20)]),'fer',5.4);facette(s,H([(55,33),(82,33),(79,38),(58,38)]),'fer',1.8)
    for a in range(60,81,7): fente(s,[(a,51),(a+3.5,58),(a+7,51)],'orpur',5);fente(s,[(a,58),(a+3.5,51),(a+7,58)],'orpur',3)
    main(s,70,76,'rougeaud',1);eclair(s,[(69,40),(75,32),(71,28),(78,18)]);eclair(s,[(79,40),(82,32)])
@portrait('ask-embla','homme',graine=56,braise=False)
def ask_embla(s,clos):
    f=s.fond;f.c[yy>58]=R['abime'][3];facette(f,[(0,70),(24,66),(56,68),(84,64),(84,86),(0,86)],'roan',4);[fente(f,[(a,b),(a+9,b)],'abime',5) for a,b in((2,61),(30,60),(66,60),(74,63))]   # le rivage
    def un(x,y,k,peau,sexe,ec,fe,**kw):
        F=G_(x,y,k)
        s.forme(F([(-24,64),(-19,30),(-22,8),(-20,-16),(-11,-27),(3,-26),(13,-28),(21,-14),(22,8),(19,30),(25,64)]),ec,14,lisse=False,amb=1.7,force=3)
        for a in(-17,-9,8,16): fente(s,F([(a,26),(a+2,42),(a-1,64)]),ec,1);fente(s,F([(a-1.6,26),(a+.4,42),(a-2.6,64)]),ec,5)
        q=visage(s,x,y,peau,sexe,k=k,clos=clos,cou=False,**kw)
        for d in(-1,1): # l'ecorce qui s'ouvre
            facette(s,F([(d*22,-14),(d*13,-20),(d*16,-10),(d*13.6,-2),(d*17,4),(d*14,11),(d*15,18),(d*9,25),(d*18,32),(d*22,8)]),ec,3.8 if d<0 else 2.6,1);fente(s,F([(d*19,-12),(d*18,0),(d*19.6,14),(d*17,28)]),ec,1)
        g=np.random.default_rng(int(x))
        for a,b,z in sorted([(u*(21-3*n),-15-11*(1-abs(u)**1.8)+4*n+g.random()*3,n+g.random()*.5) for n in range(3) for u in np.linspace(-1,1,10-2*n)],key=lambda L:L[2]): # feuilles qui retombent
            d=(a/16+(g.random()-.5)*.9);meche(s,*F([(a,b-3),(a+d*4+1,b),(a+d*6,b+6+g.random()*3)]),7*k,1,fe,3.2+.45*z-.03*a);fente(s,F([(a,b-1),(a+d*4,b+4)]),fe,2)
        return F,q
    F,q=un(21,37,.88,'huile','m','bois2','mousse2',age=0,yeux='noble',iris='vert',so='mousse2',nez='droit',bouche='douce',tour=.1,regard=1,arc=1,doux=True,fo=(1,1,1.08,1.3,1),front=-.8)
    F,q=un(63,44,.84,'clair','f','chene','verre',yeux='f_grand',iris='brun',so='mousse2',nez='f_court',bouche='ferme',tour=-.6,regard=-1,arc=1.4,fo=(1.04,1.1,1,1,.92),front=-.8)
@portrait('sigmund','homme',graine=57)
def sigmund(s,clos):
    cheveux_dos(s,42,36,'acier',44,20,2.6)
    epaules(s,'sang',63,'loup')
    q=visage(s,42,38,'tanne',age=2,yeux='las',iris='gris',so='argent',nez='crochu',bouche='dure',fo=(1.02,1.04,1.02,1.1,1),clos=clos,tour=-.6,regard=-1,front=.6)
    cicatrice(s,42,38,[(6,-12),(10,-4)]);cicatrice(s,42,38,[(9,4),(13,12)])
    barbe(s,q,'acier','large')
    for d in(-1,1): [meche(s,(42+d*(15+i),26+6*i),(42+d*(22+i),36+6*i),(42+d*(19+i),54+6*i),6,1.6,'acier',3.4-.5*d) for i in(1,0)]
    # la peau de loup de Sinfjotli
    for u in(-1,1,-.8,.8,-.6,.6): meche(s,(42+u*18,16+9*u*u),(42+u*27,22+10*u*u),(42+u*27,40+6*abs(u)),9,1.6,'loup',3-.5*u)
    for d in(-1,1): facette(s,[(42+d*8,8),(42+d*17,-3),(42+d*22,14)],'loup',4 if d<0 else 2.6,1);facette(s,[(42+d*12,8),(42+d*16.6,2),(42+d*18.6,12)],'sang',1.6)
    facette(s,[(23,22),(25,10),(34,4),(50,4),(59,10),(61,22),(55,21),(50,25),(34,25),(29,21)],'loup',3.2,1);facette(s,[(25,20),(27,11),(35,5),(41,5),(40,20),(32,24)],'loup',4.8);facette(s,[(36,10),(48,10),(51,24),(33,24)],'loup',4.6,1);facette(s,[(38,19),(46,19),(45,23),(39,23)],'noir',1)
    for d in(-1,1): fente(s,[(42+d*8,13),(42+d*14,10)],'noir',0,2)
    for a in(34,38,46,50): meche(s,(a,24),(a,26),(a,29),2.8,1,'os',5.4)
    # l'epee brisee par la lance d'Odin
    facette(s,[(5,66),(5,36),(9,29),(12,35),(15,31),(15,66)],'fer',5.2,1);facette(s,[(10,33),(12,35),(15,31),(15,66),(10,66)],'fer',3);fente(s,[(10,36),(10,64)],'fer',2);facette(s,[(0,66),(20,66),(20,70),(0,70)],'orpur',4,1);hampe(s,10,71,84,'cuir',2.4);disc(s,10,86,3.4,'orpur',4)
    facette(s,[(8,22),(12,24),(16,27),(24,6),(21,1),(16,5)],'fer',4.6,1);facette(s,[(12,24),(16,27),(24,6),(21,2)],'fer',3)
@portrait('regin','feu',graine=58,neige=False)
def regin(s,clos):
    halo(s.fond,42,84,70,60,(255,120,30),1)
    epaules(s,'cuir',64,None,42)
    q=visage(s,42,36,'huile',age=2,yeux='p_las',iris='ambre',so='poix',nez='large',bouche='narquois',fo=(1.2,1.2,1.2,1.4,.8),k=1.12,clos=clos,tour=.3,regard=-1,front=1.4,ec=-1.4,ep=1.2)
    for P in([(-15,-12),(-7,-15),(-9,-9)],[(6,8),(13,5),(11,12)],[(-15,6),(-10,9),(-13,13)]): module(s,poly(s,q['T'](P)),'huile',-1.6)
    # calotte de cuir de forgeron
    facette(s,[(18,24),(21,10),(32,3),(52,3),(63,10),(66,24),(54,19),(42,17.6),(30,19)],'cuir',3,1);facette(s,[(21,20),(24,11),(33,5),(42,4),(40,16),(29,18)],'cuir',4.6);[pts(s,[(24+4*i,19-3*(1-((i-4.5)/4.5)**2))],R['fer'][5]) for i in range(10)]
    barbe(s,q,'poix','tresses','bronze')
    for d in(-1,1): meche(s,(42+d*20,26),(42+d*27,36),(42+d*22,52),8,1.6,'poix',3.4-.5*d)
    for x,y in((30,54),(36,62),(50,60),(24,70)): pts(s,[(x,y)],R['lave'][5])
    # Gram rougie sur l'enclume, le marteau leve
    facette(s,[(20,76),(84,74),(84,80),(66,82),(60,88),(34,88),(32,82),(20,80)],'fer',2.6,1);fente(s,[(21,76),(84,74)],'fer',5);facette(s,[(26,73),(84,67),(84,73),(28,77)],'lave',4.6,1);fente(s,[(29,75),(84,69.6)],'lave',6)
    hampe(s,12,30,88,'bois2',2.2);facette(s,[(0,14),(4,11),(22,11),(26,15),(26,27),(22,31),(4,31),(0,27)],'fer',2.8,1);facette(s,[(4,11),(22,11),(25,15),(1,15)],'fer',5);facette(s,[(20,15),(26,15),(26,27),(20,28)],'lave',3.6);main(s,12,62,'huile',1)
    [pts(s,[(a,b)],R['lave'][c]) for a,b,c in((28,68,5),(33,64,6),(66,62,5),(72,56,6),(78,62,4),(62,54,4),(70,47,5),(80,50,5))]
@portrait('gudrun','feu',graine=59,neige=False)
def gudrun(s,clos):
    f=s.fond;flammes(f,[(4,12,13),(16,34,11),(26,4,12),(58,2,13),(68,30,11),(80,10,14)]);halo(f,42,80,70,60,(255,120,30),.6)
    s.forme([(14,88),(16,44),(20,22),(30,9),(42,5),(54,9),(64,22),(68,44),(70,88)],'noir',12,lisse=False,amb=1.6,force=2.6)
    epaules(s,'sang',65)
    q=visage(s,42,36,'clair','f',age=1.5,yeux='f_dur',iris='brun',so='terre2',nez='f',bouche='dure',fo=(1.02,1.04,1.16,1.3,1.),clos=clos,tour=.4,regard=-1,front=1,arc=.6)
    cheveux(s,42,36,'terre2','bandeau',3.2)
    for d in(-1,1): facette(s,[(42,6),(42+d*13,11),(42+d*21,25),(42+d*24,50),(42+d*24,88),(42+d*13,88),(42+d*18,52),(42+d*17,31),(42+d*11,18),(42,13)],'poix',4 if d<0 else 2.6,1);fente(s,[(42+d*6,9),(42+d*15,18),(42+d*20,34),(42+d*20,70)],'poix',5 if d<0 else 4)
    bandeau_metal(s,42,36,'orpur','sang',-17,3.6,15.4);torque(s,69,'orpur',12)
    # Andvaranaut, poil de loup noue autour
    s.forme([(0,90),(2,74),(14,68),(24,74),(26,90)],'clair',6,lisse=False,amb=2.3);s.forme(capsule((10,72),(9,60),2.7,2.3),'clair',3,amb=2.8);s.forme(capsule((17,72),(20,61),2.7,2.3),'clair',3,amb=2.8);doigts(s,13,74,'clair',4,3,6)
    m=(np.hypot(xx-14.5,yy-53)<8.4)&(np.hypot(xx-14.5,yy-53)>5);s.pose(m,'orpur',4.4-1.6*((xx-14.5)+(yy-53))/12,1);disc(s,14.5,45,3,'lave',4);[fente(s,[(18+i,57-i),(22+i,60-i)],'loup',5) for i in(0,2,4)];fente(s,[(21,58),(25,63),(24,67)],'loup',5)
    pts(s,[(9,49),(10,48)],(255,255,240))
@portrait('atli','homme',graine=60)
def atli(s,clos):
    halo(s.fond,42,80,60,50,(255,170,60),.8)
    epaules(s,'sang',62,'ours')
    for d in(-1,1): tresse(s,[(42+d*18,40),(42+d*21,54),(42+d*20,66)],7,'corbeau','orpur')
    q=visage(s,42,36,'huile',age=2,yeux='mince',iris='brun',so='corbeau',nez='large',bouche='dure',fo=(1.04,1.18,.98,1.1,.9),clos=clos,tour=-.5,regard=1,ec=.8,ep=.7,arc=.4)
    x,y=q['cx'],q['by']
    for d in(-1,1): meche(s,(x+d*1,y-3),(x+d*8,y-4),(x+d*10,y+13),3.4,1,'corbeau',3.4-.5*d);fente(s,[(x+d*7,y+3),(x+d*9,y+10)],'argent',4)
    for i in range(5): meche(s,(x-4+2*i,y+7),(x-4+2*i,y+12),(x-2+i,y+18-abs(i-2)*2),2.2,.8,'corbeau',3.2+(i%2))
    cicatrice(s,42,36,[(-14,3),(-9,9)],'huile')
    # haut bonnet de feutre borde de fourrure, plaques d'or et grenats
    facette(s,[(24,24),(27,10),(36,1),(46,-2),(54,2),(59,12),(60,24)],'sang',2.8,1);facette(s,[(26,22),(29,11),(37,3),(43,1),(40,22)],'sang',4)
    for a,b in((33,13),(42,9),(51,13),(42,17)): facette(s,[(a,b-4.4),(a+4,b),(a,b+4.4),(a-4,b)],'orpur',4.4,1);disc(s,a,b,1.5,'hydromel',4,0)
    for i in sorted(range(13),key=lambda i:-abs(i-6)): u=i/6-1;meche(s,(42+u*21,18+6*u*u),(42+u*23,22+5*u*u),(42+u*22,29+5*u*u),7,2,'ours',3.8-.6*u)
    # le tresor qu'il convoite
    for a,b in((4,82),(12,79),(20,83),(28,80),(36,84),(48,84),(56,80),(64,83),(72,79),(80,82),(16,86),(60,86),(76,86)): m=((xx-a)/5)**2+((yy-b)/3)**2<1;s.pose(m,'orpur',4.2+((a+b)%3-1)*.8,1);pts(s,[(a-2,b-1)],(255,255,240))
    m=(np.hypot(xx-10,yy-72)<7)&(np.hypot(xx-10,yy-72)>4);s.pose(m,'orpur',4.2-.1*(xx-10),1);facette(s,[(66,64),(79,64),(76,72),(74,78),(71,78),(69,72)],'orpur',4.2,1);facette(s,[(73,65),(78,65),(74,77),(72,77)],'orpur',2.6);disc(s,72,69,1.8,'hydromel',4)
@portrait('hervor','mort',graine=61,braise=False)
def hervor(s,clos):
    f=s.fond;flammes(f,[(3,30,12),(15,14,11),(27,34,9),(60,30,10),(70,8,12),(82,26,12)],'ecume',3);halo(f,42,84,60,60,(60,240,220),.7)   # les feux des tertres de Samsey
    cheveux_dos(s,42,33,'ble',18,18,2.2)
    epaules(s,'fer',61);mailles(s,64);facette(s,[(0,72),(12,64),(20,68),(16,88),(0,88)],'cuir',3,1);[pts(s,[(4+4*i,76+3*j)],R['fer'][5]) for i in range(3) for j in range(3)]
    q=visage(s,42,33,'tanne','f',age=1,yeux='f',iris='gris',so='chatain',nez='f_long',bouche='dure',fo=(1.04,1.02,1.3,1.45,1.02),clos=clos,tour=.8,regard=1,front=1.4,ep=1.1)
    cicatrice(s,42,33,[(-11,6),(-6,10),(-5,14)])
    cheveux(s,42,33,'ble','arriere',3.);[meche(s,(24+2*i,24),(20+i,34+4*i),(25,44+5*i),4,1.2,'ble',3.4) for i in(0,1)];pencher(s,-.05)
    # Tyrfing, lame qui flambe et garde d'or
    P=lambda L:[(16+a*.93+b*.34,72+a*.34-b*.94) for a,b in L]
    facette(s,[(p[0]+36,p[1]) for p in P([(-5,2),(-5,66),(0,74),(5,66),(5,2)])],'ecume',6,1);facette(s,[(p[0]+36,p[1]) for p in P([(-3.6,2),(-3.6,65),(0,72),(0,2)])],'fer',6);facette(s,[(p[0]+36,p[1]) for p in P([(0,2),(0,72),(3.6,65),(3.6,2)])],'fer',4);fente(s,[(p[0]+36,p[1]) for p in P([(0,4),(0,64)])],'orpur',4)
    facette(s,[(p[0]+36,p[1]) for p in P([(-11,-2),(11,-2),(11,3),(-11,3)])],'orpur',4.4,1);facette(s,[(p[0]+36,p[1]) for p in P([(-2.4,-15),(2.4,-15),(2.4,-2),(-2.4,-2)])],'orpur',3.4,1);main(s,48,79,'tanne',-1);halo(s,64,36,16,40,(80,240,220),.35)
@portrait('frodi','homme',graine=62)
def frodi(s,clos):
    halo(s.fond,42,30,56,50,(255,220,130),.9)
    cheveux_dos(s,42,30,'orpale',34,21,2.2)
    epaules(s,'bleu',58,'blanc')
    q=visage(s,42,30,'rougeaud',age=2,yeux='las',iris='bleu',so='blanc',nez='large',bouche='douce',fo=(1.04,1.2,1.24,1.5,.86),clos=clos,tour=.2,front=-1.4,arc=1.2)
    for d in(-1,1): halo(s,*q['T']([(d*11,7)])[0],5,4,(255,80,60),.25)
    barbe(s,q,'orpale','large')
    for d in(1,-1): [meche(s,(42+d*(2+5*i),8+i),(42+d*(18+i),9+4*i),(42+d*(21-i),32+7*i),7,2,'orpale',3.4-.4*(d>0)) for i in(1,0)]
    bandeau_metal(s,42,30,'orpur',None,-14,5,17.6)
    for a in(-14,-7,0,7,14): b=30-16.4+a*a*.011;facette(s,[(42+a-2.6,b-1),(42+a,b-7),(42+a+2.6,b-1)],'orpur',4.4 if a<=0 else 3,1);disc(s,42+a,b+.6,1.5,'glace' if a%2 else 'sang',4)
    # Grotti, la meule qui moud de l'or
    m=((xx-42)/38)**2+((yy-79)/10)**2<1;b_=(abs(xx-42)<38)&(yy>79)&(yy<92);s.pose(b_,'pierre2',3-1*(xx>50)-1.2*(xx%9<1),1);s.pose(m,'pierre2',4.4-.8*(xx>50),1)
    for i in range(14): a=i/14*2*math.pi;fente(s,[(42+10*math.cos(a),78+2.6*math.sin(a)),(42+35*math.cos(a+.2),79+9*math.sin(a+.2))],'pierre2',2)
    m=((xx-42)/8)**2+((yy-78)/2.6)**2<1;s.pose(m,'noir',1,1);hampe(s,68,62,78,'bois2',2.2);disc(s,68,61,3,'bois2',4)
    for x in(12,28,56): meche(s,(x,82),(x+1,85),(x,92),8,7,'orpur',5)
    g=np.random.default_rng(3);[pts(s,[(4+76*a,77+9*b)],R['orpur'][5 if c>.4 else 6]) for a,b,c in g.random((34,3))]
@portrait('gefjon','ase',graine=63)
def gefjon(s,clos):
    f=s.fond;f.c[yy>54]=R['mer'][4];[fente(f,[(a,b),(a+8,b)],'mer',5) for a,b in((2,57),(70,58),(12,62),(62,63))]
    cheveux_dos(s,42,28,'roan',28,18,2.6)
    epaules(s,'mousse2',58)
    q=visage(s,42,29,'tanne','f',age=1,yeux='f',iris='bleu',so='roan',nez='f_court',bouche='sourire',fo=(1.04,1.12,1.16,1.2,.9),clos=clos,tour=.3,regard=-1,arc=.8,ec=.3)
    [pts(s,q['T']([(a,b)]),R['tanne'][3]) for a,b in((-9,6),(-6,7),(-11,8),(7,6),(10,7),(5,7.6))]
    cheveux(s,42,29,'roan','milieu',3.2)
    # fichu de lin noue
    facette(s,[(22,24),(24,12),(32,4),(42,1),(52,4),(60,12),(62,24),(52,17),(42,14.6),(32,17)],'os',3.4,1);facette(s,[(24,21),(26,12),(33,6),(42,3),(40,14),(31,16)],'os',5);[fente(s,[(42+a,4+abs(a)*.4),(42+a*1.5,14+abs(a)*.4)],'os',2) for a in(-10,-4,3,9)];[pts(s,[(42+a,13+a*a*.022)],R['sang'][4]) for a in range(-15,16,3)]
    facette(s,[(0,58),(84,58),(84,62),(0,62)],'bois2',4.4,1);[pts(s,[(a,60)],R['bois2'][1]) for a in(30,36,48,54)]   # le joug
    boeuf(s,16,65,.78,'terre2',clos);boeuf(s,68,65,.78,'os',clos)
    s.forme([(36,64),(48,64),(50,74),(42,90),(34,74)],'fer',6,lisse=False,amb=2.2);fente(s,[(42,66),(42,86)],'fer',6)   # le soc
@portrait('sigrun','mort',graine=64)
def sigrun(s,clos):
    f=s.fond;[facette(f,[(-2,a),(86,a-20),(86,a-14),(-2,a+7)],'aile2',4) for a in(22,44,66)]
    for i in range(8): meche(s,(40,12+5*i),(60,6+6*i),(84,14+8*i+5*(i%2)),9,1.6,'corbeau',3.2-.2*i)   # cheveux au vent de la course
    epaules(s,'fer',62);mailles(s,65)
    q=visage(s,40,34,'neige','f',age=1,yeux='f_grand',iris='violet',so='corbeau',nez='f',bouche='triste',fo=(1,1,.96,.96,1.),clos=clos,tour=-.8,regard=-1,front=-2,arc=.6)
    for d,l in((-1,17),(1,14)): L=q['T']([(d*7.4,4),(d*8.6,9),(d*8,l)]);fente(s,L,'hydromel',3);pts(s,L[2:],R['hydromel'][4])   # larmes de sang
    # casque a joues, crin de cheval
    facette(s,[(20,28),(21,16),(28,7),(40,3),(52,7),(59,16),(60,28),(50,22),(40,20),(30,22)],'argent',3,1);facette(s,[(22,24),(23,16),(30,9),(38,5),(35,19),(28,21)],'argent',4.8)
    for d in(-1,1): facette(s,[(40+d*14,23),(40+d*20.4,26),(40+d*20,42),(40+d*15.6,51),(40+d*13.6,44),(40+d*16,34)],'argent',4 if d<0 else 2.6,1);pts(s,[(40+d*17.6,30),(40+d*17.4,40)],R['argent'][1])
    facette(s,[(19,29),(20,24),(30,19),(40,17.4),(50,19),(60,24),(61,29),(50,23.6),(40,22),(30,23.6)],'aile2',4.6,1)
    for i in range(7): meche(s,(38+2*i,5+.5*i),(48+3*i,-5+2*i),(66+3*i,2+5*i),5,1.2,'sang',3.8-.2*i)
    cheval(s,71,52,.95,'blanc','laine',1,clos)
@portrait('hrolf-kraki','homme',graine=65)
def hrolf(s,clos):
    cheveux_dos(s,42,32,'chatain',46,14,2.2,True)
    epaules(s,'prune',66,None,34);facette(s,[(35,66),(49,66),(42,80)],'orpur',4,1)
    q=visage(s,42,31,'clair',age=1,yeux='noble',iris='vert',so='chatain',nez='long',bouche='narquois',fo=(.84,.86,.74,.7,1.24),clos=clos,tour=.3,regard=1,arc=1.6,front=-.8,ep=.7,ec=-.3)
    x,y=q['cx'],q['me'];meche(s,(x,y-4),(x,y+2),(x+1,y+11),7,1.2,'chatain',3.4);moustache(s,q,'chatain',7,2,3)
    for d in(1,-1): [meche(s,(42+d*(1+2*i),9),(42+d*(14-i),9+i),(42+d*(16-i*.5),36+10*i),6,1.8,'chatain',3.4-.4*(d>0)) for i in(1,0)]
    bandeau_metal(s,42,31,'orpur','sapin',-14,3,14);pencher(s,-.07)
    # l'or seme dans les plaines de Fyris ; Sviagris
    s.forme([(58,90),(60,76),(70,68),(82,72),(86,90)],'clair',7,lisse=False,amb=2.3);[s.forme(capsule((61+5*i,72-abs(i-2)),(57+6*i,63-3*(i in(1,2))),2.4,2),'clair',3,amb=2.8) for i in range(4)]
    m=(np.hypot((xx-70)/9,(yy-54)/7)<1)&(np.hypot((xx-70)/5.6,(yy-54)/3.8)>1);s.pose(m,'orpur',4.4-.12*(xx-70),1);[fente(s,[(63+a,49+abs(a-7)*.3),(64+a,51+abs(a-7)*.3)],'orpur',2) for a in(1,4,7,10,13)];facette(s,[(66,47),(70,43),(74,47),(70,50)],'orpur',5,1)
    for a,b in((8,30),(14,44),(6,54),(20,60),(11,68),(22,74),(5,78),(16,84),(76,36),(66,30),(78,18),(26,86)): m=((xx-a)/2.8)**2+((yy-b)/2.2)**2<1;s.pose(m,'orpur',4.6,1);pts(s,[(a-1,b-1)],(255,255,236))
def os_long(s,a,b,w=3,r='os',t=4):
    """os a deux tetes, de a vers b"""
    a,b=np.array(a,float),np.array(b,float);d=(b-a)/np.hypot(*(b-a));n=np.array([-d[1],d[0]])
    for p in(a,b):
        for e in(-1,1): disc(s,*(p+n*e*w*.62),w*.8,r,t)
    facette(s,[tuple(a+n*w*.45),tuple(b+n*w*.45),tuple(b-n*w*.45),tuple(a-n*w*.45)],r,t,1)
    for p in(a,b): disc(s,*p,w*.7,r,t,0)
@portrait('hjalti','homme',graine=66)
def hjalti(s,clos):
    f=s.fond # le mur d'os de Hott
    for a,b in(((2,8),(26,2)),((30,6),(52,3)),((58,2),(82,9)),((4,20),(16,40)),((70,16),(80,36)),((0,46),(18,48)),((66,44),(84,42)),((14,12),(20,30)),((62,14),(66,34)),((2,58),(14,72)),((72,54),(82,70)),((2,34),(12,26)),((74,28),(84,22))): os_long(f,a,b,3.4,'os',3.6)
    cheveux_dos(s,42,35,'ble',16,17,2.)
    epaules(s,'terre2',63,None,33)
    q=visage(s,42,35,'clair',age=0,yeux='vif',iris='bleu',so='chatain',nez='casse',bouche='ferme',fo=(1.04,.94,.88,.86,.94),clos=clos,tour=-.5,regard=1,front=-1.6,arc=1,ep=.8,ec=.3)
    x,y=q['cx'],q['by'] # le sang de la bete qu'il a bu
    facette(s,[(x-6,y-1),(x+6,y-1),(x+5,y+3),(x+3,y+4),(x+2.6,y+9),(x+1,y+4),(x-2,y+4),(x-3,y+7),(x-4,y+3)],'hydromel',3);fente(s,[(x-6,y+.6),(x,y),(x+6,y+.6)],'hydromel',0);fente(s,[(x-3,y+2),(x+3,y+2)],'hydromel',4)
    halo(s,*q['T']([(9,5)])[0],5,4,(110,60,200),.35);cicatrice(s,42,35,[(-11,-14),(-8,-9)],'clair')
    cheveux(s,42,35,'ble','court',3.2);meche(s,(34,12),(42,14),(50,24),6,1.2,'ble',3.6);meche(s,(32,12),(32,18),(36,26),5,1.2,'ble',3.4);pencher(s,.05)
    # l'epee au pommeau d'or, tenue pointe en bas : la garde au premier plan
    facette(s,[(10,69),(20,69),(20,90),(10,90)],'fer',5,1);facette(s,[(15,69),(20,69),(20,90),(15,90)],'fer',3);hampe(s,15,45,66,'orpur',2.8);[fente(s,[(12.4,50+3*i),(17.8,48+3*i)],'orpur',2) for i in range(6)]
    facette(s,[(1,65),(4,62),(26,62),(29,65),(29,69),(1,69)],'orpur',4.4,1);fente(s,[(3,64),(27,64)],'orpur',6);[pts(s,[(4+4*i,67)],R['orpur'][1]) for i in range(7)];facette(s,[(7,45),(8,38),(12,34),(18,34),(22,38),(23,45)],'orpur',4.2,1);facette(s,[(8,42),(10,37),(14,35),(14,43)],'orpur',6);disc(s,15,40,2.6,'hydromel',4)
@portrait('ragnar','homme',graine=67)
def ragnar(s,clos):
    cheveux_dos(s,42,34,'roan',34,21,2.4)
    epaules(s,'poix',61)
    for rang in range(3): # le vetement poilu bouilli dans la poix
        for i in range(11): u=i/5-1;meche(s,(42+u*(30+3*rang),60+6*u*u+7*rang),(42+u*(35+2*rang),67+6*u*u+7*rang),(42+u*(33+2*rang)+3*(-1)**i,76+6*u*u+7*rang),7.4,1.2,'poix',3.4+.9*((i+rang)%3==0)-.4*u)
    q=visage(s,42,34,'tanne',age=1,yeux='vif',iris='bleu',so='roan',nez='droit',fo=(1.04,1.04,1.06,1.2,1.02),clos=clos,tour=.5,regard=-1,front=.8,arc=.8)
    barbe(s,q,'roan','courte');cri(s,q,6,5,rire=1.8)
    cicatrice(s,42,34,[(-9,-15),(-7,-8)]);cicatrice(s,42,34,[(10,2),(14,9)])
    cheveux(s,42,34,'roan','herisse',2.8);pencher(s,-.06)
    # la fosse du roi Ella
    vipere(s,[(24,92),(6,84),(5,70),(15,61),(9,50),(13,41)],9,'vipere',1,3,clos,False)
    vipere(s,[(44,92),(30,82),(42,74),(58,80),(70,72),(66,60),(74,52)],8,'abime',-1,0,clos)
    hampe(s,77,2,48,'bois2',1.8);facette(s,[(74.6,3),(75.6,-1),(77,2),(78.4,-2),(79.6,3)],'bois2',6,1)   # la lance sans fer
@portrait('aslaug','homme',graine=68)
def aslaug(s,clos):
    halo(s.fond,42,34,46,46,(255,210,120),.7)
    cheveux_dos(s,42,31,'ble',56,23,2.6)
    epaules(s,'clair',63)
    q=visage(s,42,31,'clair','f',yeux='f_grand',iris='glace',so='ble',nez='f_court',bouche='sourire',fo=(1.02,1.04,.88,.76,.96),clos=clos,tour=-.6,regard=1,arc=.8,ec=.2)
    for P in([(-13,5),(-8,7),(-10,12)],[(6,-14),(12,-13),(9,-9)]): module(s,poly(s,q['T'](P)),'clair',-1)   # la suie de Kraka
    for d in(1,-1):
        for i in(3,2,1,0): meche(s,(42+d*(1+2*i),8+i),(42+d*(21+i),10+5*i),(42+d*(20+3*i),58+9*i),9,2.6,'ble',3.5-.4*(d>0)-.2*i)
    pencher(s,-.04)
    # la robe de filet
    for a in range(-60,100,7): 
        for q_ in(-1,1): m=(abs((xx-42)-q_*(yy-60)-a)<.8)&(yy>62+.012*(xx-42)**2);m&=np.abs(xx-42)<34;s.c[m]=R['roan'][4 if q_>0 else 2];s.a|=m
    # le chien
    F=G_(66,62,1.,1)
    facette(s,F([(-8,30),(-7,8),(0,2),(12,4),(20,14),(22,30)]),'loup',2.6,1);[meche(s,*F([(-5+4*i,8),(-6+4*i,14),(-4+4*i,23)]),5,1,'loup',3.4-.2*i) for i in range(5)]
    facette(s,F([(-22,-1),(-20,-4),(-11,-6),(-6,-13),(4,-14),(10,-8),(12,4),(4,10),(-6,9),(-12,6),(-20,5)]),'loup',3.4,1);facette(s,F([(-21,-1),(-11,-5),(-6,-12),(2,-13),(-2,-6),(-10,-1)]),'loup',5.4);facette(s,F([(-20,4),(-10,4),(-2,8),(-6,9),(-12,6)]),'blanc',5)
    fente(s,F([(-20,3),(-10,3),(-5,1)]),'loup',0);facette(s,F([(-24,-4),(-19,-5),(-19,-1),(-23,0)]),'noir',2,1);[facette(s,F([(a,-12),(a+3,-24),(a+9,-11),(a+5,-8)]),'loup',b,1) for a,b in((-4,3),(3,4))];facette(s,F([(5,-12),(7,-19),(9.6,-11)]),'sang',2.4)
    fente(s,F([(-8,-5),(-4,-5)]),'loup',0) if clos else (disc(s,*F([(-5,-6)])[0],2.2,'orpur',4),disc(s,*F([(-5,-6)])[0],1.1,'noir',1,0),pts(s,F([(-5.6,-7)]),(255,255,255)))
    facette(s,F([(-6,9),(4,9),(12,4),(13,8),(5,14),(-6,13)]),'sang',4,1);disc(s,*F([(0,13)])[0],1.8,'orpur',5)
@portrait('glam','mort',graine=69,braise=False)
def glam(s,clos):
    f=s.fond;f.c[:]=R['nuit'][1];halo(f,64,16,40,36,(150,190,230),1);m=np.hypot(xx-66,yy-15)<13;f.pose(m,'blanc',5.2-.09*(xx-60),0);[facette(f,[(a,b),(a+4,b-1),(a+5,b+2),(a+1,b+3)],'blanc',4) for a,b in((64,8),(70,15),(60,17))]
    for a,b,w in((-6,24,40),(54,32,50)): facette(f,[(a,34+b*.4),(a+w,28+b*.4),(a+w,32+b*.4),(a,38+b*.4)],'pierre2',2)
    for q in(-1,1): facette(s,[(42+q*10,88),(42+q*16,58),(42+q*34,50),(42+q*43,62),(42+q*43,88)],'laine',2.6 if q<0 else 1.8,1);[meche(s,(42+q*(16+5*i),54-i+abs(i-3)),(42+q*(19+6*i),62),(42+q*(17+6*i),74+4*(i%2)),9,1.6,'os',2.4-.3*q) for i in range(5)]   # peau de mouton
    facette(s,[(26,88),(28,56),(56,56),(58,88)],'poix',2.4,1);cheveux_dos(s,40,32,'loup',48,24,2.8)
    q=visage(s,40,33,'noye',age=2,yeux='las',iris='gris',so='loup',nez='casse',bouche='dure',fo=(1.08,1.06,1.24,1.3,1.08),k=1.2,clos=clos,cou=False,tour=.1,front=-1.6,sourcils=False)
    T=q['T']
    if not clos: # les yeux qui roulent sous la lune
        for d in(-1,1):
            x,y=T([(d*7.6,0)])[0];m=np.hypot((xx-x)/6,(yy-y)/5)<1;s.pose(m,'noye',1,1);m=np.hypot((xx-x)/5,(yy-y)/4.2)<1;s.pose(m,'blanc',5.2-.9*(yy>y+1),0);disc(s,x+.6,y-.6,2.6,'glace',3,0);disc(s,x+.6,y-.6,1.3,'noir',1,0);pts(s,[(x-1,y-2)],(255,255,255))
    for d in(-1,1): fente(s,T([(d*3,-8),(d*8,-9.6),(d*14,-6)]),'noye',1,2);facette(s,T([(d*8,9),(d*13.6,8),(d*12,19),(d*8.6,18)]),'noye',1.6);fente(s,T([(d*8.4,9),(d*8,18)]),'noye',1)
    x,y=q['cx'],q['by'];facette(s,[(x-7,y+1),(x-4,y-3),(x+4,y-3),(x+7,y+1),(x+8,y+9),(x+4,y+12),(x-4,y+12),(x-8,y+9)],'noir',1,1);[facette(s,[(x+a-1,y-2.4),(x+a+1.4,y-2.4),(x+a+1,y+l),(x+a-.6,y+l)],'os',3.6) for a,l in((-4,1.6),(-1,2.4),(4,1))];[facette(s,[(x+a-1,y+11.6),(x+a+1.4,y+11.6),(x+a+1,y+11-l),(x+a-.6,y+11-l)],'os',3) for a,l in((-3,3),(1,2),(4,3.4))]
    for i in range(10): u=(i+.5)/5-1;meche(s,(40+u*10,6+4*u*u),(40+u*26,5+10*abs(u)),(40+u*31+3*(-1)**i,14+44*abs(u)**1.2+(i%3)*4),8,1.2,'loup',3.4-.5*u)
    pencher(s,.05)
    for a,b in((24,14),(34,8),(48,9),(58,20),(18,34),(62,40)): pts(s,[(a,b),(a+1,b),(a+2,b),(a+1,b-1)],(236,246,250))
if __name__=='__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)));A=sys.argv[1:];L=[lot1.ecrire(i) for i in(A or PORTRAITS)];print([(i,d) for i,d,_ in L])
    if not A: lot1.planche(list(PORTRAITS),f'{E1}/vue-visages-nord-2.png')
