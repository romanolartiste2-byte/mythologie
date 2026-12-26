"""Izanagi, Izanami, Kushinada. python3 kami2.py dossier [noms]. Les deux parents se repondent : meme aube, soleil a la jointure des deux images."""
from kami import *
R.update({
'azur':hx('060c20 14305c 1f4f8c 3478b8 5ea4d8 9cd0f0 e4f6ff'),
'rose':hx('1c0812 5c1c34 943450 c8586c e88c90 f8bcb4 ffe8e0'),
'cendre':hx('08060e 1c1828 302a3e 484058 685e78 8c84a0 bcb4cc'),
'os':hx('0c0810 3c3038 6c5a58 a08c7c ccbca0 ece2c8 fffcec'),
'spectre':hx('0c0424 2c1068 4c28b0 7a50f0 a48cff d4c8ff ffffff'),
'tendre':hx('08140c 1c3c24 305c34 50864a 80b066 b4d690 ecf8d0'),
})
HZ=102
def cerisier(s,x,y,k=1,c='rose'):
    """fleur de cerisier"""
    for i in range(5): u=-math.pi/2+i*2*math.pi/5;disque(s,x+2.5*k*math.cos(u),y+2.5*k*math.sin(u),1.9*k,c,3.9)
    s.px([int(x)],[int(y)],R['laque'][3]);s.px([int(x)+1],[int(y)],R['or'][5])
def aube(sx):
    """aube sur la mer ; sx = abscisse du soleil"""
    s=Toile(N,N);d=np.hypot(X-sx,(Y-HZ)*1.05)
    ciel(s,'100a28 22123e 441c4e 782c50 b04848 e07c40 f8b850 ffe48c',6.6-d/25+.5*(Y>84))
    for i in range(9):
        u=math.pi*(i+.5)/9;f=lambda q:(sx+q*math.cos(u),HZ-q*math.sin(u));s.meche(f(33),f(48),f(64 if i%2 else 54),3,.9,'or',3.6 if i%2 else 2.8,0)
    s.pose(d<30,'braise',5.8-d/26+B*.7,0);s.pose((d>=28.6)&(d<30.6),'or',4.6,0)
    m=Y>=HZ;y=(Y-HZ)/58;s.pose(m,'bleute',np.clip(3.4-y*2.4+B*.9+2.2*np.exp(-np.abs(X-sx)/30)*(1-y),1,6),0)
    rg=np.random.default_rng(6)
    for _ in range(80):
        a=rg.random()**1.3;yy=int(HZ+1+a*57);xx=int(rg.integers(-6,N));l=int(3+a*9);p=np.exp(-abs(xx-sx)/34);s.ligne([(xx,yy),(xx+l,yy)],R['braise'][5] if rg.random()<p*1.3 else R['bleute'][4 if rg.random()<.5 else 2])
    s.ligne([(0,HZ),(N,HZ)],R['or'][5])
    return s
def nuages(s,L,r='or',h=3,t=2.6):
    for a in L: nuage(s,*a,r,h,t)
def bijoux(s,cx,y,L,k=1): collier(s,cx,y,L,k)
# ---------------------------------------------------------------- Izanagi
def nagi_fond():
    s=aube(160);nuages(s,[(-6,30,22),(-6,18,29),(118,150,20),(134,166,27),(-6,22,78)])
    # l'ile qui se fige sous la lance
    for x0,y0,w,h in((18,154,27,10),(32,152,13,17),(6,155,9,12)):
        s.forme([(x0-w,y0+6),(x0-w*.7,y0-h*.35),(x0-w*.2,y0-h*.72),(x0+w*.1,y0-h),(x0+w*.45,y0-h*.6),(x0+w*.8,y0-h*.2),(x0+w,y0+6)],'cuir',6,lisse=False,amb=1.8,force=4,grain=.5)
    for x,y in((5,143),(24,146),(31,135),(36,140),(41,147),(12,146)): s.meche((x,y),(x+1,y-3),(x+3,y-5),2.4,1,'tendre',3,1)
    for k in range(4): s.ligne([(0+k*2,154+k*2-(k%2)),(12+k,153+k*2),(28,155+k*2),(46+k*2,153+k*2)],R['bleute'][6 if k%2==0 else 5])
    return s
def boucle(s,cx,sx,y):
    """mizura : cheveux noues en deux boucles sur l'oreille"""
    x=cx+sx*16.4;t=2.9-.5*(sx>0)
    s.meche((cx+sx*11,24),(cx+sx*18,27),(x,y),6,4,'jais',t)
    for y0,h in((y-6,8.4),(y+7,9.6)):
        s.forme([(x-4.6,y0),(x-3.4,y0-h*.6),(x,y0-h*.8),(x+3.4,y0-h*.6),(x+4.6,y0),(x+3.6,y0+h*.6),(x,y0+h*.8),(x-3.6,y0+h*.6)],'jais',5,amb=2.0-.3*(sx>0),force=4.2)
        for d in(-2,1): s.meche((x+d,y0-h*.5),(x+d-1,y0),(x+d,y0+h*.5),1.4,1,'jais',3.6-.5*(sx>0),0)
    s.forme([(x-4.4,y-1.6),(x+4.4,y-1.6),(x+4.4,y+2.4),(x-4.4,y+2.4)],'laque',2,lisse=False,amb=2.8);disque(s,x,y+.4,1.9,'jade',3.4)
