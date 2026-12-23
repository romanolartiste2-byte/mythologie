"""monstres caches de la carte, au format des boss : fond(f), corps(f,h), devant(s,f)"""
import bb;bb.BAS=1
from bb import *
from betes import S,rien
from geants import *
from geants import meches,epaules,poing,pics,neige,brume
from visages import fiche
from cartes_a import minois,cheveux,frange,buste,ailes,taureau,lion
C=96
# ---- outils
def mer(s,y,f,r='mer',ton=2.6,amp=1.2): m=yy>y+amp*np.sin(xx*.13+f*math.pi/4);s.pose(m,r,ton+1.4*(np.sin(yy*1.3+np.sin(xx*.16+f*math.pi/4)*2)>.6)+BB*.5+(yy<y+2.4),1)
def ecume(s,x0,x1,y,f,n=9): [s.pose(((xx-x0-(x1-x0)*k/(n-1))/6)**2+((yy-y-1.4*S(f,k*2))/2.6)**2<1,'ecume',5+BB*2,0) for k in range(n)]
def roc(s,x,y,r,ra='pierre',ton=.6,seed=1): g=rr(seed);s.forme([(x+r*(.85+.25*g.random())*math.cos(u),y+r*(.8+.25*g.random())*math.sin(u)) for u in np.linspace(0,2*math.pi,9)[:-1]],ra,r*.7,lisse=False,amb=1.8+ton,force=4.2,grain=.3)
def loup(s,x,y,k,sx,r='loup',a=0,g=.6,oe='braise',ton=0,poil=1,ferme=0):
    F=tr(x,y,k,sx,a);am=(2.2 if sx<0 else 1.95)+ton;G=9*g;rn=rr(3)
    if poil:
        for j in range(3):
            for i in range(8): b=F([(-3-3*j,-9+3*i),(-16-3*j,-11+3.6*i),(-30-2*j+rn.normal(0,1.5),-8+4.6*i)]);s.meche(*b,7*k,1.2,r,am+.2*j-.06*i)
    s.forme(F([(-10,-6),(-13,-21),(-7,-19),(0,-9)]),r,4*k,lisse=False,amb=am);s.forme(F([(-8,-9),(-10.6,-17),(-3,-9)]),'aile',3*k,lisse=False,cont=0,amb=1.6)
    s.forme(F([(-6,5),(4,6+G*.4),(18,5+G),(19,8+G),(8,10+G*.8),(-4,12),(-10,8)]),r,5*k,amb=am-.4)
    s.forme(F([(-3,4),(18,2),(17,5.4+G),(5,7+G*.5),(-3,7)]),'rouge',5*k,cont=0,amb=1.,force=2.2)
    s.meche(*F([(0,6+G*.3),(9,5+G*.5),(16,2+G*.8)]),4*k,2,'rouge',3.6,0)
    s.forme(F([(-12,8),(-13,-3),(-7,-10),(0,-11),(6,-7),(13,-5),(20,-4.6),(23,-1.6),(21.4,2.6),(12,4),(3,5),(-4,9)]),r,8*k,amb=am+.3,force=4.5)
    for i in range(5): s.meche(*F([(-2-i*1.6,-6+3*i),(-8-i,-4+3.4*i),(-15,-3+4.6*i)]),5*k,1,r,am+.8)
    for i,(u,l) in enumerate(((20,6),(16.4,3),(12.6,3),(9,3.4),(5.6,3))): s.meche(*F([(u,2.4),(u+.3,4),(u-.4,2.6+l)]),2.4*k,.6,'lin',4.6,1 if k>.9 else 0)
    if g>.25: [s.meche(*F([(u,5.4+G*(.2+.044*u)),(u+.3,3+G*(.2+.044*u)),(u,1.2+G*(.2+.044*u))]),2.2*k,.6,'lin',4.2,0) for u in(17,13,9)]
    s.forme(F([(19,-5),(23.4,-3.6),(23,-.6),(19.6,-1)]),'noir',2*k,amb=1.8)
    q=F([(3.4,-4.4)])[0];oeil(s,q[0],q[1],oe,max(.8,k*.9),ferme);s.ligne(F([(-1.6,-7),(3,-6.6),(8.4,-3.4)]),R[r][0])
