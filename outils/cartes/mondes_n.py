from iles import *
def bosse(x,z,r): return np.exp(-((XX-x)**2+(ZZ-z)**2)/(r*r))
def bord(i,l=60): return ss(0,l,i.d)
def asgard():
    i=Ile(11,.42,.07,230); i.roche=(.50,.42,.34)
    h=14+monts(20,170)*150*(bosse(500,760,210)+.8*bosse(300,650,130)+.8*bosse(710,660,130))+6*bruit(N,N,60,4,3)+10
    i.sol(h*bord(i,30)+4,[(0,'8d9a52'),(25,'7f9450'),(60,'9a8d63'),(100,'b7a98c'),(135,'fffdf6')]); i.roc('a08d72')
    riv=np.abs(XX-(560+40*np.sin(ZZ/70)))<8+4*np.sin(ZZ/40); i.eau(riv&(ZZ<620)&(ZZ>40),'5aa0b5',vague=.3)
    for x,z,r in((500,470,120),(330,380,60),(690,400,70),(500,250,70),(700,560,45),(290,520,45)): i.plat(x,z,r)
    dore=('d9a441','f0c65a')
    i.hall(500,480,190,64,30,44,0,'b98a35','f3c74e',em=(.35,.22,.02)); i.hall(500,480,50,120,26,40,0,'b98a35','ecbb45')   # Valhalla
    i.tour(420,520,11,62,26,'c9a45a','f0c65a'); i.tour(580,520,11,62,26,'c9a45a','f0c65a')
    i.hall(325,385,96,40,18,28,20,'7b5232','c98d3a'); i.hall(690,405,104,44,20,30,-18,'8a8f98','c9d2da'); i.hall(705,560,60,28,14,20,30,'7b5232','d6b04c'); i.hall(290,525,58,28,14,20,-25,'5c6f86','8fb0c4'); i.hall(610,320,54,26,12,18,10,'7b5232','b9772f'); i.hall(410,300,54,26,12,18,-12,'7b5232','cf9b3e')
    i.tour(500,640,13,95,30,'d8cfb8','f0c65a',em=(.5,.4,.12))  # Hlidskjalf
    i.mur(500,440,325,9,26,'b9ab8e',ouv=-90)
    for a in range(-80,280,30): i.tour(500+325*math.cos(math.radians(a)),440+325*math.sin(math.radians(a)),11,42,16,'b9ab8e','c98d3a')
    lib=(np.hypot(XX-500,ZZ-440)<300)&(i.pente<.9)&(i.h<60); i.foret(lib&(bruit(N,N,60,3,5)>.3),260,'6f8f3c',(4,7),(9,14),True); i.foret((i.d>12)&(np.hypot(XX-500,ZZ-440)>345),320,'5d7d3a',(4,6),(11,17),True)
    i.lieux=dict(valhalla=(500,480,70),hlidskjalf=(500,640,120),bilskirnir=(690,405,40),fensalir=(290,525,30),glitnir=(705,560,30),himinbjorg=(500,130,30),idunn=(410,300,20),urd=(345,215,8))
    i.plat(500,130,40); i.hall(500,130,52,28,16,22,0,'d8cfb8','bcd6e6'); d=np.hypot(XX-345,ZZ-215); i.plat(345,215,30); i.eau(d<17,'bfe9ee',vague=.1); i.mur(345,215,20,5,5,'e8e2d2',crenel=False); i.e[d<17]=(.12,.2,.22)
    return i
