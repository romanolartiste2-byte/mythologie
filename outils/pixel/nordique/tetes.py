"""Tetes nordiques : le visage taille dans le bois.

LE STYLE (a garder pour tous les portraits nordiques)
- grille de 84 x 84 vrais pixels, agrandie deux fois (168 x 168), densite des marchands de la boutique ;
- face frontale et massive qui remplit le cadre, contour noir double, facettes planes et anguleuses (jamais de degrade doux) ;
- lumiere froide bleu-vert venue de la gauche, lisere de braise a droite (pose tout seul par `finir`) ;
- anneau d'entrelacs d'Urnes sculpte derriere la tete ; sa teinte dit le peuple (voir TEINTES) ; neige devant ;
- peau tannee, nez casses, rides, cicatrices, tresses a bagues d'argent, laine, fourrure, fibules ;
- femmes belles et fortes : memes facettes, moins de creux, fibules ovales par paire et rang de perles ;
- jamais de casque a cornes. Un seul attribut clair par personnage, tire des textes.

COORDONNEES : la toile va de (0,0) a (84,84). Dans un visage, (u,v) part du milieu des yeux :
v=-17 naissance des cheveux, v=-6 sourcils, v=0 yeux, v=11 base du nez, v=16 bouche, v=25 menton ; u=+-17 pommettes.

EXEMPLE COMPLET (un vieux chef borgne) :
    from tetes import *
    @portrait('chef','ase')
    def chef(s,clos):
        cheveux_dos(s,42,36,'acier',46)                            # 1. la chevelure derriere
        epaules(s,'nuit',fourrure='loup')                          # 2. les epaules, puis les fibules
        fibule(s,20,74)
        q=visage(s,42,36,'tanne',age=2,yeux='las',iris='bleu',so='argent',nez='casse',clos=clos)   # 3. le visage
        # varier : tour=.4, regard=-1, ec=.5, arc=1, ep=.7, puis pencher(s,.06) avant l'attribut
        cicatrice(s,42,36,[(5,-10),(8,-2),(7,6)])
        barbe(s,q,'acier','tresses')                               # 4. la barbe, puis les cheveux de devant
        cheveux(s,42,36,'acier','arriere')
        hache(s,10)                                                # 5. l'attribut
Puis : python3 lot1.py (voir ce fichier) ecrit avatars/<id>.webp, clins/<id>.webp et la planche de comparaison.
`clos` vaut True pour l'image aux yeux fermes ; le clin est la difference des deux images.
"""
import os,sys,math
os.environ['PXZ']='1'
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fin'))
from px import *
N=84;SH=(N,N);_i,_j=np.mgrid[0:N,0:N];yy,xx=_i+.5,_j+.5
_B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.-.47;BB=_B[_i%4,_j%4]
R.update(
 tanne=hx('0c0608 3c1c22 6c3636 9c5846 c4805c e4ac80 fadcb4'),   # peau tannee des hommes
 rougeaud=hx('0c0608 421820 7a302e ae5040 d47c5a eeaa80 fcdcb4'),
 clair=hx('100a10 4a2a34 925852 c48874 e4b096 f8d6ba fff2e0'),   # peau claire
 neige=hx('0e0c16 40384e 7a6a7e b49a9e dcc6be f4e4d8 ffffff'),   # peau tres blanche
 cendre=hx('080a10 1c2632 38464e 5c6e70 869894 b2c2b4 e0e8d4'),  # peau de mort
 bleui=hx('05070f 0c1428 162644 254066 3c628a 6690ae a4c8d6'),   # moitie morte de Hel
 acier=hx('08090f 20242e 3a4250 5e6878 8a94a2 b8c2ca eef2f2'),   # cheveux gris
 argent=hx('0a0b12 2a303e 4c5668 7e8a9a acb8c4 dae2e6 ffffff'),
 blanc=hx('101420 3c465a 6a788c 9caabb c8d4dc eaf2f4 ffffff'),
 feu=hx('0e0405 420e0c 78200e ac3c12 da6420 f4933a ffcc70'),     # roux
 ble=hx('120a06 4a2a10 7e4e18 b47c26 dca83e f4d068 fff2b0'),     # blond
 orpur=hx('140804 5c2e06 9a5c08 d8920c fcc428 ffe868 fffbd0'),   # or de Sif
 chatain=hx('0a0607 28140f 482616 6e3e20 965a30 bc8048 e4b47c'),
 corbeau=hx('04050a 0e1220 1a2236 2c3854 465678 6c80a0 a8bccc'),
 loup=hx('07080e 161a26 282f3e 434d5e 66727f 95a0a8 d4dcdc'),
 ours=hx('080506 1c1212 32211c 4e362a 70503c 987256 c8a482'),
 laine=hx('08080e 1c2230 303a4c 4a586c 6a7c8e 94a6b2 c8d6da'),
 sang=hx('0c0508 2e0c16 521420 7e2028 a83832 cc5e46 f09c74'),
 sapin=hx('050a0a 0e201e 183630 285246 40745e 68a080 a8d4ac'),
 abime=hx('04080e 0a1a28 123040 1c4c5a 2e7078 56a09c 9cdcca'),
 prune=hx('0a0610 1e1230 342050 503476 74529c a07cc4 d8b8ec'),
 terre2=hx('0a0607 241610 40281a 603e28 845a3a ac805a d8b48c'),
 basalte=hx('050305 140c10 241820 38262c 523a3c 745654 a4847a'),
 lave=hx('2a0406 6e0e08 b82a0a f2600e ffa024 ffdc5c ffffd8'),
 banquise=hx('051018 0e2c40 1c5068 34809a 62b0c4 a4dce2 f0ffff'),
 violet=hx('0e0718 27104a 45207c 6c38b0 9c62da c89cf0 f0dcff'),
 os=hx('100c0c 40342c 746350 a89478 d0c0a0 ece2c8 fffcec'))
