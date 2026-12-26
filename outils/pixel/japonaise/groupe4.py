"""Yokai, fantomes, Raiko et ses compagnons."""
from groupe3 import *
def queue_r(s,a,b,c,w,r='renard',bout='or'):
    s.meche(a,b,c,w,w*.55,r,2.8);c=np.array(c,float);d=c-b;d/=np.hypot(*d);s.meche(tuple(c-d*w*.35),tuple(c+d*w*.4),tuple(c+d*w*1.3),w*.9,1,bout,3.2)
def feux(s,L,r='glace'): [(s.c.__setitem__((np.hypot(X-x,Y-y)<13*k)&(B>np.hypot(X-x,Y-y)/(13*k)-.5),R[r][2]),flammes(s,[(x,y+6*k,19*k,9*k)],r)) for x,y,k in L]
def maisonnee(s): salle(s,.9,(128,46));s.pose((Y>124)&(np.abs(X-80)<74),'cendre',1.8+B,0);[disque(s,x,y,3.2,'cendre',1,0,4.2) for x,y in((20,150),(30,142),(20,134),(32,128),(132,152),(144,144),(134,136))]
perso('zashiki-warashi',lambda:scene('brun',f=maisonnee),cy=6,r='laque',mo=('fleur',R['nacre'][6],O[5]),cols_=('nacre','or','nacre'),ceint='or',w=26,v=dict(oe='grand',so='arc',bo='sourire',joues=1,w=12.8),cheveux=bob,G=dict(E=(35,100),H=(26,118),large=24,dou='or',objet=lambda s,x,y:(disque(s,x-4,y+12,9,'or',2.8),[s.meche((x-12,y+12+a),(x-4,y+10+a*1.4),(x+4,y+12+a),1.6,1.4,c,4,0) for a,c in((-4,'laque'),(0,'azur'),(4,'foret'))])),D=dict(E=(36,96),H=(38,76),large=24,dou='or',poing=3),coiffe=lambda s,cx,cy=0:[s.meche((cx+12,24),(cx+12+a,18),(cx+12+a*2,22),5,2,'kaki',3) for a in(-4,4)])
def nura(cl):
    s=fig(cl,cy=12,cx=78,r='ocre',mo=None,cols_=('nacre','noirb','nacre'),ceint='noirb',peau='vieux' if 0 else 'chairm',v=dict(oe='fin',so='non',bo='sourire',ne='fort',rides=2,men=.4,w=12),D=dict(E=(40,98),H=(36,104),large=24,dou='noirb',objet=lambda s,x,y:(s.forme([(x-7,y-13),(x+7,y-13),(x+6,y-4),(x-6,y-4)],'azur',4,amb=3),[s.meche((x+a,y-16),(x+a+3,y-21),(x+a-1,y-27),1.8,1,'plume',4,0) for a in(-3,3)])),G=dict(E=(40,98),H=(42,92),large=24,dou='noirb',objet=lance(-92,24,66,'baton')))
    front(s,[(65,48),(61,36),(60,20),(67,6),(82,0),(99,2),(110,12),(110,26),(101,36),(92,46),(78,50)],78,40);[s.meche(a,b,c,1.5,1,'chairm',3.3,0) for a,b,c in(((68,35),(78,32),(90,35)),((67,29),(79,25),(95,29)),((94,10),(103,14),(105,24)))];s.meche((66,18),(71,9),(82,5),3.6,1.4,'chairm',6,0);[s.meche((62+i*1.5,38+i*3),(60+i,42+i*3),(63+i,47+i*2),3,1,'neige',3) for i in range(3)];return s
