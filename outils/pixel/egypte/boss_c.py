"""Chesmou, Apophis, Noun"""
from boss_base import *
from boss_a import bras,torse
from boss_b import couture
px_alias=__import__('boss_base').ALIAS;px_alias.update(nunp='claire',chesmou='claire')
def visage_e(s,cx,cy,k,h,r='nunp',oe='glace',pu='lapis',so='lapis',mach=1.,sev=0,nez=1.,lev=None,lueur=None,larg=1.):
    """visage egyptien calme : yeux en amande au khol, trait de fard, levres pleines. mach : machoire, sev : durete du sourcil"""
    F=lambda P:[(cx+a*k*larg,cy+b*k) for a,b in P];M=lambda q,P:F([(q*a,b) for a,b in P]);h=fermes(h)
    for q in(-1,1): s.forme(M(q,[(13,-3),(16.6,-5),(17.6,-1),(15.6,5),(13,5)]),r,3*k,amb=2.2);s.ligne(M(q,[(14.6,-3),(16,-1),(14.8,2)]),R[r][2]);rond(s,cx+q*16*k*larg,cy+7*k,1.5*k,2*k,'or',amb=2.8)
    s.forme(F([(-12,-15),(-5,-18),(5,-18),(12,-15),(14.6,-6),(14,3),(11.4*mach,11),(6*mach,17),(0,19),(-6*mach,17),(-11.4*mach,11),(-14,3),(-14.6,-6)]),r,13*k,amb=2.3,force=4.)
    for q in(-1,1):
        s.forme(M(q,[(6,3),(12,1),(12.4,5),(8.6,9.4),(5.6,8)]),r,4*k,cont=0,amb=2.9+(q<0)*.4,force=3)
        s.meche(*M(q,[(11.4,-2.6),(15,-2),(19,-3)]),1.9*k,1,'noir',1.3,0)
        if h: s.ligne(M(q,[(2.8,-2.4),(7,-1),(13,-2.4)]),R['noir'][0],3);s.ligne(M(q,[(4,-1.),(7,.2),(11,-1)]),R[r][5])
        else:
            s.forme(M(q,[(2.6,-2.6),(5.6,-5.6+sev),(10,-5.4+.2*sev),(13.4,-2.4),(9.6,-.4),(5.4,-.6)]),'noir',3,cont=0,amb=.8,force=1);m=s.masque(M(q,[(4,-2.7),(6.2,-4.5+sev),(9.6,-4.3+.2*sev),(12,-2.4),(9.4,-1.3),(5.8,-1.5)]));s.pose(m,oe,5.2+BB*.6,0);x,y=cx+q*7.8*k*larg,cy-2.9*k;s.pose(m&(np.hypot(xx-x,yy-y)<1.9*k),pu,2.4+1.4*(yy>y),0);s.pose(m&(np.hypot(xx-x,yy-y)<.85*k),'lin' if lueur else 'noir',6. if lueur else 1.,0)
            s.px([x-1.*k],[y-.9*k],R['lin'][6]);halo(s,x,y,7,5,lueur,.35) if lueur else 0
        s.meche(*M(q,[(2.4,-7.6+sev*1.6),(7.4,-10.4+sev*.4),(14.4,-7.4-sev*.8)]),(2.3+.5*sev)*k,1,so,1.6,0)
        s.ligne(M(q,[(3.6,8.4),(6.2,10.6)]),R[r][2])
        if sev: pli(s,M(q,[(5,5),(8.6,8.4),(8.4,12.6)]),r,.6*k,1);pli(s,M(q,[(1.4,-8),(1.6,-5)]),r,.5*k,1.2)
    s.forme(F([(-1.8,-7),(1.8,-7),(2.4,2),(4.4*nez,5.6),(2.4*nez,7.6),(-2.4*nez,7.6),(-4.4*nez,5.6),(-2.4,2)]),r,3.4*k,cont=0,amb=3.1,force=3.6);s.ligne(F([(2.2,-6),(2.8,2),(4.4*nez,5.4)]),R[r][2]);s.px(*zip(*F([(-2.4*nez,6.6),(1.8*nez,6.6)])),R[r][1])
    s.forme(F([(-5.4,11.4),(-2,10),(0,10.6),(2,10),(5.4,11.4),(2.6,13.8-.5*sev),(-2.6,13.8-.5*sev)]),lev or r,2.4*k,cont=0,amb=3.2 if not lev else 2.6,force=3);s.ligne(F([(-5.8,11.5+.6*sev),(-2,11.6),(0,12),(2,11.6),(5.8,11.5+.6*sev)]),R[r][1])