def vanaheim():
    i=Ile(21,.42,.10,200); i.roche=(.44,.38,.30); h=16+26*bruit(N,N,130,5,31)+55*monts(32,190)*bosse(480,740,190)+10; h=np.clip(h,3,None)*bord(i,45)+3
    i.sol(h,[(0,'d9c68a'),(8,'b9b661'),(22,'7fa045'),(50,'5f8a3f'),(90,'8b8c66')]); i.eau((h<11.5)&(i.d>14),'4f9fb0',11)
    f=ss(-.1,.1,np.sin((XX*.8+ZZ*.6)/9))*(bruit(N,N,80,2,33)>.35)*(i.w<.5)*(i.pente<.5); i.peint(f,'d9b649',.75)
    i.foret((bruit(N,N,70,3,34)>-.1)&(i.d>14)&(f<.1),900,'4f8136',(4,8),(11,19),True); i.foret((i.d>14)&(f<.1),130,'d58aa0',(4,6),(9,13),True)
    for x,z,a in((500,430,10),(560,380,-20),(430,380,40),(610,470,60)): i.plat(x,z,34); i.hall(x,z,58,26,12,20,a,'7a5a36','a8843f')
    i.lieux=dict(noatun=(430,380,20),folkvang=(560,380,20)); return i
def alfheim():
    i=Ile(31,.41,.10,240); i.roche=(.62,.60,.66); h=20+95*monts(41,150)*(bosse(500,690,220)+.5*bosse(720,480,120))+8*bruit(N,N,70,4,42); h=h*bord(i,30)+4
    i.sol(h,[(0,'c8d8a8'),(30,'a9cf9f'),(60,'c3d6d0'),(110,'ffffff')]); i.roc('cfcbe0')
    d=np.hypot((XX-450)*.8,ZZ-430)+14*bruit(N,N,60,3,43); i.eau(d<80,'9fe3e6',14,.2); i.e[(d<80)&(i.m>0)]=(.06,.13,.14)
    i.foret((i.d>14)&(d>92)&(i.pente<1.2),620,'e8d9f2',(4,8),(14,24),True,.08); i.foret((i.d>14)&(d>92)&(i.pente<1.2),260,'f3d978',(4,7),(13,20),True,.08)
    for x,z,h_,r in((600,520,120,15),(640,470,85,12),(560,570,95,12),(330,330,60,11),(300,560,75,11)): i.plat(x,z,24); i.tour(x,z,r,h_,h_*.42,'f4f0fa','cfe6f2',em=(.35,.35,.4))
    for k in range(70):
        x,z=i.r.integers(150,850,2); 
        if i.m[z,x] and i.w[z,x]<1: i.e[z-1:z+2,x-1:x+2]=(1.2,1.1,.6)
    i.lieux=dict(palais=(600,520,130)); return i
def midgard():
    i=Ile(41,.47,.015,170); i.roche=(.33,.36,.40); d=np.hypot(XX-C,ZZ-C)/N; b=bruit(N,N,150,6,51); t=.300-d+.075*b
    mt=monts(52,140)*(.4+.9*ss(-.3,.9,bruit(N,N,220,2,53))); h=np.where(t>0,3+np.clip(t,0,.08)*170+115*mt*ss(.02,.14,t),0)
    i.sol(h,[(0,'d8c48c'),(5,'8f9d55'),(25,'6f8f47'),(55,'7f8357'),(85,'928a7c'),(112,'f6f8fa')]); i.roc('84796a')
    ot=.0; an=(d>.452); i.eau((t<=0),'2f6f8c',0,.5); i.peint(np.exp(-((t+.008)/.006)**2)*(t<0),'a9d5d6',.7); i.peint(ss(-.02,-.16,t)*(t<0),'1d4d6c',.6)
    i.foret((t>.03)&(i.pente<1.1)&(bruit(N,N,60,3,54)>-.05),1500,'3f6b35',(3.2,5),(11,18))
    # mur de Midgard (les sourcils d'Ymir) et Jormungand
    bd=np.abs(t-.016)<.0045; i.h=np.where(bd,i.h+9,i.h).astype(np.float32); i.peint(bd,'a58d62')
    a=np.arctan2(ZZ-C,XX-C); rr=N*(.418+.013*np.sin(a*11)); q=np.abs(np.hypot(XX-C,ZZ-C)-rr); ec=(a+np.pi)/(2*np.pi); ep=17*np.clip(ec*7,.25,1); k=(q<ep); ss_h=np.sqrt(np.clip(1-(q/ep)**2,0,1))*ep*(.9+.55*np.sin(a*22)); i.h=np.where(k,np.maximum(i.h,ss_h),i.h).astype(np.float32); i.w[k]=0
    ecail=.8+.28*np.sin(a*330)*np.sin((np.hypot(XX-C,ZZ-C)-rr)*.75); i.c=np.where(k[...,None],np.array(hx('4d7a58'))*ecail[...,None]+np.array([.18,.16,.03])*np.clip(1-q/ep*1.6,0,1)[...,None],i.c)
    x,z=C-rr[500,40]+4,C; d2=np.hypot((XX-80)*1.,(ZZ-478)*.62); k=d2<27; i.h=np.where(k,np.maximum(i.h,np.sqrt(np.clip(1-(d2/27)**2,0,1))*34),i.h).astype(np.float32); i.peint(k,'4c9068'); i.w[k]=0
    for ex in(70,92): e=np.hypot(XX-ex,ZZ-462)<3.4; i.c[e]=(1,.8,.2); i.e[e]=(1.3,.8,.1)
    for x,z,a_ in((470,420,15),(520,400,-30),(500,455,70),(640,520,10),(380,560,40),(420,300,0),(600,340,-20)):
        if t[z,x]>.03: i.plat(x,z,26); i.hall(x,z,40,18,9,14,a_,'5f4227','8a6a3a')
    i.lieux=dict(village=(500,420,20),serpent=(80,478,30),mer=(500,95,0)); return i
