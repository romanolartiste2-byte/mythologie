"""Izumo sauvage : Orochi, Okuninushi, le lievre blanc d'Inaba. Verts profonds, brume et mer sombre, touches de rouge."""
from kami3 import *
import kami as _k
R.update({
'mousse':hx('060c04 1a2c0c 304a14 4c6e20 74963a a8c464 e4f0a4'),
'serpent':hx('02080a 08241e 104034 1c6048 34885c 6cb878 c4f0a8'),
'fond':hx('02070a 04141a 08222a 0e3238 184648 265c58 3c7468'),
'cerise':hx('1c0004 5c0408 a00c10 e0201c ff4a2c ff9448 ffe49c'),
'chanvre':hx('140c06 3e2c1a 6a5032 96784e c0a274 e2cba0 fcf2d4'),
'massette':hx('100804 3a1c08 6c3c10 a86a1c dca034 fcd468 fff6bc'),
'gueule':hx('0c0206 2c0410 580a1c 8c1626 c03038 e8645c ffb0a0'),
'croc':hx('140c0a 5c4c40 98866c ccb994 ece0c0 fcf6e0 ffffff'),
'sapin':hx('02080a 06201c 0c342c 144c3c 226a4c 3c8c5c 78b878'),
'requin':hx('030c14 0c2634 164256 24627a 3c869c 70b0bc c0e4e4'),
'vague':hx('030e18 08263a 104260 1c648a 3c90b0 88c8d4 f0fcfc'),
'pelage':hx('141020 60587c 9c94b4 ccc6d8 ecE8f0 fcfaff ffffff'),
'foret':hx('04100c 0e3024 184c36 26704a 469862 84c488 d8f4c0'),
})
def grandes(s,m,r,ray,w,h,amb=2.2,force=3,u=None,v=None,rel=1.,cont=1,lim=1.2):
    """grandes ecailles en eventail : bord sombre, lisere clair, haut plein. Rang du dessus par-dessus."""
    u=np.abs(X+.5-80) if u is None else u;v=Y+.5 if v is None else v;t=s.vol(m,ray,amb=amb,force=force);d=np.zeros(m.shape)
    for dj in(0,-1):
        j=np.floor(v/h)+dj;b=v-j*h;a=((u+(j%2)*w/2)%w)-w/2;e=h*2*np.sqrt(np.clip(1-(a/(w*.52))**2,0,1));q=b<e
        z=np.where(b>e-lim,-2.3*rel,np.where(b>e-lim-1.3,.9*rel,np.where(b<h*.9,-.35*rel,.25)));d=np.where(q,z,np.where(dj==0,-2.3*rel,d))
    s.pose(m,r,t+d,cont)
def mousse_pins(s,L,P):
    for x,y,w in L:
        s.forme([(x-w,y+2),(x-w*.6,y-4),(x,y-6),(x+w*.6,y-4),(x+w,y+2),(x+w*.4,y+4),(x,y+7),(x-w*.4,y+4)],'mousse',5,amb=1.9,force=3.4,grain=.6)
        for a,l in((-.62,5),(-.15,8),(.4,6)): s.meche((x+a*w,y+1),(x+a*w+.6,y+1+l*.6),(x+a*w,y+2+l),3.2,1,'mousse',2.7,0)
    for x,y,k in P: pin(s,x,y,k)
def dents(s,L,w,sx=1,t=3):
    for x,y,dx,h in L: s.meche((x,y),(x+dx*.2,y+h*.5),(x+dx,y+h),w,1,'croc',t)
def pin(s,x,y,k=1,r='sapin',t=2):
    """petit pin tordu"""
    s.meche((x,y),(x+2*k,y-6*k),(x-1*k,y-13*k),2.8*k,1.4,'bois',3.4)
    for dx,dy,w in((-5,-7,6),(5,-9,6),(-2,-13,7),(3,-16,5)): s.forme([(x+(dx-w)*k,y+(dy+1.6)*k),(x+(dx-w*.5)*k,y+(dy-2.6)*k),(x+(dx+w*.4)*k,y+(dy-3)*k),(x+(dx+w)*k,y+(dy+1.4)*k)],r,3*k,amb=t,force=3)
def brume(s,L,c=(120,168,160)):
    for x,y,l,h,f in L:
        d=((X-x)/l)**2+((Y-y)/h)**2;q=(d<1)&(B>d*1.0-.42);s.c[q]=(s.c[q]*(1-f)+np.array(c)*f).astype(np.uint8)
# ---------------------------------------------------------------- Orochi
def oro_fond():
    s=Toile(N,N);rg=np.random.default_rng(4)
    ciel(s,'03080e 06141c 0a2028 103038 1a4448 2a5c58 447468',.6+3.4*np.exp(-((X-80)**2/5200+(Y-64)**2/2600))+.8*np.sin(Y/7.+np.sin(X/21.)*2)*.4)
    for h,r,t,w in((58,'fond',2.2,15.),(78,'fond',1.4,9.)): f=h+9*np.sin(X/w)+5*np.sin(X/(w*.43)+1);s.pose(Y>f,r,t+B*.7,0)
    brume(s,[(20,70,50,7,.4),(136,66,46,8,.4),(80,52,60,6,.3)])
    # sept tetes dans l'ombre
    vrai=R['ecaille'];R['ecaille']=R['fond'];ob=R['braise'];R['braise']=hx('2a0004 7a0410 c00c18 f02028 ff4a40 ff9a80 ffe8d8')
    for P,a,b in(([(60,170),(30,130),(38,80),(56,40),(52,16)],15,11),([(100,170),(132,130),(122,80),(104,40),(110,16)],15,11),([(40,175),(6,136),(16,96),(34,60),(28,38)],17,12),([(120,175),(154,136),(144,96),(126,60),(134,40)],17,12),([(20,175),(-6,150),(6,120),(24,98),(20,84)],18,13),([(140,175),(166,150),(154,120),(138,98),(140,86)],18,13),([(80,100),(76,60),(84,30),(80,12)],13,10)): cou_serpent(s,P,a,b,.1)
    for x,y,sx,k,g in((80,12,1,.66,0),(50,17,-1,.86,1),(111,18,1,.86,0),(30,42,-1,.92,0),(132,44,1,.88,1),(22,88,-1,.8,1),(140,90,1,.74,0)): tete_serpent(s,x,y,sx,k,g,.5)
    R['ecaille']=vrai;R['braise']=ob
    brume(s,[(12,120,40,9,.35),(150,122,40,9,.35),(20,140,50,8,.4),(140,142,50,8,.4),(80,154,90,8,.35)])
    return s