# ---- CHESMOU : le pressoir a torsion, sous la treille
R['nuitvin']=hx('06040c 10091c 1c0f2c 2c163c 44204c 64305c 8c4a6c')
def she_f(f):
    s=ciel('nuitvin',1.6,1.2,100,(C,44),84,2.3)
    for i in range(9): # mur de jarres
        x=28+17*i;s.forme([(x-4,64),(x+4,64),(x+3.6,68),(x+8,75),(x+7,88),(x,100),(x-7,88),(x-8,75),(x-3.6,68)],'terre',7,amb=1.2);s.forme([(x-4.4,61),(x+4.4,61),(x+4,65),(x-4,65)],'pap',3,amb=1.6);s.ligne([(x-6.6,76),(x,77.4),(x+6.6,76)],R['lapis'][3])
    for x in(9,183): colonne(s,x,2,104,6,'bois',.5,0,('or','vin','or'))
    s.forme([(-4,9),(196,9),(196,14),(-4,14)],'bois',3,lisse=False,amb=2.4)
    g=rr(2)
    for i in range(13): x=2+15.6*i;feuille(s,x+g.normal(0,2),8+5*g.random(),.9+.3*g.random(),g.random()*60-30,-.3+.6*g.random())
    for x,y,k in((27,20,1.15),(48,17,.95),(144,18,1.),(166,21,1.1)): grappe(s,x,y,k,f,'vin',int(x));feuille(s,x+2,y-4,.9,10)
    for x in(9,183): halo(s,x,46,56,44,(255,150,60),.6)
    return s
def grappe(s,x,y,k,f,r='vin',seed=1):
    d=.4;g=rr(seed);s.ligne([(x,y-5*k),(x+d*.4,y)],R['bois'][5])
    for j in range(6):
        n=[4,5,4,3,2,1][j]
        for i in range(n): X=x+d*(j/5)+(i-(n-1)/2)*3.5*k+g.normal(0,.25);Y=y+3.1*j*k;m=np.hypot(xx-X,yy-Y)<2.15*k;s.pose(m,r,s.vol(m,2.*k,amb=2.2+.1*(i<n/2)),1);s.px([X-.8*k],[Y-.9*k],R[r][6])
def feuille(s,x,y,k,a=0,ton=0):
    F=tourne(x,y,k,1,a);m=s.forme(F([(0,-5),(2,-2),(6,-4),(5,0),(8,3),(3,4),(0,8),(-3,4),(-8,3),(-5,0),(-6,-4),(-2,-2)]),'mousse',4*k,lisse=False,amb=2.2+ton);[s.ligne(F([(0,-1),(c,d)]),R['mousse'][5]) for c,d in((0,6),(5,2),(-5,2))]
