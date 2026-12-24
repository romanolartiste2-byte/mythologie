"""les serpents ailes d'Herodote, le sag de Beni Hassan, les felins au long cou"""
from chasse_base import *
# ---- SERPENTS AILES : le defile, au printemps
def ail_f(f):
    s=ciel('jaune',4.4,2.2,84);halo(s,96,40,80,50,(255,220,130),.45)
    for i,(x,y,k) in enumerate(((60,14,.5),(80,30,.35),(122,12,.45),(140,28,.3),(108,24,.28),(72,46,.25),(128,44,.25))): # le vol, au loin
        w=2.4*S(f,i*1.7);[s.meche((x,y),(x+q*7*k,y-(6+w)*k),(x+q*15*k,y+(1-w)*k),5*k,.8,'aileb',2,0) for q in(-1,1)];s.meche((x,y-3*k),(x+4*k,y+7*k),(x-2*k,y+15*k),2.4*k,.8,'olive',2,0)
    for P,r,t in(([(-4,104),(-4,18),(8,14),(16,26),(26,24),(34,42),(40,60),(52,74),(58,104)],'minium',1.7),([(196,104),(196,10),(182,12),(174,28),(164,26),(156,46),(150,62),(138,76),(132,104)],'minium',1.5)):
        m=s.forme(P,r,14,lisse=False,amb=t,force=3.8);module(s,m&(((yy+.16*xx+3*np.sin(xx*.13))%11)<1.4),r,-1);module(s,m&(((yy+.16*xx+3*np.sin(xx*.13)-2)%11)<1.1),r,.8)
    sol(s,80,'jaune',3.2);g=rr(5)
    for i in range(46): # monceaux d'epines
        a,c,d=g.random(3);x=20+150*a;y=84+14*c;s.ligne([(x,y),(x+7*d-2,y-2-3*c)],R['ivoire'][5 if c>.4 else 4]);[s.ligne([(x+(7*d-2)*u,y-(2+3*c)*u),(x+(7*d-2)*u+1,y-(2+3*c)*u-2.4)],R['ivoire'][4]) for u in(.2,.5,.8)] if i%3==0 else 0
    return s
def aile_peau(s,x,y,q,k,b,r='aileb'):
    F=lambda P:[(x+q*a*k,y+c*k) for a,c in P];voile_aile(s,F([(0,0),(26,-28-b),(64,-20-2*b),(62,4-b),(48,18-b),(30,22),(10,18)]),r,.3 if q<0 else 0,'aileb')
    w=F([(26,-28-b)])[0]
    for P in((64,-20-2*b),(62,4-b),(48,18-b),(30,22)): p=F([P])[0];[s.ligne([((w[0]+(p[0]-w[0])*u),(w[1]+(p[1]-w[1])*u)),((w[0]+(p[0]-w[0])*(u+.1)),(w[1]+(p[1]-w[1])*(u+.1))+4)],R[r][5]) for u in(.35,.55,.75)]
def ail(f,h=0):
    s=Toile(W,H);b=1.6*S(f);w=4*S(f,2)
    for q in(-1,1): aile_peau(s,C+q*8,56+b,q,1.16,w)
    corps(s,[(60,99),(40,94),(52,84),(84,90),(122,98),(140,88),(120,76),(98,78),(90,66+b),(96,50+b),(C,38+b)],5,10,'olive','pap',1,n=260)
    # taches de couleuvre d'eau
    for x,y in((62,86),(78,90),(96,94),(114,96),(134,92),(132,80),(116,76)): module(s,(((xx-x)/3.4)**2+((yy-y+2)/3)**2<1)&s.a,'olive',-1.4)
    face_serp(s,C,34+b,1.42,h,0 if h else .75+.16*S(f,1),'olive','pap','braise',f)
    return s
