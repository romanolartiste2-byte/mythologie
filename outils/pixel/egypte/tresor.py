"""la salle du tresor de Thot, de nuit : plafond d'etoiles, colonnes-lotus, Nil ; puis l'etal"""
from base_eg import *
from decor import W,H,B,yy,xx,halo,ombre
BB=B[(yy-.5).astype(int)%4,(xx-.5).astype(int)%4]
TON='''
..a..
..a..
aaaaa
.aaa.
.a.a.
'''
def etoile(s,x,y,c=4): s.texte(x-2,y-2,'..a..\nabbba\n.bbb.\n.b.b.' ,{'a':R['or'][c],'b':R['or'][max(2,c)]})
def colonne(s,x,w=9,haut=16):
    """fut papyriforme peint, chapiteau en lotus ouvert"""
    m=(np.abs(xx-x)<w)&(yy>haut+20)&(yy<118);u=(xx-x)/w
    s.pose(m,'gres',4.3-2.1*u-.9*u*u+.35*BB,2)
    # tiges liees sous le chapiteau
    for i,(y,r) in enumerate(((38,'corna'),(41,'or'),(43,'turq'),(46,'or'),(48,'lapis'))):
        q=m&(yy>y+haut-16)&(yy<y+haut-16+(1.6 if r=='or' else 2.6));s.pose(q,r,3.9-1.9*u,0)
    # registre peint : signes d'or sur lapis, entre deux filets
    q=m&(np.abs(xx-x)<w-3)&(yy>55)&(yy<100);s.pose(q,'lapisn',3.6-1.3*u,1)
    y=57
    for n in('ankh','eau','maat','ra','was','bouche','djed','pain','nfr'):
        l=S[n].split('\n');wd=max(map(len,l))
        if y+len(l)>99: break
        s.texte(int(x-wd/2+.5),y,S[n],{'k':R['or'][4]});y+=len(l)+2
    for a,r in((102,'or'),(104,'turq'),(107,'or'),(109,'corna'),(112,'or')): q=m&(yy>a)&(yy<a+(1.2 if r=='or' else 2.6));s.pose(q,r,3.6-1.9*u,0)
    # chapiteau : corolle de petales
    y0=haut;s.forme([(x-w+1,y0+21),(x-w-1,y0+13),(x-w-7,y0+4),(x+w+7,y0+4),(x+w+1,y0+13),(x+w-1,y0+21)],'lotus',9,amb=1.6)
    for sx in(-1,1):
        for k in(3,2,1): s.meche((x+sx*k*2,y0+21),(x+sx*(k*2.6+1),y0+12),(x+sx*k*5,y0+4.5),5,1.4,'lapis' if k%2 else 'lotus',3.5 if sx<0 else 2.5)
    s.meche((x,y0+21),(x-.5,y0+12),(x,y0+4),6,1.6,'turq',3.4)
    s.forme([(x-w-8,y0+1.5),(x+w+8,y0+1.5),(x+w+6,y0+5),(x-w-6,y0+5)],'or',2,lisse=False,amb=2.2)
    s.forme([(x-w,y0-5),(x+w,y0-5),(x+w,y0+1),(x-w,y0+1)],'gres',3,lisse=False,amb=2)