def she(f,h=0):
    s=Toile(W,H);b=1.1*S(f);r='chesmou'
    t=.12*S(f,1)
    # coiffe
    for q in(-1,1): mi(s,q,C,[(6,10+b),(22,18+b),(31,40+b),(29,56+b),(10,56+b)],'lin',9,amb=1.6+(q<0)*.5)
    torse(s,C,64+b,45,r,.1)
    for q in(-1,1): bras(s,[(C+q*41,70+b),(C+q*60,74+b),(C+q*66,56+b)],r,(10.4,8.4,6.4),(q<0)*.3)
    s.forme([(C-7,48+b),(C+7,48+b),(C+10,62+b),(C-10,62+b)],r,6,amb=1.4)
    collier(s,C,57+b,33,20,('or','vin','or','carn','noir2','or'))
    visage_e(s,C,37+b,1.14,h,r,'or','carn','noir',mach=1.2,sev=1,nez=1.15,lev='sang')
    # nemes de lin raye de lie-de-vin
    for q in(-1,1):
        P=[(12.6,17+b),(18,20+b),(26,34+b),(31,50+b),(27,57+b),(19,56+b),(17,44+b),(15.6,30+b)];m=mi(s,q,C,P,'lin',7,amb=2.4-(q>0)*.5);v=(yy-.35*np.abs(xx-C));s.pose(m&((v%4.6)<1.7),'vin',s.vol(m,7,amb=2.6-(q>0)*.4),0)
        P=[(16.6,55+b),(27.6,55+b),(25,76+b),(15,76+b)];m=mi(s,q,C,P,'lin',5,amb=2.5-(q>0)*.5);s.pose(m&((yy%4)<1.5),'vin',s.vol(m,5,amb=2.6-(q>0)*.4),0)
    P=[(C-17,24+b),(C-15.6,14+b),(C-9,8+b),(C,6+b),(C+9,8+b),(C+15.6,14+b),(C+17,24+b),(C+9,20+b),(C,18.6+b),(C-9,20+b)];m=s.forme(P,'lin',8,amb=2.4);v=np.hypot(xx-C,(yy-30-b)*1.1);s.pose(m&((np.arctan2(yy-34-b,xx-C)*9%1.)<.36),'vin',s.vol(m,8,amb=2.6),0)
    s.forme([(C-17,25+b),(C-9,21+b),(C,19.4+b),(C+9,21+b),(C+17,25+b),(C+16.4,28+b),(C+9,24.4+b),(C,23+b),(C-9,24.4+b),(C-16.4,28+b)],'or',2,amb=2.7);grappe(s,C,21+b,.5,f,'vin',3)
    # le pressoir : sac tordu entre deux batons
    y=80+b*.3;n=160;X=xx-C;l=48;ep=lambda u:3.4+11*np.clip(1-(np.abs(u)/40)**2.2,0,1);e=ep(X);m=(np.abs(X)<l)&(np.abs(yy-y)<e);v=(yy-y)/e
    ph=(X*.36+v*(1.6+np.abs(X)*.03))*1.25;t_=3.7-2.*v-.5*X/l+1.5*np.sin(ph)*(.5+np.abs(X)/60)+BB*.4;s.pose(m,'lin',t_-.3,1);s.pose(m&(np.sin(ph)<-.93),'lin',1.4,0)
    g=rr(4) # jus qui perce la toile
    for i in range(13): a=-34+5.6*i;q=(((xx-C-a)/(3.4+2*g.random()))**2+((yy-y-ep(np.array(a))*.62)/(3+3*g.random()))**2<1)&m;s.pose(q,'sang',3.8-1.2*v+1.2*np.sin(ph)+BB*.6,0)
    for q in(-1,1):
        s.forme(capsule((C+q*47,y),(C+q*52,y),3.8,3.4),'lin',3,amb=2.);[s.ligne([(C+q*(44+2.4*i),y-4),(C+q*(45.4+2.4*i),y+4)],R['brun'][3]) for i in range(4)]
        s.forme([(C+q*62-2.6,42+b),(C+q*62+2.6,42+b),(C+q*55+2.8,102),(C+q*55-2.8,102)],'brun',3,lisse=False,amb=2.6)
        poing(s,C+q*60.6,56+b,1.02,-q,r,.3);s.forme([(C+q*56,64+b),(C+q*73,65+b),(C+q*72,71+b),(C+q*57,70+b)],'or',4,lisse=False,amb=2.4);s.forme([(C+q*56.6,66+b),(C+q*72.6,67+b),(C+q*72.4,69+b),(C+q*57,68+b)],'vin',4,lisse=False,cont=0,amb=2.6)
    return s
