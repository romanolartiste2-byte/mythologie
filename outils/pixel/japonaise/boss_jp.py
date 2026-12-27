"""gardiens des portes du Japon (neuf scenes). Les personnages viennent des portraits, a la meme taille de pixel.
python3 sprites_kami.py <sprites> ; SPR=<sprites> PXZ=2 python3 boss_jp.py <apercu.png> [ids]"""
import os
from chasse_jp import *
SPR=os.environ.get('SPR','.')
def sprite(n,h,x=112,y=40):
    """personnage d'un portrait, 1 pixel pour 1 pixel, coupe par le bas de l'image"""
    s=Toile(W,H);d=np.load(f'{SPR}/{n}.npz');n=int(bool(fermes(h)));c,a=d[f'c{n}'],d[f'a{n}'];l=min(160,SH[0]-y);s.c[y:y+l,x:x+160]=c[:l];s.a[y:y+l,x:x+160]=a[:l];return s
def eclairs(s,L,r='lin',c='ecume'):
    for x,y,l,sd in L:
        g=rr(sd);P=[(x,y)]
        for i in range(6): P.append((P[-1][0]+(g.random()-.5)*13,P[-1][1]+l/6))
        eclair(s,P,r,c);i=2+sd%3;a=P[i];eclair(s,[a,(a[0]+7*(1 if sd%2 else -1),a[1]+l*.16),(a[0]+9*(1 if sd%2 else -1),a[1]+l*.3)],r,c)
def feu_ame(s,x,y,k,f,r='prune'):
    halo(s,x,y-4*k,15*k,14*k,(150,110,240) if r=='prune' else (90,220,230),.5);b=1.6*S(f,x)
    for a,h,w,t in((-3,11,5,2.6),(3,13,5,2.8),(0,18,7,3.6)): s.meche((x+a*k,y),(x+a*1.5*k+b,y-h*.5*k),(x+a*.4*k-b,y-h*k),w*k,.8,r,t,1)
    s.pose(((xx-x)/(2.2*k))**2+((yy-y+3*k)/(3.6*k))**2<1,r,6,0)
def rochers(s,L,r='schiste',ton=0):
    for x,y,l,h,sd in L:
        g=rr(sd);n=7;P=[(x-l,y)]+[(x-l+2*l*(i+.5)/n,y-h*(.55+.45*math.sin(math.pi*(i+.5)/n))*(.72+.4*g.random())) for i in range(n)]+[(x+l,y)];s.forme(P,r,min(l,h)*.7,lisse=False,amb=2.+ton,force=4.2,grain=.4)
        for i in(1,3,5): a=P[i+1];s.ligne([a,(a[0]+2,a[1]+h*.3),(a[0]-1,a[1]+h*.5)],R[r][1])
# ---- 1. IZANAMI : le fond de Yomi
def iza_f(f):
    s=ciel('prune',3.4,1.,100,(C,46),70,1.6);g=rr(5)
    halo(s,8,30,46,50,(255,190,110),.75) # la sortie, au bout de la pente
    for i in range(24): a,b,c=g.random(3);x=192*i/23;h=(10+26*b)*(.55+.6*abs(x-C)/C);s.forme([(x-6-4*c,-3),(x+6+3*a,-3),(x+1.4,h*.6),(x+.4,h),(x-1.6,h*.55)],'encre',5,lisse=False,amb=2.1+.5*c,force=3.6)
    eclairs(s,[(50,6,46,3),(143,4,52,6),(172,12,46,9),(70,2,28,8),(122,0,30,4)],'soie','prune')
    rochers(s,[(16,102,34,34,3),(176,102,36,40,6),(58,102,26,22,8),(136,102,26,24,5)],'encre',1.)
    for x,y,k in((34,78,.9),(158,72,1.),(60,86,.7),(134,85,.7)): feu_ame(s,x,y,k,f)
    return s
def iza(f,h=0): return sprite('izanami',h)
def main_morte(s,x,y,k,a,f):
    F=tourne(x+S(f,x)*.7,y,k,1,a);s.meche(*F([(0,14),(1,5),(0,-3)]),4.2*k,3.4*k,'os',2.2,1,False);s.forme(F([(-4,-2),(4,-2),(5,-8),(-5,-8)]),'os',3*k,amb=2.4)
    for i in range(4): u=-4.2+2.8*i;s.meche(*F([(u,-7),(u*1.5,-13),(u*1.3-1,-18+abs(i-1.5))]),2.3*k,1,'os',2.9);s.px(*zip(F([(u*1.4,-12.6)])[0]),R['os'][1])
    s.meche(*F([(4,-3),(9,-6),(9,-11)]),2.2*k,1,'os',2.8)
def iza_d(s,f):
    for x,y,k,a in((54,98,.86,-14),(76,101,.7,8),(119,101,.7,-8),(143,98,.9,14),(170,99,.7,-6)): main_morte(s,x,y,k,a,f)
    # Izanagi et la dent de peigne qui brule
    x,y=20,98;halo(s,x+10,y-25,34,32,(255,180,80),.85+.1*S(f));bonhomme(s,x,y,1.1,'platre',1,'chignon');s.ligne([(x+3,y-16),(x+10,y-21)],R['porc'][4],4);s.ligne([(x+10,y-18),(x+10,y-27)],R['bois'][5],2);[s.meche((x+10+a,y-26),(x+10+a*1.5+S(f,a),y-31),(x+10,y-36+abs(a)*2),3.6,.8,'braise',3.6+b,0) for a,b in((-1.6,0),(1.6,.3),(0,1.6))]
# ---- 2. OROCHI : la vallee aux huit cuves
def oro_f(f):
    s=ciel('orage',3.2,1.,84,(C,40),80,1.7);lune(s,160,14,9,'os',36);crete(s,46,15,'jais',1.6,14,9);crete(s,60,12,'encre',2.4,15,8)
    for i,(x,h) in enumerate(((8,46),(186,48))): pin(s,x,84,h,.9,1 if i%2 else -1,-.6,i+3)
    for i in range(5): x,y=(20,58,104,142,178)[i],(64,72,60,70,66)[i];s.pose((((xx-x-2*S(f,i))/34)**2+((yy-y)/5)**2<1)&(BB>-.05),'orage',3.6,0)
    s.pose(yy>86+1.2*np.sin(xx*.13),'mousse',2.+BB*.7,1);return s
