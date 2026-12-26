"""Premiers dieux, forces de la nature, Izumo."""
from atelier import *
O=R['or']
def rayons(s,x,y,n=16,r='or',t=2.4,r0=20,r1=130):
    a=np.arctan2(Y-y,X-x);d=np.hypot(X-x,Y-y);s.pose((np.sin(a*n)>.35)&(d>r0)&(d<r1)&(B>d/r1-.55),r,t,0)
def cosmos(s):
    d=np.hypot(X-80,Y-44)
    for q in(34,48,64): m=np.abs(d-q)<.8;s.pose(m,'or',4.4,0);[disque(s,80+math.cos(t)*q,44+math.sin(t)*q,2,'or',3.4) for t in np.arange(0,6.28,6.28/8)+q]
def etoile_centre(s,x,y):
    d=np.hypot(X-x,Y-y);q=(d<20)&(B>d/20-.4);s.c[q]=np.clip(s.c[q]*.6+np.array([120,110,60]),0,255).astype(np.uint8);[s.meche((x,y),(x+a*.5,y+b*.5),(x+a,y+b),5,1,'or',5) for a,b in((0,-18),(0,18),(-18,0),(18,0),(-9,-9),(9,-9),(-9,9),(9,9))];disque(s,x,y,5,'glace',5)
perso('minakanushi',lambda:scene('nuit',(80,44),34,150,f=cosmos),r='indigo',mo=('etoile',O[4],O[6]),cols_=('nacre','or','nacre'),ceint='or',col=True,v=dict(oe='lueur',so='arc',bo='neutre',iris=((255,226,140),(255,240,190)),men=.6),cheveux=front_longs,ch=dict(L=60),dos=dict(L=120),coiffe=lambda s,cx,cy=0:couronne(s,cx,cy,'or','jade',13),
 G=dict(E=(38,98),H=(20,112),poing=2,large=22,dou='or'),D=dict(E=(38,98),H=(20,112),poing=2,large=22,dou='or'),fin=lambda s:etoile_centre(s,80,102))
def pousses(s):
    for x,h in((14,40),(26,58),(38,30),(124,34),(136,60),(148,44)): s.meche((x,160),(x+3,160-h*.6),(x-1,160-h),3,1.4,'foret',3);feuilles(s,[(x-1,160-h,1,1),(x-1,160-h,1,-1),(x+1,160-h*.6,.9,1)],'foret',3.4)
def spirale(s,x,y,k=1,r='or'):
    P=[(x+math.cos(t)*t*2.1*k,y+math.sin(t)*t*2.1*k) for t in np.linspace(.4,7.4,30)];tube(s,P,1.6,3.2,r,4)
perso('takamimusubi',lambda:scene('or',(80,40),40,0,nu=[(-6,34,18),(-6,22,25),(122,166,30),(136,166,37)],f=lambda s:rayons(s,80,40,12,'or',3,36)),r='laque',mo=('losange',O[4],O[6]),cols_=('nacre','violet','nacre'),ceint='violet',col=True,peau='chairm',v=dict(oe='dur',so='epais',bo='neutre',ne='fort',poil='neige',rides=1,men=.9),bar=dict(L=96),cheveux=front_longs,ch=dict(r='neige',L=56),dos=dict(L=110),dosr='neige',coiffe=lambda s,cx,cy=0:couronne(s,cx,cy,'or','laque',12),
 G=dict(E=(38,96),H=(34,74),large=26,dou='nacre',objet=lambda s,x,y:lance(-90,64,90,'baton','or')(s,x,y) or spirale(s,x,y-50,.8)),D=dict(E=(37,98),H=(42,112),poing=2,large=22,dou='nacre',objet=lambda s,x,y:flammes(s,[(x+6,y-6,22,9)])))
def graines(s,x,y):
    for i,(a,b,r) in enumerate(((-6,0,'riz'),(0,-2,'laque'),(6,0,'jade'),(-3,-5,'or'),(3,-5,'cuir'))): disque(s,x+a+4,y-4+b,2.8,r,3)
    for a in(-6,2,9): s.meche((x+a,y-10),(x+a+2,y-20),(x+a*1.6,y-27),2,1,'foret',3.6);feuilles(s,[(x+a*1.6,y-27,.6,1),(x+a*1.6,y-27,.6,-1)],'foret',4)