def babouin(s,x,y,cl=False):
    """hamadryas assis, mains sur les genoux, manteau d'argent ; (x,y) = milieu de l'assise"""
    f='babouin';h='corna'
    # queue
    s.meche((x+13,y-2),(x+22,y-1),(x+20,y-14),3.4,2.4,f,2.2)
    # corps, manteau
    s.forme([(x-11,y-30),(x+11,y-30),(x+15,y-16),(x+13,y-1),(x-13,y-1),(x-15,y-16)],f,9,amb=1.6)
    rg=np.random.default_rng(3)
    for j in range(3):
        for k in (0,5,1,4,2,3):
            u=(k-2.5)/2.5;xx0=x+u*(9.5+1.2*j);yy0=y-34+6.6*j+abs(u)*1.6
            s.meche((xx0,yy0),(xx0+u*3,yy0+6),(xx0+u*3.6+rg.random()-.5,yy0+13),6.6,1.8,f,4.3-1.5*max(0,u)-.35*j)
    # cuisses, pieds, bras, mains
    for sx in(-1,1):
        d=.9 if sx>0 else 0
        s.forme([(x+sx*3,y-9),(x+sx*9,y-13),(x+sx*15,y-10),(x+sx*15.5,y-3),(x+sx*11,y),(x+sx*3,y)],f,5,amb=2.2-.6*d,grain=.25)
        s.forme(capsule((x+sx*4.5,y-1.2),(x+sx*10,y-1.2),1.9,2),'ebene',2,amb=2.6-.6*d)
        s.forme(capsule((x+sx*12,y-23),(x+sx*10.5,y-12),3.4,2.5),f,4,amb=2.3-.6*d,grain=.25)
        s.forme(capsule((x+sx*10,y-11),(x+sx*7.5,y-8.4),2.3,2),'ebene',2,amb=2.8-.6*d)
        for k in(-1,0,1): s.px([x+sx*7+k*1.6],[y-7],R['ebene'][1])
    # tete de profil vers Thot : criniere d'argent, long museau nu
    for k in range(9): # criniere arriere
        u=math.radians(-100+27*k);s.meche((x+1+4*math.cos(u),y-39+4*math.sin(u)),(x+2+10*math.cos(u+.15),y-39+9*math.sin(u+.15)),(x+3+15*math.cos(u+.35),y-38+13*math.sin(u+.35)),6.6,1.6,f,3.9-.9*math.cos(u)*(math.cos(u)>0)-.3*(k%2))
    s.forme([(x-14,y-37.6),(x-8,y-41),(x-5,y-45),(x+2,y-44),(x+3,y-34),(x-3,y-29.6),(x-12,y-30),(x-15.4,y-32)],'cuivre',5,amb=2.2,force=4)
    s.forme([(x-16.6,y-37.6),(x-13.4,y-38.6),(x-12.6,y-34),(x-16.4,y-33.4)],'cuir',2.4,amb=1.7)
    s.px([x-15],[y-36],K);s.ligne([(x-15.5,y-32.4),(x-10,y-32.4),(x-5.4,y-34)],R['cuivre'][0]);s.ligne([(x-12,y-37),(x-7,y-39)],R['cuivre'][6]);s.ligne([(x-11,y-35.4),(x-7,y-36.6)],R['cuivre'][2])
    s.forme([(x-8.4,y-45),(x-5,y-48),(x+4,y-48),(x+4,y-44),(x-3,y-43),(x-7.4,y-42.6)],f,3,amb=2.6,grain=.2)
    if cl: s.ligne([(x-8,y-40),(x-4,y-41)],R['cuivre'][1])
    else: s.px([x-8,x-7,x-6,x-5,x-4],[y-41]*5,K);s.px([x-7,x-6],[y-40]*2,R['or'][5]);s.px([x-6],[y-40],K);s.px([x-8,x-5],[y-40]*2,K);s.px([x-7],[y-39],R['cuivre'][1])
    for k in range(5): s.meche((x-1+1.4*k,y-43+2.6*k),(x+4+1.2*k,y-40+2.8*k),(x+3+2*k,y-31+2.4*k),5.4,1.4,f,4.1-.28*k)
    s.meche((x-3,y-31),(x-5,y-28),(x-3,y-23),5,1.4,f,4)
    # pectoral d'or et petite lune
    m=(np.abs(np.hypot((xx-x)/10,(yy-(y-29))/7)-1)<.17)&(yy>y-28.5);s.pose(m,'or',s.vol(m,2,amb=2.6),1);rond(s,x,y-20.5,3,3,'turq',3,amb=2.6)
    m=(np.hypot(xx-x,yy-(y-53))<7)&(np.hypot(xx-x,yy-(y-56.4))>6.6);s.pose(m,'or',s.vol(m,2.2,amb=2.6),1);rond(s,x,y-54.5,4.3,4.3,'lune',4,amb=3.2)