def oro(f,h=0):
    s=Toile(W,H);r='verre';b=S(f)
    L=[([(82,96),(56,74),(60,36),(74,13+b)],72,13+b,-1,.74,.5),([(110,96),(136,74),(132,36),(120,13-b)],122,13-b,1,.74,.2),([(74,100),(38,84),(36,50),(50,27-b)],46,27-b,-1,.92,.9),([(118,100),(154,84),(156,50),(142,27+b)],146,27+b,1,.92,.7),([(66,102),(20,96),(14,72),(30,52+b)],27,51+b,-1,.98,.4),([(126,102),(172,96),(178,72),(162,52-b)],165,51-b,1,.98,1.)]
    for P,x,y,q,k,g in L: corps(s,P,9.6*k,6.6*k,r,'croc',1 if q<0 else -1,n=130,ton=-.5);tete_serp(s,x,y,k,q,0 if h else g,h,r,'croc',-8,oe='braise',f=f,ton=-.2)
    corps(s,[(60,104),(34,102),(30,86),(44,76)],9,6.4,r,'croc',1,n=80,ton=-.1);tete_serp(s,42,77-b,.9,-1,0 if h else .7,h,r,'croc',2,oe='braise',f=f)
    q=sprite('orochi',h);s.c[q.a]=q.c[q.a];s.a|=q.a;return s
def cuve(s,x,y,k):
    s.forme([(x-9*k,y-10*k),(x+9*k,y-10*k),(x+7.6*k,y),(x-7.6*k,y)],'bois',7*k,lisse=False,amb=2.7);[s.ligne([(x+a*k,y-9*k),(x+a*.86*k,y-1)],R['bois'][2]) for a in(-5,-1.6,1.8,5)];[s.meche((x-8.8*k,y-j*k),(x,y-j*k+1),(x+8.8*k,y-j*k),1.7,1.7,'or',3,0,False) for j in(3,7)]
    s.pose(((xx-x)/(9.4*k))**2+((yy-y+10*k)/(2.7*k))**2<1,'bois',4.6,1);s.pose(((xx-x)/(7.8*k))**2+((yy-y+10*k)/(1.8*k))**2<1,'soie',4.4+(yy<y-10*k)*1.2,0)
def oro_d(s,f):
    for x,y,k in((16,93,.8),(146,93,.8),(168,92,.8),(5,100,1.),(28,100,1.),(152,100,1.),(174,100,1.),(192,100,1.)): cuve(s,x,y,k)
    x,y=60,99;bonhomme(s,x,y,1.05,'indigo',1,'chignon');s.ligne([(x+3,y-15),(x+9,y-19)],R['porc'][4],3);s.meche((x+8,y-17),(x+13,y-25),(x+17,y-35),2.6,1,'argent',4.4);s.ligne([(x+6,y-19),(x+11,y-17)],R['or'][4],2)
# ---- 3. LE SANGLIER BLANC DU MONT IBUKI
def san_f(f):
    s=ciel('orage',4.2,1.2,86,(130,34),90,1.8);g=rr(9);[s.pose(((xx-192*a-2*S(f,i))/(26+20*c))**2+((yy-30*b)/(5+5*c))**2<1,'jais',2.3+c+1.2*(yy<30*b-2)+BB*.7,0) for i,(a,b,c) in enumerate(g.random((16,3)))]
    s.forme([(-30,92),(4,44),(18,24),(28,14),(40,26),(66,52),(110,92)],'schiste',26,lisse=False,amb=1.7,force=3.6,grain=.4);m=s.masque([(8,38),(18,24),(28,14),(40,26),(50,37),(42,35),(36,43),(29,34),(20,44)],False);s.pose(m,'soie',4.4-.9*(xx>29)+BB*.6,0);crete(s,76,10,'jais',2.4,21,8)
    sol(s,88,'mousse',2.2);return s