R['chesmou']=hx('0c0508 34141a 5c2424 883c30 b26044 da946a ffd2a4')
def she_d(s,f):
    # jus rouge et cuve
    for i,a in enumerate((-27,-17,-8,1,10,19,28)): d=1.4*(i%3);s.meche((C+a,87.4-abs(a)*.1),(C+a+.5,91),(C+a,97),1.4+d*.4,1.2+d*.4,'sang',3.6,1);s.ligne([(C+a-.4,89-abs(a)*.1),(C+a-.2,95)],R['carn'][5]);u=(f/8+i*.37)%1;s.px([C+a+3],[92+8*u],R['carn'][5])
    s.forme([(C-46,94),(C+46,94),(C+43,106),(C-43,106)],'pierre',5,lisse=False,amb=2.8);s.pose(((xx-C)/45)**2+((yy-94.6)/2.6)**2<1,'pierre',5,1);s.pose(((xx-C)/43)**2+((yy-94.8)/1.9)**2<1,'sang',3.8+1.1*np.sin((xx-C)*.2+(yy-94)*2+f*math.pi/4)+BB,0)
    for x in(9,183): s.forme([(x-6,50),(x+6,50),(x+3,56),(x-3,56)],'or',3,amb=2.4);flammes(s,x-4,x+4,50,14,f,3,int(x))
# ---- APOPHIS : le front de silex, la barque dans la nuit
def apo_f(f):
    s=ciel('duat',1.5,3.4,90,None);plafond(s,3,44,15);halo(s,40,52,86,66,(255,190,90),.6)
    crete(s,68,16,'duat',1.6,61,8);rampe_eau(s,69,f,'eau',1.7);q=(yy>70)&(np.abs(xx-36)<9+(yy-70)*.7)&(np.sin(yy*2.3+np.sin(xx*.4+f*math.pi/4))>.1);s.pose(q,'or',3.6+BB-.05*(yy-70),0);return s
def anneaux(s,f,h,b):
    k=dict(n=230);r='apo';v='pap'
    corps(s,[(204,20),(186,6),(160,8+b),(150,26+b),(166,44),(190,52),(204,60)],11,12,r,v,1,ton=-.6,**k)
    corps(s,[(204,84),(178,66),(150,62+b),(120,72),(96,90),(70,96),(40,90-b),(20,96),(-8,90)],15,6,r,v,1,ton=-.2,**k)
