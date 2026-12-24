"""le serpent de l'ile du ka, le grand chat d'Heliopolis, l'oie Gengen-our"""
from chasse_base import *
# ---- LE SERPENT DU KA : l'ile en plein soleil, le naufrage a plat ventre
def ka_f(f):
    s=ciel('bleus',5.8,3.4,52);[s.pose(((xx-x-1.6*S(f,x))/l)**2+((yy-y)/4)**2<1,'lin',5.4+BB,0) for x,y,l in((40,14,20),(54,17,15),(150,9,24),(120,26,13))]
    m=rampe_eau(s,50,f,'bleus',3.2);s.pose(m&(yy<51.6),'lin',5,0);s.pose((yy>62)&(yy<67+1.5*np.sin(xx*.13+f*math.pi/4)),'turq',5.2+BB,0)
    s.pose(yy>66+1.5*np.sin(xx*.13+f*math.pi/4),'sable',5.2+BB*.9-.03*(yy-66)+.6*(np.sin(yy*1.1+np.sin(xx*.09)*3)>.8),1)
    palmier(s,14,82,56,1.05,f);palmier(s,170,80,60,1.15,f,-.2);palmier(s,186,88,42,.9,f,.2)
    for x,y,k in((4,92,1.2),(24,86,.9),(182,94,1.3),(160,85,.9)):
        for i in range(9): u=math.radians(-170+20*i);s.meche((x,y+5),(x+7*k*math.cos(u),y-6*k*abs(math.sin(u))),(x+12*k*math.cos(u)+S(f,i),y+1-13*k*abs(math.sin(u))),3.4*k,.8,'mousse',2.3+.2*(i%3))
        [rond(s,x+a*k,y-b*k,1.7,1.9,'vin',amb=2.6) for a,b in((-4,2),(2,5),(5,1))]
    return s
def ka(f,h=0):
    s=Toile(W,H);b=1.2*S(f);r='or'
    corps(s,[(196,92),(176,97),(150,99),(116,94),(98,84),(110,72),(142,72),(166,80),(160,92),(130,96)],4,9.6,r,'lapis',1,n=230,ton=-.3)
    corps(s,[(160,86),(138,92),(112,84),(116,66),(134,54+b),(140,38+b),(126,26+b)],12,13,r,'lapis',-1,n=220,ton=.1)
    U,L=tete_serp(s,112,30+b,1.62,-1,.1 if h else .42+.1*S(f,1),h,r,'jaune',a=6,sourcil='lapis',oe='carn',f=f,crocs=.7)
    # barbe divine tressee, plus de deux coudees
    B=L([(18,7),(21,14),(17,24),(20,34),(25,38)]);Q=spl(B,60);d=np.full(SH,99.);ix=np.zeros(SH)
    for i,q in enumerate(Q): e=np.hypot(xx-q[0],yy-q[1])/(4.6-2*i/60);j=e<d;d[j]=e[j];ix[j]=i
    m=d<1;s.pose(m,'lapis',s.vol(m,4,amb=2.4),1);s.pose(m&(((ix*.9+np.abs(xx-np.interp(ix,range(60),Q[:,0]))*1.4)%7)<2),'or',4,0);p=L([(15,5.4),(23,5),(22.4,9),(15.6,9.4)]);s.forme(p,'lapis',2,lisse=False,amb=3)
    return s
def ka_d(s,f):
    # le marin, a plat ventre
    y=92+.4*S(f,2);s.meche((14,y+2),(24,y-1),(34,y+1),6,5,'cuivre',2.8,1,False);s.forme([(23,y-3),(34,y-2.4),(35,y+3.4),(24,y+4)],'lin',4,amb=2.8);s.meche((36,y),(45,y-1.6),(50,y),6.4,5,'cuivre',3,1,False);s.meche((47,y+1),(54,y+3),(60,y+1.6),3,2,'cuivre',3.2,1,False);rond(s,53,y-3.4,3.5,3.4,'cuivre',amb=2.8);s.forme([(49.6,y-7),(54,y-7.6),(56.4,y-5),(53,y-4.4),(52,y),(48.6,y-1)],'noir',2.4,cont=0,amb=2.4);s.pose((((xx-36)/30)**2+((yy-y-5.4)/1.5)**2<1),'sable',3,0);s.meche((16,y+3),(8,y+4),(2,y+2),4.6,2.6,'cuivre',2.7,1,False)
    for x,z in((78,96),(100,98),(6,97)): lotus(s,x,z,.01)