def nagi(cl=0,g=0):
    s=Toile(N,N);cx=88;r='azur';O=R['or']
    # corps
    s.forme([(cx-17,60),(cx+17,60),(cx+34,68),(cx+39,98),(cx+37,170),(cx-37,170),(cx-39,98),(cx-34,68)],r,14,amb=2.0,force=4.2)
    cou(s,cx,1,'chairm',7);cols(s,cx,2,['nacre','laque','nacre',r],2.8,6.6,7.6,.98)
    # galon brode du col
    for sx in(-1,1):
        for i in range(8): u=i/7;s.px([int(cx+sx*(17-14*u))],[int(61+27*u)],O[5])
    s.forme([(cx-31,118),(cx+31,118),(cx+32,128),(cx-32,128)],'laque',4,lisse=False,amb=2.3)
    for x in range(-28,30,8): s.texte(cx+x,120,'..o..\n.ooo.\noo.oo\n.ooo.\n..o..',{'o':O[4]})
    for a,b,t in((-4,-9,3),(4,7,2.6)): s.meche((cx+a,128),(cx+b,144),(cx+b+a,166),7,5,'laque',t)
    disque(s,cx,123,6,'or',2.6);disque(s,cx,123,3.2,'jade',3.2)
    q=[]
    # bras droit de l'image : manche tombante, poing sur la hanche
    f=[(cx+18,62),(cx+33,66),(cx+46,82),(cx+56,106),(cx+58,134),(cx+50,150),(cx+36,146),(cx+30,124),(cx+27,94)]
    s.forme([(cx+33,142),(cx+50,146),(cx+59,132),(cx+62,136),(cx+53,155),(cx+34,151)],'nacre',3,amb=2.4)
    q.append((s.forme(f,r,12,amb=1.9,force=4.4),1))
    # lance ornee : hampe, lame vers la mer
    a,z=np.array((45.,-8.)),np.array((15.,130.));u=(z-a)/np.linalg.norm(z-a);v=np.array((-u[1],u[0]));p=lambda t,w:tuple(a+u*t+v*w)
    s.forme([p(0,-2.2),p(108,-2.2),p(108,2.2),p(0,2.2)],'laque',2.6,lisse=False,amb=2.4)
    for t in(14,30,46,62): s.forme([p(t,-3),p(t+4,-3),p(t+4,3),p(t,3)],'or',2.4,lisse=False,amb=2.7);disque(s,*p(t+2,0),1.5,'jade',3.6,0)
    s.forme([p(107,-3),p(114,-7.4),p(124,-5.6),p(140,0),p(124,5.6),p(114,7.4),p(107,3)],'fer',4,lisse=False,amb=3);m=s.masque([p(108,0),p(140,0),p(124,5),p(114,6.6)],False);s.pose(m,'fer',3.2+B*.8,0);s.ligne([p(110,0),p(137,0)],R['fer'][1]);s.ligne([p(114,-6),p(124,-4.6),p(136,-1)],R['fer'][6])
    s.forme([p(102,-5),p(108,-6),p(108,6),p(102,5)],'or',2.6,lisse=False,amb=2.7);disque(s,*p(105,0),2,'jade',3.4,0)
    for k,(dx,c) in enumerate(((-6,'laque'),(6,'azur'),(-9,'or'))): b=p(103,0);s.meche(b,(b[0]+dx,b[1]+8),(b[0]+dx*1.2,b[1]+20-k*3),2.6,1.2,c,3)
    # gouttes de sel lumineuses
    for x,y,k in((14.6,134.6,1.9),(14.2,140,1.4)): disque(s,x,y,k,'glace',4.4);s.px([int(x)],[int(y-k-1)],R['glace'][5])
    # bras gauche de l'image, manche large
    s.forme([(33,91),(41,96),(50,128),(61,146),(53,152),(44,136),(35,108)],'nacre',3,amb=2.8)
    q.append((s.forme([(cx-18,62),(cx-32,66),(cx-44,77),(39,87),(40,97),(47,122),(57,146),(64,142),(66,122),(cx-24,98)],r,12,amb=2.5,force=4.4),-1))
    plis(s,[((cx-34,74),(cx-40,94),(cx-34,128),2.1),((cx-26,82),(cx-28,100),(cx-30,132),2),((44,90),(48,108),(56,134),2)],r);plis(s,[((cx+34,74),(cx+44,98),(cx+46,136),1.6),((cx+28,84),(cx+34,108),(cx+40,138),1.6)],r)
    # vagues et iles brodees, coupees au bord des manches
    for m,sx in q:
        av,al=s.c.copy(),s.a.copy()
        for x,y in((36,90),(30,112),(48,116),(40,134),(27,74),(54,134)):
            x=cx+sx*x
            for a in(5,3,1):
                for w in np.linspace(math.pi,2*math.pi,14): s.px([int(round(x+a*math.cos(w)))],[int(round(y+a*math.sin(w)))],R['nacre'][5 if sx<0 else 4] if a>1 else O[5])
        s.c[~m]=av[~m];s.a[~m]=al[~m]
    # main sur la hampe
    s.forme(capsule((39,90),(33,87),4.8,4.8),'chairm',5,amb=2.5)
    for k in range(4): s.forme(capsule((22-k*.5+(k==3),80.4+k*3.7),(31.4,81.4+k*3.6),1.9,2.1),'chairm',2.6,amb=2.9)
    s.forme(capsule((34,80),(28,76.6),2.1,1.6),'chairm',2.4,amb=3)
    bijoux(s,cx,62,[(17,3),(15.6,9),(12.6,15),(8.6,19.6),(4.6,22)],1.08)
    # tete
    ovale(s,cx,1,'chairm',13,.9)
    yeux(s,cx,30,"""
........................
...BBBBB........BBBBB...
..bBBBBBBB....BBBBBBBb..
.........BB..BB.........
........................
........................
........................
..k..................k..
.kkkkkkk........kkkkkkk.
...kwIiqkk....kkqiIwk...
....wqIIw......wIIqw....
....qqqq........qqqq....
...........d............
...........d............
...........d............
.........n.dd.n.........
..........nddn..........""" if not cl else """
........................
...BBBBB........BBBBB...
..bBBBBBBB....BBBBBBBb..
.........BB..BB.........
........................
........................
........................
........................
..k.................k...
...kk....kk..kk....kk...
....kkkkkk....kkkkkk....
.....qqqq......qqqq.....
...........d............
...........d............
...........d............
.........n.dd.n.........
..........nddn..........""",((52,34,26),(176,120,64)),'chairm')
    for sx in(-1,1): s.meche((cx+sx*.8,47.6),(cx+sx*6,46.6),(cx+sx*9.4,52),2.4,1,'jais',3.3-.5*(sx>0),0)
    s.ligne([(cx-3,50),(cx+2,50)],R['laque'][2]);s.ligne([(cx-2,51),(cx+1,51)],R['laque'][4])
    s.forme([(cx-5,53),(cx+5,53),(cx+4.4,59),(cx+1.6,66),(cx,69),(cx-1.6,66),(cx-4.4,59)],'jais',4,amb=2.2,force=3.8);s.meche((cx-2,54),(cx-2.4,60),(cx-.4,67),1.6,1,'jais',4,0)
    # cheveux : raie au milieu, bandeaux lisses, deux boucles
    s.forme([(cx-13.6,38),(cx-15,27),(cx-10.5,17.4),(cx,13.8),(cx+10.5,17.4),(cx+15,27),(cx+13.6,38),(cx+11.6,31),(cx+6,27.4),(cx,24.6),(cx-6,27.4),(cx-11.6,31)],'jais',9,amb=1.8,force=3.8)
    for sx in(-1,1):
        for k in range(4): s.meche((cx+sx*.6,15.4+k*2.4),(cx+sx*(11.5-k*1.4),17.5+k*1.8),(cx+sx*(13.6-k*1.4),31-k*2),3.4,2,'jais',3.0-.25*k-.5*(sx>0),0)
        boucle(s,cx,sx,44)
    s.ligne([(cx,15),(cx,25)],R['jais'][0])
    # diademe d'or a trois pointes
    s.forme([(cx-14,24.6),(cx-7,21.4),(cx,20.6),(cx+7,21.4),(cx+14,24.6),(cx+14,28),(cx+7,24.8),(cx,24),(cx-7,24.8),(cx-14,28)],'or',2.4,lisse=False,amb=2.8)
    for dx,h in((0,13),(-7,8),(7,8)): s.forme([(cx+dx-2.8,21.6),(cx+dx-3.6,21-h*.5),(cx+dx,21-h),(cx+dx+3.6,21-h*.5),(cx+dx+2.8,21.6)],'or',3,lisse=False,amb=2.7-.3*(dx>0));disque(s,cx+dx,18-h*.24,1.5,'jade',3.6,0)
    return s