def aigle(s,x,y,k,sx,r='fourrure',bec='or',a=0,g=.4,oe='or',nu=0,ton=0):
    """tete d'aigle de profil ; nu : cou deplume (vautour)"""
    F=tr(x,y,k,sx,a);am=(2.4 if sx<0 else 2.1)+ton
    if nu: s.forme(F([(-6,2),(-14,12),(-18,24),(-6,26),(-1,14),(3,6)]),nu,5*k,amb=am);[s.meche(*F([(-20+4*i,20),(-22+5*i,25),(-22+5.4*i,32)]),6*k,1.6,'lin',3) for i in range(5)]
    else:
        for j in range(4):
            for i in range(6): s.meche(*F([(-9+3*i,-2+6*j),(-12+3.6*i,4+7*j),(-15+4.4*i,12+7.4*j)]),7*k,1.4,r,am+.1*j-.12*i)
    s.forme(F([(8,3),(15,4+5*g),(17,7+5*g),(11,7+4*g),(5,7)]),bec,3*k,amb=am-.2)
    s.forme(F([(-10,5),(-11,-4),(-6,-11),(2,-12),(8,-8),(10,-1),(6,5),(-2,8)]),nu or r,8*k,amb=am+.4,force=4.4)
    s.forme(F([(6,-8),(14,-8),(20,-3),(21.4,6),(19,9),(16.6,3.6),(9,4),(6,0)]),bec,5*k,amb=am+.5,force=4.4)
    q=F([(11,-4)])[0];s.px([q[0]],[q[1]],R['noir'][0]);q=F([(3,-4)])[0];oeil(s,q[0],q[1],oe,max(.8,k*.9));s.meche(*F([(-5,-8),(1,-8.4),(8,-4.4)]),3*k,1,nu or r,1.8)
def serre(s,x,y,k,sx=1,r='or'):
    for a in(-1,0,1): s.meche((x,y),(x+a*7*k,y+2*k),(x+a*8*k+sx*2*k,y+10*k),4.4*k,1.6,r,3);s.meche((x+a*8*k+sx*2*k,y+9*k),(x+a*9*k+sx*2*k,y+13*k),(x+a*7*k,y+15*k),2.6*k,.7,'noir',3)
def navire(s,x,y,k=1,voile='rouge',b=0):
    F=lambda q:[(x+a*k,y+c*k+b) for a,c in q]
    s.ligne(F([(0,0),(0,-17)]),R['brun'][4]);s.forme(F([(-8,-16),(8,-16),(9.6,-5),(-9.6,-5)]),voile,5*k,lisse=False,amb=2.6)
    [s.ligne(F([(u,-15.6),(u*1.2,-5.4)]),R['lin'][5]) for u in(-4,4)];s.forme(F([(-15,-6),(-12,-1),(12,-1),(15,-6),(12,5),(-11,5)]),'brun',4*k,amb=2.6);[s.px([x+u*k],[y+1*k+b],R['or'][5]) for u in range(-9,10,4)]
def arbre(s,x,l,seed=1): s.meche((x,102),(x+4,60),(x-2,l),16,9,'bois',3,1,False)
# ---- NORDIQUE
def skoll_f(f):
    s=ciel('nuit',4.4,1.1,90);etoiles(s,70,90);halo(s,14,44,70,64,(255,170,70),.8);halo(s,178,44,60,56,(150,180,230),.6)
    for k in range(12): u=k*math.pi/6+f*math.pi/48;s.meche((14+13*math.cos(u),44+13*math.sin(u)),(14+18*math.cos(u+.1),44+18*math.sin(u+.1)),(14+(23+2*S(f,k))*math.cos(u),44+(23+2*S(f,k))*math.sin(u)),4,1,'braise',4.6,0)
    disque(s,14,44,13,'braise',6);disque(s,178,44,12,'lin',5.6);[s.pose((xx-x)**2+(yy-y)**2<q,'lin',4.2,0) for x,y,q in((174,40,6),(181,48,9),(180,38,3))]
    for k,(x,y) in enumerate(((60,92),(130,96),(96,88))): m=(((xx-x-2*S(f,k))/50)**2+((yy-y)/8)**2<1);s.pose(m,'nuit',3+(yy<y)+BB,0)
    return s
def skoll(f,h=0):
    s=Toile(W,H);b=1.6*S(f);c=1.6*S(f,2)
    for sx,r,q in((1,'argent',c),(-1,'suie',b)):
        for i in range(14): s.meche((C+sx*(4+2*i),48+2*(i%5)+q),(C-sx*(6-1*i),56+3*(i%6)+q),(C-sx*(20-2.4*i),62+5*(i%7)+q),11,1.6,r,2.2+.1*(i%4))
        for i,(x,y) in enumerate(((16,82),(34,88))): s.meche((C+sx*(12+8*i),66+q),(C+sx*(x+6),76+q),(C+sx*(x+16+3*S(f,i*2)),y+4+q),12,5,r,2.6);s.forme(capsule((C+sx*(x+16+3*S(f,i*2)),y+4+q),(C+sx*(x+22+3*S(f,i*2)),y+5+q),4,3),r,4,amb=2.4)
        loup(s,C+sx*36,44+q,1.42,sx,r,-.05,.2 if h else .85+.15*S(f,sx),'braise' if sx<0 else 'glace')
    return s