def ail_d(s,f):
    # l'ibis noir, au col courbe
    x,y=26,72+.6*S(f,1);r='suieb'
    [s.meche((x+a,y+14),(x+a+1,y+20),(x+a,y+27),1.8,1.4,'minium',1.8) for a in(-2,3)];s.meche((x-10,y+6),(x-14,y+9),(x-18,y+14),6,2,r,2.2)
    s.forme([(x-13,y+8),(x-9,y+1),(x,y-2),(x+8,y+1),(x+9,y+8),(x+2,y+14),(x-7,y+14)],r,8,amb=2.3);[s.meche((x-1+2*i,y+2+2*i),(x-7,y+6+2*i),(x-14,y+8+2.4*i),4,1,r,2.8,0) for i in range(4)]
    s.meche((x+6,y+3),(x+13,y-3),(x+8,y-10),5,3.4,r,2.8,1,False);s.meche((x+8,y-9),(x+7,y-13),(x+11,y-14),4.6,4,r,2.9,1,False);rond(s,x+11,y-13,3.6,3.2,r,amb=2.8);s.meche((x+13,y-14),(x+22,y-15),(x+26,y-6),2.8,.9,'suieb',3.6);s.px([x+12],[y-14],R['carn'][5]);s.px([x+12.6],[y-14],R['carn'][5])
    # un petit serpent dans son bec
    X,Y=x+26,y-6;s.meche((X-3,Y-1),(X+3,Y+5+S(f,1)),(X-1,Y+12),2.4,1,'olive',3.4);s.meche((X,Y+1),(X+6,Y-3+S(f)),(X+9,Y+3),4,.8,'aileb',3)
# ---- LE SAG : paroi peinte, chasse au desert
def sag_f(f):
    s=Toile(W,H);s.a[:]=True;g=nd.gaussian_filter(rr(4).random(SH),2*Z);g=(g-g.mean())/g.std();s.pose(yy>0,'stuc',4.3+.45*g+BB*.7+.6*np.clip(1-np.hypot((xx-90)/110,(yy-40)/60),0,1),0)
    lisiere(s,3);s.pose((yy>9)&(yy<10),'lapis',2.4,0)
    for i in range(33): s.meche((3+6*i,0),(3+6*i,2),(3+6*i,4),3,1,('lapis','carn','vert')[i%3],3,0)
    s.pose((yy>86)&(yy<87.4),'minium',2.6+BB,0);s.pose(yy>87.4,'jaune',4+BB*.9+.4*g,0);s.pose((yy>87.4)&(np.sin(xx*.5+np.sin(yy*.7)*2)*np.sin(yy*1.3+xx*.1)>.6),'minium',3.4,0)
    c=R['minium'][3];signes(s,14,16,62,('roseau','eau','ra','vip','pain'),R['lapis'][2]);signes(s,24,16,50,('plume','oeil','ankh'),R['lapis'][2]);[s.ligne([(x,14),(x,60)],c) for x in(8,19,30)]
    # une gazelle qui fuit, un lievre, un buisson
    def gaz(x,y,k,r,q=1):
        F=lambda P:[(x+q*a*k,y+e*k) for a,e in P];[s.meche(*F(P),2.4*k,1.2*k,r,2.8) for P in([(-9,3),(-15,8),(-19,12)],[(-7,4),(-12,10),(-14,15)],[(8,3),(14,7),(20,9)],[(6,4),(11,9),(15,14)])]
        s.forme(F([(-11,-2),(-4,-4),(5,-4),(10,-6),(11,1),(5,5),(-5,4),(-11,4)]),r,4*k,amb=2.8);s.meche(*F([(9,-3),(13,-7),(14,-13)]),5*k,3*k,r,2.9,1,False);s.forme(F([(12,-12),(13,-16),(17,-15),(22,-12),(20,-10.6),(15,-10)]),r,2*k,amb=2.9);[s.meche(*F([(14+a,-15),(12+a,-20),(15+a,-25)]),1.4*k,.7,'noir',2.4,0) for a in(0,2)];s.px(*zip(*F([(16,-13)])),R['noir'][0])
    gaz(166,66,.92,'minium',1);s.pose((yy>79)&(yy<80)&(xx>142)&(xx<188),'minium',2.6,0)
    # le lievre
    x,y=168,30;s.forme([(x-8,y+3),(x-4,y-3),(x+3,y-3),(x+7,y),(x+6,y+5),(x-5,y+6)],'jaune',4,amb=2.4);rond(s,x+9,y-2,3.4,3,'jaune',amb=2.6);[s.meche((x+7+a,y-4),(x+2+a,y-9),(x-1+a,y-14),2.8,1,'jaune',2.6) for a in(0,2.6)];s.meche((x-6,y+4),(x-11,y+8),(x-15,y+7),2.4,1.4,'jaune',2.6);s.meche((x+5,y+4),(x+11,y+7),(x+15,y+5),2.2,1.2,'jaune',2.6);s.px([x+10],[y-3],R['noir'][0]);s.pose((yy>40)&(yy<41)&(xx>144)&(xx<188),'minium',2.6,0)
    for i in(-2,-1,0,1,2): s.meche((44,86),(44+3*i,76),(44+6*i,68+abs(i)*3),2.2,1,'vert',3,0)
    return s