IRIS={'bleu':('1c4c84','58b4ec'),'glace':('2a7c9c','a8f4fc'),'vert':('1c6040','5cd08c'),'gris':('46586c','a4bccc'),'ambre':('8a4a0c','f8bc3c'),'brun':('40200e','9a5c2c'),'violet':('4c2c80','a880ec'),'or':('a06a10','ffe060'),'mort':('8cb0b0','d8f4ec'),'braise':('b82a0a','ffb830')}
c_=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4))
TEINTES={ # ciel (rampe), anneau (rampe) : le peuple se lit a la couleur
 'ase':('nuit','laine'),'vane':('sapin','mousse2'),'geant':('nuit','pierre2'),'mort':('prune','aile2'),'homme':('basalte','terre2'),'feu':('lave','basalte'),'norne':('abime','laine'),'bete':('nuit','pierre2'),'mer':('abime','bois2')}
R.update(mousse2=hx('060a08 14241a 24402a 3c6038 5c844a 88ac68 c4d89c'),pierre2=hx('06080e 141c28 243040 3a4a5c 58697a 8294a0 bcccd0'),aile2=hx('08060e 1c142a 30244a 4a3a6a 6a5890 9484b8 ccc0e0'),bois2=hx('080608 1e1410 36241a 523824 725034 987048 c8a070'))
PORTRAITS={}
def portrait(i,teinte='ase',**k):
    def d(f): PORTRAITS[i]=(f,teinte,k);return f
    return d
# ---------------------------------------------------------------- outils de taille
def poly(s,P): return s.masque(P,False)
def facette(s,P,r,ton,cont=0):
    """un plan franc, sans degrade : la marque du ciseau"""
    m=poly(s,P);s.pose(m,r,np.full(SH,float(ton)),cont);return m
def fente(s,P,r,ton=1,ep=1):
    """entaille d'un pixel"""
    s.ligne(P,R[r][ton] if isinstance(r,str) else r,ep)
def pts(s,L,col):
    for x,y in L: s.px([x],[y],col)
def eclair(s,P):
    """petit eclair a deux tons"""
    fente(s,P,(60,140,220),3);fente(s,P,(220,250,255))
def pencher(s,a,pivot=66):
    """incline la tete : chaque rang glisse d'un nombre entier de pixels. A appeler apres les cheveux, avant l'attribut"""
    for j in range(int(pivot)):
        d=int(round(a*(pivot-j)))
        if d:
            for A in(s.c,s.a): A[j]=np.roll(A[j],d,0);A[j,:d if d>0 else 0]=0;A[j,N+d if d<0 else N:]=0
def disc(s,x,y,r,ra,ton=3.4,cont=1):
    """bosse ronde taillee : clair en haut a gauche, sombre en bas a droite"""
    m=np.hypot(xx-x,yy-y)<r;s.pose(m,ra,ton-1.5*((xx-x)+(yy-y)*1.2)/max(r,1)*.8,cont);return m
def meche(s,a,b,c,w0,w1,r,t=2.7,cont=1): return s.meche(a,b,c,w0,w1,r,t,cont)
def tresse(s,P,w,r,bague=None,fin=True):
    """natte : maillons en chevron le long du chemin P ; bague : rampe du metal au bout"""
    P=[np.array(p,float) for p in P];L=[P[0]]
    for a,b in zip(P,P[1:]):
        n=max(1,int(np.hypot(*(b-a))/1));L+=[a+(b-a)*k/n for k in range(1,n+1)]
    pas=max(3,int(round(w*.5)))
    for i,k in enumerate(range(0,len(L)-1,pas)):
        p=L[k];d=L[min(k+2,len(L)-1)]-L[max(k-2,0)];d=d/(np.hypot(*d)+1e-6);n=np.array([-d[1],d[0]]);w_=w*(1-.22*k/len(L));q=1 if i%2 else -1;g=n[0]*q<0
        o=p+n*q*w_*.5;m=s.masque([p+n*q*w_*.12-d*w_*.42,o-d*w_*.2,o+d*w_*.22,p-n*q*w_*.12+d*w_*.62,p-n*q*w_*.3+d*w_*.5,p-n*q*w_*.22+d*w_*.1])
        s.pose(m,r,(4.2 if g else 2.9)+1.1*(((xx-p[0])*n[0]+(yy-p[1])*n[1])*(-1 if n[0]>0 else 1)/w_*1.6),1)
    e=L[-1]
    if fin: meche(s,e,e+(0,3),e+(0,7),w*.7,1.2,r,3)
    if bague: s.forme([(e[0]-w*.42,e[1]-2.4),(e[0]+w*.42,e[1]-2.4),(e[0]+w*.42,e[1]+1.6),(e[0]-w*.42,e[1]+1.6)],bague,2,lisse=False,amb=2.9);s.px([e[0]-1.6],[e[1]-1.4],R[bague][6])