def face(s,plaq,E='serpent',cx=80):
    """plaques : polygones demi-face, symetriques ; (pts,ton)"""
    for pts,t in plaq:
        cen=min(p[0] for p in pts)<=.01
        for sx in((1,) if cen else(-1,1)):
            P=[(cx+x,y) for x,y in pts]+[(cx-x,y) for x,y in pts[::-1] if x>.01] if cen else [(cx+sx*x,y) for x,y in pts]
            s.forme(P,E,5,lisse=False,amb=t-(.55 if sx>0 and not cen else 0),force=3.6)
def yeux_oro(s,cl,x0=25,y0=57,cx=80,E='serpent'):
    f=lambda sx,P:[(cx+sx*(x+x0-22),y+y0-57) for x,y in P]
    for sx in(-1,1):
        d=np.hypot((X+.5-cx-sx*x0)/13,(Y+.5-y0)/10);q=(d<1)&(B>d-.62);s.c[q]=np.clip(s.c[q]*.7+np.array([88,4,8]),0,255).astype(np.uint8)
        s.forme(f(sx,[(9,61),(14,53),(23,49),(33,51),(33,60),(25,66),(15,66)]),'jais',4,amb=1);P=f(sx,[(11,60),(15,54.6),(23,51.4),(31,53),(30,59),(24,63.6),(16,63.6)])
        if cl: s.forme(P,E,4,amb=1.9);s.meche(f(sx,[(12,61)])[0],f(sx,[(22,64)])[0],f(sx,[(31,57)])[0],1.6,1,'jais',1,0)
        else:
            m=s.masque(P);ex=cx+sx*(x0-1);u=np.hypot(X+.5-ex,Y+.5-y0);s.pose(m,'cerise',np.clip(5.6-u/2.3+B*.5,1.8,5),0);s.pose(m&(np.abs(X+.5-ex)<1.5-np.abs(Y-y0)*.12),'jais',1,0);s.px([int(ex-3),int(ex-2)],[int(y0-3)]*2,(255,250,230))
        s.forme(f(sx,[(5,57),(10,51),(20,45),(31,44),(40,40),(37,50),(28,51.6),(18,54),(10,59)]),E,5,amb=2.8-.5*(sx>0),force=4);s.meche(f(sx,[(9,53)])[0],f(sx,[(19,46.4)])[0],f(sx,[(32,45)])[0],1.6,1,E,5.4-.7*(sx>0),0)
def epines(s,E='serpent',cx=80):
    f=lambda sx,p:(cx+sx*p[0],p[1])
    for sx in(-1,1):
        for a,b,c,w in(((30,96),(50,104),(62,122),13),((32,84),(56,86),(72,98),13),((32,70),(58,64),(76,70),13),((28,56),(50,42),(68,40),13),((20,44),(36,24),(52,14),12)): s.meche(f(sx,a),f(sx,b),f(sx,c),w,1.4,E,2.3-.5*(sx>0));s.meche(f(sx,a),f(sx,(b[0]*.98,b[1]+1)),f(sx,(c[0]*.92,c[1])),w*.26,1,'gueule',3.4-.5*(sx>0),0)
def langue(s,g,y=108,cx=80):
    tube(s,[(cx,y),(cx-3,y+13),(cx+3,y+27),(cx+1,146)],8,5,'laque',2.6);s.ligne([(cx-1,y+4),(cx-2,y+14),(cx+3,y+27),(cx+1,144)],R['laque'][1])
    s.meche((cx+1,144),(cx-3,152),(cx-13,157+g%2),4,1,'laque',3);s.meche((cx+2,144),(cx+7,152),(cx+15,154-g%2),4,1,'laque',2.6)
def cou_face(s,w,h,cx=80,E='serpent'):
    grandes(s,s.masque([(cx-36,96),(cx+36,96),(cx+46,130),(cx+44,178),(cx-44,178),(cx-46,130)]),E,20,w,h,1.6,3)
    for i in range(5): y=134+i*7;l=22+i*1.5;s.forme([(cx-l,y-2),(cx,y+2),(cx+l,y-2),(cx+l+1,y+5),(cx,y+9),(cx-l-1,y+5)],'gueule',5,lisse=False,amb=1.8,force=3)