def san(f,h=0):
    s=Toile(W,H);b=1.1*S(f);e=fermes(h);r='ivoire';g=rr(6)
    def patte(x,y,l,q):
        s.forme([(x-l,y),(x+l,y),(x+l*.62,82),(x+l*.45,95),(x-l*.5,95),(x-l*.6,82)],r,l,amb=2.2+q,force=4.4);[s.forme([(x+u*l*.62-l*.3,93),(x+u*l*.62+l*.3,93),(x+u*l*.7+l*.3,100),(x+u*l*.7-l*.36,100)],'jais',2.6,lisse=False,amb=2.6+q) for u in(-.5,.5)]
        for i in range(9): u=-1+2*i/8;s.meche((x+u*l*.9,y+2),(x+u*l*.8,y+9),(x+u*l*.7+1,y+17+3*(i%2)),3.2,.7,r,3.2+q-.5*u,0)
    patte(170,60,8,-.8);patte(116,64,7.5,-.8);s.meche((184,46+b),(194,42),(190,60+2*S(f,1)),4,1.4,r,2.6);[s.meche((190,56),(189+i,64),(186+2*i,70+S(f,1)),2.6,.8,r,3) for i in range(4)]
    m=s.forme([(66,40+b),(84,22+b),(110,14+b),(140,20+b),(170,34+b),(186,50+b),(184,68+b),(168,80),(136,86),(100,86),(76,76+b)],r,28,amb=2.,force=4.6)
    for i in range(300):
        a,c,d=g.random(3);x,y=70+112*a,16+b+68*c
        if m[min(199,int(y*Z)),min(383,int(x*Z))]: s.meche((x,y),(x+4,y+1.6),(x+8,y+5+3*d),2.6,.7,r,2.5+1.8*d-1.7*c,0)
    patte(152,60,10,.3);patte(98,64,9.5,.3)
    # criniere dressee, de la nuque a la croupe
    for c in(0,1):
        for i in range(30): u=(i+.5*c)/29;x=66+108*u;y=36+b-21*math.sin(math.pi*min(1,u*.86+.16))+3*c;l=(17-8*u)*(.75+.35*((i*7)%5)/4)*(1-.35*c);s.meche((x,y+7),(x+2,y-l*.4),(x+8+2*S(f,i*.5),y-l),4.2,.8,'argent' if not c else r,(1.9 if not c else 3.4)-.5*u,0 if c else 1)
    # la tete basse, prete a charger, tournee vers la gauche
    k=1.12;F=lambda P:[(60+a*k,52+b+c*k) for a,c in P]
    s.meche(*F([(20,-18),(30,-28),(27,-38)]),12,1.6,r,2.2)
    s.forme(F([(24,-24),(10,-25),(-3,-19),(-16,-7),(-28,3),(-37,9),(-37,21),(-26,25),(-10,27),(8,30),(24,28),(36,8)]),r,17,amb=2.4,force=4.8)
    for i in range(110):
        a,c,d=g.random(3);x,y=-8+38*a,-18+44*c
        if x<4 and y<4: continue
        s.meche(*F([(x,y),(x+4,y+1),(x+8,y+4+2*d)]),2.6,.7,r,2.6+1.9*d-1.2*c,0)
    # joue : longue barbe de poils
    for i in range(12): x=-4+2.6*i;s.meche(*F([(x,20-.3*i),(x+3,29),(x+6+S(f,i),37-abs(i-5)*.8)]),5,.8,r,3.1-.12*i)
    # oreille pointue rabattue
    s.meche(*F([(13,-16),(24,-26),(34,-25)]),13,1,r,3.1);s.meche(*F([(15,-16),(24,-23),(31,-23.6)]),6,.8,'fleur',2.2,0);[s.meche(*F([(12+i,-14-i),(18+i,-18-i),(23+i,-19-i)]),2.4,.7,r,4,0) for i in range(3)]
    G=0 if h else 4+1.3*S(f,1)
    s.forme(F([(-35,19),(-20,18),(-6,18),(2,20),(-4,24+G),(-20,26+G),(-33,23+G)]),'noir',4,amb=.9,force=1)
    if G: s.meche(*F([(-6,21+G*.6),(-16,20+G),(-27,21+G*.8)]),4.4,2,'babou',2.8,0);[s.meche(*F([(x,18.6),(x,20.4),(x-.6,22.4)]),2.8,.8,'os',4.4,0) for x in(-31,-26,-15,-10)]
    s.forme(F([(-34,22+G),(-20,24.6+G),(-4,22+G),(3,20),(10,27),(0,32+G*.6),(-18,32+G),(-32,28+G)]),r,5,amb=2.2)
    # defenses : la grande devant, la petite derriere le groin
    for x,y,w,t in((-28,21,.7,3.4),(-13,22,1.,4.)): s.meche(*F([(x,y+G*.6),(x-12*w,y-1),(x-12*w,y-24*w)]),6.6*w,1,'os',t);s.meche(*F([(x-2*w,y-1+G*.4),(x-10.6*w,y-4),(x-11.6*w,y-18*w)]),1.5,.7,'os',5.8,0)
    # groin
    s.forme(F([(-43,7),(-37,3),(-32,6),(-31,14),(-34,21),(-41,21),(-45,14)]),'fleur',6,amb=2.3,force=3.6);[s.pose(((xx-p[0])/1.9)**2+((yy-p[1])/2.5)**2<1,'noir',1,0) for p in(F([(-41,12)])[0],F([(-36.4,13)])[0])]
    for i in range(4): s.meche(*F([(-29+5*i,3-3.6*i),(-27+5*i,7-3.6*i),(-26+5*i,12-3*i)]),1.8,.8,r,1.4,0)
    # l'oeil de braise sous un sourcil lourd
    s.forme(F([(-9,-6),(-3,-11),(7,-11),(10,-6),(3,-2),(-5,-2)]),'noir',4,amb=.9,force=1);p=F([(1,-6.2)])[0]
    if e: s.ligne(F([(-6,-4),(1,-4),(8,-7)]),R['laque'][5],2)
    else: halo(s,p[0],p[1],16,13,(255,90,30),.5);d=np.hypot(xx-p[0],yy-p[1]);s.pose(d<4.2,'laque',3.2+2.6*np.clip(1-d/4,0,1),0);s.pose(d<2.2,'braise',5.6,0);s.px([p[0]-1.2],[p[1]-1.4],R['lin'][6])
    s.meche(*F([(-13,-5),(-2,-15),(13,-14)]),7,2,r,4.2);[s.meche(*F([(-10+4*i,-9-i*.9),(-8+4*i,-15-i),(-3+4*i,-19-i)]),3,.7,r,4.4-.2*i,0) for i in range(6)]
    return s
def san_d(s,f):
    # la grele
    for k,(a,c,d) in enumerate(rr(4).random((70,3))): u=(c+f/8)%1;x,y=(a*230-34*u)%W,u*104;s.ligne([(x,y),(x+1.6,y-4)],R['soie'][4+int(d>.5)]);d>.6 and s.pose(np.hypot(xx-x,yy-y)<1.1,'lin',6,1)
    x,y=9,99;bonhomme(s,x,y,.9,'laque',1,'chignon');s.ligne([(x+3,y-13),(x+8,y-15)],R['porc'][4],2)
# ---- 4. MICHIZANE, LE TONNERRE : au-dessus du palais de Kyoto
def tamb(s,x,y,k,a=0):
    d=np.hypot(xx-x,yy-y)/k;s.pose(d<10,'laque',3.4-(xx-x+yy-y)*.06/k+BB*.4,1);s.pose(d<8,'platre',5-(xx-x+yy-y)*.05/k+BB*.4,1)
    for i in range(3): u=math.radians(a+120*i);X,Y=x+3.6*k*math.cos(u),y+3.6*k*math.sin(u);s.pose(np.hypot(xx-X,yy-Y)<2.5*k,'jais',2.6,0);s.meche((X+2.*k*math.cos(u+.6),Y+2*k*math.sin(u+.6)),(X+3.6*k*math.cos(u+1.3),Y+3.6*k*math.sin(u+1.3)),(X+3.4*k*math.cos(u+2.1),Y+3.4*k*math.sin(u+2.1)),1.7*k,.7,'jais',2.6,0)
    for i in range(14): u=2*math.pi*i/14;s.px([x+9*k*math.cos(u)-.3],[y+9*k*math.sin(u)-.3],R['or'][5])
def ten_f(f):
    s=ciel('indigo',3.8,1.,92,(C,44),76,1.7);g=rr(14)
    for i,(a,b,c) in enumerate(g.random((46,3))): x,y=192*a,4+70*b;rond(s,x+1.6*S(f,a*6),y,14+12*c,6+5*c,'jais',8,cont=0,amb=1.4+1.1*c,force=2.8)
    P=[(C+62*math.cos(t),50+44*math.sin(t)) for t in np.linspace(math.pi*1.02,math.pi*1.98,9)];s.ligne([(C+62*math.cos(t),50+44*math.sin(t)) for t in np.linspace(math.pi*.9,math.pi*2.1,60)],R['laque'][3],3)
    for i in range(9): i!=4 and tamb(s,P[i][0],P[i][1]+.8*S(f,i),.94,i*40)
    eclairs(s,[(22,2,70,5),(168,0,72,8),(46,30,50,11),(146,34,46,4)],'lin','bleus')
    toit(s,30,82,30,13,'jais',.4,'or',7.);toit(s,164,80,32,14,'jais',.4,'or',7.);return s