def tete_faucon(s,x,y,k,sx,h,r,f=1,g=.4):
    e=fermes(h);F=tourne(x,y,k,sx,0);G=4*g
    s.forme(F([(8,5),(14,6+G*.6),(15.6,7.6+G),(12,9.6+G),(6,11+G*.4),(2,9)]),'or',3*k,amb=2.)
    if g>.05: s.forme(F([(8,4),(16,5),(14.6,7.4+G*.8),(10,8+G*.4)]),'gueule',2*k,cont=0,amb=1.7);s.meche(*F([(8,7),(11,6+G*.3),(14,6.6+G*.5)]),2.4*k,.8,'babou',3)
    m=s.forme(F([(-14,14),(-16,2),(-12,-9),(-3,-14),(6,-12),(12,-6),(13,2),(10,8),(4,13),(-4,17)]),r,10*k,amb=2.6,force=4.4)
    for j in range(5): [s.meche(*F([(-3-3.2*j+a,-12+1.6*j+6*i),(-6-3*j+a,-9+1.6*j+6*i),(-9-2.6*j+a,-4+1.6*j+6*i)]),3.4*k,1,r,2.6-.2*j,0) for i,a in((0,0),(1,-1),(2,-1.6),(3,-1))]
    s.forme(F([(10,-5),(14,-5),(18.4,-2),(20.6,3),(20,9),(18,9.6),(16.6,5.6),(13,5),(10,5.6)]),'or',4*k,amb=2.9,force=4.4);s.forme(F([(16.4,-1),(20,1),(20.4,9),(18,9.6),(16.8,5)]),'noir',2*k,cont=0,amb=2.3);s.ligne(F([(11.6,-3.4),(15,-3),(17,-1)]),R['or'][6]);s.px(*zip(*F([(14.6,-1.4)])),R['or'][1])
    s.forme(F([(-8,2),(0,0),(10,2),(8,9),(2,14),(-6,14),(-11,9)]),'ivoire',7*k,cont=0,amb=2.6);[s.meche(*F([(-6+3.4*i,9+1.4*(i%2)),(-6.6+3.4*i,12),(-8+3.4*i,16)]),3.4*k,1,'ivoire',2.9,0) for i in range(4)]
    # moustache et larme du faucon
    s.meche(*F([(3,1),(5,8),(2,15)]),5*k,1.4,'noir',1.8,0);s.meche(*F([(-3,1),(-8,3),(-11,8)]),2.6*k,1,'noir',1.8,0)
    s.forme(F([(-4,-2),(0,-7),(7,-7),(10,-3),(6,1.4),(0,1.6)]),'noir',3,cont=0,amb=.9,force=1);p=F([(3.6,-2.8)])[0]
    if e: s.ligne(F([(-2,-2),(3,-1),(8,-3)]),R['or'][5])
    else: rond(s,p[0],p[1],3.7*k,3.5*k,'or',3,cont=0,amb=3.4);s.pose(np.hypot(xx-p[0],yy-p[1])<2.1*k,'noir',1.,0);s.px([p[0]-1.4*k],[p[1]-1.4*k],R['lin'][6]);s.px([p[0]-1.4*k+.5],[p[1]-1.4*k],R['lin'][6])
    s.meche(*F([(-5,-5),(2,-10.6),(12,-4.6)]),3.4*k,1.3,r,3.8)