perso('kamimusubi',lambda:scene('vert',(80,46),38,20,nu=[(-6,26,20),(128,166,24)],nr='foret',f=lambda s:(sol(s,128,'mousse',1.6),pousses(s))),r='tendre',mo=('fleur',R['nacre'][6],O[5]),cols_=('nacre','foret','nacre'),ceint='foret',col=True,v=dict(oe='doux',so='arc',bo='sourire',joues=1),cheveux=front_longs,ch=dict(L=66),dos=dict(L=150),coiffe=lambda s,cx,cy=0:([feuilles(s,[(cx+a,20-abs(a)*.1,.8,1 if a>=0 else -1)],'foret',3.4) for a in(-12,-7,-2,2,7,12)],[cerisier(s,cx+a,18+abs(a)*.2,1.2,'rose') for a in(-9,0,9)]),
 G=dict(E=(37,98),H=(18,112),poing=2,large=24,dou='foret'),D=dict(E=(37,98),H=(18,112),poing=2,large=24,dou='foret'),fin=lambda s:graines(s,76,104))
# --- Hiruko : nouveau-ne dans la barque de roseaux
def hiruko(cl):
    s=Toile(N,N);P='porc'
    for x in range(20,142,6): s.meche((x,122),(x+2,100),(x-3+(x%4),84+(x%5)),4,2,'chanvre',2.6)
    s.forme([(52,88),(66,76),(94,76),(108,88),(114,116),(46,116)],'nacre',12,amb=2.2);[s.meche((60+a*8,112),(58+a*9,98),(66+a*6,84),2.4,1,'nacre',1.7,0) for a in range(6)]
    disque(s,80,70,22,P,2.6,ry=20);[disque(s,80+a*21,72,4,P,2.6) for a in(-1,1)]
    for sx in(-1,1):
        x=80+sx*9
        if cl: s.meche((x-4,72),(x,75),(x+4,72),1.8,1.4,'jais',1,0)
        else: disque(s,x,71,4.4,'jais',1.6);s.px([int(x)-2,int(x)-1,int(x)-2],[68,68,69],(255,255,255));s.px([int(x)+1],[73],(120,130,190))
        q=(np.hypot((X-80-sx*14)/4.4,(Y-78)/2.4)<1)&(B>-.2);s.c[q]=(s.c[q]*.6+np.array([236,110,110])*.4).astype(np.uint8);s.meche((x-3,63),(x,61.6),(x+3,63),1.8,1.4,'jais',2.6,0)
    s.meche((77,82),(80,84),(83,82),1.8,1.4,'laque',2.6,0);s.px([79,80],[77,77],R[P][3]);[s.meche((80+a,53),(80+a*1.6,46),(82+a*2,43+abs(a)),3,1,'jais',2.8) for a in(-4,0,4)]
    s.forme([(12,112),(30,120),(80,124),(130,120),(148,112),(140,134),(112,146),(48,146),(20,134)],'chanvre',13,amb=2.2,force=4)
    for x in range(20,144,7): s.meche((x,117+4*math.sin((x-12)/136*3.14)),(x+2,130),(x+(80-x)*.16,144),2,1.6,'chanvre',1.5,0)
    for y in(122,134): tube(s,[(16,y-4),(48,y+4),(80,y+6),(112,y+4),(144,y-4)],3,3,'laque',2.8)
    for x in range(4,160,9): disque(s,x,148+3*math.sin(x),4,'vague',4.6)
    s.pose(Y>151,'vague',2.4+B,0);return s
perso('hiruko',lambda:scene('mort',(118,30),26,90,astre=(118,32,15,'croc'),nu=[(-6,38,26),(-6,24,33)],nr='indigo',f=lambda s:(monts(s,96,14,'fond',1.4,1.,104),mer(s,98,118,'vague',1.8,'croc'))),f=hiruko)
def palais(s,t=1.7):
    for x,y,k in((22,104,.9),(138,108,.9),(80,84,1.3)): maison(s,x,y,k,t)
def bulles(s,n=30,c='eau',graine=3):
    rg=np.random.default_rng(graine)
    for _ in range(n): x,y=rg.integers(2,N-3,2);r=rg.choice([1,1,2]);s.pose(np.abs(np.hypot(X-x,Y-y)-r)<.6,c,5,0)
def algues(s,L,r='foret',t=2.4):
    for x,h in L: tube(s,[(x+4*math.sin(i*1.1+x),160-h*i/6) for i in range(7)],5,2,r,t)
