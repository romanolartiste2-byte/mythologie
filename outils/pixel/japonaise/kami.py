"""Portraits des kami, 160 x 160. python3 kami.py dossier [noms] -> apercus. Meme famille : jade, visage d'estampe, trois couleurs."""
import sys
from inari import *
R.update({
'nacre':hx('16100e 6a5650 a89488 d4c4b4 f0e6d8 fcf8ee ffffff'),
'argent':hx('06081a 283458 4c5c88 7c90b8 b0c0dc dce6f6 ffffff'),
'indigo':hx('04061a 0a1030 121c4c 1e2e70 30489a 5474c4 9cb8ec'),
'orage':hx('030e10 0a2428 123c40 1c5a5a 2e8078 5cb0a0 b0e8d4'),
'hale':hx('140806 54241c 8a4630 b46c48 d89868 f0c090 ffe8c4'),
'ecaille':hx('020a08 06201a 0c382a 14543a 247a4e 4aa868 a0e08c'),
})
N=160;Y,X=np.mgrid[0:N,0:N]
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
B=BAY[Y%4,X%4]
class Toile(Toile):
    def vol(s,m,ray=6,**k):
        # une forme coupee par le bas de l'image continue dessous : pas d'ombre sur le bord
        if not m[-1].any(): return super().vol(m,ray,**k)
        h=s.H;return super().vol(np.vstack([m,np.repeat(m[-1:],24,0)]),ray,**k)[:h]
def ciel(s,cols,t):
    C=np.array(hx(cols));s.a[:]=True;s.c[:]=C[np.clip(np.rint(t+B*.95),0,len(C)-1).astype(int)]
def nuage(s,x0,x1,y,r='or',h=3,t=2.6):
    """nuage de paravent, a bouts ronds, en deux bandes"""
    s.forme([(x0,y),(x0+3,y-h),(x1-3,y-h),(x1,y),(x1-3,y+h),(x0+3,y+h)],r,h+1,cont=1,amb=t,force=2.4)
    s.ligne([(x0+4,y-h+1),(x1-5,y-h+1)],R[r][5])
def ombre(s,p,dx=3,dy=3,k=.5):
    om=np.zeros_like(p.a);om[max(dy,0):,max(dx,0):]=p.a[:N-max(dy,0),:N-max(dx,0)];s.c[om]=(s.c[om]*np.array([k*.8,k*.86,k*1.15])).astype(np.uint8)
def colle(s,p): ombre(s,p);s.c[p.a]=p.c[p.a]
def collier(s,cx,y,L,k=1):
    """rang de jade : perles et magatama alternes, plus grand au milieu"""
    for i,(x,h) in enumerate(L):
        for sx in(-1,1):
            if i%2: magatama(s,cx+sx*x,y+h,sx,'jade',.82*k)
            else: disque(s,cx+sx*x,y+h,1.9*k,'jade',3.3-.4*(sx>0))
    magatama(s,cx-.6,y+L[-1][1]+2.4,1,'jade',1.35*k)
def yeux(s,cx,y,art,iris,peau='porc',extra={}):
    P=R[peau];J=R['jais'];L=R['laque']
    pal={'k':J[0],'q':P[1],'b':J[3],'B':J[2],'r':L[4],'R':L[5],'l':L[2],'m':L[4],'w':(255,253,248),'I':iris[0],'i':iris[1],'n':P[3],'d':P[4],'D':P[2],'h':P[6],'g':(246,194,176),**extra}
    A=art.strip('\n').split('\n');s.texte(int(cx-len(A[0])/2),int(y),'\n'.join(A),pal)
def ovale(s,cx,y,peau='porc',w=12.6,men=0):
    """visage d'estampe : trois tons, ombre a droite et sous les cheveux ; men = machoire plus carree"""
    yy,xx=Y+.5,X+.5;k=w/12.6
    m=s.masque([(cx-12.4*k,27+y),(cx,22+y),(cx+12.4*k,27+y),(cx+12.6*k,36+y),(cx+(11.8+men*.5)*k,42+y),(cx+(9.6+men)*k,47.6+y),(cx+(6+men)*k,51.8+y),(cx+(2.2+men)*k,53.8+y),(cx-(2.2+men)*k,53.8+y),(cx-(6+men)*k,51.8+y),(cx-(9.6+men)*k,47.6+y),(cx-(11.8+men*.5)*k,42+y),(cx-12.6*k,36+y)])
    u=(xx-cx)/w;v=(yy-(38+y))/15;di=nd.distance_transform_edt(m);bas=(yy>43+y)
    t=np.where((u>.55)&(di<4)|bas&(di<2.6)&(u>-.35),4,5);t=np.where((np.hypot((u+.12)/.5,(v+.62)/.22)<1)|(np.hypot((u+.5)/.24,(v-.28)/.13)<1),6,t);t=np.where(v<-.72,4,t);t=np.where(bas&(di<1.5)&(u>.1),3,t)
    s.pose(m,peau,t,1);return m
def cou(s,cx,y,peau='porc',w=6):
    s.forme([(cx-w,46+y),(cx+w,46+y),(cx+w+1,58+y),(cx+w+5,63+y),(cx,75+y),(cx-w-5,63+y),(cx-w-1,58+y)],peau,6,amb=1.7,force=3)
    co=(np.abs(X+.5-cx)<w)&(Y>49+y)&(Y<72+y);fb=57.4+y-((X+.5-cx)/w)**2*2.4;s.pose(co,peau,np.where(Y+.5<fb,2,np.where(X-cx>2.6,3,4)),0)