def jotunheim():
    i=Ile(51,.43,.11,280); i.roche=(.40,.42,.47); m=monts(61,185); h=18+230*m*(.35+.9*bosse(520,700,240)+.6*bosse(300,520,130)); h=h*bord(i,30)+4
    i.sol(h,[(0,'6d7362'),(40,'7b7d78'),(75,'8b8f96'),(105,'dfe6ee'),(200,'ffffff')]); i.peint(ss(.9,.3,i.pente)*ss(48,95,i.h),'f3f7fb'); i.roc('656a74',.9,1.8)
    for x,z,r in((620,370,105),(300,330,50),(735,620,40),(450,250,40)): i.plat(x,z,r)
    i.mur(620,370,92,14,46,'70747d',ouv=-90); i.hall(620,380,96,52,38,34,0,'5b5f68','86909c'); 
    for a in(0,60,120,180,240,300): i.tour(620+92*math.cos(math.radians(a)),370+92*math.sin(math.radians(a)),14,66,22,'6b6f78','8d98a6')
    i.hall(735,620,70,34,24,26,20,'5f6b7a','b9cbd8')
    d=np.hypot(XX-300,ZZ-330)+4*bruit(N,N,20,2,62); i.eau(d<26,'2f7f9c',vague=.1); i.mur(300,330,31,7,7,'8b8f96',crenel=False); i.e[d<26]=(.03,.16,.22)
    i.foret((bosse(450,215,120)>.35)&(i.d>12)&(i.pente<1.1),300,'4b545c',(3.5,5.5),(16,30)); i.foret((i.d>12)&(i.h<70)&(i.pente<1),240,'39503f',(3.5,5),(13,22))
    i.lieux=dict(utgard=(620,370,60),thrymheim=(735,620,40),mimir=(300,330,10),jarnvid=(450,215,25)); return i