def hyr_f(f): s=ciel('ecume',4.6,1.3,60);crete(s,60,24,'nuit',2.8,41,7);crete(s,74,10,'nuit',1.8,42);mer(s,80,f);return s
def hyr(f,h=0):
    s=Toile(W,H);b=1.2*S(f);d=S(f,1)
    s.forme([(20,100),(22,74+b),(44,62+b),(92,60+b),(116,70+b),(116,100)],'loup',18,amb=1.9);[s.meche((26+9*i,62+(i%2)*3+b),(20+9*i,72+b),(18+9*i,86+4*(i%3)+b),11,1.6,'loup',2.4) for i in range(10)]
    s.forme([(48,72+b),(56,60+b),(84,58+b),(94,72+b),(88,92),(52,92)],'cuir',10,amb=2.2)
    cheveux(s,70,30+b,'roux',58,8);buste(s,70,30+b,'fourrure',28);[s.meche((48+5*i,56+b),(47+5*i,62+b),(46+5.4*i,69+b),7,1.6,'lin',2.8) for i in range(10)]
    minois(s,70,30+b,1.12,v=fiche('hyrrokkin'),p='chair',iris='verre',so='roux',dur=.7,ferme=h);frange(s,70,31+b,'roux');s.ligne([(60,38+b),(64,42+b)],R['bleu'][3]);s.ligne([(80,38+b),(76,42+b)],R['bleu'][3])
    loup(s,138,60+b,1.42,1,'loup',.05,.3 if h else .7+.2*S(f,2),'braise')
    corps(s,[(150,79+b),(136,90+d),(118,84-d),(104,76+b),(92,70+b),(88,58+b)],3.2,2.8,'mousse','peste',1,n=90);corps(s,[(148,77+b),(130,82-d),(112,92+d),(96,84+b),(80,76+b),(52,72+b),(44,58+b)],3.2,2.6,'verre','peste',1,n=120)
    tete(s,90,55+b,.6,1,'mousse',-.4,.5,None,'or','lin');tete(s,42,55+b,.6,-1,'verre',-.3,.5,None,'or','lin');poing(s,94,76+b,.86,1,'hale');return s
def mok_f(f): s=ciel('bleu',5,1.8,64);crete(s,58,26,'nuit',3,44,8);crete(s,72,12,'mousse',2.2,45);sol(s,82,'terre',2.4);return s
def mok(f,h=0):
    s=Toile(W,H);b=.8*S(f*3);cx=96+.8*S(f*3,1)
    epaules(s,cx,58+b,66,'cuir',.1);g=rr(9)
    for a,c_ in g.random((26,2)): m=((xx-(34+a*124))/(3+3*c_))**2+((yy-(64+c_*34))/2.4)**2<1;s.pose(m&s.a,'cuir',4.6+BB,0)
    visage(s,cx,38+b,1.4,'cuir','lin',h,.55+.1*S(f*3),nez=.9,dents='terre',cle='mokkurkalfi')
    for sx in(-1,1):
        if not h: x=cx+sx*10.6;m=((xx-x)/5.6)**2+((yy-(35+b))/5)**2<1;s.pose(m,'lin',5.,1);s.pose(np.hypot(xx-x-1.5*S(f,2),yy-36-b)<1.8,'noir',1.,0)
        s.meche((cx+sx*3,24+b),(cx+sx*10,22+b),(cx+sx*19,29+b),5,2,'cuir',3.4)
    for p in(((70,20),(76,28),(73,34)),((124,44),(118,50),(120,58)),((60,72),(68,78),(66,88)),((132,74),(126,82),(130,92))): s.ligne([(a,c_+b) for a,c_ in p],R['cuir'][1])
    [s.meche((cx-24+6*i,12+3*abs(i-4)*.8+b),(cx-25+6.3*i,6+b),(cx-28+7*i,3+4*abs(i-4)*.5+b),5,1.4,'mousse',2.8) for i in range(9)]
    m=np.hypot((xx-cx)*.9,yy-84-b)<8+.8*S(f*2);s.pose(m,'suie',1.6,1);m=np.hypot((xx-cx)*1.05,(yy-84-b)*1.1)<5.4+S(f*2);s.pose(m,'rouge',s.vol(m,5,amb=2.6),1)
    for sx in(-1,1): poing(s,cx+sx*58,86+b*2,1.3,-sx,'cuir',.3 if sx<0 else 0)
    return s