def cols(s,cx,y,L,ep=2.6,o0=5.6,w0=7,bas=1.05):
    """cols croises, le dernier de L est la robe"""
    n=len(L)-1
    for i,c in enumerate(L):
        o=o0+i*ep;w=ep+1.2 if i<n else w0
        s.forme([(cx+o,55+y),(cx+o+w,57+y),(cx-3+(o+w)*.18,79+y+o*bas+w*.9),(cx-5+o*.1,77+y+o*bas)],c,3,lisse=False,amb=2.0,cont=1)
        s.forme([(cx-o,55+y),(cx-o-w,57+y),(cx+2-(o+w)*.1,80+y+o*bas+w*.9),(cx+4,76+y+o*bas)],c,3,lisse=False,amb=2.7,cont=1)
def plis(s,L,r):
    for a,b,c,t in L: s.meche(a,b,c,2.6,1.1,r,t,0)
# ---------------------------------------------------------------- Amaterasu
def ama_fond():
    s=Toile(N,N);cx,cy=80,47;d=np.hypot(X-cx,Y-cy);a=np.arctan2(Y-cy,X-cx)
    ciel(s,'0c0820 1c0e34 3a1640 6c2240 a83c38 dc7030 f8b048',6.3-d/15.5)
    # rayons fins, ondulants, de longueurs inegales
    for i in range(32):
        u=i*2*math.pi/32+.098;l=(66 if i%2 else 52)+4*math.sin(i*2.4);p=lambda q,e=0:(cx+q*math.cos(u+e),cy+q*math.sin(u+e))
        s.meche(p(36),p(l*.72,.05 if i%2 else -.05),p(l),3.4 if i%2 else 2.4,.9,'or',3.4 if i%2 else 2.6,0)
    s.pose(d<37,'braise',5.7-d/30+B*.8,0);s.pose((d>=35.4)&(d<38),'or',4.4-(X-cx)/22,1);s.pose((d>=31.6)&(d<32.6),'or',3.4,0)
    for x0,x1,y in((-6,34,92),(-6,20,99),(128,166,86),(142,166,93),(-6,14,20),(146,166,26),(140,152,33)): nuage(s,x0,x1,y)
    return s