def svart():
    i=Ile(61,.40,.12,300); i.roche=(.30,.25,.24); h=15+150*monts(71,130)*(.4+.8*bosse(500,650,250)); h=h*bord(i,30)+5; i.sol(h,[(0,'4a3f39'),(50,'5b4d45'),(110,'77675c'),(160,'8f8175')]); i.roc('3d332f')
    for x,z,r in((500,330,70),(340,420,45),(660,430,45),(420,215,32),(610,240,35)):
        i.plat(x,z,r*1.1); d=np.hypot(XX-x,ZZ-z)/r+.15*bruit(N,N,25,3,72); k=d<.8; i.h=np.where(k,i.h-34*ss(.8,.35,d),i.h).astype(np.float32); g=ss(.8,.2,d); i.e+=(g[...,None]*np.array([1.15,.42,.07])*(1+.35*bruit(N,N,10,2,73))[...,None]).astype(np.float32)*.95
    v=np.abs(bruit(N,N,90,2,74)); fi=ss(.05,0,v)*(i.pente<1.5)*(i.d>20); i.e+=fi[...,None]*np.array([.75,.28,.05],np.float32)*.55; i.peint(fi,'2a1c14')
    for x,z in((445,390),(560,390),(600,330),(400,330)): i.plat(x,z,18); i.tour(x,z,9,34,0,'5b4a40'); i.e[np.hypot(XX-x,ZZ-z)<5]=(1.4,.6,.15)
    for k in range(60):
        x,z=i.r.integers(150,850,2)
        if i.m[z,x] and i.d[z,x]>10: q=np.hypot(XX-x,ZZ-z)<i.r.uniform(2,4.5); i.h[q]+=6; i.c[q]=[(.25,.75,.9),(.95,.75,.25),(.75,.3,.8)][k%3]; i.e[q]=np.array([(.05,.3,.4),(.4,.25,.03),(.3,.06,.35)][k%3])
    i.lieux=dict(forges=(500,330,30)); return i
def niflheim():
    i=Ile(71,.42,.12,290); i.roche=(.50,.62,.74); h=14+165*monts(81,120,1.2)*(.3+.9*bosse(560,680,230)); h=h*bord(i,25)+5; i.sol(h,[(0,'a9c4d4'),(30,'cfe0ea'),(80,'e9f3f8'),(140,'ffffff')]); i.roc('7ea6c2',.7,1.5)
    d=np.hypot(XX-430,ZZ-350)+10*bruit(N,N,40,3,82); i.plat(430,350,80); i.eau(d<56,'1d4a66',i.h[350,430]-6,.5); i.e[d<56]=(.0,.05,.09)
    for k in range(11):
        a=2*math.pi*k/11+.2; u=(XX-430)*math.cos(a)+(ZZ-350)*math.sin(a); v=-(XX-430)*math.sin(a)+(ZZ-350)*math.cos(a)+14*np.sin(u/38+k); r=(np.abs(v)<4.2)&(u>45)&(i.pente<1.6); i.eau(r,'4d90b4',vague=.2)
    for k in range(120):
        x,z=i.r.integers(120,880,2)
        if i.m[z,x] and i.d[z,x]>10 and i.w[z,x]<1: i.arbre(x,z,i.r.uniform(3,7),i.r.uniform(14,48),np.array([.68,.86,.97])*i.r.uniform(.85,1.1))
    i.lieux=dict(hvergelmir=(430,350,5),elivagar=(560,480,10)); return i
def muspel():
    i=Ile(81,.42,.11,290); i.roche=(.27,.19,.18); d=np.hypot(XX-560,ZZ-640); vol=170*np.clip(1-d/260,0,1)**1.5; vol=np.where(d<34,vol[640-34,560]-30,vol); h=14+80*monts(91,130)+vol; h=h*bord(i,30)+5; i.sol(h,[(0,'2b2322'),(60,'3a2d2a'),(150,'574440')]); i.roc('231b1b')
    v=np.abs(bruit(N,N,150,4,92)); lv=ss(.10,.03,v)*(i.d>8)*(i.pente<1.6); g=np.maximum(lv,ss(38,28,d)); g=np.maximum(g,ss(.03,.0,v)); i.h-=(6*g).astype(np.float32)
    i.e=(g[...,None]*np.array([1.5,.50,.07])*(1+.35*bruit(N,N,14,3,93))[...,None]+ss(.30,.05,v)[...,None]*np.array([.30,.06,.01])*(i.d>4)[...,None]).astype(np.float32); i.peint(g,'401005'); i.w[:]=0
    for x,z,r,hh in((360,350,12,88),(420,310,10,64),(320,410,10,70),(400,390,13,110)): i.plat(x,z,24); i.tour(x,z,r,hh,hh*.4,'1d1616','2b1f1f'); i.e[np.hypot(XX-x,ZZ-z)<3]=(1.5,.7,.1)
    i.lieux=dict(surt=(400,390,100)); return i