def balance(s,x,y):
    """la balance du jugement : plume contre coeur"""
    s.forme([(x-9,y-4),(x+9,y-4),(x+11,y),(x-11,y)],'or',3,lisse=False,amb=2.2);s.forme([(x-5,y-8),(x+5,y-8),(x+7,y-4),(x-7,y-4)],'or',3,lisse=False,amb=2.4)
    s.forme([(x-1.9,y-56),(x+1.9,y-56),(x+2.4,y-8),(x-2.4,y-8)],'or',2.4,lisse=False,amb=2.3)
    for a in(14,30,46): s.forme([(x-3.4,y-a-2.6),(x+3.4,y-a-2.6),(x+3.4,y-a),(x-3.4,y-a)],'turq' if a==30 else 'corna',2,lisse=False,amb=2.6)
    s.forme([(x-26,y-55),(x-24,y-57.5),(x,y-59),(x+24,y-57.5),(x+26,y-55),(x+22,y-54.6),(x,y-55.6),(x-22,y-54.6)],'or',2.4,lisse=False,amb=2.4)
    for sx in(-1,1):
        X=x+sx*23;rond(s,x+sx*25,y-56,2.4,2.2,'or',2,amb=2.8)
        for dx in(-8,0,8): s.ligne([(X,y-54),(X+dx,y-31)],R['or'][3 if dx>0 else 5])
        q=(((xx-X)/10.4)**2+((yy-(y-31.5))/6.4)**2<1)&(yy>y-31.8);s.pose(q,'or',s.vol(q,4,amb=2.2,force=4.4),1);s.ligne([(X-9,y-32),(X+9,y-32)],R['or'][6])
    # coeur (vase ib) et plume
    X=x-23;s.forme([(X-3,y-44),(X+3,y-44),(X+5.6,y-40),(X+4,y-34.6),(X,y-32.6),(X-4,y-34.6),(X-5.6,y-40)],'corna',5,amb=2.2,force=4.6);s.forme([(X-3.4,y-47),(X+3.4,y-47),(X+2.6,y-43.6),(X-2.6,y-43.6)],'corna',2,lisse=False,amb=2.8)
    X=x+23;s.meche((X-3.5,y-32.5),(X-3,y-40),(X+3,y-47.5),5.4,3,'plume',4.6);s.meche((X+2,y-47),(X+5.4,y-47),(X+4.6,y-43),2.4,1.2,'plume',4.2);s.ligne([(X-3,y-33),(X-2,y-40),(X+2,y-46)],R['or'][4])
    # babouin-peson au sommet
    rond(s,x,y-62,3,3.4,'babouin',3,amb=2.6);rond(s,x,y-66.4,2.4,2.2,'babouin',2,amb=2.8);s.px([x-1,x+1],[y-67,y-67],K)