def sag(f,h=0):
    s=Toile(W,H);b=1.*S(f);r='jaune';p='minium'
    # queue en lotus
    s.meche((139,50+b),(160,44+b),(150,24+b),5,3.4,p,2.8,1,False);lotus(s,149,18+b+.6*S(f,1),1.6,'lin','vert')
    # pattes du fond
    for P,w in(([(122,58+b),(116,72),(122,84)],(12,6)),([(74,60+b),(80,74),(72,84)],(11,6))): s.meche(*P,*w,p,1.6,1,False)
    s.forme([(116,82),(124,82),(125,87),(114,87)],'noir',2,lisse=False,amb=2.4);s.forme(capsule((68,85),(74,85),2.8,3),p,3,amb=1.8)
    # corps : avant de lion, arriere de cheval
    s.forme([(62,40+b),(78,36+b),(100,42+b),(122,37+b),(140,42+b),(146,54+b),(138,66+b),(118,65+b),(100,62+b),(82,66+b),(66,60+b)],r,16,amb=2.4,force=4.4)
    m=s.masque([(104,41+b),(122,37+b),(140,42+b),(146,54+b),(138,67+b),(118,66+b),(106,62+b)]);n=m&(xx>108+2.6*np.sin(yy*.8));s.pose(n,p,s.vol(m,14,amb=2.4,force=4.4),0)
    for i in range(7): s.meche((108+5*i,39+b+abs(i-3)*.4),(109+5*i,46+b),(107+5*i,54+b),2.6,.8,'stuc',3.6,0) # rayures peintes
    for x,y in((70,46),(78,42),(86,47),(94,44),(80,53),(90,56),(98,53),(72,55),(75,49),(83,60),(90,50),(97,58),(103,47),(74,61)): rond(s,x,y+b,1.9,1.6,p,cont=0,amb=2)
    # pattes avant : lion ; arriere : cheval
    s.meche((68,54+b),(56,68),(58,80),13,8,r,2.7,1,False);s.forme([(50,80),(62,79),(64,87),(47,87)],r,4,amb=2.8);[(s.ligne([(50+4*i,82),(49+4*i,87)],R[r][1]),s.meche((48.6+4*i,85),(47.4+4*i,86.6),(47+4*i,88),1.8,.7,'lin',4.6,0)) for i in range(3)]
    s.meche((138,56+b),(146,68),(138,76),14,6,p,2.8,1,False);s.meche((139,73),(136,79),(139,84),6,5,p,2.8,1,False);s.forme([(134,81),(143,81),(146,87),(132,87)],'noir',2.6,lisse=False,amb=2.6);s.meche((137,79),(133,81),(133,84),4,1,'lin',3)
    # encolure de faucon et collier
    s.forme([(58,34+b),(52,22+b),(62,12+b),(78,18+b),(84,34+b),(80,48+b),(66,52+b),(58,46+b)],'suieb',10,amb=2.2)
    for j in range(5): [s.meche((57+5*i+2*(j%2),22+5.6*j+b),(59+5*i,26+5.6*j+b),(59+5*i+2*(j%2),31+5.6*j+b),5.4,1.4,'suieb' if (i+j)%4 else 'oie',2.7-.15*i,1) for i in range(5)]
    for j,c in enumerate(('or','carn','lapis','or')): s.meche((55+j*.4,44+3.*j+b),(68,53+3.*j+b),(83-j*.2,40+3.*j+b),3.2,3.2,c,3.2,1,False)
    tete_faucon(s,62,23+b,1.32,-1,h,'suieb',f,0 if h else .7+.2*S(f,1));return s
# ---- LES FELINS AU LONG COU : comme sur la palette de Narmer
def fel_f(f):
    s=Toile(W,H);s.a[:]=True;g=nd.gaussian_filter(rr(8).random(SH),(1.4*Z,2.6*Z));g=(g-g.mean())/g.std();s.pose(yy>0,'schiste',3.3+.5*g+BB*.7-1.1*np.clip(np.hypot((xx-C)/110,(yy-50)/70)-.45,0,2),0)
    [s.ligne([(a*W,b*H),(a*W+4+9*c,b*H+3*c-1)],R['schiste'][2 if c>.5 else 5]) for a,b,c in rr(15).random((50,3))]
    # registres graves
    for y in(8,91): s.pose(np.abs(yy-y)<1.1,'schiste',2+2.8*(yy>y)+BB*.4,0)
    def homme(x,q):
        r='schiste';Y=88;[s.meche((x+q*a,Y-24),(x+q*(a+e),Y-12),(x+q*(a+e*1.2),Y-1),6,3.6,r,3.6,1,False) for a,e in((-3,-3),(3,4))];[s.forme([(x+q*(a-3),Y-2),(x+q*(a+5),Y-2),(x+q*(a+6),Y+1),(x+q*(a-3),Y+1)],r,2,amb=3.4) for a in(-6,7)]
        s.forme([(x-7,Y-26),(x-6,Y-36),(x+6,Y-36),(x+7,Y-26),(x+8,Y-18),(x-8,Y-18)],r,5,amb=3.2);[s.ligne([(x-6+3*i,Y-28),(x-7+3.4*i,Y-19)],R[r][2]) for i in range(5)];s.forme([(x-9,Y-51),(x+9,Y-51),(x+6,Y-36),(x-6,Y-36)],r,6,amb=3.2)
        s.forme(capsule((x+q*8,Y-49),(x+q*17,Y-42),3.2,2.6),r,3,amb=3.4);s.forme(capsule((x-q*7,Y-48),(x+q*9,Y-38),3.2,2.6),r,3,amb=3.6);rond(s,x+q*1,Y-57,5.4,6,r,amb=3.2);s.forme([(x-q*6,Y-49),(x-q*7,Y-61),(x,Y-65),(x+q*5,Y-62),(x+q*2,Y-57),(x-q*1,Y-49)],r,4,amb=2.4);s.px([x+q*3.4],[Y-57.6],R[r][0]);s.px([x+q*4],[Y-57.6],R[r][0]);s.ligne([(x+q*3,Y-53.6),(x+q*6,Y-53.6)],R[r][1])
    homme(14,1);homme(178,-1);return s