def ten(f,h=0): return sprite('tenjin',h)
def ten_d(s,f):
    # les nuages cachent les pieds, le feu prend sur le toit
    g=rr(3)
    for i in range(17): a,b,c=g.random(3);x=44+104*i/16;rond(s,x+1.2*S(f,i),97+4*b,10+5*c,6+3*c,'jais',7,cont=1 if i%3==0 else 0,amb=2.2+c,force=3.4)
    rond(s,118,95,15,8,'jais',7,cont=1,amb=2.6,force=3.4)
    for x,y,k in((24,81,1.),(34,83,.7),(167,79,1.),(156,82,.7)): halo(s,x,y-6,22*k,18*k,(255,140,50),.5);[s.meche((x+a*k,y),(x+a*1.4*k+S(f,a+x),y-9*k),(x+a*.3*k-S(f,a),y-(18-abs(a)*2)*k),6*k,.8,'braise',3+b,1) for a,b in((-4,0),(4,.3),(0,1.7))]
# ---- 5. SOJOBO : les cedres du mont Kurama
def soj_f(f):
    s=ciel('indigo',3.8,1.2,96,(150,24),90,1.6);etoiles(s,60,60,'soie',8);lune(s,158,20,13,'os',50);crete(s,62,14,'jais',2.6,31,9);nuage_or(s,60,14,40);nuage_or(s,128,44,30);nuage_or(s,22,52,34)
    for i,(x,w) in enumerate(((6,8),(34,6),(56,4),(140,4.4),(166,6.4),(188,8))):
        s.forme([(x-w*.7,-4),(x+w*.7,-4),(x+w,90),(x+w*1.7,97),(x-w*1.7,97),(x-w,90)],'brun',w,lisse=False,amb=1.7+.1*w-.4,force=4);[s.ligne([(x+a*w,0),(x+a*w*1.1+1,40),(x+a*w*1.3,92)],R['brun'][1]) for a in(-.5,0,.5)]
        g=rr(i+2)
        for j in range(int(w)): y=6+9*j+3*g.random();q=1 if j%2 else -1;[s.meche((x+q*w*.6+q*a,y+a*.1),(x+q*(w+a),y+3),(x+q*(w+1+a),y+8+2*g.random()),3,.8,'mousse',2.+g.random(),0) for a in np.arange(0,w*1.6,1.6)]
    sol(s,90,'mousse',2.4);return s
def soj(f,h=0): return sprite('sojobo',h)
def corbeau(s,x,y,k,q,f):
    b=5*S(f,x);F=lambda P:[(x+q*a*k,y+c*k) for a,c in P]
    for w in(-1,1): s.meche(*F([(0,0),(w*9,-7-b*.3),(w*18,1-b)]),5*k,1,'jais',2.6);[s.meche(*F([(w*(6+3*i),-4-b*.3),(w*(8+3.4*i),0),(w*(9+3.6*i),5-b*.4)]),2.4*k,.8,'jais',2.2,0) for i in range(4)]
    s.forme(F([(-5,1),(0,-3),(6,-3),(8,0),(3,3),(-3,4)]),'jais',3*k,amb=2.8);s.meche(*F([(7,-1),(10,-.4),(12,1)]),2.4*k,.8,'or',3.6);s.px(*zip(F([(5.4,-1.6)])[0]),R['braise'][5])
def soj_d(s,f):
    for x,y,k,q in((30,24,.9,1),(66,34,.7,1),(136,16,.8,-1),(168,52,.8,-1)): corbeau(s,x,y+S(f,x),k,q,f)
    rochers(s,[(30,102,26,18,4),(168,102,24,14,7)],'schiste',.4)
    # le garcon et son sabre de bois
    x,y=29,85;bonhomme(s,x,y,1.1,'fleur',1,'chignon');s.ligne([(x+3,y-15),(x+9,y-20)],R['porc'][4],3);s.meche((x+7,y-18),(x+14,y-27),(x+19,y-37),2.4,1.6,'bois',4.8,1,False)
# ---- 6. TOMOMORI : la mer de Dan-no-ura
def navire(s,x,y,k,ton=0):
    F=lambda P:[(x+a*k,y+b*k) for a,b in P]
    s.ligne(F([(0,-4),(0,-34)]),R['bois'][3],2);s.forme(F([(-11,-32),(11,-32),(12,-12),(0,-9),(-12,-12)]),'laque',8*k,lisse=False,amb=1.9+ton);[s.ligne(F([(a,-31),(a*1.05,-12)]),R['laque'][1]) for a in(-5,0,5)]
    s.forme(F([(-24,-9),(-18,-4),(18,-4),(25,-11),(22,2),(14,6),(-14,6),(-21,1)]),'bois',5*k,lisse=False,amb=1.7+ton);s.forme(F([(8,-4),(8,-12),(18,-12),(18,-4)]),'bois',4*k,lisse=False,amb=1.4+ton)
def tom_f(f):
    s=ciel('orage',3.8,1.,60,(C,34),84,1.7);g=rr(6);[s.pose(((xx-192*a-2*S(f,i))/(24+18*c))**2+((yy-26*b)/(4+4*c))**2<1,'encre',2.4+1.2*(yy<26*b-1)+BB*.6,0) for i,(a,b,c) in enumerate(g.random((14,3)))]
    eclairs(s,[(30,4,44,7),(160,2,48,5)],'lin','glace');navire(s,28,56+S(f),.9,-.2);navire(s,172,55-S(f),.8,-.2);navire(s,60,53,.5,-.6);navire(s,140,53,.5,-.6)
    vagues(s,56,f,'orage',2.,12);return s