def salle(f=0,eau=True):
    rg=np.random.default_rng(41);s=Toile(W,H);s.a[:]=True
    # ---- ciel de nuit sur le Nil
    s.pose(yy>0,'nuit',5.8-4.0*(1-yy/96)+BB*.9,0)
    for a,b in rg.random((60,2)): s.px([int(130+a*190)],[int(18+b*52)],R['nuit'][6] if a*97%1<.6 else R['lin'][5])
    m=((xx-262)**2+(yy-40)**2)<9.5**2
    # rive : pylone d'Hermopolis, obelisques, palmiers
    X=np.arange(W);l=84-3*np.interp(X,np.linspace(0,W,30),np.random.default_rng(4).random(30))-3*(X>285);m=yy>l[None,:];s.pose(m,'nuit',2.2,0)
    def sil(p,t): q=s.masque(p,False);s.pose(q,'nuit',np.full((H,W),float(t)),0);return q
    for x in(212,232):
        sil([(x-8,84),(x+8,84),(x+6,62),(x-6,62)],2.4);sil([(x-7,62.2),(x+7,62.2),(x+8,59.5),(x-8,59.5)],3.6);s.ligne([(x-8,83),(x-6,63)],R['nuit'][4])
        for dx in(-4,4): s.ligne([(x+dx,60),(x+dx,50)],R['nuit'][3]);s.ligne([(x+dx,50),(x+dx+4,51)],R['corna'][3]);s.ligne([(x+dx,51),(x+dx+3,52)],R['corna'][2])
    sil([(219,84),(225,84),(225,70),(219,70)],3);s.px([221,222,222,223,221,222],[76,76,79,82,80,83],R['or'][4]);s.forme([(220.5,74),(223.6,74),(223.6,84),(220.5,84)],'or',2,lisse=False,cont=0,amb=2)
    for x,h in((201,30),(246,24)): sil([(x-2,84),(x+2,84),(x+1.4,84-h),(x-1.4,84-h)],3);s.ligne([(x-2,83),(x-1,84-h)],R['nuit'][5]);s.px([x-1,x],[83-h,82-h],R['or'][5])
    for x,h,d in((268,20,-1),(277,15,1),(288,22,-1)):
        s.ligne([(x,85),(x+d,84-h/2),(x+2*d,84-h)],R['nuit'][1])
        for k in range(7): u=math.radians(180+30*k);s.ligne([(x+2*d,84-h),(x+2*d+4*math.cos(u),82-h+3*math.sin(u)),(x+2*d+7*math.cos(u),86-h+3*math.sin(u))],R['nuit'][1])
    m=yy>85;wv=np.sin(yy*2.1+f*math.pi/2+np.sin(xx*.23)*1.4);s.pose(m,'mer',2.4+1.4*(wv>.6),0)
    q=m&(np.abs(xx-262+2*np.sin(yy*2+f*1.6))<(yy-82)*.6+2)&((yy.astype(int)+int(f))%2==0);s.pose(q,'lune',3.4,0)
    s.c=halo(s.c,262,40,56,46,(130,160,225),.32)
    m=((xx-262)**2+(yy-40)**2)<12**2;s.pose(m,'lune',4.1+1.3*((xx-259)**2+(yy-37)**2<52)-1.2*((xx-266)**2+(yy-44)**2<12)-.9*((xx-258)**2+(yy-46)**2<5)-.8*((xx-265)**2+(yy-34)**2<4)-.9*((xx-260.5)**2+(yy-38.6)**2>108),0)
    # ---- mur peint, a gauche, derriere Thot
    M=(xx<149);d=np.hypot((xx-112)/78,(yy-44)/62);s.pose(M,'lapis',1.35+3.0*np.clip(1-d,0,1)+BB*.75,0)
    # colonnes de signes, peints en or eteint
    noms=list(S);k=0
    for x in range(34,150,13):
        q=M&(np.abs(xx-(x-6.5))<.5)&(yy>30)&(yy<104);s.c[q]=R['lapis'][1];y=32
        while y<100:
            n=noms[(k*5+3)%len(noms)];k+=1;l=S[n].split('\n');wd=max(map(len,l))
            if y+len(l)>103: break
            s.texte(int(x-wd/2),y,S[n],{'k':R['or'][2]});y+=len(l)+3
    s.c=np.where((d<.52)[...,None]&M[...,None],np.where(np.all(s.c==R['or'][2],2)[...,None],np.array(R['or'][3],np.uint8),s.c),s.c)
    # frise kheker et ligne de sol
    for x in range(1,146,6): s.texte(x,22,'.k.k.\nk.k.k\n.kak.\n.kbk.\nkbbbk\nkbbbk',{'k':R['or'][3],'a':R['corna'][4],'b':R['turq'][3] if (x//6)%2 else R['corna'][3]})
    for y,c in((29,R['or'][4]),(104,R['or'][4]),(105,R['or'][2])): s.c[M&(np.abs(yy-y-.5)<.5)]=c
    q=M&(yy>106);s.pose(q,'corna',1.6+.3*BB,0)
    # montant de la porte
    q=(xx>147)&(xx<155)&(yy>16);s.pose(q,'gres',4.4-.45*(xx-147),2)
    for y in range(24,116,13):
        s.pose(q&(yy>y)&(yy<y+9)&(xx>149)&(xx<153),('lapis','corna','turq')[(y//13)%3],3.4-.3*(xx-149),1)
    # ---- parapet
    m=(yy>95)&(yy<118)&(xx>154);s.pose(m,'gres',np.where(yy<98,4.8,3.1-.03*(yy-98))+.4*BB,1);s.c[(yy>98)&(yy<99)&(xx>155)]=R['gres'][1]
    for x in range(159,320,9): s.texte(x,101,'..k..\n.kbk.\nkbbbk\nkabak\n.kak.\n..a..\n..a..',{'k':R['gres'][1],'b':R['turq'][3] if (x//9)%2 else R['corna'][3],'a':R['or'][3]})
    for y in(109,): s.c[(yy>y)&(yy<y+1)&(xx>155)]=R['or'][3]
    # ---- plafond etoile, corniche a gorge
    m=yy<13;s.pose(m,'lapisn',3.3-.05*yy+.5*BB,0)
    for j,y in enumerate((3,9)):
        for x in range(4+(j%2)*5,W,10): etoile(s,x,y,5 if (x*7+j)%3 else 4)
    m=(yy>13)&(yy<20);s.pose(m,'gres',np.where(yy<15,4.6,2.8+.2*(yy-15)),2)
    for i,x in enumerate(range(0,W,5)): s.pose((yy>15)&(yy<19)&(xx>x+.9)&(xx<x+4.2),('lapis','turq','corna','turq')[i%4],3.6,0)
    s.pose((yy>19)&(yy<21),'or',np.where(yy<20,5,3),1)
    # ---- colonnes
    colonne(s,187);colonne(s,309)
    return s
def etal_e(s,rg=None,cl=False):
    rg=np.random.default_rng(6);m=yy>117;t=np.where(yy<118.6,5.6,np.where(yy<127,4,2.6));g=nd.gaussian_filter(rg.random((H,W)),(.5,7));g=(g-g.mean())/g.std();s.pose(m,'gres',t+g*.4,1)
    s.c[(yy>127)&(yy<128)]=K;s.c[(yy>128)&(yy<129)]=R['or'][4];s.pose(yy>129,'lapisn',3.6-.2*(yy-129),0)
    for i,x in enumerate(range(3,W,17)):
        s.texte(x,130,('...k...\n.k.k.k.\n.bkbkb.\n..bbb..\n...a...\n...a...\n..a.a..' if i%2 else '..k.k..\n..kbk..\n.kbbbk.\n.kbbbk.\n..aaa..\n...a...\n..a.a..'),{'k':R['or'][5],'b':R['turq'][4] if i%2 else R['corna'][4],'a':R['turq'][2]});s.px([x+11],[133],R['or'][4]);s.px([x+11,x+10,x+12,x+11],[132,133,133,134],R['or'][3])
    # balance, babouin
    babouin(s,277,121,cl);balance(s,227,121)
    # figues de sycomore dans un panier
    for x,y in((160,115),(168,114),(176,115),(164,110),(172,110)): rond(s,x,y,4.7,4.4,'corna',4,amb=2);s.ligne([(x,y-4),(x+1,y-6)],R['verre'][3]);s.px([x-2,x-1],[y-2,y-2],R['corna'][6])
    s.forme([(154,116),(182,116),(179,126),(157,126)],'papyrus',5,lisse=False,amb=1.9)
    for x in range(159,177,4): s.texte(x,119,'k.k\n.k.\nk.k',{'k':R['corna'][3] if x%8 else R['turq'][2]})
    s.ligne([(155,117),(181,117)],R['papyrus'][6])
    # anneaux d'or (deben) et scarabee de faience
    for x,y,a,b,z in((206,124.4,7,3.6,.62),(199,120.5,5.6,5.8,.62)): q0=np.hypot((xx-x)/a,(yy-y)/b);q=(q0<1)&(q0>z-.06);s.pose(q,'or',s.vol(q,1.7,amb=2.7,force=4.2),1);s.c[q0<z-.12]=R['gres'][1] if b<4 else R['gres'][2]
    s.forme([(243,122),(248,117.6),(255,117.6),(260,122),(259,126),(251.5,127.6),(244,126)],'turq',5,amb=2.2,force=4.4);s.ligne([(251,120),(251,126)],R['turq'][1]);s.ligne([(245,121),(251,120),(258,121)],R['turq'][1]);s.px([247,248],[119,118],R['turq'][6]);s.forme([(247,118.4),(249,115.6),(254,115.6),(256,118.4)],'turq',2,lisse=False,amb=2.8);s.px([249,253],[117,117],R['turq'][0]);s.ligne([(243,126),(241,127)],R['turq'][2]);s.ligne([(260,126),(262,127)],R['turq'][2])
    # jarre de biere d'Hathor, noeud d'Isis
    return s
def devant(s):
    """sur le comptoir, devant Thot : palette de scribe et rouleau"""
    s.forme([(60,121),(106,121),(106,126.4),(60,126.4)],'ebene',3,lisse=False,amb=2.4);s.ligne([(61,121),(105,121)],R['ebene'][6])
    for x,r in((99,'corna'),(92,'ebene')): rond(s,x,123.8,2.8,1.9,'or',2,c=1,amb=2.6);rond(s,x,123.8,1.7,1.1,r,1,c=0,amb=1.6 if r=='ebene' else 2.6)
    s.ligne([(64,123),(86,123)],R['papyrus'][5]);s.ligne([(66,125),(86,124)],R['papyrus'][3]);s.px([64,65],[123,123],R['corna'][4])
    s.forme([(112,119),(140,121),(140,127),(112,125)],'papyrus',3,lisse=False,amb=2.4);rond(s,141,124,2.2,3.2,'papyrus',2,amb=2.6);rond(s,141,124,.9,1.4,'cuir',1,c=0,amb=1.6)
    s.forme([(124,119.6),(127.5,119.8),(127.5,126.4),(124,126.2)],'corna',2,lisse=False,amb=2.6)
SIG=(('ra',11,24),('ankh',12,33),('oeil',9,43),('maat',12,52),('eau',10,63),('nfr',11,69))
def signes(s,g=1):
    """signes de lumiere que Thot trace dans l'air"""
    for i,(n,x,y) in enumerate(SIG):
        m=np.zeros((H,W),bool)
        for j,l in enumerate(S[n].split('\n')):
            for k,ch in enumerate(l):
                if ch=='k': m[y+j,x+k]=True
        e=nd.binary_dilation(m,iterations=1)&~m;s.c[e]=R['turq'][1];s.c[m]=R['turq'][6 if i>3 else 5]
    s.c=halo(s.c,15,52,20,40,(60,210,190),.34)
def compo(f=1,cl=False,vide=False,piece=True,perso=None):
    import thot
    s=salle(f);signes(s);p=thot.thot(0,cl,piece);ox=4
    m=np.zeros((H,W),bool);m[:H,ox+5:ox+5+p.W]=p.a
    s.c=ombre(s.c,m&(xx<187),.6)
    Y,X=np.mgrid[0:p.H,0:p.W];q=p.a&(Y<117)
    if not vide: s.c[:,ox:ox+p.W][q]=p.c[q]
    etal_e(s);devant(s)
    A=np.zeros((H,W),bool);A[:,ox:ox+p.W]=q
    if not vide: L=np.zeros_like(s.c);L[:,ox:ox+p.W]=p.c;A&=np.all(s.c==L,2)
    return s.c,A,p
if __name__=='__main__':
    D=sys.argv[1];c,_,_=compo();Image.fromarray(c).resize((1280,548),0).save(D+'/s.png')