# ---- LE GRAND CHAT : la nuit du combat, sous l'arbre ished
def feuilles(s,x,y,rx,ry,n,r,ton,seed,f=0):
    g=rr(seed);P=sorted([(a,b) for a,b in g.random((n,2))*2-1 if a*a+b*b<1],key=lambda p:-p[1] if 0 else p[1]*-1)
    for a,b in P: X,Y=x+a*rx+.7*S(f,a*5),y+b*ry;u=g.random()*6.3;s.meche((X,Y),(X+3*math.cos(u),Y+1.5),(X+6*math.cos(u),Y+4+2*math.sin(u)),4.6,.8,r,ton-1.1*b-.7*a+.5*g.random())
def cha_f(f):
    s=ciel('vert',3.4,1.3,80);etoiles(s,40,46,'jaune',5);halo(s,46,34,70,54,(240,220,130),.6);disque(s,46,34,17,'jaune',5.6);m=np.hypot(xx-46,yy-34)<17;[s.pose(m&(np.hypot(xx-a,yy-b)<c),'jaune',4.6,0) for a,b,c in((40,28,3),(50,38,4),(43,42,2))]
    crete(s,78,9,'vert',1.6,14,8);[s.forme([(x-4,80),(x-2.6,80-h),(x,76-h),(x+2.6,80-h),(x+4,80)],'vert',4,lisse=False,amb=2.2) for x,h in((14,30),(74,24))]
    sol(s,84,'olive',2.2)
    s.forme([(150,100),(156,76),(152,52),(142,38),(148,34),(160,46),(164,30),(171,30),(171,48),(184,36),(188,40),(176,58),(174,78),(182,100)],'brun',10,amb=2);[pli(s,[(158+4*i,50),(160+3*i,74),(156+7*i,96)],'brun',.8,1.3) for i in range(4)]
    feuilles(s,162,20,44,24,150,'mousse',2.4,3,f)
    [rond(s,x,y+.5*S(f,x),2,2.4,'jaune',amb=2.6) for x,y in((136,30),(150,18),(168,34),(180,20),(158,38),(186,34),(146,8))];return s