CR=[(-24,40,9),(-13,33,10),(0,29,11),(14,33,10),(25,41,8)]
def oro(cl=0,g=0):
    s=Toile(N,N);cx=80;E='serpent';G='gueule';cou_face(s,14,8.5);epines(s)
    f=lambda sx,x,y:(cx+sx*x,y)
    grandes(s,s.masque([(cx-39,84),(cx-41,108),(cx-34,130),(cx-20,143),(cx,148),(cx+20,143),(cx+34,130),(cx+41,108),(cx+39,84)]),E,11,12,7,2,3.4)
    m=s.masque([(cx-33,82),(cx,72),(cx+33,82),(cx+34,104),(cx+27,124),(cx+13,135),(cx-13,135),(cx-27,124),(cx-34,104)]);d=np.hypot((X+.5-cx)/1.25,(Y-107)/1.15);s.pose(m,G,np.clip(d/7.2+B*.6,1,4),1);s.pose((d<9+B*2)&m,'jais',1,0)
    langue(s,g,112)
    for sx in(-1,1):
        s.meche(f(sx,33,86),f(sx,30,104),f(sx,33,118),4,2,G,3.8-.5*(sx>0));dents(s,[(cx+sx*13,137,-sx*1,-10),(cx+sx*20,133,-sx,-12),(cx+sx*27,127,-sx*2,-18),(cx+sx*6,139,0,-7)],5,t=3-.5*(sx>0))
    # crane large et plat, en plaques comme un vrai serpent
    s.forme([(cx-14,30),(cx,27),(cx+14,30),(cx+32,38),(cx+42,52),(cx+45,70),(cx+44,88),(cx+38,98),(cx+30,86),(cx+16,79),(cx,77),(cx-16,79),(cx-30,86),(cx-38,98),(cx-44,88),(cx-45,70),(cx-42,52),(cx-32,38)],E,16,amb=1.7,force=3)
    face(s,[([(30,52),(41,54),(44,66),(36,68)],2.5),([(36,69),(45,67),(45,79),(37,80)],2.4),([(36,81),(44,80),(42,92),(35,91)],2.3),([(26,69),(35,68),(36,79),(28,79)],2.7),([(17,69),(25,69),(27,78),(18,76)],2.9),
      ([(0,30),(9,31),(10,44),(5,50),(0,51)],2.9),([(11,32),(26,38),(20,46),(11,45)],2.8),([(27,38),(37,45),(40,52),(30,46)],2.6),
      ([(0,52),(6,51),(8,60),(0,62)],3.1),([(0,63),(8,61),(9,69),(0,70)],3.2),([(9,61),(15,66),(17,75),(10,74)],3.0)])
    # bout du museau : rostre plat, naseaux de serpent, petites plaques
    face(s,[([(0,70.6),(7,70),(8.4,81),(0,83)],3.4),([(8,70),(16,71),(17.6,80),(9,81)],3.2)])
    for sx in(-1,1):
        s.meche(f(sx,10,77.6),f(sx,13,73),f(sx,15.6,75),3.6,1.4,'jais',.8,0)
        s.meche(f(sx,19,84),f(sx,25,102),f(sx,16,124),9,1,'croc',3.2-.5*(sx>0));s.meche(f(sx,17.6,89),f(sx,21,102),f(sx,17,116),1.7,1,'croc',5.6-.8*(sx>0),0);dents(s,[(cx+sx*11,83,0,8),(cx+sx*28,87,-sx,12),(cx+sx*34,92,-sx,8),(cx+sx*4,82,0,6)],4.6,t=3-.5*(sx>0))
        for x,y in((13,82),(20.6,84),(28,87.4),(34.4,92.4),(38.6,99)): s.forme([f(sx,x-4,y-4),f(sx,x+4,y-2.6),f(sx,x+4.4,y+2.4),f(sx,x-1,y+3),f(sx,x-4.2,y+1)],E,3.4,amb=3.1-.6*(sx>0),force=3.4,lisse=False)
        for x,y in((37,108),(35,116),(31,123.6),(25.6,130),(19,135),(11.6,138.6),(4,140.4)): s.forme([f(sx,x+a,y+b) for a,b in((-3.6,-2.6),(1.6,-4.4),(4.6,.4),(1,4),(-3.6,2.4))],E,3.4,amb=2.9-.6*(sx>0),force=3.4)
    yeux_oro(s,cl,27,58);mousse_pins(s,[(cx+x,y,w) for x,y,w in CR],[(cx-15,29,1.2),(cx+16,30,1.0),(cx+1,25,1.5)]);return s
# ---------------------------------------------------------------- petit lievre
def lievre(s,x,y,k=1,sx=-1,cl=0):
    """lievre assis de profil, regarde vers sx ; (x,y) = sol"""
    p=lambda a,b:(x+sx*a*k,y+b*k);q=lambda L:[p(*a) for a in L];F='pelage'
    disque(s,*p(-13,-5),3.4*k,F,2.8)
    s.forme(q([(-13,-3),(-13,-12),(-6,-19),(3,-20),(8,-14),(8,-2),(4,0),(-9,0)]),F,8*k,amb=2.3,force=3.8);s.forme(q([(-11,-2),(-10,-10),(-3,-12),(2,-6),(2,0),(-9,0)]),F,5*k,amb=2.6,force=3.4)
    s.forme(capsule(p(5,-10),p(7,-2),2.4*k,2*k),F,2.6*k,amb=2.7);s.forme(capsule(p(-2,-1),p(8,-1),1.8*k,1.8*k),F,2*k,amb=2.8)
    for a,b,c in(((2,-28),(-5,-40),(-9,-48)),((5,-29),(1,-42),(1,-51))): s.meche(p(*a),p(*b),p(*c),5*k,2*k,F,2.9);s.meche(p(*a),p(*b),p(c[0],c[1]+4),1.8*k,1,'rose',4,0)
    s.forme(q([(-3,-24),(1,-31),(8,-31),(14,-26),(15,-22),(10,-18),(2,-18)]),F,6*k,amb=2.7,force=3.6)
    u=p(8,-26)
    if cl: s.ligne([p(6,-26),p(9,-25)],R[F][0])
    else: disque(s,*u,1.5*k,'laque',3,1);s.px([int(u[0])],[int(u[1]-1)],(255,255,255))
    u=p(14.6,-23.4);s.px([int(u[0])]*2,[int(u[1]),int(u[1])+1],R['rose'][3])
# ---------------------------------------------------------------- Okuninushi
def massettes(s,L,t=0,ep=1.):
    for x,y,h,b in L:
        s.meche((x,y),(x+b*.3,y-h*.6),(x+b,y-h),2*ep,1,'foret',2.6+t);s.meche((x,y),(x-7*ep,y-h*.35),(x-10*ep+b,y-h*.62),3*ep,1,'foret',2.3+t);s.meche((x+1,y),(x+6*ep,y-h*.3),(x+9*ep+b,y-h*.5),3*ep,1,'foret',2+t)
        s.ligne([(x+b,y-h),(x+b*1.1,y-h-5*ep)],R['massette'][4]);s.forme(capsule((x+b,y-h),(x+b*.8,y-h+11*ep),2.2*ep,2.4*ep),'massette',2.6*ep,amb=2.4+t,force=3.6)