# ---------------------------------------------------------------- fond
def fond(teinte):
    """ciel froid, puis anneau d'entrelacs sculpte autour de la tete"""
    ci,an=TEINTES[teinte];s=Toile(N,N);s.a[:]=True;d=np.hypot(xx-42,(yy-40))
    s.pose(yy>-1,ci,np.clip(3.5-.045*d+BB*.8,1,4),0)
    coin=d>41;g=bruit(5,2.2,.5,SH);s.pose(coin,an,1.6+.35*g+.4*BB,0)
    R0,a,n=36,3.6,9;th=np.arctan2(yy-40,xx-42)
    s.pose((d>R0-6.2)&(d<R0+6.4),an,np.full(SH,1.),0)
    for bord in(R0-6.6,R0+6.2): m=abs(d-bord)<1;s.pose(m,an,3.2-1.2*np.cos(th-.9),0);m=abs(d-bord-1.3)<.6;s.c[m]=R[an][0]
    k=np.floor(th*n/math.pi+.5).astype(int)
    for passe in(0,1):
        for q in(1,-1):
            r=R0+q*a*np.sin(n*th);e=(d-r)/np.sqrt(1+(a*n*np.cos(n*th)/R0)**2)
            haut=((k%2==0)==(q>0));z=haut if passe else np.ones(SH,bool)
            s.c[(abs(e)<2.5)&z]=R[an][0];m=(abs(e)<1.6)&z;li=(np.cos(th)*(-.6)+np.sin(th)*(-.75));s.pose(m,an,3.7+1.1*li*np.sign(e)+1.0*(abs(e)<.6)-.5*(yy>60),0)
    return s
def finir(b,s,teinte,neige=True,braise=True,graine=3):
    """pose la figure sur le fond : second contour noir, lisere froid a gauche, braise a droite, neige"""
    m=s.a;ep=nd.binary_dilation(m,np.ones((3,3)))&~m;o=b.c.copy();om=np.zeros_like(m);om[3:,3:]=nd.binary_dilation(m)[:-3,:-3]
    o[om]=(o[om]*.5).astype(np.uint8);o[ep]=(4,4,9);c=s.c.astype(float);lum=c.sum(2)
    def bord(dx,dy):
        v=np.pad(m,3)[3+dy:3+dy+N,3+dx:3+dx+N] if False else np.ones(SH,bool)
        Y,X=np.clip(_i+dy,0,N-1),np.clip(_j+dx,0,N-1);dehors=(_j+dx>=N)|(_j+dx<0);return m&~m[Y,X]&~dehors
    vif=lum>95
    dr=bord(3,0)&vif&(xx>42);dr2=bord(2,0)&vif&(xx>42)
    ga=(bord(-2,-1)|bord(-2,0))&vif&(xx<42)
    if braise:
        c[dr]=c[dr]*.45+np.array((255,120,40))*.42;c[dr2]=c[dr2]*.3+np.array((255,170,80))*.68
    c[ga]=c[ga]*.55+np.array((150,226,232))*.45
    o[m]=np.clip(c[m],0,255).astype(np.uint8)
    if neige:
        g=np.random.default_rng(graine)
        for k in range(24):
            x,y,z=g.random(3);x,y=int(x*N),int(y*N)
            if 20<x<62 and 16<y<70: continue
            o[y:y+1+(z>.72),x:x+1+(z>.72)]=(226,240,246) if z>.45 else (140,170,190)
    return o
def rendu(i,clos=False):
    f,t,k=PORTRAITS[i];k=dict(k);s=Toile(N,N);b=fond(t)
    s.fond=b # un portrait peut peindre derriere la tete avec s.fond
    f(s,clos);return finir(b,s,t,**k)