def goutte(s,f): [s.px([x,x],[(y+f*3)%40+58,(y+f*3)%40+59],R['cuir'][4]) for x,y in((50,3),(66,20),(134,11),(148,30),(88,26))]
def haf_f(f): s=ciel('ecume',5,1.2,50);[s.pose(((xx-x-2*S(f,x))/l)**2+((yy-y)/5)**2<1,'nuit',2.6+(yy<y)+BB,0) for x,y,l in((30,14,36),(100,8,44),(165,18,34))];mer(s,56,f);return s
def haf(f,h=0):
    s=Toile(W,H);b=1.5*S(f)
    s.forme([(52,100),(56,74),(72,62),(120,62),(138,74),(142,100)],'noir',14,amb=.8,force=1);[s.forme([(66+4*i,100),(70+4*i,80+3*i),(C,74+4*i),(126-4*i,80+3*i),(128-4*i,100)],'rouge',8,cont=0,amb=.8+.5*i,force=2) for i in range(3)]
    for sx,P in((-1,[(6,102),(4,60),(14,28),(28,10),(42,4),(54,12),(60,30),(66,52),(68,76),(66,102)]),(1,[(188,102),(190,64),(182,36),(168,18),(154,12),(142,20),(134,38),(127,56),(125,78),(127,102)])):
        s.forme([(x+sx*(-b),y+b*.6) for x,y in P],'pierre',16,lisse=False,amb=2.6,grain=.6)
        for i in range(7): y=20+i*11 if sx<0 else 28+i*10;x=(56+1.7*i if sx<0 else 139-2.1*i)-sx*b;s.meche((x+sx*3,y-4),(x-sx*7,y+1),(x-sx*(13-i*.4),y+8),8,1,'lin',3.6)
        for i in range(8): x=(18+5*i if sx<0 else 176-4.6*i);y=(26+7*(i*3%8)+8);s.forme([(x-4,y),(x,y-3),(x+4,y),(x,y+3)],'mousse',3,cont=0,amb=2.2)
        x=30 if sx<0 else 162;oeil(s,x,32+b*.6,'braise',2.,h);s.meche((x-8,27+b*.6),(x,24+b*.6),(x+9,29+b*.6),5,2,'pierre',2.6)
    return s
def haf_d(s,f): mer(s,86,f,ton=2.8);ecume(s,8,64,86,f,8);ecume(s,130,186,86,f,8);navire(s,C,82,1.05,'rouge',1.5*S(f,1))
def gm_f(f):
    s=ciel('suie',2.4,1.,100,(C,50),100,2);g=rr(4)
    for i in range(9): x=8+i*22;s.meche((x,-6),(x+20*(g.random()-.5),46),(x+34*(g.random()-.5),108),17-6*g.random(),6,'bois',2.4,1,False)
    halo(s,C,96,100,40,(255,100,40),.5);return s
def gm(f,h=0):
    s=Toile(W,H);b=1.4*S(f);d=1.4*S(f,2)
    corps(s,[(4,96),(40,104),(70,84),(44,62),(16,48),(20,24+b),(46,16+b),(64,28+b)],10,8,'verre','peste',1,crete_='mousse',n=220);corps(s,[(188,94),(150,104),(120,86),(148,66),(178,52),(172,26+d),(146,18+d),(128,30+d)],10,8,'rouge','peste',-1,crete_='suie',n=220)
    s.meche((86,-4),(100,40),(92,104),19,17,'bois',3.4,1,False);[s.ligne([(88+3*i,2),(96+2*i,44),(88+3*i,98)],R['bois'][1 if i%2 else 5]) for i in range(4)]
    for sx in(-1,1): s.forme([(C+sx*11,34),(C+sx*2,40),(C+sx*3,48),(C+sx*11,54)],'peste',4,amb=2.4,cont=1)
    tete(s,66,34+b,1.36,1,'verre',.1,.15 if h else .75+.25*S(f,1),None,'or','lin','mousse',ferme=h);tete(s,126,38+d,1.36,-1,'rouge',.1,.15 if h else .75+.25*S(f,3),None,'braise','lin','suie',ferme=h);return s