R['apo']=hx('080306 220a18 42101e 6e1c24 a03a2c d0703c f6b868')
def apo(f,h=0):
    s=Toile(W,H);b=1.2*S(f);r='apo';anneaux(s,f,h,b)
    g=.14 if h else .92+.1*S(f,1)
    P=[(202,108),(188,86),(177,64+b),(160,46+b),(140,40+b)];corps(s,P,17,17,r,'pap',1,ecail=False,n=140,ton=.1);Q=spl(P,60);d=np.min([np.hypot(xx-a,yy-c) for a,c in Q],0);u=(xx-150)*.6+(yy-60)*.8;ecailles(s,d<16.6,r,u,(xx-150)*.8-(yy-60)*.6,4.4,1.1)
    # bandes sombres sur le cou
    x,y,k=134,40+b,1.75;U=tourne(x,y,k,-1,-(2+25*g));L=tourne(x,y,k,-1,2+21*g)
    e=fermes(h)
    # gueule : membranes et gosier
    s.forme(U([(-10,2),(4,3),(14,2.6),(24,2)])+U([(23,4),(14,7+3*g),(9,9+5*g)])+L([(9,-4-3*g),(14,-3),(24,0),(14,3),(-8,5)]),'sang',8*k,amb=1.6,force=3)
    s.forme(U([(-4,3),(5,4+2*g),(8,7+6*g)])+L([(8,-5-4*g),(4,-2),(-4,0)]),'noir',5*k,cont=0,amb=.9,force=1.6)
    for i in range(4): pli(s,U([(9+3.6*i,3.2),(10+3.6*i,5.4),(9+3.6*i,8-.8*i)]),'sang',.6*k,-1.3)
    s.forme(L([(-14,-1),(-4,1),(6,1.4),(16,1.2),(25,.2),(28,2),(26.6,5.4),(18,7.6),(6,9.6),(-6,10.6),(-15,8)]),r,6*k,amb=2.1,force=4.2);s.forme(L([(-13,5),(4,5.6),(16,4.8),(27,3),(26,5.4),(18,7.4),(6,9.4),(-6,10.4),(-14,8)]),'pap',4*k,cont=0,amb=2.2);[pli(s,L([(-8+5*i,5.6),(-7+5*i,8),(-8+5*i,10)]),'pap',.6*k,1.5) for i in range(6)]
    s.meche(*L([(0,1.6),(8,.6),(17,1.8)]),4*k,2,'babou',2.8)
    P=[] if h else L([(16,1),(24,-3+S(f)),(32,-1+1.4*S(f,1)),(37,-5+1.4*S(f,1)),(32,-1+1.4*S(f,1)),(37,3+1.4*S(f,1))]);P and (s.ligne(P[:4],R['carn'][4],3),s.ligne([P[2],P[5]],R['carn'][4],3))
    [s.meche(*L([(u,1.6),(u+.4,-1),(u-.8,1.6-w)]),2.2*k,.6,'lin',4.5) for u,w in((24,5.4),(20,3.4),(16,3),(12,2.8))]
    # crane
    m=s.forme(U([(-16,8),(-18,-1),(-14,-10),(-5,-14),(5,-13),(13,-9.6),(21,-7.6),(27,-4),(28.6,0),(26,2.6),(18,2.6),(9,3.2),(0,4.6),(-8,8.6)]),r,9*k,amb=2.2,force=4.5);a_=math.radians(-(2+25*g));c_,q_=math.cos(a_),math.sin(a_);X,Y=(xx-x)*-1/k,(yy-y)/k;xl,yl=X*c_+Y*q_,-X*q_+Y*c_;ecailles(s,m,r,xl+40,yl+40,2.5,1)
    [s.meche(*U([(u,1.4),(u+.6,3.6),(u-1.4,1.4+w)]),(3.6 if w>8 else 2.2)*k,.6,'lin',4.8) for u,w in((25,4),(20.6,11.5),(16.4,3.6),(12.6,3.2),(9,3))]
    s.ligne(U([(27,1.6),(18,1.8),(9,2.4),(0,3.6)]),R[r][5])
    # plaques de silex : le texte dit que l'avant du serpent est de silex
    for i,P in enumerate(([(-15,-9),(-9,-19),(-3,-12.6),(-8,-8)],[(-7,-12.6),(0,-21),(5,-12),(-1,-9)],[(2,-13),(9,-18.6),(13,-8.6),(6,-7.6)],[(11,-10),(18,-13.6),(21,-6.4),(14,-5)],[(19,-7.8),(26,-9),(28.6,-2),(22,-2.4)],[(-18,-3),(-21,-12),(-11,-8.6),(-11,-2)])):
        s.forme(U(P),'silex',3.4*k,lisse=False,amb=2.5+.15*(i%2),force=4.4);a,c=U([P[1],P[3]]);s.ligne([a,c],R['silex'][6 if i%2 else 5]);s.ligne([(c[0]+1.4,c[1]),((a[0]+c[0])/2+2,(a[1]+c[1])/2)],R['silex'][2])
    s.px(*zip(*U([(26.6,-.6),(26,-.2)])),R['noir'][0])
    s.forme(U([(-3.4,-2),(1,-7),(7.6,-6),(11.4,-2.6),(6,-.4),(1,.6)]),'noir',3,cont=0,amb=.8,force=1);p=U([(4,-3.2)])[0]
    if e: s.ligne(U([(-2,-2),(4,-1.6),(10,-3)]),R['or'][4])
    else: q=((xx-p[0])/(3.7*k))**2+((yy-p[1])/(2.5*k))**2<1;s.pose(q,'braise',4.4+1.5*(np.hypot(xx-p[0],yy-p[1])<2.6*k)+BB*.4,0);s.pose(q&(np.abs(xx-p[0]-(yy-p[1])*.3)<.6*k),'noir',1.,0)
    s.meche(*U([(-5,-4),(2,-9.4),(12.6,-3.4)]),3.6*k,1.4,r,3.9)
    return s