def tete_chat(s,cx,cy,k,h,g=.0,r='chatr'):
    F=lambda P:[(cx+a*k,cy+b*k) for a,b in P];M=lambda q,P:F([(q*a,b) for a,b in P]);h=fermes(h);G=10*g
    for q in(-1,1):
        s.forme(M(q,[(4,-14),(10,-30),(14.6,-39),(18,-34),(20.6,-20),(20,-8),(10,-8)]),r,6*k,amb=2.4+(q<0)*.4,force=4.4);s.forme(M(q,[(8.6,-15),(12,-27),(14.8,-34),(17,-28),(18,-18),(15,-11)]),'gueule',4*k,cont=0,amb=2.2);[s.meche(*M(q,[(8+2*i,-10),(9.4+2*i,-17),(11.6+1.7*i,-24+2*i)]),2.6*k,.7,'lin',3.6,0) for i in range(3)]
        for i in range(6): u=math.radians(-6+15*i);s.meche((cx+q*15*math.cos(u)*k,cy+(1+13*math.sin(u))*k),(cx+q*21*math.cos(u)*k,cy+(3+17*math.sin(u))*k),(cx+q*23*math.cos(u+.14)*k,cy+(5+21*math.sin(u+.14))*k),6*k,1,r,2.5+(q<0)*.4)
    X,Y=cx-20*k,cy-15*k;rr_=np.hypot(xx-X,(yy-Y))/k;s.pose((rr_<4.6)&(rr_>2.8),'or',3.6+1.4*(xx<X)+BB,1)
    if g>.05: s.forme(F([(-7,10),(7,10),(6.4,14+G),(0,18+G),(-6.4,14+G)]),r,4*k,amb=2.2);s.forme(F([(-5.4,9),(5.4,9),(4.6,13+G),(0,15+G),(-4.6,13+G)]),'gueule',4*k,amb=1.6);s.forme(F([(-3,11+G*.5),(3,11+G*.5),(2.4,14+G),(-2.4,14+G)]),'babou',2*k,cont=0,amb=2.8)
    s.forme(F([(-9,-16),(0,-17.4),(9,-16),(16,-9),(18,0),(15,8),(8,13),(0,14.6),(-8,13),(-15,8),(-18,0),(-16,-9)]),r,12*k,amb=2.4,force=4.4)
    for i in range(5): u=(i-2)*2.8;s.meche(*F([(u*.7,-9),(u,-13),(u*1.3,-17+abs(i-2)*.8)]),1.9*k,1,r,1.3,0) # rayures
    for q in(-1,1):
        for j in range(3): s.meche(*M(q,[(17.6-.6*j,-2+4*j),(13.4,-.4+3.8*j),(10.4-j,1.6+2.8*j)]),2*k,.8,r,1.4,0)
        E=M(q,[(2.6,1),(4.6,-4.6),(9,-7.8),(14,-7.4),(15,-3.6),(11,.8),(6,1.8)]);s.forme(E,'noir',3,cont=0,amb=.8,force=1)
        s.meche(*M(q,[(13,-5),(16.4,-7),(19.4,-9.6)]),2*k,.9,'noir',1.2,0);s.meche(*M(q,[(4,0),(3.4,3),(4.4,6)]),1.8*k,.9,'noir',1.2,0)
        if h: s.ligne(M(q,[(4,-1.6),(9,.4),(14,-3.6)]),R['or'][4])
        else: m=s.masque(M(q,[(4,0),(5.6,-4.2),(9.2,-6.4),(13,-6),(13.4,-3.4),(10.4,0),(6.4,.8)]));x,y=cx+q*8.8*k,cy-2.9*k;s.pose(m,'verre',4.4+1.6*(yy>y)+BB*.6,0);s.pose(m&(np.abs(xx-x)<1.15*k*(1-((yy-y)/(4.6*k))**2)),'noir',1.,0);s.px([x-2*k],[y-1.8*k],R['lin'][6]);s.px([x-2*k+1],[y-1.8*k],R['lin'][6])
        s.forme(M(q,[(0,5),(4,4),(8.6,6.4),(8.8,10.6),(5,13),(.6,12)]),'lin',4*k,cont=0,amb=2.8+(q<0)*.3,force=3.4);[s.px([cx+q*(3.4+2*i)*k for i in range(3)],[cy+(8+1.8*j)*k]*3,R[r][2]) for j in range(2)]
        for j in range(3): s.ligne(M(q,[(7,8+1.6*j),(17,6+3.4*j),(27,7+5*j)]),R['lin'][6 if q<0 else 5])
    s.forme(F([(-2.4,-9),(2.4,-9),(3.4,2),(-3.4,2)]),r,3.4*k,cont=0,amb=3.2,force=3);s.forme(F([(-3.6,2.4),(0,1.4),(3.6,2.4),(1.4,5.8),(-1.4,5.8)]),'babou',2*k,amb=2.4)
    s.ligne(F([(0,6),(0,9)]),R['noir'][0]);[s.ligne(M(q,[(0,9),(3,11),(7,9.4)]),R['noir'][0]) for q in(-1,1)]
    for q in(-1,1): s.meche(*M(q,[(3.4,10),(3.8,12),(3.4,14.4+G*.3)]),1.9*k,.6,'lin',4.8)
