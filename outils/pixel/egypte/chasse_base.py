"""outils des monstres caches egyptiens (la chasse) : serpents de profil et de face, decors, export. S'appuie sur boss_base sans rien y changer"""
from boss_base import *
import boss_base
from boss_a import bras,torse,croco
from boss_c import visage_e
R['aube']=hx('0c0a24 241a48 4c2e6c 8a4a7c cc7480 f4ac84 ffe4b0')
R['jaune']=hx('140a04 5a3410 9a641c d09a34 ecc860 fbe79c fffbe0')
R['schiste']=hx('060c0c 14221f 23362f 385046 56705f 82998a bccabc')
R['stuc']=hx('2a1c14 7c5c3c b08c5c d4b482 e8d2a4 f4e6c4 fffaea')
R['minium']=hx('1a0806 4c1810 80291a ac3e24 cc6238 e8946a ffd0a8')
R['oie']=hx('0c0a10 2c2430 4c4046 74645e a08c7a ccbca4 f4ecdc')
R['scara']=hx('040a10 0c2030 124444 1c7058 4aa454 a4d868 f0ffc0')
R['chatr']=hx('120604 4a1e0c 86380f c0601c e8923c fcc478 fff0cc')
R['ivoire']=hx('100c14 4a4250 7c7276 b0a69c d8ceb8 f2ead2 ffffff')
R['suieb']=hx('04050a 0c0e1a 161a2c 262c44 3c4662 5e6c8c 94a4c0')
R['gueule']=hx('0c0306 3a0a14 701824 a83038 d85c58 f49c8c ffdcd0')
R['olive']=hx('0a0c04 2a2c0c 4e5016 78782a a8a444 d4cc78 f8f4c0')
R['bleus']=hx('040818 0c2048 123c7c 1c64ac 3c98d0 88d0ec e4fcff')
R['aileb']=hx('0e0406 34101a 5a1c26 883438 b85a4c e09474 ffd0a8')
R['chienr']=hx('0a0608 2c1a16 543022 844e30 b47a48 dcae78 f8e0b8')
R['peauc']=hx('0e080a 40242a 70443e a06e58 cc9c78 ecc8a0 fff0d4')
R['vert']=hx('020c0c 06241e 0c4030 166048 2c8c64 70c494 d4f8d0')
px.matiere=(lambda f:(lambda r,b,s:f({'aube':'violet','stuc':'terre','minium':'terre','oie':'cuir','ivoire':'cuir','chatr':'lionne','jaune':'terre','schiste':'pierre','suieb':'pierre','olive':'x','bleus':'x','aileb':'cuir','chienr':'lionne','peauc':'peau','vert':'bleu','gueule':'x','scara':'x'}.get(r,r),b,s)))(px.matiere)
def tete_serp(s,x,y,k,sx,g,h,r,v='pap',a=0,sourcil=None,oe='or',f=1,langue=1,crocs=1.,joue=None,ton=0):
    """tete de serpent de profil, museau vers +x*sx ; g : ouverture"""
    e=fermes(h);U=tourne(x,y,k,sx,a-24*g);L=tourne(x,y,k,sx,a+21*g)
    if g>.05:
        s.forme(U([(-10,2),(4,3),(14,2.6),(24,2)])+U([(23,4),(14,7+3*g),(9,9+5*g)])+L([(9,-4-3*g),(14,-3),(24,0),(14,3),(-8,5)]),'gueule',8*k,amb=1.7,force=3)
        s.forme(U([(-4,3),(5,4+2*g),(8,7+6*g)])+L([(8,-5-4*g),(4,-2),(-4,0)]),'noir',5*k,cont=0,amb=.9,force=1.6)
    s.forme(L([(-14,-1),(-4,1),(6,1.4),(16,1.2),(25,.2),(28,2),(26.6,5.4),(18,7.6),(6,9.6),(-6,10.6),(-15,8)]),r,6*k,amb=2.1+ton,force=4.2);s.forme(L([(-13,5),(4,5.6),(16,4.8),(27,3),(26,5.4),(18,7.4),(6,9.4),(-6,10.4),(-14,8)]),v,4*k,cont=0,amb=2.3+ton);[pli(s,L([(-8+5*i,5.6),(-7+5*i,8),(-8+5*i,10)]),v,.6*k,1.4) for i in range(6)]
    if g>.2:
        s.meche(*L([(0,1.6),(8,.6),(17,1.8)]),4*k,2,'babou',2.8)
        if langue: P=L([(16,1),(24,-3+S(f)),(32,-1+1.4*S(f,1)),(37,-5+1.4*S(f,1)),(37,3+1.4*S(f,1))]);s.ligne(P[:4],R['carn'][4]);s.ligne([P[2],P[4]],R['carn'][4])
        [s.meche(*L([(u,1.6),(u+.4,-1),(u-.8,1.6-w)]),2.2*k,.6,'lin',4.5) for u,w in((24,4.4*crocs),(20,3),(16,2.6),(12,2.4))]
    m=s.forme(U([(-16,8),(-18,-1),(-14,-10),(-5,-14),(5,-13),(13,-9.6),(21,-7.6),(27,-4),(28.6,0),(26,2.6),(18,2.6),(9,3.2),(0,4.6),(-8,8.6)]),r,9*k,amb=2.2+ton,force=4.5);b=math.radians(a-24*g);c_,q_=math.cos(b),math.sin(b);X,Y=(xx-x)*sx/k,(yy-y)/k;xl,yl=X*c_+Y*q_,-X*q_+Y*c_;ecailles(s,m,r,xl+40,yl+40,2.5,1)
    if g>.05: [s.meche(*U([(u,1.4),(u+.6,3.6),(u-1.4,1.4+w)]),(3.4 if w>6 else 2.2)*k,.6,'lin',4.8) for u,w in((25,3.4),(20.6,9*crocs),(16.4,3),(12.6,2.8))]
    s.ligne(U([(27,1.6),(18,1.8),(9,2.4),(0,3.6)]),R[r][5]);s.ligne(U([(27,2.4),(18,2.6),(9,3.2),(0,4.4)]),R[r][1])
    [s.ligne(U([(14+3.6*i,-7.4+.8*i),(15.4+3.4*i,-3.6+.4*i)]),R[r][2]) for i in range(3)]
    s.px(*zip(*U([(26.4,-1.4),(25.8,-1)])),R['noir'][0])
    s.forme(U([(-3.4,-2),(1,-7),(7.6,-6.4),(11.4,-2.6),(6,.4),(1,.8)]),'noir',3,cont=0,amb=.8,force=1);p=U([(4,-2.9)])[0]
    if e: s.ligne(U([(-2,-2),(4,-1.2),(10,-3)]),R['or'][4])
    else: q=((xx-p[0])/(3.7*k))**2+((yy-p[1])/(2.6*k))**2<1;s.pose(q,oe,4.4+1.5*(np.hypot(xx-p[0],yy-p[1])<2.4*k)+BB*.4,0);s.pose(q&(np.abs(xx-p[0])<.7*k),'noir',1.,0);s.px([p[0]-1.2*k],[p[1]-1.2*k],R['lin'][6])
    s.meche(*U([(-7,-4),(1,-11),(12.6,-4.4)]),(4.6 if sourcil else 3.4)*k,1.4,sourcil or r,3.7)
    return U,L