def tom(f,h=0): return sprite('tomomori',h)
def noye(s,x,y,k,q,f):
    """guerrier noye : casque, masque sombre, yeux de feu froid"""
    y+=1.4*S(f,x);F=lambda P:[(x+q*a*k,y+b*k) for a,b in P];halo(s,x,y-8*k,18*k,18*k,(80,200,210),.35)
    s.forme(F([(-13,14),(-12,2),(-5,-2),(6,-2),(13,3),(14,14)]),'encre',7*k,amb=2.6);[s.ligne(F([(-12,4+3*i),(13,4+3*i)]),R['laque'][3]) for i in range(3)]
    s.forme(F([(-6,-12),(6,-12),(6,-3),(3,0),(-3,0),(-6,-3)]),'silex',5*k,amb=2.);s.forme(F([(-10,-8),(-8,-17),(0,-21),(8,-17),(10,-8),(12,-4),(6,-10),(-6,-10),(-12,-4)]),'jais',6*k,lisse=False,amb=2.8);[s.meche(*F([(w*2,-17),(w*6,-22),(w*6,-28)]),2.4*k,.8,'or',3.4) for w in(-1,1)]
    [s.px(*zip(F([(a,-8)])[0]),R['glace'][6],2) for a in(-3,2.4)];s.meche(*F([(12,8),(17,-6),(18,-24)]),1.8*k,1.2*k,'bois',2.6,1,False);s.meche(*F([(18,-22),(20,-28),(17,-34)]),2.6*k,.8,'argent',4)
def crabe(s,x,y,k,f):
    b=S(f,x)*.6;[s.meche((x+q*5*k,y+(i-1)*k),(x+q*(9+i)*k,y-(4-i)*k),(x+q*(12+i)*k,y+(2+i)*k+b),1.6*k,.8,'laque',3) for q in(-1,1) for i in range(3)]
    for q in(-1,1): s.meche((x+q*5*k,y-2*k),(x+q*11*k,y-5*k),(x+q*8*k,y-10*k+b),2.6*k,3*k,'laque',3.4);s.meche((x+q*8*k,y-9*k+b),(x+q*10*k,y-12*k+b),(x+q*6*k,y-13*k+b),2.4*k,.8,'laque',4)
    s.forme([(x-7*k,y-2*k),(x-4*k,y-5*k),(x+4*k,y-5*k),(x+7*k,y-2*k),(x+5*k,y+4*k),(x-5*k,y+4*k)],'laque',5*k,amb=2.8);[s.meche((x+q*1*k,y-1.4*k),(x+q*3*k,y-2.6*k),(x+q*5*k,y-2.4*k),1.2,.7,'noir',1,0) for q in(-1,1)];s.ligne([(x-2.4*k,y+2*k),(x,y+1.2*k),(x+2.4*k,y+2*k)],R['noir'][0])
def tom_d(s,f):
    for x,y,k,q in((14,78,.86,1),(178,78,.86,-1),(42,84,1.,1),(150,84,1.,-1)): noye(s,x,y,k,q,f)
    vagues(s,91,f+3,'orage',2.6,13);[s.pose(((xx-x)/(10+2*S(f,x)))**2+((yy-92)/1.6)**2<1,'ecume',5+BB,0) for x in(40,C,150)];crabe(s,20,95,1.,f);crabe(s,172,96,1.,f);crabe(s,C+34,97,.7,f)
# ---- 7. SHUTEN-DOJI : le palais de fer du mont Oe
def oni_t(s,x,y,k,r,cri,f,h=0):
    F=lambda P:[(x+a*k,y+b*k) for a,b in P];M=lambda q,P:F([(q*a,b) for a,b in P])
    for q in(-1,1): s.meche(*M(q,[(8,-10),(16,-22),(11,-30)]),6*k,1,'os',3.4);[s.meche(*M(q,[(10,-8+4*i),(19,-12+6*i),(24,-6+8*i)]),5.4*k,1,cri,2.6) for i in range(4)]
    s.forme(F([(-20,30),(-17,18),(-7,13),(7,13),(17,18),(20,30)]),r,9*k,amb=2.1);s.forme(F([(-12,-6),(-7,-13),(0,-14),(7,-13),(12,-6),(12.6,4),(8,14),(0,17),(-8,14),(-12.6,4)]),r,10*k,amb=2.4,force=4.6);[s.meche(*F([(a,-12),(a*1.3,-19),(a*1.8,-22+abs(a)*.4)]),4*k,1,cri,2.8) for a in(-6,-2,2,6)]
    for q in(-1,1):
        s.forme(M(q,[(2,-2),(5,-6),(10,-5),(10,0),(5,1)]),'noir',2,cont=0,amb=.8,force=1);p=M(q,[(6.2,-2.4)])[0];s.pose(np.hypot(xx-p[0],yy-p[1])<2.7*k,'jaune',5,0);s.px([p[0]-.4],[p[1]-.4],R['noir'][0],2);s.meche(*M(q,[(1.6,-4),(6,-9.6),(13,-9)]),3*k,1,r,4)
    s.forme(F([(-3,0),(3,0),(4,5),(-4,5)]),r,3*k,cont=0,amb=3.2);s.forme(F([(-7,7),(7,7),(6,12),(0,13.6),(-6,12)]),'noir',3*k,amb=.9,force=1);[s.meche(*M(q,[(5,12.6),(5.6,9),(5,5.4)]),2.6*k,.7,'os',4.8) for q in(-1,1)]
def shu_f(f):
    s=ciel('sang',4.4,1.4,100,(C,40),80,1.7);[s.pose((np.abs(yy-y)<.6)|((np.abs(((xx+(j%2)*16)%32)-16)<.5)&(yy>y)&(yy<y+13)),'fer',1.6,0) for j,y in enumerate(range(0,100,13))]
    for x,w in((8,6),(40,4.4),(152,4.4),(184,6)): s.forme([(x-w,-4),(x+w,-4),(x+w,97),(x-w,97)],'fer',w,lisse=False,amb=1.9);[(s.forme([(x-w-1.4,y),(x+w+1.4,y),(x+w+1.4,y+5),(x-w-1.4,y+5)],'fer',2.4,lisse=False,amb=2.6),[s.px([x+a],[y+2],R['fer'][6],2) for a in(-w*.6,0,w*.6)]) for y in(18,60)]
    s.forme([(-4,6),(196,6),(196,15),(-4,15)],'fer',4,lisse=False,amb=2.2);[s.px([x],[10],R['fer'][6],2) for x in range(3,192,12)]
    for x,y in((24,33),(168,33),(58,28),(134,28)): halo(s,x,y,26,24,(255,150,50),.6+.08*S(f,x));s.ligne([(x,15),(x,y-8)],R['noir'][1]);s.forme([(x-5,y-7),(x+5,y-7),(x+7,y),(x+5,y+7),(x-5,y+7),(x-7,y)],'braise',6,amb=3.7,force=2.4);[s.ligne([(x-6.4,y+a),(x+6.4,y+a)],R['braise'][3]) for a in(-4,-1,2,5)];s.forme([(x-4,y-9),(x+4,y-9),(x+4,y-7),(x-4,y-7)],'jais',1.4,lisse=False,amb=2.6)
    sol(s,92,'bois',2.4,l=12);oni_t(s,31,70+S(f,1),.98,'indigo','os',f);oni_t(s,161,70+S(f,3),.98,'verre','braise',f);return s