# ---------------------------------------------------------------- yeux, dessines a la main (oeil gauche ; le droit est en miroir, reflet garde a gauche)
# k noir  l paupiere claire  d creux  w blanc  W blanc a l'ombre  i iris fonce  I iris clair  K pupille  h reflet
YEUX={
'dur':"""
kkkkkkk..
.kkkkkkkk
.kWhKIwk.
..WiKIWd.
..ddddd..""",
'noble':"""
..kkkkk..
.kkkkkkk.
kwWhKIwk.
.wWiKIwd.
...iIi...
..ddddd..""",
'vif':"""
..kkkkkk.
.kkkkkkkk
kwwhKIwwk
.wwiKIww.
..wiIiw..
..ddddd..""",
'las':"""
..llllll.
.lkkkkkkk
kkkkkkkk.
.WWhKIWd.
..WiIiW..
.d.....d.
..ddddd..""",
'mince':"""
k.lllll..
.kkkkkkkk
..WhKIWk.
...ddddd.""",
'f':"""
k..kkkkk.
.kkkkkkkk
.kwhKIwwk
..wiKIww.
..wiIIw..
....ddd..""",
'f_grand':"""
...kkkk..
.kkkkkkk.
kkkkkkkkk
.wwhKIwwk
..wKKIww.
..wiIIw..
....ddd..""",
'f_dur':"""
k.lkkkkk.
.kkkkkkkk
..whKIwwk
..wiKIw..
...ddddd.""",
'f_las':"""
...lllll.
k.lkkkkk.
.kkkkkkkk
.kwhKIwwk
..wiIIw..
...ddddd.""",
'clos':"""
.........
...lllll.
.lllllll.
k.lllllkk
.kkkkkkk.
..dddd...""",
'p':"""
.kkkk.
kwKIwk
.wiIw.
..dd..""",
'p_las':"""
.llll.
kkkkkk
.WKIW.
.dddd.""",
'p_clos':"""
......
.llll.
kkkkkk
..dd.."""}
def oeil(s,x,y,art,q,peau,iris,regard=0):
    """x,y : centre ; q=-1 oeil gauche de l'image, 1 oeil droit"""
    L=YEUX[art].strip('\n').split('\n');w=max(map(len,L));P=R[peau];i,I=IRIS[iris];pal=dict(k=P[0],l=P[5],d=P[2],w=(240,240,236),W=(176,188,200),i=c_(i),I=c_(I),K=(8,8,14),h=(255,255,255))
    y0=int(round(y))-(3 if len(L)>5 and art!='f' or art=='f_grand' else 2);x0=int(round(x))-w//2
    for j,l in enumerate(L):
        l=l.ljust(w,'.')
        if q>0: l=l[::-1].replace('IKh','hKI').replace('IKi','iKI')
        if regard and 'K' in l: # l'iris glisse d'un pixel
            v=[a for a,c in enumerate(l) if c in 'wWhKIi'];z=l[v[0]:v[-1]+1]
            if regard<0 and z[0] in 'wW': z=z[1:]+'W'
            elif regard>0 and z[-1] in 'wW': z='w'+z[:-1]
            l=l[:v[0]]+z+l[v[-1]+1:]
        for a,ch in enumerate(l):
            if ch!='.': s.px([x0+a],[y0+j],pal[ch])