def face_serp(s,cx,cy,k,h,g,r,v='pap',oe='or',f=1,ton=0,langue=1):
    """serpent sans capuchon, de face : tete en losange, yeux de cote"""
    F=lambda P:[(cx+a*k,cy+b*k) for a,b in P];M=lambda q,P:F([(q*a,b) for a,b in P]);G=9*g;h=fermes(h)
    if g>.05:
        s.forme(F([(-9,3),(9,3),(8.4,10+G),(4.6,15+G),(0,16+G),(-4.6,15+G),(-8.4,10+G)]),v,5*k,amb=2.2+ton);s.forme(F([(-7.6,3),(7.6,3),(6.6,10+G),(3,12.8+G),(-3,12.8+G),(-6.6,10+G)]),'gueule',4*k,amb=1.6);s.forme(F([(-5,4),(5,4),(4,8+G*.4),(-4,8+G*.4)]),'noir',4*k,cont=0,amb=1.,force=1);s.forme(F([(-2.6,7+G*.4),(2.6,7+G*.4),(2,11+G),(-2,11+G)]),'babou',2*k,cont=0,amb=2.6)
        for q in(-1,1): s.meche(*M(q,[(5.4,12+G),(5.7,8.6+G),(5,6+G)]),2*k,.7,'lin',4.3)
    m=s.forme(F([(-5,-19),(0,-20),(5,-19),(11,-13),(15.4,-5),(14,2),(9,6),(4,9),(-4,9),(-9,6),(-14,2),(-15.4,-5),(-11,-13)]),r,10*k,amb=2.3+ton,force=4.6);ecailles(s,m&(yy<cy-4*k),r,xx-cx+80,yy+80,2.7*k,.9)
    s.forme(F([(-3,-9),(3,-9),(5.4,4),(3.4,8),(-3.4,8),(-5.4,4)]),r,4*k,cont=0,amb=3.+ton,force=3.4)
    for q in(-1,1):
        s.forme(M(q,[(5,-3.6),(8,-8),(13.6,-7.4),(14.4,-2.4),(9.6,.6),(6,-.6)]),'noir',3,amb=.8,force=1);x,y=cx+q*10*k,cy-3.8*k
        if h: s.ligne(M(q,[(6,-3),(10,-2),(14,-4)]),R['or'][4])
        else: mm=((xx-x)/(3.3*k))**2+((yy-y)/(2.7*k))**2<1;s.pose(mm,oe,4.5+1.4*(yy>y),0);s.pose(mm&(np.abs(xx-x)<.75*k),'noir',1.,0);s.px([x-1.6*k],[y-1.4*k],R['lin'][6])
        s.meche(*M(q,[(3.6,-4),(8,-10.4),(15.6,-7.6)]),3.4*k,1.2,r,3.9+ton+(q<0)*.3);s.pose(((xx-cx-q*3.*k)/(1.1*k))**2+((yy-cy-3.6*k)/(.9*k))**2<1,'noir',1.,0);[s.ligne(M(q,[(7+2.2*i,1.4),(7.4+2*i,5.4-1*i)]),R[r][1]) for i in range(3)]
        if g>.05: s.meche(*M(q,[(4.8,6.6),(5.6,11),(4.6,17)]),2.7*k,.7,'lin',4.9)
    s.ligne(F([(-13,3),(-6,7.6),(0,6.4),(6,7.6),(13,3)]),R[r][0])
    if g>.05 and langue: w=2*S(f,1);s.ligne(F([(0,11+G*.7),(w*.5,19+G),(w,23+G)]),R['carn'][4]);[s.ligne(F([(w,23+G),(w+q*3,28+G)]),R['carn'][4]) for q in(-1,1)]
