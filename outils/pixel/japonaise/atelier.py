"""Atelier des portraits japonais : decors, corps, visages, coiffures et objets reglables. Chaque perso garde sa scene et ses objets."""
from kami4 import *
R.update({
'noirb':hx('05060c 0c0e1a 161a2c 242a44 3a4468 60709c a0b0d8'),
'ocre':hx('140a04 4a2408 7c4410 b0701c d8a03c f0cc74 fff0bc'),
'violet':hx('0a0614 22103c 3c1c64 5c2e90 8450b8 b084dc e4c8fc'),
'eau':hx('04101c 0c2c44 14506c 208098 48b4c0 90e0dc e8fffc'),
'sang':hx('0c0206 340610 5c0c1a 8c1824 b83034 dc5c50 ffa88c'),
'pecheur':hx('060e14 12283a 1e4258 34647c 5c90a4 98c0cc dceef0'),
'kaki':hx('140804 5c1c08 943410 cc5818 ec8430 fcb45c ffe4a4'),
'ombre':hx('040408 0a0a12 12121e 1c1c2c 28283c 3a3a54 585878'),
'mortg':hx('0a1014 34444c 5c7478 88a09c b0c4bc d4e2d8 f4fcf4'),
'onir':hx('140406 4c0c10 80181a b42c28 d8503c f0845c ffc49c'),
'onib':hx('040814 101e44 1c3870 2c5ca0 4c88c8 84b8e4 d0ecff'),
'verdk':hx('041008 123018 205028 34783a 58a050 90c870 d8f0a8'),
})
PAL={'nuit':'04060f 080e1e 0e1a30 162a48 223e60 34567c','or':'12060c 2c0c18 54161e 8c2c20 c45c24 e89838 fcd070','aube':'0a0c1e 1c1838 3c2450 6c345c a85060 e0886c fcc890','mauve':'08061a 160e30 28184a 402668 5e3c88 8a60a8','vert':'030c0e 07181a 0c2828 143c38 20544a 387460 60987c','feu':'0a0304 200608 440c0c 741a10 b03a14 e4701c fcb040','gris':'06080c 10141c 1c232e 2c3644 42505e 60707c 8898a0','brun':'080506 140c0a 241610 382418 503624 6e5034','mort':'05060a 0a0e18 12182a 1c243c 2a3450 40506c','rose':'0c0614 200e2a 3e1a42 682c5a 98486e c87488 f0a8a8','mer':'020a14 061828 0a2a40 10405c 1c5c7c 3a88a0 70b8c0'}
def scene(pal,g=(80,50),k=30,etoiles=0,astre=None,nu=(),nr='or',graine=1,f=None,base=.4):
    """ciel trame autour d'une lueur g ; astre = (x,y,rayon,rampe)"""
    s=Toile(N,N);rg=np.random.default_rng(graine);c=PAL[pal];n=len(c.split())-1;d=np.hypot(X-g[0],(Y-g[1])*1.1);ciel(s,c,base+n*np.exp(-(d/(k*2.2))**1.5))
    for _ in range(etoiles): x,y=rg.integers(0,N,2);s.c[y,x]=[(230,236,255),(150,160,200),(255,226,170)][rg.integers(3)]
    if astre:
        x,y,r,ra=astre;q=np.hypot(X-x,Y-y);m=(q>=r)&(q<r+6)&(B>-.05);s.c[m]=(s.c[m]*.55+np.array(R[ra][4])*.45).astype(np.uint8);s.pose(q<r,ra,5.4-np.clip((X-x+Y-y)/r*.8,-.6,1.6)+B*.6,0)
    for a in nu: nuage(s,*a,nr,2.8,1.9)
    if f: f(s)
    return s
def monts(s,h,a,r,t,p=0.,bas=N):
    f=h-a*np.abs(np.sin(X/23.+p))-a*.4*np.abs(np.sin(X/9.+p*3));m=(Y>f)&(Y<bas);s.pose(m,r,t+1.6*((Y-f)<2)-(np.gradient(f,axis=1)>0)*.7+B*.8,0)
def fuji(s,x,h,l,r='bleu',t=1.8):
    d=np.abs(X-x);f=h+np.maximum(0,d-5)**.86*(100-h)/(l**.86);m=Y>f;s.pose(m,r,t+(X<x)*.8+B*.7,0);n=m&(Y<h+13+4*np.sin(X/2.3)+2*np.sin(X*1.3));s.pose(n,'plume',4.6+(X<x)*.9+B*.5,0)
def mer(s,H,gx=None,r='vague',t=2.,rf='or',graine=2):
    rg=np.random.default_rng(graine);s.pose(Y>=H,r,np.clip(t+B*.9-(Y-H)/90.,1,6),0)
    for _ in range(64): a=rg.random();y=int(H+1+a*(N-H));x=int(rg.integers(-4,N));q=gx is not None and abs(x+3-gx)<9+a*12;s.ligne([(x,y),(x+int(3+a*9),y)],R[rf][5] if q else R[r][min(6,int(t)+2)])
def vague(s,x,y,k=1,sx=1,r='vague'):
    """vague d'estampe a griffes"""
    p=lambda a,b:(x+sx*a*k,y+b*k);s.forme([p(-40,34),p(-22,20),p(-10,2),p(4,-14),p(20,-18),p(30,-8),p(27,3),p(18,-3),p(10,2),p(10,14),p(24,26),p(44,34)],r,9*k,amb=1.9,force=3.8)
    for a,b,c in(((-20,22),(-4,8),(8,-10)),((-8,24),(2,14),(6,0))): s.meche(p(*a),p(*b),p(*c),2.8*k,1.2,r,4.6,0)
    for a,b,q in((4,-14,3.6),(12,-18,4),(21,-18,4),(28,-12,4),(31,-5,3.6),(29,2,3),(23,2,2.6),(17,-3,2.6)): disque(s,*p(a,b),q*k,r,4.9)
    for a,b in((33,6),(27,8),(35,-1),(21,7)): u=p(a,b);s.px([int(u[0])]*2,[int(u[1]),int(u[1])+1],R[r][6])
def sol(s,y,r='terre',t=1.8,a=2): f=y+a*np.sin(X/11.)+a*.5*np.sin(X/4.);s.pose(Y>f,r,t+B*.9+1.4*((Y-f)<1.4),0)
def torii(s,x,y,k=1,r='laque',t=2.2):
    for a in(-15,15): s.forme([(x+(a-2.6)*k,y),(x+(a*.92-2)*k,y-34*k),(x+(a*.92+2)*k,y-34*k),(x+(a+2.6)*k,y)],r,3*k,lisse=False,amb=t)
    s.forme([(x-18*k,y-26*k),(x+18*k,y-26*k),(x+18*k,y-22*k),(x-18*k,y-22*k)],r,2*k,lisse=False,amb=t);s.forme([(x-24*k,y-40*k),(x,y-37*k),(x+24*k,y-40*k),(x+22*k,y-33.6*k),(x,y-32*k),(x-22*k,y-33.6*k)],r,3*k,lisse=False,amb=t+.4);s.meche((x-24*k,y-40.6*k),(x,y-37*k),(x+24*k,y-40.6*k),2.4*k,2.4*k,'jais',2.4)
def bambous(s,L,r='foret',t=2.2,y1=N):
    for x,w in L:
        s.forme([(x-w,-4),(x+w,-4),(x+w,y1),(x-w,y1)],r,w*1.4,lisse=False,amb=t)
        for y in range(int(6+x*7%19),int(y1),21): s.ligne([(x-w,y),(x+w,y)],R[r][0]);s.ligne([(x-w,y+1),(x+w-1,y+1)],R[r][5])
def feuilles(s,L,r='foret',t=3):
    for x,y,k,sx in L:
        for a,b in((10,3),(9,8),(5,11),(11,-3)): s.meche((x,y),(x+sx*a*.5*k,y+b*.3*k),(x+sx*a*k,y+b*k),3.2*k,1,r,t)