R['chairm']=hx('180c0c 603628 9c6248 c88c6a e8b896 f8d8bc fff2e2')
# ---------------------------------------------------------------- Izanami : moitie vivante, moitie squelette
def yomi():
    s=Toile(N,N);rg=np.random.default_rng(11);n=nd.gaussian_filter(rg.random((N,N)),(9,5));n=(n-n.min())/np.ptp(n)
    ciel(s,'040208 0a0614 140c26 22143e 361e60 502c8c',.2+2.4*n+2.6*np.exp(-((X-104)**2+(Y-50)**2)/2400))
    # huit eclairs, un par dieu du tonnerre
    E=[((92,-2),(97,9),(92,13),(99,24)),((108,-2),(104,12),(111,18),(106,32)),((126,-2),(121,14),(130,20),(122,40)),((144,-2),(140,10),(148,20),(139,34),(143,46)),((162,16),(150,28),(154,36),(140,52)),((162,50),(150,56),(153,64),(142,72)),((162,82),(152,86),(154,96),(145,100)),((162,114),(153,116),(156,126),(147,134))]
    for i,P in enumerate(E):
        m=s.masque([(x-1.1,y) for x,y in P]+[(x+1.1,y) for x,y in P[::-1]],False)|s.masque([(x,y-.9) for x,y in P]+[(x,y+.9) for x,y in P[::-1]],False)
        h=nd.gaussian_filter(m.astype(float),3)*4.4;s.c[(h+B*.5>.42)&~m]=(82,50,168);s.pose(m,'spectre',5.6,0)
        x,y=P[1];s.ligne([(x,y),(x-5+i%3*4,y+7),(x-3+i%3*4,y+11)],R['spectre'][4])
    # grotte : stalactites et rochers
    for x,h,w in((84,14,8),(100,24,9),(116,12,8),(134,22,10),(152,30,12)): s.forme([(x-w/2,-3),(x+w/2,-3),(x+1.4,h*.7),(x,h),(x-1.6,h*.6)],'cendre',4,lisse=False,amb=1.1,force=2.4)
    for x,y,w in((150,140,24),(132,152,20),(160,122,14)): s.forme([(x-w/2,166),(x-w*.4,y+6),(x-2,y),(x+w*.35,y+5),(x+w/2,166)],'cendre',6,lisse=False,amb=1.2,force=2.8,grain=.4)
    return s