# ---------------------------------------------------------------- visage
NEZ={'droit':(1,0,1),'casse':(1.25,1.4,1),'long':(.95,0,1.22),'large':(1.5,0,1),'fin':(.8,0,1),'crochu':(1.1,0,1.25),'f':(.72,0,.92),'f_long':(.76,0,1.05),'f_court':(.74,0,.82)}
def visage(s,cx,cy,peau='tanne',sexe='m',fo=(1,1,1,1,1),age=0,yeux='dur',iris='bleu',so='chatain',nez='droit',bouche='ferme',tour=0.,k=1.,froid=0,clos=False,borgne=0,levres=None,sourcils=True,cou=True,front=0,regard=0,ec=0,arc=0,ep=1.,doux=False):
    """fo : front, pommettes, machoire, menton, longueur ; age 0 jeune, 1 mur, 1.5 femme durcie, 2 vieux ; tour : -1..1 tete un peu tournee.
    pour que deux visages ne se ressemblent jamais : regard -1/1 (yeux de cote), ec ecart des yeux, arc hauteur du sourcil,
    ep epaisseur du sourcil, front colere (>0) ou inquietude (<0), doux=True pour les beaux jeunes hommes ; voir aussi pencher()
    rend les reperes (bouche, menton, echelle) dont se servent barbe() et les accessoires"""
    f=sexe=='f';F,Po,Ma,Me,Lo=fo
    if f: Ma,Me=Ma*.86,Me*.72
    def T(P,z=0): # z : saillie, pour tourner la tete
        o=[]
        for u,v in P: v=v*(Lo if v>0 else 1);u=u+tour*(3.2*max(0,1-(u/17)**2)+z);o.append((cx+u*k,cy+v*k))
        return o
    mi=lambda P:[(-u,v) for u,v in P]
    H=[(-10*F,-20),(-15*F,-15),(-17*F,-7),(-17*Po,3),(-15.5*Po,9),(-13*Ma,17),(-7.5*Me,24),(-3.4*Me,26)]
    H=H+[(-u,v) for u,v in H][::-1]
    if cou: facette(s,[(cx-9*k,cy+12*k),(cx+9*k,cy+12*k),(cx+11*k,cy+36*k),(cx-11*k,cy+36*k)],peau,3 if f else 2.2,1);f and facette(s,[(cx-9*k,cy+20*k),(cx+9*k,cy+16*k),(cx+9*k,cy+29*k),(cx,cy+31*k),(cx-6*k,cy+28*k)],peau,2);facette(s,[(cx-7*k,cy+27*k),(cx-3*k,cy+30*k),(cx-4*k,cy+36*k),(cx-8*k,cy+36*k)],peau,4 if f else 3.4)
    for q in(-1,1): # oreilles
        facette(s,T([(q*16*Po,-4),(q*20*Po,-5),(q*20*Po,3),(q*16.5*Po,8)]),peau,3.4 if q<0 else 2.4,1)
    base=poly(s,T(H));t=np.full(SH,4.);milieu=cx+k*(tour*3.2+1);t[xx>milieu]=3.5 if f or doux else 3.
    def P(p,g,d,z=0): t[poly(s,T(p,z))]=g;t[poly(s,T(mi(p),z))]=d
    e=0 if f else 1;v=age
    if f or doux: t[poly(s,T([(-13*F,-19),(5,-20),(3,-9),(-11,-8)]))]=5
    else: P([(-13*F,-19),(-1,-20),(-1,-9),(-11,-8)],5,4)
    P([(-18*F,-14),(-13*F,-16),(-12.4,-5),(-18,1)],3.4 if f else 3,2.4 if f else 2)
    if f:
        P([(-13,-4),(-3,-4),(-3,2),(-6,4),(-12,3)],3.7,3.2)
        P([(-16*Po,3),(-10,5),(-4,5),(-5,9),(-11,11),(-15*Po,8)],5,4)
        P([(-16*Po,9),(-11,12),(-8,19),(-12*Ma,19)],3.2,2.4)
        P([(-13*Ma,17),(-9,19),(-5,24),(-8*Me,25)],3,2.2)
    else:
        P([(-14.5,-6),(-2,-6),(-2,3),(-6,5),(-13,4)],*((3.6,3) if doux else (2.4,2) if v else (3,2.5)))
        P([(-16.6*Po,2),(-12,5.4),(-4.6,4.6),(-5.6,8.6),(-11,10),(-16*Po,7)],5.2,3.8)
        P([(-16*Po,7.6),(-10,10.6),(-6.4,10),(-8,19),(-12.6*Ma,18)],*((3.9,2.8) if doux else (3,2) if v else (3.6,2.6)))
        P([(-14*Ma,14),(-10,19),(-6,24),(-9,25)],*((3,2.3) if doux else (2.4,1.6)))
    P([(-4.4*Me,20.4),(0,19.6),(0,25.6),(-3.4*Me,25)],5,4)
    s.pose(base,peau,t,1)
    # rides et peau tannee
    if v>=1 and not f:
        for q in(-1,1): fente(s,T([(q*4.6,10),(q*8,14),(q*8.6,18)]),peau,2);fente(s,T([(q*12.5,3),(q*15.5,5)]),peau,2)
        fente(s,T([(-7,-12),(-2,-11.4),(3,-12),(7,-11.6)]),peau,3)
    if v>=1 and f: # femme mure : sillons, cerne, pommette et machoire plus seches
        for q in(-1,1): fente(s,T([(q*5,10.4),(q*7.4,14)]),peau,3);v>1 and (fente(s,T([(q*4,4.4),(q*8,5.4),(q*11,4)]),peau,3),fente(s,T([(q*13.4,8),(q*10.6,12),(q*10,16)]),peau,2),fente(s,T([(q*13,2),(q*15.4,3.4)]),peau,2))
        v>1 and fente(s,T([(-6,-12.6),(0,-12),(6,-12.6)]),peau,3)
    if v>=2:
        fente(s,T([(-9,-15.4),(-3,-14.6),(4,-15.4),(9,-14.8)]),peau,3)
        for q in(-1,1): fente(s,T([(q*3.6,4),(q*7,5.6),(q*11,4)]),peau,2);fente(s,T([(q*14,-1),(q*16.4,-3)]),peau,2);fente(s,T([(q*11,12),(q*11.6,17)]),peau,2)
    if not f: # coups de ciseau
        for a,b in((-12,-13),(-9.5,-10),(-13,8),(-10.4,9)): pts(s,T([(a,b)]),R[peau][4])
    # nez : trois plans
    nw,nx,nl=NEZ[nez];b=11*nl if nl<1.1 else 12.4;w=4.6*nw
    if f:
        facette(s,T([(-1.4*nw,-5),(1,-5),(1.2,b-2),(-1.6*nw,b-2)],1.6*0),peau,5);facette(s,T([(1,-4),(2.4,-4),(2.6,b-3),(1.2,b-2)]),peau,3)
        facette(s,T([(-w*.8,b-2),(-1,b-4),(1.4,b-4),(w*.8,b-2),(1.4,b),(-1.4,b)],tour),peau,4.2);pts(s,T([(-1.4,b-3.4)],tour),R[peau][6]);pts(s,T([(-w*.72,b-.6),(w*.55,b-.6)],tour),R[peau][1]);fente(s,T([(-1,b+.2),(1.2,b+.2)],tour),peau,2)
    else:
        X=lambda P:[(u+(nx if -3<v_<5 else 0),v_) for u,v_ in P]
        facette(s,T(X([(2,-5),(3.4*nw,-2),(3.6*nw,3),(w+1,b-3),(w,b),(1,b)]),tour),peau,2.6 if doux else 2)
        facette(s,T(X([(-2.2*nw,-6),(1.4*nw,-6),(1.6*nw,0),(1.8*nw,b-2),(-2.4*nw,b-2),(-2.6*nw,2)]),tour),peau,5.4)
        facette(s,T([(-w-1,b-3),(-2.4*nw,b-5),(-2,b),(-w,b)],tour),peau,4);facette(s,T([(-2,b-3),(2,b-3),(2.4,b),(0,b+1),(-2.4,b)],tour),peau,4.6)
        (fente(s,T([(-w*.7,b),(w*.7,b)],tour),peau,2),pts(s,T([(-w*.6,b),(w*.5,b)],tour),R[peau][0])) if doux else fente(s,T([(-w,b),(-1.4,b+.4),(1.6,b+.4),(w,b)],tour),peau,0);pts(s,T([(-1.6*nw,b-4)],tour),R[peau][6])
        if nx: fente(s,T([(-1.6,1.6),(1.4,-.2)],tour+nx*.4),peau,3);
        if nez=='crochu': pts(s,T([(-1.4,0),(-.4,0)],tour),R[peau][6])
    # yeux
    if clos: ya='clos' if k>.75 else 'p_clos'
    else: ya=yeux
    for q in(-1,1):
        if borgne==q: continue
        a=T([(q*((7.4 if not f else 7.6)+ec),0)])[0];oeil(s,a[0]+(.5 if q>0 else 0),a[1],ya,q,peau,iris,regard)
    # sourcils
    if sourcils:
        for q in(-1,1):
            g=4 if q<0 else 3
            if f: L=[(q*2.8,-5.2+front),(q*8.6,-7.6-arc),(q*13.6,-5-front*.4),(q*8,-6.2)];fente(s,T([L[0],L[1]]),so,2);fente(s,T([L[1],L[2]]),so,2);fente(s,T([(q*4.6,-6.8+front*.6-arc*.6),(q*8,-8.4-arc)]),so,3) if k>.75 and ep>.8 else 0
            else: facette(s,T([(q*1.8,-2.8+front),(q*2.4,-2.8-3*ep+front),(q*8.4,-4.6-3.8*ep-arc),(q*15.4,-5.2-2*ep-front*.6),(q*15,-4),(q*8,-4.6-arc)]),so,g,1);k>.75 and ep>.8 and [fente(s,T([(q*u,-4.8-abs(u-4)*.12),(q*(u+1.4),-7.2)]),so,5 if q<0 else 4) for u in(4,7.6,11)]
        if not f and v: [fente(s,T([(q*1.2,-8.6),(q*.9,-5.6)]),peau,1) for q in(-1,1)]
    # bouche
    by=16.4;lv=levres or ('levre' if f else peau)
    if f:
        R.setdefault('levre',hx('1c0a10 5c1c28 8c2e36 b84a4a d46e64 f09c8c ffd0c0'))
        d={'ferme':(0,0),'sourire':(-1.2,0),'triste':(1,0),'dure':(.4,0)}.get(bouche,(0,0))[0]
        facette(s,T([(-5,by+d),(-1.6,by-2),(0,by-1.3),(1.6,by-2),(5,by+d),(0,by+.6)]),lv,3);facette(s,T([(-4,by+.6),(4,by+.6),(2,by+3),(-2,by+3)]),lv,4);fente(s,T([(-5,by+d),(-2,by+.2),(2,by+.2),(5,by+d)]),lv,1);pts(s,T([(-1.4,by+1.6)]),R[lv][5]);fente(s,T([(-2,by+4),(2,by+4)]),peau,3)
    else:
        B={'ferme':[(-6,16.8),(-2,16),(2,16),(6,16.8)],'dure':[(-6.4,18),(-2,16),(2,16),(6.4,18)],'narquois':[(-4.4,17),(2.6,17),(5.6,15.8),(7.4,14)],'douce':[(-6,15.6),(-2,16.6),(2,16.6),(6,15.6)]}[bouche]
        fente(s,T(B),peau,0);facette(s,T([(-4,17.6),(4,17.6),(2.4,19.6),(-2.4,19.6)]),peau,4.4);fente(s,T([(-3,20.4),(3,20.4)]),peau,2);doux or fente(s,T([(-.6,12.6),(-.6,14)]),peau,3)
    return dict(cx=cx+k*tour*3,cy=cy,k=k,by=cy+by*Lo*k,me=cy+26*Lo*k,ma=13*Ma*k,T=T,peau=peau)