def ama(cl=0,g=0):
    s=Toile(N,N);cx=80;O=R['or'];L=R['laque'];b=0;r='nacre'
    # chevelure jusqu'au bas
    s.forme([(cx-14,24),(cx+14,24),(cx+20,50),(cx+27,84),(cx+31,164),(cx-31,164),(cx-27,84),(cx-20,50)],'jais',12,amb=1.3,force=3)
    for sx in(-1,1):
        for k in range(5): s.meche((cx+sx*(12+k*.6),30),(cx+sx*(18+k*1.2),62),(cx+sx*(17+k*3.4),162),5.4,5,'jais',2.7-.25*k-.5*(sx>0))
    # robe blanche, epaules
    m=s.forme([(cx-17,58),(cx+17,58),(cx+32,67),(cx+36,96),(cx+34,164),(cx-34,164),(cx-36,96),(cx-32,67)],r,14,amb=2.2,force=4)
    cou(s,cx,b);cols(s,cx,b,['laque','or','laque','braise','laque',r],2.5,5.4,7)
    # ceinture rouge et or
    s.forme([(cx-28,112),(cx+28,112),(cx+30,164),(cx-30,164)],'laque',9,lisse=False,amb=2)
    # manches : grands pans qui se rejoignent devant
    for sx in(-1,1):
        f=lambda P:[(cx+sx*x,y) for x,y in P]
        for i,c in enumerate(('laque','or','laque')):
            d=(3-i)*2.4;s.forme(f([(17-d*.5,112-d*.3),(24,110),(40,130),(36,162),(18-d,164),(12-d*.6,136)]),c,3,amb=2.6-.5*(sx>0))
        q=s.forme(f([(18,60),(30,64),(42,80),(51,106),(55,132),(52,166),(20,166),(16,140),(17,116),(25,106),(27,90)]),r,12,amb=2.5-.45*(sx>0),force=4.2)
        plis(s,[(f([(33,72)])[0],f([(43,98)])[0],f([(44,150)])[0],2.6-.4*(sx>0)),(f([(28,84)])[0],f([(30,112)])[0],f([(27,152)])[0],2.4-.4*(sx>0)),(f([(24,70)])[0],f([(29,86)])[0],f([(28,100)])[0],2.4-.4*(sx>0))],r)
        # nuages et soleils brodes, galon rouge et or
        av,al=s.c.copy(),s.a.copy()
        for x,y,k in((40,94,1.5),(29,130,1.7),(48,146,1.5)):
            x=cx+sx*x;disque(s,x,y,3.4*k,'or',2.5-.4*(sx>0),0);disque(s,x,y,2.3*k,'laque',3.2-.3*(sx>0),0)
            for i in range(12): u=i*math.pi/6;l=(6.6 if i%2 else 5.6)*k;s.ligne([(x+4.3*k*math.cos(u),y+4.3*k*math.sin(u)),(x+l*math.cos(u),y+l*math.sin(u))],O[4 if sx<0 else 3])
        for x,y in((45,115),(30,108),(36,150),(27,76),(50,128)):
            x=cx+sx*x
            for a,h in((0,0),(3,2),(-3,2)):
                for u in np.linspace(math.pi,2*math.pi,9):
                    w=(int(round(x+a+2.4*math.cos(u))),int(round(y+h+2.4*math.sin(u))))
                    if 0<=w[0]<N and 0<=w[1]<N and q[w[1],w[0]]: s.px([w[0]],[w[1]],L[4 if sx<0 else 3])
        s.c[~q]=av[~q];s.a[~q]=al[~q]
        e=q&~nd.binary_erosion(q,iterations=4,border_value=1)&(np.abs(X-cx)<29)&(Y>100);s.c[e]=L[4 if sx<0 else 3];e=q&~nd.binary_erosion(q,iterations=2,border_value=1)&(np.abs(X-cx)<27)&(Y>100);s.c[e]=O[4]
        # cordon d'epaule
        s.meche((cx+sx*31,68),(cx+sx*38,78),(cx+sx*34,92),2.4,1.6,'laque',3.2-.4*(sx>0));fleur(s,cx+sx*31,68,'laque','or',1.05)
    # miroir de bronze a huit petales
    mx,my=cx,122;d=np.hypot(X+.5-mx,Y+.5-my);a=np.arctan2(Y+.5-my,X+.5-mx);bord=18.4+1.5*np.abs(np.cos(a*4))
    for i in range(16):
        u=i*math.pi/8+.196;l=25+3*(i%2)+(g%2)*(1 if i%2 else -1);p=lambda q:(mx+q*math.cos(u),my+q*math.sin(u));s.meche(p(19),p(22),p(l),3,.9,'braise',3.8,0)
    m=d<bord;s.pose(m,'bronze',3.4-(X-mx+Y-my)/14.,1);s.pose((d<16.4)&(d>=15.4),'bronze',1.6,0)
    for i in range(8): u=i*math.pi/4;s.ligne([(mx+16.6*math.cos(u),my+16.6*math.sin(u)),(mx+18.6*math.cos(u),my+18.6*math.sin(u))],R['bronze'][1]);u+=.39;disque(s,mx+17.6*math.cos(u),my+17.6*math.sin(u),1.2,'jade',3.8,0)
    s.pose(d<14.6,'riz',4.2-(X-mx+Y-my)/11.+B*.7,1)
    for q0,q1 in((-7,-3),(0,1.4)): s.pose((X-mx+Y-my>q0*1.4)&(X-mx+Y-my<q1*1.4)&(d<13.4),'riz',6,0)
    d2=np.hypot(X+.5-mx-3,Y+.5-my-3);s.pose(d2<5+B,'braise',5.2,0);s.pose(d2<3+B,'braise',6,0)
    # mains de part et d'autre
    for sx in(-1,1):
        f=lambda x,y:(mx+sx*x,y);t=2.8-.35*(sx>0)
        s.forme(capsule(f(26,131),f(20,128),4.6,4.6),'porc',5,amb=t-.3)
        for k in range(4): s.forme(capsule(f(21.5,122+k*3.5),f(13.4+(k==3)*1.4+(k==0)*1,121.4+k*3.7),2.05,1.6),'porc',2.4,amb=t)
        s.forme(capsule(f(22,120),f(16.6,114.4),2,1.4),'porc',2.3,amb=t)
    # colliers de jade
    collier(s,cx,58,[(13.6,2.4),(12,7.6),(9.6,12.8),(6.2,17),(3.6,19.4)],1.05)
    # tete
    ovale(s,cx,b);yeux(s,cx,30,"""
......................
...BBBB........BBBB...
..bBBBBb......bBBBBb..
......................
..........RR..........
..........rr..........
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
..........RR..........
..........rr..........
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
..........mm..........""",((168,84,16),(255,204,72)));cheveux_front(s,cx,b,'cour')
    # couronne : bandeau, rayons, soleil, pendeloques
    s.forme([(cx-14,22),(cx-8,19.2),(cx,18.4),(cx+8,19.2),(cx+14,22),(cx+14,25.6),(cx+8,22.8),(cx,22),(cx-8,22.8),(cx-14,25.6)],'or',2.4,lisse=False,amb=2.8)
    for sx in(-1,1):
        for dx,h,w in((13,11,2.6),(9.6,15,3),(6,17,3)): s.meche((cx+sx*dx,20.4),(cx+sx*(dx+2.6),20-h*.55),(cx+sx*(dx+4.4),20-h),w,1,'or',3.2-.5*(sx>0))
        for dx,y in((18,9.6),(14.4,5.4)): disque(s,cx+sx*dx,y,1.5,'laque',3.4)
    disque(s,cx,9.6,8,'or',2.5);disque(s,cx,9.6,5.4,'laque',2.9);s.px([cx-3,cx-2],[7,6],L[6])
    for i in range(12): u=i*math.pi/6;s.px([int(cx+6.6*math.cos(u))],[int(9.8+6.6*math.sin(u))],O[6])
    for sx in(-1,1):
        fleur(s,cx+sx*14.4,24.6,'laque','or',1)
        for d,n in((15,7),(18,5)):
            for i in range(n): s.px([cx+sx*d],[28+i*3],O[5]);s.px([cx+sx*d],[29+i*3],O[3])
            magatama(s,cx+sx*d,29+n*3,sx,'jade',.62)
    return s