def ra(s,x,y,k):
    """Re dans la cabine : tete de belier du soleil de nuit"""
    F=lambda P:[(x+a*k,y+b*k) for a,b in P];s.forme(F([(-3,0),(-3.4,-5),(0,-6.6),(3.4,-5),(3,0)]),'lin',2*k,amb=2.6)
def apo_d(s,f):
    b=1.4*S(f,2);x,y=36,64+b;halo(s,x,y-16,40,34,(255,210,110),.7);barque(s,x,y,1.04,f);soleil(s,x,y-6.4,4.8,'carn','or');s.px([x-2],[y-8.4],R['lin'][6])
    for q in(-1,1): s.forme([(x+q*4.6,y+1),(x+q*5.4,y-1),(x+q*3,y-2.6),(x,y-1.4)],'or',1.4,cont=0,amb=3)
    # Seth a la proue, lance levee
    X,Y=x+15,y;s.forme([(X-2.6,Y+1),(X-2,Y-7),(X+2.4,Y-7),(X+2,Y+1)],'lin',2,lisse=False,amb=2.6);s.forme([(X-2.8,Y-6),(X-3.4,Y-12.6),(X+3.4,Y-12.6),(X+2.6,Y-6)],'peauset',2.4,amb=2.3);s.forme([(X-2,Y-13),(X-2,Y-17),(X+1.4,Y-17.6),(X+5.6,Y-14.4),(X+5,Y-13.2),(X+1.4,Y-14)],'noir2',2,amb=2.8);[s.forme([(X-1.8+a,Y-16.6),(X-2.6+a,Y-22),(X-.6+a,Y-22),(X-.2+a,Y-16.6)],'noir2',1.4,lisse=False,amb=2.8) for a in(1.8,0)];s.px([X+1.2],[Y-15.8],R['carn'][5])
    s.meche((X+2.4,Y-11.6),(X+5.4,Y-11),(X+7.6,Y-14),2.4,1.7,'peauset',3,1,False);s.meche((X-2.4,Y-11.6),(X-5,Y-9),(X-2,Y-6),2.4,1.7,'peauset',2.6,1,False);s.ligne([(X-7,Y-3),(X+17,Y-21.4)],R['or'][5]);s.forme([(X+15,Y-21.6),(X+21.6,Y-25),(X+17.6,Y-18.6)],'silex',2,lisse=False,amb=4)
    t=2.6+1.4*(np.sin(yy*1.3+np.sin(xx*.17+f*math.pi/4)*2)>.55)+BB*.6;m=(yy>71.6+.7*np.sin(xx*.3+f*math.pi/4))&(yy<76)&(np.abs(xx-36)<27-(yy-72)*2);s.pose(m,'eau',t,0);s.pose(m&(yy<73+.7*np.sin(xx*.3+f*math.pi/4)),'eau',5.6,0);q=(yy>94+.8*np.sin(xx*.16+f*math.pi/4));s.pose(q,'eau',t-.2+1.6*(yy<95.4),1)