def corail(s,x,y,k=1,r='laque'):
    for a,b,c in(((0,0),(-2,-16),(-12,-28)),((0,-4),(2,-18),(4,-36)),((0,0),(6,-12),(16,-24)),((-6,-16),(-14,-18),(-18,-14)),((2,-18),(10,-26),(12,-36))): s.meche((x+a[0]*k,y+a[1]*k),(x+b[0]*k,y+b[1]*k),(x+c[0]*k,y+c[1]*k),5*k,2.4*k,r,2.8)
sousmer=lambda f=None:scene('mer',(80,0),44,0,f=lambda s:(palais(s),algues(s,[(6,50),(16,34),(150,56),(142,30)]),corail(s,20,160,1),corail(s,142,160,.9,'kaki'),bulles(s),f(s) if f else 0))
def dragon_coiffe(s,cx,cy=0):
    couronne(s,cx,cy,'or','laque',9);[s.meche((cx+sx*8,16),(cx+sx*14,4),(cx+sx*25,-1),5,1.6,'or',3.2-.5*(sx>0)) for sx in(-1,1)];[s.meche((cx+sx*16,8),(cx+sx*18,2),(cx+sx*16,-5),3,1.2,'or',3) for sx in(-1,1)]
def perle(r='glace'):
    return lambda s,x,y:(s.c.__setitem__((np.hypot(X-x,Y-y+10)<14)&(B>np.hypot(X-x,Y-y+10)/14-.4),R[r][4]),disque(s,x,y-10,7,r,3.4),s.px([int(x)-3,int(x)-2],[int(y)-13]*2,(255,255,255)))
perso('watatsumi',sousmer,r='eau',mo=('vague',R['eau'][6],O[5]),cols_=('nacre','or','nacre'),ceint='or',col=True,peau='chairm',v=dict(oe='dur',so='epais',bo='neutre',ne='fort',men=.9,iris=((16,90,110),(120,240,230))),bar=dict(L=86,r='jais',w=8),cheveux=front_longs,ch=dict(L=58),dos=dict(L=120,fou=1),coiffe=dragon_coiffe,
 G=dict(E=(39,96),H=(40,92),poing=2,large=26,dou='or',objet=lambda s,x,y:perle('glace')(s,x-6,y-6)),D=dict(E=(39,96),H=(40,92),poing=2,large=26,dou='or',objet=lambda s,x,y:perle('cerise')(s,x+6,y-6)))
perso('oyamatsumi',lambda:scene('aube',(120,60),34,0,nu=[(-6,40,22),(108,166,34),(124,166,41)],f=lambda s:(fuji(s,118,34,60,'violet',1.6),monts(s,112,20,'foret',1.3,.6),[pin(s,x,132+x%5,.9,'sapin',1.8) for x in(8,24,138,152)])),r='mousse',mo=('pin',R['mousse'][6],O[4]),cols_=('nacre','cuir','nacre'),ceint='cuir',peau='hale',w=34,v=dict(oe='dur',so='epais',bo='neutre',ne='fort',poil='vieux' if 0 else None,rides=1,men=1.6,w=13.2),bar=dict(L=88,r='roc' if 0 else 'fourrure',w=10),cheveux=front_longs,ch=dict(r='fourrure',L=56,fou=1),dos=dict(L=112,fou=1),dosr='fourrure',coiffe=lambda s,cx,cy=0:([s.meche((cx+a*.8,20),(cx+a*1.2,12),(cx+a*1.7,4-abs(a)*.1),4,1,'sapin',3) for a in(-12,-8,-4,0,4,8,12)],[disque(s,cx+a,19,2.4,'cuir',3) for a in(-8,0,8)]),
 G=dict(E=(42,98),H=(42,84),large=20,dou='cuir',objet=lance(-90,80,90,'baton','bois')),D=dict(E=(42,98),H=(30,112),poing=2,large=20,dou='cuir',objet=lambda s,x,y:(pin(s,x+8,y-3,1.3),s.forme([(x-2,y),(x+4,y-7),(x+14,y-7),(x+18,y)],'roc',4,amb=2.4))),col=True)