# ---------------------------------------------------------------- Tsukuyomi
def tsu_fond():
    s=Toile(N,N);cx,cy=92,54;d=np.hypot(X-cx,Y-cy);rg=np.random.default_rng(8)
    ciel(s,'04050f 080c22 0e1638 162250 22346c 36508c',4.9-d/24)
    for _ in range(70): x,y=rg.integers(0,N,2);s.c[y,x]=[(190,204,240),(255,255,255),(96,116,170)][rg.integers(3)]
    for x,y in((12,30),(146,120),(22,64),(150,14)): s.px([x,x-1,x+1,x,x],[y,y,y,y-1,y+1],(200,216,250));s.px([x],[y],(255,255,255))
    m=d<50;t=5.0-np.clip((X-cx+Y-cy)/34,-.7,1.9)+B*.7;s.pose(m,'argent',t,0)
    for x,y,r in((118,30,7),(126,46,4.6),(108,18,4),(60,72,7),(122,70,9),(72,88,5),(52,46,5),(112,88,4)):
        q=np.hypot(X-x,Y-y);s.pose((q<r)&m,'argent',np.where(q<r-1.3,3.5+B*.5,3.6+1.2*((X-x+Y-y)>0)),0)
    e=(d>=50)&(d<56)&(B>-.05);s.c[e]=(64,88,146);e=(d>=56)&(d<61)&(B>.25);s.c[e]=(44,64,116)
    for x0,x1,y in((-6,44,104),(-6,28,111),(122,166,96),(136,166,103),(-6,20,40),(138,166,60)): nuage(s,x0,x1,y,'argent',2.6,1.3)
    return s