perso('nurarihyon',lambda:scene('brun',f=lambda s:salle(s,1.,(24,60))),f=nura)
def mur(cl):
    s=Toile(N,N);m=s.forme([(24,18),(136,16),(140,144),(20,146)],'roc',16,lisse=False,amb=2.5,force=3.4)
    for y in range(22,146,14):
        s.pose(m&(Y==y),'roc',1,0);s.pose(m&(Y==y+1),'roc',4.6,0);[s.pose(m&(X==x)&(Y>y)&(Y<y+14),'roc',1,0) for x in range(30+(y//14%2)*10,140,20)]
    [disque(s,x,y,5,'mousse',2.4,3) for x,y in((30,24),(40,20),(126,22),(134,40),(26,120),(32,138),(130,136),(118,144))];[s.meche((x,y),(x+3,y+7),(x,y+15),2.4,1,'mousse',2.6,0) for x,y in((30,26),(38,24),(128,26),(134,44))]
    for sx in(-1,1):
        x=80+sx*24;s.forme([(x-17,60),(x,50),(x+17,60),(x+14,70),(x-14,70)],'noirb',5,amb=1.2)
        if cl: s.meche((x-14,64),(x,69),(x+14,64),3,2.4,'roc',4)
        else: s.forme([(x-14,61),(x,53),(x+14,61),(x,68)],'or',6,amb=3.4);disque(s,x,61,4.4,'jais',1.2,0);s.px([x-3,x-2],[58,58],(255,255,240))
        s.meche((x-sx*16,46),(x,43),(x+sx*20,50),7,4,'roc',3.4)
    s.forme([(48,94),(80,88),(112,94),(106,108),(80,113),(54,108)],'noirb',7,amb=1.4);[s.forme([(x-4,93-abs(x-80)*.02),(x+4,93),(x+2,101),(x-2,101)],'croc',3,lisse=False,amb=2.6) for x in(58,70,90,102)];[s.forme([(x-4,110),(x+4,110),(x,102)],'croc',3,lisse=False,amb=2.6) for x in(64,80,96)]
    # le voyageur, tout petit
    s.forme([(72,160),(70,142),(76,132),(86,132),(92,142),(90,160)],'indigo',6,amb=2.3);disque(s,81,128,5,'chairm',2.6);paille(s,81,104,10,'ocre',8);s.forme(capsule((90,140),(99,136),2,1.8),'chairm',2,amb=2.6);lanterne(s,101,134,.6);return s
perso('nurikabe',lambda:scene('nuit',(100,150),26,60,f=lambda s:(bambous(s,[(8,5),(150,6),(158,4)],'sapin',1.8),sol(s,140,'terre',1.3))),f=mur)
def kappa(cl):
    s=Toile(N,N);V='verdk'
    disque(s,80,112,46,'cuir',2.3,ry=48);[s.meche((80+a*20,66),(80+a*30,108),(80+a*22,156),2,1.6,'cuir',1.2,0) for a in(-1.6,1.6)]
    s.forme([(62,70),(98,70),(108,92),(106,130),(112,176),(48,176),(54,130),(52,92)],V,16,amb=2.1);m=s.forme([(66,78),(94,78),(100,100),(98,140),(100,176),(60,176),(62,140),(60,100)],'ocre',14,amb=2.7);[s.meche((62,y),(80,y+4),(98,y),1.8,1.8,'ocre',1.4,0) for y in(94,110,126,142)]
    bras(s,80,1,(44,98),(42,74),V,0,V,V,lambda s,x,y:(s.forme(capsule((x-1,y+13),(x+3,y-27),6,5),'foret',6,amb=3.2),[s.px([int(x+a)],[int(y+b)],R['foret'][6]) for a,b in((-2,-20),(2,-14),(5,-22),(-1,-8),(4,-9),(1,9))],fleur(s,int(x+3),int(y-33),'or','kaki',.8)));bras(s,80,-1,(44,100),(48,120),V,0,V,V,None,poing=3)
    disque(s,80,46,24,V,2.5,ry=21)
    for i in range(15): t=math.radians(200+i*10);x,y=80+math.cos(t)*18,34+math.sin(t)*8;s.meche((x,y),(80+math.cos(t)*30,y+3),(80+math.cos(t)*(31+i%2*3),y+20+(4 if i in(0,14) else 0)-(7-abs(i-7))*1.6),6,1.2,'noirb',2.7)
    for x in range(58,104,5): s.meche((x,28),(x+(x-80)*.1,35),(x+(x-80)*.22,41+(x%2)),5,1,'noirb',2.9)
    disque(s,80,25,17,'plume',2.8,ry=7);disque(s,80,24.6,13.4,'eau',4,1,4.8);s.meche((71,24),(78,22),(86,23),1.8,1,'eau',6,0)
    for sx in(-1,1):
        x=80+sx*10
        if cl: s.meche((x-6,46),(x,49),(x+6,46),2.2,1.6,V,1,0)
        else: disque(s,x,45,6.2,'or',4);disque(s,x+sx*.4,45.6,2.8,'jais',1,0);s.px([int(x)-3,int(x)-2],[43,43],(255,255,255))
    s.forme([(66,53),(80,49),(94,53),(97,60),(80,68),(63,60)],'ocre',7,amb=2.8);s.meche((64,60),(80,64),(96,60),1.8,1.8,'ocre',1,0);s.px([76,84],[54,54],R['ocre'][0]);return s
perso('kappa',lambda:scene('vert',(120,30),32,20,astre=(126,30,13,'croc'),f=lambda s:(monts(s,96,12,'foret',1.3,.4,110),mer(s,108,126,'eau',1.5,'croc'),algues(s,[(6,54),(16,40)]),nenu(s,[(20,140,1),(142,132,1),(132,152,1.1)]))),f=kappa)
def ailes(s,r='noirb',k=1):
    for e in(-1,1):
        for i in range(6): s.meche((80+e*18,66+i*3),(80+e*(44+i*2)*k,40+i*13),(80+e*(74-i*6)*k,30+i*22),14-i,3,r,2.8-.1*i-.5*(e>0))
def teng(cl):
    def fin(s): s.meche((80,41),(85,46),(113,53),8.4,3.6,'onir',3.2);disque(s,113,53,3.2,'onir',3)
    return fig(cl,arr=lambda s:ailes(s),r='ocre',mo=None,cols_=('nacre','noirb','nacre'),ceint='noirb',peau='onir',w=34,oreilles=1,v=dict(oe='lueur',so='epais',bo='crocs',ne='non',men=1.6,w=13.6,iris=((255,214,80),(255,250,190))),dos=dict(L=92,fou=1),dosr='neige',cheveux=front_longs,ch=dict(r='neige',L=52,fou=1),coiffe=lambda s,cx,cy=0:(s.forme([(cx-5,17),(cx-5,8),(cx+5,8),(cx+5,17)],'noirb',4,lisse=False,amb=2.6),s.ligne([(cx-5,17),(cx-13,34)],R['laque'][4]),s.ligne([(cx+5,17),(cx+13,34)],R['laque'][4])),mil=lambda s:[disque(s,80+sx*(12+i*3),70+i*17,5.4,'laque',3) for sx in(-1,1) for i in range(3)],G=dict(E=(44,92),H=(42,72),large=22,dou='noirb',objet=plumes),D=dict(E=(44,92),H=(46,80),large=22,dou='noirb',objet=lance(-90,74,90,'anneaux')),fin=fin)
foretnuit=lambda s:(monts(s,110,18,'foret',1.2,.5),[pin(s,x,y,k,'sapin',1.7) for x,y,k in((10,134,2.2),(34,140,1.4),(128,140,1.5),(152,134,2.2))],sol(s,140,'mousse',1.2))
perso('tengu',lambda:scene('feu',(80,40),30,0,astre=(80,40,30,'braise'),f=lambda s:(monts(s,120,24,'roc',1.3,.5),[pin(s,x,130,1.6,'sapin',1.6) for x in(12,148)])),f=teng)
perso('sojobo',lambda:scene('nuit',(80,36),32,60,astre=(116,30,17,'croc'),f=foretnuit),arr=lambda s:ailes(s,'plume'),r='laque',mo=('etoile',O[4],O[6]),cols_=('nacre','or','nacre'),ceint='or',peau='onir',w=34,oreilles=1,v=dict(oe='dur',so='epais',bo='neutre',ne='non',men=1.4,w=13.4,poil='neige',iris=((255,210,80),(255,240,170))),bar=dict(L=122,r='neige',w=11),dos=dict(L=116,fou=1),dosr='neige',cheveux=front_longs,ch=dict(r='neige',L=54,fou=1),coiffe=lambda s,cx,cy=0:couronne(s,cx,cy,'or','laque',9),G=dict(E=(44,92),H=(44,74),large=26,dou='or',objet=plumes),D=dict(E=(44,94),H=(46,80),large=24,dou='or',objet=lance(-90,76,90,'baton')),fin=lambda s:(s.meche((80,41),(84,45),(108,50),7.6,3.4,'onir',3.2),disque(s,108,50,3,'onir',3)))
def tigre(s,x0,x1,y0,y1):
    m=s.forme([(x0,y0),(x1,y0),(x1+5,y1),(x0-5,y1)],'kaki',12,lisse=False,amb=2.5)
    for i in range(16): x=x0+(i*17)%(x1-x0);y=y0+6+(i*11)%(y1-y0-8);s.meche((x-7,y),(x,y+3),(x+7,y-1),3.4,1,'jais',1.6,0)
    s.c[(~m)&(Y>y0)&(Y<y0)]=0
def cornes(s,L,r='nacre',cx=80):
    for a,b,c,w in L:
        for sx in(-1,1): s.meche((cx+sx*a[0],a[1]),(cx+sx*b[0],b[1]),(cx+sx*c[0],c[1]),w,1.6,r,3-.6*(sx>0));[s.meche((cx+sx*(a[0]-w*.4+t*(b[0]-a[0])),a[1]+t*(b[1]-a[1])),(cx+sx*(a[0]+t*(b[0]-a[0])),a[1]+1+t*(b[1]-a[1])),(cx+sx*(a[0]+w*.4+t*(b[0]-a[0])),a[1]+t*(b[1]-a[1])),1.2,1.2,r,1.4,0) for t in(.25,.6)]
def corps_oni(s,p='onir'):
    s.forme([(60,60),(100,60),(126,70),(130,92),(116,120),(114,140),(46,140),(44,120),(30,92),(34,70)],p,18,amb=2.1,force=4.2)
    for sx in(-1,1): s.meche((80+sx*3,80),(80+sx*18,94),(80+sx*36,84),3,1.6,p,1.2,0);disque(s,80+sx*22,84,1.8,p,1.4,0);[s.meche((80+sx*2,98+i*10),(80+sx*9,103+i*10),(80+sx*17,98+i*10),2.2,1.2,p,1.4,0) for i in range(3)]
    s.ligne([(80,82),(80,128)],R[p][1]);tigre(s,42,118,132,172)
def tete_oni(s,cl,p='onir',cx=80,cy=0,cor=1,cri='noirb',b='laque'):
    for i in range(13): a=-90+(i-6)*17;t=math.radians(a);s.meche((cx+math.cos(t)*12,32+cy+math.sin(t)*12),(cx+math.cos(t)*24+2,34+cy+math.sin(t)*20),(cx+math.cos(t)*(33+i%2*4),36+cy+math.sin(t)*26+(8 if abs(i-6)>4 else 0)),11,1.2,cri,2.8-.05*i)
    s.forme([(cx-17,28+cy),(cx-10,20+cy),(cx+10,20+cy),(cx+17,28+cy),(cx+19,44+cy),(cx+15,58+cy),(cx+7,66+cy),(cx-7,66+cy),(cx-15,58+cy),(cx-19,44+cy)],p,12,amb=2.6,force=3.6);[s.forme([(cx+sx*18,36+cy),(cx+sx*28,31+cy),(cx+sx*25,42+cy),(cx+sx*18,48+cy)],p,4,amb=2.7-.5*(sx>0)) for sx in(-1,1)]
    for sx in(-1,1):
        s.meche((cx+sx*3,39+cy),(cx+sx*9,33+cy),(cx+sx*18,31+cy),6,2,cri,3-.4*(sx>0));x=cx+sx*9
        if cl: s.meche((x-5,42+cy),(x,45+cy),(x+5,42+cy),2,1.4,'jais',1,0)
        else: s.forme([(x-6,42+cy+(sx<0)*-1),(x,38.6+cy),(x+6,42+cy+(sx>0)*-1),(x,46+cy)],'or',4,amb=4);disque(s,x,42+cy,1.8,'jais',1,0)
        s.meche((cx+sx*5,49+cy),(cx+sx*12,48+cy),(cx+sx*14,56+cy),2,1,p,1.4,0)
    s.forme([(cx-6,50+cy),(cx-3,44+cy),(cx+3,44+cy),(cx+6,50+cy),(cx,52+cy)],p,4,amb=3.2);s.px([cx-3,cx+3],[int(50+cy)]*2,R[p][0]);s.forme([(cx-12,54+cy),(cx,52.6+cy),(cx+12,54+cy),(cx+10,61+cy),(cx,63+cy),(cx-10,61+cy)],'gueule',4,amb=1.6)
    for x,h in((-9,9),(9,9)): s.meche((cx+x,60+cy),(cx+x*1.06,54+cy),(cx+x*1.1,60-h*1.4+cy),4.6,1,'croc',3.2)
    [s.forme([(cx+x-1.6,54+cy),(cx+x+1.6,54+cy),(cx+x,58+cy)],'croc',1.6,lisse=False,amb=3) for x in(-5,-1.6,1.6,5)]
    if cor: cornes(s,[((9,21+cy),(13,8+cy),(8,-4+cy),8)],'nacre',cx)
def oni(cl,p='onir'):
    s=Toile(N,N);corps_oni(s,p);bras(s,80,1,(48,96),(44,72),p,0,p,p,lambda s,x,y:massue(s,x,y,1,-82),ep=11);bras(s,80,-1,(48,100),(44,122),p,0,p,p,ep=11);[disque(s,80+math.sin(t)*30,66+math.cos(t)*17,3.6,'croc',3) for t in np.linspace(-1.3,1.3,10)];tete_oni(s,cl,p);return s
perso('oni',lambda:scene('feu',(80,50),40,0,f=lambda s:(monts(s,112,26,'roc',1.3,.6),flammes(s,[(x,160,28+(x*7)%20,14) for x in(8,26,136,154)]))),f=oni)
def bras_oni(s):
    s.forme(capsule((108,152),(124,116),7,6),'onib',8,amb=2.5);s.forme(capsule((124,116),(126,108),7,6.4),'onib',7,amb=2.7)
    for a,b in(((-6,-4),(-10,-16)),((-1,-7),(-2,-20)),((4,-6),(7,-18)),((7,-1),(15,-9))): s.forme(capsule((125+a[0],108+a[1]),(125+b[0],108+b[1]),2.4,1.8),'onib',2.6,amb=2.9);s.meche((125+b[0],108+b[1]),(125+b[0]*1.1,104+b[1]),(125+b[0]*1.1,101+b[1]),3,1,'croc',3)
    s.meche((102,150),(108,156),(116,152),7,5,'cerise',2.8);boite(s,108,160,1.3,'noirb')
perso('watanabe-no-tsuna',lambda:scene('nuit',(118,34),30,40,astre=(120,32,14,'croc'),f=lambda s:(torii(s,34,130,1.4,'laque',1.8),sol(s,130,'roc',1.4),eclair(s,[ECL[0]]))),r='indigo',cols_=('nacre','indigo'),ceint='laque',peau='chairm',w=32,arm=('orage','laque'),v=dict(oe='dur',so='epais',bo='neutre',ne='fort',men=1.1),bar=dict(L=0,r='jais'),cheveux=lambda s,cx,cy=0:kabuto(s,cx,cy,'orage','or','cornes','laque'),G=dict(E=(42,92),H=(42,74),large=14,objet=epee(-84,64,'or','argent','laque')),D=dict(E=(42,96),H=(36,114),large=14),fin=bras_oni)
def kitsu(cl):
    s=Toile(N,N)
    for a,b,c in(((66,140),(10,120),(14,70)),((70,138),(26,92),(34,40)),((74,136),(48,74),(60,18)),((82,136),(96,70),(92,14)),((88,138),(130,86),(124,36)),((92,140),(150,112),(146,66)),((94,146),(150,140),(156,104)),((64,146),(8,146),(4,108))): queue_r(s,a,b,c,19)
    F='renard';s.forme([(56,150),(54,116),(62,92),(80,84),(98,92),(106,116),(104,150),(92,160),(68,160)],F,18,amb=2.3,force=4);[s.forme(capsule((80+sx*9,110),(80+sx*9,154),6,5),F,6,amb=2.6-.4*(sx>0)) for sx in(-1,1)];[s.meche((68+i*5,92),(69+i*4.6,104),(72+i*3.4,118-abs(i-2)*3),7,1.2,F,3.6-.1*i) for i in range(6)]
    for sx in(-1,1): s.forme([(80+sx*8,44),(80+sx*17,14),(80+sx*29,42),(80+sx*24,56)],F,6,amb=2.8-.5*(sx>0));s.forme([(80+sx*14,42),(80+sx*18,24),(80+sx*24,43)],'laque',4,amb=2.4,cont=0);[s.meche((80+sx*20,60+i*5),(80+sx*28,64+i*5),(80+sx*(33-i*3),70+i*5),8,1,F,3-.4*(sx>0)) for i in range(3)]
    s.forme([(56,56),(62,40),(80,36),(98,40),(104,56),(96,70),(86,82),(80,86),(74,82),(64,70)],F,14,amb=2.8,force=3.4)
    for sx in(-1,1):
        x=80+sx*12
        if cl: s.meche((x-sx*6,62),(x,60),(x+sx*8,54),2.4,1.4,'jais',1,0)
        else: s.forme([(x-sx*7,62),(x,55),(x+sx*9,53),(x+sx*4,62)],'or',4,amb=3.8);s.pose((np.abs(X+.5-x-sx)<1.2)&(np.abs(Y-58.5)<3.6),'jais',1,0)
        s.meche((x-sx*8,63),(x,54),(x+sx*12,51),2,1.2,'laque',3,0);s.meche((80+sx*6,48),(80+sx*12,44),(80+sx*19,46),2.6,1,'laque',3.2,0);s.meche((80+sx*14,68),(80+sx*20,68),(80+sx*24,64),2,1,'laque',3.4,0)
    s.meche((80,42),(80,46),(80,51),4,1.4,'laque',3.4,0);s.forme([(76.4,75),(83.6,75),(80,80)],'jais',3,amb=2);s.ligne([(80,80),(80,83)],R[F][0]);[s.ligne([(80,83),(80+sx*7,80)],R[F][0]) for sx in(-1,1)]
    s.meche((62,92),(80,102),(98,92),5,5,'laque',2.8);disque(s,80,102,7,'cerise',3.6);s.px([77,78],[99,99],(255,255,255));return s
perso('kitsune',lambda:scene('mauve',(80,50),34,60,astre=(80,46,34,'croc'),f=lambda s:(monts(s,126,12,'violet',1.3,.4),sol(s,142,'mousse',1.2),feux(s,[(16,136,1),(144,138,1),(30,24,.7),(132,20,.7)]))),f=kitsu)
def oreilles_r(s,cx,cy=0,r='renard'):
    for sx in(-1,1): s.forme([(cx+sx*5,17),(cx+sx*12,-2),(cx+sx*17,20)],r,5,amb=2.9-.5*(sx>0));s.forme([(cx+sx*8.6,16),(cx+sx*12,5),(cx+sx*14.4,18)],'laque',3,amb=2.6,cont=0)
perso('tamamo',lambda:scene('feu',(80,40),36,0,astre=(80,40,34,'cerise'),f=lambda s:(monts(s,126,14,'roc',1.2,.6),feux(s,[(12,150,1),(148,150,1)],'spectre'))),arr=lambda s:[queue_r(s,(80+a*4,130),(80+a*22,96-abs(a)*2),(80+a*17.5,28+abs(a)*13),18,'or','laque') for a in(-4,4,-3,3,-2,2,-1,1,0)],r='sang',mo=('flamme',O[4],O[6]),cols_=('nacre','violet','nacre','or'),ceint='or',v=dict(oe='fin',so='points',bo='sourire',maq='laque',iris=((200,120,20),(255,220,90))),dos=dict(L=140),cheveux=front_longs,ch=dict(L=66),coiffe=lambda s,cx,cy=0:(oreilles_r(s,cx,0,'or'),couronne(s,cx,cy,'or','cerise',7)),G=dict(E=(39,94),H=(36,74),large=30,dou='violet',objet=eventail('noirb','cerise',-96,28,1)),D=dict(E=(39,96),H=(34,104),large=28,dou='violet',poing=2,objet=lambda s,x,y:feux(s,[(x+5,y-8,.9)],'spectre')))
def tanu(cl,chap=1,f='fourrure'):
    s=Toile(N,N);s.meche((108,150),(150,150),(146,106),26,12,f,2.6);[s.meche((120+i*9,146-i*9),(128+i*8,142-i*9),(134+i*6,150-i*10),5,3,'noirb',2) for i in range(3)]
    s.forme([(52,80),(108,80),(122,110),(118,146),(104,164),(56,164),(42,146),(38,110)],f,22,amb=2.3);disque(s,80,122,31,'chanvre',3,ry=33);s.meche((68,104),(80,99),(92,104),2,1,'chanvre',4.8,0);s.px([79,80],[132,133],R['chanvre'][1]);[s.forme(capsule((80+sx*24,158),(80+sx*32,160),9,7),f,8,amb=2.3) for sx in(-1,1)]
    bras(s,80,-1,(42,104),(34,118),f,0,f,'noirb',lambda s,x,y:(s.forme([(x-9,y-4),(x-10,y+14),(x-5,y+24),(x+6,y+24),(x+10,y+14),(x+8,y-4),(x+3,y-10),(x+3,y-16),(x-4,y-16),(x-4,y-10)],'azur',8,amb=2.6),s.forme([(x-6,y+4),(x+6,y+4),(x+6,y+15),(x-6,y+15)],'nacre',4,lisse=False,amb=3,cont=3),s.meche((x-2,y+6),(x+3,y+9),(x-2,y+13),1.8,1,'jais',1.6,0)));bras(s,80,1,(42,102),(48,80),f,0,f,'noirb',poing=3)
    if chap: paille(s,80,2,42,'ocre',30)
    [disque(s,80+sx*21,28,7,f,2.6) for sx in(-1,1)] if not chap else 0
    s.forme([(56,46),(62,34),(80,29),(98,34),(104,46),(112,58),(100,68),(88,76),(72,76),(60,68),(48,58)],f,14,amb=2.6,force=3.6);s.forme([(64,60),(72,54),(80,57),(88,54),(96,60),(92,70),(80,77),(68,70)],'chanvre',8,amb=3.1,cont=0)
    for sx in(-1,1):
        s.forme([(80+sx*4,46),(80+sx*12,40),(80+sx*22,46),(80+sx*24,57),(80+sx*14,58),(80+sx*7,54)],'noirb',6,amb=1.8,cont=0);x=80+sx*13
        if cl: s.meche((x-4,50),(x,47),(x+4,50),2,1.4,'or',4,0)
        else: disque(s,x,49,4.4,'or',4.2);disque(s,x,49,2.4,'jais',1,0);s.px([int(x)-2],[47],(255,255,255))
        [s.ligne([(80+sx*12,66+i*2),(80+sx*28,64+i*4)],R[f][5]) for i in range(2)]
    disque(s,80,60,4.6,'jais',2.4,ry=3.2);s.meche((68,65),(80,72),(92,65),2,1.6,'jais',1,0);s.forme([(74,68),(86,68),(80,74)],'gueule',3,amb=2.6);return s
perso('tanuki',lambda:scene('vert',(116,36),32,40,astre=(122,34,18,'croc'),f=lambda s:(monts(s,116,16,'foret',1.3,.7),bambous(s,[(8,4),(18,5),(152,5)],'foret',2),sol(s,140,'mousse',1.5),[s.meche((x,160),(x+2,148),(x+4,140),4,1.2,'mousse',3) for x in range(3,160,12)])),f=tanu)
def bake(cl):
    f='cendre';s=Toile(N,N);[tube(s,[(104,150),(130,140),(136,110),(128+a,84),(136+a*2,60)],7,5,f,2.6) for a in(-10,8)];feux(s,[(18,66,1),(142,40,1)],'spectre')
    s.forme([(60,74),(100,74),(114,104),(112,150),(104,176),(56,176),(48,150),(46,104)],'indigo',18,amb=2.2);cols(s,80,16,['nacre','laque','indigo'],2.6,6.2,7,.98);seme(s,s.masque([(54,100),(106,100),(110,176),(50,176)]),('vague',R['nacre'][5],O[5]));s.forme([(48,122),(112,122),(112,134),(48,134)],'laque',5,lisse=False,amb=2.4)
    bras(s,80,1,(40,100),(38,78),'indigo',24,'laque',f);bras(s,80,-1,(40,100),(38,78),'indigo',24,'laque',f)
    for sx in(-1,1): x=80+sx*38;disque(s,x,76,8,f,2.8);[s.meche((x+a,70),(x+a*1.2,65),(x+a*1.1,61),2.6,1,'croc',3) for a in(-5,0,5)];[disque(s,x+a,78,1.6,'rose',3.4,0) for a in(-3,0,3)];s.forme([(80+sx*8,30),(80+sx*20,4),(80+sx*28,34),(80+sx*22,42)],f,6,amb=2.8-.5*(sx>0));s.forme([(80+sx*14,28),(80+sx*20,14),(80+sx*24,32)],'rose',4,amb=2,cont=0)
    disque(s,80,46,27,f,2.7,ry=23);[s.meche((80+sx*18,54+i*5),(80+sx*28,56+i*6),(80+sx*(33-i*3),62+i*5),7,1,f,3-.4*(sx>0)) for sx in(-1,1) for i in range(3)];[s.meche((80+a,25),(80+a*1.1,31),(80+a*.9,36),3.4,1.4,'noirb',2,0) for a in(-9,0,9)]
    s.forme([(56,28),(80,18),(104,28),(100,33),(80,27),(60,33)],'nacre',4,lisse=False,amb=3);s.forme([(98,27),(112,30),(108,42),(99,34)],'nacre',4,amb=2.6);[s.ligne([(60+i*8,28-abs(i-2.5)*-.4),(62+i*8,31)],R['azur'][3]) for i in range(6)]
    for sx in(-1,1):
        x=80+sx*12
        if cl: s.meche((x-7,45),(x,49),(x+7,45),2.4,1.6,'jais',1,0)
        else: s.forme([(x-8,46-(sx>0)*-2),(x,38),(x+8,46-(sx<0)*-2),(x,51)],'or',6,amb=4);s.pose((np.abs(X+.5-x)<1.5)&(np.abs(Y-45)<5),'jais',1,0);s.px([int(x)-3],[42],(255,255,255))
    s.forme([(77,52),(83,52),(80,56)],'rose',2,amb=3);s.forme([(64,57),(80,60),(96,57),(90,66),(80,69),(70,66)],'gueule',4,amb=1.8);[s.meche((80+a,59),(80+a*1.05,63),(80+a,67),3.4,1,'croc',3.2) for a in(-11,11)];[s.forme([(80+a-1.6,60),(80+a+1.6,60),(80+a,63)],'croc',1.6,lisse=False,amb=3) for a in(-5,0,5)];[s.ligne([(80+sx*14,54+i*2),(80+sx*36,48+i*6)],R['nacre'][5]) for sx in(-1,1) for i in range(3)];return s
perso('bakeneko',lambda:scene('mort',f=lambda s:salle(s,.45,(24,100))),f=bake)
brouillard=lambda s,c=(120,140,190):brume(s,[(30,146,90,14,.5),(130,140,80,16,.5),(80,154,110,10,.6)],c)
tombes=lambda s:(monts(s,112,10,'fond',1.2,.4),[(s.forme([(x-8*k,y),(x-8*k,y-26*k),(x,y-32*k),(x+8*k,y-26*k),(x+8*k,y)],'roc',6*k,lisse=False,amb=2),[s.ligne([(x-2,y-22*k+i*5),(x+2,y-21*k+i*5)],R['roc'][1]) for i in range(3)]) for x,y,k in((16,138,1),(38,130,.7),(142,138,1.05),(122,130,.7))],sol(s,136,'mousse',1.1))
def spectre(cl,extra=None,**k):
    d=dict(r='plume',mo=None,cols_=('nacre','plume'),ceint=None,peau='mortg',dos=dict(L=150,fou=1),v=dict(oe='mort',so='triste',bo='triste',ne='fin',iris=((30,40,70),(70,90,140))),cheveux=front_longs,ch=dict(L=74,fou=1),coiffe=fantome,G=dict(E=(36,90),H=(30,100),large=26,dou='nacre',poing=0),D=dict(E=(36,90),H=(30,100),large=26,dou='nacre',poing=0));d.update(k);s=fig(cl,**d)
    if 'G' not in k:
        for sx in(-1,1): x=80+sx*32;s.forme(capsule((x,96),(x+sx*2,103),3.6,3.2),'mortg',4,amb=2.6);[s.forme(capsule((x+sx*2+a,104),(x+sx*2+a*1.3,113),1.6,1.1),'mortg',2,amb=2.8) for a in(-4,-1.3,1.3,4)]
    # pas de pieds : la robe se perd dans la brume
    q=(Y>118)&(B>(150-Y)/32.-.45);s.a&=~q
    if extra: extra(s)
    return s
perso('yurei',lambda:scene('mort',(110,40),30,40,astre=(120,34,15,'argent'),f=lambda s:(tombes(s),[s.meche((144+a*.4,140),(150+a,80),(120+a*2-10,30+abs(a)*2),2.4,1,'foret',2) for a in(-14,-7,0,7)],feux(s,[(22,70,.9),(140,84,.8)],'glace'),brouillard(s))),f=lambda cl:spectre(cl))
def puits(s): s.forme([(14,128),(146,128),(140,170),(20,170)],'roc',14,lisse=False,amb=2.2);[s.ligne([(16+(y%2)*0,y),(144,y)],R['roc'][1]) for y in(140,152)];[s.ligne([(x+(j%2)*12,128+j*12),(x+(j%2)*12,140+j*12)],R['roc'][1]) for j in range(3) for x in range(24,140,24)];s.forme([(8,120),(152,120),(152,130),(8,130)],'bois',5,lisse=False,amb=3.2)
def assiettes(s):
    puits(s);[(disque(s,48,120-i*4,14,'azur' if i%2 else 'plume',3,ry=4)) for i in range(5)];s.forme([(118,118),(134,113),(136,121),(122,123)],'plume',4,amb=3)
    disque(s,102,98,12,'plume',3.6);disque(s,102,98,7,'azur',4,0);cerisier(s,102,98,1,'azur')
perso('okiku',lambda:scene('nuit',(80,40),30,30,f=lambda s:(tombes(s),[s.forme([(x-3,10),(x+3,10),(x+3,130),(x-3,130)],'bois',3,lisse=False,amb=2.4) for x in(16,144)],s.forme([(4,16),(80,2),(156,16),(150,24),(80,11),(10,24)],'cuir',5,lisse=False,amb=2.2),feux(s,[(34,60,.8),(130,64,.8)],'glace'))),f=lambda cl:spectre(cl,assiettes,r='azur',mo=('fleur',R['nacre'][6],R['nacre'][5]),cols_=('nacre','azur'),coiffe=None,v=dict(oe='mort',so='triste',bo='petite',iris=((30,40,70),(70,90,140))),G=dict(E=(38,92),H=(24,100),large=22,dou='nacre',peau='mortg'),D=dict(E=(38,92),H=(30,98),large=22,dou='nacre',peau='mortg')))
def oiwa_(cl):
    def ex(s):
        s.forme([(82,24),(92,24),(94,38),(88,44),(81,38)],'sang',5,amb=2.8,cont=0);s.forme([(82,36),(92,35),(92,42),(84,43)],'mortg',3,amb=2.4,cont=3);s.meche((83,39),(87,41),(91,39),1.8,1,'jais',1,0)
        [s.meche((60+i*3,26),(56+i*2,60),(54+i*3,92),2.4,1,'jais',2.6) for i in range(2)];s.forme([(36,88),(48,82),(58,88),(57,94),(37,95)],'laque',4,amb=3);[s.meche((39+i*3,94),(39+i*3,98),(39+i*3,102),1.8,1.2,'laque',3) for i in range(6)];[s.meche((42+i*5,100),(40+i*5,112),(43+i*5,124),2,1,'jais',2.4) for i in range(3)]
    return spectre(cl,ex,r='cendre',cols_=('nacre','cendre'),coiffe=None,v=dict(oe='mort',so='triste',bo='triste',iris=((60,20,20),(140,40,40))),G=dict(E=(38,92),H=(30,98),large=22,dou='nacre',peau='mortg'))
def lampion(s): lanterne(s,128,20,1.5,'or');s.forme([(118,42),(126,40),(126,46),(119,47)],'jais',2,amb=1.4);s.forme([(131,40),(139,42),(138,47),(131,46)],'jais',2,amb=1.4);s.forme([(118,50),(138,50),(135,58),(121,58)],'gueule',3,amb=1.6);flammes(s,[(128,46,9,5)],'spectre')
perso('oiwa',lambda:scene('mort',(128,40),26,0,f=lambda s:(salle(s,.5,(24,96)),lampion(s),feux(s,[(26,50,.8)],'spectre'))),f=oiwa_)
neige_f=lambda s:(monts(s,112,20,'nuit',2.2,.5),[pin(s,x,y,k,'glace' if 0 else 'fond',2.4) for x,y,k in((14,134,2.2),(144,134,2.4),(36,132,1.2),(124,130,1.2))],s.pose(Y>134+2*np.sin(X/12.),'plume',3+B,0),flocons(s,130))
perso('yuki-onna',lambda:scene('nuit',(80,36),36,0,astre=(118,32,15,'argent'),f=neige_f),r='plume',mo=('etoile',R['glace'][3],R['glace'][5]),cols_=('glace','plume'),ceint='glace',peau='plume',v=dict(oe='dame',so='points',bo='petite',iris=((40,150,190),(170,244,255)),w=12.4),dos=dict(L=156,fou=1),cheveux=front_longs,ch=dict(L=70,fou=1),coiffe=lambda s,cx,cy=0:[s.meche((cx+a*.8,20+abs(a)*.2),(cx+a,12),(cx+a*1.4,4+abs(a)*.4),3,1,'glace',4.6) for a in(-12,-8,-4,0,4,8,12)],D=dict(E=(38,94),H=(24,68),large=30,dou='glace',poing=2),G=dict(E=(38,98),H=(26,112),large=30,dou='glace',poing=2),fin=lambda s:[(s.c.__setitem__(q,(222,244,255)),s.a.__setitem__(q,True)) for x,y,r in((100,50,5),(108,47,7),(119,45,9),(132,46,11),(146,42,12)) for q in[(np.hypot(X-x,(Y-y)*1.5)<r)&(B>np.hypot(X-x,(Y-y)*1.5)/r-.42+(x-100)/90)&(X>95)]])
perso('minokichi',lambda:scene('nuit',(30,40),30,0,f=lambda s:(neige_f(s),maison(s,30,132,1.1,2.2))),r='pecheur',mo=None,cols_=('chanvre','pecheur'),ceint='chanvre',peau='chairm',v=dict(oe='rond',so='triste',bo='neutre',ne='fin',men=.4,joues=1),oreilles=1,cheveux=front_longs,ch=dict(L=36),coiffe=lambda s,cx,cy=0:paille(s,cx,2,32,'chanvre',22),mil=lambda s:[s.meche((44+i*8,62+abs(i-4.5)*1.2),(42+i*8.4,76),(40+i*8.8,96+i%2*3),8,2.4,'ocre',2.9-.08*i) for i in range(10)],G=dict(E=(42,98),H=(42,84),large=0,objet=lambda s,x,y:hache(s,x,y,-1,.85)),D=dict(E=(40,98),H=(18,102),large=0),fin=lambda s:flocons(s,0) if 0 else [s.px([x],[y],(236,244,255)) for x,y in((60,70),(90,60),(104,90),(70,110),(96,130),(54,140))])
def tsukumo(cl):
    s=Toile(N,N)
    def oeil(x,y,r,sx=0):
        if cl: s.meche((x-r,y),(x,y+r*.6),(x+r,y),2,1.6,'jais',1,0)
        else: disque(s,x,y,r,'plume',4);disque(s,x+sx,y,r*.52,'cerise',3,0);disque(s,x+sx,y,r*.26,'jais',1,0);s.px([int(x-r*.4)],[int(y-r*.4)],(255,255,255))
    # parapluie a un oeil
    s.forme(capsule((72,104),(72,146),3,2.6),'bois',3,amb=3.2);s.forme([(70,146),(86,150),(86,155),(66,155)],'cuir',3,amb=3);s.forme([(30,106),(44,60),(72,14),(100,60),(114,106),(100,100),(86,108),(72,101),(58,108),(44,100)],'laque',18,amb=2.4,lisse=False);[s.ligne([(72,16),(x,102)],R['laque'][1]) for x in(44,58,86,100)];s.meche((38,84),(72,92),(106,84),4,4,'nacre',3,0);disque(s,72,13,3,'or',3);oeil(72,56,12);s.meche((58,78),(72,86),(86,78),3,2.4,'jais',1,0);s.meche((74,82),(80,96),(74,112),9,4,'rose',3.4)
    # luth
    s.forme([(112,150),(106,128),(114,108),(128,102),(140,110),(146,130),(138,152)],'cuir',12,amb=2.6);s.forme([(124,104),(133,104),(132,66),(126,66)],'cuir',4,lisse=False,amb=2.8);s.meche((129,68),(134,60),(142,60),5,3,'bois',3.4);[s.ligne([(126+i*2,68),(122+i*4,146)],R['or'][5]) for i in range(4)];oeil(120,124,5);oeil(134,124,5);s.meche((118,136),(127,142),(136,136),2.4,2,'jais',1,0)
    # marmite et sandale
    s.forme([(14,124),(46,124),(50,140),(42,156),(18,156),(10,140)],'noirb',11,amb=2.5);s.meche((14,124),(30,108),(46,124),2.6,2.6,'noirb',3.6);s.forme([(12,121),(48,121),(48,127),(12,127)],'noirb',3,lisse=False,amb=3.2);oeil(24,137,4.6);oeil(37,137,4.6);s.forme([(20,146),(40,146),(36,152),(24,152)],'gueule',3,amb=2);[s.meche((x,122),(x+3,114),(x-1,106),2,1,'plume',4,0) for x in(24,34)]
    s.forme([(84,152),(98,146),(110,150),(108,158),(88,161)],'chanvre',5,amb=2.8);oeil(97,152,3.4);[s.meche((x,158),(x+d,162),(x+d*2,159),2,1,'chairm',3) for x,d in((90,-3),(106,3))];lanterne(s,26,54,1.1,'or');oeil(26,68,4.4);return s
perso('tsukumogami',lambda:scene('brun',f=lambda s:(salle(s,.6,(134,40)),feux(s,[(12,100,.7),(150,90,.7)],'spectre'))),f=tsukumo)
def roku(cl):
    s=fig(cl,cx=112,cy=36,r='rose',mo=('fleur',R['nacre'][6],O[5]),cols_=('nacre','violet','nacre'),ceint='violet',v=dict(oe='dame'),G=dict(E=(38,98+30),H=(20,146),large=24,dou='violet',poing=2),D=dict(E=(36,98+30),H=(20,146),large=24,dou='violet',poing=2));k=(np.hypot((X-112)/15,(Y-76)/17)<1)&(Y<93);s.a[Y<92]&=~(np.abs(X[Y<92]-112)<16)
    P=[(112,104),(112,84),(128,62),(130,36),(108,18),(78,22),(66,44),(54,66),(30,68),(22,50),(36,34)];P=[tuple(np.mean([P[max(i-1,0)],P[i],P[min(i+1,len(P)-1)]],0)) for i in range(len(P))];tube(s,P,13,10,'porc',2.8);[s.meche((P[i][0]-3,P[i][1]-3),((P[i][0]+P[i+1][0])/2-3,(P[i][1]+P[i+1][1])/2-3),(P[i+1][0]-3,P[i+1][1]-3),1.6,1.4,'porc',6,0) for i in range(1,9)]
    t=Toile(N,N);visage(t,46,0,'porc','dame','points','sourire',cl=cl,maq='laque');edo(t,46,0,'jais','or','rose');s.c[t.a]=t.c[t.a];s.a|=t.a;return s
perso('rokurokubi',lambda:scene('mauve',f=lambda s:salle(s,.8,(138,130))),f=roku)
SU='天地仏心経無色空般若'
def ecrit(s,L,c):
    rg=np.random.default_rng(3)
    for x0,x1,y0,y1 in L:
        for x in range(x0,x1,4):
            for y in range(y0,y1,4):
                if not s.a[y,x]: continue
                for a in range(3):
                    for b in range(3):
                        if rg.random()<.48 and y+b<N: s.c[y+b,x+a]=c
def hoi(cl):
    def fin(s):
        P=R['chairm'];m=(np.abs(s.c.astype(int)-np.array(P[5])).sum(2)<6)|(np.abs(s.c.astype(int)-np.array(P[4])).sum(2)<6)|(np.abs(s.c.astype(int)-np.array(P[6])).sum(2)<6)
        g=(X%4<3)&(Y%4<3)&(((X*7+Y*13+(X//4)*(Y//4)*5)%5)<2);q=m&g&~((Y>28)&(Y<54)&(np.abs(X-80)<4)&(Y%4<2));s.c[q]=(44,34,60);[(s.forme(capsule((80+sx*13.6,35),(80+sx*14,42),2.6,3.2),'chairm',3,amb=2.9-.4*(sx>0)),s.meche((80+sx*14,35),(80+sx*15,38),(80+sx*13.6,42),1.4,1,'chairm',1.6,0)) for sx in(-1,1)]
    return fig(cl,r='cendre',mo=None,cols_=('nacre','noirb','nacre'),ceint='noirb',peau='chairm',chauve=1,v=dict(oe='clos',so='droit',bo='petite',ne='fin',men=.4),D=dict(E=(42,88),H=(40,66),large=22,dou='nacre',objet=lambda s,x,y:biwa(s,x,y,1)),G=dict(E=(42,94),H=(8,100),large=22,dou='nacre',poing=2),fin=fin)
def reduit(s,t,x,y,k=.5,teinte=None):
    n=int(N*k)
    for j in range(n):
        for i in range(n):
            u,v=int(i/k+.5/k),int(j/k+.5/k);X0,Y0=x+i,y+j
            if t.a[v,u] and 0<=X0<N and 0<=Y0<N:
                c=t.c[v,u]
                if teinte: c=R[teinte][int(np.clip(c.astype(int).sum()/765*7,0,6))]
                s.c[Y0,X0]=c;s.a[Y0,X0]=True
def guerrier():
    t=Toile(N,N);visage(t,80,30,'mortg','mort','epais','triste','fort',men=1.2);barbe(t,80,60,'jais',30,8);kabuto(t,80,30,'orage','or','cornes');return t
def morts_heike(s):
    tombes(s);feux(s,[(18,60,.8),(142,40,.8),(130,90,.6),(28,100,.6),(60,16,.6)],'glace');[reduit(s,guerrier(),x,y,.5,'glace') for x,y in((-24,60),(104,56))]
perso('hoichi',lambda:scene('nuit',(80,40),34,40,f=morts_heike),f=hoi)
perso('antoku',lambda:scene('mer',(80,10),44,0,f=lambda s:(bulles(s,40),[s.pose((np.abs(X-x-(Y*.12))<w)&(B>Y/130-.4),'eau',4.4,0) for x,w in((30,8),(76,14),(120,9))],[beau_serpent(s,P,7,'serpent','or',sx,.8) for P,sx in(([(4,150),(20,140),(12,122),(26,110)],1),([(156,154),(140,140),(150,122),(136,108)],-1))],palais(s) if 0 else 0)),cy=14,r='kaki',mo=('etoile',O[5],O[6]),cols_=('nacre','laque','nacre'),ceint='laque',w=26,v=dict(oe='grand',so='points',bo='petite',joues=1,w=12.6),cheveux=bob,dos=dict(L=100,w=17,fou=1),coiffe=lambda s,cx,cy=0:couronne(s,cx,cy,'or','cerise',12),joint=dict(dou='laque',y=112,large=26),fin=lambda s:(disque(s,80,112,5,'cerise',3.4),bulles(s,16,'eau',9)))
perso('raiko',lambda:scene('mauve',(80,36),34,40,nu=[(-6,34,28),(126,166,22)],f=lambda s:(monts(s,112,26,'violet',1.3,.6),sol(s,138,'roc',1.4))),r='laque',cols_=('nacre','laque'),ceint='or',peau='chairm',w=32,arm=('laque','or'),v=dict(oe='dur',so='epais',bo='neutre',ne='fort',men=1),bar=dict(L=57,w=5,r='jais'),cheveux=lambda s,cx,cy=0:kabuto(s,cx,cy,'laque','or','lune'),G=dict(E=(42,92),H=(44,76),large=14,objet=epee(-92,66,'or','argent','violet')),D=dict(E=(42,96),H=(34,112),large=14,objet=lambda s,x,y:(s.meche((x-12,y+2),(x,y-10),(x+12,y+2),12,9,'noirb',2.6),[s.meche((x,y-6),(x+sx*9,y-10),(x+sx*8,y-20),3.4,1,'or',3.4) for sx in(-1,1)])))
def shuten(cl):
    s=Toile(N,N);corps_oni(s,'onir');s.forme([(36,66),(60,60),(66,90),(58,140),(50,172),(18,172),(26,110)],'violet',14,amb=2.2);s.forme([(124,66),(100,60),(94,90),(102,140),(110,172),(142,172),(134,110)],'violet',14,amb=1.8);[seme(s,s.masque(P),('losange',O[4],O[6])) for P in([(36,66),(60,60),(58,140),(50,172),(18,172)],[(124,66),(100,60),(102,140),(110,172),(142,172)])];[tube(s,[(80+sx*18,62),(80+sx*17,90),(80+sx*23,136),(80+sx*30,170)],4,5,'or',3) for sx in(-1,1)]
    bras(s,80,1,(48,96),(42,84),'violet',20,'or','onir',lambda s,x,y:(s.forme([(x-19,y-12),(x+19,y-12),(x+11,y-3),(x-11,y-3)],'laque',5,amb=3),disque(s,x,y-12,18,'glace',3,1,3.6)),ep=11);bras(s,80,-1,(48,100),(44,116),'violet',20,'or','onir',lambda s,x,y:(s.forme([(x-9,y+2),(x-11,y+20),(x-6,y+30),(x+8,y+30),(x+12,y+20),(x+9,y+2),(x+4,y-6),(x+4,y-13),(x-3,y-13),(x-3,y-6)],'cuir',9,amb=2.6),s.meche((x-10,y+8),(x,y+11),(x+10,y+8),2.4,2.4,'laque',3.4)),ep=11);tete_oni(s,cl,'onir',cor=0,cri='sang');cornes(s,[((9,20),(14,6),(9,-5),8),((17,27),(30,18),(34,4),6)],'or');s.meche((80,18),(80,8),(82,-3),7,1.6,'or',3);return s
perso('shuten-doji',lambda:scene('feu',(80,40),36,0,f=lambda s:([s.forme([(x-5,-4),(x+5,-4),(x+5,170),(x-5,170)],'fer',6,lisse=False,amb=1.8) for x in(10,40,120,150)],s.forme([(0,18),(160,18),(160,28),(0,28)],'fer',6,lisse=False,amb=1.8),[andon(s,x,60,.9,'laque') for x in(25,135)],flammes(s,[(x,164,30,15) for x in(6,24,136,154)]))),f=shuten)
def kin(cl):
    s=Toile(N,N);p='hale'
    # ours derriere
    f='fourrure';s.forme([(94,72),(118,58),(142,66),(156,92),(160,170),(90,170)],f,22,amb=2.2);[disque(s,x,42,8,f,2.6) for x in(108,142)];disque(s,125,58,22,f,2.6,ry=19);disque(s,120,66,11,'cuir',3,1,8);disque(s,117,62,4,'jais',2,0,3);s.meche((110,70),(119,74),(128,69),1.8,1.4,'jais',1,0);[disque(s,x,53,2.6,'jais',1.4) or s.px([x-1],[52],(255,255,255)) if 0 else disque(s,x,53,2.6,'jais',1.4,0) for x in(114,134)]
    s.forme([(48,66),(88,66),(104,78),(102,110),(98,150),(104,176),(32,176),(38,150),(34,110),(32,78)],p,18,amb=2.3);s.forme([(48,74),(88,74),(94,96),(96,124),(68,142),(40,124),(42,96)],'laque',14,amb=2.4);[s.meche((68+sx*18,76),(68+sx*22,68),(68+sx*14,60),4,3,'laque',3) for sx in(-1,1)];disque(s,68,104,15,'nacre',3.4)
    # 金
    for a,b in(((68,93),(58,101)),((68,93),(78,101)),((63,101),(73,101)),((61,106),(75,106)),((68,101),(68,114)),((58,115),(78,115)),((62,109),(64,113)),((74,109),(72,113))): s.meche(a,((a[0]+b[0])/2,(a[1]+b[1])/2),b,2.2,1.8,'jais',1.2,0)
    bras(s,68,-1,(40,98),(38,78),p,0,p,p,lambda s,x,y:hache(s,x,y,-1,1.1),ep=10);bras(s,68,1,(40,104),(26,126),p,0,p,p,ep=10)
    visage(s,68,8,p,'grand','epais','rire','fin',cl=cl,w=15,men=1.6,joues=1);[s.forme(capsule((68+sx*16,44),(68+sx*16.4,51),2.4,2.8),p,3,amb=2.6-.4*(sx>0)) for sx in(-1,1)];s.forme([(53,38),(52,28),(60,20),(68,18),(76,20),(84,28),(83,38),(76,33),(68,35),(60,33)],'jais',8,amb=2.2);[s.meche((68+a*.6,22),(68+a,30),(68+a*1.05,37),5,2,'jais',3) for a in(-10,-5,0,5,10)];s.meche((68,20),(70,10),(78,8),8,5,'jais',2.8);s.forme([(64,15),(73,15),(72,20),(65,20)],'laque',2,lisse=False,amb=3);return s
perso('kintaro',lambda:scene('vert',(50,40),36,0,f=lambda s:(monts(s,104,18,'foret',1.4,.3),bambous(s,[(8,5),(150,5)],'foret',2),sol(s,138,'mousse',1.5))),f=kin)
def penta(s,x=80,y=44,r=38):
    P=[(x+r*math.sin(i*4*math.pi/5),y-r*math.cos(i*4*math.pi/5)) for i in range(6)];d=np.abs(np.hypot(X-x,Y-y)-r)<1.2;s.pose(d,'spectre',5,0);[tube(s,[P[i],P[i+1]],2.2,2.2,'spectre',5,0) for i in range(5)]
def talisman(s,x,y,k=1): s.forme([(x-5*k,y-10*k),(x+5*k,y-11*k),(x+6*k,y+9*k),(x-4*k,y+10*k)],'nacre',4,lisse=False,amb=3.4);s.ligne([(x-2*k,y-6*k),(x+3*k,y-6*k)],R['laque'][4]);s.ligne([(x,y-6*k),(x+1,y+6*k)],R['laque'][4]);s.ligne([(x-2*k,y),(x+3*k,y)],R['laque'][4])
perso('abe-no-seimei',lambda:scene('mauve',(80,44),34,90,f=lambda s:(penta(s),monts(s,130,8,'violet',1.3,.4),feux(s,[(14,120,.8),(146,120,.8)],'spectre'),[talisman(s,x,y,.9) for x,y in((20,60),(142,56),(30,26),(130,22))])),r='nacre',mo=('etoile',R['violet'][4],R['violet'][3]),cols_=('laque','violet','laque'),ceint='violet',v=dict(oe='fin',so='droit',bo='sourire',ne='fin',iris=((90,40,140),(220,160,255))),dos=dict(L=70,w=12),cheveux=chignon,coiffe=lambda s,cx,cy=0:eboshi(s,cx,cy,30),D=dict(E=(38,94),H=(28,78),large=30,dou='violet',objet=lambda s,x,y:talisman(s,x+1,y-15,1.2)),G=dict(E=(38,98),H=(30,108),large=30,dou='violet',poing=2,objet=lambda s,x,y:feux(s,[(x-5,y-8,.8)],'spectre')))
def araignee(cl):
    s=Toile(N,N);r='noirb'
    for sx in(-1,1):
        for a,b,c,w in(((26,86),(66,30),(78,-4),9),((30,94),(82,60),(80,40),9),((30,104),(76,100),(76,164),10),((24,112),(54,110),(48,166),10)): s.meche((80+sx*a[0]*.6,a[1]),(80+sx*b[0],b[1]),(80+sx*c[0],c[1]),w,2,r,2.8-.5*(sx>0));[s.meche((80+sx*(a[0]*.6*(1-t)**2+2*b[0]*t*(1-t)+c[0]*t*t),a[1]*(1-t)**2+2*b[1]*t*(1-t)+c[1]*t*t),)*3+(1,1,r) if 0 else None for t in()]
    disque(s,80,74,40,r,2.3,ry=38);[s.forme([(80+sx*12,48),(80+sx*28,56),(80+sx*24,72),(80+sx*10,66)],'laque',5,amb=2.6,cont=3) for sx in(-1,1)];s.forme([(72,40),(88,40),(84,58),(76,58)],'or',4,amb=2.8,cont=3);[s.meche((44+i*8,84),(42+i*8.4,74),(46+i*8,64),2,1,r,4.2,0) for i in range(10)]
    disque(s,80,112,25,r,2.6,ry=20);[s.meche((62+i*6,96),(61+i*6.2,91),(64+i*6,86),3,1,r,3.6) for i in range(7)]
    for x,y,q in((68,108,5.4),(92,108,5.4),(74,99,3.4),(86,99,3.4),(60,101,2.8),(100,101,2.8),(66,119,2.4),(94,119,2.4)):
        if cl: s.meche((x-q,y),(x,y+q*.5),(x+q,y),1.8,1.4,r,4.6,0)
        else: disque(s,x,y,q,'cerise',3.6);s.px([int(x-q*.4)],[int(y-q*.4)],(255,240,220));disque(s,x,y,q*.36,'jais',1,0)
    s.forme([(68,121),(80,118),(92,121),(88,131),(80,134),(72,131)],'gueule',4,amb=1.6);[s.meche((80+sx*8,122),(80+sx*15,134),(80+sx*5,146),6.4,1.2,'croc',3.1-.5*(sx>0)) for sx in(-1,1)];[s.ligne([(80+sx*5,146),(80+sx*5,152)],R['spectre'][5]) for sx in(-1,1)];return s
def toiles(s):
    grotte(s,80,150,170,170,0) if 0 else s.pose(Y>0,'roc',1.2+B*.9+np.exp(-((X-80)**2+(Y-60)**2)/3400)*1.6,0);C=R['argent'][4]
    for t in np.arange(0,6.28,.4488): s.ligne([(80,60),(80+math.cos(t)*150,60+math.sin(t)*150)],C)
    for q in range(16,130,13): s.ligne([(80+math.cos(t)*(q+(-3 if i%2 else 0)),60+math.sin(t)*(q+(-3 if i%2 else 0))) for i,t in enumerate(np.arange(0,6.5,.2244))],R['argent'][3])
    sol(s,146,'roc',1.6);[(disque(s,x,152,6,'croc',2.6,ry=5),s.px([x-2,x+2],[151,151],(10,8,12))) for x in(30,128)]
perso('tsuchigumo',lambda:scene('mort',f=toiles),f=araignee)
if __name__=='__main__': apercu(sys.argv[2:] or list(K)[-26:],sys.argv[1])
