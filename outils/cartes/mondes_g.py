from iles import *
from geo import ech as echant
MA,TU='efe6d2','c4683f'
def bosse(x,z,r): return np.exp(-((XX-x)**2+(ZZ-z)**2)/(r*r))
def temple(i,x,z,L,l,h=16,ang=0,ct=TU,em=None,b=3):
    i.plat(x,z,max(L,l)*.75); i.hall(x,z,L+12,l+12,b,0,ang,'d8cdb4','e4dac4'); i.hall(x,z,L,l,h,l*.30,ang,MA,ct,em=em,col=True)
def olympus():
    i=Ile(111,.43,.10,150); i.roche=(1.15,1.12,1.10); h=16+175*monts(121,170)*(.35+1.0*bosse(500,740,200)+.7*bosse(270,600,120)+.7*bosse(740,600,120)); h=h*bord_(i,40)+3
    i.sol(h,[(0,'cfc6b0'),(25,'94a062'),(60,'8c8a66'),(100,'aca08c'),(135,'f4f2ee')]); i.roc('98886f')
    for x,z,r in((500,440,150),(320,360,80),(690,360,80),(500,230,70)): i.plat(x,z,r)
    dor='e8c05a'
    temple(i,500,470,170,88,34,0,dor,(.25,.17,.03),6); 
    for a,(ct,L) in enumerate([(TU,66),(dor,60),(TU,60),('7fa0b8',66),(TU,60),(dor,60),(TU,66),('9fb58a',60),(TU,60),(TU,60)]):
        an=math.radians(198+a*16); x,z=500+300*math.cos(an)*.98,520+270*math.sin(an)*1.05
        if 0<x<N and 0<z<N and i.d[int(z),int(x)]>40: temple(i,x,z,L,34,15,(math.degrees(an)+90)%180 if a not in(4,5) else 0,ct)
    # forge d'Héphaïstos, avec le feu
    x,z=770,540; i.plat(x,z,44); i.hall(x,z,70,46,24,14,-20,'8a5a3c','6f4a3a'); i.tour(x+26,z+12,8,58,0,'6f4a3a'); i.e[np.hypot(XX-x-26,ZZ-z-12)<5]=(1.6,.7,.15)
    # portes des Heures
    for dx in(-34,34): i.tour(500+dx,205,12,62,20,MA,dor)
    d=np.hypot(XX-500,ZZ-330); i.eau(d<20,'8fd0dc',vague=.1); i.mur(500,330,24,6,6,MA,crenel=False)
    i.foret((i.d>14)&(i.pente<1)&(i.h<60)&(d>60),420,'6f8a45',(3,5),(12,24)); i.foret((i.d>14)&(i.pente<.8)&(i.h<45)&(d>60),160,'9aa86a',(4,6),(8,11),True)
    i.lieux=dict(zeus=(500,470,60),forge=(770,540,30),portes=(500,205,60),muses=(320,360,20)); return i