def shu(f,h=0): return sprite('shuten-doji',h)
def shu_d(s,f):
    for x,y,k in((10,101,.8),(182,101,.8)):
        s.forme([(x-9*k,y),(x-11*k,y-9*k),(x-6*k,y-17*k),(x+6*k,y-17*k),(x+11*k,y-9*k),(x+9*k,y)],'platre',8*k,amb=2.5);s.forme([(x-6*k,y-20*k),(x+6*k,y-20*k),(x+5*k,y-15*k),(x-5*k,y-15*k)],'laque',2.4,lisse=False,amb=2.8);s.meche((x-10*k,y-10*k),(x,y-6*k),(x+10*k,y-10*k),2.2,2.2,'os',3.6,0,False)
    # Raiko et ses hommes, deguises en moines
    for x,r in((55,'platre'),(137,'chanvre' if 'chanvre' in R else 'platre')): bonhomme(s,x,100,.92,r,1 if x<C else -1)
# ---- 8. TAMAMO : le renard a neuf queues
def tam_f(f):
    s=ciel('laque',4.2,1.,100,(C,34),92,1.6);m=np.hypot(xx-C,yy-32)<41;halo(s,C,32,74,66,(255,120,60),.5);s.pose(m,'braise',3.9+1.2*np.clip(1-np.hypot(xx-C+8,yy-22)/40,0,1)+BB*.6,0);nuage_or(s,22,16,40);nuage_or(s,172,22,40);nuage_or(s,34,60,30,2.6);nuage_or(s,164,64,30,2.6)
    crete(s,82,9,'jais',2.,17,8);return s
def queue_g(s,a,b,c,w,r='tigre',f=0,ton=0):
    a,b,c=[np.array(p,float) for p in(a,b,c)];T=np.linspace(0,1,40)[:,None];P=(1-T)**2*a+2*T*(1-T)*b+T*T*c;D=np.gradient(P,axis=0);D/=np.linalg.norm(D,axis=1,keepdims=True);Nn=np.stack([-D[:,1],D[:,0]],1);w_=(w*(.28+1.05*np.sin(math.pi*np.clip(T*.86+.04,0,1))**.9*(.45+.6*T)))[:,0]
    m=s.forme([tuple(p) for p in np.concatenate([P+Nn*w_[:,None]/2,[P[-1]+D[-1]*w*.3],(P-Nn*w_[:,None]/2)[::-1]])],r,w*.45,amb=2.1+ton,force=4.4)
    g=rr(int(abs(c[0])*7)+3)
    for i in range(3,39,2):
        for q in(-1,1): p=P[i-3]+Nn[i-3]*w_[i-3]*.36*q;e=P[min(39,i+3)]+Nn[min(39,i+3)]*(w_[min(39,i+3)]*.5+2.6)*q+D[i]*2;z='os' if i>27 else r;s.meche(p,(p+e)/2+Nn[i]*q,e,w*.3,.8,z,2.5+ton+.3*q,1 if i%4==1 else 0)
    for _ in range(46):
        i=int(3+33*g.random());u=(g.random()-.5)*.74;z='os' if i>25+5*math.cos(u*7) else r;p=P[i]+Nn[i]*w_[i]*u;j=min(39,i+4+int(3*g.random()));q=P[j]+Nn[j]*w_[j]*u*1.05;s.meche(p,(p+q)/2+Nn[i]*(g.random()-.5)*2,q,w*(.1+.07*g.random()),.7,z,(3.3 if z=='os' else 2.5)+ton+1.5*g.random()-1.4*u,0)
    for u in(-.3,-.1,.12,.32): e=P[-1]+D[-1]*w*(.62-abs(u))+Nn[-1]*w*u*.5;q=P[29]+Nn[29]*w_[29]*u*1.3;s.meche(q,(q+e)/2+Nn[33]*u*4,e,w*.3,.8,'os',3.5+ton-u,0)