def nami_vie(cl=0,g=0):
    s=Toile(N,N);cx=80;r='rose';O=R['or']
    s.forme([(cx-14,24),(cx+14,24),(cx+20,50),(cx+27,84),(cx+30,164),(cx-30,164),(cx-27,84),(cx-20,50)],'jais',12,amb=1.3,force=3)
    for k in range(5): s.meche((cx-12-k*.6,30),(cx-18-k*1.2,62),(cx-17-k*3.2,162),5.4,5,'jais',2.7-.25*k)
    s.forme([(cx-17,58),(cx+17,58),(cx+32,67),(cx+36,96),(cx+34,166),(cx-34,166),(cx-36,96),(cx-32,67)],r,14,amb=2.2,force=4)
    cou(s,cx,0);cols(s,cx,0,['nacre','or','nacre','azur','nacre',r],2.5,5.4,7)
    s.forme([(cx-28,112),(cx+28,112),(cx+30,168),(cx-30,168)],'nacre',9,lisse=False,amb=2.2)
    s.forme([(cx-28,106),(cx+28,106),(cx+29,117),(cx-29,117)],'azur',4,lisse=False,amb=2.4)
    for x in range(-27,28,8): s.texte(cx+x,109,'..o..\n.o.o.\no...o\n.o.o.\n..o..',{'o':O[5]})
    for x in(-22,-14,-6): s.ligne([(cx+x,119),(cx+x-3,162)],R['nacre'][2]);s.ligne([(cx+x+1,119),(cx+x-2,162)],R['nacre'][6])
    for x,y in((62,130),(72,146),(63,154)): cerisier(s,x,y,1.1,'rose')
    # manche, bras leve, paume ouverte
    for i,c in enumerate(('azur','nacre')): d=(2-i)*2.6;s.forme([(26-d,92),(36,88),(52,120),(50,150+d),(36-d*.5,152+d),(27-d,126)],c,3,amb=2.7)
    q=s.forme([(cx-18,60),(cx-31,64),(cx-43,76),(35,87),(28,96),(28,122),(37,150),(50,148),(57,128),(cx-25,100)],r,12,amb=2.5,force=4.2)
    plis(s,[((cx-33,73),(cx-42,96),(cx-38,140),2.2),((cx-26,80),(cx-28,100),(cx-27,122),2.1),((36,94),(34,112),(40,140),2.3)],r)
    av,al=s.c.copy(),s.a.copy()
    for x,y,k in((45,104,1.5),(36,122,1.3),(47,134,1.5),(55,82,1.2),(33,104,1.1)): cerisier(s,x,y,k,'nacre')
    s.c[~q]=av[~q];s.a[~q]=al[~q]
    s.forme([(24,88),(33,86.6),(36,91),(32,96),(24,95.4),(18,91)],'porc',4,amb=2.7)
    for k,(x,y) in enumerate(((9.6,84.6),(11,80.6),(14.6,78.4))): s.forme(capsule((21+k*2.2,90.6-k*.8),(x,y),2,1.3),'porc',2.2,amb=2.9)
    s.forme(capsule((29,89),(28,81),2.1,1.4),'porc',2.2,amb=3)
    # branche de cerisier dans la paume
    s.meche((26,88),(17,72),(20,52),2.6,1,'bois',4.4);s.meche((20,72),(12,66),(8,58),1.8,1,'bois',4.2);s.meche((19,66),(27,60),(30,52),1.8,1,'bois',4.2)
    for x,y,k in((20,50,1.3),(8,57,1.2),(31,51,1.2),(14,64,1.1),(26,60,1.1),(18,74,1),(23,42,.9)): cerisier(s,x,y,k)
    collier(s,cx,58,[(13.6,2.4),(12,7.6),(9.6,12.8),(6.2,17),(3.6,19.4)],1.05)
    ovale(s,cx,0);yeux(s,cx,30,"""
......................
...BBBB........BBBB...
..bBBBBb......bBBBBb..
......................
......................
......................
......................
r....................r
rRk................kRr
.rkkkkk........kkkkkr.
..kwIikq......qkiIwk..
...wqIIw......wIIqw...
......................
......................
.gg.........d.......gg
gggg........d......ggg
.gg.......nddn.....gg.
......................
........D....D........
.........llll.........
..........mm..........""" if not cl else """
......................
...BBBB........BBBB...
..bBBBBb......bBBBBb..
......................
......................
......................
......................
r....................r
rR..................Rr
.rk......k..k......kr.
..kkkkkkkk..kkkkkkkk..
...q.q.q......q.q.q...
......................
......................
.gg.........d.......gg
gggg........d......ggg
.gg.......nddn.....gg.
......................
........D....D........
.........llll.........
..........mm..........""",((104,52,28),(222,150,84)));cheveux_front(s,cx,0,'cour')
    s.forme([(cx-14,22),(cx-8,19.2),(cx,18.4),(cx+8,19.2),(cx+14,22),(cx+14,25.6),(cx+8,22.8),(cx,22),(cx-8,22.8),(cx-14,25.6)],'or',2.4,lisse=False,amb=2.8)
    for dx,h in((0,15),(-7,12),(-13,8),(7,12),(13,8)): s.forme([(cx+dx-3,20.6),(cx+dx-3.8,19.6-h*.5),(cx+dx,19.6-h),(cx+dx+3.8,19.6-h*.5),(cx+dx+3,20.6)],'or',3,lisse=False,amb=2.8);disque(s,cx+dx,17-h*.25,1.6,'jade',3.5,0)
    cerisier(s,cx-14.4,24.6,1.35);cerisier(s,cx-18,30,1.05)
    for i in range(6): s.px([cx-16],[33+i*3],O[5]);s.px([cx-16],[34+i*3],O[3])
    magatama(s,cx-16,52,-1,'jade',.7)
    return s
def tube(s,P,w0,w1,r,t,cont=1):
    """os courbe, de largeur reguliere, eclaire par le haut a gauche"""
    P=np.array(P,float);L=len(P)-1;o=[]
    for u in np.linspace(0,L,12*L+1):
        i=min(int(u),L-1);f=u-i;a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,L)];o.append(.5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3))
    o=np.array(o);D=np.gradient(o,axis=0);n=np.stack([-D[:,1],D[:,0]],1)/(np.linalg.norm(D,axis=1)[:,None]+1e-6);w=np.linspace(w0,w1,len(o))[:,None]/2
    m=s.masque(np.concatenate([o+n*w,(o-n*w)[::-1]]),False);s.pose(m,r,s.vol(m,max(w0,w1)/2+.4,amb=t,force=3.4),cont);return m