def kagu(cl):
    fl=lambda s:flammes(s,[(80+a,64-abs(a)*.35,56-abs(a)*.9,17) for a in(-34,34,-22,22,-11,11,0)])
    def fin(s):
        for a in(-13,-9,-4,1,6,10,14): flammes(s,[(80+a,26-(14-abs(a))*.6,20+(14-abs(a)),8)])
        for x,y in((66,82),(94,84),(74,98),(90,104),(62,104),(98,120),(70,136),(86,146)): s.meche((x,y),(x+4,y+6),(x+1,y+13),2,1,'braise',4.6,0)
    return fig(cl,r='sang',cols_=('braise','sang'),ceint='noirb',peau='onir',mo=('flamme',R['braise'][4],R['braise'][6]),arr=fl,v=dict(oe='lueur',so='epais',bo='crocs',iris=((255,190,60),(255,240,160)),men=.7,ne='fort'),G=dict(E=(40,94),H=(42,76),poing=2,large=18,dou='braise',objet=lambda s,x,y:flammes(s,[(x-6,y-4,34,13),(x-13,y-2,20,8)])),D=dict(E=(40,94),H=(42,76),poing=2,large=18,dou='braise',objet=lambda s,x,y:flammes(s,[(x+6,y-4,34,13),(x+13,y-2,20,8)])),fin=fin)
perso('kagutsuchi',lambda:scene('feu',(80,64),40,0,f=lambda s:(monts(s,120,16,'roc',1.2,2.),flammes(s,[(x,160,26+(x*7)%22,14) for x in range(4,160,17)]))),f=kagu)
def laides(cl):
    s=Toile(N,N)
    for cx,cy,rr,k in((36,22,'cendre',0),(126,16,'violet',1)):
        t=fig(cl,cx=cx,cy=cy,r='cendre',cols_=('spectre','cendre'),ceint=None,peau='mortg',dos=dict(L=116,fou=1),v=dict(oe='mort',so='non',bo='crocs',iris=((120,30,30),(200,60,50))),cheveux=front_longs,ch=dict(L=64,fou=1));t.c[t.a]=(t.c[t.a]*np.array([.52,.5,.66])).astype(np.uint8);colle(s,t);s.a|=t.a
    t=fig(cl,r='cendre',cols_=('spectre','sang','cendre'),ceint='sang',peau='mortg',dos=dict(L=150,fou=1),v=dict(oe='rond',so='triste',bo='crocs',iris=((150,20,24),(230,70,50)),rides=2,w=12.2),cheveux=front_longs,ch=dict(L=70,fou=1),G=dict(E=(40,92),H=(42,66),poing=3,large=30,dou='sang'),D=dict(E=(38,96),H=(30,80),large=26,dou='sang',objet=lambda s,x,y:(s.meche((x,y),(x+2,y+5),(x,y+9),2,2,'foret',3),[disque(s,x+a,y+10+b,3.2,'violet',3) for a,b in((-5,0),(0,-1),(5,0),(-2,5),(3,5),(0,10))])))
    s.c[t.a]=t.c[t.a];s.a|=t.a;[feuilles(s,[(80+a,16,.7,1 if a>0 else -1)],'violet',3) for a in(-9,9)];return s
perso('ugly-women-of-yomi',lambda:(lambda s:(brume(s,[(30,120,60,12,.4),(130,130,60,12,.4)],(90,60,120)),s)[1])(yomi()),f=laides)
def vivres(s):
    s.forme([(26,150),(44,140),(116,140),(134,150),(120,170),(40,170)],'noirb',8,amb=2.4)
    for i in range(26): disque(s,40+(i*13)%80,141-(i*7)%9,4,'riz',3)
    poisson(s,110,136,.8,-1);[disque(s,46+i*6,139-i%2*3,3,'cuir',3) for i in range(4)]
perso('ukemochi',lambda:scene('or',(80,56),34,0,nu=[(-6,28,20),(130,166,16)],f=lambda s:(monts(s,104,10,'foret',1.4,.3),s.pose(Y>112,'riz',1.7+B,0),[riz_(26)(s,x,150) for x in(8,26,136,152)])),r='tendre',mo=('fleur',O[5],R['laque'][4]),cols_=('nacre','kaki','nacre'),ceint='kaki',col=True,v=dict(oe='doux',so='points',bo='sourire',joues=1),dos=dict(L=140),cheveux=front_longs,ch=dict(L=62),coiffe=lambda s,cx,cy=0:[(s.meche((cx+a*.7,20),(cx+a,10),(cx+a*1.7,5+abs(a)*.4),2.4,1,'riz',4),[disque(s,cx+a*1.7+j*.6,5+abs(a)*.4+j*2.2,1.5,'riz',3.6) for j in range(4)]) for a in(-12,-7,-2,3,8,13)],
 G=dict(E=(38,98),H=(34,118),poing=2,large=24,dou='kaki'),D=dict(E=(38,98),H=(34,118),poing=2,large=24,dou='kaki'),fin=vivres)