def tam(f,h=0):
    s=Toile(W,H);b=1.*S(f);e=fermes(h);r='tigre'
    for i in(-4,4,-3,3,-2,2,-1,1,0): a=math.radians(-90+i*21.5);l=84-3*abs(i);d=2.4*S(f,i);queue_g(s,(C+i*2.4,92),(C+math.cos(a)*l*.62+i*2,78+math.sin(a)*l*.6),(C+math.cos(a)*l*1.12+d+i*3,76+math.sin(a)*l*.88+abs(i)*2.5),19,r,f,-.25+.1*(i%2))
    # corps couche, pattes avant
    s.forme([(58,102),(60,84),(74,72+b),(118,72+b),(132,84),(134,102)],r,20,amb=2.1);[s.meche((C+x,70+b+abs(x)*.3),(C+x*1.1,82),(C+x*.8,94-abs(x)*.5),7,1,'os',3.4-.02*x) for x in(-20,20,-13,13,-6,6,0)]
    for q in(-1,1):
        s.forme(capsule((C+q*32,84),(C+q*35,96),9,8),r,8,amb=2.6);[s.forme(capsule((C+q*35+(i-1)*5.4,95),(C+q*35+(i-1)*5.8,99),3.2,3.2),'os',3,amb=2.8) for i in range(3)];[s.meche((C+q*35+(i-1)*5.8,98),(C+q*35+(i-1)*6,101),(C+q*35+(i-1)*6,104),2.6,.8,'jais',2) for i in range(3)]
    cx,cy,k=C,47+b,1.32;F=lambda P:[(cx+a*k,cy+c*k) for a,c in P];M=lambda q,P:F([(q*a,c) for a,c in P])
    for q in(-1,1):
        s.forme(M(q,[(6,-12),(13,-34),(18,-37),(23,-20),(20,-4)]),r,8*k,amb=2.5-(q>0)*.3,lisse=False,force=4.2);s.forme(M(q,[(10,-13),(15,-30),(17.6,-31),(20,-18),(17,-8)]),'laque',5*k,cont=0,amb=2.2,lisse=False);[s.meche(*M(q,[(11+2*i,-10),(13+1.6*i,-18),(15+1.4*i,-25+2*i)]),2.4*k,.8,'os',4,0) for i in range(3)];s.meche(*M(q,[(14,-32),(17,-38),(19,-41)]),4*k,.8,'jais',2.4)
        for i in range(7): u=i/6;s.meche(*M(q,[(17-5*u,-4+13*u),(27-8*u,1+15*u),(31-13*u,9+17*u)]),8*k,1,'os' if i>2 else r,3.2-(q>0)*.4)
    s.forme(F([(0,-17),(8,-16),(17,-9),(20,1),(15,10),(8,15),(5,21),(0,23),(-5,21),(-8,15),(-15,10),(-20,1),(-17,-9),(-8,-16)]),r,15*k,amb=2.5,force=4.6)
    for q in(-1,1): s.forme(M(q,[(1.4,6),(7,4),(15,3),(17,7),(12,12),(7,15),(4,20),(1,20)]),'os',6*k,cont=0,amb=3.-(q>0)*.4,force=3.4);[s.meche(*M(q,[(9+2.6*i,5+i),(12+2.6*i,8+i),(13+2.4*i,12-i)]),2.4*k,.8,'os',4-.3*i,0) for i in range(3)]
    s.forme(F([(-3.4,-8),(3.4,-8),(4.6,8),(3.4,15),(-3.4,15),(-4.6,8)]),r,4*k,cont=0,amb=3.2,force=3.4)
    G=0 if h else 5+1.3*S(f,1)
    if G: s.forme(F([(-7,18),(7,18),(5.6,23+G),(0,26+G),(-5.6,23+G)]),'os',4*k,amb=2.3);s.forme(F([(-5.4,18),(5.4,18),(4.2,22+G),(0,24+G),(-4.2,22+G)]),'gueule',3*k,cont=0,amb=1.4);s.meche(*F([(0,19+G*.5),(1,22+G),(0,24.6+G)]),4*k,2,'babou',3.4,0);[s.meche(*M(q,[(3.6,22.4+G),(4.2,20+G),(3.6,17.6+G)]),2*k,.7,'lin',4.7) for q in(-1,1)]
    s.forme(F([(-8,14),(-3,12),(0,14),(3,12),(8,14),(7,19),(3,21),(0,19),(-3,21),(-7,19)]),'os',4*k,amb=3.2);[s.meche(*M(q,[(4.4,18.4),(5,22),(4,26)]),2.6*k,.7,'lin',4.9) for q in(-1,1)] if G else 0;s.forme(F([(-3.6,11.4),(3.6,11.4),(2.4,15),(0,16),(-2.4,15)]),'jais',2.4*k,amb=2.4);s.px(*zip(F([(-1.6,12.4)])[0]),R['soie'][5],2);[s.meche(*M(q,[(6,16),(14,16+i*2),(22,14+i*5)]),1.1,.6,'lin',5,0) for q in(-1,1) for i in range(3)]
    for q in(-1,1):
        s.forme(M(q,[(3.4,1.6),(7,-4.4),(14.6,-8),(17.4,-7),(14,-1),(8,2.6)]),'jais',3,amb=1.);z=s.masque(M(q,[(5,.8),(8,-3),(13.6,-6),(15.4,-5.6),(12.6,-1.4),(8,1.4)]))
        if e: s.ligne(M(q,[(4.6,.8),(10,-1),(16,-6.4)]),R['laque'][5],2)
        else: p=M(q,[(9.8,-2.2)])[0];d=np.hypot(xx-p[0],yy-p[1]);s.pose(z,'jaune',4.4+1.4*np.clip(1-d/7,0,1)+BB*.3,0);s.pose(z&(np.abs(xx-p[0])<1.1),'noir',1,0);s.px([p[0]-2.4],[p[1]-1.6],R['lin'][6])
        s.meche(*M(q,[(2,-2),(9,-10.4),(18,-10.6)]),3*k,1,'laque',3.8,1);s.meche(*M(q,[(9,4),(14,4),(18,0)]),2*k,.8,'laque',4,0)
    # la perle de feu et le diademe de cour
    s.meche(*F([(-15,-13),(0,-20),(15,-13)]),4.4,4.4,'or',3.8,1,False);[s.meche(*F([(x,-16.4+abs(x)*.16),(x*1.1,-22),(x*1.2,-27+abs(x)*.5)]),4.6,1,'or',3.6) for x in(-10,-5,5,10)];s.meche(*F([(0,-17),(0,-25),(0,-33)]),6,1,'or',4);p=F([(0,-19.4)])[0];rond(s,p[0],p[1],3.6,3.6,'laque',3.4,amb=3);return s
def tam_d(s,f):
    # la pierre qui tue, fendue en deux, et son gaz
    for x,q in((16,1),(176,-1)):
        s.forme([(x-15,102),(x-13,84),(x-5,76),(x-1,82),(x-3,92),(x-1,102)],'schiste',9,lisse=False,amb=2.6,grain=.5);s.forme([(x+2,102),(x+1,92),(x+3,80),(x+9,79),(x+15,88),(x+17,102)],'schiste',9,lisse=False,amb=2.2,grain=.5);halo(s,x,82,20,26,(170,90,230),.65+.1*S(f,x));feu_ame(s,x+.6,92,.95,f)
# ---- 9. LA NUIT SANS FIN : elle tient la pierre fermee sur le soleil
def nui_f(f):
    s=ciel('encre',2.6,1.,100,(C,52),80,2.);g=rr(23)
    for i,(a,b,c) in enumerate(g.random((40,3))): rond(s,192*a+1.5*S(f,i),88*b,18+12*c,8+6*c,'encre',9,cont=0,amb=1.3+c,force=2.4)
    halo(s,C,66,84,66,(255,170,60),.55+.06*S(f));rochers(s,[(20,104,50,52,3),(172,104,50,54,6)],'schiste',-.3)
    # la bouche de la grotte : l'or passe autour de la pierre
    m=((xx-C)/50)**2+((yy-76)/44)**2<1;s.pose(m,'braise',5.7-2.6*np.clip(np.hypot((xx-C)/50,(yy-76)/44)-.82,0,1)*4+BB*.5,1)
    for i in range(26): a=math.pi*2*i/26+.04;l=1.18+.16*(i%2)+.04*S(f,i);s.meche((C+48*math.cos(a),76+42*math.sin(a)),(C+53*math.cos(a+.02),76+46*math.sin(a+.02)),(C+51*l*math.cos(a),76+45*l*math.sin(a)),4.4,.8,'or',4.6,0)
    return s