def gm_d(s,f): [s.px([C+(a-.5)*30],[46+((c+f/8)%1)*50],R['bois'][6]) for a,c in rr(5).random((14,2))];braises(s,16,f)
def thj_f(f): s=ciel('bleu',4.8,1.2,80);[s.pose(((xx-x-2*S(f,x))/l)**2+((yy-y)/6)**2<1,'bleu',4.4+(yy<y)+BB,0) for x,y,l in((20,20,30),(170,14,34),(30,70,26))];crete(s,86,26,'givre',2.8,51,8);return s
def thj(f,h=0):
    s=Toile(W,H);b=1.3*S(f);v=4*S(f,.7)
    ailes(s,C,46+b,('bois','fourrure','brun'),92,.2,-62+v,11.4,n=9)
    s.forme([(C-24,48+b),(C,40+b),(C+24,48+b),(C+26,76),(C+14,102),(C-14,102),(C-26,76)],'fourrure',15,amb=2.1)
    for j in range(5):
        for i in range(7): u=i/3-1;s.meche((C+u*20,46+9*j+b),(C+u*23,52+9*j+b),(C+u*21,59+9*j+b),7,1.6,('fourrure','brun')[(i+j)%2],2.9-.3*u)
    aigle(s,C-4,28+b,1.62,1,'fourrure','or',.05,.1 if h else .6+.3*S(f,1),'braise',ton=.2)
    [s.meche((C-14-3*i,18+3*i+b),(C-24-3*i,12+3*i+b),(C-32-2*i,12+6*i+b),6,1.4,'brun',3) for i in range(4)]
    for sx in(-1,1): s.meche((C+sx*14,86),(C+sx*18,90),(C+sx*22,88),9,7,'fourrure',2.6);serre(s,C+sx*24,85+b,1.15,sx)
    return s
def lyn_f(f): s=ciel('ecume',5.2,1.8,56);disque(s,156,22,9,'or');halo(s,156,22,50,40,(255,210,120),.5);crete(s,56,5,'nuit',3.4,53);mer(s,56,f);return s
def lyn(f,h=0):
    s=Toile(W,H);b=1.1*S(f);r='nuit'
    s.meche((164,76+b),(178,60+b),(174,42+b),13,8,r,3.4);[s.meche((174,46+b),(174+q*10,32+b),(174+q*19,34+b),10,2,r,3.4) for q in(-1,1)]
    s.forme([(8,78+b),(14,56+b),(36,40+b),(70,33+b),(110,36+b),(146,50+b),(168,70+b),(168,102),(20,102)],r,22,amb=2.3,force=4.)
    [s.ligne([(14+5*i,82+b+i),(32+9*i,90+b),(60+12*i,96)],R[r][5]) for i in range(5)]
    m0=s.masque([(20,52+b),(38,38+b),(70,30+b),(110,33+b),(146,47+b),(152,57+b),(120,50+b),(84,48+b),(48,50+b),(26,60+b)]);s.pose(m0,'mousse',s.vol(m0,8,amb=2.2,grain=.5),1)
    g=rr(6)
    for a,c_ in g.random((70,2)):
        x=24+a*124;y=34+c_*20+abs(x-84)*.12+b
        if 0<=int(y)<H and m0[int(y*Z),int(x*Z)]: s.meche((x,y+2),(x+.4,y),(x,y-3.4),2.6,1.2,'violet',3.6+c_*1.5,0)
    for x,r2 in((92,'rouge'),(104,'bleu')): s.forme([(x-2.6,38+b),(x-2,29+b),(x+2,29+b),(x+2.6,38+b)],r2,2,amb=2.6);s.forme(capsule((x,26+b),(x,27+b),2,2),'hale',2,amb=3)
    flammes(s,113,121,40+b,9,f,3,4);oeil(s,38,70+b,'or',2.1,h);s.meche((28,65+b),(38,61+b),(49,66+b),4.4,1.6,r,2);s.ligne([(8,82+b),(26,80+b),(44,86+b),(50,84+b)],R[r][0]);return s
def lyn_d(s,f): mer(s,88,f,ton=2.8);ecume(s,6,172,88,f,15);navire(s,164,88,.62,'lin',S(f,2))
def isl_f(f): s=ciel('givre',4.8,1.4,70);crete(s,58,24,'givre',3.6,55,7);crete(s,72,10,'nuit',2,56);mer(s,82,f);return s
def isl(f,h=0):
    s=Toile(W,H);b=1.2*S(f);d=1.2*S(f,2)
    epaules(s,C,34+b*.4,44,'pierre',.5,60);visage(s,C,20+b*.4,.86,'pierre','glace',h,.3,ton=.6)
    voile_aile(s,[(70,60+b),(46,26+b),(10,28+b),(14,52+b),(30,62+b),(50,68+b)],'rouge',.2);voile_aile(s,[(116,60+b),(128,42+b),(150,40+b),(146,56+b),(130,66+b)],'rouge',-.2)
    ailes(s,34,40+d,('argent','lin','plume'),30,0,-60+5*S(f),16,(-1,),6);aigle(s,30,34+d,1.,1,'argent','or',0,.6,'braise',ton=.3)
    taureau(s,158,62+d,1.22,'suie','braise',.4)
    corps(s,[(122,104),(130,84),(104,72),(78,86),(66,72+b),(76,52+b),(96,50+b)],11,8,'rouge','peste',-1,crete_='suie',n=200);tete(s,98,52+b,1.5,1,'rouge',.05,.2 if h else .8+.2*S(f,1),'lin','or','lin','suie',ferme=h);return s