def nami_mort(cl=0,g=0):
    s=Toile(N,N);cx=80;r='cendre';W=R['os'];rg=np.random.default_rng(2)
    # cheveux defaits, meches rares
    for i,(x1,x2,y2,w) in enumerate(((20,24,120,5),(24,33,104,4.4),(18,17,132,5),(28,42,86,3.6),(22,29,140,4),(30,46,66,2.8))): s.meche((cx+11,26+i),(cx+x1,56),(cx+x2,y2),w,1,'cendre',1.6-.12*i)
    # lambeaux de la robe, tombee derriere le bras
    lam=[(cx+20,60),(cx+31,62),(cx+42,70),(127,82),(131,100),(127,98),(130,116),(125,112),(126,134),(120,124),(118,148),(113,132),(109,158),(105,138),(100,150),(98,120),(100,90)]
    q=s.forme(lam,r,10,lisse=False,amb=1.5,force=3.6)
    plis(s,[((cx+40,74),(cx+46,96),(cx+42,128),1.2),((cx+34,90),(cx+38,112),(cx+34,138),1.1)],r)
    av,al=s.c.copy(),s.a.copy()
    for x,y,k in((124,92,1.2),(121,112,1.4),(112,126,1.3),(106,112,1.2)):
        for i in range(5): u=-math.pi/2+i*2*math.pi/5;s.px([int(x+2.6*k*math.cos(u)),int(x+1.6*k*math.cos(u))],[int(y+2.6*k*math.sin(u)),int(y+1.6*k*math.sin(u))],R['rose'][2])
    s.c[~q]=av[~q];s.a[~q]=al[~q]
    # interieur du corps : vide noir
    s.pose(s.masque([(cx-16,58),(cx+16,60),(cx+25,68),(cx+28,92),(cx+24,110),(cx+10,116),(cx+8,130),(cx+20,136),(cx+20,166),(cx-20,166),(cx-20,130),(cx-28,92),(cx-24,66)]),'jais',1+(B>.3),1)
    # cotes du fond, dans l'ombre
    for i in range(7): y=70+i*6;l=(15,19,22,24,24,22,18)[i];tube(s,[(cx+3,y-2),(cx+l*.6,y-3),(cx+l*.95,y+2)],2,1.6,'os',.2,0)
    # colonne : vertebres a ailettes
    for y in range(51,136,6):
        w=3.6 if y<66 else 4.6;s.forme([(cx-w-3,y+1.6),(cx-w+.6,y+.4),(cx+w-.6,y+.4),(cx+w+3,y+1.6),(cx+w,y+3.4),(cx-w,y+3.4)],'os',2,lisse=False,amb=1.9);s.forme([(cx-w,y),(cx+w,y),(cx+w-.6,y+2.4),(cx+w,y+4.8),(cx-w,y+4.8),(cx-w+.6,y+2.4)],'os',3,lisse=False,amb=2.6)
    # cage thoracique : cotes de devant accrochees au sternum, puis cotes flottantes
    for i in range(9):
        y=71+i*5.1;l=(15,19.4,22.6,25,26.4,26.6,25.4,22.6,18)[i]
        a=(cx+2,y+1) if i<5 else (cx+(4,8,12,14)[i-5],y+(1,0,0,1)[i-5])
        P=[a,(cx+l*.55,y+3.4),(cx+l*.88,y+1.6),(cx+l,y-3),(cx+l*.95,y-6)] if i<7 else [a,(cx+l*.82,y+.6),(cx+l,y-4),(cx+l*.96,y-6)]
        tube(s,P,2.5,1.9,'os',2.7-.06*i)
    tube(s,[(cx+2,94),(cx+6,99),(cx+12,105),(cx+15,112)],2,1.4,'os',2.0)
    s.forme([(cx-4.4,66),(cx+4.4,66),(cx+3.4,73),(cx+3.8,92),(cx+1.4,98),(cx,103),(cx-1.4,98),(cx-3.8,92),(cx-3.4,73)],'os',3,lisse=False,amb=2.8)
    for y in(73,79,85): s.ligne([(cx-3,y),(cx+3,y)],W[2])
    # bassin, haut du femur
    s.forme([(cx-4,133),(cx+4,133),(cx+9,130),(cx+17,125.6),(cx+25,129),(cx+27,138),(cx+22,146),(cx+17,150),(cx+15,157),(cx+7,160),(cx+2,157),(cx-2,157),(cx-27,138)],'os',6,amb=2.3,force=3.8)
    s.ligne([(cx+12,129),(cx+18,127),(cx+24,131)],W[6]);s.pose(s.masque([(cx+7,150),(cx+12,149),(cx+13,153),(cx+9,156),(cx+6,154)]),'jais',1,1);tube(s,[(cx+4,142),(cx+10,145),(cx+17,143)],1.4,1.2,'os',1,0)
    for x,y in((cx+2,138),(cx+2,143),(cx+2,148)): s.px([x,x+1],[y,y],W[1])
    disque(s,cx+21,146,3.8,'os',2.9);tube(s,[(cx+22,148),(cx+26,153),(cx+25,172)],4.6,4.4,'os',2.5)
    # clavicule, omoplate, epaule
    s.forme([(cx+21,64),(cx+30,66),(cx+27,78),(cx+22,86),(cx+19,74)],'os',4,amb=1.3)
    tube(s,[(cx+3,67),(cx+10,63.4),(cx+18,65),(cx+28,62.6)],3,3.4,'os',2.9);disque(s,cx+30,67,4.2,'os',2.9)
    # bras : humerus, coude, radius et cubitus
    tube(s,[(cx+31,70),(cx+33,84),(cx+36,102)],3.6,3.2,'os',2.7);disque(s,cx+35,104,3.1,'os',2.8);disque(s,cx+38.6,103,2.6,'os',2.8)
    tube(s,[(cx+37,107),(125,104.6),(135,97.6)],2.4,2.2,'os',2.2);tube(s,[(cx+38,102.6),(125,99),(133.6,92.6)],2.6,2.4,'os',2.8)
    # feu des morts
    for a,b,c,w,t in(((140,78),(132,62),(141,46),8,2.8),((142,78),(152,64),(147,50),6.4,2.6),((137,76),(128,68),(131,56),5,2.6),((141,78),(142,66),(143,57-(g%2)),6,4.2)): s.meche(a,b,c,w,1,'spectre',t,2)
    disque(s,141,73,3.4,'spectre',5.4,0)
    # main ouverte : poignet, paume en os separes, cinq doigts
    for x,y in((134.4,95.4),(137.4,96),(135,92),(138.4,92.6)): disque(s,x,y,1.9,'os',2.7)
    for a,b,c,d in(((140,95),(145.6,92.6),(150.4,88.4),(153,84)),((139.6,92.4),(145,87.6),(148.8,82),(150,77.4)),((138,90.6),(142,84),(144.6,78),(145,73)),((135.6,89.8),(137.4,83),(138.6,77.4),(138.2,73)),((133,91),(130,86.6),(129.4,82),(130.6,78))):
        for (p,z),w in zip(((a,b),(b,c),(c,d)),(1.25,1.05,.8)): s.forme(capsule(p,z,w,w*.9),'os',1.6,amb=2.9)
        for p in(b,c): s.px([int(p[0])],[int(p[1])],W[2])
    # collier brise
    for x,y,k in((13.6,60.4,1),(12,65.6,0),(9.6,70.8,1)): (magatama(s,cx+x,y,1,'jade',.8) if not k else disque(s,cx+x,y,1.9,'jade',2.2))
    # crane
    s.forme([(cx-13,34),(cx-12,24),(cx-6,18.4),(cx,17),(cx+6,18.4),(cx+12,24),(cx+13,34),(cx+12,40),(cx+10.6,43.6),(cx+8,45),(cx+7,48),(cx-7,48),(cx-8,45),(cx-10.6,43.6),(cx-12,40)],'os',12,amb=2.4,force=3.2)
    s.forme([(cx-9.8,45),(cx-7,48),(cx+7,48),(cx+9.8,45),(cx+9.4,51),(cx+6,55.4),(cx,56.4),(cx-6,55.4),(cx-9.4,51)],'os',5,amb=2.1,force=3.4)
    K=W[0]
    for sx in(-1,1):
        m=s.masque([(cx+sx*2.4,35.4),(cx+sx*4,32.4),(cx+sx*8,31.6),(cx+sx*11,34),(cx+sx*10.6,39),(cx+sx*7.4,41.6),(cx+sx*3.6,40)]);s.pose(m,'jais',1,3 if 0 else 1)
        s.meche((cx+sx*2,33),(cx+sx*7,29.6),(cx+sx*12,33),1.8,1,'os',4.2,0);s.meche((cx+sx*4,42.8),(cx+sx*9,43.4),(cx+sx*12,39),1.6,1,'os',4,0)
        if not cl: disque(s,cx+sx*6.8,36.8,1.9,'spectre',4.2,0);s.px([int(cx+sx*6.8)],[36],(255,255,255))
        else: s.ligne([(cx+sx*5,37),(cx+sx*8.4,37)],R['spectre'][3])
        s.px([int(cx+sx*9.6)]*2,[46,47],W[2])
    s.pose(s.masque([(cx,38.6),(cx+2.6,43.4),(cx+1.4,45),(cx,43.6),(cx-1.4,45),(cx-2.6,43.4)],False),'jais',1,0)
    s.pose((Y>=47)&(Y<=51)&(np.abs(X+.5-cx)<8),'os',np.where(Y<50,5,4),0);s.ligne([(cx-8,49),(cx+7,49)],K)
    for x in range(-8,9,3): s.ligne([(cx+x,47),(cx+x,51)],W[1])
    s.ligne([(cx+3,19),(cx+6,23),(cx+5,26),(cx+9,29)],W[1]);s.ligne([(cx+6,23),(cx+9,22)],W[1])
    # restes de coiffure et couronne ternie, cassee
    for i,(a,b,c,w) in enumerate((((6,18),(17,22),(18,44),3.6),((3,17),(14,16),(21,34),3),((9,20),(16,30),(14,52),2.6),((1,17),(8,12),(18,14),2))): s.meche((cx+a[0],a[1]),(cx+b[0],b[1]),(cx+c[0],c[1]),w,1,'cendre',2.4-.2*i)
    s.forme([(cx-14,22),(cx-8,19.2),(cx,18.4),(cx+8,19.2),(cx+14,22),(cx+14,25.6),(cx+8,22.8),(cx,22),(cx-8,22.8),(cx-14,25.6)],'bronze',2.4,lisse=False,amb=1.7)
    for dx,h in((0,15),(7,7),(13,8)): s.forme([(cx+dx-3,20.6),(cx+dx-3.8,19.6-h*.5),(cx+dx+(dx==7)*2,19.6-h),(cx+dx+3.8,19.6-h*.5),(cx+dx+3,20.6)],'bronze',3,lisse=False,amb=1.7)
    s.px([cx+7,cx+8],[14,16],R['bronze'][0]);disque(s,cx+13,15,1.5,'jais',1.2,0)
    return s