def nui(f,h=0):
    s=Toile(W,H);b=1.2*S(f);e=fermes(h);r='encre'
    # la pierre
    s.forme([(C-32,102),(C-35,80),(C-28,60),(C-14,50),(C+4,47),(C+21,53),(C+32,66),(C+35,86),(C+31,102)],'pierre',26,amb=2.2,force=4.6,grain=.5);[s.ligne([(C+x,y),(C+x+4,y+7),(C+x+1,y+13),(C+x+6,y+20)],R['pierre'][1]) for x,y in((-24,62),(12,72),(22,54),(-10,80))]
    # la nuit : une masse de brume penchee sur la pierre
    m=s.forme([(-8,60),(4,30),(26,12+b),(58,2+b),(C,-6),(134,2+b),(166,12+b),(188,30),(200,56),(178,46),(160,36+b),(140,32+b),(120,33+b),(C,36+b),(72,33+b),(52,32+b),(32,36+b),(14,46)],r,24,amb=1.9,force=4.2)
    for i in range(24): u=i/23;x=4+184*u;y=48-14*math.sin(math.pi*u)+b;s.meche((x,y-9),(x+3*math.sin(i*2),y),(x+6*math.sin(i*2.6)+2*S(f,i),y+7+5*(i%3)),7,1,r,2.4+(i%2)*.5,1)
    g=rr(8)
    for i in range(70): a,c,d=g.random(3);x,y=12+168*a,4+28*c;m[int(y*Z),int(x*Z)] and s.meche((x,y),(x+7,y-2),(x+13,y+2),2.4,.7,r,3.2+1.5*d,0)
    # les mille voix : petits yeux rouges
    V=[]
    for i in range(90):
        a,c,d=g.random(3);x,y=10+172*a,5+28*c
        if abs(x-C)<46 or any(np.hypot(x-u,(y-v)*1.6)<9 for u,v in V) or not m[int(y*Z),int(x*Z)]: continue
        V.append((x,y));z=(1.3+1.5*d);q=((xx-x)/(1.7*z))**2+((yy-y)/z)**2<1;(s.ligne([(x-1.6*z,y),(x+1.6*z,y)],R['laque'][3]) if e else (s.pose(q,'laque',4.4,1),s.pose(q&(np.abs(xx-x)<.5*z),'noir',1,0)))
    # deux grands yeux et une bouche sans fond
    for q in(-1,1):
        P=lambda L:[(C+q*x,y+b) for x,y in L];s.forme(P([(6,27),(14,16),(30,10),(38,13),(30,25),(16,31)]),'noir',5,amb=.9,force=1);z=s.masque(P([(10,26),(16,19),(29,14),(34,15.4),(27,23.4),(16,28)]))
        if e: s.ligne(P([(9,27),(20,24),(35,14)]),R['laque'][5],3)
        else: d=np.hypot(xx-C-q*21,yy-21.6-b);s.pose(z,'laque',2.6+3.2*np.clip(1-d/13,0,1)+BB*.5,0);s.pose(z&(d<2.6),'jaune',6,0)
        s.meche(*P([(4,22),(17,8),(42,8)]),7,1.6,r,4)
        # les bras de brume qui serrent la pierre
        s.meche((C+q*84,46),(C+q*70,84),(C+q*40,70+b),17,10,r,2.7,1,False);s.forme(P([(43,62),(35,58),(29,64),(30,76),(38,80),(45,74)]),r,7,amb=2.8)
        for i in range(4): s.meche(*P([(33,62+5*i),(23,60+5.6*i),(15-1.4*i,64+6*i)]),5.4,1.8,r,3.6-.2*i);s.meche(*P([(18-1.4*i,62.4+5.8*i),(14-1.4*i,64+6*i),(10-1.4*i,68+6*i)]),2.8,.7,'os',3.6)
    return s
def nui_d(s,f):
    # la corde sacree coupee, les coqs qui attendent le jour
    for x,q in((34,1),(158,-1)):
        F=lambda P:[(x+q*a,96+c) for a,c in P];rochers(s,[(x,104,15,9,int(x))],'schiste',.6)
        for i in range(5): s.meche(*F([(-7,-9),(-15-i,-15-2.4*i+S(f,x)),(-14+2*i,-23-1*i)]),3.4,.8,'jais' if i%2 else 'verre',3)
        s.forme(F([(-9,-9),(-2,-13),(4,-19),(8,-19),(8,-11),(4,-5),(-4,-4)]),'os',6,amb=2.9);s.forme(F([(3,-18),(5,-24),(10,-24),(11,-19),(8,-15)]),'os',4,amb=3.2);s.forme(F([(4,-23),(5,-27),(7,-25),(8,-28),(10,-25),(11,-23)]),'laque',2,lisse=False,amb=3.4);s.meche(*F([(10,-21.6),(13,-21.4),(15,-20)]),2.8,.8,'or',4);s.meche(*F([(10,-19),(11,-16),(10,-14)]),2.6,1,'laque',3.6);s.px(*zip(F([(8.4,-22)])[0]),R['noir'][0],2);[s.ligne(F([(a,-5),(a,0),(a+3,0)]),R['or'][4]) for a in(-1,2)];s.meche(*F([(-5,-10),(0,-6),(4,-9)]),4,1,'os',2.2)
B_JP={'izanami':(iza_f,iza,iza_d),'orochi':(oro_f,oro,oro_d),'white-boar-of-ibuki':(san_f,san,san_d),'tenjin':(ten_f,ten,ten_d),'sojobo':(soj_f,soj,soj_d),'tomomori':(tom_f,tom,tom_d),'shuten-doji':(shu_f,shu,shu_d),'tamamo':(tam_f,tam,tam_d),'endless-night':(nui_f,nui,nui_d)}
if __name__=='__main__': monter({k:B_JP[k] for k in sys.argv[2:] or B_JP},sys.argv[1],4)
from enfer_jp import E_JP;B_JP.update(E_JP)