def cicatrice(s,cx,cy,P,peau='tanne'):
    fente(s,[(cx+a,cy+b) for a,b in P],peau,1);fente(s,[(cx+a-1,cy+b) for a,b in P],peau,6)
# ---------------------------------------------------------------- barbes et cheveux
def moustache(s,q,r,l=11,h=6,w=5):
    x,y,k=q['cx'],q['by'],q['k'];[meche(s,(x+e*.4*k,y-3.4*k),(x+e*l*.6*k,y-4*k),(x+e*l*k,y+h*k),w*k,1.2,r,3.4 if e<0 else 2.9) for e in(1,-1)]
def barbe(s,q,r,st='large',bague='argent'):
    """st : rase, courte, large, longue, tresses (deux nattes), natte (une seule), flammes"""
    x,y,me,k=q['cx'],q['by'],q['me'],q['k'];T=q['T'];d=me-y;ma=q['ma']
    if st=='rase':
        m=(((xx-x)/(ma*1.06))**2+((yy-y-1)/(d+2))**2<1)&(yy>y-5*k)&(np.hypot((xx-x)/1.6,yy-y)>3.4*k);P=np.array(R[q['peau']]);M=m&(s.c==P[2]).all(2)|m&(s.c==P[3]).all(2)|m&(s.c==P[4]).all(2)|m&(s.c==P[5]).all(2);s.c[M]=(s.c[M]*.72+np.array(R[r][2])*.28).astype(np.uint8);return
    lg={'courte':5,'large':13,'longue':26,'tresses':12,'natte':10,'flammes':18}[st]*k
    n=7
    for rang in(0,1):
        for i in sorted(range(n-rang),key=lambda i:-abs(i-(n-1-rang)/2)):
            u=(i-(n-1-rang)/2)/((n-1)/2);bx=x+u*ma*1.12;b=y-(3.5-7*abs(u)**1.0*(-1))*0-7*k*abs(u)**1.6+rang*3.4*k
            ex=x+u*ma*(.62 if st!='large' else .92);ey=me+lg*(1-.5*abs(u)**1.4)-rang*4*k
            meche(s,(bx,b),(bx+u*3.4*k,(b+ey)/2),(ex,ey),6.6*k,1.6,r,(3 if u<=0 else 2.5)+.3*rang)
    if st in('tresses','natte'):
        for e in((-1,1) if st=='tresses' else (0,)): tresse(s,[(x+e*6*k,me+1),(x+e*7*k,me+17*k)],7.6*k,r,bague)
    m=np.hypot((xx-x)/1.7,yy-y-1*k)<2.5*k;s.pose(m,r,np.full(SH,1.),0);facette(s,[(x-3.4*k,y+.4*k),(x+3.4*k,y+.4*k),(x+2*k,y+2.4*k),(x-2*k,y+2.4*k)],q['peau'],3.4)
    moustache(s,q,r)