def isl_d(s,f): mer(s,90,f,ton=2.8);ecume(s,40,140,90,f,9)
def mar_f(f):
    s=ciel('nuit',2.2,1.,100,(150,28),90,2.8);[s.forme([(x-1,0),(x+22,0),(x+22,101),(x-1,101)],'bois',9,lisse=False,amb=1.1,grain=.4) for x in range(0,192,24)]
    s.forme([(134,8),(168,8),(168,46),(134,46)],'nuit',4,lisse=False,amb=2.6);disque(s,153,24,9,'lin');[s.forme(q,'bois',3,lisse=False,amb=2.8) for q in([(131,5),(171,5),(171,9),(131,9)],[(131,45),(171,45),(171,49),(131,49)],[(149,6),(152,6),(152,48),(149,48)])];halo(s,140,40,80,60,(130,160,230),.5);return s
def mar(f,h=0):
    s=Toile(W,H);b=1.3*S(f)
    for sx in(-1,1):
        for i in range(9): s.meche((C-6+sx*(4+2*i),10+2*i+b),(C-6+sx*(22+3*i),28+5*i+b),(C-6+sx*(20+5*i+3*S(f,i)),66+3*i+b),9,1.8,'noir',2.6 if sx<0 else 2.1)
    buste(s,C-6,34+b,'mort',24,-.4);[s.meche((C-6+sx*19,60+b),(C-6+sx*36,68+b),(C-6+sx*28,84),9,6,'mort',2.6) for sx in(-1,1)]
    minois(s,C-6,34+b,1.18,v=fiche('mara'),p='mort',iris='lin',lev='violet',dur=1.2,ferme=h);frange(s,C-6,34+b,'noir')
    if not h: [s.pose(((xx-C+6-sx*7.4)/4.2)**2+((yy-33-b)/2.4)**2<1,'violet',5.6,0) for sx in(-1,1)];[s.px([C-6+sx*7.4-.5],[32.6+b],R['noir'][0]) for sx in(-1,1)];halo(s,C-6,33+b,24,10,(190,120,255),.7)
    s.forme([(8,86),(20,78),(60,80),(110,79),(150,82),(186,88),(188,102),(6,102)],'lin',11,amb=1.7);[s.ligne([(30+24*i,82),(26+24*i,92),(32+24*i,100)],R['lin'][2]) for i in range(6)]
    s.forme([(150,82),(162,76),(182,78),(188,90),(156,92)],'lin',6,amb=2.6);s.forme([(154,80),(160,72),(170,71),(177,76),(177,84),(166,88),(156,87)],'hale',7,amb=2.4);s.ligne([(163,77),(166,78)],R['noir'][0]);s.ligne([(170,77),(173,78)],R['noir'][0]);s.forme([(165,82),(170,82),(170,86),(166,86)],'noir',2,amb=1);[s.meche((158+3*i,73),(158+4*i,69),(161+4*i,68),5,1.4,'or',2.6) for i in range(5)]
    for sx in(-1,1): poing(s,C-6+sx*28,83,.8,-sx,'mort',.2)
    return s
def tho_f(f): s=ciel('braise',4,1.,64);crete(s,64,16,'suie',2.4,61);sol(s,80,'mousse',2.2);return s
def tho(f,h=0):
    s=Toile(W,H);b=1.3*S(f)
    s.forme([(62,40),(130,40),(130,84),(62,84)],'bois',8,lisse=False,amb=2.4);[s.ligne([(62+6*i,42),(62+6*i,84)],R['bois'][1]) for i in range(1,12)];s.forme([(52,44),(74,14),(118,14),(140,44)],'peste',10,lisse=False,amb=2.);[s.ligne([(58+3.4*j,40-6*j),(134-3.4*j,40-6*j)],R['peste'][2]) for j in range(4)]
    [s.meche((x,16),(x+q*4,6),(x+q*12,2),5,1.4,'bois',3.4) for x,q in((74,-1),(118,1))];s.forme([(90,54),(102,54),(102,84),(90,84)],'braise',6,lisse=False,amb=2.6)
    corps(s,[(176,60),(186,80),(150,92),(96,95),(40,90),(14,74),(30,58),(70,66),(110,72),(150,62),(160,40+b),(140,24+b),(116,28+b)],9.5,8.5,'verre','peste',-1,crete_='mousse',n=300)
    tete(s,112,32+b,1.55,-1,'verre',.05,.2 if h else .75+.25*S(f,1),None,'or','lin','mousse',ferme=h);s.meche((176,60),(172,48),(180,40),8,1.4,'verre',2.8);return s
