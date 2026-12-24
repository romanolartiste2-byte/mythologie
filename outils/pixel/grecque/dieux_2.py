"""deuxieme serie des portraits grecs (27). python3 dieux_2.py [id ...] : memes dossiers que dieux.py.
Pieces ajoutees ici : peaux et teintes, corps (serpent a ecailles), drakon (tete barbue et crete, comme sur les vases),
aile (plumes en trois rangs), sanglier, poser (figure tournee vers la droite), noeuds et tresses."""
from tetes import *
from dieux import lion,fleur,etoile
for k,c in {'aigue':'103440 1c5460 2e7880 4c9c9c 78beb4 a8dccc d4f0e0 f8fff4','ebene':'1c0c10 341614 50241a 703826 925236 b4724c d49a70 f4c8a0','olivine':'3c2014 623418 885022 ac7034 cc9450 e4b678 f6d8a4 fff2d0','basalte':'2a1210 4a201a 6c3222 8c4a30 a86844 c48a62 dcb08c f4d8bc','marbre2':'7a6a60 a09084 c0b0a0 d8cab8 eae0d0 f6f0e4 fffaf2 ffffff'}.items():
    R[k]=hx(Q+' '+c);PEAUX.append(k);a=np.array(R[k],float);FIN[k]=[tuple(int(x) for x in q) for q in [a[0]]+[a[1+i//2] if i%2==0 else (a[1+i//2]+a[2+i//2])/2 for i in range(15)]]
R.update({k:hx(Q+' '+c) for k,c in {'miel':'4a240c 744014 a0621e c88a34 e8b458 fce09c','soie':'340c0c 5c1610 842618 aa4028 d06c48 f0a884','algue':'0c2c30 144844 206a5c 3a927a 6cbc9c b4e4c4','toison':'7a3c08 a85c10 d48c1c f4bc38 ffe070 fffac8','cuivre':'34140c 5a2210 88381a b0562a d48048 f4b880','venin':'2c2c0c 484c14 6c7420 98a034 c4c85c ecec9c','vagues':'0c2c44 12486a 1c6c90 3c98b4 80c8d0 dcf4ec'}.items()})
# ---- pieces
def corps(v,pts,w0,w1,r='ecaille',rv='ivoir2',cote=1,t=4.4,ventre=.0):
    """corps de serpent : ecailles en quinconce, ventre annele du cote choisi (0 : pas de ventre)"""
    m=v.r(pts,w0,w1,r,3.1,ventre=ventre,bout=.02);P=v.courbe(pts,150);D=np.gradient(P,axis=0);N=np.stack([-D[:,1],D[:,0]],1)/(np.hypot(D[:,0],D[:,1])+1e-6)[:,None];S=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];T_=np.linspace(0,1,len(P));w=(w0+(w1-w0)*T_)*v.k()
    yy,xx=np.nonzero(m);X=np.stack([xx+.5,yy+.5],1);j=((X[:,None]-P[None])**2).sum(2).argmin(1);u=((X-P[j])*N[j]).sum(1);s=S[j]+((X-P[j])*D[j]).sum(1)/(np.hypot(D[j,0],D[j,1])+1e-6);t=max(3.,t*v.k())
    c=np.floor(u/t);q=s/t+.5*(c%2);fx=u/t-c-.5;fy=q-np.floor(q)-.5;d=np.hypot(fx,fy);g=np.where(d>.5,-1.2,np.where((d<.3)&(fy<0),.7,0));o=np.zeros(m.shape);b=np.zeros(m.shape,bool)
    if cote: z=u*cote>w[j]*.16;b[yy[z],xx[z]]=True;v.pose(b,rv,0,0);h=np.zeros(m.shape);h[yy,xx]=4.8-3.6*np.clip((u*cote/w[j]-.16)/.34,0,1)-1.5*((s/(t*.95))%1<.24);v.pose(b,rv,h,0);v.ton(nd.binary_dilation(b)&m&~b,r,-2)
    o[yy,xx]=g;v.ton(m&~b,r,o);return m
def oeilb(v,x,y,a,b,iris,r,fente=0,front=1):
    """oeil d'animal"""
    z=v.ell(x,y,a,b);v.c[nd.binary_dilation(z)]=C1('140a0c');c=[C1(q) for q in IRIS[iris]]
    if v.ferme: v.c[z]=R[r][3];v.l([(x-a,y),(x,y+b*.5),(x+a,y)],'140a0c',1.3);return
    v.c[z]=c[1];X,Y=v.loc();v.c[z&(Y>y+b*.2)]=c[2];v.c[z&(Y<y-b*.5)]=c[0];v.c[v.ell(x,y,a*(.24 if fente else .48),b*(.9 if fente else .56))]=C1('140a0c');v.c[v.ell(x-a*.4,y-b*.4,max(.8,a*.2),max(.8,a*.2))]=(255,255,255)
def drakon(v,r='ecaille',rb='carmin',ouvert=1.,fin=1,iris='or',rv='ivoir2',barbe_=1):
    """tete de drakon grec tournee a gauche, origine : base du crane ; crete et barbiche des vases"""
    o=6*ouvert
    if barbe_:
        for i in range(3): v.r([(-10-6*i,12+o),(-14-6*i,24+o),(-9-6*i,33+o-3*i)],7,1.4,rb,3.4-.3*i,3)
        for i in range(4): v.r([(-14+7*i,-14+2.4*i),(-9+8*i,-27+4*i),(1+8*i,-31+6*i)],9,1.6,rb,3.7-.3*i,3,1)
    v.f([(-46,2),(-10,2),(4,8),(-6,14+o),(-40,12+o)],'grenat',6,amb=1.2);v.f([(6,2),(-8,8+o*.6),(-24,9+o),(-40,9+o),(-46,11+o),(-43,17+o),(-26,19+o),(-8,19+o*.7),(6,14)],rv,9,amb=2.4)
    if fin: v.l([(-14,8),(-34,8+o*.4),(-50,5+o*.4),(-58,9+o*.4)],'f0584c',1.6);v.l([(-50,5+o*.4),(-59,2+o*.4)],'f0584c',1.4)
    v.f([(8,-9),(-4,-17),(-18,-18),(-30,-11),(-44,-8),(-51,-2),(-49,4),(-36,4.4),(-20,4.4),(-6,9),(6,12),(12,2)],r,12,amb=2.7,force=3.8)
    if fin:
        for x,l in((-46,9),(-39,5),(-32,5),(-25,4.6),(-18,4.4)): v.f([(x-2,3),(x+2,3),(x-.4,3+l)],'ivoir2',2,False,amb=4.4,ombre=0)
        for x,l in((-41,6),(-34,4),(-27,4)): v.f([(x-1.7,10+o),(x+1.7,10+o),(x,10+o-l)],'ivoir2',2,False,amb=4.4,ombre=0)
        for x,y in((-2,-9),(-7,-13),(2,-3),(-3,0),(-9,-1),(4,5),(-13,3)): v.pli([(x+2.4,y-2),(x,y),(x+2.4,y+2.4)],r,1,1.2)
    v.c[v.ell(-46,-3.4,1.7,1.1)]=C1('140a0c');oeilb(v,-19,-7.4,5,4.2,iris,r,1);v.r([(-29,-10),(-20,-15.4),(-8,-11)],5,2.4,r,3.6,3)
def aile(v,x,y,e=1,k=1.,r='neige',r2=None,a0=-105,a1=25,n=9,l=74):
    """aile deployee : remiges, secondaires, couvertures ; e : cote"""
    T=v.T;v.T=(x,y,k,0)
    for q,(L,w,m_,rr,b) in enumerate(((l,12,n,r,2.9),(l*.68,11,n-1,r2 or r,3.2),(l*.42,10,n-2,r,3.7))):
        for i in range(m_):
            a=math.radians(a1+(a0-a1)*i/(m_-1));g=L*(.72+.28*math.sin(math.pi*(i/(m_-1))**.8*.9+.3));c,d=math.cos(a)*e,math.sin(a);v.r([(c*4,d*4),(c*g*.5+e*5,d*g*.5),(c*g,d*g)],w*.62*(l/80)**.5,5.4,rr,b+.5*(-d),1,1,ventre=1.05,bout=.1)
    v.T=T
def tresse(v,pts,q,r,n=9):
    P=v.courbe(pts);T=v.T;v.T=None
    for i in range(n): p=P[int(i/(n-1)*(len(P)-1))];d=P[min(len(P)-1,int(i/(n-1)*(len(P)-1))+3)]-P[max(0,int(i/(n-1)*(len(P)-1))-3)];d/=np.hypot(*d)+1e-6;m=np.array([-d[1],d[0]]);[v.r([p-d*q*.8+m*q*.75*e,p+m*q*.55*e,p+d*q*.7],q*.95,q*.6,r,3.5 if e*(-1 if m[0]>0 else 1)>0 else 2.8,3) for e in(-1,1)]
    v.T=T
def poser(v,f,ferme=0):
    """dessine f sur une toile vide, la retourne et la pose : figure tournee a droite dans la meme scene"""
    w=Vase(ferme);f(w);m=w.a[:,::-1];c=w.c[:,::-1];e=np.zeros_like(m);e[2:,1:]=m[:-2,:-1];e&=~m;v.c[e]=(v.c[e]*.8).astype(np.uint8);v.c[m]=c[m];v.a|=m
def nappe(v,r,A,B,n=6,w=12,amp=3,ond=1.6,brins=2,base=3.4):
    """meches ondulees de la ligne A vers la ligne B (cheveux longs)"""
    a=v.courbe(A,40);b=v.courbe(B,40);T=v.T;v.T=None
    for i in range(n): j=int(i/max(1,n-1)*(min(len(a),len(b))-1));onde(v,a[j],b[j],w,r,amp,ond,base-.9*i/max(1,n-1),i*.8,None,brins,1 if i%2==0 else 3)
    v.T=T
def etoiles(v,L,c='fff0b0'):
    for x,y,q in L: v.c[int(y),int(x)]=C1(c);[v.c.__setitem__((int(y+b),int(x+a)),C1(c)) for a,b in((1,0),(-1,0),(0,1),(0,-1)) if q]
def roche(v,pts,r='roche',ray=14):
    m=v.f(pts,r,ray,False,amb=2.4,force=4);g=nd.gaussian_filter(np.random.default_rng(5).random((W,W)),2.2);g=(g-g.mean())/g.std();v.ton(m&(abs(g)<.07),r,-1.4);v.ton(m&(g>.9),r,1);return m
# ---- les portraits
def chaos(v):
    """le vide beant : une spirale de nuit qui s'ouvre sur du noir, aucune figure"""
    fond(v,'rouges');X,Y=XX-84,YY-84;d=np.hypot(X,Y);a=np.arctan2(Y,X);n=nd.gaussian_filter(np.random.default_rng(11).random((W,W)),3);n=(n-n.mean())/n.std();B=np.array([[0,.5],[.75,.25]])[YY.astype(int)%2,XX.astype(int)%2]-.4
    p=np.array(hx('050309 1a0e28 30184e 4c2670 6e3c94 9c5cb8 d08ccc fcc8b0'));g=24+4*np.sin(2*a+.6)+2.4*np.sin(5*a+1);u=np.clip((d-g)/(64-g),0,1);s=np.sin(2*(a+2.6*np.log(np.maximum(d,6)/20))+.35*n);s2=np.sin(5*(a+2.6*np.log(np.maximum(d,6)/20))+n)
    t=np.where(d<g,0,.6+3.4*np.sqrt(u)*(1-.35*u)*(.62+.6*s)+.7*s2*u+.7*B+.25*n)+2.2*np.exp(-((d-g-1.5)/1.6)**2)*(np.sin(a+2.4)>-.3)*(d>=g);m=d<65;v.c[m]=p[np.clip(np.rint(t),0,7).astype(int)][m]
    etoiles(v,[(52,60,1),(118,50,1),(130,104,0),(56,122,0),(102,136,1),(32,88,0),(80,34,0),(138,78,0),(70,130,0)],'f0c890')
def oceanus(v):
    fond(v,'mer');v.T=(84,82,1,0)
    for e in(-1,1): v.r([(e*24,-28),(e*46,-34),(e*56,-52),(e*44,-68)],15,2.6,'ivoir2',3.2-.3*(e>0));[v.pli([(e*(34+5*i),-24-4*i),(e*(35+5*i),-39-3*i)],'ivoir2',1.1,1.2) for i in range(3)]
    for e in(-1,1): nappe(v,'algue',[(e*22,-18),(e*36,0)],[(e*30,64),(e*66,62)],5,12,4,1.8,2,3.4-.3*(e>0))
    visage(v,'aigue','mer','algue',0,masc=1,sourcil=.3,epais=1.6,joue=0,larg=2,lourd=.8,age=0,rouge='pourpre');barbe(v,'algue',0,22,'ondes');toupet(v,'algue',0,7)
    for e in(-1,1): v.r([(e*38,-8),(e*46,8),(e*38,24),(e*50,42),(e*42,62)],7,3,'vagues',4.4,3,1)
    v.T=None
    for i in range(5): u=-10+i*42;v.f([(u-28,176),(u-24,158),(u-6,146),(u+10,148),(u+14,157),(u+6,160),(u+1,155),(u-3,163),(u+20,172),(u+20,178)],'vagues',11,amb=2.6);v.r([(u-22,157),(u-6,148),(u+9,150)],2.6,1.4,'neige',5,0)
    v.T=(28,132,.9,0);v.f([(-20,2),(-8,-9),(10,-8),(20,0),(32,-9),(29,1),(33,10),(20,4),(8,9),(-10,9)],'argentt',8,amb=3);oeilb(v,-10,-1,2.4,2.4,'or','argentt');v.pli([(-3,-6),(0,0),(-3,6)],'argentt');[v.pli([(5+5*i,-4),(7+5*i,0),(5+5*i,4)],'argentt',1,1) for i in range(3)]
def atlas(v):
    fond(v,'rouges');v.T=None;epaules(v,'bronzee',86,134,1.05);v.T=None
    for e in(-1,1): v.f(capsule((84+e*66,150),(84+e*62,88),13,8.6),'bronzee',14,False,amb=3.2);v.pli([(84+e*68,140),(84+e*70,120),(84+e*66,104)],'bronzee',1.2,1.2)
    v.T=(90,116,.84,-.12);nuque(v,'jais','court',1);visage(v,'bronzee','gris','jais',1,masc=1,sourcil=1.6,epais=1.6,joue=0,larg=2,menton=1,oeil=.9);barbe(v,'jais',1,2);toupet(v,'jais',1,6.8);v.T=None
    m=v.d(84,34,50,'bleunuit',2.1)&(np.hypot(XX-84,YY-34)<49);v.r([(37,44),(60,58),(92,60),(131,42)],7,7,'orr',3,3,ventre=0);[v.pli([(44+10*i,46+3.6*math.sin(i/8*3.1)*2.6),(45+10*i,54+3.6*math.sin(i/8*3.1)*2.6)],'orr',1.2,1.6) for i in range(9)]
    for P in([(58,8),(70,16),(66,30),(82,34)],[(98,14),(112,10),(120,24),(108,32),(98,14)],[(56,72),(76,76),(96,72)]): v.l(P,'e8c070',.9,False);[v.d(x,y,1.7,'ivoir2',5,0) for x,y in P]
    etoiles(v,[(50,28,0),(88,8,1),(76,48,0),(104,46,1),(124,36,0),(46,38,1),(88,24,0)])
    for e in(-1,1): main(v,84+e*58,76,'bronzee',.95)
def leto(v):
    fond(v,'mer');v.r([(30,176),(27,120),(31,62)],11,8,'terre2',3,ventre=0);[v.pli([(25,72+9*i),(30,76+9*i),(36,71+9*i)],'terre2',1.4,1.6) for i in range(11)]
    for a,l in((-170,30),(-10,30),(-150,36),(-30,36),(-125,36),(-55,36),(-92,34),(165,27),(15,27)):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a));P=[(31,58),(31+c*l*.55,56+s*l*.6-6),(31+c*l,58+s*l*.7+12)];v.r(P,9,1.4,'laurier',3.6-.6*(s>0),1,3,ventre=.7)
    for x,y in((26,64),(33,67),(38,62)): v.d(x,y,3.4,'safran',2.8)
    v.T=(104,80,1,0);profil(v,'ivoire','gris','miel',masc=0,joue=.8,nez=(.2,.5),lourd=1.6,sourcil=-.6,menton=-.5,oeil=.96);chignon(v,'miel',2,0);bandeau(v,'argentt',2,4);voile(v,'azur',2,'argentt');v.T=None;buste(v,'chiton','lin2','argentt',cx=102,y=133);v.T=(104,80,1,0);pendant(v,0,17,'argentt','azur')