def cheveux_dos(s,cx,cy,r,l=44,w=21,t=2.3,droit=False):
    """masse derriere la tete, jusqu'a cy+l"""
    s.forme([(cx-w,cy+l*.7),(cx-w-1,cy-4),(cx-14,cy-23),(cx,cy-27),(cx+14,cy-23),(cx+w+1,cy-4),(cx+w,cy+l*.7)],r,9,amb=1.2,force=2)
    for q in(-1,1):
        for i in range(5): o=0 if droit else 3*(-1)**i;meche(s,(cx+q*(9+2.4*i),cy-18+3*i),(cx+q*(w+3+i*.5+o*.4),cy+4+2*i),(cx+q*(w-4+1.8*i+o),cy+l*(1-.08*(i%2))),7.4,2,r,(t+.4 if q<0 else t-.1)-.05*i)
def cheveux(s,cx,cy,r,st='milieu',t=3.):
    """st : milieu (raie), arriere (tires en arriere), herisse, court, bandeau (raie basse des femmes), couronne (natte autour), cote"""
    def p(a,b,c,w0,w1,d=0): meche(s,(cx+a[0],cy+a[1]),(cx+b[0],cy+b[1]),(cx+c[0],cy+c[1]),w0,w1,r,t+d)
    if st=='milieu':
        for i in(2,1,0):
            for q in(1,-1): p((q*.6,-24),(q*(14-i),-24+i),(q*(18.4-i*.8),-3+7*i),8,2.2,.25*(q<0)-.25*i)
    elif st=='bandeau':
        for i in(2,1,0):
            for q in(1,-1): p((q*.4,-22),(q*(15-1.4*i),-21+i),(q*(18.6-.4*i),2+7*i),9-i,3,.3*(q<0)-.25*i)
    elif st=='arriere':
        for u in(-1,1,-.72,.72,-.45,.45,-.2,.2,0): p((u*16,-11-6*(1-u*u)),(u*17,-22-3*(1-u*u)),(u*6,-28),6.4,3,-.3*u)
        for q in(-1,1): p((q*16,-10),(q*19,-3),(q*18,6),4,1.4,0)
    elif st=='court':
        for u in(-1,1,-.7,.7,-.4,.4,-.1,.2): p((u*6-1,-26+2*u*u),(u*17,-25+5*u*u),(u*17.4+1,-11+4*abs(u)),7,1.8,-.3*u)
    elif st=='herisse':
        for u in(-1,1,-.76,.76,-.5,.5,-.25,.25,0): p((u*13,-15+4*u*u),(u*18,-24+6*u*u),(u*24,-32+16*u*u),7.6,1.2,-.3*u)
        for u in(-.9,-.5,-.1,.3,.8): p((u*8,-22),(u*14,-19),(u*16,-9+3*abs(u)),5.4,1.2,.2-.3*u)
    elif st=='cote':
        for i in(1,0): p((-5,-24),(10,-25),(18.6,-4+8*i),9,2,-.2*i);p((-5,-24),(-14,-24),(-18.4,-2+8*i),8,2,.3-.2*i)
        p((-6,-24),(5,-20),(16.6,-9),7,1.6,.4)
    elif st=='couronne':
        for q in(1,-1): p((q*.4,-20),(q*13,-20),(q*17.6,0),8,2.4,.3*(q<0))
        L=[(cx+18.6*math.cos(a),cy-8-18*math.sin(a)) for a in np.linspace(math.pi+.15,-.15,25)];tresse(s,L,8.4,r,None,False)