def tsu(cl=0,g=0):
    s=Toile(N,N);cx=80;A=R['argent'];J=R['jais'];r='indigo';b=0
    # manches et robe de cour a col rond
    s.forme([(cx-15,60),(cx+15,60),(cx+33,69),(cx+38,100),(cx+36,166),(cx-36,166),(cx-38,100),(cx-33,69)],r,14,amb=2.0,force=4)
    cou(s,cx,b)
    # sous-robes blanches au cou, puis col rond ferme sur le cote
    s.forme([(cx-9,56),(cx+9,56),(cx+11,62),(cx,70),(cx-11,62)],'argent',4,amb=2.8);s.ligne([(cx-7,57),(cx+2,68)],A[2]);s.ligne([(cx+7,57),(cx-1,66)],A[3])
    s.forme(arc(cx,56,15.6,14.6,-8,188,4.4),'indigo',2.6,lisse=False,amb=2.7);s.forme(arc(cx,56,11.6,10.6,-4,184,1.6),'argent',1.6,lisse=False,amb=3,cont=0)
    s.meche((cx+10,68),(cx+13,90),(cx+10,122),3,2.4,r,1.3,0)
    disque(s,cx+12,65.6,2.3,'argent',3);disque(s,cx+13,74,1.8,'argent',2.7)
    # ceinture de pierre
    s.forme([(cx-32,122),(cx+32,122),(cx+33,131),(cx-33,131)],'jais',4,lisse=False,amb=2.2)
    for x in range(-28,30,9): s.forme([(cx+x-3,123.6),(cx+x+3,123.6),(cx+x+3,129.6),(cx+x-3,129.6)],'argent',2,lisse=False,amb=2.5,cont=0)
    q=[]
    for sx in(-1,1):
        f=lambda P:[(cx+sx*x,y) for x,y in P]
        for i,c in enumerate(('prune','argent','bleute')):
            d=(3-i)*2.3;s.forme(f([(9-d*.5,116-d*.3),(22,112),(38,134),(34,164),(12-d,166),(6-d*.5,140)]),c,3,amb=2.4-.5*(sx>0))
        m=s.forme(f([(17,61),(31,66),(43,82),(52,108),(57,136),(54,168),(14,168),(8,142),(8,121),(20,112),(27,94)]),r,12,amb=2.4-.5*(sx>0),force=4.6);q.append(m)
        plis(s,[(f([(33,74)])[0],f([(43,100)])[0],f([(44,152)])[0],1.7),(f([(27,88)])[0],f([(27,116)])[0],f([(20,154)])[0],1.7),(f([(24,72)])[0],f([(30,88)])[0],f([(28,102)])[0],1.6)],r)
    # croissants et vagues d'argent brodes
    for sx in(-1,1):
        for x,y,k in((33,80,3.6),(43,108,4.2),(27,132,4.4),(45,140,4)):
            x=cx+sx*x;m=(np.hypot(X-x,Y-y)<k)&(np.hypot(X-x-k*.5,Y-y+k*.35)>=k*.86);s.pose(m,'argent',5.2-.7*(sx>0),0);s.px([int(x+k*.7)],[int(y-k*.4)],A[5])
        for x,y in((36,94),(18,124),(37,122),(16,150),(33,154)):
            for a in(4,2):
                for u in np.linspace(math.pi,2*math.pi,10): s.px([int(round(cx+sx*x+a*math.cos(u)))],[int(round(y+a*math.sin(u)))],R['indigo'][5])
    # mains jointes, tablette d'ivoire
    s.forme([(cx-4,78),(cx-2.6,75.6),(cx+2.6,75.6),(cx+4,78),(cx+4.8,124),(cx-4.8,124)],'nacre',4,lisse=False,amb=2.6,force=3);s.ligne([(cx-2,79),(cx-3,112)],R['nacre'][6]);s.ligne([(cx+3,79),(cx+4,112)],R['nacre'][3])
    for sx in(1,-1):
        t=2.8-.4*(sx>0);s.forme(capsule((cx+sx*13,121),(cx+sx*7,117.6),4.8,4.4),'porc',5,amb=t-.3)
        for k in range(4): s.forme(capsule((cx+sx*8.4,111.4+k*3.5),(cx+sx*(1.4-(sx<0)*2.4),111.8+k*3.5),2,1.7),'porc',2.4,amb=t)
        s.forme(capsule((cx+sx*8,109.6),(cx+sx*3.6,104.6),1.9,1.4),'porc',2.3,amb=t)
    collier(s,cx,62,[(16.4,2),(15.4,8),(12.6,14),(9,18.6)],.95)
    # tete : cheveux releves sous la haute coiffe
    for sx in(-1,1): s.forme(capsule((cx+sx*12.6,38),(cx+sx*12.8,43),1.9,2.3),'porc',2.4,amb=2.4-.4*(sx>0))
    ovale(s,cx,b);yeux(s,cx,30,"""
......................
......................
..BBBB..........BBBB..
...bBBBBB....BBBBBb...
......................
......................
......................
q....................q
qkk................kkq
.kkkkkk........kkkkkk.
..kwIikq......qkiIwk..
...wqIIw......wIIqw...
....qq..........qq....
......................
............d.........
............d.........
..........nddn........
......................
......................
........llllll........
.........mmmm.........""" if not cl else """
......................
......................
..BBBB..........BBBB..
...bBBBBB....BBBBBb...
......................
......................
......................
q....................q
qk..................kq
.kk......k..k......kk.
..kkkkkkkk..kkkkkkkk..
...q.q.q......q.q.q...
......................
......................
............d.........
............d.........
..........nddn........
......................
........D....D........
.........llll.........
..........mm..........""",((60,84,150),(176,212,255)),extra={'m':(178,92,104),'l':(96,40,58)})
    s.forme([(cx-13.6,38),(cx-14.6,28),(cx-10,20.6),(cx,18),(cx+10,20.6),(cx+14.6,28),(cx+13.6,38),(cx+11.8,31),(cx+6,28),(cx,27),(cx-6,28),(cx-11.8,31)],'jais',8,amb=1.9,force=3.6)
    for sx in(-1,1):
        s.meche((cx+sx*12.8,29),(cx+sx*13.6,38),(cx+sx*12.2,46),2.8,1,'jais',2.8-.5*(sx>0))
        for k in range(4): s.meche((cx+sx*(3+k*2.6),28.4+k*.6),(cx+sx*(5+k*2.4),24+k*.6),(cx+sx*(4+k*2),19),1.8,1.2,'jais',3.1-.5*(sx>0),0)
    # coiffe haute (tate-eboshi) laquee, cordon blanc
    s.forme([(cx-12.6,24.6),(cx-11.8,14),(cx-9.4,5),(cx-4,1.6),(cx+6,1.2),(cx+10.4,6),(cx+12,14),(cx+12.6,24.6),(cx+6,22),(cx,21.2),(cx-6,22)],'jais',9,amb=1.7,force=4.4)
    s.meche((cx-7,20),(cx-7.6,11),(cx-4,5),2.2,1,'jais',4.2,0);s.meche((cx+3,21),(cx+6.4,12),(cx+5,4),1.6,1,'jais',1.2,0);s.meche((cx-2,20),(cx,11),(cx-1,4),1.2,1,'jais',3.4,0)
    s.forme([(cx-13.6,22),(cx-6,19.6),(cx,18.8),(cx+6,19.6),(cx+13.6,22),(cx+13.6,25.8),(cx+6,23.4),(cx,22.6),(cx-6,23.4),(cx-13.6,25.8)],'indigo',2.4,lisse=False,amb=2.6);s.ligne([(cx-13,23.6),(cx-6,21.2),(cx,20.4),(cx+6,21.2),(cx+13,23.6)],A[4])
    m=(np.hypot(X-cx,Y-13)<5.2)&(np.hypot(X-cx-1.8,Y-11.6)>=4.4);s.pose(m,'argent',5.4,1)
    for sx in(-1,1):
        P=[(cx+sx*12.4,46),(cx+sx*9,52),(cx+sx*2,57)];s.ligne(P,A[4] if sx<0 else A[3])
    disque(s,cx,57.4,1.8,'argent',3)
    for sx in(-1,1): s.meche((cx,58),(cx+sx*3,64),(cx+sx*2.4,72),2,1.2,'argent',3.2-.4*(sx>0))
    return s
# ---------------------------------------------------------------- Susanoo
def tete_serpent(s,x,y,sx,k,g=0,t=0):
    """tete d'Orochi de profil, gueule ouverte ; (x,y) = nuque, sx = sens du regard"""
    p=lambda a,b:(x+sx*a*k,y+b*k);q=lambda L:[p(a,b) for a,b in L];E='ecaille'
    for a,b,c in(((2,-6),(-6,-13),(-15,-14)),((5,-8),(0,-16),(-7,-20)),((-1,-2),(-10,-6),(-17,-5))): s.meche(p(*a),p(*b),p(*c),4*k,1,E,2.2+t)
    s.forme(q([(2,2),(12,4),(24,10),(31,12),(28,16),(16,14),(4,10)]),E,5*k,amb=1.4+t)
    s.forme(q([(7,3),(26,8),(28,11),(14,10)]),'laque',3*k,amb=1.7+t,cont=0);s.meche(p(12,7),p(22,7),p(33,3+g%2),2*k,1,'laque',3.6)
    s.forme(q([(-5,3),(-5,-6),(4,-10),(12,-8),(20,-5),(31,-5),(35,-1),(33,3),(24,3),(12,3),(4,8)]),E,7*k,amb=2.0+t,force=4)
    for a in(30,25,19,14): s.forme(q([(a-1.3,2.4),(a+1.3,2.4),(a+.2,7.4)]),'nacre',1.6,lisse=False,amb=2.7)
    for a in(27,21): s.forme(q([(a-1.1,11.5),(a+1.1,12),(a,7.4)]),'nacre',1.6,lisse=False,amb=2.4)
    s.meche(p(3,-7),p(10,-9),p(18,-5),3*k,1.4,E,3.2+t);s.forme(q([(8,-5),(12,-5.4),(15,-3),(11,-2.4)]),'braise',2,lisse=False,amb=3.4);u,v=p(11.6,-3.8);s.px([int(u)],[int(v)],(20,0,0));u,v=p(31,-3);s.px([int(u)],[int(v)],R[E][0])