def eros(v):
    fond(v,'noires');aile(v,60,130,-1,1,'neige','roselle',-88,-12,8,122);aile(v,116,130,1,1,'neige','roselle',-88,-12,8,122);v.T=(90,80,1,0);nuque(v,'blond','court',1);visage(v,'rosee','bleu','blond',1,masc=0,joue=1.3,levres=.85,oeil=1.12,epais=1.2,sourire=1.8,menton=-1.5);toupet(v,'blond',1,6.6)
    v.T=None;epaules(v,'rosee',90,136,.94);v.r([(44,146),(74,156),(112,168)],6,6,'carmin',3.2,brins=1,ventre=0)
    v.l([(146,166),(112,112)],R['orr'][3],2.2,False);v.f([(112,112),(106,98),(119,106)],'orr',3,False,amb=3.4);[v.r([(142-3*i,160-5*i),(150-3*i,154-5*i)],4,1,'carmin',3.6) for i in range(3)]
def moirai(v):
    """trois soeurs, trois ages, trois regards : la jeune qui file, la mere qui mesure, la vieille qui coupe"""
    fond(v,'vin');v.T=(86,45,.58,0);nuque(v,'jais','court',1);v.T=None;buste(v,'chiton','pourpre',cx=86,y=76,l=.6);v.T=(86,45,.58,0);visage(v,'rosee','brun','jais',0,lourd=.8,sourcil=.3,joue=.6)
    v.f([(-36,4),(-34,-34),(-14,-52),(14,-52),(34,-34),(36,4),(29,2),(26,-16),(10,-30),(0,-33),(-10,-30),(-26,-16),(-29,2)],'jais',12,amb=1.6)
    for e in(-1,1): [v.r([(e*2,-49+5*i),(e*(19+i),-46+7*i),(e*29,-26+7*i),(e*(33-i),2+2*i)],9,5,'jais',3.7-.25*i,3,1) for i in(2,1,0)]
    v.r([(-33,-20),(-17,-34),(0,-38),(17,-34),(33,-20)],5,5,'orr',3.4,ventre=0);v.T=None
    def vieille(w): w.T=(63,104,.68,0);profil(w,'cendre','gris','neige',masc=0,joue=0,nez=(.8,1.2),age=1,maigre=.4,lourd=1.2,levres=.6);chignon(w,'neige',2,0);voile(w,'ombre',2,'argentt');w.T=None;buste(w,'chiton','ombre','argentt',cx=62,y=144,l=.72)
    poser(v,vieille,v.ferme);v.T=(63,104,.68,0);profil(v,'ivoire','vert','blond',masc=0,joue=1,nez=(-1.6,-.5),oeil=1.08,sourcil=-.3);chignon(v,'blond',2,1);v.T=(63,104,.68,0)
    for i in range(5): x,y=-39+11*i,-27-7*math.sin(i*.8)+1.1*i*i;fleur(v,x,y,6.4,'neige' if i%2 else 'roselle')
    v.T=None;buste(v,'chiton','lin2',cx=60,y=142,l=.76)
    v.f([(10.6,74),(13.4,74),(13.4,152),(10.6,152)],'bois2',2,False,amb=3);v.f([(12,84),(20,96),(21,108),(17,120),(7,120),(3,108),(4,96)],'neige',9,amb=2.8);[v.pli([(4,96+5*i),(12,99+5*i),(20,94+5*i)],'neige',1,1.4) for i in range(5)];v.f([(4,128),(20,128),(17,134),(7,134)],'orr',5,False,amb=2.8)
    v.l([(19,100),(40,140),(84,156),(128,142),(148,118)],'fff4d8',1.6)
    v.T=(151,128,.8,-.25);[v.r([(e*2,4),(e*6,14),(e*1,24)],5.6,3.4,'argentt',3.4) for e in(-1,1)];[v.f([(e*1,4),(e*7,-4),(e*4,-30),(e*-1,-6)],'argentt',4,amb=3.2) for e in(-1,1)];v.d(0,4,2.6,'orr',3.4);v.T=None