def cha(f,h=0):
    s=Toile(W,H);b=1.1*S(f);cx=94;r='chatr'
    s.meche((130,92),(150,90),(146,68+2*b),9,7,r,2.4);[s.meche((139+i*3,88-i*5),(143+i*2.6,87-i*5),(147+i*2,85-i*5),2.6,1.4,r,1.4,0) for i in range(3)]
    s.forme([(cx-30,104),(cx-32,84+b),(cx-24,66+b),(cx-10,56+b),(cx+12,56+b),(cx+28,68+b),(cx+40,84),(cx+42,104)],r,20,amb=2.1,force=4.5)
    for q in(-1,1): [s.meche((cx+q*(31+2*i),76+7*i+b),(cx+q*(24+i),78+7*i+b),(cx+q*(17+i),76+8*i+b),3,1,r,1.3,0) for i in range(3)]
    s.forme([(cx-12,60+b),(cx+12,60+b),(cx+15,80+b),(cx,94),(cx-15,80+b)],'jaune',10,cont=0,amb=2.7);[s.meche((cx+a,66+b+abs(a)*.3),(cx+a*1.1,74+b),(cx+a,82+b),4,1,'jaune',3.8,0) for a in(-9,-4.6,0,4.6,9)]
    tete_chat(s,cx,40+b,1.22,h,0 if h else .45+.12*S(f,1),r)
    # serpent sous la patte
    r2='apoc';corps(s,[(20,104),(8,86),(24,74),(48,84),(74,96),(104,98),(130,92),(150,98),(176,104)],8,7,r2,'pap',-1,n=230)
    corps(s,[(40,82),(22,70),(16,54+b),(28,44+b)],7,6,r2,'pap',1,n=90);tete_serp(s,31,43+b,.72,1,.7 if not h else .2,h,r2,'pap',a=-14,oe='or',f=f)
    # patte qui tient le couteau
    s.forme(capsule((cx+27,76+b),(cx+45,64+b),9.6,7.4),r,8,amb=2.5,force=4.4);[s.meche((cx+31+6*i,64+b-3.4*i),(cx+34+5.4*i,69+b-3*i),(cx+36+5*i,75+b-3*i),2.6,1.2,r,1.4,0) for i in range(3)]
    couteau(s,cx+47,56+b,46,-66);rond(s,cx+47,60+b,7.6,6.6,r,amb=2.7);[s.forme(capsule((cx+42.4+3.8*i,57+b),(cx+41.6+3.8*i,63+b),2.3,2.1),r,2.6,amb=3) for i in range(4)]
    # patte posee sur le serpent
    s.forme(capsule((cx-25,78+b),(cx-30,91),9.4,8),r,8,amb=2.6,force=4.4);rond(s,cx-32,94,9.6,6,r,amb=2.7)
    for i in range(4): s.forme(capsule((cx-38.4+4.4*i,93),(cx-39+4.4*i,97.4),2.5,2.3),r,2.6,amb=3.1);s.meche((cx-39.4+4.4*i,98),(cx-40+4.4*i,99.6),(cx-40+4.4*i,102),2,.7,'lin',4.6)
    return s
R['apoc']=hx('0a0310 2c0e2c 501c46 7e2e5c b04c70 dc8884 ffd4b8')
# ---- GENGEN-OUR : le premier cri, sur la premiere butte
def oie_f(f):
    s=ciel('aube',5.8,1.2,66);etoiles(s,34,36,'lin',12)
    for i in range(11): # rayons de la premiere aube
        u=math.radians(-172+16.4*i);d=np.abs((xx-104)*math.sin(u)-(yy-74)*math.cos(u));av=((xx-104)*math.cos(u)+(yy-74)*math.sin(u))>0;q=np.hypot(xx-104,yy-74);module(s,av&(d<q*.05),'aube',.9)
    halo(s,104,74,90,52,(255,190,100),.8);rampe_eau(s,72,f,'aube',2.2);z=(yy>73)&(np.abs(xx-104)<16+(yy-72)*1.4)&(np.sin(yy*2.2+np.sin(xx*.3+f*math.pi/4))>.1);s.pose(z,'aube',5.6+BB,0)
    s.forme([(28,106),(46,92),(72,84),(112,81),(146,85),(170,94),(182,106)],'terre',16,amb=2,force=4);g=rr(6)
    for i in range(60): a,c=g.random(2);X=38+136*a;Y=86+14*c+18*(abs(a-.5)*2)**2;s.ligne([(X,Y),(X+4,Y+.6)],R['terre'][1 if c>.5 else 4])
    return s