def oku_fond():
    s=Toile(N,N);H=92;rg=np.random.default_rng(3)
    ciel(s,'05101a 091c26 0f2e38 1a4648 34685c 7a8c58 c8a850 f8dc80',7.6-(1-Y/H)*7-np.abs(X-128)/46.)
    for x0,x1,y in((96,136,14),(120,166,21),(-6,20,12)): nuage(s,x0,x1,y,'orage',2.6,1.8)
    for h,a,w,r_,t in((74,6,17.,'fond',3.4),(84,4,11.,'fond',1.8)): f=h+a*np.sin(X/w+h)+3*np.sin(X/(w*.4));s.pose((Y>f)&(Y<H+4),r_,t+B*.8,0)
    for x in range(4,160,7): pin(s,x+rg.integers(-2,3),86+rg.integers(-3,4),.3+.16*rg.random(),'sapin',1.4)
    brume(s,[(40,88,70,7,.45),(126,90,60,7,.5)],(196,190,120))
    # riviere : reflets dores
    s.pose(Y>=H,'vague',np.clip(2.1+B*.9-(Y-H)/80.,1,6),0);q=(Y>=H)&(np.abs(X-128)<(9+(Y-H)*.3))&((Y%3>0)|(B>0))&(B>-.4+(Y-H)/90.);s.pose(q,'massette',4.4+B,0)
    for _ in range(54): a=rg.random();y=int(H+1+a*60);x=int(rg.integers(-4,N));s.ligne([(x,y),(x+int(3+a*9),y)],R['massette'][5] if abs(x-128)<20+a*20 else R['vague'][4])
    # berge et massettes du fond
    massettes(s,[(x,112+(x%5),26+(x*7)%11,((x*3)%7)-3) for x in range(148,164,7)],-.7,.7);massettes(s,[(x,108+(x%4),22+(x*5)%9,((x*3)%5)-2) for x in range(2,30,8)],-.7,.65)
    f=138+4*np.sin(X/13.)-6*(X>110);s.pose((Y>f),'mousse',1.9+B*.9,0);s.pose(np.abs(Y-f)<1.2,'mousse',4,0)
    massettes(s,[(156,166,72,2),(150,166,52,-2)],.2,1.1)
    # poudre doree au sol et dans l'air
    d=((X-138)/26.)**2+((Y-156)/7.)**2;s.pose((d<1)&(B>d-.6),'massette',4.4+B,0)
    for _ in range(70):
        x,y=int(rg.integers(84,N)),int(rg.integers(40,150));s.px([x],[y],R['massette'][4+int(rg.integers(3))])
    return s
def boucle2(s,cx,sx,y):
    """boucles basses, bien detachees du visage : l'oreille reste visible"""
    x=cx+sx*20.4;t=2.9-.5*(sx>0)
    s.forme(capsule((cx+sx*13.4,36),(cx+sx*13.8,42),2.1,2.8),'hale',2.6,amb=2.5-.4*(sx>0));s.ligne([(cx+sx*14,37),(cx+sx*14.6,41)],R['hale'][2])
    s.meche((cx+sx*9,20),(cx+sx*19,20),(x,y-9),6,4,'jais',t)
    for y0,h in((y-6,6.6),(y+6.4,7.6)):
        s.forme([(x-4,y0),(x-3,y0-h*.62),(x,y0-h*.82),(x+3,y0-h*.62),(x+4,y0),(x+3,y0+h*.62),(x,y0+h*.82),(x-3,y0+h*.62)],'jais',4.4,amb=2.0-.3*(sx>0),force=4.2);s.meche((x-1.4,y0-h*.5),(x-2.2,y0),(x-1.4,y0+h*.5),1.4,1,'jais',3.8-.5*(sx>0),0)
    s.forme([(x-3.6,y-1.6),(x+3.6,y-1.6),(x+3.6,y+1.8),(x-3.6,y+1.8)],'laque',2,lisse=False,amb=2.8)
VIS="""
...........................
.BBBBB...............BBBBB.
.BBBBBBBBB.......BBBBBBBBB.
...BBBBBBBB.....BBBBBBBB...
.......BBBBq...qBBBB.......
..........qq...qq..........
..kkkkkkkk.......kkkkkkkk..
.kkkwIIkwkk.....kkwkIIwkkk.
...qwwIIwwq.....qwwIIwwq...
....nqqqqn..h.d..nqqqqn....
............h.dn...........
............h.dn...........
...........hh.ddn..........
..........nhhhdDDn.........
..........qnnDnnqq.........
...........................
...........................
........qqqqqkqqqqq........
.........nmmmmmmmn.........
...........DDDDD..........."""
VISF=VIS.split('\n');VISF[7]='...........................';VISF[8]='.kk......kk.....kk......kk.';VISF[9]='...kkkkkkkq.....qkkkkkkk...';VISF="\n".join(VISF)
def tete(s,cx,cl,p='hale'):
    P=R[p]
    # machoire carree, pommettes, joues creuses
    pts=[(cx-13.4,26),(cx,21),(cx+13.4,26),(cx+14.4,35),(cx+14,44),(cx+12.6,50),(cx+7.6,56.4),(cx+4,58),(cx-4,58),(cx-7.6,56.4),(cx-12.6,50),(cx-14,44),(cx-14.4,35)]
    m=s.masque(pts,False);u=X+.5-cx;w=Y+.5;t=np.full(m.shape,4.6);t[(u>6)]=4;t[(u>10)|(w>54.6)]=3;t[(w<28)]=3.4;t[(np.hypot((u+3)/6,(w-26.6)/2.2)<1)]=5
    for sx in(-1,1): a=sx*u;t[(a>8+.35*(50-w))&(w>43)&(w<54)]=3 if sx<0 else 2.4;t[np.hypot((a-9)/3.6,(w-40.6)/1.5)<1]=6 if sx<0 else 5
    t[(np.hypot(u/4.4,(w-54)/2.2)<1)]=5;s.pose(m,p,t,1)
    # barbe courte pleine, moustache reliee
    b=np.abs(u);q=m&((w>47)|((w>42)&(w<44)&(b<7.4))|((np.abs(b-7.6)<1.2)&(w>43)));q&=(b<9)|(b>12.6-.62*(w-44))|(w>51.6);q&=~((b<6.6-(w-44)*.7)&(w>44)&(w<48+(b>1.6)*1.4));s.pose(q,'jais',2.6-.9*(u>2)+B*.7,0)
    yeux(s,cx,27,VIS if not cl else VISF,((40,60,38),(130,180,96)),p,{'m':P[3],'w':(250,240,226),'n':P[3],'d':P[3],'D':P[2],'h':P[5],'q':P[1]})