def tete_lionne_p(s,x,y,k,sx,h,g,r='fauve',a=0):
    e=fermes(h);F=tourne(x,y,k,sx,a);G=5*g
    s.forme(F([(0,6),(10,6+G*.5),(17,7+G),(16,10+G),(8,12+G),(-3,11)]),r,4*k,amb=2.1)
    if g>.05: s.forme(F([(2,4),(17,5),(15,7.6+G),(8,8+G*.7)]),'gueule',3*k,cont=0,amb=1.6);s.meche(*F([(4,8+G*.2),(9,6.6+G*.6),(14,7+G)]),2.6*k,1,'babou',3.2);s.meche(*F([(14.6,8+G),(15,5.6+G),(14.6,3+G)]),2*k,.6,'lin',4.6)
    for d,t in((4,-.6),(0,0)): s.forme(F([(-7+d,-7),(-9+d,-14),(-4+d,-18),(1+d,-15),(2+d,-8)]),r,4*k,amb=2.4+t);s.forme(F([(-5+d,-9),(-6+d,-13.6),(-3.4+d,-15.6),(-.6+d,-13),(-.4+d,-9)]),'noir',2*k,cont=0,amb=2+t)
    s.forme(F([(-11,5),(-12,-4),(-6,-10),(2,-10.6),(8,-7),(14,-4),(19,-2),(20,3),(17,6),(9,6),(3,9),(-5,11)]),r,8*k,amb=2.6,force=4.4)
    s.forme(F([(9,0),(17,-.6),(19.6,3),(17,6),(9,6)]),'lin',3*k,cont=0,amb=2.7);s.forme(F([(16,-3.4),(20,-2.4),(20.4,.6),(17.6,1)]),'babou',2*k,cont=0,amb=2.2);[s.px(*zip(*F([(11+2*i,2+1.4*j)])),R[r][1]) for i in range(3) for j in range(2)]
    for i in range(3): s.ligne(F([(12,3+i),(5,4+3*i),(-1,3+4*i)]),R['lin'][5])
    s.forme(F([(0,-3),(4,-6.6),(9.6,-4.6),(11,-2),(6,-1),(2,-.6)]),'noir',3,cont=0,amb=.8,force=1);p=F([(5.6,-3.4)])[0]
    if e: s.ligne(F([(2,-2.6),(6,-2),(9.6,-3)]),R['or'][4])
    else: m=((xx-p[0])/(2.9*k))**2+((yy-p[1])/(1.8*k))**2<1;s.pose(m,'or',5,0);s.pose(m&(np.hypot(xx-p[0],yy-p[1])<1.1*k),'noir',1.,0);s.px([p[0]-.8],[p[1]-.8],R['lin'][6])
    s.meche(*F([(1,-1),(2,4),(5,7)]),1.6*k,.8,'noir',1.4,0);s.meche(*F([(-1,-6),(5,-9.4),(12,-5)]),2.8*k,1,r,3.8)
    if g>.05: s.meche(*F([(15,4.6),(15.6,8),(14.8,11)]),2.4*k,.7,'lin',4.8)