def hel():
    i=Ile(91,.43,.09,220); i.roche=(.27,.29,.33); h=16+95*monts(101,150)*(.3+.9*bosse(500,730,230)); h=h*bord(i,30)+5; i.sol(h,[(0,'3f4643'),(40,'525a58'),(90,'71787a'),(130,'9aa3a6')]); i.roc('363b40')
    cz=250+34*np.sin(XX/75)+14*np.sin(XX/31); riv=np.abs(ZZ-cz)<24; i.eau(riv,'2b5566',7,.5); 
    x=500; zc=cz[0,x]; i.lieux={}; k=(np.abs(XX-x)<15)&(np.abs(ZZ-zc)<46); i.h=np.where(k,30+8*np.clip(1-((ZZ-zc)/42)**2,0,1),i.h).astype(np.float32); i.w[k]=0; i.peint(k,'e3b64a'); i.e[k]=(.22,.15,.02)
    i.plat(500,500,120); i.mur(500,500,112,10,34,'4d5257',ouv=-90); i.hall(500,510,130,56,30,34,0,'3b3f45','5f676e',em=(.1,.35,.25)); i.hall(500,510,40,92,26,30,0,'3b3f45','565e65'); i.tour(430,560,10,60,20,'464b51','5f676e'); i.tour(570,560,10,60,20,'464b51','5f676e')
    d=np.hypot(XX-720,(ZZ-330)*1.3); i.plat(720,340,44); i.h=np.where(d<36,i.h+44*np.sqrt(np.clip(1-(d/36)**2,0,1)),i.h).astype(np.float32); i.peint(d<36,'4a4f54'); g=np.hypot(XX-720,(ZZ-303)*1.)<11; i.c[g]=(.02,.02,.03)
    i.foret((i.d>12)&(i.pente<1)&(np.hypot(XX-500,ZZ-500)>125),300,'59605c',(2,3.4),(12,24))
    for q in range(90):
        a,b=i.r.integers(150,850,2)
        if i.m[b,a] and i.w[b,a]<1 and i.d[b,a]>10: i.e[b-1:b+2,a-1:a+2]=(.25,.75,.6)
    i.lieux=dict(eljudnir=(500,510,60),gjallarbru=(500,int(zc),40),gnipahellir=(720,330,50)); return i
TOUS=dict(asgard=asgard,vanaheim=vanaheim,alfheim=alfheim,midgard=midgard,jotunheim=jotunheim,svartalfheim=svart,niflheim=niflheim,muspellheim=muspel,hel=hel)
LUM=dict(niflheim=dict(amb=(.40,.50,.66),sunc=(.80,.88,1.0)),muspellheim=dict(amb=(.55,.32,.26),sunc=(.95,.62,.42)),hel=dict(amb=(.36,.44,.50),sunc=(.55,.68,.72)),svartalfheim=dict(amb=(.42,.36,.38),sunc=(.80,.66,.52)),alfheim=dict(amb=(.50,.50,.60),sunc=(1.05,1.0,.86)))
if __name__=='__main__':
    import sys,pickle
    from PIL import Image
    n=sys.argv[1]; W=int(sys.argv[2]); i=TOUS[n](); o=i.rend(W,**LUM.get(n,{})); a=np.dstack([np.clip(o[...,:3],0,None),o[...,3]]).astype(np.float32); np.save(f'ile_{n}.npy',a)
    pickle.dump({k:i.proj(x,z,d) for k,(x,z,d) in i.lieux.items()},open(f'ile_{n}.pkl','wb')); print(n,a.shape)