def oku(cl=0,g=0):
    s=Toile(N,N);cx=82;r='chanvre';O=R['or'];S='nacre';C=R[r]
    # enorme sac, plus haut que l'epaule, bosseles et use
    s.forme([(60,52),(50,34),(36,24),(18,26),(4,40),(-6,66),(-8,96),(-2,124),(12,142),(34,150),(56,142),(70,118),(72,88),(68,64)],S,26,amb=1.8,force=4)
    for a,b,c,t in(((58,56),(36,44),(10,60),1.8),((60,60),(38,66),(12,98),1.7),((62,66),(48,90),(30,134),1.5),((57,50),(40,34),(20,36),2.4),((64,72),(60,100),(54,134),1.3),((8,60),(0,84),(4,112),2.6),((24,120),(36,130),(52,128),1.7)): s.meche(a,b,c,2.8,1.2,S,t,0)
    for a,b,c,t in(((30,48),(18,60),(12,80),4.8),((44,42),(34,40),(24,44),5),((34,90),(26,104),(24,120),4)): s.meche(a,b,c,2,1,S,t,0)
    # pieces cousues, dechirure
    for P,c in(([(12,102),(29,98),(33,114),(16,119)],'cuir'),([(34,62),(48,58),(51,71),(37,75)],'foret'),([(15,44),(27,40),(30,51),(18,55)],'laque')):
        s.forme(P,c,4,lisse=False,amb=2.6,force=2.2,cont=3)
        for i in range(4):
            a,b=P[i],P[(i+1)%4]
            for t in(.12,.37,.62,.87): x,y=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t;nx,ny=(b[1]-a[1]),-(b[0]-a[0]);l=math.hypot(nx,ny);s.ligne([(x-nx/l*1.4,y-ny/l*1.4),(x+nx/l*1.6,y+ny/l*1.6)],C[6])
    s.ligne([(6,72),(14,77),(21,86)],R[S][1])
    for x,y in((8,73),(12,76),(16,79.6),(19,83.6)): s.ligne([(x+1.6,y-2.2),(x-1.6,y+2)],R['laque'][3])
    # cordes autour du sac
    for P in([(-6,88),(20,92),(48,86),(72,78)],): tube(s,P,3,3,'cuir',2.8)
    # pantalon bouffant, noue
    s.forme([(cx-24,132),(cx+24,132),(cx+31,150),(cx+30,172),(cx-30,172),(cx-31,150)],'nacre',12,lisse=False,amb=1.7,force=3.8);s.ligne([(cx,140),(cx,160)],R['nacre'][0]);plis(s,[((cx-16,138),(cx-20,150),(cx-18,164),1.6),((cx+14,138),(cx+18,150),(cx+17,164),1.4),((cx-7,140),(cx-8,150),(cx-6,162),1.8)],'nacre')
    # tunique de chanvre
    s.forme([(cx-17,60),(cx+17,60),(cx+32,67),(cx+33,90),(cx+26,118),(cx+31,144),(cx+16,147),(cx,144),(cx-16,147),(cx-31,144),(cx-26,118),(cx-33,90),(cx-32,67)],r,14,amb=2.0,force=4)
    m=s.masque([(cx-17,60),(cx+17,60),(cx+32,67),(cx+33,90),(cx+26,118),(cx+31,144),(cx+16,147),(cx,144),(cx-16,147),(cx-31,144),(cx-26,118),(cx-33,90),(cx-32,67)]);q=nd.binary_erosion(m,iterations=2)&(X%3==0)&(Y%3==0);s.c[q]=(s.c[q]*.84).astype(np.uint8)
    plis(s,[((cx-18,84),(cx-14,100),(cx-16,116),1.6),((cx+18,84),(cx+15,100),(cx+18,116),1.3),((cx-18,126),(cx-21,134),(cx-20,144),1.6),((cx+16,126),(cx+21,134),(cx+20,144),1.3),((cx-4,126),(cx-5,134),(cx-4,143),1.8)],r)
    # col ouvert sur la poitrine
    s.forme([(cx-10,48),(cx+10,48),(cx+12,60),(cx+15,64),(cx+1,92),(cx-15,64),(cx-12,60)],'hale',7,amb=1.9,force=3.4);co=(np.abs(X+.5-cx)<8.6)&(Y>50)&(Y<61);s.pose(co,'hale',2+(X<cx-3),0);s.ligne([(cx,70),(cx,84)],R['hale'][2]);s.meche((cx-9,68),(cx-5,71),(cx-1,69),1.4,1,'hale',2.2,0);s.meche((cx+9,68),(cx+5,71),(cx+1,69),1.4,1,'hale',2,0)
    s.forme([(cx+12,57),(cx+20,60),(cx+4,97),(cx-3,94)],r,3,lisse=False,amb=2.1);s.forme([(cx-12,57),(cx-20,60),(cx+3,101),(cx+8,94)],r,3,lisse=False,amb=2.8)
    s.ligne([(cx-13,58),(cx+7,94)],R['laque'][3]);s.ligne([(cx-19,61),(cx+3,99)],R['laque'][3]);s.ligne([(cx+13,58),(cx+3,80)],R['laque'][3])
    # ceinture rouge nouee, gourde
    s.forme([(cx-27,114),(cx+27,114),(cx+28,123),(cx-28,123)],'laque',4,lisse=False,amb=2.3);s.meche((cx-24,117),(cx,119),(cx+24,117),1.4,1,'laque',4.4,0)
    s.meche((cx-3,122),(cx-10,132),(cx-9,150),5,3.4,'laque',3);s.meche((cx+1,122),(cx+3,134),(cx-2,154),5,3.4,'laque',2.6);s.forme([(cx-7,113),(cx+4,113),(cx+5,124),(cx-7,124)],'laque',4,amb=2.7)
    disque(s,cx+19,135,5.6,'cuir',2.7);disque(s,cx+19,126.4,3.6,'cuir',2.8);s.ligne([(cx+19,120),(cx+19,123)],O[4])
    # bras gauche de l'image : manche courte, avant-bras bande, poing sur la corde du sac
    s.forme([(cx-19,62),(cx-33,66),(cx-42,80),(cx-43,96),(cx-34,101),(cx-25,96),(cx-23,82)],r,10,amb=2.4,force=4.2);plis(s,[((cx-32,74),(cx-37,84),(cx-35,96),2)],r);s.ligne([(cx-43,94),(cx-34,99),(cx-26,95)],R['laque'][3])
    s.forme(capsule((cx-34,101),(cx-20,86),5.6,4.4),'hale',5,amb=2.4,force=3.6)
    for k in range(3): a=np.array((cx-31.6+k*3.6,103-k*4));s.meche(tuple(a+(-4,-4.6)),tuple(a+(.4,-.6)),tuple(a+(4,3)),2.6,2,'nacre',3)
    # bras droit de l'image : manche courte, main qui tient des massettes
    s.forme([(cx+19,62),(cx+32,66),(cx+43,79),(cx+46,95),(cx+37,101),(cx+28,96),(cx+25,82)],r,10,amb=1.9,force=4.2);plis(s,[((cx+32,74),(cx+38,84),(cx+38,96),1.4)],r);s.ligne([(cx+45,94),(cx+37,99),(cx+29,95)],R['laque'][3])
    s.forme(capsule((cx+38,101),(cx+48,88),5.4,4.2),'hale',5,amb=2.2,force=3.6)
    s.meche((cx+49.4,94.4),(cx+45.4,95),(cx+40.6,91.4),4,3.6,'cuir',2.8)
    x,y=cx+51,82
    for dx,h,b in((-3,52,-6),(1,60,1),(4,46,9)):
        s.meche((x+dx*.4,y+24),(x+dx*.6,y-10),(x+dx+b,y-h+6),2.2,1.4,'foret',3);s.ligne([(x+dx+b,y-h),(x+dx+b*1.1,y-h-6)],R['massette'][5]);s.forme(capsule((x+dx+b,y-h),(x+dx+b*.86,y-h+14),2.7,2.9),'massette',3,amb=2.7,force=3.8)
        for i in range(4): s.px([int(x+dx+b-1),int(x+dx+b+1)],[int(y-h+2+i*3),int(y-h+3+i*3)],R['massette'][6 if i%2 else 2])
    s.forme(capsule((x-1,y+3),(x-.6,y),4.8,4.6),'hale',5,amb=2.4)
    for k in range(4): s.forme(capsule((x-6,y-5+k*3.6),(x+3.4,y-5.4+k*3.6),2.1,1.9),'hale',2.5,amb=2.8)
    # col du sac, corde
    s.forme([(54,46),(62,50),(68,62),(70,76),(64,84),(58,72),(55,60)],S,6,amb=2.5,force=3.8);s.meche((58,54),(62,64),(66,78),1.8,1,S,1.7,0)
    tube(s,[(56,58),(64,60),(70,66)],3.4,3.4,'laque',2.8);s.meche((58,60),(52,70),(54,80),2.8,1.2,'laque',3)
    s.forme(capsule((cx-19,85),(cx-15,80),5,4.6),'hale',5,amb=2.5)
    for k in range(4): s.forme(capsule((cx-20.4+k*.5,72.4+k*3.6),(cx-10+k*.4,71+k*3.7),2.1,1.9),'hale',2.5,amb=2.9)
    # un seul magatama sur un cordon
    for sx in(-1,1): s.ligne([(cx+sx*10,58),(cx+sx*6,68),(cx,74)],R['laque'][3])
    magatama(s,cx-.6,75,1,'jade',1.2)
    tete(s,cx,cl)
    # cheveux
    s.forme([(cx-13.8,34),(cx-15,25),(cx-10.6,16),(cx,12.4),(cx+10.6,16),(cx+15,25),(cx+13.8,34),(cx+11.8,28),(cx+6,25.4),(cx,23),(cx-6,25.4),(cx-11.8,28)],'jais',9,amb=1.8,force=3.8)
    for sx in(-1,1):
        for k in range(4): s.meche((cx+sx*.6,14+k*2.4),(cx+sx*(11.5-k*1.4),16+k*1.8),(cx+sx*(13.6-k*1.4),28-k*2),3.4,2,'jais',3.0-.25*k-.5*(sx>0),0)
        boucle2(s,cx,sx,46)
    s.ligne([(cx,14),(cx,23)],R['jais'][0])
    s.forme([(cx-14,21.6),(cx-7,18.6),(cx,17.8),(cx+7,18.6),(cx+14,21.6),(cx+14,25.4),(cx+7,22.4),(cx,21.6),(cx-7,22.4),(cx-14,25.4)],'laque',2.4,lisse=False,amb=2.5);s.meche((cx+13,23),(cx+22,24),(cx+27,33),3,1.4,'laque',2.6)
    lievre(s,139,158,1.0,-1,cl)
    return s