# ---- NOUN : les eaux d'avant le monde levent la barque
def nun_f(f):
    s=ciel('duat',2.6,1.,100);halo(s,C,18,104,64,(255,200,110),.5)
    for j in range(11): # lignes d'eau en zigzag, comme dans les tombes
        y=6+9.4*j;p=5.2;z=np.abs(((xx+j*2.6)/p)%2-1)*4.2;m=np.abs(yy-y-z)<.62;s.pose(m,'eau',2.2+.10*j+.9*(np.abs(xx-C)<60)+BB*.7,0)
    return s
def eau_corps(s,m,f,ray=13,ton=0,pas=4.6):
    """chair d'eau : volume, puis ondes blanches qui suivent le relief"""
    v=s.vol(m,ray,amb=2.+ton,force=4.3);s.pose(m,'eau',v,1);z=(yy+1.5*np.sin(xx*.42+f*math.pi/4)+.02*(xx-C)**2*.12)%pas;module(s,m&(z<.85),'eau',1.15);module(s,m&(z>=.85)&(z<1.6),'eau',-.55)
def nun(f,h=0):
    s=Toile(W,H);b=1.1*S(f);w=lambda P,l=True:s.masque(P,l)
    _w=w
    b=1.1*S(f);x,y=C,23.4+b
    barque(s,x,y,1.36,f,pers=0,rame=0)
    # scarabee poussant le disque
    soleil(s,x,y-13,7.4,'carn','or');Y=y-1
    for q in(-1,1): s.meche((x+q*3.4,Y+1),(x+q*8,Y-3),(x+q*5.4,Y-8.6),2.2,1.2,'noir2',2.4);s.meche((x+q*4,Y+3),(x+q*9,Y+3),(x+q*10,Y+6),2,1.2,'noir2',2.4)
    s.forme([(x-4.6,Y+6),(x-5.4,Y+1),(x-3.6,Y-3),(x+3.6,Y-3),(x+5.4,Y+1),(x+4.6,Y+6),(x,Y+8)],'lapis',4.6,amb=2.6);s.forme([(x-3.6,Y-2.6),(x-2.4,Y-5.6),(x+2.4,Y-5.6),(x+3.6,Y-2.6)],'lapis',2.6,amb=3);s.ligne([(x,Y-2),(x,Y+7)],R['lapis'][1]);s.ligne([(x-5,Y),(x+5,Y)],R['or'][5])
    for q,n_ in((-1,'isis'),(1,'nephthys')): # deux deesses a genoux
        X=x+q*17;s.forme([(X-3.4,Y+5),(X-3,Y),(X-1.6,Y-4),(X+1.6,Y-4),(X+3,Y),(X+3.4,Y+5)],'carn' if q<0 else 'turq',2.6,amb=2.5);s.meche((X-q*1,Y-2),(X-q*5,Y-3),(X-q*7,Y-7),2,1.3,'cuivre',3);rond(s,X,Y-6.4,2.2,2.5,'cuivre',2,amb=2.8);s.forme([(X-2.4,Y-9.4),(X+2.4,Y-9.4),(X+2.8+(q>0)*.4,Y-4),(X+(1.2 if q>0 else -1.2),Y-3.4),(X+(.6 if q>0 else -.6),Y-7.4),(X-2.8*q*-1 if 0 else X-2.*q,Y-7.6)],'noir',2,lisse=False,cont=0,amb=2.2)
    w=_w
    # longue chevelure d'eau
    for q in(-1,1):
        for i in range(8): s.meche((C+q*(6+2.2*i),42+1.6*i+b),(C+q*(17+2.4*i),58+3*i+b),(C+q*(16+3.8*i+1.6*S(f,i)),88+2.4*i),8,3,'eau',2.1+(q<0)*.4-.08*i)
    eau_corps(s,w([(C-52,106),(C-54,96+b),(C-52,86+b),(C-40,80+b),(C-12,77+b),(C+12,77+b),(C+40,80+b),(C+52,86+b),(C+54,96+b),(C+52,106)]),f,16)
    for q in(-1,1): # bras leves, paumes sous la coque
        eau_corps(s,w(capsule((C+q*49,90+b),(C+q*63,72+b),10.4,8.6)),f,9,.1+(q<0)*.3);eau_corps(s,w(capsule((C+q*63,73+b),(C+q*41,41+b),8.6,5.8)),f,7,.3+(q<0)*.3)
        X,Y=C+q*35.6,31+b
        eau_corps(s,w([(X-6.4+q*2,Y-1),(X+6.4+q*1,Y-1),(X+6.4+q*3,Y+8),(X-5.4+q*3,Y+9)]),f,6,.5)
        for i in range(4): e=(i-1.5)*q;s.meche((X+e*3.6+q*1,Y+1),(X+e*4+q*.4,Y-3.6),(X+e*4.6-q*1.4,Y-8.4+abs(i-1.5)),4.2,2.8,'eau',3.5,1,False)
        s.meche((X-q*4,Y+5),(X-q*9,Y+2),(X-q*11,Y-3.4),4.4,2.6,'eau',3.5,1,False)
        F=lambda P:[(C+q*(44.6+a*.86-c*.5),46.6+b+a*.5+c*.86) for a,c in P];s.forme(F([(-7,-3),(7,-3),(7.6,3),(-7.6,3)]),'or',4,lisse=False,amb=2.4);s.forme(F([(-7,-1.2),(7,-1.2),(7.4,1),(-7.4,1)]),'turq',4,lisse=False,cont=0,amb=2.8)
    collier(s,C,78+b,38,20,('or','lapis','turq','lin','turq','lapis'),-.1)
    k=.98;s.forme([(C-18,52+b),(C-16,42+b),(C-8,37+b),(C,36+b),(C+8,37+b),(C+16,42+b),(C+18,52+b),(C+20,73+b),(C+10,77+b),(C-10,77+b),(C-20,73+b)],'eau',8,amb=1.7)
    cx,cy=C,57+b;visage_e(s,cx,cy,k,h,lueur=(120,230,255));F=lambda P:[(cx+a*k,cy+b_*k) for a,b_ in P]
    # barbe divine tressee, bandeau
    m=s.forme(F([(-3,17.6),(3,17.6),(3.6,30),(5,37),(1.6,38.6),(-2.6,36),(-3.6,30)]),'lapis',3.4*k,amb=2.4);s.pose(m&(((yy*1.1+np.abs(xx-cx)*.9)%3.2)<1.1),'turq',3.6-1.*(xx>cx),0);s.forme(F([(-3.4,17),(3.4,17),(3.4,19.4),(-3.4,19.4)]),'or',2,lisse=False,amb=2.8)
    s.forme(F([(-14.6,-10),(-8,-14.6),(0,-15.8),(8,-14.6),(14.6,-10),(14.4,-6.6),(8,-11),(0,-12.2),(-8,-11),(-14.4,-6.6)]),'or',2.4*k,amb=2.6);[rond(s,*F([(q*a,-12.8+abs(a)*.2)])[0],1.1*k,1.1*k,'turq',amb=3) for a in(0,5,10) for q in((-1,1) if a else (1,))]
    return s
R['nunp']=hx('030714 0c2350 163f7a 2265a4 3a90c4 74c4dc d4f8f4')
def nun_d(s,f):
    e=rampe_eau(s,97,f,'eau',2.6)
C_={'shezmu':(she_f,she,she_d),'apophis':(apo_f,apo,apo_d),'nun':(nun_f,nun,nun_d)}
if __name__=='__main__': monter({k:C_[k] for k in sys.argv[2:]} if len(sys.argv)>2 else C_,sys.argv[1],5,cols=1)