def bord_(i,l): return ss(0,l,i.d)
def terre():
    i=Ile(131,.48,.006,190); i.roche=(.52,.40,.29); a=np.load('med.npz'); LON,LAT=23.6,38.2; k=20.5/N  # degrés de longitude par case
    lon=LON+(XX-C)*k; lat=LAT+(ZZ-C)*k*math.cos(math.radians(LAT)); e=echant(a['M'],a['x'],a['y'],lon,lat,int(a['z']),4.5)
    d=np.hypot(XX-C,ZZ-C)/N; oc=ss(.405,.418,d); t=(e>1)&(d<.412); lab,n=nd.label(t); tt=nd.sum(t,lab,range(n+1)); t&=(tt>5)[lab]
    h=np.where(t,3+np.clip(e,0,4000)**.70*.088,0); i.sol(h,[(0,'d9c083'),(6,'b9ac66'),(11,'9c9a55'),(17,'a88a52'),(24,'9a7a55'),(29,'cfc4b2')]); i.roc('8f6c48',.8,1.8)
    di=nd.distance_transform_edt(~t); i.eau(~t,'3f8fa3',0,.45); i.peint(np.exp(-di/5)*(~t),'9fd6cf',.75); i.peint(ss(15,60,di)*(~t)*(1-oc),'256b87',.6)
    # fleuve Océan : courant en spirale tout autour
    an=np.arctan2(ZZ-C,XX-C); co=.5+.5*np.sin(an*26+d*420+1.6*bruit(N,N,50,3,132)); i.peint(oc,'1f4f7c',.92); i.peint(oc*ss(.72,1,co),'bfe3ea',.55); an_=np.abs(d-.411)<.0035; i.peint(an_,'efe0b0',.9); i.h[an_]=5; i.w[an_]=0
    i.foret(t&(i.pente<1.3)&(h>4)&(h<22)&(bruit(N,N,60,3,133)>-.4),2600,'5f7a3a',(1.8,3),(5,9),True)
    def p(lo,la): return int(C+(lo-LON)/k),int(C+(la-LAT)/(k*math.cos(math.radians(LAT))))
    i.lieux={}
    for n,lo,la,s,ct in(('delphi',22.5,38.48,22,TU),('athens',23.73,37.97,26,TU),('crete',25.1,35.28,26,TU),('troy',26.24,39.95,24,'9a8a70'),('ithaca',20.75,38.42,14,TU),('sparta',22.42,37.07,16,TU),('thebes',23.3,38.33,14,TU)):
        x,z=p(lo,la); b=i.h[z-3:z+4,x-3:x+4].max(); i.h[z-9:z+10,x-12:x+13]=np.where(t[z-9:z+10,x-12:x+13],b,i.h[z-9:z+10,x-12:x+13]); i.hall(x,z,s,s*.55,8,4,0,MA,ct,col=True); i.lieux[n]=(x,z,6)
    x,z=p(22.35,40.08); g=26*np.clip(1-np.hypot(XX-x,ZZ-z)/22,0,1); i.h+=(g).astype(np.float32); i.peint(g>12,'ffffff'); i.lieux['mont']=(x,z,6); i.lieux['atlas']=(90,500,10); i.lieux['helios']=(910,500,10); i.lieux['ocean']=(500,60,0); return i