def cou_serpent(s,P,w0,w1,t):
    """cou en tuyau ecaille le long de points"""
    P=np.array(P,float);T=np.linspace(0,len(P)-1,60);o=[]
    for u in T:
        i=min(int(u),len(P)-2);f=u-i;a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)];o.append(.5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3))
    o=np.array(o);D=np.gradient(o,axis=0);n=np.stack([-D[:,1],D[:,0]],1)/np.linalg.norm(D,axis=1)[:,None];w=np.linspace(w0,w1,60)[:,None]/2
    m=s.masque(np.concatenate([o+n*w,(o-n*w)[::-1]]),False);s.pose(m,'ecaille',s.vol(m,w0/2,amb=1.5+t,force=3.8),1)
    c=m&(((X+Y)%5==0)&((X-Y)%5<2)|((X-Y)%5==0)&((X+Y)%5<2));s.c[c]=R['ecaille'][2]
    for i in range(3,57,5): v=o[i]-n[i]*w[i]*1.05;h=v-n[i]*4+D[i]/np.linalg.norm(D[i])*2;s.meche(v,(v+h)/2,h,3,1,'ecaille',3+t,1)
def sus_fond():
    s=Toile(N,N);rg=np.random.default_rng(5);n=nd.gaussian_filter(rg.random((N,N)),(5,13));n=(n-n.min())/np.ptp(n)
    ciel(s,'03070c 07141a 0c2228 14343a 1e4c50 346c6c',.4+3.8*n+1.3*np.exp(-((X-80)**2+(Y-50)**2)/2600))
    for P in(((22,-2),(30,14),(24,20),(37,40),(31,45),(42,66)),((133,-2),(126,10),(134,18),(122,34),(130,40),(124,52))):
        m=s.masque([(x-1.4,y) for x,y in P]+[(x+1.4,y) for x,y in P[::-1]],False);h=nd.gaussian_filter(m.astype(float),4)*5;q=(h+B*.5>.45)&~m;s.c[q]=(70,134,134);s.pose(m,'glace',6,0)
    s.ligne([(37,40),(48,48),(46,54)],R['glace'][5]);s.ligne([(122,34),(114,40)],R['glace'][5])
    # Orochi : cous dans l'ombre, tetes autour du heros
    cou_serpent(s,[(30,170),(4,128),(20,96),(8,66),(16,50)],19,13,-.3);cou_serpent(s,[(130,170),(158,132),(138,100),(152,72),(144,58)],19,13,-.3)
    cou_serpent(s,[(60,170),(34,124),(44,88),(28,40),(38,18)],15,10,-.7);cou_serpent(s,[(104,170),(128,122),(114,84),(130,44),(120,20)],15,10,-.7)
    tete_serpent(s,40,16,-1,.86,0,-.6);tete_serpent(s,119,17,1,.86,1,-.6);tete_serpent(s,14,52,1,.98,1,-.1);tete_serpent(s,147,60,-1,.98,0,-.1)
    for _ in range(80):
        x,y=rg.integers(0,N,2);s.ligne([(x,y),(x-3,y+8)],R['orage'][4 if rg.random()<.4 else 3])
    return s
def lam(s,cx,sx,k):
    for i in range(1,7): x=17+k*1.5+i*3.5;s.ligne([(cx+sx*x,63.4+k*7+i*.7+(i>4)*(i-4)*2),(cx+sx*(x-.6),68.6+k*7+i*1.2+(i>4)*(i-4)*1.6)],R['fer'][1 if sx>0 else 2])