R['fauv2']=hx('0c0808 3a2220 643c30 946048 c08c64 e4bc90 fff0d0')
def fel(f,h=0):
    s=Toile(W,H);b=1.*S(f)
    # le godet a fard, au centre de l'anneau
    m=np.hypot(xx-C,yy-55)<16;s.pose(m,'schiste',1.4+1.7*np.clip(((xx-C)*.5+(yy-55)*.8)/16,-.4,1)+BB*.5,1);s.pose(np.hypot(xx-C,yy-57)<9.6,'verre',2.6+1.4*np.clip(((xx-C)*.5+(yy-57)*.8)/10,-.6,1)+BB*.8,0)
    N={q:[(C+q*42,72+b),(C+q*34,87),(C+q*8,85),(C-q*15,74),(C-q*22,55),(C-q*14,39+b*.5),(C+q*5,32+b),(C+q*26,32+b),(C+q*37,24+b),(C+q*30,15+b)] for q in(-1,1)}
    for q,r in((1,'fauv2'),(-1,'fauve')): # corps
        X=C+q*56;s.meche((X+q*14,60+b),(X+q*22,46),(X+q*13,36+2*S(f,q)),4,2.4,r,2.8,1,False);s.meche((X+q*13,38+2*S(f,q)),(X+q*13,33),(X+q*18,29+2*S(f,q)),6,1.4,'brun',3)
        s.meche((X+q*9,72),(X+q*5,82),(X+q*8,92),9,6,r,1.8,1,False);s.meche((X-q*7,74),(X-q*3,84),(X-q*6,92),8,6,r,1.8,1,False)
        s.forme([(X-q*17,68+b),(X-q*10,59+b),(X+q*4,60+b),(X+q*14,58+b),(X+q*19,68+b),(X+q*14,78+b),(X,77+b),(X-q*13,81+b)],r,11,amb=2.4,force=4.4)
        s.meche((X+q*13,70+b),(X+q*20,80),(X+q*13,91),12,6.4,r,2.9,1,False);s.meche((X-q*12,72+b),(X-q*14,82),(X-q*12,91),11,6.4,r,3,1,False)
        for a in(13,-12,): s.forme(capsule((X+q*a,94),(X+q*(a-6),95),3.6,3.2),r,3.4,amb=3);[s.ligne([(X+q*(a-4-2.2*i),93),(X+q*(a-5-2.2*i),97)],R[r][1]) for i in range(3)]
        pli(s,[(X+q*8,62+b),(X+q*6,70+b),(X+q*10,76+b)],r,.8,1.2)
    # cous entrelaces : trois croisements, dessus dessous
    def cou(q,r,t0=0,t1=1,ct=1):
        Q=spl(N[q],240);d=np.full(SH,9.);ix=np.zeros(SH)
        for i,p in enumerate(Q):
            u=i/239
            if not t0<=u<=t1: continue
            e=np.hypot(xx-p[0],yy-p[1])/(7.2-1.8*u);j=e<d;d[j]=e[j];ix[j]=i
        m=d<1;s.pose(m,r,s.vol(m,6.4,amb=2.5,force=4.4),ct) if ct else s.pose(m&(d<.9),r,3.6-1.*d,0);module(s,m&((ix%13)<1.6),r,-.8);module(s,m&(d<.35),r,.5)
    cou(1,'fauv2');cou(-1,'fauve');cou(1,'fauv2',.47,1);cou(1,'fauv2',.44,.5,0)
    # colliers et cordes des gardiens
    for q in(-1,1): [s.ligne([(C+q*41,24+b+e),(C+q*56,34+e),(C+q*68,40+e)],R['pap'][c]) for e,c in((0,5),(1,2))]
    g=0 if h else .8+.2*S(f,1)
    for q,r in((1,'fauv2'),(-1,'fauve')): s.meche((C+q*31,31+b),(C+q*37,29+b),(C+q*42,24+b),3,3,'carn',3.2,1,False);tete_lionne_p(s,C+q*24,18+b,.98,-q,h,g,r,2)
    return s
A2={'winged-snakes':(ail_f,ail,ail_d),'sag-of-beni-hasan':(sag_f,sag,rien),'long-necked-beasts':(fel_f,fel,rien)}
if __name__=='__main__': sauve(A2,sys.argv[2:])