def enfers():
    i=Ile(141,.47,.10,190); i.roche=(.30,.24,.27); S=N/1600; X,Z=XX/S,ZZ/S; b=lambda e,s,o=4:bruit(N,N,e*S,o,s)
    B=lambda x,z,r:np.exp(-((X-x)**2+(Z-z)**2)/(r*r))
    h=22+120*monts(151,200*S)*(.18+1.1*B(800,1370,330)+.8*B(330,1130,190)+.7*B(1250,1230,170))+6*b(90,152); h=h*bord_(i,45)+5
    i.sol(h,[(0,'4a4450'),(30,'5b5560'),(70,'6d6470'),(130,'8d8490')]); i.roc('3b3542')
    asp=B(780,640,330)*ss(1.0,.4,i.pente); i.peint(asp,'7d8272',.55)
    el=ss(.42,.72,B(1190,655,165)+.08*b(80,153)); i.h=(i.h*(1-el)+ (26+5*b(60,154))*el).astype(np.float32); i.peint(el,'7fae4a',.95); i.e=(el[...,None]*np.array([.10,.085,.02])).astype(np.float32)
    m3,fl=b(120,162),b(34,163)
    def riv(d,l,c,em=None,niv=9):
        l=l*np.clip(1+.38*m3,.6,1.5)
        k=(d<l)&(i.d>1); i.h=np.where((d<l+16),np.minimum(i.h,niv+np.clip(d-l,0,20)*1.4),i.h).astype(np.float32); i.h=np.where(i.m>0,i.h,0); i.eau(k,c,niv,.4); i.peint(ss(l+20,l,d)*(1-k),'17141c',.65); i.peint(k*ss(.35,.9,np.abs(np.sin(d*.55+5*fl))),np.array(hx(c))*1.7,.30); i.peint(k*ss(.45,1.,d/l),np.array(hx(c))*2.1,.35); i.e=np.where((d<l+16)[...,None]&~k[...,None],i.e*.3,i.e).astype(np.float32)
        if em is not None: i.e+=(ss(l+10,l-6,d)[...,None]*np.array(em)*(1+.3*b(16,170))[...,None]).astype(np.float32)
    dro=(X,Z); X,Z=X+26*b(170,170)+9*b(60,171),Z+26*b(170,172)+9*b(60,173)
    R=np.hypot((X-800),(Z-800)*1.0); styx=np.abs(R-560-30*np.sin(np.arctan2(Z-800,X-800)*5+1))
    ach=np.abs(X-(395+60*np.sin(Z/140)))+np.where(Z>1130,(Z-1130),0); coc=np.abs(Z-(395+40*np.sin(X/110)))+np.where(X>960,X-960,0)+np.where(X<400,400-X,0)
    phl=np.abs(X-(965+45*np.sin(Z/120+.5)))+np.where(Z>1010,Z-1010,0)+np.where(Z<250,0,0); let=np.abs(Z-(880+35*np.sin(X/90)))+np.where(X<985,985-X,0)+np.where(np.hypot(X-800,Z-800)>560,400,0)
    riv(coc,15,'5d7480',(.02,.05,.06)); ach=ach+np.where(np.hypot(X-800,Z-800)>575,400,0); riv(ach,24,'2c4a48',(.01,.045,.04)); riv(let,17,'cfd6ea',(.12,.13,.17)); riv(styx,29,'101a30',(.0,.018,.05)); 
    riv(phl,17,'401005',(1.15,.30,.03)); cr=ss(.10,.42,np.abs(b(26,175,3))+.10*b(9,176)); i.e*=np.where(phl<27,.22+.9*cr,1)[...,None].astype(np.float32); X,Z=dro; i.w[(phl<17)]=0
    P=lambda x,z:(int(x*S),int(z*S)); q=lambda v:v*S
    # palais d'Hadès et de Perséphone
    x,z=P(760,985); i.plat(x,z,q(150)); i.mur(x,z,q(135),q(13),q(38),'55505e',ouv=-90); i.hall(x,z+q(14),q(180),q(84),q(42),q(26),0,'8a8398','3e3a4a',em=(.30,.16,.42),col=True); i.hall(x,z+q(14),q(60),q(120),q(34),q(30),0,'8a8398','4a4458',col=True)
    for a in range(-60,260,40): i.tour(x+q(135)*math.cos(math.radians(a)),z+q(135)*math.sin(math.radians(a)),q(13),q(62),q(20),'55505e','2f2c3a',em=(.35,.15,.5))
    # porte et Cerbère
    x,z=P(560,700); i.plat(x,z,q(50)); 
    for d in(-30,30): i.tour(x,z+q(d),q(13),q(70),0,'7a7484')
    # les juges
    x,z=P(815,620); i.plat(x,z,q(50)); i.mur(x,z,q(44),q(8),q(7),'a59fae',ouv=180,crenel=False)
    for a in(60,90,120): i.tour(x+q(30)*math.cos(math.radians(a)),z+q(30)*math.sin(math.radians(a)),q(7),q(24),0,'d9d2c2')
    # Élysée
    for x_,z_ in((1185,735),(1245,630),(1130,600)): x,z=P(x_,z_); i.plat(x,z,q(36)); i.hall(x,z,q(62),q(34),q(20),q(11),10,'f3ead6','e8c05a',em=(.25,.18,.04),col=True)
    n=int(900*S); i.foret((el>.7)&(i.w<.5),n,'6f9a3a',(4*S+1,7*S+1),(11,18),True); i.foret((el>.7)&(i.w<.5),n//3,'e6c65a',(3*S+1,6*S+1),(9,14),True)
    i.foret((asp>.25)&(i.w<.5)&(el<.2),n,'5d6358',(2.5,4),(10,20)); 
    rr=i.r; 
    for k in range(700):  # asphodèles et âmes
        x,z=P(*rr.normal((700,620),(170,160)))
        if 2<x<N-3 and 2<z<N-3 and i.m[z,x] and i.w[z,x]<1 and el[z,x]<.2: i.e[z-1:z+2,x-1:x+2]=(.42,.50,.55) if k%4 else (.75,.75,.6)
    x,z=P(395,560); 
    i.lieux=dict(hades=(*P(760,985),70),porte=(*P(560,700),60),juges=(*P(815,620),20),asphodel=(*P(740,520),10),elysium=(*P(1190,655),25),styx=(*P(800,240),0),acheron=(*P(395,620),0),cocyte=(*P(640,395),0),phlegethon=(*P(955,430),0),lethe=(*P(1130,890),0),orphee=(*P(300,980),20)); return i
def tartare():
    i=Ile(161,.43,.10,300); i.roche=(.20,.14,.15); d=np.hypot(XX-C,ZZ-C); h=30+110*monts(171,130)*ss(150,330,d); h=h*bord_(i,30)+5; i.sol(h,[(0,'2c2324'),(60,'3b2f2f'),(130,'574646')]); i.roc('211a1b')
    p=ss(215,60,d); i.h=np.where(d<215,i.h*(1-p)-p*150,i.h).astype(np.float32); i.h=np.maximum(i.h,-i.u*.8); i.peint(p,'0a0608',.95); i.e=(ss(150,40,d)[...,None]*np.array([.16,.03,.06])).astype(np.float32)
    i.mur(500,500,235,20,58,'a8743a',ouv=None); 
    for a in range(0,360,36): i.tour(500+235*math.cos(math.radians(a)),500+235*math.sin(math.radians(a)),17,86,22,'9a6a35','c98f45',em=(.5,.25,.05))
    for dx in(-26,26): i.tour(500+dx,268,15,104,26,'b98242','e0aa58',em=(.6,.3,.06))
    v=np.abs(bruit(N,N,120,3,172)); f=ss(.06,0,v)*(d>262)*(i.d>8); i.e+=(f[...,None]*np.array([1.3,.4,.06])).astype(np.float32); i.peint(f,'401005')
    s=70*np.clip(1-np.hypot(XX-240,ZZ-330)/75,0,1); i.h+=s.astype(np.float32); q=np.hypot(XX-255,ZZ-318); i.h=np.where(q<13,i.h+22*np.sqrt(np.clip(1-(q/13)**2,0,1)),i.h).astype(np.float32); i.peint(q<13,'b5aca0')
    g=np.hypot(XX-760,ZZ-330); i.plat(760,330,40); i.eau(g<30,'3f7f8c',vague=.1); i.arbre(792,350,14,34,np.array(hx('6f8a3a')),True)
    i.lieux=dict(tartarus=(500,268,90),sisyphe=(250,325,30),tantale=(760,330,6),titans=(500,500,20)); return i
TOUS=dict(olympus=olympus,terre=terre,enfers=enfers,tartare=tartare)
LUM=dict(olympus=dict(amb=(.50,.52,.60),sunc=(1.10,.98,.76)),enfers=dict(amb=(.44,.44,.58),sunc=(.62,.62,.72)),tartare=dict(amb=(.46,.34,.36),sunc=(.70,.50,.42)))
if __name__=='__main__':
    import sys,pickle
    n=sys.argv[1]; W=int(sys.argv[2]); i=TOUS[n](); o=i.rend(W,**LUM.get(n,{})); a=np.dstack([np.clip(o[...,:3],0,None),o[...,3]]).astype(np.float32); np.save(f'ile_{n}.npy',a)
    pickle.dump({k:i.proj(x,z,d) for k,(x,z,d) in i.lieux.items()},open(f'ile_{n}.pkl','wb')); print(n,a.shape)