def miroir(s,x,y,k=1):
    d=np.hypot(X-x,Y-y);q=(d<34*k)&(B>d/(34*k)-.45);s.c[q]=np.clip(s.c[q]*.7+np.array([110,90,30]),0,255).astype(np.uint8);disque(s,x,y,21*k,'bronze',2.6);disque(s,x,y,17*k,'or',3.4);disque(s,x,y,13*k,'glace',4.2);[disque(s,x+math.cos(t)*18.6*k,y+math.sin(t)*18.6*k,1.6*k,'laque',3) for t in np.arange(0,6.28,.785)];s.meche((x-8*k,y+2*k),(x-6*k,y-7*k),(x+3*k,y-9*k),2.4,1,'glace',6,0)
def forge(s): grotte(s,24,96,34,44,.2);sol(s,128,'roc',1.5);feu(s,138,140,1.3)
perso('ishikoridome',lambda:scene('feu',(140,110),34,0,f=forge),r='cuir',mo=None,cols_=('nacre','noirb','nacre'),ceint='noirb',peau='chairm',v=dict(oe='fin',so='droit',bo='neutre',ne='fin'),cheveux=chignon,dos=dict(L=88,w=15),coiffe=lambda s,cx,cy=0:s.meche((cx-14,25),(cx,18),(cx+14,25),4.4,4.4,'laque',2.8),
 D=dict(E=(40,92),H=(44,70),nu=1,objet=lambda s,x,y:(s.forme(capsule((x-6,y+18),(x+5,y-16),2.2,2),'bois',3,amb=3),s.forme([(x-7,y-24),(x+16,y-17),(x+13,y-7),(x-10,y-14)],'fer',5,lisse=False,amb=2.8))),G=dict(E=(38,98),H=(30,120),nu=1,objet=lambda s,x,y:miroir(s,x+16,y+4,1.05)))
perso('yakami',lambda:scene('rose',(110,60),34,20,astre=(118,44,16,'croc'),nu=[(-6,34,30),(128,166,74)],f=lambda s:(monts(s,110,14,'violet',1.5,.4),arbre(s,18,140,1.2,'rose'),sol(s,134,'mousse',1.5),petales(s))),r='rose',mo=('fleur',R['nacre'][6],O[5]),cols_=('nacre','violet','nacre'),ceint='violet',col=True,v=dict(oe='dame',so='points',bo='sourire',joues=1),dos=dict(L=156),cheveux=front_longs,ch=dict(L=66),coiffe=lambda s,cx,cy=0:(couronne(s,cx,cy,'or','rose',8),[cerisier(s,cx+a,21,1.2,'tendre') for a in(-14,14)]),joint=dict(dou='violet'),fin=lambda s:lievre(s,136,158,.95,-1))
def echarpe(s):
    P=[(18,40),(30,60),(28,86),(44,104),(70,108),(100,100),(124,92),(132,66),(146,46)];tube(s,P,7,7,'eau',3.4);[s.meche(P[i],(P[i][0]+3,P[i][1]+4),P[i+1],1.6,1,'eau',5.4,0) for i in range(8)]
def viperes(s):
    grotte(s,30,90,50,60,.05);sol(s,132,'roc',1.4);beau_serpent(s,[(8,154),(26,146),(16,130),(24,112)],8,'serpent','laque',1,.9);beau_serpent(s,[(156,150),(134,148),(142,130),(130,116)],8,'cuir','or',-1,.9)
perso('suseri',lambda:scene('mauve',(110,40),32,40,f=viperes),r='orage',mo=('vague',R['orage'][6],O[5]),cols_=('nacre','laque','nacre'),ceint='laque',col=True,v=dict(oe='dur',so='droit',bo='petite',iris=((20,80,70),(110,220,190))),dos=dict(L=140,fou=1),cheveux=front_longs,ch=dict(L=64),coiffe=lambda s,cx,cy=0:couronne(s,cx,cy,'argent','laque',9),
 G=dict(E=(40,88),H=(50,68),large=24),D=dict(E=(40,88),H=(50,68),large=24),mil=echarpe)
if __name__=='__main__': apercu(sys.argv[2:] or list(K)[-12:],sys.argv[1])