def penne(s,P,w,r,t,bord='lin'): s.meche(*P,w,w*.55,r,t);a,b,c=P;s.ligne([((a[0]+b[0])/2*.5+c[0]*.5,(a[1]+b[1])/2*.5+c[1]*.5),c],R[r][5])
def oie(f,h=0):
    s=Toile(W,H);b=1.*S(f);r='oie'
    # l'oeuf, sous elle
    m=rond(s,110,83,22,14.5,'jaune',14,amb=3.);s.pose(m&(np.hypot((xx-101)/6,(yy-81)/2.6)<1),'jaune',6,0);g=rr(3);[s.px([92+36*a],[79+13*c],R['jaune'][3]) for a,c in g.random((26,2)) if ((92+36*a-110)/20)**2+((79+13*c-83)/12)**2<1]
    # corps
    s.forme([(66,58+b),(78,46+b),(104,40+b),(132,44+b),(152,54+b),(170,54+b),(182,60+b),(164,70+b),(146,74+b),(118,76+b),(90,75+b),(70,70+b)],r,20,amb=2.1,force=4.4)
    for q in range(3): s.meche((150,58+4*q+b),(166,58+3*q+b),(184,53+5*q+b),7,2,'ivoire' if q==0 else r,2.8-.3*q)
    for j in range(3): # ventre et poitrail
        for i in range(6): x=70+6*i+3*(j%2);y=58+5*j+b+.012*(x-84)**2;s.meche((x-1,y),(x+2,y+3),(x+5,y+6),7,1.6,'ivoire',2.9-.35*j+.1*(i%2))
    for j in range(4): # aile, couvertures puis remiges
        for i in range(7-j//2): x=88+7.6*i+3.5*(j%2);y=50+6*j+.3*i+b;L=9+4*j;s.meche((x,y),(x+L*.6,y+1+j),(x+L,y+4+j*.6),7.6,2,r if j else 'chatr',2.3+.35*j-.05*i);s.ligne([(x+L*.7,y+6+j*.6),(x+L,y+4+j*.6)],R['ivoire'][5])
    for i in range(6): s.meche((112+5*i,63+i*1.+b),(136+4*i,66+i*1.+b),(158+4.6*i,60+2.*i+b),6,1.6,'suieb',2.6-.1*i);s.ligne([(118+5*i,64+1.1*i+b),(150+4.6*i,62.4+1.9*i+b)],R['suieb'][5])
    # cou en S, plume a plume
    Q=[(82,62+b),(64,52+b),(56,36+b),(60,22+b)];N=spl(Q,90)
    d=np.full(SH,9.);ix=np.zeros(SH)
    for i,p in enumerate(N): w=16-7.4*(i/90)**.7;e=np.hypot(xx-p[0],yy-p[1])/w;j=e<d;d[j]=e[j];ix[j]=i
    m=d<1;s.pose(m,r,s.vol(m,10,amb=2.4,force=4.4),1);z=(np.maximum(ix,14)*.55+(xx-np.interp(ix,range(90),N[:,0]))*.5)%5;module(s,m&(z<1)&(ix>13),r,-1);module(s,m&(z>=1)&(z<2)&(ix>13),r,.8);s.pose(m&(ix>56)&(xx>np.interp(ix,range(90),N[:,0])+3),'chatr',s.vol(m,10,amb=2.2)-.6*(z<1),0)
    for j in range(5): # poitrail en ecailles de plumes
        for i in range(7-j//2): X=66+5*i+2.5*(j%2);Y=48+6*j+b;((X-81)/16)**2+((Y+3-61)/17)**2<1 and s.meche((X-2,Y),(X+.6,Y+4),(X+3,Y+7),6.4,2,r,3.1-.28*j-.12*i,0);((X-81)/16)**2+((Y+3-61)/17)**2<1 and s.ligne([(X+.4,Y+7),(X+3,Y+7.6),(X+5,Y+5.6)],R['ivoire'][4 if j<3 else 2])
    # tete
    g=.0 if h else .8+.16*S(f,1);x,y,k=60,18+b,1.16;e=fermes(h);U=tourne(x,y,k,-1,-13*g-4);L=tourne(x,y,k,-1,17*g-2)
    if g: s.forme(U([(8,3),(20,3),(34,4)])+L([(33,3),(20,4),(8,6)]),'gueule',5*k,amb=1.8);s.meche(*L([(9,4),(18,1),(28,3)]),3.6*k,1,'babou',3.2)
    s.forme(L([(6,3),(16,4),(27,4),(35,4),(35,6.6),(26,8.4),(14,10),(5,9)]),'chatr',4*k,amb=2.4);[s.px(*zip(*L([(14+3*i,3.6)])),R['lin'][5]) for i in range(6)]
    s.forme(U([(-13,6),(-14,-4),(-8,-12),(1,-13),(9,-9.6),(12,-3),(11,5),(2,10),(-8,10)]),r,9*k,amb=2.7,force=4.4)
    s.forme(U([(8,-7.6),(14,-6),(22,-2),(31,0),(37.4,1),(38.4,4),(35,5.4),(26,4.4),(16,5),(9,5.6)]),'chatr',5*k,amb=2.8,force=4.4);s.forme(U([(33,.6),(37.6,1),(38.2,4),(35,5)]),'ivoire',2,cont=0,amb=2.4);s.ligne(U([(14,-1.6),(19,0),(22,.6)]),R['chatr'][1]);s.ligne(U([(12,-4.6),(20,-1.4),(30,1)]),R['chatr'][6]);[s.px(*zip(*U([(13+3*i,5)])),R['lin'][5]) for i in range(7)]
    s.forme(U([(8,-9),(11,-7),(11.6,0),(10,6),(7,5),(6.6,-4)]),'ivoire',2,cont=0,amb=3)
    s.forme(U([(-6,-1),(-2,-6),(4,-6),(6,-2),(2,1.6),(-3,2)]),'chatr',3,cont=0,amb=1.8);p=U([(.6,-2.4)])[0]
    if e: s.ligne(U([(-4,-2),(1,-1),(5,-3)]),R['noir'][0])
    else: rond(s,p[0],p[1],3*k,2.9*k,'noir',3,amb=1.6);s.pose((np.hypot(xx-p[0],yy-p[1])<2.7*k)&(np.hypot(xx-p[0],yy-p[1])>1.7*k),'or',4.6,0);s.px([p[0]-1.4,p[0]-.8],[p[1]-1.4]*2,R['lin'][6])
    if g:
        for i in range(3): R0=12+8*i+1.2*(f%4);u=np.arctan2(yy-y-4,-(xx-14));q=np.abs(np.hypot(xx-24,yy-y-4)-R0)<.75;s.pose(q&(np.abs(np.arctan2(yy-y-4,-(xx-24)))<.62),'jaune',5.4-.5*i,0)
    return s
def oie_d(s,f):
    # roseaux et eclats d'eau
    for x,y,h in((8,100,30),(14,102,40),(20,101,26),(186,101,34),(180,102,24)): s.meche((x,y),(x+S(f,x),y-h*.6),(x+3+2*S(f,x),y-h),3,1,'vert',2.2);s.meche((x+2.4+2*S(f,x),y-h+4),(x+3+2*S(f,x),y-h),(x+4+2*S(f,x),y-h-7),3.4,1.6,'terre',2.6)
    rampe_eau(s,97,f,'aube',2.4)
A1={'serpent-of-the-ka':(ka_f,ka,ka_d),'great-cat-of-heliopolis':(cha_f,cha,rien),'gengen-wer':(oie_f,oie,oie_d)}
if __name__=='__main__': sauve(A1,sys.argv[2:])