# ---------------------------------------------------------------- lievre blanc sur les requins
def aileron(s,x,y,k,t=2.4,sx=1):
    """dos de requin a la surface, vu de loin"""
    s.forme([(x-15*k,y+2*k),(x-9*k,y-3*k),(x+1*k,y-5.4*k),(x+10*k,y-3.4*k),(x+16*k,y+2*k)],'requin',5*k,amb=t,force=3)
    s.forme([(x-4*k,y-4*k),(x-3*k,y-13*k),(x+4*k,y-4.6*k)],'requin',3*k,lisse=False,amb=t+.2)
    s.ligne([(x-18*k,y+2*k),(x-8*k,y+3*k),(x+6*k,y+2*k),(x+19*k,y+3*k)],R['vague'][6])
def lie_fond():
    s=Toile(N,N);rg=np.random.default_rng(12);H=84;d=np.hypot(X-112,Y-42)
    ciel(s,'040c14 08161f 0c242e 143842 205058 38706c',4.6-d/26)
    for _ in range(50): x,y=rg.integers(0,N),rg.integers(0,70);s.c[y,x]=[(170,210,200),(240,250,240),(90,130,130)][rg.integers(3)]
    m=d<33;s.pose(m,'croc',5.2-np.clip((X-112+Y-42)/26,-.6,1.7)+B*.6,0)
    for x,y,r in((126,34,5),(118,60,4),(98,24,4),(132,52,3.4),(104,50,3)): q=np.hypot(X-x,Y-y)<r;s.pose(q&m,'croc',3.4+B*.5,0)
    q=(d>=33)&(d<39)&(B>-.05);s.c[q]=(56,104,100)
    for x0,x1,y in((-6,34,26),(-6,20,33),(126,166,68),(138,166,75)): nuage(s,x0,x1,y,'foret',2.8,1.8)
    # ile d'Oki au loin
    f=H-13*np.exp(-((X-18)/14.)**2)-7*np.exp(-((X-38)/8.)**2);s.pose((Y>f)&(Y<H),'fond',2.6+B*.7,0);pin(s,16,73,.5);pin(s,24,75,.42)
    s.pose(Y>=H,'vague',np.clip(1.7+B*.9+(Y-H)/70.+2.2*np.exp(-np.abs(X-112)/14.)*(Y<H+30),1,6),0)
    for _ in range(70): a=rg.random();y=int(H+1+a*70);x=int(rg.integers(-6,N));s.ligne([(x,y),(x+int(3+a*9),y)],R['vague'][5 if rg.random()<.3 else 3])
    # la file des requins, de l'ile jusqu'a nous
    for x,y,k,t in((34,88,.34,1.6),(48,92,.46,1.8),(30,98,.6,1.9),(22,107,.8,2.1),(34,119,1.05,2.2)): aileron(s,x,y,k,t)
    # grande vague a griffes d'ecume, a droite
    s.forme([(166,90),(150,84),(140,88),(134,98),(138,104),(146,102),(150,108),(142,124),(128,136),(166,140)],'vague',10,amb=1.9,force=3.8)
    for a,b,c in(((158,92),(148,96),(144,122)),((164,98),(156,104),(150,130))): s.meche(a,b,c,2.6,1.4,'vague',4.4,0)
    for x,y,r in((150,84,4),(143,87,4),(137,92,3.8),(133,98,3.4),(136,103,3),(156,83,3.8),(163,86,4.4)): disque(s,x,y,r,'vague',4.8)
    for x,y in((129,95),(131,102),(137,108),(127,101),(141,81),(134,86),(133,107)): s.px([x,x+1],[y,y],R['vague'][6])
    return s