def nami_total(cl=0,g=0):
    a=aube(0);nuages(a,[(6,34,20),(-6,16,27),(-6,20,34)]);colle(a,nami_vie(cl,g))
    z=yomi();colle(z,nami_mort(cl,g));a.c[:,80:]=z.c[:,80:]
    # frontiere : un trait de lumiere, net, du ciel au sol
    a.c[:,79]=[255,236,170];a.c[:,80]=[24,10,48]
    return a.c
# ---------------------------------------------------------------- Kushinada
def kushi_fond():
    s=Toile(N,N);rg=np.random.default_rng(9);ciel(s,'0c0c28 1e1442 3e2058 6c3064 a44a68 d8786c f4b084',6.2-(1-Y/92)*6.6)
    for _ in range(34): x,y=rg.integers(0,N),rg.integers(0,40);s.c[y,x]=[(200,190,230),(255,240,230)][rg.integers(2)]
    f=74+7*np.sin(X/19.+1)+4*np.sin(X/8.);s.pose((Y>f)&(Y<112),'prune',2.6+B*.8,0);s.ligne([(x,int(74+7*math.sin(x/19+1)+4*math.sin(x/8))) for x in range(N)],R['prune'][5])
    f=86+5*np.sin(X/13.+3)+3*np.sin(X/5.);s.pose((Y>f)&(Y<112),'bleute',1.6+B*.8,0)
    # petit grenier sur pilotis, comme les sanctuaires d'Izumo
    x,y=136,99
    for d in(-9,-3,3,9): s.forme([(x+d-1,y-8),(x+d+1,y-8),(x+d+1,y+2),(x+d-1,y+2)],'bois',1.6,lisse=False,amb=3)
    s.forme([(x-11,y-20),(x+11,y-20),(x+11,y-8),(x-11,y-8)],'bois',4,lisse=False,amb=3.2);s.forme([(x-3,y-17),(x+3,y-17),(x+3,y-8),(x-3,y-8)],'braise',3,lisse=False,amb=3.4)
    s.forme([(x-16,y-18),(x-8,y-33),(x+8,y-33),(x+16,y-18),(x+10,y-20),(x-10,y-20)],'riz',6,lisse=False,amb=1.5,force=3)
    for d in(-6,-2,2,6): s.ligne([(x+d,y-32),(x+d*1.6,y-20)],R['riz'][2])
    for q in(-1,1): s.ligne([(x+q*6,y-30),(x+q*11,y-40)],R['bois'][6]);s.ligne([(x+q*7,y-30),(x+q*12,y-40)],R['bois'][3])
    # rizieres : eau rose, diguettes, plants
    for i,y in enumerate((99,108,119,133,149)):
        g=y+2*np.sin(X/(15+i*4.)+i*2);s.pose(Y>=g,'prune',np.clip(1.7+B*.8+.7*(i<1)-.15*i+2.2*np.exp(-np.abs(X-30)/12)*(i<3),1,5),0);s.pose(np.abs(Y-g)<1.4,'tendre',2.6+(X%5<2),0)
        for x in range(2+i*2,N,7+i):
            a=int(y+2*math.sin(x/(15+i*4)+i*2)+4+i);h=3+i
            for q in(-1,0,1): s.ligne([(x,a+h),(x+q*(1+i//2),a)],R['tendre'][3+(q==0)])
    nuages(s,[(-6,30,20),(-6,20,27),(120,152,16),(136,166,23)],'rose',2.8,2.2)
    return s
def kushi(cl=0,g=0):
    s=Toile(N,N);cx=80;r='tendre';O=R['or'];r2='rose'
    s.forme([(cx-14,24),(cx+14,24),(cx+21,50),(cx+29,84),(cx+33,166),(cx-33,166),(cx-29,84),(cx-21,50)],'jais',12,amb=1.3,force=3)
    for sx in(-1,1):
        for k in range(5): s.meche((cx+sx*(12+k*.6),30),(cx+sx*(19+k*1.2),62),(cx+sx*(18+k*3.6),164),5.4,5,'jais',2.7-.25*k-.5*(sx>0))
    s.forme([(cx-16,58),(cx+16,58),(cx+30,67),(cx+34,96),(cx+33,168),(cx-33,168),(cx-34,96),(cx-30,67)],r,14,amb=2.2,force=4)
    cou(s,cx,0);cols(s,cx,0,['nacre','rose','nacre','laque','nacre',r],2.5,5.4,7)
    s.forme([(cx-27,112),(cx+27,112),(cx+30,168),(cx-30,168)],'rose',9,lisse=False,amb=2)
    for x in range(-24,26,8): s.ligne([(cx+x,113),(cx+x*1.15,166)],R['rose'][2]);s.ligne([(cx+x+1,113),(cx+x*1.15+1,166)],R['rose'][5])
    # gerbe de riz tenue en biais contre l'epaule
    a,z=np.array((94.,146.)),np.array((50.,62.));u=(z-a)/np.linalg.norm(z-a);v=np.array((-u[1],u[0]));p=lambda t,w:tuple(a+u*t+v*w)
    q=[]
    for sx in(-1,1):
        f=lambda P:[(cx+sx*x,y) for x,y in P]
        for i,c in enumerate(('nacre','rose','nacre')):
            d=(3-i)*2.4;s.forme(f([(15-d*.5,118-d*.3),(24,112),(40,132),(36,166),(18-d,168),(12-d*.6,142)]),c,3,amb=2.6-.5*(sx>0))
        m=s.forme(f([(17,60),(29,64),(41,80),(50,106),(54,134),(51,168),(19,168),(15,144),(16,120),(25,108),(27,90)]),r,12,amb=2.5-.45*(sx>0),force=4.2);q.append((m,sx))
        plis(s,[(f([(32,72)])[0],f([(42,98)])[0],f([(43,152)])[0],2.4-.4*(sx>0)),(f([(27,84)])[0],f([(29,112)])[0],f([(26,154)])[0],2.2-.4*(sx>0)),(f([(23,70)])[0],f([(28,86)])[0],f([(27,102)])[0],2.2-.4*(sx>0))],r)
    for m,sx in q:
        av,al=s.c.copy(),s.a.copy()
        for x,y,k in((37,90,1.5),(45,116,1.4),(30,128,1.6),(42,144,1.5),(27,150,1.3),(27,74,1.2)): cerisier(s,cx+sx*x,y,k,'rose' if int(y)%4 else 'nacre')
        for x,y in((34,106),(47,130),(33,140),(40,78)):
            for d in(0,1,2): s.ligne([(cx+sx*x,y+d*3),(cx+sx*(x+3),y-2+d*3)],R['tendre'][5 if sx>0 else 2])
        s.c[~m]=av[~m];s.a[~m]=al[~m]
    s.forme([p(-14,-9),p(6,-6),p(23,-4),p(44,-6.6),p(66,-11),p(70,0),p(66,11),p(44,6.6),p(23,4),p(6,6),p(-14,9)],'riz',7,lisse=False,amb=1.8,force=3.6)
    for i in range(-4,5): s.ligne([p(-13,i*2),p(6,i*1.3),p(23,i*.8),p(44,i*1.4),p(68,i*2.4)],R['riz'][2 if i%2 else (5 if i<1 else 4)])
    for i,(w,l,h) in enumerate(((-20,86,16),(17,88,16),(-13,96,9),(11,98,8),(-5,102,2),(4,103,1),(-25,74,22),(23,76,24))):
        b=p(62,w*.35);m=p(l,w*.7);c=(p(l,w*1.3)[0],p(l,w*1.3)[1]+h);s.meche(b,m,c,1.8,1,'riz',2.4)
        for k in range(7):
            t=.4+.6*k/6;x=(1-t)**2*b[0]+2*t*(1-t)*m[0]+t*t*c[0];y=(1-t)**2*b[1]+2*t*(1-t)*m[1]+t*t*c[1]
            for e in(-1,1): disque(s,x+e*1.5,y+.8+.4*e,1.6,'riz',3.4-.4*(i%2),1,2.2)
    s.forme([p(20,-6),p(26,-6),p(26,6),p(20,6)],'laque',2.6,lisse=False,amb=2.7);c=p(23,-2);s.meche(c,(c[0]+8,c[1]+7),(c[0]+7,c[1]+18),2.6,1.4,'laque',3);s.meche(c,(c[0]+3,c[1]+9),(c[0]+1,c[1]+19),2.6,1.4,'laque',2.6)
    # mains : une sous la gerbe, une devant
    for (x,y),(dx,dy),sx in(((95,134),(-9,-3),1),((67,112),(9,5),-1)):
        s.forme(capsule((x+sx*5,y+2),(x,y),4.4,4.4),'porc',5,amb=2.5)
        for k in range(4): s.forme(capsule((x-sx*1,y-5.4+k*3.4),(x+dx,y-6+dy*.4+k*3.4),1.9,1.6),'porc',2.4,amb=2.9)
    for i,(x,h) in enumerate(((13.6,2.4),(11.8,8),(8.6,13),(4.4,16))):
        for sx in(-1,1): disque(s,cx+sx*x,58+h,1.8,'jade' if i%2==0 else 'rose',3.2-.4*(sx>0))
    magatama(s,cx-.6,77,1,'jade',1.2)
    ovale(s,cx,0,'porc',12.4);yeux(s,cx,30,"""
......................
......................
...BBBB........BBBB...
...bBBBb......bBBBb...
......................
......................
......................
..kkkk..........kkkk..
.kkkkkk........kkkkkk.
.k.kIikk......kkiIk.k.
...wIIiw......wiIIw...
...wIIIw......wIIIw...
....qqq........qqq....
......................
.gg.........d.......gg
gggg........d......ggg
ggg.......nddn.....ggg
......................
........D....D........
.........lmml.........
..........mm..........""" if not cl else """
......................
......................
...BBBB........BBBB...
...bBBBb......bBBBb...
......................
......................
......................
......................
......................
.k.......k..k.......k.
..kkkkkkk....kkkkkkk..
....q.q........q.q....
......................
......................
.gg.........d.......gg
gggg........d......ggg
ggg.......nddn.....ggg
......................
........D....D........
.........lmml.........
..........mm..........""",((92,44,30),(214,136,84)));cheveux_front(s,cx,0,'cour')
    # grand peigne laque et or, dents dans les cheveux
    for i in range(11): x=cx-10+i*2;s.ligne([(x,14),(x,20-abs(i-5)*.3)],R['laque'][2]);s.ligne([(x+1,14),(x+1,19)],R['jais'][0])
    s.forme([(cx-14,15),(cx-13.4,8),(cx-8,3),(cx,1.4),(cx+8,3),(cx+13.4,8),(cx+14,15),(cx+8,13.6),(cx,13),(cx-8,13.6)],'laque',6,amb=2.3,force=4)
    s.ligne([(cx-12,8),(cx-7,4),(cx,3),(cx+7,4),(cx+12,8)],O[5]);s.ligne([(cx-13,14),(cx-7,12),(cx,12),(cx+7,12),(cx+13,14)],O[4])
    cerisier(s,cx,8,1.2,'nacre');cerisier(s,cx-7.4,9.4,.9,'nacre');cerisier(s,cx+7.4,9.4,.9,'nacre')
    cerisier(s,cx+14.6,24,1.4);cerisier(s,cx+17.4,30,1.1);cerisier(s,cx+12,19.6,.9);s.meche((cx+16,32),(cx+20,40),(cx+17,48),1.4,1,'tendre',3.6)
    return s
K.update({'izanagi':(nagi_fond,nagi),'izanami':(None,nami_total),'kushinada':(kushi_fond,kushi)})
def portrait(n,cl=0,g=0):
    if n=='izanami': return nami_total(cl,g)
    s=K[n][0]();colle(s,K[n][1](cl,g));return s.c
def planche(L,f,k=5):
    o=Image.new('RGB',((N*k+10)*len(L)-10,N*k+200),(20,16,24))
    for i,n in enumerate(L):
        a,b=portrait(n),portrait(n,1);x=i*(N*k+10);o.paste(Image.fromarray(a).resize((N*k,N*k),0),(x,0));e=8 if n=='izanagi' else 0
        for j,c in enumerate((a,b)): o.paste(Image.fromarray(c[:84,38+e:122+e]).resize((168,168),0),(x+200+j*230,N*k+16))
    o.save(f)
if __name__=='__main__': planche(sys.argv[2:] or ['izanagi','izanami','kushinada'],sys.argv[1]+'/trois2.png')