def pendantes(s,cx,cy,r,y0=6,y1=44,x=19,w=8.6,bague='argent'):
    """deux longues nattes devant les epaules"""
    for q in(-1,1): tresse(s,[(cx+q*(x-1),cy+y0),(cx+q*(x+1.4),cy+(y0+y1)*.5),(cx+q*(x-1),cy+y1)],w,r,bague)
# ---------------------------------------------------------------- vetements, bijoux
def epaules(s,r='laine',y=62,fourrure=None,larg=39,col=None):
    """manteau de laine a plis francs ; fourrure : rampe d'un col de peau"""
    m=s.masque([(42-larg,86),(42-larg+3,y+11),(42-larg+14,y+4),(32,y),(52,y),(42+larg-14,y+4),(42+larg-3,y+11),(42+larg,86)],False);s.pose(m,r,3.3-1.1*(xx>42)-.03*(yy-y)+.25*bruit(6,.3,.3,SH),1)
    for q in(-1,1):
        for a,b in((11,14),(18,23),(25,32)): fente(s,[(42+q*a,y+3+a*.18),(42+q*b,86)],r,1);fente(s,[(42+q*a-1,y+4+a*.18),(42+q*b-1,86)],r,5 if q<0 else 3)
    if col: facette(s,[(31,y-1),(53,y-1),(46,y+15),(38,y+15)],col,3,1)
    if fourrure:
        for rang in(0,1):
            for i in range(11-rang):
                u=(i-(10-rang)/2)/5;meche(s,(42+u*31,y+1+7*u*u-2+rang*4),(42+u*36,y+7+7*u*u+rang*4),(42+u*36+1,y+13+8*u*u+rang*5),7.4,1.6,fourrure,(3.1 if u<0 else 2.5)+.25*rang)
def fibule(s,x,y,r='argent',k=1.):
    """fibule ronde a cabochon"""
    disc(s,x,y,4.6*k,r,3.6);disc(s,x,y,1.9*k,'sang',4);pts(s,[(x-2.6*k,y-2.6*k)],R[r][6]);[pts(s,[(x+a*k,y+b*k)],R[r][1]) for a,b in((0,-3.4),(3,0),(0,3),(-3.4,0))]
def ovales(s,y=74,r='argent',perles=('sang','orpur','banquise'),x=17):
    """les deux fibules ovales des femmes et leur rang de perles"""
    n=7
    for i in range(n): u=i/(n-1)*2-1;disc(s,42+u*(x-4),y+5-4*u*u,2.1,perles[i%len(perles)],4.4)
    for q in(-1,1):
        X=42+q*x;m=((xx-X)/4.4)**2+((yy-y)/5.8)**2<1;s.pose(m,r,3.8-1.4*((xx-X)/4.4+(yy-y)/5.8)*.7,1);pts(s,[(X,y-3),(X-2,y),(X+1.6,y),(X,y+2.6)],R[r][1]);pts(s,[(X-2,y-3),(X,y-.6)],R[r][6])
def torque(s,y,r='argent',l=12):
    m=(np.hypot((xx-42)/l,(yy-y)/7)<1)&(np.hypot((xx-42)/(l-3.2),(yy-y+1)/5)>1)&(yy>y-1);s.pose(m,r,3.4+1.3*((xx+yy).astype(int)%3==0)-.8*(xx>42),1)
def bandeau_metal(s,cx,cy,r='argent',gemme=None,y=-15,h=4,w=17.6):
    """cercle de front"""
    m=(abs(xx-cx)<w)&(abs(yy-(cy+y-2.2*(1-((xx-cx)/w)**2)))<h/2);s.pose(m,r,4.2-1.6*(xx>cx+2)-.9*((yy-(cy+y-2.2*(1-((xx-cx)/w)**2)))>.6),1)
    [pts(s,[(cx+a,cy+y-2.2*(1-(a/w)**2)-.4)],R[r][1]) for a in(-13,-9,-5,5,9,13)]
    if gemme: s.forme([(cx,cy+y-6),(cx+3.4,cy+y-2),(cx,cy+y+3),(cx-3.4,cy+y-2)],gemme,3,lisse=False,amb=2.9);pts(s,[(cx-1,cy+y-3)],R[gemme][6])
def hampe(s,x,y0,y1=86,r='bois2',w=1.6):
    m=(abs(xx-x)<w)&(yy>y0)&(yy<y1);s.pose(m,r,4.4-1.3*(xx-x+w)/w,1)
def main(s,x,y,peau='tanne',q=1):
    """poing ferme sur une hampe, vu de face"""
    s.forme([(x-5,y-5),(x+4,y-6),(x+6,y+4),(x+2,y+7),(x-5,y+5)],peau,5,lisse=False,amb=2.2)
    for i in range(4): s.forme(capsule((x-3.4*q,y-4.4+i*3),(x+3.4*q,y-4.8+i*3),1.5,1.5),peau,2,amb=2.8,cont=3)
def halo(o,x,y,rx,ry,col,k):
    """lueur tramee posee sur ce qui est deja peint (s ou s.fond)"""
    d=np.clip(1-np.hypot((xx-x)/rx,(yy-y)/ry),0,1);n=np.floor(d*5+BB*.8+.3).clip(0,5)/5*k;o.c=np.clip(o.c+n[...,None]*np.array(col)*(.35+o.c/255*1.3),0,255).astype(np.uint8)