def sus(cl=0,g=0):
    s=Toile(N,N);cx=80;J=R['jais'];r='orage';H='hale';O=R['or'];b=2
    # criniere au vent, vers la droite
    for i,(a,q,c,w) in enumerate((((74,20),(104,2),(142,14),11),((82,24),(112,14),(150,34),11),((88,32),(116,32),(148,56),11),((90,42),(114,48),(136,76),10),((90,52),(108,64),(122,90),9),((70,22),(88,0),(118,-4),10),((68,30),(56,44),(60,72),9),((66,28),(52,34),(48,58),8))): s.meche(a,q,c,w,1.4,'jais',2.7-.12*i,1)
    # corps, robe et cuirasse a lamelles
    s.forme([(cx-18,60),(cx+18,60),(cx+36,68),(cx+42,98),(cx+38,166),(cx-38,166),(cx-42,98),(cx-36,68)],r,14,amb=1.9,force=4.2)
    s.forme([(cx-9,48),(cx+9,48),(cx+11,60),(cx+17,66),(cx,86),(cx-17,66),(cx-11,60)],H,7,amb=1.9,force=3.4)
    q=(np.abs(X-cx)<8.6)&(Y>52)&(Y<62);s.pose(q,H,2+(X<cx-3),0);s.ligne([(cx,72),(cx,80)],R[H][2])
    cols(s,cx,4,['nacre','laque',r],3.4,10.4,8.4,.86)
    s.forme([(cx-31,98),(cx-15,94),(cx,99),(cx+15,94),(cx+31,98),(cx+32,166),(cx-32,166)],'fer',11,lisse=False,amb=1.5,force=3.8)
    for j,y in enumerate(range(102,166,8)):
        s.ligne([(cx-31,y+7),(cx+31,y+7)],R['fer'][0])
        for x in range(cx-30+(j%2)*3,cx+31,6): s.ligne([(x,y),(x,y+6)],R['fer'][1]);s.px([x+3],[y+2],R['laque'][4]);s.px([x+3],[y+4],R['laque'][3])
    s.forme([(cx-31,97),(cx-15,93),(cx,98),(cx+15,93),(cx+31,97),(cx+31,101),(cx+15,97),(cx,102),(cx-15,97),(cx-31,101)],'or',2.4,lisse=False,amb=2.4)
    s.forme([(cx-33,134),(cx+33,134),(cx+34,143),(cx-34,143)],'laque',4,lisse=False,amb=2.3);disque(s,cx,138.4,6.4,'or',2.4);disque(s,cx,138.4,3.2,'jade',3)
    # bras droit de l'image : manche au vent, poing baisse
    f=[(cx+20,62),(cx+36,66),(cx+50,82),(cx+60,104),(cx+72,122),(cx+66,140),(cx+50,146),(cx+36,134),(cx+30,110),(cx+27,90)]
    s.forme(f,r,12,amb=1.8,force=4.4);plis(s,[((cx+36,74),(cx+46,98),(cx+58,130),1.5),((cx+30,84),(cx+36,108),(cx+44,134),1.5)],r)
    s.forme([(cx+34,133),(cx+50,144),(cx+66,139),(cx+72,121),(cx+76,125),(cx+69,144),(cx+50,150),(cx+32,138)],'laque',2.6,amb=2.3)
    # plaques d'epaules
    for sx in(-1,1):
        for k in range(3): s.forme([(cx+sx*(17+k*1.5),62+k*7),(cx+sx*(33+k*3),64+k*7),(cx+sx*(42+k*2),74+k*8),(cx+sx*(39+k*2),80+k*8),(cx+sx*(28+k),73+k*7),(cx+sx*(18+k),70+k*7)],'fer',4,amb=2.0-.5*(sx>0));lam(s,cx,sx,k);s.ligne([(cx+sx*(20+k*1.5),70+k*7),(cx+sx*(30+k*2),73.5+k*7),(cx+sx*(39+k*2),80+k*8)],R['laque'][4])
    # bras gauche de l'image, main sur la poignee
    s.forme([(cx-20,63),(cx-35,67),(cx-48,86),(cx-52,110),(cx-48,132),(cx-34,142),(cx-23,136),(cx-28,116),(cx-28,92)],r,12,amb=2.4,force=4.4);plis(s,[((cx-36,76),(cx-44,100),(cx-40,130),2.1),((cx-30,86),(cx-34,108),(cx-32,128),2)],r)
    s.forme([(cx-36,141),(cx-24,135),(cx-21,139),(cx-34,146),(cx-46,141),(cx-52,132),(cx-48,129)],'laque',2.6,amb=2.8)
    for k in range(3): sx=-1;s.forme([(cx+sx*(17+k*1.5),62+k*7),(cx+sx*(33+k*3),64+k*7),(cx+sx*(43+k*2),75+k*8),(cx+sx*(40+k*2),81+k*8),(cx+sx*(28+k),73+k*7),(cx+sx*(18+k),70+k*7)],'fer',4,amb=2.1);lam(s,cx,sx,k);s.ligne([(cx+sx*(20+k*1.5),70+k*7),(cx+sx*(30+k*2),73.5+k*7),(cx+sx*(40+k*2),81+k*8)],R['laque'][4])
    # epee droite a deux tranchants, tenue devant, pointe en haut a gauche
    a,z=np.array((61.,135.)),np.array((21.,8.));u=(z-a)/np.linalg.norm(z-a);v=np.array((-u[1],u[0]));p=lambda t,w:tuple(a+u*t+v*w);l=np.linalg.norm(z-a)
    s.forme([p(12,-4.6),p(l*.55,-3.8),p(l-13,-4.8),p(l,0),p(l-13,4.8),p(l*.55,3.8),p(12,4.6)],'fer',4,lisse=False,amb=3);m=s.masque([p(12,0),p(l,0),p(l-13,4.4),p(l*.55,3.4),p(12,4.2)],False);s.pose(m,'fer',3.3+B*.8,0)
    s.ligne([p(14,0),p(l-6,0)],R['fer'][1]);s.ligne([p(16,-3),p(l-13,-3.4)],R['fer'][6])
    s.forme([p(9,-9),p(13,-10),p(13,10),p(9,9)],'or',2.6,lisse=False,amb=2.6);s.forme([p(-13,-2.4),p(9,-2.4),p(9,2.4),p(-13,2.4)],'laque',2.6,lisse=False,amb=2.4);disque(s,*p(-15,0),4,'or',2.6);disque(s,*p(-15,0),1.6,'jade',3.4,0)
    for sx,t0 in((1,-5),):
        for k in range(4): s.forme(capsule(p(t0+6-k*4,5.6),p(t0+6.6-k*4,-4),2.5,2.2),H,3,amb=2.6)
    # colliers
    collier(s,cx,62,[(18,5),(16.4,11),(13,17),(8.6,21.4),(4.6,24)],1.1)
    # tete
    for sx in(-1,1): s.forme(capsule((cx+sx*13.4,38+b),(cx+sx*13.4,43+b),2,2.4),H,2.6,amb=2.3-.4*(sx>0))
    ovale(s,cx,b,H,13.2,1.6);W=R[H]
    yeux(s,cx,29+b,"""
.BB..................BB.
..BBBB............BBBB..
..bBBBBBB......BBBBBBb..
.....BBBBB....BBBBB.....
........q.q..q.q........
..........q..q..........
........................
.kkk................kkk.
..kkkkkkk......kkkkkkk..
...kwwIikq....qkiIwwk...
....qwIIq......qIIwq....
.....qqq........qqq.....
...........d............
...r.......hd........r..
...rr......hd.......rr..
....r....n.hdD.n....r...
.........DndddDD........
........................""" if not cl else """
.BB..................BB.
..BBBB............BBBB..
..bBBBBBB......BBBBBBb..
.....BBBBB....BBBBB.....
........q.q..q.q........
..........q..q..........
........................
........................
...kk....k....k....kk...
....kkkkkk....kkkkkk....
.....qqqq......qqqq.....
........................
...........d............
...r.......hd........r..
...rr......hd.......rr..
....r....n.hdD.n....r...
.........DndddDD........
........................""",((20,110,84),(150,255,190)),H)
    # barbe et moustache, soulevees par le vent
    s.forme([(cx-14.4,39+b),(cx-12.6,46+b),(cx-7,47.6+b),(cx,46.6+b),(cx+7,47.6+b),(cx+12.6,46+b),(cx+14.4,39+b),(cx+15,50+b),(cx+10,58+b),(cx,62+b),(cx-10,58+b),(cx-15,50+b)],'jais',7,amb=2.1,force=3.4)
    for i,(x,x1,x2,h,w) in enumerate(((-11,-14,-6,70,6),(-7,-9,0,78,6.4),(9,14,24,70,6),(5,9,20,79,6.4),(-3,-3,9,86,7),(2,4,15,84,6.4))): s.meche((cx+x,50+b),(cx+x1,62+b),(cx+x2,h+b),w,1.2,'jais',3-.15*i-.3*(x>0),1)
    for sx in(-1,1): s.meche((cx+sx*.6,46.4+b),(cx+sx*8,45.6+b),(cx+sx*12.6,53+b),3.4,1,'jais',3.4-.5*(sx>0))
    s.ligne([(cx-4,50+b),(cx-1,49.4+b),(cx+1,49.4+b),(cx+4,50+b)],R['laque'][2]);s.ligne([(cx-2,51+b),(cx+2,51+b)],R['laque'][4])
    # cheveux du dessus, bandeau, boucles anciennes
    s.forme([(cx-14.6,37+b),(cx-16,26+b),(cx-10.5,16+b),(cx,12.4+b),(cx+10.5,15+b),(cx+17,24+b),(cx+14.6,37+b),(cx+12,30.4+b),(cx+6,27+b),(cx,25+b),(cx-6,27+b),(cx-12,30.4+b)],'jais',9,amb=1.9,force=3.8)
    for i,(a,q,c,w) in enumerate((((76,17),(88,2),(108,2),6),((72,18),(76,2),(94,-6),6),((68,22),(62,6),(74,-4),5),((84,18),(100,8),(120,14),6),((90,24),(106,20),(124,32),6))): s.meche(a,q,c,w,1.2,'jais',3.2-.15*i,1)
    for sx in(-1,1):
        for k in range(3): s.meche((cx+sx*(1+k*3),16+b+k*1.6),(cx+sx*(10+k*1.4),18+b+k*2),(cx+sx*(12.6+k),30+b),3,1.6,'jais',3.1-.2*k-.5*(sx>0),0)
    s.forme([(cx-14.6,24+b),(cx-7,20.8+b),(cx,20+b),(cx+7,20.8+b),(cx+14.6,24+b),(cx+14.6,28+b),(cx+7,24.8+b),(cx,24+b),(cx-7,24.8+b),(cx-14.6,28+b)],'laque',2.4,lisse=False,amb=2.6);disque(s,cx,21.6+b,3.4,'or',2.7);disque(s,cx,21.6+b,1.6,'jade',3.4,0)
    s.meche((cx+14,25+b),(cx+28,22+b),(cx+42,32+b),4,2,'laque',2.8);s.meche((cx+14,27+b),(cx+26,32+b),(cx+36,46+b),3.6,2,'laque',2.4)
    return s
K={'amaterasu':(ama_fond,ama),'tsukuyomi':(tsu_fond,tsu),'susanoo':(sus_fond,sus)}
def portrait(n,cl=0,g=0):
    s=K[n][0]();colle(s,K[n][1](cl,g));return s.c
if __name__=='__main__':
    D=sys.argv[1];L=sys.argv[2:] or list(K);o=Image.new('RGB',(650*len(L),640),(20,16,24))
    for i,n in enumerate(L): o.paste(Image.fromarray(portrait(n)).resize((640,640),0),(650*i,0))
    o.save(f'{D}/kami.png')