def couteau(s,x,y,l,a,r='silex',m='bois'):
    """grand couteau de silex egyptien, manche en (x,y), lame vers a (degres)"""
    F=tourne(x,y,1,1,a);s.forme(F([(-7,-1.7),(3,-1.7),(3,1.7),(-7,1.7)]),m,2,lisse=False,amb=2.8);s.forme(F([(2,-2.4),(l*.4,-4.2),(l*.8,-5),(l,-5.4),(l*.94,-1),(l*.7,2.4),(l*.35,3),(2,2.2)]),r,3.4,amb=3.,force=4.4);s.ligne(F([(4,1.8),(l*.4,2.2),(l*.72,1.4),(l*.95,-3)]),R[r][6])
def palmier(s,x,y,h,k,f=0,ton=0,seed=1):
    d=1.6*S(f,x);T=(x+5*k+d,y-h);s.meche((x,y),(x-3*k,y-h*.5),T,5*k,3*k,'terre',2+ton,1,False);[s.ligne([(x-2.6*k+(5*k+d)*u*u-3*k*math.sin(math.pi*u)*.5,y-h*u),(x+2.6*k+(5*k+d)*u*u-3*k*math.sin(math.pi*u)*.5,y-h*u-1)],R['terre'][1]) for u in np.linspace(.08,.92,int(h/5))]
    for a in(-190,10,-165,-15,-140,-40,-120,-60): u=math.radians(a);l=24*k;e=(T[0]+math.cos(u)*l,T[1]+math.sin(u)*l*.62+7*k);m=(T[0]+math.cos(u)*l*.6,T[1]+math.sin(u)*l*.62-4*k);s.meche(T,m,e,4.6*k,.8,'mousse',2.5+ton-.4*math.cos(u));[s.ligne([(T[0]+(m[0]-T[0])*w*1.5,T[1]+(m[1]-T[1])*w*1.5+1),(T[0]+(m[0]-T[0])*w*1.5+math.cos(u)*3,T[1]+(m[1]-T[1])*w*1.5+4*k)],R['mousse'][2]) for w in(.4,.6)]
    for q in(-1,0,1): rond(s,T[0]+q*2.6*k,T[1]+2.6*k,1.8*k,2.2*k,'carn',amb=2.6)
def sauve(A,noms): monter({k:A[k] for k in noms} if noms else A,sys.argv[1],5,cols=1,h=1)