def tho_d(s,f):
    [s.pose(((xx-x)/3.4)**2+((yy-y)/2)**2<1,'or',4+BB*2+(xx<x),1) for x,y in [(18+a*156,95+abs(a-.5)*5+c*5) for a,c in rr(3).random((46,2))]];g=rr(8+int(f)//2).random((4,2));[s.px([18+a*150,17+a*150,19+a*150],[95+c*5]*3,R['or'][6]) for a,c in g]
def lej_f(f):
    s=ciel('nuit',4,1.1,90);etoiles(s,50,50);disque(s,150,22,14,'lin');halo(s,150,22,50,44,(140,160,220),.5);crete(s,76,8,'nuit',2,63);return s
def lej(f,h=0):
    s=Toile(W,H);b=1.6*S(f);v=5*S(f,.6)
    for sx in(-1,1): voile_aile(s,[(C+sx*18,46+b),(C+sx*48,8-v+b),(C+sx*92,20-v*.4+b),(C+sx*84,52+b),(C+sx*62,66+b),(C+sx*36,72+b)],'aile',.6 if sx<0 else .1,'suie')
    corps(s,[(C+8,70),(C+30,84),(C+52,78),(C+60,62+b)],6,2,'suie',None,ecail=False);s.forme([(C-22,50+b),(C+22,50+b),(C+18,82+b),(C-18,82+b)],'suie',13,amb=2.);[s.meche((C-18+5*i,54+b),(C-19+5.4*i,62+b),(C-17+5*i,72+b),7,1.6,'suie',2.8) for i in range(8)]
    for sx in(-1,1): s.meche((C+sx*14,74+b),(C+sx*22,78+b),(C+sx*20,84+b),10,7,'suie',2.8);serre(s,C+sx*21,82+b,.95,sx,'suie')
    lion(s,C,36+b,1.14,'fourrure','noir',.3)
    if h: [s.ligne([(C+sx*4,31+b),(C+sx*12,30+b)],R['noir'][0]) for sx in(-1,1)]
    return s
def lej_d(s,f):
    s.forme([(20,101),(58,90),(134,90),(172,101)],'bois',5,lisse=False,amb=2.6);s.forme([(22,99),(58,88),(134,88),(170,99),(134,92),(58,92)],'givre',3,lisse=False,amb=3.4);neige(s,f,40)
def gar_f(f): s=ciel('givre',3.4,1.,80);s.forme([(-4,102),(-4,10),(30,-4),(162,-4),(196,10),(196,102)],'pierre',20,lisse=False,amb=1.9,grain=.5);s.forme([(34,102),(38,44),(60,18),(110,10),(146,24),(160,60),(162,102)],'noir',12,lisse=False,amb=.8,force=1);pics(s,[(20+18*i,0,1,20+8*(i%3),6) for i in range(10)],'givre',-.4);halo(s,C,80,70,50,(90,150,200),.4);return s
def gar(f,h=0):
    s=Toile(W,H);b=1.5*S(f);r='loup';s.forme([(22,102),(26,66+b),(56,48+b),(92,50+b),(112,72+b),(112,102)],r,20,amb=1.9)
    for i in range(12): s.meche((34+6*i,50+4*(i%3)+b),(26+6.4*i,64+b),(24+6.6*i,82+4*(i%4)+b),11,1.8,r,2.5+.1*(i%3))
    loup(s,104,46+b,2.35,1,r,.06,.2 if h else .8+.2*S(f,1),'braise',ton=.2,ferme=h)
    for i in range(7): s.meche((74+5*i,72+b),(72+5.4*i,80+b),(72+5.6*i,90+3*(i%3)+b),8,1.6,'rouge',2.6+.2*(i%2))
    corps(s,[(60,44+b),(63,60+b),(74,76+b),(92,88+b)],4.4,4.4,'cuir',None,ecail=False,n=80);[(s.pose(np.hypot(xx-x,yy-y-b)<2.1,'or',s.vol(np.hypot(xx-x,yy-y-b)<2.1,2,amb=2.6),1)) for x,y in((60.5,50),(64,60),(70,70),(78,78),(87,85))];[s.forme(arc(58-9*i,72+3.4*i+b*(1-i/6),5.6,4,0,359,2.4),'fer',2,lisse=False,amb=2.4) for i in range(6)];return s
def thr_f(f):
    s=ciel('nuit',2.6,1.,100,(C,40),100,2.6);[s.forme([(x-9,-2),(x+9,-2),(x+9,102),(x-9,102)],'givre',8,lisse=False,amb=1.4) for x in(10,48,144,182)];pics(s,[(26+14*i,0,0,12+6*(i%3),5) for i in range(11)],'givre',-.6)
    for x in(29,163): s.forme([(x-5,48),(x+5,48),(x+3,56),(x-3,56)],'fer',3,lisse=False);flammes(s,x-6,x+6,48,20,f,4,int(x),'glace');halo(s,x,40,34,36,(80,180,220),.5)
    return s
def thr(f,h=0):
    s=Toile(W,H);b=1.3*S(f);cx=88;epaules(s,cx,58+b,62,'givre',-.1);[s.meche((cx-54+9*i,58+4*abs(i-6)*.5+b),(cx-56+9.4*i,68+b),(cx-54+9.2*i,80+4*(i%3)+b),12,2,'lin',2.6) for i in range(13)]
    for q in(-1,1): [s.meche((cx+q*(6+3*i),12+2*i+b),(cx+q*(26+i),24+5*i+b),(cx+q*(28-i),50+5*i+b),8,2,'argent',2.4) for i in range(6)]
    visage(s,cx,38+b,1.36,'givre','glace',h,.1 if h else .35+.12*S(f,1),sourcil='argent',hum=True,cle='thrym');meches(s,cx,62+b,11,25,36,'argent',7,6.6)
    s.forme([(cx-24,20+b),(cx-26,4+b),(cx-17,12+b),(cx-11,0+b),(cx-5,11+b),(cx,-3+b),(cx+5,11+b),(cx+11,0+b),(cx+17,12+b),(cx+26,4+b),(cx+24,20+b),(cx,16+b)],'or',3,lisse=False,amb=2.4);[s.pose(np.hypot(xx-cx-x,yy-14-b)<2.2,'rouge',4+BB,1) for x in(-13,0,13)]
    s.forme([(156,44+b),(164,44+b),(164,92+b),(156,92+b)],'cuir',3,lisse=False,amb=2.6);s.forme([(138,24+b),(180,24+b),(184,32+b),(182,46+b),(138,46+b),(136,32+b)],'fer',8,lisse=False,amb=2.5,force=4.6);s.forme([(142,31+b),(178,31+b),(178,36+b),(142,36+b)],'or',2,lisse=False,cont=0,amb=2.6)
    if f%4<2: s.ligne([(132,16),(136,24),(133,28),(139,36)],R['glace'][6]);s.ligne([(188,20),(184,28),(188,34)],R['glace'][5])
    poing(s,160,74+b,1.3,-1,'givre',.3);poing(s,28,88+b,1.2,1,'givre',.3);return s
N={'skoll-hati':(skoll_f,skoll,rien),'hyrrokkin':(hyr_f,hyr,lambda s,f:(mer(s,93,f,ton=2.8),ecume(s,16,120,93,f,9))),'mokkurkalfi':(mok_f,mok,goutte),'hafgufa':(haf_f,haf,haf_d),'grafvitnir-snakes':(gm_f,gm,gm_d),'thjazi':(thj_f,thj,rien),'lyngbakr':(lyn_f,lyn,lyn_d),'icelands-guardians':(isl_f,isl,isl_d),'mara':(mar_f,mar,rien),'ragnar':(tho_f,tho,tho_d),'bodvar-bjarki':(lej_f,lej,lej_d),'garm':(gar_f,gar,lambda s,f:neige(s,f,24)),'thrym':(thr_f,thr,rien)}
def planche(D,nom,n=3,k=3):
    from betes import compose
    from concurrent.futures import ProcessPoolExecutor as E
    global _D;_D=D
    with E(4) as e: O=list(e.map(_c,D))
    S_=Image.new('RGB',(n*(W*k+6),-(-len(D)//n)*(H*k+6)))
    for i,o in enumerate(O): S_.paste(Image.fromarray(o).resize((W*k,H*k),0),(i%n*(W*k+6),i//n*(H*k+6)))
    S_.save(nom)
def _c(k):
    from betes import compose
    return compose(_D,k,1)
if __name__=='__main__': planche(N,'mn.png')