def python(v):
    fond(v,'noires');roche(v,[(-4,172),(4,150),(30,142),(48,150),(70,146),(104,150),(136,144),(172,152),(172,172)])
    corps(v,[(26,142),(34,124),(64,112),(102,111),(137,124),(147,142)],25,25,'algue','venin',1,5)
    corps(v,[(60,160),(96,152),(124,126),(138,92),(126,58),(94,42)],30,24,'algue','venin',-1,5.4)
    corps(v,[(147,138),(139,157),(104,164),(62,164),(32,156),(26,138)],25,25,'algue','venin',1,5);corps(v,[(26,140),(28,122),(42,112),(52,122),(46,134)],15,3,'algue','venin',0,4)
    v.T=(98,46,1.2,-.04);drakon(v,'algue','cuivre',1.3,iris='braise',rv='venin');v.T=None
    for x,y,q in((22,82,3),(16,94,2.2),(30,92,1.8),(24,104,1.6)): v.d(x,y,q,'venin',3.4,3)
def hydra(v):
    fond(v,'mer');E=[(-150,60),(-28,60),(-132,70),(-48,70),(-112,66),(-68,66)];C0=(86,134)
    v.f([(44,172),(48,140),(66,122),(86,116),(108,122),(124,140),(130,172)],'ecaille',24,amb=2.3)
    H=[(18,112,-1),(152,112,1),(26,78,-1),(144,78,1),(20,44,-1),(150,44,1),(52,24,-1),(118,24,1)]
    for i,(x,y,e) in enumerate(H):
        s=1 if e<0 else -1;bx=86+e*(14-2*(i//2))*1.4;corps(v,[(bx,150),(86+e*(34-5*(i//2)),128-8*(i//2)),((x+bx)/2+e*6-s*0,(y+128)/2+4),(x-e*8,y+13),(x-e*13,y+1)],15,10,('ecaille','algue')[i//2%2],'ivoir2',1 if e<0 else -1,3.4);v.T=(x-e*13,y+1,.46,.12*(i//2-1)*e)
        if e<0: drakon(v,('ecaille','algue')[i//2%2],'carmin',1,0,'or')
        else: _miroir(v,('ecaille','algue')[i//2%2],i)
        v.T=None
    corps(v,[(86,166),(94,132),(80,104),(94,78),(92,62)],24,17,'orr','ivoir2',-1,4.4);v.T=(94,62,.78,0);drakon(v,'orr','carmin',1.2,1,'braise');v.T=None
    v.f([(-6,176),(-6,160),(20,154),(46,160),(72,155),(100,161),(130,154),(174,160),(174,176)],'vagues',10,amb=2.4);[v.r([(10+30*i,164),(20+30*i,161),(32+30*i,165)],1.8,1,'neige',4.6,0) for i in range(5)]
    for x in(8,14,158,164): v.r([(x,170),(x+2,150),(x+(-3 if x<80 else 4),128)],3,1,'laurier',3.2)
def _miroir(v,r,i):
    ox,oy,k,a=v.T;w=Vase(v.ferme);w.T=(168-ox,oy,k,-a);drakon(w,r,'carmin',1,0,'or');m=w.a[:,::-1];v.c[m]=w.c[:,::-1][m];v.a|=m
def sphinx(v):
    fond(v,'noires')
    for q,(l,w,n,r,b) in enumerate(((118,15,7,'carmin',3.1),(88,14,6,'ivoir2',3.4),(58,13,5,'azur',3.5))):
        for i in range(n): u=i/(n-1);x,y=128+4*q,150-3*i;v.r([(x,y),(x+(34-9*q)*(1-.35*u),y-l*(.42+.1*u)),(x+(30-7*q)*(1-u*.7),y-l*(.8+.16*u)),(x+8-6*q-26*u,y-l*(.9+.2*u))],w*.8,6,r,b+.3-.2*u,1,1,ventre=.5)
    v.T=(90,74,1,0);nappe(v,'jais',[(4,4),(32,0)],[(-4,72),(40,66)],6,11,2.2,2.4,2,3.5);profil(v,'ivoire','or','jais',masc=0,joue=.6,nez=(-.8,0),sourcil=.9,oeil=1.1,levres=1.05,menton=.5);chignon(v,'jais',2,0);v.T=None
    v.f([(26,172),(32,150),(46,136),(62,133),(76,142),(96,142),(112,130),(132,134),(150,150),(156,172)],'lion2',18,amb=2.7)
    for j in range(3): [v.r([(40+13*i+6*(j%2),140+9*j+(4 if 2<i<6 else 0)),(38+13*i+6*(j%2),149+9*j+(4 if 2<i<6 else 0)),(43+13*i+6*(j%2),157+9*j+(4 if 2<i<6 else 0))],8.6,1.6,'lion2',3.7-.1*i+.2*(j%2),3,1) for i in range(8)]
    v.T=(90,74,1,0)
    for i in range(3): tresse(v,[(12+7*i,8-2*i),(12+8*i,34),(4+9*i,68-4*i)],5,'jais',9)
    diademe(v,'orr',2,9,'carmin');pendant(v,0,17,'orr','carmin');collier(v,2,'orr','azur');v.T=None
def jason(v):
    fond(v,'mer');v.T=(98,80,1,0);nuque(v,'chatain','court',1);nappe(v,'chatain',[(24,0),(36,-6)],[(18,66),(54,54)],4,10,3.4,1.6);visage(v,'hale','vert','chatain',1,masc=1,joue=0,epais=1.2,sourcil=.4,sourire=1,larg=.5);toupet(v,'chatain',1,6.4);bandeau(v,'carmin',1,5);v.T=None;buste(v,'chiton','lin2',cx=96,y=134)
    P=[(6,176),(2,146),(14,128),(36,122),(62,126),(84,142),(96,164),(96,176)];v.f(P,'toison',16,amb=2)
    for j in range(5):
        for i in range(8-j//3): x=10+11.4*i+5*(j%2)-1.5*j;y=174-10*j+.09*(x-44)**2*.12;(y>122+.28*abs(x-36)) and meche(v,(x-2,y-8),(x+2,y+5),9,'toison',3.2+.3*(j%3),1 if (i+j)%2 else -1)
    v.T=(36,112,1,.1);v.f([(-8,-20),(8,-22),(15,-10),(10,6),(2,18),(-6,22),(-13,19),(-14,8),(-13,-8)],'toison',10,amb=3);oeilb(v,-5,-6,2.6,2.2,'brun','toison');v.c[v.ell(-9,17,1.6,1)]=C1('3a1c08');v.l([(-12,20),(-6,19.4)],'5a2c08')
    a=np.linspace(-2.2,4.3,22);v.r([(9+(13-1.3*t)*math.cos(t),-9+(13-1.3*t)*math.sin(t)) for t in a],8,2.4,'ivoir2',3.2,1,0,ventre=0);[meche(v,(-7+5*i,-26),(-8+6*i,-17),7,'toison',4,1 if i%2 else -1) for i in range(3)];v.T=None
def orpheus(v):
    fond(v,'vin');lyre(v,27,104,1.04);v.T=(104,84,1,.17);nuque(v,'miel');profil(v,'rosee','violet','miel',masc=.6,nez=(-.6,-.4),oeil=1.05,sourcil=-1.2,joue=.6,epais=.9);nappe(v,'miel',[(10,4),(32,2)],[(4,62),(48,56)],5,10,3.6,1.7)
    [meche(v,(-34+8*i,-30+3*i),(-32+9*i,-15+5*i),10,'miel',3.7-.2*i,1 if i%2 else -1) for i in range(4)]
    v.f([(-42,-22),(-44,-30),(-40,-37),(-33,-46),(-38,-54),(-48,-54),(-50,-63),(-38,-69),(-16,-67),(6,-61),(24,-46),(34,-26),(40,4),(48,26),(36,30),(24,14),(18,-4),(2,-16),(-20,-23)],'azur',20,amb=2.5);v.r([(-43,-25),(-22,-26),(0,-18),(17,-5),(26,14),(38,29)],5,5,'orr',3.4,ventre=0);v.pli([(-30,-58),(-6,-52),(16,-34),(26,-12)],'azur',1.3,1.3);v.pli([(-30,-46),(-8,-40),(12,-20)],'azur',1.3,1.1)
    for x,y in((-28,-36),(-14,-33),(0,-45),(8,-28),(18,-40),(-14,-58),(28,-14)): v.d(x,y,2.4,'orr',3.4,3)
    v.T=None;buste(v,'chlamyde','raisin2',cx=100,y=134)
def andromeda(v):
    fond(v,'mer');roche(v,[(168,176),(100,176),(118,120),(112,84),(130,52),(148,44),(172,20)],ray=22);v.T=(88,80,1,0)
    v.f([(-32,-8),(-38,-30),(-28,-50),(-4,-60),(22,-56),(42,-36),(48,-6),(46,22),(36,34),(28,20)],'jais',20,amb=1.4)
    for i in range(8): a=-1.1+i*.28;meche(v,(34+4*math.cos(a),-8+22*math.sin(a)),(48+6*math.cos(a),-2+36*math.sin(a)),10,'jais',3.2-.12*i,1 if i%2 else -1)
    visage(v,'ebene','brun','jais',1,levres=1.1,oeil=1.08,sourcil=-.8,joue=.4,lourd=.4,rouge='soie');toupet(v,'jais',1,5.8);diademe(v,'orr',1,13,'azur');v.T=None;buste(v,'chiton','safran',cx=88,y=135);v.T=(88,80,1,0);collier(v,1,'orr','azur');pendant(v,32,18,'orr','azur');v.T=None
    for i in range(7): x,y=2+8.6*i,96+8.2*i+i*i*.5;v.f(px.arc(x,y,7,5,0,359,2.8) if i%2==0 else capsule((x-5,y-4),(x+5,y+4),2,2),'argentt',3,False,amb=2.8)
    v.f([(48,142),(62,146),(58,162),(44,158)],'argentt',6,False,amb=2.4)
def icarus(v):
    fond(v,'mer');v.f([(27+(17 if i%2 else 25)*math.cos(i*math.pi/12),32+(17 if i%2 else 25)*math.sin(i*math.pi/12)) for i in range(24)],'feu',9,False,amb=3.4);v.d(27,32,15,'orr',3.8);halo(v,27,32,54,(255,220,120),.5)
    aile(v,118,134,1,1,'neige','ivoir2',-92,-14,9,124);v.T=(104,88,.98,.2);nuque(v,'chatain');profil(v,'hale','bleu','chatain',masc=.5,nez=(-2.4,-1),oeil=1.12,joue=1.1,sourcil=-1,menton=-1,epais=.9,larg=-3);toupet(v,'chatain',2,5.6);v.T=None;epaules(v,'hale',102,140,.92)
    v.r([(66,146),(92,152),(118,140),(136,124)],7,7,'bois2',3.2,ventre=0);v.r([(134,146),(118,148),(92,166)],7,7,'bois2',3,ventre=0);v.d(104,150,6,'orr',2.8);[v.r([(x,y),(x+2,y+7)],4,1.6,'ivoir2',5,3) for x,y in((126,132),(118,142),(132,128))] # la cire coule
    v.r([(38,112),(43,120),(41,130)],6,1.4,'neige',4,1,1);v.r([(16,140),(24,143),(30,151)],6,1.4,'neige',4,1,1)
def oedipus(v):
    fond(v,'rouges');baton(v,26,22,'bois2',3.2,x1=30);v.d(26,20,6,'bois2',2.6);v.T=(102,84,1,.06);nuque(v,'chatain');profil(v,'cendre','brun','chatain',masc=1,nez=(.6,.9),epais=1.4,sourcil=-.8,maigre=.6,age=1);barbe(v,'chatain',2,3);toupet(v,'chatain',2,6.4)
    v.r([(-44,-4),(-30,-3),(-12,-6),(8,-9),(26,-8),(36,-2)],14,12,'lin2',3.4,1,2,ventre=0);v.r([(34,-2),(46,10),(42,28)],7,4,'lin2',3.2,1,1);v.r([(34,0),(38,18),(32,34)],7,4,'lin2',2.8,1,1);e=v.ell(-34,-1.6,4.6,3);v.c[e]=C1('b8584c');e=v.ell(-34,-.6,2.4,1.8);v.c[e]=C1('8c2c2c');v.T=None;buste(v,'himation','terre2','bronze2',r2='ombre',cx=100,y=133)
def penelope(v):
    fond(v,'blanc');v.f([(4,20),(60,20),(60,27),(4,27)],'bois2',4,False,amb=2.8);[v.f([(x-2.6,16),(x+2.6,16),(x+2.6,176),(x-2.6,176)],'bois2',3,False,amb=2.8) for x in(6,58)]
    for i in range(10): v.l([(12+4.6*i,28),(12+4.6*i,146)],'8c6040' if i%2 else 'b08860',1,False)
    v.f([(10,28),(56,28),(56,78),(10,78)],'soie',6,False,amb=3,cont=1)
    for j in range(5): [v.pli([(12+9*i,34+10*j),(16+9*i,30+10*j),(20+9*i,34+10*j)],'soie',1.4,-1.6) for i in range(5)]
    [v.f([(9+9.4*i,146),(16+9.4*i,146),(18+9.4*i,157),(7+9.4*i,157)],'terre2',4,False,amb=2.8) for i in range(5)]
    v.T=(102,82,1,.13);nuque(v,'chatain','long',1);visage(v,'rosee','gris','chatain',1,lourd=2,sourcil=-1,oeil=.92,joue=.7,levres=.9);chignon(v,'chatain',1);voile(v,'mer2',1,'argentt');v.T=None;buste(v,'chiton','mer2','argentt',cx=100,y=135)
    v.f(capsule((92,176),(83,138),11,8),'rosee',9,False,amb=3.4);v.f([(75,142),(74,130),(80,123),(90,125),(95,134),(92,144)],'rosee',8,amb=3.6);[v.r([(80+4.6*i,138),(76+5*i,128),(78+5.6*i,118+1.4*i)],5.4,4,'rosee',5.2,3) for i in range(4)];v.r([(77,150),(87,153),(97,149)],5,5,'orr',3.4,ventre=0)
def cadmus(v):
    fond(v,'noires');corps(v,[(8,176),(38,156),(20,130),(40,108),(42,84)],19,15,'carmin','ivoir2',-1,4);v.T=(40,80,.72,0);drakon(v,'carmin','safran',1.2,1,'or')
    v.T=(106,84,1,0);nuque(v,'jais','long',1);visage(v,'olivine','brun','jais',1,masc=1,sourcil=.5,epais=1.5,joue=0,lourd=.6,nez=1.2,rouge='soie');barbe(v,'jais',1,15,'ondes');[meche(v,(-24+9*i,-28),(-22+9.6*i,-15+1.6*i),9,'jais',3.6-.2*i,1 if i%2 else -1) for i in range(6)]
    v.f([(-31,-22),(-28,-44),(-12,-64),(6,-76),(22,-62),(36,-40),(40,-12),(28,-20),(6,-30),(-14,-28)],'pourpre',20,amb=2.5);v.r([(-32,-22),(-14,-29),(8,-30),(28,-20),(40,-8)],8,8,'orr',3.2,ventre=0);[v.d(x,y,2,'azur',3.6,3) for x,y in((-22,-26),(-6,-30),(10,-30),(24,-22))];v.pli([(4,-72),(0,-50),(2,-34)],'pourpre',1.2,1.3);v.pli([(8,-72),(20,-50),(26,-26)],'pourpre',1.2,1.3);v.T=None;buste(v,'chlamyde','pourpre',cx=104,y=136)
def antigone(v):
    fond(v,'blanc');v.T=(106,80,1,.04);profil(v,'ivoire','brun','jais',masc=0,joue=.3,nez=(-.2,.3),sourcil=.9,levres=.9,epais=1.35,menton=1,oeil=1.02);nuque_=[(-6,-6),(8,-4),(12,8),(20,20),(32,14),(37,-10),(24,-18)];v.f(nuque_,'jais',10,amb=1.4);toupet(v,'jais',2,5.4);v.r([(-41,-24),(-20,-29),(6,-26),(34,-6)],3,3,'soie',3.4,ventre=0);voile(v,'ombre',2,'soie');v.T=None;buste(v,'chiton','ombre','bronze2',cx=104,y=134)
    v.f(capsule((44,176),(32,122),11,7),'ivoire',9,False,amb=3.4);v.f([(18,116),(22,107),(36,106),(44,112),(42,124),(30,128),(20,124)],'ivoire',8,amb=3.6);[v.r([(24+5*i,114),(18+4.6*i,118),(20+5*i,126)],5.6,4.4,'ivoire',5.2-.3*i,3) for i in range(4)]
    g=np.random.default_rng(9);v.f([(20,108),(26,100),(34,99),(41,107),(31,110)],'terre2',5,amb=3)
    for i in range(70): y=128+g.random()*40;x=24+g.normal(0,1.6+(y-128)*.13);c=C1(('7c4222','a26234','56 2a16'.replace(' ',''))[i%3]);v.c[int(min(y,167)):int(min(y,167))+2,int(x):int(x)+(1+i%2)]=c
def creon(v):
    fond(v,'vin');v.f([(21,40),(25,40),(27,176),(19,176)],'orr',3,False,amb=2.8);v.d(23,44,5,'orr',2.8);v.f([(23,38),(11,30),(6,16),(15,23),(23,12),(31,23),(40,16),(35,30)],'orr',6,amb=2.8);v.d(23,27,3.6,'grenat',3.4)
    v.T=(98,82,1,0);nuque(v,'gris','court',1);visage(v,'argile','gris','gris',1,masc=1,sourcil=2.4,epais=1.8,joue=0,larg=2,age=1,menton=2,oeil=.86,lourd=.8,levres=.9);barbe(v,'gris',1,-5);toupet(v,'gris',1,5.6)
    v.f([(-32,-17),(-31,-30),(-14,-39),(8,-41),(28,-31),(37,-9),(27,-20),(8,-31),(-14,-29)],'orr',7,amb=2.6);[v.d(x,y,2.6,q,3) for x,y,q in((-23,-29,'grenat'),(-6,-35,'azur'),(12,-35,'grenat'),(27,-26,'azur'))];v.T=None;buste(v,'himation','carmin',r2='ombre',cx=96,y=135)
def clytemnestra(v):
    fond(v,'rouges');baton(v,25,24,'bois2',3)
    for e in(-1,1): v.f([(25+e*3,36),(25+e*12,30),(25+e*21,20),(25+e*25,40),(25+e*21,62),(25+e*12,51),(25+e*3,46)],'argentt',9,amb=2.6+.3*(e<0));v.l([(25+e*21,22),(25+e*24,40),(25+e*21,60)],'ffffff',1.2)
    v.f([(19,33),(31,33),(31,49),(19,49)],'orr',5,False,amb=2.8);v.T=(98,80,1,0);nappe(v,'soie',[(26,2),(38,-4)],[(18,72),(60,58)],5,11,3.6,1.6);visage(v,'ivoire','vert','soie',1,sourcil=1.8,epais=1.25,lourd=1.2,levres=1.1,joue=.5,menton=1,oeil=.96,rouge='grenat');chignon(v,'soie',1)
    v.f([(-32,-17),(-34,-36),(-24,-32),(-18,-50),(-8,-38),(4,-56),(12,-39),(26,-46),(28,-29),(40,-24),(37,-7),(26,-21),(6,-30),(-14,-28)],'orr',7,False,amb=2.6);[v.d(x,y,2.4,'grenat',3.2) for x,y in((-24,-26),(-7,-33),(12,-33),(28,-24))];pendant(v,31,17,'orr','grenat');v.T=None;buste(v,'chiton','grenat',cx=96,y=134);v.T=(98,80,1,0);collier(v,1,'orr','grenat')
    v.T=None
    for a in range(6): v.l([(112+11*a,132+4*a),(100+9*a,176)],'f0c060',.8,False);v.l([(104,140+7*a),(166,150+7*a)],'f0c060',.8,False)
def enceladus(v):
    fond(v,'rouges',(255,90,30));v.T=None;epaules(v,'basalte',86,138,1.12);v.T=(92,92,1.02,-.06);r='cuivre'
    nuque(v,r,'court',1)
    for i in range(7): a=-.5+i*.3;v.r([(32,-14+4*i),(48+3*math.cos(i),-8+8*i),(56-2*i,8+9*i)],11,2,r,3.3-.15*i,1,1)
    visage(v,'basalte','braise',r,1,masc=1,sourcil=2.4,epais=2,joue=0,larg=3,menton=3,oeil=1,maigre=.4);barbe(v,r,1,12,'ondes');toupet(v,r,1,7.4);v.T=None
    roche(v,[(-4,-4),(172,-4),(172,34),(150,54),(128,40),(108,50),(84,36),(62,46),(44,34),(22,56),(-4,40)],ray=18)
    for P in([(40,-2),(46,12),(40,22),(48,34)],[(112,-2),(106,14),(116,28),(110,44)],[(150,4),(142,20),(150,36)]): v.r(P,5,2.4,'feu',4,3,ventre=0);
    for P in([(40,146),(54,150),(60,162),(72,168)],[(124,150),(116,158),(120,170)],[(146,146),(140,160)]): v.r(P,3.6,1.6,'feu',3.8,3,ventre=0)
    for x,y in((34,64),(140,72),(150,96),(26,92),(120,60)): v.c[y:y+2,x:x+2]=C1('ffb040')
    lance(v,16,54,'bronze2')
def atalanta(v):
    fond(v,'mer');v.T=(150,86,1,0);v.T=None;arc_(v,152,86,66,'bois2');v.T=(94,80,1,0)
    v.r([(30,-30),(52,-34),(58,-6),(46,22),(56,42)],16,4,'roux2',3.3,1,3);v.r([(28,-34),(34,-24)],8,8,'orr',3.2,ventre=0);nuque(v,'roux2','court',1);visage(v,'hale','vert','roux2',1,sourcil=.8,epais=1.3,joue=.6,oeil=1.02,levres=.92,sourire=.8);chignon(v,'roux2',1);laurier(v,'olive',1,11,9);v.T=None;buste(v,'chiton','lin2','bronze2',cx=92,y=134)
    v.f([(90,176),(98,152),(118,136),(138,134),(158,146),(172,164),(172,176)],'terre2',12,amb=2.2);[v.r([(100+9*i,150-2.6*i if i<5 else 128+4*i),(104+9*i,162),(100+9.6*i,173)],8,1.6,'terre2',3.4-.15*i,3,1) for i in range(8)]
    v.f(capsule((30,176),(28,140),10,7.6),'hale',9,False,amb=3.4);v.d(28,112,15,'toison',2.6);v.r([(28,99),(30,94),(35,91)],3,1.6,'bois2',3);feuille(v,30,97,-.3,15,'laurier');v.c[v.ell(22,106,2.6,2)]=C1('fffce0');[v.r([(18+6.6*i,136),(15+7.6*i,128),(18+6.6*i,119+abs(i-1.5))],6.6,5,'hale',5.2-.3*i,3) for i in range(4)]
def sanglier(v,r='terre2'):
    """hure tournee a gauche, origine : joue"""
    v.f([(-6,-34),(20,-48),(56,-44),(88,-20),(94,30),(94,84),(-26,84),(-12,56),(0,40)],r,30,amb=2.1)
    g=np.random.default_rng(6)
    for i in range(46): x,y=24+g.random()*62,-26+78*(i/46)+g.normal(0,3);l=20+g.random()*14;v.r([(x,y),(x+l*.45,y+l*.28),(x+l*.8,y+l*.8)],4.4,1,r,2.2+1.7*g.random()-.012*(y+26),3)
    for i in range(15): u=i/14;x,y=-22+100*u,-27-22*math.sin(u*2.7)+14*u*u;v.r([(x,y+8),(x+3,y-9),(x+13,y-23+4*u)],8,1.2,'taureau',3.9-.9*u,1,1)
    v.f([(26,-22),(8,-35),(-10,-33),(-24,-20),(-40,-4),(-56,5),(-64,12),(-65,26),(-58,33),(-44,33),(-28,36),(-10,44),(12,42),(28,28),(34,4)],r,22,amb=2.7,force=4)
    for x,y in((-4,20),(6,26),(12,14),(4,8),(16,28),(-8,32),(18,2)): v.r([(x,y-6),(x+5,y+2),(x+4,y+11)],7,1.4,r,3.4,3,1)
    v.f([(-60,8),(-54,14),(-55,28),(-60,34),(-68,30),(-70,18),(-66,9)],'soie',7,amb=3.2);[v.d(-63.4,y,1.7,'ombre',1,0,2.6) for y in(16.4,25)];[v.pli([(-50+7*i,2-5*i),(-47+7*i,8-5*i)],r,1.3,1.4) for i in range(3)]
    v.l([(-56,34),(-40,30),(-24,31),(-12,26)],R[r][1],2);v.f([(-50,32),(-30,33),(-14,38),(-26,44),(-44,41)],r,6,amb=2);v.r([(-26,37),(-44,35),(-53,18),(-47,-6)],13,2,'ivoir2',3.6);v.r([(-46,31),(-58,30),(-65,18),(-63,4)],8,1.4,'ivoir2',4)
    v.r([(-26,-15),(-14,-23),(2,-17)],9,4,r,3,3,1);oeilb(v,-13,-11,4.6,3.8,'braise',r);v.f([(8,-28),(10,-48),(25,-55),(31,-37),(24,-22)],r,8,amb=2.9);v.f([(14,-31),(16,-43),(24,-48),(26,-35)],'soie',5,cont=0,amb=1.6)
def calydonian_boar(v):
    fond(v,'rouges');v.T=(82,96,1.06,0);sanglier(v,'cuivre');v.T=None;v.l([(150,24),(126,62)],R['bois2'][5],2.4,False);[v.r([(148-4*i,27+6*i),(156-4*i,22+6*i)],4,1,'neige',4) for i in range(3)]
def asclepius(v):
    fond(v,'blanc');baton(v,26,18,'bois2',3.6);v.d(26,18,6,'bois2',2.8);corps(v,[(24,170),(39,152),(14,130),(38,108),(15,86),(35,66),(28,50),(20,44)],10,7.4,'ecaille','ivoir2',1,3.2);v.T=(23,44,.38,.1);drakon(v,'ecaille','ecaille',.3,0,'or',barbe_=0)
    v.T=(98,80,1,0);[nappe(v,'miel',[(e*22,-22),(e*33,-6)],[(e*24,46),(e*46,48)],4,11,4,1.3,2,3.6-.4*(e>0)) for e in(-1,1)];visage(v,'hale','bleu','miel',0,masc=1,joue=0,epais=1.4,sourcil=-.7,lourd=.7,sourire=.8,larg=1);barbe(v,'miel',0,9,'ondes')
    v.f([(-36,-6),(-34,-34),(-14,-54),(14,-54),(34,-34),(36,-6),(28,-18),(10,-32),(0,-35),(-10,-32),(-28,-18)],'miel',14,amb=1.6)
    for e in(-1,1): [v.r([(e*2,-52+5*i),(e*(20+1.4*i),-50+7*i),(e*(29-.6*i),-32+7*i),(e*(34-1.4*i),-12+4*i)],10,5,'miel',3.8-.25*i-.3*(e>0),3,2) for i in range(4)]
    v.r([(-34,-20),(-18,-35),(0,-39),(18,-35),(34,-20)],5.4,5.4,'orr',3.4,ventre=0);v.T=None;buste(v,'himation','lin2',r2='olive',cx=98,y=136)
def hygieia(v):
    fond(v,'noires');v.T=(98,78,1,0);nuque(v,'miel','court',1);visage(v,'ivoire','mer','miel',1,joue=1,sourire=1.2,lourd=.3,levres=.88,oeil=1.04,menton=-1);chignon(v,'miel',1);v.r([(2,-54),(10,-62),(24,-58),(28,-46)],14,10,'miel',3.8,1,2);bandeau(v,'neige',1,4.4);v.T=None;buste(v,'himation','lin2',r2='mer2',cx=96,y=133)
    corps(v,[(170,150),(146,130),(118,152),(86,164),(54,152),(48,122),(38,100)],13,10,'laurier','ivoir2',1,3.6);v.f([(4,126),(46,126),(40,140),(30,146),(20,146),(9,140)],'orr',11,amb=2.6);v.pose(((XX-25)/20)**2+((YY-126)/4)**2<1,'mer2',4.4,1);v.r([(24,146),(26,158)],7,7,'orr',3,ventre=0);v.f([(12,157),(38,157),(42,164),(8,164)],'orr',5,False,amb=2.8);v.T=(40,102,.5,-.55);drakon(v,'laurier','laurier',.3,0,'or',barbe_=0)
def pygmalion(v):
    fond(v,'vin')
    def statue(w): w.T=(131,80,.84,0);profil(w,'marbre2','blanc','marbre3',masc=0,joue=0,nez=(-1.4,-.4),oeil=1,vide=1,rouge='marbre3',sourcil=-.3,lourd=1);chignon(w,'marbre3',2,1);bandeau(w,'marbre3',2,4);w.T=None;buste(w,'chiton','marbre3','marbre3',cx=130,y=126,l=.86)
    poser(v,statue);v.T=(131,84,.86,0);nuque(v,'chatain');profil(v,'hale','brun','chatain',masc=1,nez=(.4,.4),epais=1.2,sourcil=-1,oeil=1.05,maigre=.3);barbe(v,'chatain',2,-5);toupet(v,'chatain',2,6);v.r([(-40,-24),(-20,-29),(6,-26),(33,-6)],5,5,'azur',3.4,ventre=0);v.T=None;buste(v,'chlamyde','azur','bronze2',cx=126,y=133,l=.9)
    v.T=(80,160,.9,.55);v.f([(-2.6,-30),(2.6,-30),(3,-8),(-3,-8)],'argentt',3,False,amb=3);v.f([(-3.6,-8),(3.6,-8),(4,18),(-4,18)],'bois2',4,False,amb=2.8);v.T=None;main(v,84,165,'hale',.9);etoile(v,66,30,8)
R['marbre3']=hx(Q+' 8c7a70 b0a090 ccbeae e2d8c8 f4eee2 ffffff')
def admetus(v):
    fond(v,'noires');v.T=(90,70,.96,0);nuque(v,'blond','court',1);visage(v,'hale','brun','blond',1,masc=1,joue=0,epais=1.2,sourcil=-.4,sourire=.8,lourd=.4,larg=1);barbe(v,'blond',1,-10);toupet(v,'blond',1,6);laurier(v,'orr',1,12,8);v.T=None;buste(v,'chlamyde','carmin',cx=88,y=124)
    v.T=(38,154,.52,0);sanglier(v,'terre2');v.T=None
    def fauve(w):
        w.T=(32,150,.5,0)
        for i in range(16): a=-2.5+i*.3;w.r([(20+16*math.cos(a),4+18*math.sin(a)),(20+34*math.cos(a),4+36*math.sin(a)),(26+48*math.cos(a+.15),10+50*math.sin(a+.15))],19,3,'roux2',3.3-.05*i,1,1)
        w.f([(-6,-22),(12,-28),(26,-14),(26,12),(12,30),(-14,34),(-34,30),(-42,18),(-40,4),(-24,-6)],'lion2',18,amb=2.8);w.f([(-43,2),(-34,-2),(-30,6),(-38,12)],'taureau',4,amb=2.4);w.l([(-38,14),(-28,22),(-12,20)],R['lion2'][1],2);w.f([(6,-26),(8,-40),(22,-42),(26,-26)],'lion2',7,amb=3);w.r([(-20,-8),(-10,-14),(4,-9)],7,3,'lion2',3.4,3);oeilb(w,-10,-4,4.4,3.4,'or','lion2');[w.d(-30+5*i,13+i,1,'taureau',2,0) for i in range(3)]
        w.r([(-26,24),(-22,38),(-12,46)],14,4,'roux2',3.2,1,1)
    w=Vase(v.ferme);fauve(w);m=w.a[:,::-1];v.c[m]=w.c[:,::-1][m]
def ceyx(v):
    fond(v,'mer');v.f([(18,60),(25,56),(30,172),(20,172)],'bois2',4,False,amb=2.8);v.f([(18,60),(16,50),(20,53),(22,45),(25,56)],'bois2',2,False,amb=3.6);v.r([(4,78),(24,72),(48,60)],5,4,'bois2',3,ventre=0);v.f([(6,80),(24,75),(46,64),(43,84),(48,102),(38,96),(34,112),(26,98),(18,116),(14,98),(5,106),(8,92)],'lin2',9,False,amb=2.8);[v.pli([(10+9*i,80-3*i),(12+9*i,96-2*i)],'lin2',1.2,1.4) for i in range(4)]
    v.T=(108,80,1,0);nuque(v,'roux2');profil(v,'rosee','bleu','miel',masc=1,nez=(.2,-.2),epais=1.2,sourcil=-1.1,joue=.3,lourd=.4,maigre=.2);barbe(v,'miel',2,0,'ondes');toupet(v,'miel',2,6.6);nappe(v,'miel',[(16,12),(32,4)],[(10,56),(44,54)],4,10,3.6,1.5)
    v.f([(-43,-22),(-46,-40),(-34,-34),(-28,-50),(-18,-36),(-6,-50),(0,-33),(16,-40),(18,-22),(34,-16),(33,-3),(20,-14),(2,-24),(-22,-27)],'argentt',7,False,amb=2.8);[v.d(x,y,2.3,'azur',3.4) for x,y in((-34,-28),(-16,-31),(2,-28),(18,-18))];v.T=None;buste(v,'chlamyde','azur','argentt',cx=104,y=131);etoile(v,40,32,12)
    for i in range(6): u=-6+i*34;v.f([(u-24,176),(u-22,162),(u-8,151),(u+6,152),(u+10,160),(u+3,163),(u-1,158),(u-4,166),(u+16,173),(u+16,178)],'vagues',10,amb=2.7);v.r([(u-19,161),(u-7,153),(u+5,154)],2.6,1.4,'neige',5,0)
D_=set('leto antigone icarus ceyx sphinx'.split())-{'sphinx'} # regardent a droite
AVEUGLES={'chaos','oedipus'}
T={i:(globals()[i.replace('-','_')],int(i in D_)) for i in 'chaos oceanus atlas leto eros moirai python hydra sphinx jason orpheus andromeda icarus oedipus penelope cadmus antigone creon clytemnestra enceladus atalanta calydonian-boar asclepius hygieia pygmalion admetus ceyx'.split()}
if __name__=='__main__':
    sortir(T,seul=sys.argv[1:])
    for i in AVEUGLES:
        p=f'{OUT}/clins/{i}.webp'
        if os.path.exists(p): os.remove(p)