def lie(cl=0,g=0):
    s=Toile(N,N);cx=74;F='pelage';W=R[F];Q='requin'
    # requin du premier plan : dos, nageoire, tete vers la droite, oeil furieux, dents
    s.forme([(-4,146),(-8,124),(2,112),(10,126),(18,138)],Q,7,amb=2.2)
    m=s.forme([(-6,142),(16,130),(44,123),(78,121),(108,124),(132,131),(150,141),(153,147),(140,153),(112,160),(60,164),(10,160)],Q,20,amb=2.1,force=3.8)
    s.forme([(14,152),(50,150),(90,151),(120,153),(142,151),(136,157),(108,166),(40,168)],'croc',9,amb=2.4,force=3)
    s.forme([(118,151),(134,146),(149,148),(144,154),(130,158),(119,156)],'gueule',4,amb=1.8)
    for i in range(6): x=121+i*4.4;s.forme([(x-2,149.6-i*.5),(x+2,149-i*.5),(x+.2,154.6-i*.4)],'croc',1.8,lisse=False,amb=3)
    for i in range(5): x=123+i*4.4;s.forme([(x-1.8,158-i*.7),(x+1.8,157.4-i*.7),(x,153.6-i*.5)],'croc',1.6,lisse=False,amb=2.6)
    disque(s,127,139,3.2,'croc',3);s.pose(np.hypot(X+.5-128,Y+.5-139.4)<1.7,'jais',1,0);s.meche((120,135),(127,134),(134,140),3.4,1.4,Q,1.6);s.px([146],[142],R[Q][0])
    for i in range(4): s.meche((104+i*4,134),(101+i*4,141),(104+i*4,148),1.8,1,Q,1.2,0)
    s.meche((20,133),(70,124),(118,130),2.4,1,Q,4.6,0)
    s.forme([(76,152),(84,158),(80,170),(66,172),(68,160)],Q,5,amb=1.8)
    for x,y,l in((-4,158,30),(30,162,26),(92,162,34),(128,159,34),(60,158,14),(150,154,14)):
        for i in range(0,l,5): disque(s,x+i,y+math.sin(i)*1.2,2.4+(i%2)*.6,'vague',4.8,0)
    M=lambda a,b,c,w0,w1,t,cont=3,r=F: s.meche(a,b,c,w0,w1,r,t,cont)
    # jambe et bras du fond
    s.forme([(66,104),(76,100),(84,112),(78,122),(68,124),(62,116)],F,7,amb=1.5);s.forme([(44,121),(50,118),(66,119),(76,121),(76,126),(46,126)],F,4,amb=1.6)
    # queue
    for b,c in(((118,104),(122,98)),((120,108),(125,106)),((118,112),(122,115))): M((108,108),b,c,6,1.4,3)
    # corps cambre, en arriere
    s.forme([(70,58),(86,56),(98,66),(107,80),(112,96),(110,112),(100,122),(84,122),(72,114),(66,102),(62,88),(63,72)],F,17,amb=2.0,force=4.2)
    # poil du dos
    for a,b,c in(((96,66),(103,72),(107,82)),((102,74),(110,82),(113,92)),((107,86),(114,94),(115,104)),((90,60),(98,62),(103,70))): M(a,b,c,4,1,2.3)
    for k in range(16): x=92+(k*7)%17;y=72+k*2.6;s.meche((x,y),(x+1.6,y+3),(x+1,y+7),1.5,1,F,1.5 if k%2 else 3.6,0)
    # poitrail clair, longues touffes
    s.forme([(68,62),(79,62),(82,76),(80,94),(76,110),(69,106),(64,92),(63,76)],F,8,amb=3.1,force=2.8,cont=0)
    for k,(x,y,l) in enumerate(((67,64,15),(72,63,18),(77,63,15),(65,74,14),(70,76,16),(76,76,15),(67,88,13),(73,90,14))): M((x,y),(x-3,y+l*.5),(x-1.4,y+l),5,1,3.5-.1*(k%3),0);s.ligne([(x+2,y+4),(x+1,y+l-3)],W[3])
    # cuisse puissante et long pied
    s.forme([(82,98),(94,92),(106,97),(112,109),(108,120),(94,125),(80,122),(75,112)],F,12,amb=2.5,force=4)
    for k in range(9): x=84+(k*5)%22;y=101+k*1.8;s.meche((x,y),(x+2,y+2.6),(x+1.4,y+6),1.5,1,F,1.7 if k%2 else 4.2,0)
    s.forme([(58,122),(64,118.4),(82,118),(100,120),(106,124),(102,128),(62,128),(57,126)],F,5,amb=2.8,force=3.4)
    for x in(61,65): s.ligne([(x,122),(x-1,127)],W[1])
    for a in(90,97,103): M((a,121),(a+3,124),(a+6,123),3,1,2.6)
    # bras qui montre la file, a gauche
    s.forme([(72,68),(79,70),(80,78),(70,84),(56,83),(44,78),(42,73),(48,71),(58,74),(66,73)],F,6,amb=2.7,force=3.8)
    for a,b,c in(((60,82),(58,87),(61,90)),((67,83),(66,89),(69,92)),((53,81),(50,85),(52,88))): M(a,b,c,4,1,2.4)
    s.forme([(48,70),(40,68),(33,70),(32,75),(38,79),(47,78)],F,4,amb=2.9,force=3.2)
    s.forme([(36,70),(29,69.4),(23,71),(22.6,73.4),(29,74),(36,74.4)],F,2.6,amb=3);s.ligne([(34,76),(40,76.6)],W[1]);s.ligne([(33,73.6),(38,74)],W[2]);s.px([22,21],[72,72],W[1])
    # bras qui tient le ventre
    s.forme([(86,68),(95,74),(98,86),(93,96),(82,100),(72,97),(70,91),(76,89),(84,89),(87,83),(82,75)],F,7,amb=2.4,force=4)
    for a,b,c in(((96,84),(101,88),(100,94)),((93,93),(97,99),(94,104)),((86,98),(88,103),(85,107))): M(a,b,c,4.4,1,2.2)
    for k in(0,3): s.ligne([(71,92+k),(75,92.6+k)],W[1])
    # oreilles longues, bout noir
    for (a,b,c),t in((((84,32),(106,24),(122,6)),2.0),(((76,30),(88,10),(98,-8)),2.8)):
        a,b,c=map(np.array,(a,b,c));u=np.linspace(0,1,14)[:,None];P=(1-u)**2*a+2*u*(1-u)*b+u*u*c;D=np.gradient(P,axis=0);n=np.stack([-D[:,1],D[:,0]],1)/np.linalg.norm(D,axis=1)[:,None];w=(3.4+4.6*np.sin(np.linspace(.15,1,14)*math.pi*.92))[:,None]
        m=s.masque(np.concatenate([P+n*w,(P-n*w)[::-1]]),False);s.pose(m,F,s.vol(m,5,amb=t,force=3.8),1);v=s.masque(np.concatenate([P[1:-2]+n[1:-2]*w[1:-2]*.55,(P[1:-2]-n[1:-2]*w[1:-2]*.25)[::-1]]),False);s.pose(v,'rose',s.vol(v,3,amb=t-.5,force=2.4),0)
        z=m&(np.hypot(X-c[0],Y-c[1])<11+B*3);s.pose(z,'jais',2+(t>2.4)*.6,0)
    # tete de profil, nez a gauche, renversee par le rire
    for a,b,c in(((84,46),(94,48),(98,56)),((82,52),(92,57),(93,66)),((78,56),(84,64),(82,72)),((85,40),(95,41),(101,47))): M(a,b,c,7,1,2.7)
    s.forme([(48,52),(62,52),(68,56),(64,62),(56,65),(49,62),(46,57)],F,5,amb=2.2,force=3)
    s.pose(s.masque([(45,50),(56,50),(66,49),(64,55),(56,59.6),(50,58.6),(47,55)]),'gueule',2.2+B*.6,1);s.meche((61,56),(56,55),(51,57),3.4,2,'gueule',4.4,0)
    s.forme([(89,42),(86,33),(78,27),(68,26),(58,30),(49,37),(42,42),(39.6,46),(42,50),(50,51.6),(60,51),(67,48),(73,52),(80,55),(87,51)],F,11,amb=2.7,force=3.4)
    s.pose(s.masque([(46,50),(50.4,50.6),(50,56),(46.6,55)],False),'croc',4.6,1);s.ligne([(48,51),(48,55)],R['croc'][2])
    s.meche((66,49),(70,45),(71,42),1.6,1,'jais',1,0)
    # museau, nez, moustaches
    s.forme([(39,43),(43,41.6),(45,44),(42,47),(39,46)],'rose',2,amb=2.6);s.ligne([(42,47),(43,50)],W[1])
    for x,y in((47,46),(50,47.6),(53,46),(50,44.6)): s.px([x],[y],W[2])
    for a,b in(((50,47),(38,55)),((52,48),(43,60)),((49,45),(35,50))): s.ligne([a,b],W[5])
    s.meche((56,48),(64,46),(73,50),3,1,F,4.6,0)
    # oeil rouge, moqueur, cerne noir
    if cl: s.meche((57,40),(62,36.4),(69,40),2.2,1.4,'jais',1,0);s.ligne([(69,39),(72,41)],W[0])
    else:
        s.forme([(55.6,40),(60,35.6),(66,35),(70.6,38),(69,42),(63,43.6),(58,42.8)],'jais',3,amb=1,cont=0);m=s.masque([(57.4,40),(61,37.8),(66,37.6),(68.6,39),(67,41.4),(62.6,42.4)]);u=np.hypot(X+.5-62.4,Y+.5-40);s.pose(m,'cerise',np.clip(5-u/2.2,1.6,5),0);s.pose(u<1.3,'jais',1,0);s.px([60,61],[38,38],(255,255,255));s.ligne([(70,38),(74,36)],W[0])
    s.meche((55,34),(62,30.4),(71,33),2.4,1,F,1.6,0);s.meche((56,32.6),(63,29),(72,31.4),2,1,F,5,0)
    s.meche((60,45),(66,45.4),(71,43),1.6,1,F,2,0)
    # poils courts sur les raccords
    for k in range(22): x=70+(k*11)%36;y=60+(k*17)%52;q=(4,3.6,2)[k%3];s.meche((x,y),(x+1.6,y+2.4),(x+1.2,y+5.4),1.5,1,F,q,0)
    # toupet
    for a,b,c in(((70,29),(66,25),(60,25)),((75,28),(71,22),(65,21)),((80,29),(77,22),(71,18))): M(a,b,c,4.6,1,3.5)
    return s
K.update({'orochi':(oro_fond,oro),'okuninushi':(oku_fond,oku),'white-hare':(lie_fond,lie)})
if __name__=='__main__': planche(sys.argv[2:] or ['orochi','okuninushi','white-hare'],sys.argv[1]+'/trois4.png')