def arbre(s,x,y,k=1,c='rose',r='cuir',graine=3,nue=False,fl=26):
    """vieil arbre : tronc tordu, branches, masses de fleurs"""
    rg=np.random.default_rng(graine);p=lambda a,b:(x+a*k,y+b*k);s.meche(p(0,2),p(-7,-22),p(3,-44),11*k,6*k,r,2.4);B_=[((2,-40),(-10,-54),(-26,-58)),((3,-42),(12,-58),(26,-62)),((0,-30),(12,-36),(24,-38)),((0,-44),(0,-60),(-6,-72)),((-3,-26),(-14,-34),(-24,-36))]
    for a,b,c_ in B_: s.meche(p(*a),p(*b),p(*c_),5*k,1.4,r,2.2)
    if nue: return
    for a,b,c_ in B_:
        for _ in range(3): q=p(c_[0]+rg.integers(-8,9),c_[1]+rg.integers(-6,5));disque(s,*q,(6+rg.random()*4)*k,c,2.3,ry=(5+rg.random()*2)*k)
        for _ in range(fl//5): q=p(c_[0]+rg.integers(-14,15),c_[1]+rg.integers(-9,8));s.px([int(q[0]),int(q[0])+1],[int(q[1])]*2,R[c][6 if rg.random()<.5 else 5])
def petales(s,n=26,c='rose',graine=4):
    rg=np.random.default_rng(graine)
    for _ in range(n): x,y=rg.integers(0,N,2);s.px([x,x+1,x+1],[y,y,y+1],R[c][int(rg.integers(4,7))])
def flocons(s,n=70,graine=4):
    rg=np.random.default_rng(graine)
    for _ in range(n): x,y=rg.integers(0,N-1,2);s.px([x]+([x+1] if rg.random()<.4 else []),[y]+([y] if rg.random()<.0 else [y])[:0]+([y] if False else []),(236,244,255)) if False else s.px([x],[y],(236,244,255))
def flammes(s,L,r='braise',g=0):
    for x,y,h,w in L: s.meche((x,y),(x-w*.6,y-h*.5),(x+w*.3+g%2,y-h),w,1,r,2.4);s.meche((x+w*.1,y),(x+w*.3,y-h*.35),(x-w*.1,y-h*.66),w*.5,1,r,4.6,0)
def salle(s,lum=1.,lampe=None):
    """piece de nuit : cloisons de papier, poutres, tatami"""
    d=np.hypot(X-(lampe[0] if lampe else 80),Y-(lampe[1] if lampe else 60));s.pose(Y<118,'ocre',np.clip(1.2+lum*3.6*np.exp(-(d/62)**2)+B*.9,1,6),0)
    for x in range(4,N,19): s.c[:118,x]=R['bois'][1]
    for y in range(6,118,17): s.c[y]=R['bois'][1]
    for x in(0,52,108,N-3): s.forme([(x-3,-4),(x+3,-4),(x+3,120),(x-3,120)],'bois',3,lisse=False,amb=2.6)
    s.pose(Y>=118,'mousse',np.clip(1.3+B*.8+lum*1.2*np.exp(-(d/80)**2),1,6),0);s.pose((Y>=116)&(Y<121),'bois',3.4,0)
    if lampe: andon(s,*lampe)
def andon(s,x,y,k=1,r='or'):
    d=np.hypot(X-x,Y-y);q=(d<24*k)&(B>d/(24*k)-.5);s.c[q]=np.clip(s.c[q]*1.2+np.array([46,26,4]),0,255).astype(np.uint8);s.forme([(x-7*k,y-10*k),(x+7*k,y-10*k),(x+8*k,y+10*k),(x-8*k,y+10*k)],r,7*k,lisse=False,amb=3.6,force=2.4)
    for a in(-7.4,0,7.4): s.ligne([(x+a*k,y-10*k),(x+a*1.06*k,y+12*k)],R['bois'][1])
    for b in(-10,0,10): s.ligne([(x-7.6*k,y+b*k),(x+7.6*k,y+b*k)],R['bois'][1])
def maison(s,x,y,k=1,t=2.,lum=1):
    s.forme([(x-20*k,y),(x-20*k,y-18*k),(x+20*k,y-18*k),(x+20*k,y)],'bois',8*k,lisse=False,amb=t+.6)
    if lum:
        for a in(-11,0,11): s.forme([(x+(a-4)*k,y-2*k),(x+(a-4)*k,y-13*k),(x+(a+4)*k,y-13*k),(x+(a+4)*k,y-2*k)],'or',4*k,lisse=False,amb=2.8,force=2.4)
    s.forme([(x-29*k,y-15*k),(x-15*k,y-34*k),(x+15*k,y-34*k),(x+29*k,y-15*k)],'cuir',9*k,lisse=False,amb=t,force=3.4)
    for a in range(-24,25,5): s.ligne([(x+a*.55*k,y-33*k),(x+a*k,y-16*k)],R['cuir'][1])
    s.meche((x-17*k,y-34*k),(x,y-37*k),(x+17*k,y-34*k),4*k,4*k,'bois',3.6)
# ================================================================ corps
def buste(s,cx,r,w=30,cols_=('nacre',),ceint='laque',peau='porc',mo=None,cy=0,decoll=0):
    m=s.forme([(cx-15,59+cy),(cx+15,59+cy),(cx+w-2,66+cy),(cx+w+2,92+cy),(cx+w-1,120+cy),(cx+w+7,176),(cx-w-7,176),(cx-w+1,120+cy),(cx-w-2,92+cy),(cx-w+2,66+cy)],r,14,amb=2.,force=4.1)
    plis(s,[((cx-w*.55,82+cy),(cx-w*.45,100+cy),(cx-w*.5,116+cy),1.7),((cx+w*.5,84+cy),(cx+w*.42,100+cy),(cx+w*.5,116+cy),1.4),((cx-w*.6,130+cy),(cx-w*.72,146+cy),(cx-w*.7,165),1.6),((cx+w*.5,130+cy),(cx+w*.7,146+cy),(cx+w*.66,165),1.3),((cx-3,132+cy),(cx-6,148+cy),(cx-5,168),1.7)],r)
    if mo: seme(s,m,mo)
    cou(s,cx,cy,peau);cols(s,cx,cy,list(cols_)+[r],2.6,6.2,7,.98)
    if ceint:
        s.forme([(cx-w+2,115+cy),(cx+w-2,115+cy),(cx+w-1,126+cy),(cx-w+1,126+cy)],ceint,4.4,lisse=False,amb=2.3);s.meche((cx-w+5,118+cy),(cx,120+cy),(cx+w-5,118+cy),1.5,1,ceint,4.3,0)
        # galon du bord de la robe, cordon noue, pans de ceinture
        g=cols_[1] if len(cols_)>1 else cols_[0];s.meche((cx+7,126+cy),(cx+1,146+cy),(cx-9,178),4.4,5,g,2.7);s.meche((cx+7,128+cy),(cx+1,148+cy),(cx-9,178),1.4,1.4,'or',4.4,0)
        c='or' if ceint!='or' else 'laque';s.forme([(cx-w+2,119.4+cy),(cx+w-2,119.4+cy),(cx+w-2,121.6+cy),(cx-w+2,121.6+cy)],c,2,lisse=False,amb=2.9,cont=3)
        for a,b_,t in((-6,-9,3.1),(5,8,2.5)): s.meche((cx+a*.3,120+cy),(cx+a,134+cy),(cx+b_,150+cy),3.4,2.6,c,t);disque(s,cx+b_,150+cy,2.4,c,t)
        s.forme([(cx-4,117+cy),(cx+4,117+cy),(cx+4,124+cy),(cx-4,124+cy)],c,3,amb=3)
    return m
MOT={'fleur':".o.\nopo\n.o.",'croix':"o.o\n.p.\no.o",'losange':"..o..\n.o.o.\no.p.o\n.o.o.\n..o..",'vague':".ooo.\no...o\n..p..",'etoile':"..o..\n.opo.\nopppo\n.opo.\n..o..",'pin':"..o..\n.ooo.\nooooo\n..p..",'flamme':"..o..\n.oo..\n.opo.\nopppo\n.ppp."}
def seme(s,m,mo,pas=13):
    """motif brode ; mo = (forme, clair, coeur)"""
    A=MOT[mo[0]].split('\n');q=nd.binary_erosion(m,iterations=3)
    for j,y in enumerate(range(66,N,pas)):
        for x in range(-4+(j%2)*pas//2,N,pas):
            for b,l in enumerate(A):
                for a,ch in enumerate(l):
                    if ch!='.' and 0<=x+a<N and y+b<N and q[y+b,x+a]: s.c[y+b,x+a]=mo[1] if ch=='o' else mo[2]
def bras(s,cx,sx,E,H,r,large=20,dou='laque',peau='porc',objet=None,mo=None,poing=1,ep=9.,cy=0,ent=0,nu=0):
    """bras : epaule -> coude E -> main H (decalages depuis cx). large = tombe de la manche ; nu : manche courte ; objet(s,x,y) passe sous les doigts"""
    S=(cx+sx*22,70+cy);E=(cx+sx*E[0],E[1]);H=(cx+sx*H[0],H[1]);d=np.array(H)-E;L=math.hypot(*d)+1e-6;u=d/L;W=tuple(np.array(E)+u*(L*.72 if not nu else L*.1));t=2.45-.45*(sx>0)
    if nu or poing: s.forme(capsule(E if nu else W,H,ep*.52,ep*.42),peau,5,amb=t,force=3.6)
    m=s.masque(capsule(S,E,ep,ep*.95),False)|s.masque(capsule(E,W,ep*.95,ep*.85),False)
    if large and not nu: m|=s.masque([(E[0],E[1]-3),(W[0],W[1]-ep*.5),(W[0]+u[0]*2,W[1]+large*.7),(W[0]*.75+E[0]*.25,W[1]*.6+E[1]*.4+large),(E[0]*.8+W[0]*.2,E[1]+large*.55)])
    if large>=22 and not nu and W[1]<E[1]-5: m|=s.masque([(W[0]-sx*3,W[1]),(W[0]+u[0]*2+sx*2,W[1]+2),(W[0]+sx*4,E[1]+large*.5),(E[0]+sx*1,E[1]+large*.9),(E[0]-sx*8,E[1]+large*.45),(E[0]-sx*8,E[1])])
    m=nd.binary_closing(m,iterations=2);s.pose(m,r,s.vol(m,ep*1.15,amb=t-.35,force=4.2),1)
    if mo: seme(s,m,mo)
    k=np.array((-u[1],u[0]))*ep*.8;a,b=np.array(W)-k,np.array(W)+k
    if large and not nu: b=np.array((W[0]+u[0]*2,W[1]+large*.72)) if abs(u[1])<.75 or True else b;a=np.array(W)-k if a[1]<b[1] else np.array(W)+k
    a=np.array(W)-k if (np.array(W)-k)[1]<(np.array(W)+k)[1] else np.array(W)+k
    s.meche(tuple(a),tuple((a+b)/2+u*1.6),tuple(b),3.4,3,dou,2.9-.4*(sx>0));plis(s,[((S[0],S[1]+4),((S[0]+E[0])/2-sx*3,(S[1]+E[1])/2+3),(E[0]-sx*2,E[1]-2),t-.6),((E[0]-sx,E[1]+3),((E[0]+W[0])/2,(E[1]+W[1])/2+5),(W[0]-u[0]*4,W[1]+large*.4),t-.7)],r)
    if objet: objet(s,*H)
    if poing==1:
        x,y=H;s.forme(capsule((x-sx*.4,y+1),(x,y-1),4.4,4.2),peau,5,amb=t)
        for i in range(4): s.forme(capsule((x-4.4,y-5+i*3.1),(x+3.6,y-5.2+i*3.1),1.8,1.6),peau,2.4,amb=t+.4)
    elif poing==2: paume(s,H[0],H[1],sx,peau)
    elif poing==3: # doigt pointe / main tendue
        x,y=H;s.forme(capsule((x,y),(x+u[0]*4,y+u[1]*4),4.2,3.6),peau,5,amb=t+.2)
        for i in range(4): a=(i-1.5)*.32;v=(u[0]*math.cos(a)-u[1]*math.sin(a),u[0]*math.sin(a)+u[1]*math.cos(a));s.forme(capsule((x+v[0]*4,y+v[1]*4),(x+v[0]*11,y+v[1]*11),1.7,1.2),peau,2.2,amb=t+.5)
    return H
def manches_jointes(s,cx,r,dou='laque',y=112,mo=None,cy=0,large=24):
    for sx in(1,-1): bras(s,cx,sx,(33,98),(2,y),r,large,dou,poing=0,mo=mo,cy=cy)
def sode(s,cx,r='laque',lac='or',cy=0,k=1):
    """grandes epaulieres d'armure en lames lacees"""
    for sx in(-1,1):
        for i in range(5): y=62+cy+i*7*k;x0=19+i*1.6;x1=37+i*2.6;s.forme([(cx+sx*x0,y),(cx+sx*x1,y+2.4),(cx+sx*(x1+.8),y+9*k),(cx+sx*x0,y+7*k)],r,3.6,lisse=False,amb=2.7-.6*(sx>0)-.12*i);[s.ligne([(cx+sx*x,y+2.4+(x-x0)*.1),(cx+sx*x,y+6+(x-x0)*.1)],R[lac][5 if sx<0 else 4]) for x in np.arange(x0+2.4,x1-1,3.2)]
def plastron(s,cx,r='laque',lac='or',w=26,cy=0,cuir='noirb'):
    """cuirasse : plaque de cuir peint puis lames lacees, jupe d'armure"""
    s.forme([(cx-14,66+cy),(cx+14,66+cy),(cx+w-3,72+cy),(cx+w-2,90+cy),(cx-w+2,90+cy),(cx-w+3,72+cy)],cuir,9,amb=2.4,lisse=False)
    for sx in(-1,1): s.meche((cx+sx*13,60+cy),(cx+sx*15,68+cy),(cx+sx*13,76+cy),5,4,lac,2.7-.4*(sx>0));disque(s,cx+sx*13,77+cy,2,'or',3)
    for i in range(4): y=90+cy+i*7;s.forme([(cx-w+2,y),(cx+w-2,y),(cx+w-2,y+7),(cx-w+2,y+7)],r,3.6,lisse=False,amb=2.5-.12*i);[s.ligne([(x,y+2),(x,y+5)],R[lac][5 if x<cx+4 else 4]) for x in range(int(cx-w+5),int(cx+w-3),4)]
    for j,(a,b) in enumerate(((-w-4,-w*.36),(-w*.34,w*.34),(w*.36,w+4))):
        for i in range(5): y=126+cy+i*7;e=i*1.6;s.forme([(cx+a-e*(j==0),y),(cx+b+e*(j==2),y),(cx+b+e*(j==2)+.6,y+7),(cx+a-e*(j==0)-.6,y+7)],r,3.6,lisse=False,amb=2.5-.35*j);[s.ligne([(x,y+2),(x,y+5)],R[lac][4]) for x in range(int(cx+a+3),int(cx+b-1),4)]
# ================================================================ visage
OE={'dame':["..kkkkk.","kkkkkkkk",".kwIiwk.","..wIiw..","...qq..."],'fin':["........",".kkkkkk.","kkwIIwkk","..qqqq.."],'dur':["kkk.....",".kkkkkk.","..wIIwkk","...qqqq."],'grand':["..kkkk..",".kkkkkk.","kkwIIhkk","..wIIi..","..wIIi..","...qq..."],'doux':[".kkkk...","kkkkkkk.","k.wIiwk.","..wIiw..","...qqq.."],'lueur':["........",".kkkkkk.","kkIhhIkk","..qqqq.."],'mort':[".qqqqqq.","qkkkkkkq","qwwwIwwq",".qwwwwq.","..qqqq.."],'rire':["..kkkk..",".kk..kk.","kk....kk"],'clos':["........","k......k","kk....kk",".kkkkkk.","..q..q.."],'rond':["..kkkk..",".kwwwwk.","kwwIIwwk","kwwIIwwk",".kwwwwk.","..kkkk.."]}
SO={'points':["..BBBB..","..BBBB..","........","........"],'arc':["..BBBBB.",".BB...BB","........"],'droit':[".BBBBBBB","BBBBBBB.","........"],'epais':[".BBBB...","BBBBBBB.","...BBBBB","......BB"],'triste':[".....BBB","..BBBBB.","BBBB....","........"],'non':[]}
BO={'petite':[".l..l.",".llll.","..mm.."],'neutre':["qqqqqqqq",".nmmmmn."],'sourire':["q......q","qkkkkkkq",".mmmmmm."],'rire':["kkkkkkkkkk","kwwwwwwwwk",".kwwwwwwk.","..kllllk..","...kkkk..."],'triste':["..qqqq..",".qmmmmq.","q......q"],'cri':["..kkkkkk..",".kwwwwwwk.",".kllllllk.",".kllllllk.",".klrrrrlk.","..kkkkkk.."],'crocs':["kkkkkkkkkkkk","kwkwwwwwwkwk","kwkllllllkwk",".kkllllllkk.","...kkkkkk..."],'non':[]}
NE={'fin':[".d.",".d.",".d.","ddn"],'fort':["h.d.","h.dn","hhdD","nhdDn"],'non':[]}
def visage(s,cx=80,cy=0,p='porc',oe='dame',so='points',bo='petite',ne='fin',iris=((44,28,22),(150,96,52)),cl=0,w=12.6,men=0,poil=None,rides=0,joues=0,maq=None,dy=0,blanc=(255,253,248),ext={}):
    P=R[p];m=ovale(s,cx,cy,p,w,men);V=R[poil] if poil else R['jais'];X_={'B':V[3] if poil else V[2],'w':blanc,**ext}
    if joues:
        for sx in(-1,1): q=(np.hypot((X+.5-cx-sx*8.4)/3.6,(Y+.5-44-cy)/1.9)<1)&(B>-.2);s.c[q]=(s.c[q]*.6+np.array([232,120,110])*.4).astype(np.uint8)
    O=OE['clos'] if cl and oe not in('rire','clos') else OE[oe];
    def pose(A,x,y,mi):
        if A: yeux(s,x,y,'\n'.join(l[::-1] if mi else l for l in A),iris,p,X_)
    for mi,x in((0,cx-6),(1,cx+6)):
        pose(SO[so],x,28.4+cy+dy,mi);pose(O,x,33.4+cy+dy,mi)
        if maq: s.ligne([(x+(4 if mi else -4),36+cy+dy),(x+(6 if mi else -6),34+cy+dy)],R[maq][4])
    pose(NE[ne],cx+.5,37.6+cy+dy,0);pose(BO[bo],cx,45+cy+dy-(len(BO[bo])>4)*1,0)
    if rides:
        for sx in(-1,1):
            s.ligne([(cx+sx*4.6,41+cy),(cx+sx*6.4,45+cy)],P[2]);s.ligne([(cx+sx*9,40+cy),(cx+sx*10.6,42+cy)],P[3])
            if rides>1: s.ligne([(cx+sx*3,40.4+cy),(cx+sx*8,41+cy)],P[3])
        for y in(25.6,27.6): s.ligne([(cx-5,y+cy),(cx+5,y+cy)],P[3])
    return m
def crane(s,cx=80,cy=0,p='porc',w=12.6,h=9,ombre=0):
    """tete rasee, a poser apres visage"""
    m=s.masque([(cx-w,33+cy),(cx-w*.98,24+cy),(cx-w*.62,24-h*.8+cy),(cx,24-h+cy),(cx+w*.62,24-h*.8+cy),(cx+w*.98,24+cy),(cx+w,33+cy)])&(Y<28+cy);v=s.c.copy();b=Y>=27+cy;s.pose(m,p,np.where((X-cx)>w*.5,4,5)-(ombre and (Y<25+cy))*1.,1);s.c[b]=v[b]
    q=np.hypot((X-cx+w*.35)/(w*.36),(Y-(26-h*.6+cy))/2.6)<1;s.pose(q&m,p,6-ombre,0)
def front(s,P,cx,y0,p='chairm',w=10):
    """grand front nu : meme ton que le visage, on garde le visage sous y0"""
    m=s.masque(P);v=s.c.copy();b=Y>=y0;s.pose(m,p,np.where(X-cx>w*.62,4,5),1);k=b&(np.abs(X-cx)<w+1.4);s.c[k]=v[k]
def barbe(s,cx,L=60,r='neige',cy=0,w=9,mou=1):
    """barbe en meches, L = bas"""
    if L:
        for x,dx,t in((-w,-.2,2.6),(w,.2,1.8),(-w*.62,-.1,3),(w*.62,.12,2.2),(-w*.26,0,3.2),(w*.28,0,2.5),(0,0,2.9)): s.meche((cx+x,46+cy+(abs(x)<5)*4),(cx+x*1.05,(48+L)/2+cy),(cx+x*.35+dx*10,L+cy-abs(x)*.9),w*.62,1,r,t)
    if mou:
        for sx in(-1,1): s.meche((cx+sx*.8,43.4+cy),(cx+sx*5,43+cy),(cx+sx*9.4,48+cy+(L>60)*5),3.2,1,r,3.3-.5*(sx>0))
# ================================================================ cheveux
def dos_longs(s,cx,L=150,r='jais',w=20,cy=0,fou=0):
    for sx in(-1,1):
        for i,(a,b,c) in enumerate(((8,w,w+3),(6,w-4,w-3),(9,w+4,w+8))): s.meche((cx+sx*a,24+cy),(cx+sx*(b+5+fou*(i-1)*5),64+cy),(cx+sx*(c+fou*(i*7-5)),L+cy-i*9),15,3 if not fou else 1.2,r,2.4-.3*i-.4*(sx>0))
def front_longs(s,cx,r='jais',cy=0,L=62,raie=1,frange=0,fou=0):
    """calotte, raie au milieu, meches le long des joues"""
    s.forme([(cx-13.6,38+cy),(cx-15.6,28+cy),(cx-11.6,17+cy),(cx,12.4+cy),(cx+11.6,17+cy),(cx+15.6,28+cy),(cx+13.6,38+cy),(cx+12,31+cy),(cx+7.6,25.6+cy),(cx,21.6+cy),(cx-7.6,25.6+cy),(cx-12,31+cy)],r,9,amb=1.9,force=3.8)
    for sx in(-1,1):
        for k in range(3): s.meche((cx+sx*.6,14+k*2.6+cy),(cx+sx*(12-k*1.6),15+k*2+cy),(cx+sx*(14.4-k*1.2),31-k+cy),3.6,2,r,3.1-.3*k-.5*(sx>0),0)
        s.meche((cx+sx*11.6,26+cy),(cx+sx*(15.4+fou*2),44+cy),(cx+sx*(13.6+fou*4),L+cy),6,1.6,r,2.7-.5*(sx>0))
    if frange:
        for x in range(-10,11,4): s.meche((cx+x*.6,17+cy),(cx+x*1.1,24+cy),(cx+x*1.12,29.4+cy),5,2,r,2.9-.05*(x+8))
    elif raie: s.ligne([(cx,14+cy),(cx,22+cy)],R[r][0])
def chignon(s,cx,r='jais',cy=0,rase=0,noeud='laque'):
    """guerrier : cheveux tires, noeud au sommet ; rase = front rase (chonmage)"""
    s.meche((cx-1,16+cy),(cx+1,7+cy),(cx+8,6+cy),7,4,r,2.8);s.forme([(cx-3.6,12+cy),(cx+3.6,12+cy),(cx+3.2,15.4+cy),(cx-3.2,15.4+cy)],noeud,2,lisse=False,amb=2.8)
    s.forme([(cx-13,39+cy),(cx-15,28+cy),(cx-11,18+cy),(cx,14+cy),(cx+11,18+cy),(cx+15,28+cy),(cx+13,39+cy),(cx+11.6,31+cy),(cx+8.6,26+cy),(cx,23+cy),(cx-8.6,26+cy),(cx-11.6,31+cy)],r,9,amb=1.8,force=3.8)
    for sx in(-1,1):
        for k in range(3): s.meche((cx+sx*(13.4-k*2.4),33-k*4+cy),(cx+sx*(12-k*3),22-k*2+cy),(cx+sx*1.4,14.6+k+cy),2.6,1.4,r,3.3-.3*k-.5*(sx>0),0)
def eboshi(s,cx,cy=0,h=26,r='noirb',cord=1,sx=1):
    """haute coiffe noire de cour"""
    s.forme([(cx-13,23+cy),(cx-13.6,14+cy),(cx-10+sx*1,(23-h*.62)+cy),(cx-3+sx*4,23-h+cy),(cx+6+sx*3,23-h*.96+cy),(cx+11.4,(23-h*.5)+cy),(cx+13.4,14+cy),(cx+13,23+cy),(cx,19.6+cy)],r,9,amb=2.3,force=4)
    s.meche((cx-7,18+cy),(cx-6,8+cy),(cx,23-h*.86+cy),2,1,r,4.4,0);s.meche((cx-13.4,22.6+cy),(cx,18+cy),(cx+13.4,22.6+cy),3.2,3.2,r,3.4)
    if cord:
        for sg in(-1,1): s.ligne([(cx+sg*12.6,25+cy),(cx+sg*12.4,42+cy),(cx+sg*6,53+cy),(cx,56+cy)],R['laque'][4 if sg<0 else 3])
        disque(s,cx,57+cy,1.8,'laque',3)
def kabuto(s,cx,cy=0,r='laque',corne='or',st='lune',lac='or'):
    """casque de guerrier : bombe a cotes, couvre-nuque en lames, ornement"""
    for sx in(-1,1):
        for i in range(3): s.forme([(cx+sx*12,24+i*7+cy),(cx+sx*(21+i*2.6),28+i*7.4+cy),(cx+sx*(22.4+i*2.6),35+i*7.4+cy),(cx+sx*13,31+i*7+cy)],r,3.4,lisse=False,amb=2.6-.5*(sx>0));[s.ligne([(cx+sx*x,28+i*7+x*.12+cy),(cx+sx*x,31+i*7+x*.12+cy)],R[lac][4]) for x in(14.6,17.4,20.2)]
    s.forme([(cx-15,25+cy),(cx-14,13+cy),(cx-8,5+cy),(cx,3+cy),(cx+8,5+cy),(cx+14,13+cy),(cx+15,25+cy)],'noirb',10,amb=2.2,force=4.2)
    for a in(-9,-4.6,0,4.6,9): s.meche((cx+a*.4,4.4+cy),(cx+a*1.15,11+cy),(cx+a*1.3,23+cy),1.6,1,'noirb',4.6-.12*(a+9),0)
    s.forme([(cx-17,24+cy),(cx,19.4+cy),(cx+17,24+cy),(cx+16,29+cy),(cx,24+cy),(cx-16,29+cy)],r,3,lisse=False,amb=2.8);disque(s,cx,2.6+cy,2,'or',3)
    if st=='lune':
        for sx in(-1,1): s.meche((cx,20+cy),(cx+sx*17,14+cy),(cx+sx*18,-5+cy),6,1.2,corne,3.4-.6*(sx>0))
    elif st=='cornes':
        for sx in(-1,1): s.meche((cx+sx*4,19+cy),(cx+sx*9,6+cy),(cx+sx*17,-3+cy),4.6,2.6,corne,3.4-.6*(sx>0));
    elif st=='soleil': disque(s,cx,8+cy,7,corne,2.8);disque(s,cx,8+cy,4,'laque',2.8)
    disque(s,cx,20.6+cy,3,'or',3)
def mizura(s,cx,cy=0,p='porc',b='laque',r='jais'):
    """homme tres ancien : raie au milieu, deux boucles sur les oreilles, bandeau"""
    s.forme([(cx-13.8,34+cy),(cx-15,25+cy),(cx-10.6,16+cy),(cx,12.4+cy),(cx+10.6,16+cy),(cx+15,25+cy),(cx+13.8,34+cy),(cx+11.8,28+cy),(cx+6,25.4+cy),(cx,23+cy),(cx-6,25.4+cy),(cx-11.8,28+cy)],r,9,amb=1.8,force=3.8)
    for sx in(-1,1):
        for k in range(4): s.meche((cx+sx*.6,14+k*2.4+cy),(cx+sx*(11.5-k*1.4),16+k*1.8+cy),(cx+sx*(13.6-k*1.4),28-k*2+cy),3.4,2,r,3.0-.25*k-.5*(sx>0),0)
        boucle2(s,cx,sx,46+cy,p)
    s.ligne([(cx,14+cy),(cx,23+cy)],R[r][0])
    if b: s.forme([(cx-14,21.6+cy),(cx-7,18.6+cy),(cx,17.8+cy),(cx+7,18.6+cy),(cx+14,21.6+cy),(cx+14,25.4+cy),(cx+7,22.4+cy),(cx,21.6+cy),(cx-7,22.4+cy),(cx-14,25.4+cy)],b,2.4,lisse=False,amb=2.5)
def paille(s,cx,cy=0,w=26,r='ocre',h=17):
    """chapeau de paille conique"""
    s.forme([(cx-w,25+cy),(cx-w*.45,25-h*.7+cy),(cx,25-h+cy),(cx+w*.45,25-h*.7+cy),(cx+w,25+cy),(cx+w*.5,28.6+cy),(cx,29.6+cy),(cx-w*.5,28.6+cy)],r,11,lisse=False,amb=2.,force=3.8)
    for a in np.linspace(-1,1,11): s.ligne([(cx+a*3,26-h+cy),(cx+a*w*.94,26+cy)],R[r][2 if a>0 else 3])
    for f in(.45,.75): s.meche((cx-w*f,25-h*(1-f)+cy+1),(cx,28-h*(1-f)+cy),(cx+w*f,25-h*(1-f)+cy+1),1.2,1.2,r,1.4,0)
def edo(s,cx,cy=0,r='jais',peigne='or',fl=None):
    """coiffure d'Edo relevee : ailes, chignon, peigne, epingles"""
    for sx in(-1,1): s.forme([(cx+sx*8,22+cy),(cx+sx*17,22+cy),(cx+sx*21,32+cy),(cx+sx*17,41+cy),(cx+sx*12,38+cy)],r,6,amb=2.2-.4*(sx>0));s.meche((cx+sx*12,25+cy),(cx+sx*19,30+cy),(cx+sx*16,38+cy),1.8,1,r,4-.6*(sx>0),0)
    s.forme([(cx-10,14+cy),(cx-11,5+cy),(cx,0+cy),(cx+11,5+cy),(cx+10,14+cy)],r,7,amb=2.1);s.meche((cx-6,5+cy),(cx,2+cy),(cx+5,5+cy),2,1,r,4.2,0)
    s.forme([(cx-13,30+cy),(cx-13,20+cy),(cx-7,13+cy),(cx,11.6+cy),(cx+7,13+cy),(cx+13,20+cy),(cx+13,30+cy),(cx+8,24+cy),(cx,21.6+cy),(cx-8,24+cy)],r,8,amb=2.,force=3.8)
    for a,b in((-26,10),(26,10)): s.meche((cx+a*.3,13+cy),(cx+a*.7,11+cy),(cx+a,b-2+cy),2,1.6,peigne,3.2)
    s.forme([(cx-7,16+cy),(cx-5,11+cy),(cx+5,11+cy),(cx+7,16+cy)],peigne,3,amb=3)
    if fl: [cerisier(s,cx+a,b+cy,1,fl) for a,b in((-13,14),(-17,19))]
def bob(s,cx,cy=0,r='jais',L=46):
    """enfant : coupe droite, frange"""
    for sx in(-1,1): s.forme([(cx+sx*8,18+cy),(cx+sx*16,24+cy),(cx+sx*18,L-4+cy),(cx+sx*15,L+cy),(cx+sx*10.6,L-1+cy),(cx+sx*11,30+cy)],r,5,amb=2.4-.5*(sx>0))
    s.forme([(cx-15.4,30+cy),(cx-13,18+cy),(cx,12+cy),(cx+13,18+cy),(cx+15.4,30+cy),(cx+8,29+cy),(cx,29.6+cy),(cx-8,29+cy)],r,8,amb=2.1,force=3.8)
    for x in range(-9,11,4): s.meche((cx+x*.5,16+cy),(cx+x,23+cy),(cx+x*1.1,29+cy),1.6,1,r,3.8-.08*(x+9),0)
def couronne(s,cx,cy=0,r='or',g='jade',h=10):
    s.meche((cx-14,24+cy),(cx,18.4+cy),(cx+14,24+cy),4,4,r,2.8)
    for x in(-9,0,9): b=20+abs(x)*.22+cy;s.forme([(cx+x-3.6,b),(cx+x-4,b-h*.6),(cx+x,b-h-(x==0)*4),(cx+x+4,b-h*.6),(cx+x+3.6,b)],r,3,amb=2.8-.05*x);disque(s,cx+x,b-h*.42,1.7,g,3.2)
def fantome(s,cx,cy=0):
    """triangle blanc des morts"""
    s.forme([(cx-6,26+cy),(cx,16+cy),(cx+6,26+cy)],'plume',4,lisse=False,amb=3);s.ligne([(cx-13,25+cy),(cx-6,26+cy)],R['plume'][4]);s.ligne([(cx+13,25+cy),(cx+6,26+cy)],R['plume'][3])
# ================================================================ objets : objet(s,x,y), (x,y) = main
def epee(a=-90,L=62,garde='or',lame='argent',poi='laque',fourreau=0):
    def f(s,x,y):
        t=math.radians(a);u=np.array((math.cos(t),math.sin(t)));n=np.array((-u[1],u[0]));p=np.array((x,y),float);q=lambda d,e=0:tuple(p+u*d+n*e)
        s.forme(capsule(q(-12),q(8),2.4,2.4),poi,3,amb=2.6);[s.ligne([q(d,-2),q(d+2.4,2)],R['nacre'][4]) for d in range(-10,8,4)]
        c=1.2*L/60;s.forme([q(10,-2.6),q(10+L*.5,-2.6-c*2),q(10+L*.86,-2-c),q(12+L,1.6-c),q(10+L*.84,2.4-c),q(10+L*.5,2.4-c*2),q(10,2.6)],lame if not fourreau else 'noirb',3,amb=2.9,force=3.6);s.ligne([q(12,.6),q(10+L*.5,.6-c*2),q(6+L*.9,.8-c)],R[lame if not fourreau else 'noirb'][6 if not fourreau else 4]);s.forme([q(8,-5),q(11,-5),q(11,5),q(8,5)],garde,2.4,lisse=False,amb=3)
    return f
def lance(a=-90,L=96,bas=70,ty='pointe',r='bois',g='argent'):
    def f(s,x,y):
        t=math.radians(a);u=np.array((math.cos(t),math.sin(t)));n=np.array((-u[1],u[0]));p=np.array((x,y),float);q=lambda d,e=0:tuple(p+u*d+n*e);s.forme(capsule(q(-bas),q(L-18),1.9,1.7),r,2.4,amb=3)
        if ty=='pointe': s.forme([q(L-20,-3),q(L-12,-4),q(L,0),q(L-12,4),q(L-20,3)],g,3,lisse=False,amb=3);s.forme([q(L-24,-3),q(L-20,-3),q(L-20,3),q(L-24,3)],'or',2,lisse=False,amb=3)
        elif ty=='naginata': s.forme([q(L-22,-2.6),q(L-8,-3),q(L+6,-9),q(L+4,-1),q(L-8,4),q(L-22,3)],g,3,amb=3);s.forme([q(L-26,-3),q(L-22,-3),q(L-22,3),q(L-26,3)],'laque',2,lisse=False,amb=3)
        elif ty=='baton': disque(s,*q(L-16),2.6,r,3)
        elif ty=='anneaux': [disque(s,*q(L-12,e),6 if e==0 else 2.6,'or',2.8) for e in(0,)];s.pose(np.hypot(X-q(L-12)[0],Y-q(L-12)[1])<3.4,'noirb',2,0);[disque(s,*q(L-14,e),2.6,'or',3) for e in(-7,7)]
    return f
def arc_(sx=1,h=58,r='laque'):
    """grand arc japonais, asymetrique"""
    def f(s,x,y):
        P=[(x-sx*4,y-h),(x+sx*3,y-h*.72),(x+sx*4,y-h*.3),(x,y),(x+sx*3,y+h*.3),(x-sx*4,y+h*.6)];s.ligne([P[0],P[-1]],R['nacre'][5]);s.meche(P[0],(x+sx*9,y-h*.42),(x,y),3.4,4,r,2.9);s.meche((x,y),(x+sx*7,y+h*.24),P[-1],4,3,r,2.7)
        for b in(-.8,-.55,-.3,.2,.4): s.px([int(x+sx*2.6),int(x+sx*2.6)+1],[int(y+h*b)]*2,R['or'][5])
    return f
def fleche(s,a,b,r='bois'):
    s.meche(a,((a[0]+b[0])/2,(a[1]+b[1])/2),b,1.8,1.6,r,4);u=np.array(b,float)-a;u/=np.hypot(*u);n=np.array((-u[1],u[0]));s.forme([tuple(np.array(b)+u*6),tuple(np.array(b)+n*2.4),tuple(np.array(b)-n*2.4)],'argent',2,lisse=False,amb=3);[s.meche(tuple(np.array(a)+u*(k+4)),tuple(np.array(a)+u*k+n*e*2),tuple(np.array(a)+u*(k-3)+n*e*3.4),2.6,1,'plume',3) for k in(1,4) for e in(-1,1)]
def eventail(r='laque',c='or',a=-90,L=26,sol=0):
    def f(s,x,y):
        for i in range(9): t=math.radians(a-62+i*15.5);s.forme([(x+math.cos(t-.14)*6,y+math.sin(t-.14)*6),(x+math.cos(t-.14)*L,y+math.sin(t-.14)*L),(x+math.cos(t+.14)*L,y+math.sin(t+.14)*L),(x+math.cos(t+.14)*6,y+math.sin(t+.14)*6)],r,3,lisse=False,amb=2.9-.16*i+.4*(i%2),cont=3);s.ligne([(x,y),(x+math.cos(t)*L*.4,y+math.sin(t)*L*.4)],R['bois'][5])
        t=math.radians(a);disque(s,x+math.cos(t)*L*.68,y+math.sin(t)*L*.68,L*(.26 if sol else .16),c,3,0)
    return f
def plumes(s,x,y,r='plume'):
    """eventail de plumes du tengu"""
    for i,a in enumerate((-160,-138,-116,-90,-64,-42,-20)): t=math.radians(a);q=(x+math.cos(t)*27,y-6+math.sin(t)*27);s.meche((x,y-6),(x+math.cos(t)*15-3,y-6+math.sin(t)*15),q,10,2,r,3.1-.14*i);s.ligne([(x,y-6),q],R[r][1]);disque(s,*q,2.2,'laque',2.8)
    disque(s,x,y-7,4,'laque',2.8)
def biwa(s,x,y,sx=1):
    """luth : caisse en goutte, manche coude ; (x,y) = main sur le manche"""
    c=(x-sx*34,y+32);s.meche((x-sx*16,y+15),(x-sx*4,y+4),(x+sx*8,y-8),7,5.4,'cuir',2.8);s.meche((x+sx*8,y-8),(x+sx*12,y-14),(x+sx*5,y-20),6,4,'bois',3.4)
    t=math.atan2(-17,sx*18);u=np.array((math.cos(t),math.sin(t)));n=np.array((-u[1],u[0]));q=lambda d,e:tuple(np.array(c)+u*d+n*e);s.forme([q(24,-4),q(10,-13),q(-6,-18),q(-19,-11),q(-22,0),q(-19,11),q(-6,18),q(10,13),q(24,4)],'cuir',10,amb=2.4,force=3.8);s.forme([q(4,-14),q(-2,-15),q(-2,15),q(4,14)],'noirb',4,lisse=False,amb=2.6)
    for e in(-3,-1,1,3): s.ligne([q(-14,e),q(48,e*.5)],R['or'][5])
    s.forme([q(-16,-6),q(-13,-6),q(-13,6),q(-16,6)],'bois',2,lisse=False,amb=3)
    for e in(-8,8): s.meche(q(8,e-1),q(10,e+2),q(6,e+3),1.6,1,'jais',1,0)
def rouleau(L=20,r='nacre'):
    def f(s,x,y):
        s.forme([(x-L*.5,y-6),(x+L*.5,y-9),(x+L*.5,y+9),(x-L*.5,y+11)],r,5,lisse=False,amb=3,force=2.6);[s.ligne([(x-L*.5+3+i*4,y-3-i*.4),(x-L*.5+3+i*4,y+6-(i%3)*2)],R['jais'][1]) for i in range(int(L/4)-1)];[s.forme(capsule((x+e*L*.5,y-10),(x+e*L*.5,y+12),2,2),'bois',2,amb=3.2) for e in(-1,1)]
    return f
def hache(s,x,y,sx=1,k=1):
    s.forme(capsule((x-sx*3,y+34*k),(x+sx*4,y-34*k),2.4,2.2),'bois',3,amb=3.2);s.forme([(x+sx*1,y-37*k),(x+sx*9,y-40*k),(x+sx*22*k,y-46*k),(x+sx*26*k,y-31*k),(x+sx*21*k,y-18*k),(x+sx*8,y-26*k),(x+sx*1,y-27*k)],'fer',6,amb=2.6,force=4);s.meche((x+sx*22*k,y-45*k),(x+sx*27*k,y-31*k),(x+sx*21*k,y-19*k),2.4,1.6,'argent',5,0)
def massue(s,x,y,k=1,a=-70):
    """kanabo : masse de fer a pointes"""
    t=math.radians(a);u=np.array((math.cos(t),math.sin(t)));n=np.array((-u[1],u[0]));q=lambda d,e=0:(x+(u[0]*d+n[0]*e)*k,y+(u[1]*d+n[1]*e)*k);s.forme([q(-14,-3),q(8,-3.4),q(22,-7),q(58,-10),q(62,0),q(58,10),q(22,7),q(8,3.4),q(-14,3)],'noirb',8*k,amb=2.5,force=4)
    for i in range(4):
        for e in(-6,0,6): c=q(26+i*9,e*(.8+i*.08));disque(s,*c,2.2*k,'fer',3);s.px([int(c[0])],[int(c[1])-1],(255,255,255))
    s.forme([q(9,-4.4),q(13,-4.8),q(13,4.8),q(9,4.4)],'or',2.4,lisse=False,amb=3)
def lanterne(s,x,y,k=1,r='or',fl=0):
    """lanterne de papier suspendue"""
    d=np.hypot(X-x,Y-y-14*k);q=(d<26*k)&(B>d/(26*k)-.5);s.c[q]=np.clip(s.c[q]*1.15+np.array([44,24,6]),0,255).astype(np.uint8);s.ligne([(x,y),(x,y+5*k)],R['jais'][3]);s.forme([(x-7*k,y+5*k),(x+7*k,y+5*k),(x+11*k,y+14*k),(x+7*k,y+24*k),(x-7*k,y+24*k),(x-11*k,y+14*k)],r,9*k,amb=3.4,force=2.8)
    for b in(9,14,19): s.meche((x-10*k,y+b*k),(x,y+(b+1.6)*k),(x+10*k,y+b*k),1.2,1.2,r,1.8,0)
    for b in(4,24): s.forme([(x-6*k,y+b*k),(x+6*k,y+b*k),(x+6*k,y+(b+2.6)*k),(x-6*k,y+(b+2.6)*k)],'noirb',2,lisse=False,amb=2.6)
    if fl: [disque(s,x+a*k,y+b*k,4*k,'rose',2.8) for a,b in((-6,3),(0,0),(6,3),(-3,5),(4,6))];[s.meche((x+a*k,y+26*k),(x+a*1.3*k,y+34*k),(x+a*k,y+42*k),2,1,'laque',3) for a in(-4,0,4)]
def branche(c='rose',L=40,sx=1,r='cuir'):
    def f(s,x,y):
        s.meche((x-sx*4,y+12),(x+sx*3,y-L*.4),(x+sx*14,y-L),3.4,1.4,r,3);s.meche((x+sx*3,y-L*.4),(x-sx*6,y-L*.7),(x-sx*8,y-L*.95),2.4,1,r,3)
        for a,b in((14,-1),(9,-.8),(5,-.58),(-8,-.95),(-5,-.7),(13,-.62)): cerisier(s,x+sx*a,y+b*L,1.1,c)
    return f
def riz_(L=34):
    def f(s,x,y):
        for i,a in enumerate((-13,-8,-3,3,8,13)):
            q=(x+a*1.5,y-L+abs(a)*.7);s.meche((x+a*.2,y+16),(x+a*.3,y-L*.5),q,2,1.2,'foret',3);[disque(s,q[0]+a*.12*j+(j%2)*1.6-.8,q[1]+j*2.6,1.7,'riz',3.2) for j in range(5)]
    return f
def poisson(s,x,y,k=1,sx=1,r='laque'):
    """dorade rouge"""
    p=lambda a,b:(x+sx*a*k,y+b*k);s.forme([p(-14,0),p(-25,-9),p(-22,0),p(-25,9)],r,3*k,lisse=False,amb=2.6);s.meche(p(-8,-8),p(0,-17),p(10,-9),6*k,2,r,2.6);m=s.forme([p(-16,0),p(-6,-9),p(8,-10),p(19,-3),p(20,2),p(10,9),p(-6,8)],r,8*k,amb=2.4,force=3.8);grandes(s,s.masque([p(-13,0),p(-5,-7),p(6,-8),p(7,7),p(-5,6)]),r,8*k,5,3,2.6,3,cont=0,rel=.7);s.meche(p(8,-9),p(11,0),p(8,8),1.6,1,r,1.2,0);disque(s,*p(13,-3),2.4*k,'nacre',4);s.px([int(p(13,-3)[0])],[int(p(13,-3)[1])],(10,8,10));s.meche(p(2,3),p(6,8),p(1,11),4*k,1,r,3.4)
def boite(s,x,y,k=1,r='noirb',c='or'):
    s.forme([(x-13*k,y-8*k),(x+13*k,y-8*k),(x+13*k,y+9*k),(x-13*k,y+9*k)],r,5*k,lisse=False,amb=2.4);s.forme([(x-15*k,y-13*k),(x+15*k,y-13*k),(x+14*k,y-6*k),(x-14*k,y-6*k)],r,4*k,lisse=False,amb=2.8);[cerisier(s,x+a*k,y+2*k,1,c) for a in(-7,7)];s.meche((x,y-13*k),(x+1,y),(x,y+9*k),3*k,3*k,'laque',3);[s.meche((x,y-13*k),(x+e*6*k,y-20*k),(x+e*9*k,y-12*k),3,1.6,'laque',3) for e in(-1,1)]
def papillon(s,x,y,k=1,r='or'):
    for sx in(-1,1): s.forme([(x,y),(x+sx*6*k,y-7*k),(x+sx*10*k,y-5*k),(x+sx*7*k,y),(x+sx*8*k,y+5*k),(x+sx*3*k,y+5*k)],r,3*k,amb=3.4-.5*(sx>0));s.px([int(x+sx*6*k)],[int(y-3*k)],R[r][1])
    s.forme(capsule((x,y-3*k),(x,y+4*k),1.2*k,1),'jais',1,amb=2)
def grelots(s,L,r='or'):
    for x,y in L: disque(s,x,y,2.2,r,3);s.px([int(x)],[int(y)+1],R[r][0])
# ================================================================ betes
def oiseau(s,x,y,k=1,sx=1,r='plume',bec='or',vol=0):
    p=lambda a,b:(x+sx*a*k,y+b*k)
    if vol:
        for e,t in((-1,3.),(1,2.4)): [s.meche(p(0,-1),p(e*(9+i*3)-2,-13+i*4),p(e*(26-i*2)-3,-16+i*8),9-i,1.4,r,t-.15*i) for i in range(4)]
    else: s.meche(p(-2,-3),p(-12,0),p(-20,5),8*k,2,r,2.4)
    s.meche(p(-6,2),p(-14,4),p(-20,3),5*k,2.4,r,2.8);s.forme([p(-8,1),p(-2,-7),p(6,-7),p(9,-1),p(3,6),p(-5,5)],r,6*k,amb=2.5);disque(s,*p(9,-9),4.6*k,r,2.8);s.meche(p(12.6,-9.4),p(15,-9),p(18,-7),3*k,1,bec,3.4)
    if not vol: s.meche(p(2,-3),p(-5,0),p(-13,3),6*k,1.4,r,3.6)
    u=p(10,-10);s.px([int(u[0])],[int(u[1])],(8,6,10))
def envol(s,x,y,k=1,r='noirb',bec='or',pattes=2,oe='or',sx=1):
    """oiseau de face, ailes deployees"""
    p=lambda a,b:(x+a*k,y+b*k)
    for i in range(5): s.meche(p((i-2)*1.6,8),p((i-2)*3,16),p((i-2)*4.4,25-abs(i-2)*1.4),4.4*k,2*k,r,2.8-.2*i)
    for e in(-1,1):
        for i in range(6): s.meche(p(e*(8+i*4),-3-i*1.6),p(e*(13+i*5),4-i*3),p(e*(12+i*6.4),19-i*6.6),6.4*k,1.8*k,r,3-.12*i-.5*(e>0))
        s.meche(p(e*3,0),p(e*18,-14),p(e*37,-20),9*k,3*k,r,3.4-.6*(e>0));s.meche(p(e*5,-3),p(e*18,-14),p(e*32,-19),1.6*k,1,r,5-.6*(e>0),0)
    s.forme([p(-6,-4),p(0,-8),p(6,-4),p(6,5),p(0,12),p(-6,5)],r,6*k,amb=2.6,force=3.8);disque(s,*p(sx*1.4,-10),5*k,r,2.9);s.meche(p(sx*4,-11),p(sx*8,-11),p(sx*12,-8),3.6*k,1,bec,3.4);u=p(sx*2.6,-11.4);s.pose(np.hypot(X+.5-u[0],Y+.5-u[1])<1.3*k,oe,5,0)
    for i in range(pattes): q=(i-(pattes-1)/2)*7;tube(s,[p(q*.5,8),p(q*.8,14),p(q,19)],1.9*k,1.5*k,bec,3);[s.meche(p(q,18),p(q+d*.6,21),p(q+d,24),1.9*k,1,bec,3.4) for d in(-3,0,3)]
def boeuf(s,x,y,k=1,sx=1,r='noirb',cl=0):
    """tete et epaules de boeuf couche"""
    p=lambda a,b:(x+sx*a*k,y+b*k);q=lambda L:[p(*a) for a in L];s.forme(q([(-34,0),(-36,-14),(-24,-25),(-6,-25),(4,-16),(6,0)]),r,13*k,amb=2.2);s.forme(capsule(p(-4,-3),p(14,-1),4*k,3*k),r,4*k,amb=2.4)
    for e,t in((1,2.6),(-1,3.2)): s.meche(p(11+e*5,-31),p(11+e*15,-34),p(11+e*14,-45),4.6*k,1.4,'nacre',t);s.meche(p(11+e*7,-27),p(11+e*14,-28),p(11+e*18,-24),5*k,1.4,r,2.8)
    s.forme(q([(3,-29),(11,-33),(19,-29),(20,-18),(17,-8),(11,-5),(5,-8),(2,-18)]),r,8*k,amb=2.7);s.forme(q([(5,-13),(17,-13),(18,-7),(11,-3),(4,-7)]),'cendre',4*k,amb=3)
    for e in(-1,1): u=p(11+e*5,-21);s.ligne([(u[0]-1.6,u[1]),(u[0]+1.6,u[1])],R['jais'][0]) if cl else disque(s,*u,1.7*k,'cuir',3.4);u=p(11+e*3,-9);s.px([int(u[0])],[int(u[1])],(8,6,10))
def cerf(s,x,y,k=1,sx=1,r='cuir'):
    p=lambda a,b:(x+sx*a*k,y+b*k);q=lambda L:[p(*a) for a in L]
    for a,t in((-14,2),(-9,2.6),(5,2),(9,2.6)): s.forme(capsule(p(a,-14),p(a+.6,0),2.4*k,1.5*k),r,2.4*k,amb=t)
    s.forme(q([(-18,-14),(-17,-25),(-5,-28),(8,-27),(13,-19),(9,-12),(-8,-12)]),r,8*k,amb=2.4);s.meche(p(7,-22),p(11,-32),p(14,-41),10*k,5*k,r,2.7);s.forme(q([(9,-44),(14,-48),(20,-45),(26,-40),(24,-37),(15,-37)]),r,4*k,amb=2.8);s.meche(p(11,-45),p(5,-48),p(2,-46),4*k,1.2,r,3)
    for a,b,c in(((14,-47),(10,-58),(14,-68)),((16,-47),(20,-57),(26,-64)),((12,-56),(7,-60),(5,-66)),((19,-56),(24,-57),(30,-56))): s.meche(p(*a),p(*b),p(*c),2.8*k,1.2,'nacre',3)
    u=p(17,-43);disque(s,*u,1.4*k,'jais',1,0);[s.px([int(p(a,b)[0])]*2,[int(p(a,b)[1])]*2,R['nacre'][5]) for a,b in((-12,-22),(-6,-24),(0,-22),(-9,-18),(4,-18),(-2,-18))]
def grue(s,x,y,k=1,sx=1):
    p=lambda a,b:(x+sx*a*k,y+b*k);[s.ligne([p(a,-16),p(a+1,0)],R['jais'][3]) for a in(-2,2)];[s.meche(p(-6,-22),p(-16,-18+i*3),p(-22,-10+i*4),5*k,1.4,'noirb',2.6) for i in range(3)];s.forme([p(-14,-22),p(-6,-31),p(6,-29),p(9,-22),p(2,-15),p(-8,-15)],'plume',7*k,amb=2.8);tube(s,[p(6,-26),p(12,-34),p(8,-43),p(12,-51)],5*k,3*k,'plume',3);s.meche(p(8,-30),p(12,-36),p(9,-42),2*k,1.4,'noirb',2);disque(s,*p(13,-52),3.6*k,'plume',3.4);s.meche(p(10,-55),p(13,-56),p(16,-54),2.6*k,1.4,'laque',4);s.meche(p(16,-52),p(21,-51),p(27,-49),2.2*k,1,'mousse',4)
def souris(s,x,y,k=1,sx=1,r='plume'):
    p=lambda a,b:(x+sx*a*k,y+b*k);tube(s,[p(-9,-2),p(-16,0),p(-20,-6)],1.6,1,'rose',4);s.forme([p(-10,0),p(-9,-8),p(0,-11),p(8,-7),p(13,-3),p(9,0)],r,5*k,amb=2.8);disque(s,*p(3,-11),3*k,r,3);disque(s,*p(3,-11),1.6*k,'rose',4,0);u=p(8,-6);s.px([int(u[0])],[int(u[1])],(8,6,10));u=p(13,-3);s.px([int(u[0])],[int(u[1])],R['rose'][4])
def halo(s,x,y,r=26,ra='or'):
    d=np.hypot(X-x,Y-y);s.pose(d<r,ra,2.6+B*.9,1);s.pose((d<r-3)&(d>r-5),ra,5,0)
def chat(s,x,y,k=1,sx=-1,r='noirb',cl=0,iris='or'):
    p=lambda a,b:(x+sx*a*k,y+b*k);q=lambda L:[p(*a) for a in L];s.meche(p(-10,-2),p(-22,-6),p(-18,-22),4.6*k,2.4*k,r,2.8);s.forme(q([(-11,0),(-12,-11),(-5,-20),(4,-22),(8,-14),(8,0)]),r,8*k,amb=2.3);s.forme(capsule(p(5,-12),p(6,-1),2.6*k,2.4*k),r,3*k,amb=2.6)
    for a in((-4,-29,-7,-39,2,-33),(8,-33,13,-39,14,-28)): s.forme([p(a[0],a[1]),p(a[2],a[3]),p(a[4],a[5])],r,3*k,lisse=False,amb=2.6)
    disque(s,*p(5,-26),9.4*k,r,2.6,ry=8*k)
    for a in(1.4,9.4):
        u=p(a,-27)
        if cl: s.ligne([(u[0]-1.6*k,u[1]),(u[0]+1.6*k,u[1])],R[r][0])
        else: disque(s,*u,1.9*k,iris,4,0);s.px([int(u[0])]*2,[int(u[1])-1,int(u[1])],(6,6,8))
    u=p(6,-23);s.px([int(u[0])],[int(u[1])],R['rose'][4])
def beau_serpent(s,P,w,r='nacre',oe='laque',sx=1,k=1,ventre=None):
    """serpent simple le long de P, tete au bout"""
    tube(s,P,w*.4,w,r,2.6);m=s.masque([(0,0)]) if 0 else None
    x,y=P[-1];p=lambda a,b:(x+sx*a*k,y+b*k);s.forme([p(-7,-5),p(2,-7),p(12,-4),p(17,1),p(11,5),p(-5,6)],r,5*k,amb=2.8);disque(s,*p(6,-2),1.8*k,oe,3.6,1);s.ligne([p(16,2),p(22,2),p(25,0)],R['laque'][4]);s.ligne([p(22,2),p(25,4)],R['laque'][4]);s.ligne([p(7,3),p(15,2)],R[r][1])
# ================================================================ montage
F={}
def fig(cl=0,chauve=0,cx=80,cy=0,r='azur',w=30,cols_=('nacre','laque','nacre'),ceint='laque',mo=None,peau='porc',arr=None,dos=None,dosr='jais',G=None,D=None,arm=None,col=None,v={},cheveux=None,ch={},bar=None,coiffe=None,mil=None,fin=None,oreilles=0,joint=None):
    """personnage complet. G/D = dict pour bras() a gauche/droite de l'image ; arm = (lames, lacets)"""
    s=Toile(N,N)
    if arr: arr(s)
    if dos: dos_longs(s,cx,cy=cy,r=dosr,**({} if dos is True else dos))
    buste(s,cx,r,w,cols_,ceint,peau,mo,cy)
    if arm: plastron(s,cx,*arm,cy=cy)
    if joint is not None: manches_jointes(s,cx,r,mo=mo,cy=cy,**joint)
    if mil: mil(s)
    for sx,b in((1,D),(-1,G)):
        if b: bras(s,cx,sx,**{'r':r,'peau':peau,'mo':mo,'cy':cy,**b})
    if arm: sode(s,cx,*arm,cy=cy)
    if col: collier(s,cx+.5,62+cy,[(13.4,2.6),(11.4,8),(8.4,12.6),(5,15.6)] if col is True else col,.92)
    if oreilles: [s.forme(capsule((cx+sx*13.2,35+cy),(cx+sx*13.4,41+cy),2,2.6),peau,2.6,amb=2.5-.4*(sx>0)) for sx in(-1,1)]
    visage(s,cx,cy,peau,cl=cl,**v)
    if chauve: crane(s,cx,cy,peau,v.get('w',12.6),ombre=chauve-1)
    if bar: barbe(s,cx,cy=cy,**bar)
    if cheveux: cheveux(s,cx,cy=cy,**ch)
    if coiffe: coiffe(s,cx,cy=cy)
    if fin: fin(s)
    return s
def perso(id,fond,**k):
    f=k.pop('f',None);K[id]=(fond,(lambda cl=0,g=0,f=f:f(cl)) if f else (lambda cl=0,g=0,k=k:fig(cl,**{a:(b(cl) if a in('arr','fin','mil') and getattr(b,'cl',0) else b) for a,b in k.items()})))
def apercu(L,f,k=3,col=4):
    """planche de controle"""
    h=(len(L)+col-1)//col;o=Image.new('RGB',(col*(N*k+8),h*(N*k+8)),(20,16,24))
    for i,n in enumerate(L):
        s=K[n][0]();colle(s,K[n][1](0,0));o.paste(Image.fromarray(s.c).resize((N*k,N*k),0),(i%col*(N*k+8),i//col*(N*k+8)))
    o.save(f)
