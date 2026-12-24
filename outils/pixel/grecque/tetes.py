"""TETES GRECQUES : boite a outils des portraits grecs (168x168 pixels, dessines a la main par formes).

Le style, en cinq regles
  1. Un fond de coupe attique : disque de terre cuite, liseres, frise de meandres (fond(v, 'noires'|'rouges'|'blanc'|'mer'|'vin')).
     'noires' = figures noires (fond orange), 'rouges' = figures rouges (fond noir), 'blanc' = lecythe a fond blanc.
  2. Un visage de statue : front et nez sur une seule ligne, paupieres nettes, bouche calme. Trois vues :
     profil(...), visage(..., vue=1) trois quarts, visage(..., vue=0) face (reservee a la Gorgone et a Dionysos, comme sur les vases).
  3. Contour fin et brun, modele lisse a huit tons, jamais de rides creusees ni de traits lourds (c'est le nordique).
  4. Cheveux en masses : boucles en S (meche, criniere, toupet), longues ondes (onde, masse), bandeau, laurier, diademe.
  5. Lin plisse et bronze ; un seul attribut bien lisible par personnage.

Repere : tout est en pixels de l'image finale. v.T=(ox,oy,k,angle) place un repere local (celui du visage a pour
origine l'oreille en profil, le milieu des yeux sinon). La figure regarde a gauche, la lumiere vient du visage ;
retourne=1 la fait regarder a droite.

Exemple complet (a mettre dans un fichier du dossier, voir dieux.py)
    from tetes import *
    def jason(v):
        fond(v,'noires')
        buste(v,'chlamyde','rouge')                  # epaules et tissu
        v.T=(96,80,1,0)                              # repere de la tete ; pour couvrir le cou, appeler buste apres
        nuque(v,'blond')                             # cheveux de derriere
        profil(v,'hale',iris='vert',cheveux='blond') # visage, yeux, oreille
        toupet(v,'blond')                            # boucles de devant
        laurier(v,'laurier')
        v.T=None ; lance(v,20)                       # attribut, en pixels de l'image
    if __name__=='__main__': sortir({'jason':(jason,0)})   # nom : (fonction, retourne)
sortir() ecrit avatars/<id>.webp et clins/<id>.webp (yeux fermes, seulement les pixels qui changent).
"""
import os,sys,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fin'))
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
import px
from px import Toile,R,hx,capsule
px.Z=1.;px.QZ=1
Q='1e0d0a'
R.update({k:hx(Q+' '+c) for k,c in {
# peaux : contour puis huit tons
'ivoire':'70322c a4584a cc8468 e4a888 f2c6a4 fadcc0 fff0da fffcf0',
'rosee':'702a2a a64c44 d0785e e8a07e f6c09c ffd8b8 ffecd4 fffaec',
'hale':'4e1e18 7a3424 a24e32 c46e46 dc9060 eeb282 fad2a4 ffecc8',
'bronzee':'3c1612 602618 863c22 a85832 c67a4a dc9c68 eebe8c fce0b4',
'doree':'5a2410 8c4418 b8682a d88c40 eeae5c fccc80 ffe4a8 fff6d8',
'lune':'403248 685470 8e7a90 b2a0ac d0c2c4 e6dcd6 f6f0e8 ffffff',
'gorgone':'2c3a30 48604a 6a8662 90a87c b4c69a d2dcb8 eaf0d6 fcffee',
'argile':'4a2216 6e3820 94542e b47440 cc9458 e0b478 f0d09c fcecc8',
'cendre':'3a2a2a 5e4640 846658 a88a74 c6aa90 dcc6ac eee0c8 fcf6e4'}.items()})
R.update({k:hx(Q+' '+c) for k,c in {
'blond':'6a3410 9c5a18 cc8826 ecb440 fcd870 fff4b4','roux2':'4c160c 7c2a12 ac481c d46e2a f09c48 ffcc84','chatain':'2e140c 4e2414 74391e 9c562c c67c46 eaac70',
'jais':'1c1420 2c2234 42364e 5e5070 847a98 b4acc4','neige':'5a5a72 8284a0 aaaec2 ced2da eceee8 ffffff','gris':'34343e 52525e 767680 9c9ca2 c4c4c2 e8e6dc','bleunuit':'101c30 1a3048 284c68 3c708c 64a0b4 a4d4d8',
'lin2':'7a5e58 a88c80 ceb8a4 e8d8c0 f8f0dc ffffff','safran':'7a3408 a85a0c d48418 f0ac30 fccc60 ffeca8','pourpre':'3a0c30 5e1648 862660 ac4080 cc6ca0 eca8c8','mer2':'0c2a3c 144658 20687a 38929c 68bcb8 b0e4d4','carmin':'4a0a10 741418 a42422 cc4030 e86c4c fca484','azur':'16264e 223e78 345ca4 5284c8 84b0e0 c4e0f8','olive':'20280c 38441a 566428 7c8a3a a8b05a d8d890','ombre':'141018 201a26 302838 443a4e 60546a 8c8094',
'laurier':'143018 22501e 3a762a 60a03c 94c65c d4ec98','orr':'5c2c0c 8e5010 c07c18 e8ac30 fcd860 fffac0','bronze2':'3e1c0c 663410 925418 bc7c28 e0aa48 fcdc88','argentt':'343a50 565e78 808aa0 aab2c0 d4d8da ffffff','bois2':'32160c 502612 743c1c 985828 bc7c40 dca86c','grenat':'3c0610 660c1a 961c28 c23838 e46858 ffb098','raisin2':'280c38 44185c 662c84 8c4cac b47cd0 e0b8f0','ivoir2':'5c4030 8c6c50 bc9c78 dcc4a0 f4e6c8 fffcec','vigne':'1c3414 30541c 4c7c28 74a43c a8cc64 e0f0a4','ecaille':'103420 1a5034 28744a 44a064 80cc84 c8f0b0','feu':'8a1408 c8320c f06818 ff9c2c ffd05c fffbd0','lion2':'5a2c0e 86481a b26c28 d49440 ecbc68 fce4a4','taureau':'240f0c 3c1a14 5a2a1e 7c402c a4603e d08e60','roche':'2c2630 443c46 625860 847a7c aaa098 d4ccbc','terre2':'34180e 562a16 7c4222 a26234 c68a50 e8b880'}.items()})
PEAUX='ivoire rosee hale bronzee doree lune gorgone argile cendre'.split();FIN={}
for _k in PEAUX: _a=np.array(R[_k],float);FIN[_k]=[tuple(int(x) for x in q) for q in [_a[0]]+[_a[1+i//2] if i%2==0 else (_a[1+i//2]+_a[2+i//2])/2 for i in range(15)]]
IRIS={'or':('5a2c08','c88420','ffe080'),'bleu':('123060','3c78c4','a8dcfc'),'gris':('2c3c4c','7c98ac','e0f0f4'),'vert':('123c24','3c9058','b0ecA0'),'brun':('2c1008','74401c','d0904c'),'violet':('301450','7c48b0','d8b0f8'),'mer':('083c4c','20949c','a4f4e4'),'braise':('5c0c04','d4400c','ffc048'),'blanc':('b8b4b4','dcdcd8','ffffff')}
C1=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4))
W=168;YY,XX=np.mgrid[0:W,0:W];XX=XX+.5;YY=YY+.5
class Vase(Toile):
    """toile de 168 pixels ; T : repere local (ox,oy,echelle,angle en radians)"""
    def __init__(s,ferme=0): super().__init__(W,W);s.T=None;s.ferme=ferme;s.f_=None
    def M(s,pts):
        P=np.array(pts,float).reshape(-1,2)
        if s.T is None: return P
        ox,oy,k,a=s.T;c,d=math.cos(a)*k,math.sin(a)*k;return np.stack([ox+P[:,0]*c-P[:,1]*d,oy+P[:,0]*d+P[:,1]*c],1)
    def k(s): return 1 if s.T is None else s.T[2]
    def loc(s):
        """coordonnees locales de chaque pixel"""
        if s.T is None: return XX,YY
        ox,oy,k,a=s.T;X,Y=(XX-ox)/k,(YY-oy)/k;c,d=math.cos(a),math.sin(a);return X*c+Y*d,-X*d+Y*c
    def m(s,pts,lisse=True): return s.masque(s.M(pts),lisse)
    def ell(s,x,y,a,b,r=0): X,Y=s.loc();X=X-x;Y=Y-y;c,d=math.cos(r),math.sin(r);return ((X*c+Y*d)/a)**2+((Y*c-X*d)/b)**2<1
    def pose(s,m,r,ton,cont=1,ombre=1):
        if r in PEAUX if isinstance(r,str) else 0: r,ton=FIN[r],np.asarray(ton)*2-1
        rr=np.array(R[r] if isinstance(r,str) else r,np.uint8);n=len(rr)-1
        if not m.any(): return
        if cont and ombre:
            for d,f in((3,.9),(2,.86),(1,.8)): e=np.zeros_like(m);e[d:,d//2+1:]=m[:-d,:-(d//2+1)];e&=~m&s.a;s.c[e]=(s.c[e]*[f,f*.96,f*.96]).astype(np.uint8)
        if cont: e=nd.binary_dilation(m)&~m;s.c[e]=rr[0] if cont==1 else rr[1];s.a|=e
        t=np.clip(np.rint(np.broadcast_to(ton,m.shape)),1,n).astype(int);s.c[m]=rr[t[m]];s.a|=m
    def f(s,pts,r,ray=10,lisse=True,cont=1,amb=2.2,force=3.8,grain=0,m=None,ombre=1):
        """forme modelee"""
        if m is None: m=s.m(pts,lisse)
        s.pose(m,r,s.vol(m,ray*s.k(),amb=amb,force=force),cont,ombre);return m
    def d(s,x,y,q,r,amb=2.2,cont=1,b=None): m=s.ell(x,y,q,b or q);s.pose(m,r,s.vol(m,q*s.k(),amb=amb),cont);return m
    def courbe(s,pts,n=60):
        P=s.M(pts)
        if len(P)<3: return np.linspace(P[0],P[-1],n)
        P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
        for i in range(1,len(P)-2):
            A,B,C,D=P[i-1:i+3];t=np.linspace(0,1,max(4,n//(len(P)-3)),False)[:,None];o.append(.5*(2*B+(C-A)*t+(2*A-5*B+4*C-D)*t*t+(3*B-A-3*C+D)*t**3))
        return np.vstack(o+[P[-2:-1]])
    def r(s,pts,w0,w1,r,base=3.2,cont=1,brins=0,ventre=.3,bout=.25,ombre=1):
        """ruban le long d'une courbe : meche, feuille, serpent, pli ; brins : nombre de sillons"""
        k=s.k();w0*=k;w1*=k;P=s.courbe(pts);T=np.linspace(0,1,len(P));D=np.gradient(P,axis=0);N=np.stack([-D[:,1],D[:,0]],1)/(np.hypot(D[:,0],D[:,1])+1e-6)[:,None]
        w=w0+(w1-w0)*T+ventre*w0*np.sin(math.pi*T);w=np.maximum(w,.8)[:,None];m=s.masque(np.concatenate([P+N*w/2,(P-N*w/2)[::-1]]),False)
        if not m.any(): return m
        yy,xx=np.nonzero(m);X=np.stack([xx+.5,yy+.5],1);j=((X[:,None]-P[None])**2).sum(2).argmin(1);n=N[j];u=((X-P[j])*n).sum(1)/(w[j,0]/2+.3);lx=-.62*n[:,0]-.72*n[:,1]
        t=base+1.5*u*lx+.9*(1-u*u)+.7*np.sin(math.pi*np.minimum(1,T[j]*1.15))-bout*4*np.clip(T[j]-.6,0,1)
        if brins: t=t-1.1*(np.cos(u*math.pi*(brins+1)/1.02+(brins%2)*math.pi)>.62)*(abs(u)<.86)
        o=np.zeros(m.shape);o[yy,xx]=t;s.pose(m,r,o,cont,ombre);return m
    def l(s,pts,col,ep=1.,lisse=True):
        """trait fin de couleur fixe"""
        P=s.courbe(pts) if lisse else s.M(pts);k=4;im=Image.new('L',(W*k,W*k));e=ep*k;d=ImageDraw.Draw(im);d.line([tuple(p*k) for p in P],fill=255,width=max(1,int(round(e))),joint='curve');m=np.asarray(im).reshape(W,k,W,k).mean((1,3))>(118 if ep>1.2 else 88);s.c[m]=C1(col) if isinstance(col,str) else col;s.a|=m;return m
    def ton(s,m,r,dt):
        if r in PEAUX: r=FIN[r];dt=np.asarray(dt)*2
        else: r=R[r]
        rr=np.array(r,int);c=s.c.astype(int);n=len(rr)-1;i=np.full(m.shape,-1);dt=np.broadcast_to(dt,m.shape)
        for q in range(1,n+1): i[(c==rr[q]).all(2)]=q
        z=m&(i>0);s.c[z]=rr[np.clip(np.rint(i+dt),1,n).astype(int)[z]]
    def pli(s,pts,r,ep=1.2,f=1.4):
        """creux avec son bord clair"""
        P=s.courbe(pts);im=Image.new('L',(W,W));ImageDraw.Draw(im).line([tuple(p) for p in P],fill=255,width=max(1,int(round(ep))));m=np.asarray(im)>0;s.ton(np.roll(m,-1,1)&~m,r,.9);s.ton(m,r,-f)
# ---- fond de coupe
CLE=["#######.","#.....#.","#.###.#.","#.#...#.","###.####"]
def fond(v,st='noires',lueur=None):
    X,Y=XX-84,YY-84;d=np.hypot(X,Y);a=np.arctan2(Y,X);B=((np.floor(YY).astype(int)%2*2+np.floor(XX).astype(int)%2)*1.);B=np.array([0,2,3,1])[B.astype(int)]/4-.375
    cl={'noires':(hx('7a2c14 943a18 b04c20 c8622c dc7c3c ec9a54'),C1('1a0e0c'),C1('5a2010')),'rouges':(hx('100a0c 180e10 221416 2e1a1a 3c2220 4c2c26'),C1('d06c30'),C1('6a2c18')),'mer':(hx('0a2230 0e3040 144254 1c586a 2a7280 448f98'),C1('f0c890'),C1('b07c4c')),'vin':(hx('260810 380c18 501424 6a1e30 84303c a0484c'),C1('f0b060'),C1('a8582c')),'blanc':(hx('a88c68 c0a47c d4bc94 e4d0ac f0e2c4 faf2dc'),C1('6a2a16'),C1('a8683c'))}[st]
    r=np.array(cl[0]);n=nd.gaussian_filter(np.random.default_rng(3).random((W,W)),2.4);n=(n-n.mean())/n.std()
    t=4.6-np.hypot(X+16,Y+18)/19+.18*n+B*.9;v.c[:]=r[np.clip(np.rint(t),0,5).astype(int)];v.a[:]=True
    band=np.array(cl[0])[1 if st in('noires','blanc') else 0];q=d>66;v.c[q]=band if st!='blanc' else r[2]
    N=26;u=((a/(2*math.pi)*N)%1*8).astype(int);w=((79-d)/2).astype(int);k=np.array([[c=='#' for c in l] for l in CLE]);z=(d<79)&(d>69);v.c[z&k[np.clip(w,0,4),u]]=cl[1]
    for x,y in((65.2,66.4),(81.2,82.6)): v.c[(d>x)&(d<y)]=cl[1]
    v.c[d>=84]=cl[1] if st in('noires','blanc') else C1('0c0808')
    if lueur: halo(v,68,66,58,lueur,.5)
def halo(v,x,y,q,col,f=.6):
    """lueur tramee en quatre paliers"""
    d=np.hypot(XX-x,YY-y)/q;B=np.array([[0,.5],[.75,.25]])[YY.astype(int)%2,XX.astype(int)%2];a=np.floor(np.clip(1-d,0,1)*4+B)/4*f;v.c[:]=(v.c*(1-a[...,None])+np.array(col)*a[...,None]).astype(np.uint8)
# ---- modele du visage : taches de lumiere douces
def taches(v,L):
    X,Y=v.loc();t=np.zeros((W,W))
    for x,y,a,b,r,f in L: c,d=math.cos(r),math.sin(r);U,V=X-x,Y-y;t+=f*np.exp(-(((U*c+V*d)/a)**2+((V*c-U*d)/b)**2))
    return t
def lisser(t,m,n):
    """demi-tons nets, sans pixels isoles : le passage d'un ton a l'autre reste doux comme sur un marbre peint"""
    t=nd.gaussian_filter(np.where(m,t,0),1.1)/np.maximum(nd.gaussian_filter(m*1.,1.1),.05);q=np.clip(np.rint(t*2),2,2*n).astype(np.uint8);f=nd.median_filter(np.where(m,q,0),3);return np.where(m&(f>0),f,q)/2
def fard(v,e,f): v.c[e]=(v.c[e]*(1-f)+np.array([228,80,74])*f).astype(np.uint8)
def iris_(v,x,y,a,b,col,m,vide=0):
    c=[C1(q) for q in IRIS[col]];e=v.ell(x,y,a,b)&m;v.c[e]=c[1];X,Y=v.loc();v.c[e&(Y<y-b*.25)]=c[0];v.c[e&~v.ell(x,y,a-.9,b-.9)]=c[0];v.c[e&(Y>y+b*.3)&v.ell(x,y,a-.6,b-.5)]=c[2]
    if not vide: v.c[v.ell(x,y+.1,a*.46,b*.5)&m]=C1('140a0c');v.c[v.ell(x-a*.45,y-b*.42,1.05,1.05)&m]=(255,255,255)
def cou(v,p,vue,w=0,l=0):
    """cou et haut de poitrine, derriere la machoire"""
    P={2:[(-25-w,36),(-25-w,56),(-34-w,74),(-60,88),(-60,110),(60,110),(56,88),(30+w,74),(20+w,54),(20+w,10),(-20,10)],1:[(-13-w,34),(-14-w,54),(-24-w,66),(-50,78),(-50,110),(60,110),(56,78),(30+w,66),(23+w,52),(22+w,14)],0:[(-17-w,30),(-17-w,52),(-26-w,64),(-52,76),(-52,110),(52,110),(52,76),(26+w,64),(17+w,52),(17+w,30)]}[vue]
    m=v.m(P);X,Y=v.loc()
    if vue==2: t=5.6+taches(v,[(-14,42,34,12,-.35,-3.6),(18,50,12,40,0,-1.6),(-22,66,9,9,0,.7),(-40,84,20,8,-.4,.9)])
    else: t=5.8+taches(v,[(0,40,30,15,0,-3.4),(19,52,10,30,0,-1.6),(-10-4*vue,64,7,10,0,.6),(-30,80,20,8,0,.8)])
    v.pose(m,p,lisser(t,m,8),1);s=[[(4,34),(-8,56),(-20,72)],[(14,34),(2,56),(-6,68)],[(9,40),(5,58),(2,67)]][2-vue if vue else 2];v.pli(s,p,1,.8)
    if vue==0: v.pli([(-9,40),(-5,58),(-2,67)],p,1,.6)
    v.pli([(-46,86),(-28,77),(-16,76)] if vue==2 else [(-34,76),(-18,72),(-8,74)],p,1,.8);v.pli([(6,78),(26,80),(44,88)] if vue==2 else [(6,74),(18,72),(36,78)],p,1,.8);return m
# ---- profil a gauche, origine : trou de l'oreille
def profil(v,p='hale',iris='or',cheveux='chatain',nez=(0,0),front=0,menton=0,levres=1.,oeil=1.,sourcil=0,masc=1,age=0,maigre=0,joue=0,epais=1.,rouge='carmin',cou_=1,larg=0,vide=0,lourd=0):
    """nez=(longueur,busque) ; sourcil>0 severe ; epais : sourcils ; joue : fard ; lourd : paupiere"""
    nl,nb=nez;mt=menton+(1.5 if masc else -1)
    if cou_: cou(v,p,2,larg if larg or masc else -4)
    P=[(-37,-34),(-42-front,-23),(-43.6-front*.6,-12),(-43.6,-6),(-45.2-nb,0),(-48.6-nb*1.4,8),(-52.4-nl,14.5),(-51.4-nl,17.8),(-45.6,19.8),(-46.2,23),(-48.2-.6*levres,26.2),(-45.6,29),(-47.4-.8*levres,32.4),(-43.6,36),(-46-mt,41),(-43-mt,47),(-35,49.6),(-20,44+masc),(-6,34+2*masc),(0,16),(8,6),(16,-10),(10,-34),(-14,-44)]
    m=v.m(P);X,Y=v.loc();ds=nd.distance_transform_edt(m)/v.k()
    av=np.exp(-(ds/3.2)**2)*(X<-30)*(Y<44)
    t=5.7+.9*av+taches(v,[(-33,-20,10,9,0,1.2),(-36,-1,9,7,0,-1.3),(-27,12,8,6,-.4,1.5),(-15,26,14,9,.7,-1.2-maigre),(-3,18,10,30,0,-1.5),(-20,45,24,5,-.3,-2.4),(-8,-6,9,14,0,-.8),(-41,41,4,4,0,1.1),(-41,35.5,4,2,0,-1.5),(-40.5,22,3,4,0,-.5),(-44,8,2.6,9,-.2,-.9)])
    if masc: t+=taches(v,[(-34,-9,11,2.6,0,1),(-22,36,10,6,.5,-.5)])
    if age: t+=taches(v,[(-26,8,6,2,.4,-1),(-32,24,2,7,.4,-1.2),(-18,20,5,8,.4,-.8)])
    v.pose(m,p,lisser(t,m,8),1,1);pc=np.array(R[p])
    if joue: [fard(v,v.ell(-24,15,9*z,5.4*z,-.3)&m,.11*joue) for z in(1,.62)]
    # aile du nez
    v.c[v.ell(-46.4,18.4,2.3,1.05,-.2)]=pc[1];v.l([(-41.4,12.6),(-39.8,15.6),(-41,19)],pc[3]);e=v.ell(-44.3,14.8,2.4,2.4)&m;v.c[e]=pc[7]
    # bouche
    L=np.array(R[rouge],float);mix=lambda a,b,q:tuple((L[a]*q+pc[b]*(1-q)).astype(int));q=.75 if not masc else .42
    v.c[v.m([(-48.4,25.4),(-44,24.6),(-34,28.6),(-46,29.4)])&m]=mix(3,3,q);v.c[v.m([(-47.6,30),(-34.4,29),(-39,33.4),(-46.6,34.2)])&m]=mix(4,5,q);v.c[v.ell(-45,31.4,1.9,1)&m]=mix(6,8,q*.7);v.l([(-46.6,28.8),(-41,28.4),(-33.4,28.4+(-.6 if not masc else .2))],mix(1,1,.4))
    if age: v.l([(-40,19),(-34.5,23),(-32.6,28)],pc[3]);v.l([(-20,-2),(-16,-3.4)],pc[3]);v.l([(-20,2),(-15.6,3)],pc[3]);v.l([(-38,-21),(-28,-21.6)],pc[4])
    # oeil
    o=oeil;yy=0;K=C1('1a0c0e');zone=v.m([(-39,yy-4.6*o),(-33,yy-4.8*o),(-26,yy-1),(-22.6,yy+2),(-28,yy+4),(-37.6,yy+4.4*o)])
    v.ton(v.ell(-31,yy-5.4,10,3.2,.12)&m,p,-1)
    if v.ferme: v.ton(zone,p,-.6);v.l([(-39,yy+2.4),(-32,yy+4.6),(-22,yy+2.6)],K,1.6);v.l([(-38,yy-3.6),(-30,yy-3),(-22,yy+1)],pc[3])
    else:
        v.c[zone]=C1('fffaf0');v.c[zone&(Y<yy-2.6)]=C1('c8b4ac');v.c[zone&(X>-26.4)]=C1('dcc4b8')
        iris_(v,-35.6,yy+.1,3.1,4.5*o,iris,zone,vide)
        v.l([(-40.6,yy-3.2*o),(-36,yy-5.4*o),(-29,yy-3.6*o),(-20.4,yy+2)],K,2.1);v.l([(-37.6,yy+4.8*o),(-30,yy+4.8),(-22.6,yy+2.6)],pc[2] if masc else K);v.l([(-38.4,yy-8*o),(-31,yy-8*o+lourd),(-22.6,yy-2.6)],pc[3])
        if not masc: v.l([(-21.6,yy+1.6),(-17,yy-.8)],K,1.2);v.l([(-40,yy-3),(-42,yy-4.4)],K)
    h=R[cheveux];s=sourcil;v.r([(-42.4,-9.4+s*1.6),(-33,-13.4+s*.5),(-19.6,-8.6-s*.6)],2.6*epais*(1 if masc else .72),.8,cheveux,2.3,0)
    if s>.8: v.l([(-40.6,-14),(-41,-10)],pc[4])
    if cou_!=2: oreille(v,p,0,6)
def oreille(v,p,x,y,k=1.):
    m=v.f([(x-4*k,y-9*k),(x+1*k,y-12*k),(x+6*k,y-9*k),(x+5.4*k,y-1*k),(x+1*k,y+6*k),(x-3*k,y+9*k),(x-4.6*k,y+4*k)],p,4,amb=3.4,force=3.6);pc=R[p];v.l([(x-1.4*k,y-7.6*k),(x+3*k,y-7*k),(x+2.4*k,y-1*k),(x-.6*k,y+2.6*k)],pc[2]);v.l([(x-3*k,y-2.4*k),(x-.8*k,y-2*k),(x-1.4*k,y+1.4*k)],pc[3])
# ---- trois quarts (vue=1) et face (vue=0), origine : entre les yeux
def visage(v,p='ivoire',iris='bleu',cheveux='blond',vue=1.,masc=0,oeil=1.,levres=1.,larg=0,menton=0,nez=1.,sourcil=0,epais=1.,joue=1,age=0,maigre=0,sourire=0,rouge='carmin',cou_=1,vide=0,lourd=0,lueur=None):
    q=vue;L=lambda a,b:tuple(np.array(a,float)*q+np.array(b,float)*(1-q));mc=masc;g=larg
    if cou_: cou(v,p,1 if q>.4 else 0,3 if mc else -3)
    P=[L((-24,-26),(-25,-27)),L((-28.4-g*.5,-11),(-29.4-g,-10)),L((-26.4,-1),(-29.4-g,0)),L((-28.4-g,9),(-28.6-g,10)),L((-25.4-g,20),(-25-g-mc,21)),L((-21.6-mc,31),(-19.4-2*mc-g*.5,32.6)),L((-15.4-mc,40+menton),(-9.6-1.6*mc,41+menton)),L((-6,43.4+menton+mc),(0,43+menton+mc)),L((5+mc,41+menton+mc),(9.6+1.6*mc,41+menton)),L((19+mc,32.4+mc),(19.4+2*mc+g*.5,32.6)),L((26+mc+g*.5,20+mc),(25+g+mc,21)),L((30,6),(28.6+g,10)),L((32,-10),(29.4+g,-10)),L((26,-32),(25,-27)),L((0,-42),(0,-40))]
    m=v.m(P);X,Y=v.loc();cx=-9*q
    t=5.8+taches(v,[(cx-4,-20,15,13,0,1),(cx-1,-6,4,9,0,.7),(26+3*q,8,9,34,.05,-2.2),(14,-1,11,7,0,-1.1),(-19*q-14*(1-q),-1,8,7,0,-1.1),(17-1*q,13,8,5,-.4,.8),(L((-22,0),(-16,0))[0],12,6,5,.4,.8),(cx+3,43,16,5,0,-1.8),(cx-1,38,5,4,0,1.2),(cx,35.5,7,2,0,-1.3),(15,27,9,8,.5,-1-maigre),(-20*q-18*(1-q),25,5,8,-.4,-.5-maigre)])
    # nez : arete claire, joue du nez a l'ombre
    nx=lambda y:L((-9.5-.32*max(0,y+4),0),(0,0))[0]
    R0=np.array([(L((-8.6,-10),(-3.4,-10))),(L((-10.6,0),(-3.2,0))),(L((-13.6,9),(-3.8,9))),(L((-16.4,14.6),(-4.4,14.4))),(L((-14.6,18.4),(-3,18.6))),(L((-8,18),(4,18.4))),(L((-7,12),(3.8,10))),(L((-4.6,0),(3,0))),(L((-2.6,-10),(3.6,-10)))])
    rm=v.m(R0);t[rm]+=1.25
    t+=taches(v,[(L((-3,6),(5.4,6))[0],6,2.6*nez,8,0,-1.7)])
    if mc: t+=taches(v,[(cx,-10,22,2.4,0,.8),(17,35,8,5,.5,-.7)])
    if age: t+=taches(v,[(6,24,2,7,-.4,-1.2),(-22*q-12*(1-q),24,2,6,.4,-1),(12,8,7,1.6,0,-.9),(-19,8,5,1.6,0,-.8)])
    v.pose(m,p,lisser(t,m,8),1);pc=np.array(R[p])
    if joue:
        for x,a in((L((18,0),(18,0))[0],7.6),(L((-22,0),(-18,0))[0],L((4.6,0),(7,0))[0])): [fard(v,v.ell(x,14.5,a*z,4.4*z)&m,.1*joue) for z in(1,.62)]
    # nez : bord fin, ailes, narines
    if q>.4: v.l([(-9.4,-8),(-11,0),(-13.8,9),(-16.8,14.6),(-15.8,17.4),(-13.4,18.4)],pc[4]);v.l([(-16.8,15.4),(-15.8,17.6),(-13.2,18.6)],pc[2]);v.l([(-5.4,12.6),(-3.2,15.4),(-4.4,18.4),(-7,18.6)],pc[3]);v.c[v.ell(-9.4,18.8,2,1)]=pc[1];v.c[v.ell(-15.4,15,1.3,1.5)]=pc[8]
    else:
        for e in(-1,1): v.l([(e*5.4,12.6),(e*7,15.6),(e*5.6,18.2),(e*3.4,18)],pc[3]);v.c[v.ell(e*3.4,18.8,1.7,.9)]=pc[1]
        v.c[v.ell(-1,14.6,1.3,1.6)]=pc[8];v.l([(-3,19.4),(0,20.4),(3,19.4)],pc[3])
    # bouche
    G=np.array(R[rouge],float);mix=lambda a,b,k:tuple((G[a]*k+pc[b]*(1-k)).astype(int));k=.8 if not mc else .42;w=levres;s=sourire;c=L((-11.4,0),(0,0))[0];g0=L((-19.4,0),(-9.8*w,0))[0];g1=L((.6*w,0),(9.8*w,0))[0]
    v.c[v.m([(g0+1,28.4-s),(c-3.4,24.8),(c,25.8),(c+3,24.8),(g1-1,28.2-s),(c,29.6)])]=mix(3,3,k);v.c[v.m([(g0+2.4,29),(c,29.4),(g1-2.4,28.8),(c+4,33.8),(c-3.4,34)])]=mix(4,5,k);v.c[v.ell(c-1.8,31,2.4,1)]=mix(6,8,k*.75);v.l([(g0,28.2-s*1.2),(c-3,28.6),(c,29.2),(c+3,28.6),(g1,28-s*1.2)],mix(1,1,.4));v.l([(c-3.4,36),(c+3,36)],pc[3] if mc else pc[4])
    if age: v.l([(2,19),(6,24),(6.4,29)],pc[3]);v.l([(-20,20),(-23,25)] if q>.4 else [(-7,19),(-12,24),(-12.6,29)],pc[3],lisse=False);v.l([(cx-9,-21),(cx,-22),(cx+12,-21)],pc[4])
    # yeux
    lourd+=.6;K=C1('1a0c0e')
    for near in(1,0):
        if near: a,b,h,i,ir=L((2.6,0),(6.4,0))[0],L((18.6,0),(20.8,0))[0],4.2*oeil,L((9.6,0),(13.,0))[0],4.
        else: a,b,h,i,ir=L((-14.6,0),(-6.4,0))[0],L((-25,0),(-20.8,0))[0],4.1*oeil,L((-20,0),(-13.,0))[0],L((3.3,0),(4,0))[0]
        d=b-a;sg=1 if d>0 else -1;z=v.m([(a,2.6),(a+d*.28,-h*.75),(a+d*.55,-h),(a+d*.85,-h*.55),(b,-.4),(a+d*.8,3.),(a+d*.45,4.*oeil)])&m
        v.ton(v.ell(a+d*.5,-h-1.4,abs(d)*.5,2.6)&m,p,-1)
        if v.ferme: v.ton(z,p,-.6);v.l([(a,2.6),(a+d*.45,5),(b+sg,1.6)],K,1.7);v.l([(a+d*.1,-h+1),(a+d*.55,-h),(b,-2.4)],pc[3]);
        else:
            v.c[z]=C1('fffaf0');v.c[z&(Y<-h*.45)]=C1('c4b0ac');v.c[z&(np.abs(X-b)<abs(d)*.16)]=C1('dcc4b8')
            if lueur: v.c[z]=C1(lueur[1]);v.c[v.ell(i,0,ir,h)&z]=C1(lueur[0]);v.c[v.ell(i,0,1,h*.8)&z]=C1('3c0c04')
            else: iris_(v,i,-.1,ir,4.6*oeil,iris,z,vide)
            v.l([(a-sg*.6,2.4),(a+d*.28,-h*.85),(a+d*.55,-h-.6),(a+d*.85,-h*.7),(b+sg*1.2,-1)],K,2.2);v.l([(a+d*.2,3.8),(a+d*.5,4.7*oeil),(a+d*.95,1)],pc[2] if mc else pc[1]);v.l([(a+d*.12,-h-1.6),(a+d*.55,-h-3.2+lourd),(b,-h*.8)],pc[3])
            if not mc: v.l([(b,-.8),(b+sg*3.4,-3)],K,1.3)
        s_=sourcil;xa,xb=a-sg*1.2,b+sg*1.6;v.r([(xa,-10.6-(0 if mc else 1.7)+s_*1.8),(xa+(xb-xa)*.55,-14.4+s_*.3-(0 if mc else .8)),(xb,-9.6-s_*.6)],2.8*epais*(1 if mc else .7),.8,cheveux,2.3,0)
    if cou_!=2 and q>.4: oreille(v,p,31,6,.95)
# ---- cheveux et barbes
def boucle(v,x,y,q,r,sens=1,amb=2.2):
    """boucle en coquille, comme sur les kouroi"""
    m=v.d(x,y,q,r,amb,3);a=np.linspace(0,3.3*math.pi,40);R_=q*(.72-.6*a/a[-1]);b=sens*a+.6
    if q>=3.4: v.pli(list(zip(x+R_*np.cos(b),y+R_*np.sin(b))),r,1,1.9)
    v.ton(v.ell(x-q*.42,y-q*.46,q*.34,q*.26),r,1)
def rang(v,pts,n,q,r,sens=1,amb=2.2,q1=None):
    """rangee de petites meches en crochet le long d'une courbe"""
    T=v.T;P=v.courbe(pts);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];v.T=None;k=1 if T is None else T[2]
    for i in range(n):
        u=i/max(1,n-1)*L[-1];x,y=np.interp(u,L,P[:,0]),np.interp(u,L,P[:,1]);h=q*k;meche(v,(x-.5*h,y-1.5*h),(x,y+h),1.5*h,r,3.1+.25*(i%2),sens if i%2 else -sens)
    v.T=T
def meche(v,a,b,w,r,base=3.2,sens=1,brins=1):
    """boucle en S : part de la racine a, ondule et s'enroule en crochet a la pointe b"""
    a,b=np.array(a,float),np.array(b,float);d=b-a;l=np.hypot(*d);d/=l;n=np.array([-d[1],d[0]])*sens;c=min(w*.62,l*.34)
    v.r([a,a+d*l*.28+n*c*.5,a+d*l*.62-n*c*.45,b-n*c*.5,b+d*c*.5+n*c*.15,b+n*c*.95+d*c*.1],w,w*.22,r,base,3,brins+(w>9.5),ventre=.35,bout=.16)
def criniere(v,K,B,w,r,etages=((.52,1.),(.2,.7),(.0,.4)),base=2.7,vrille=.28,jour=(-.6,-.8)):
    """masses de boucles en S qui rayonnent de l'epi K vers les bords B, de l'exterieur vers l'interieur :
    clair sur le dessus, profond entre les meches"""
    K=np.array(K,float);J=np.array(jour)/np.hypot(*jour)
    for e,(f0,f1) in enumerate(etages):
        S=B if e==0 else [((np.array(B[i])+np.array(B[(i+1)%len(B)]))/2) for i in range(0,len(B)-1,1+(e>1))]
        L=[]
        for i,p in enumerate(S):
            d=np.array(p,float)-K;h=vrille*(e%2*2-1)*(1 if K[0] or d[0]<0 else -1)*(-1 if not K[0] else 1);c,z=math.cos(h),math.sin(h);q=np.array([d[0]*c-d[1]*z,d[0]*z+d[1]*c]);u=d/np.hypot(*d);L.append((u@J,i,K+q*f0,K+d*f1))
        for g,i,a,b in sorted(L,key=lambda t:t[0]): meche(v,a,b,w*(1-.08*e)*(1+.12*math.sin(i*2.3)),r,base+.75*g+.28*e+.18*(i%2),1 if (i//2+e)%2 else -1)
def onde(v,a,b,w,r,amp=4,n=2.,base=3.2,phase=0,w1=None,brins=2,cont=1):
    """longue meche ondulee de a vers b"""
    a,b=np.array(a,float),np.array(b,float);d=b-a;N=np.array([-d[1],d[0]])/np.hypot(*d);T=np.linspace(0,1,11);v.r([a+d*t+N*amp*math.sin(t*n*2*math.pi+phase)*min(1,t*4) for t in T],w,w1 or w*.45,r,base,cont,brins)
def masse(v,pts,r,L,amb=2.6,ray=16,pas=5.2):
    """masse de cheveux peignee : les sillons suivent les courbes interpolees entre L[0] et L[1]"""
    m=v.f(pts,r,ray,amb=amb,force=3.2);A,B=[v.courbe(q,40) for q in L];T=v.T;v.T=None;n=min(len(A),len(B));k=max(2,int(np.hypot(*(A[:n]-B[:n]).T).max()/pas))
    for i in range(1,k):
        u=i/k;P=A[:n]*(1-u)+B[:n]*u;im=Image.new('L',(W,W));ImageDraw.Draw(im).line([tuple(p) for p in P],fill=255);e=(np.asarray(im)>0)&m;v.ton(e,r,-1.5);v.ton(np.roll(e,-1,0)&~e&m,r,.8)
    v.T=T;return m
def barbe(v,r,vue=2,l=0,st='boucles',masc=1):
    """barbe en trois etages de boucles en S ; vue 2 profil, 1 trois quarts, 0 face ; l : longueur en plus ; 'ondes' : longues meches"""
    on=st=='ondes';w=9.4 if not on else 9
    if vue==2:
        v.f([(-43,38),(-46.4,43),(-45,53+l*.8),(-37,59+l*1.1),(-24,54+l*.8),(-9,43),(0,27),(-1,10),(-6,9),(-11,22),(-20,30),(-32,33.6),(-39,34.6)],r,14,amb=1.1,force=1.8)
        E=[[((-2,16),(4,31)),((-6,24),(0,41)),((-13,32),(-8,51+l*.3)),((-20,38),(-17,58+l*.7)),((-27,42),(-26,63+l)),((-34,44),(-36,65+l*1.15)),((-40,42),(-45,59+l))],[((-4,8),(-3,25)),((-8,18),(-7,36)),((-14,27),(-15,44)),((-22,32),(-24,50+l*.4)),((-30,35),(-34,53+l*.5)),((-37,35),(-44,49+l*.4))],[((-12,22),(-15,35)),((-20,29),(-24,41)),((-29,33),(-33,43)),((-37,33.6),(-43,41))]]
    else:
        q=vue;c=-11.4*q;L=lambda a,b:tuple(np.array(a,float)*q+np.array(b,float)*(1-q));m=v.f([L((-25,16),(-27,12)),L((-26,30),(-26,30)),L((-22,46),(-17,48+l)),L((-11,55+l),(0,57+l*1.2)),L((8,50+l),(17,48+l)),L((23,34),(26,30)),L((31,12),(27,12)),L((26,14),(23,18)),L((14,27),(14,27)),L((4,33),(8,35)),(c,35.4),L((-19,33),(-8,35)),L((-23,27),(-14,27))],r,14,amb=1.1,force=1.8)
        E=[[(L((-24,20),(-26,14)),L((-27,36),(-29,31))),(L((-22,30),(-22,28)),L((-24,48+l*.4),(-22,46+l*.4))),(L((-17,36),(-12,36)),L((-17,57+l*.9),(-12,57+l))),(L((-9,40),(0,40)),L((-9,63+l*1.1),(1,64+l*1.2))),(L((0,40),(12,36)),L((2,59+l),(13,57+l))),(L((9,34),(22,28)),L((13,53+l*.5),(23,46+l*.4))),(L((17,26),(26,14)),L((22,42),(29,31))),(L((26,14),(26,14)),L((29,30),(29,31)))],[(L((-22,26),(-22,18)),L((-23,39),(-24,34))),(L((-18,34),(-14,30)),L((-20,48+l*.4),(-16,46+l*.3))),(L((-10,36),(-4,35)),L((-13,52+l*.5),(-4,52+l*.5))),(L((-3,35),(5,35)),L((-4,51+l*.5),(6,51+l*.5))),(L((6,30),(14,30)),L((6,46+l*.3),(16,45+l*.3))),(L((15,22),(22,18)),L((16,37),(24,34))),(L((24,12),(24,12)),L((25,25),(26,24)))],[(L((-17,33),(-9,34)),L((-19,42),(-10,43))),(L((-8,34),(0,35)),L((-9,43),(0,44))),(L((1,31),(9,34)),L((0,41),(10,43)))]]
    for e,X in enumerate(E):
        n=len(X)
        for i in sorted(range(n),key=lambda i:-abs(i-n/2) if vue!=2 else -i if 0 else i):
            a,b=X[i];cl=(i/(n-1) if vue==2 else 1-i/(n-1))
            if on: a_,b_=np.array(a,float),np.array(b,float);d=b_-a_;b_=b_+d*(.22 if e==0 else .1);onde(v,a_,b_,w,r,2.4,1.1,2.5+.45*e+.8*cl,i*.9,3,1,3)
            else: meche(v,a,b,w-.7*e,r,2.4+.4*e+.9*cl+.15*(i%2),1 if (i+e)%2 else -1)
    if vue==2: v.r([(-46.6,23.2),(-41,23),(-33,26),(-30,33),(-33,38)],5,1.6,r,3.9,3,1)
    else:
        for e in(1,-1): v.r([(c+e*.6,23),(c+e*(6 if e>0 else 5),22.6),(c+e*(12 if e>0 else 8+4*(1-q)),27),(c+e*(13 if e>0 else 9+4*(1-q)),35)],4.6,1.6,r,3.7 if e<0 else 3.3,3,1)
def naissante(v,p,m): v.ton(m,p,-1)
def nuque(v,r,st='court',vue=2):
    """cheveux de derriere, avant le visage"""
    if vue==2: v.f([(-34,-40),(-20,-50),(4,-52),(24,-42),(33,-24),(33,-4),(26,12),(14,20),(0,14),(-10,-20)],r,20,amb=2.)
    else: v.f([(-31,-20),(-26,-42),(-6,-54),(18,-50),(34,-32),(38,-8),(35,14),(26,20),(-26,14),(-32,0)],r,20,amb=2.)
    if st=='long':
        for i in range(6): onde(v,(8+4.4*i,0-2*i),(2+9*i,80-5*i),12,r,3.4,1.6,3.3-.22*i,i*.8)
def toupet(v,r,vue=2,q=6.2):
    """chevelure en masses de boucles, du sommet vers le front, les tempes et la nuque ; q : taille des meches"""
    w=q*1.75
    if vue==2:
        v.f([(-40,-27),(-28,-26),(-15,-18),(-8,-7),(4,-9),(9,2),(8,16),(20,20),(33,8),(37,-14),(30,-36),(8,-53),(-20,-52),(-38,-41)],r,18,amb=1.1,force=1.6)
        criniere(v,(8,-38),[(-39,-27),(-31,-25),(-22,-22),(-14,-16),(-8,-8),(-2,-5),(6,-3),(11,8),(14,19),(24,20),(33,12),(38,0),(39,-14),(36,-28),(29,-41),(19,-51),(6,-55),(-8,-55),(-22,-52),(-34,-45),(-41,-36)],w,r)
    elif vue==0:
        v.f([(-34,0),(-30,-16),(-14,-30),(0,-33),(14,-30),(30,-16),(34,0),(39,-14),(33,-38),(12,-53),(-12,-53),(-33,-38),(-39,-14)],r,18,amb=1.1,force=1.6)
        B=[(4,-35),(12,-33),(20,-29),(27,-22),(33,-12),(35,2),(39,8),(42,-6),(41,-22),(34,-38),(23,-49),(9,-56)];criniere(v,(0,-42),B+[(-x,y) for x,y in B[::-1]],w,r)
    else:
        v.f([(-31,-8),(-28,-24),(-12,-32),(8,-31),(22,-22),(28,-6),(31,8),(39,8),(41,-14),(33,-37),(10,-55),(-14,-53),(-31,-36)],r,18,amb=1.1,force=1.6)
        criniere(v,(6,-42),[(-33,-6),(-32,-16),(-28,-24),(-20,-29),(-11,-31),(-2,-31),(7,-30),(16,-26),(24,-18),(29,-6),(32,7),(39,11),(42,-1),(42,-16),(37,-31),(28,-45),(15,-55),(0,-58),(-15,-55),(-27,-46),(-34,-33),(-35,-17)],w,r)
def chignon(v,r,vue=2,noeud=1):
    """cheveux de deesse : raie au milieu, grandes ondes tirees vers un noeud sur la nuque"""
    if vue==2:
        if noeud: v.d(39,1,12,r,2.2);[meche(v,(28+4*i,-9+5*i),(47-3*i,2+5*i),9,r,3.6-.3*i,1 if i%2 else -1) for i in range(3)]
        v.f([(-40,-27),(-37,-39),(-20,-50),(4,-52),(24,-41),(33,-23),(33,-5),(28,7),(16,12),(8,4),(4,-8),(-8,-14),(-22,-20),(-35,-24)],r,16,amb=1.2,force=1.8)
        A=[(-30,-46),(-34,-41),(-37,-36),(-39,-31),(-40,-27)];M=[(2,-50),(-2,-42),(-6,-34),(-11,-26),(-16,-20)];Z=[(33,-16),(31,-9),(28,-2),(23,4),(15,8)]
    else:
        v.f([(-9,-36),(-24,-33),(-31,-17),(-33,0),(-29,0),(-26,-14),(-20,-23),(-9,-30),(8,-28),(20,-18),(27,-4),(30,8),(37,6),(39,-12),(33,-33),(16,-49),(-6,-52),(-22,-44)],r,16,amb=1.2,force=1.8)
        A=[(-10,-50),(-10,-45),(-10,-40),(-10,-36),(-10,-32)];M=[(24,-46),(19,-40),(15,-34),(11,-30),(8,-27)];Z=[(41,-10),(39,-3),(37,3),(34,7),(30,8)]
        for i in(0,1,2): v.r([(-10,-48+7*i),(-21+.6*i,-44+8*i),(-27,-30+7*i),(-30,-18+6*i),(-31.5+.8*i,-2+2*i)],9,4.6,r,3.7-.35*i,3,2)
    for i in range(5):
        a,m,z=[np.array(q[i],float) for q in(A,M,Z)];P=[]
        for t in np.linspace(0,1,13): p=(1-t)**2*a+2*t*(1-t)*(2*m-(a+z)/2)+t*t*z;d=2*(1-t)*(2*m-(a+z)/2-a)+2*t*(z-2*m+(a+z)/2);n=np.array([-d[1],d[0]])/(np.hypot(*d)+1e-6);P.append(p+n*1.7*math.sin(t*4.4*math.pi+i*.35))
        v.r(P,9.4,6,r,(3.9,3.7,3.5,3.4,3.5)[i],3,2,ventre=.12,bout=.22)
# ---- coiffes et parures
def feuille(v,x,y,a,l,r,w=None,base=3.2):
    c,d=math.cos(a),math.sin(a);v.r([(x,y),(x+c*l*.5-d*l*.1,y+d*l*.5+c*l*.1),(x+c*l,y+d*l)],(w or l*.42)*.75,.8,r,base,ventre=1.1,bout=.1);v.ton(v.ell(x+c*l*.5,y+d*l*.5,l*.36,.55,a),r,1)
def bandeau(v,r='orr',vue=2,w=5):
    P={2:[(-41,-25),(-22,-30),(4,-28),(22,-18),(33,-6)],1:[(-29,-20),(-16,-29),(6,-32),(24,-24),(36,-9)],0:[(-30,-18),(-16,-29),(0,-32),(16,-29),(30,-18)]}[vue];v.r(P,w,w,r,3.4,ventre=0,bout=.1);return P
def laurier(v,r='laurier',vue=2,l=15,n=8):
    P=bandeau(v,'olive' if r!='orr' else r,vue,2.4);T=v.T;C=v.courbe(P);v.T=None
    for i in range(n-1,-1,-1):
        u=(i+.4)/n;j=int(u*(len(C)-2));p=C[j];d=C[j+1]-C[j];a=math.atan2(d[1],d[0])+math.pi
        for e in(-1,1): feuille(v,p[0],p[1],a+e*.62,l*(1-.2*u)*(1 if e>0 else .92)*(1 if T is None else T[2]),r,base=3.5 if e>0 else 2.9)
    v.T=T
def diademe(v,r='orr',vue=2,h=15,pierre='grenat'):
    """stephane : bandeau d'or qui monte au milieu du front"""
    P={2:[(-42,-23),(-41,-26-h),(-24,-32-h*.9),(0,-31-h*.35),(20,-18),(17,-14),(-2,-24),(-22,-26.5)],1:[(-30,-17),(-28,-28-h*.5),(-12,-33-h),(10,-35-h*.8),(28,-26-h*.2),(35,-10),(24,-23),(6,-31),(-14,-28)],0:[(-31,-15),(-24,-30-h*.4),(0,-33-h),(24,-30-h*.4),(31,-15),(18,-27),(0,-31),(-18,-27)]}[vue];v.f(P,r,7,amb=2.8)
    n=8
    L={2:[(-40,-29),(-22,-32),(0,-28),(13,-19)],1:[(-28,-24),(-12,-33.6),(8,-35.6),(26,-25)],0:[(-27,-23),(-12,-33),(12,-33),(27,-23)]}[vue];v.pli(L,r,1,1.6);T=v.T;C=v.courbe(L);v.T=None
    for i in range(n): p=C[int((i+.5)/n*(len(C)-1))];v.d(p[0],p[1]-h*.33,1.7,pierre if i%2 else 'ivoir2',3.4,0)
    v.T=T
def collier(v,vue=1,r='orr',b=None):
    P={2:[(-31,70),(-14,76),(10,74),(26,64)],1:[(-21,62),(-6,71),(14,69),(27,58)],0:[(-22,60),(-8,69),(8,69),(22,60)]}[vue];T=v.T;C=v.courbe(P);v.T=None
    for i in range(11): p=C[int(i/10*(len(C)-1))];v.d(p[0],p[1],2.5+.6*math.sin(i/10*math.pi),r if not b or i%2 else b,2.9)
    v.T=T
def pendant(v,x,y,r='orr',p='grenat'): v.d(x,y,2,r,3);v.f([(x-2.4,y+3),(x+2.4,y+3),(x+3,y+7),(x,y+10.5),(x-3,y+7)],p,3,amb=3)
# ---- vetements : buste en pixels de l'image
def buste(v,st='chiton',r='lin2',bord='orr',r2=None,cx=92,y=130,l=1.):
    """st : chiton (agrafes, plis en eventail), himation (manteau sur l'epaule), chlamyde (cape agrafee), nu, cuirasse, voile"""
    T=v.T;v.T=(cx,y,l,0)
    def eventail(m,r,c,a0,a1,n,L=70):
        for i in range(n): a=a0+(a1-a0)*(i+.5)/n;x,z=math.cos(a),math.sin(a);v.pli([(c[0]+x*5,c[1]+z*5),(c[0]+x*L*.5+3*math.sin(i*2.1),c[1]+z*L*.5),(c[0]+x*L,c[1]+z*L)],r,1.4 if i%2 else 1,1.6-.4*(i%2))
    ep=[(-66,46),(-64,26),(-52,14),(-34,7),(-24,5)]
    if st in('chiton','himation'):
        m=v.f([(-68,46),(-65,24),(-50,12),(-31,5),(-23,16),(-6,27),(12,26),(27,10),(33,2),(52,10),(68,24),(74,46)],r,16,amb=2.8,force=3.2);eventail(m,r,(-32,5),.62,2.1,7);eventail(m,r,(34,3),1.05,2.5,7);v.pli([(-23,17),(-8,30),(12,29),(26,13)],r,1.2,1.5);v.pli([(-28,18),(-10,36),(14,35),(30,14)],r,1,1)
        for x,z in((-32,8),(33,5)): v.d(x,z,4.6,bord,2.6);v.d(x-.6,z-.6,1.7,bord,4.2,0)
    if st=='himation':
        q=r2 or 'pourpre';m=v.f([(16,46),(20,30),(26,12),(30,0),(44,2),(64,12),(78,28),(80,48)],q,14,amb=2.6)
        for i in range(6): v.pli([(31+3*i,2+1.4*i),(28+6*i,18+2*i),(22+9*i,46)],q,1.3,1.6)
        v.r([(30,0),(25,13),(19,30),(15,46)],3.4,3.4,bord,3.2,0,ventre=0)
    if st=='chlamyde':
        m=v.f([(-68,46),(-64,24),(-50,10),(-28,3),(-20,12),(-4,21),(14,19),(27,4),(40,2),(60,14),(74,28),(78,46)],r,15,amb=2.5);c=(-24,14)
        for i in range(8): a=.12+i*.2;v.pli([(c[0]+8*math.cos(a),c[1]+6*math.sin(a)),(c[0]+38*math.cos(a),c[1]+4+26*math.sin(a)),(c[0]+90*math.cos(a),c[1]+60*math.sin(a))],r,1.5,1.6)
        for i in range(4): v.pli([(-30,14),(-42-3*i,22+3*i),(-60+8*i,46)],r,1.2,1.4)
        v.r([(-27,5),(-18,14),(-3,24),(14,22),(28,7)],6,6,r,3.6,brins=1,ventre=.1);v.d(-25,13,6,bord,2.6);v.d(-25.6,12.4,2.2,'grenat',3.4)
    if st=='cuirasse':
        m=v.f([(-54,46),(-50,26),(-44,10),(-30,4),(-22,14),(-4,24),(12,23),(26,10),(34,2),(48,8),(56,26),(58,46)],r,18,amb=2.4,force=4.4);v.pli([(1,25),(1,46)],r,1,1.4);v.pli([(-42,40),(-22,46),(0,40)],r,1.2,1.6);v.pli([(2,40),(24,46),(46,40)],r,1.2,1.6);v.r([(-29,5),(-20,17),(-3,27),(13,26),(27,11),(33,3)],3.6,3.6,bord,3.4,ventre=0)
        for e in(-1,1):
            c=(-49 if e<0 else 55);[v.r([(c+e*1+4*i*e*-.2,12+i*5),(c+e*8,18+i*6),(c+e*13,30+i*7)],8,6,r2 or 'carmin',3.2-.2*i) for i in range(3)]
            v.r([(e*36+2,6),(e*33+2,20),(e*28+2,30)],9,7,bord,3.2,ventre=0);v.d(e*29+2,29,3,bord,3)
    v.T=T
def epaules(v,p='hale',cx=92,y=130,l=1.):
    """epaules nues d'athlete"""
    T=v.T;v.T=(cx,y,l,0);m=v.m([(-74,50),(-72,28),(-60,12),(-36,3),(-18,0),(20,-2),(42,3),(64,12),(78,30),(80,50)]);t=5.3+taches(v,[(-58,20,14,12,0,1.4),(-26,34,24,12,.1,1.2),(28,34,22,12,-.1,.5),(2,40,3,9,0,-.7),(66,30,16,24,0,-1.8),(-44,34,3,18,.3,-1),(-10,8,40,4,0,-.5)]);v.pose(m,p,lisser(t,m,8),1)
    v.pli([(-48,12),(-28,9),(-8,14)],p,1,1);v.pli([(8,14),(28,8),(50,12)],p,1,1);v.T=T
def voile(v,r,vue=2,bord='orr'):
    """pan de voile pose sur l'arriere de la tete (apres les cheveux)"""
    if vue==2: P=[(-12,-51),(6,-58),(28,-50),(43,-28),(46,0),(52,34),(66,70),(66,100),(22,100),(27,60),(24,30),(20,8),(12,-14),(0,-34)];E=[(-12,-51),(0,-34),(12,-14),(20,8),(24,30),(27,60),(22,96)];L=[[(8,-56),(34,-26),(38,20),(58,90)],[(0,-44),(20,-16),(29,30),(34,90)]]
    else: P=[(-20,-46),(-4,-60),(20,-57),(38,-40),(46,-14),(48,20),(60,60),(66,100),(30,100),(34,60),(35,20),(34,-8),(24,-32),(4,-45)];E=[(-20,-46),(4,-45),(24,-32),(34,-8),(35,20),(34,60),(30,96)];L=[[(6,-59),(38,-30),(44,20),(58,90)],[(10,-46),(32,-20),(38,20),(42,90)]]
    m=v.f(P,r,12,amb=2.6);A,B=L
    for i in range(4): u=(i+.5)/4;v.pli([tuple(np.array(a)*(1-u)+np.array(b)*u) for a,b in zip(A,B)],r,1.4,1.6)
    v.r(E,3.2,3.2,bord,3.4,0,ventre=0)
def casque(v,r='bronze2',cr='carmin',vue=2,orne='orr'):
    """casque corinthien releve sur le front, cimier de crin"""
    if vue==2:
        for i in range(17): u=i/16;a=math.radians(202+u*190);x,y=-2+36*math.cos(a),-24+35*math.sin(a);v.r([(x,y),(x+15*math.cos(a+.08),y+15*math.sin(a+.08)),(x+27*math.cos(a+.3),y+25*math.sin(a+.3))],8.6,5.4,cr,3.7-.9*u,brins=1)
        v.r([(-2+37*math.cos(math.radians(a)),-24+36*math.sin(math.radians(a))) for a in range(200,392,16)],5,5,orne,3.2,ventre=0)
        v.f([(-41,-27),(-40,-42),(-28,-56),(-8,-62),(12,-58),(28,-45),(34,-26),(37,-2),(45,16),(36,20),(24,12),(17,8),(13,-4),(4,-14),(-10,-20),(-26,-24)],r,22,amb=2.3,force=4.8)
        v.f([(-46,-24),(-49,-34),(-42,-41),(-28,-41),(-8,-36),(8,-25),(17,-10),(12,-2),(3,-14),(-10,-21),(-28,-25)],r,7,amb=2.8,force=4.4)
        v.r([(-45,-31),(-28,-34),(-8,-29),(6,-18),(12,-9)],2.4,2,orne,4.2,0,ventre=0);v.d(14,-12,7.4,orne,2.6);a=np.linspace(0,3.2*math.pi,30);v.pli(list(zip(14+(5.6-.5*a)*np.cos(a),-12+(5.6-.5*a)*np.sin(a))),orne,1,1.8)
        for x,y,q in((-30,-49,-.5),(-14,-52,-.2),(2,-48,.2)): v.pli([(x-6,y+4),(x,y-3),(x+7,y+1),(x+3,y+5)],r,1,1.5)
        v.r([(16,8),(26,12),(36,20),(45,16)],3,3,orne,3.6,ventre=0)
    else:
        for i in range(17): u=i/16;a=math.radians(196+u*160);x,y=4+34*math.cos(a),-26+34*math.sin(a);v.r([(x,y),(x+13*math.cos(a+.05),y+15*math.sin(a+.05)),(x+22*math.cos(a+.2),y+23*math.sin(a+.2))],9,5.4,cr,3.8-.9*u,brins=1)
        v.r([(4+34*math.cos(math.radians(a)),-26+35*math.sin(math.radians(a))) for a in range(196,360,14)],5,5,orne,3.2,ventre=0)
        v.f([(-34,-24),(-34,-42),(-20,-58),(4,-63),(26,-54),(38,-34),(41,-10),(38,10),(33,8),(31,-8),(24,-20),(8,-27),(-10,-28),(-26,-22)],r,20,amb=2.3,force=4.8)
        for P in([(-31,-34),(-26,-42),(-17,-41),(-18,-35)],[(-8,-36),(2,-43),(14,-38),(16,-32),(4,-34)]): v.pose(v.m(P),'ombre',1.6,1,0)
        v.r([(-34,-23),(-26,-22),(-10,-28),(8,-27),(24,-20),(31,-8),(34,9)],3.6,3.6,orne,3.6,ventre=0);v.r([(-13,-28),(-14,-40),(-12,-50)],3.4,2.4,orne,3.6,0)
# ---- attributs, en pixels de l'image
def lance(v,x,y=6,r='argentt',b=168): v.f([(x-1.7,y+24),(x+1.7,y+24),(x+1.7,b+4),(x-1.7,b+4)],'bois2',2,False,amb=2.8);v.f([(x,y),(x+5,y+15),(x+2,y+25),(x-2,y+25),(x-5,y+15)],r,5,False,amb=2.6);v.l([(x,y+3),(x,y+24)],R[r][6]);v.r([(x-2.6,y+26),(x+2.6,y+26)],4,4,'orr',3,ventre=0)
def baton(v,x,y=10,r='bois2',w=2.2,b=172,x1=None): x1=x if x1 is None else x1;v.f([(x-w,y),(x+w,y),(x1+w,b),(x1-w,b)],r,w,False,amb=2.8)
def flamme(v,x,y,h=30,w=10):
    halo(v,x,y-h*.45,h*1.2,(255,170,70),.55)
    for a,b,c,r in((0,1,1,2.6),(-.55,.66,.7,3),(.55,.7,.7,3),(0,.66,.62,4.6)): v.r([(x+a*w*.8,y),(x+a*w+w*.35,y-h*b*.45),(x+a*w*.6-w*.25,y-h*b)],w*c,1,'feu',r,1 if r<4 else 0,ventre=1.2,bout=-.2)
def main(v,x,y,p='hale',k=1.):
    """poing de face, ferme sur une hampe"""
    T=v.T;v.T=(x,y,k,0);v.f([(-9,-8),(6,-10),(11,-4),(11,8),(8,13),(-7,13),(-10,6)],p,8,amb=3.4)
    for i in range(4): v.f([(-10,-8+5.2*i),(2,-9+5.2*i),(4,-6+5.2*i),(2,-3.4+5.2*i),(-9,-3+5.2*i)],p,3,amb=4,force=3.6)
    v.f([(3,-9),(9,-10),(11,-5),(4,0),(0,-2)],p,3.4,amb=4);v.T=T
def bras(v,x,y,x1,y1,p='hale',w=11): v.f(capsule((x,y),(x1,y1),w*.55,w*.8),p,9,False,amb=3.6)
def foudre(v,x=22,y=72,k=1.):
    """keraunos : le foudre a deux bouquets des vases"""
    halo(v,x,y,46*k,(255,225,120),.6);T=v.T;v.T=(x,y,k,.12)
    for e in(-1,1):
        for a in(-1,1): v.r([(a*2,e*8),(a*13,e*20),(a*11,e*38),(a*15,e*46)],6,1.4,'orr',3.4)
        z=[(-1,e*8),(5,e*22),(-1,e*24),(6,e*40),(-1,e*42),(0,e*62),(-6,e*36),(0,e*34),(-6,e*20)];v.f(z,'feu',5,False,amb=4)
        v.r([(-7,e*9),(7,e*9)],4,4,'orr',3.4,ventre=0)
    v.f([(-4,-9),(4,-9),(5,0),(4,9),(-4,9),(-5,0)],'orr',5,amb=2.8);v.T=T
def trident(v,x=22,y=14):
    baton(v,x,y+34,'orr',2)
    for e in(-1,1): v.r([(x,y+38),(x+e*11,y+34),(x+e*13,y+20),(x+e*11,y+6)],4.6,3.6,'orr',3.4);v.f([(x+e*11-4.6,y+9),(x+e*11,y-4),(x+e*11+4.6,y+9)],'orr',3,False,amb=3)
    v.f([(x-2,y+36),(x-2,y+6),(x+2,y+6),(x+2,y+36)],'orr',2,False,amb=3);v.f([(x-5,y+7),(x,y-9),(x+5,y+7)],'orr',3,False,amb=3);v.d(x,y+38,4.4,'orr',2.8)
def lyre(v,x=24,y=92,k=1.):
    T=v.T;v.T=(x,y,k,-.08)
    for e in(-1,1): v.r([(e*10,26),(e*21,8),(e*15,-16),(e*13,-32),(e*18,-40)],7,3.6,'ivoir2',3.2)
    v.f([(-20,-28),(20,-28),(20,-23.5),(-20,-23.5)],'orr',3,False,amb=3)
    for e in(-7.5,-4.5,-1.5,1.5,4.5,7.5): v.l([(e,-25),(e*.7,28)],'fff0c8',1,False)
    m=v.f([(-15,18),(0,23),(15,18),(20,32),(13,47),(0,51),(-13,47),(-20,32)],'terre2',15,amb=2.6)
    for q in([(0,24),(0,50)],[(-9,22),(-11,34),(-8,48)],[(9,22),(11,34),(8,48)],[(-19,33),(0,36),(19,33)]): v.pli(q,'terre2',1.2,1.6)
    v.T=T
def arc_(v,x=22,y=84,h=58,r='orr'):
    """arc a double courbure"""
    for e in(-1,1): v.r([(x+3,y),(x-9,y+e*h*.3),(x-10,y+e*h*.62),(x+3,y+e*h*.9),(x+1,y+e*h)],5.6,2.6,r,3.4,ventre=.2)
    v.l([(x+2,y-h),(x+2,y+h)],'fff4d8',1,False);v.r([(x,y-7),(x,y+7)],7,7,'carmin',3.2,ventre=0);[v.pli([(x-4,y+q),(x+4,y+q)],'carmin') for q in(-3,1,5)]
def carquois(v,x=146,y=108):
    for i in range(4): a=-.35+.16*i;X,Y=x+4*i-3,y;v.r([(X,Y),(X+20*math.sin(a+.3),Y-26)],1.8,1.8,'bois2',3,ventre=0);[v.r([(X+20*math.sin(a+.3)*.55,Y-14),(X+20*math.sin(a+.3)*.8+e*4,Y-21),(X+20*math.sin(a+.3)+e*3,Y-29)],4,1,'neige',3.6) for e in(-1,1)]
    v.f([(x-9,y-4),(x+11,y-6),(x+8,y+66),(x-12,y+66)],'bois2',9,False,amb=2.6);v.f([(x-10,y-5),(x+12,y-7),(x+12,y+3),(x-10,y+5)],'orr',4,False,amb=2.8)
def chouette(v,x=26,y=122,k=1.):
    """chouette d'Athena, comme sur les tetradrachmes"""
    T=v.T;v.T=(x,y,k,0);v.f([(-14,-12),(-17,6),(-12,28),(0,40),(12,30),(16,8),(13,-12)],'terre2',14,amb=2.8)
    for j in range(5):
        for i in range(4): v.r([(-8+5.4*i+(j%2)*2,-4+7*j),(-8+5.4*i+(j%2)*2,3+7*j)],4.6,1.6,'ivoir2',3+.3*(j%2),3)
    for e in(-1,1): v.f([(e*9,-9),(e*17,2),(e*17,20),(e*10,36),(e*9,14)],'terre2',7,amb=2.4);v.pli([(e*13,2),(e*14,16),(e*11,30)],'terre2')
    v.f([(-16,-22),(-13,-34),(0,-37),(13,-34),(16,-22),(11,-11),(0,-8),(-11,-11)],'terre2',12,amb=3)
    for e in(-1,1): v.d(e*7,-22,7.4,'ivoir2',3.4);v.d(e*6.4,-22,4.6,'orr',3.6);v.c[v.ell(e*6.4,-22,2.5,2.7)]=C1('140a0c');v.c[v.ell(e*6.4-1,-23.2,1,1)]=(255,255,255)
    v.f([(-2.6,-20),(2.6,-20),(0,-11)],'bronze2',2.4,False,amb=3.4)
    if v.ferme: pass
    v.T=T
def colombe(v,x=28,y=124,k=1.):
    T=v.T;v.T=(x,y,k,0);v.r([(16,14),(26,26),(30,40)],13,8,'neige',3.6,brins=2);v.f([(-10,-14),(-15,0),(-10,18),(6,26),(20,18),(17,4),(6,-8),(3,-18)],'neige',13,amb=3.6);v.f([(-11,-16),(-12,-25),(-4,-31),(4,-27),(4,-15),(-3,-10)],'neige',9,amb=3.8);v.f([(-11,-24),(-19,-20),(-11,-19)],'roux2',3,amb=3.4);v.d(-6,-23,1.8,'ombre',1,0)
    for i in range(4): v.r([(2+2*i,-4+4*i),(12+3*i,4+5*i),(22+3*i,20+5*i)],7,2,'neige',4-.35*i)
    v.T=T
def marteau(v,x=24,y=52):
    baton(v,x,y,'bois2',2.8);v.f([(x-20,y-13),(x+13,y-13),(x+19,y-8),(x+19,y+7),(x+13,y+12),(x-20,y+12),(x-22,y)],'argentt',12,False,amb=2.2,force=4.6);v.pli([(x-13,y-12),(x-13,y+12)],'argentt',1.4);v.f([(x-6,y-14),(x+6,y-14),(x+6,y+13),(x-6,y+13)],'bronze2',5,False,amb=2.8)
def caducee(v,x=24,y=20,sr='ecaille'):
    baton(v,x,y+4,'orr',2.2);pts=lambda e:[(x+e*(11-2.2*i)*(1 if i%2 else -1),y+20+13*i) for i in range(6)]
    for e in(-1,1): v.r([(x+e*3,y+15),(x+e*13,y+20),(x+e*13,y+31),(x,y+41),(x-e*10,y+50),(x-e*9,y+59),(x,y+67),(x+e*7,y+75),(x+e*6,y+83),(x,y+90)],6,3,sr,3.2,brins=0,ventre=.1);v.f([(x+e*4,y+10),(x+e*9,y+12),(x+e*8,y+19),(x+e*1,y+20)],sr,4,amb=3.4);v.d(x+e*5,y+14,1,'feu',4,0)
    for e in(-1,1): [v.r([(x+e*2,y+5+2.4*i),(x+e*10,y-4+4*i),(x+e*(21-3*i),y-7+6*i)],5.4,1.4,'orr',3.6-.3*i) for i in range(3)]
    v.d(x,y+3,5,'orr',2.8)
def epi(v,x,y,a,l=34,r='orr'):
    """epi de ble, pointe en haut"""
    c,d=math.sin(a),-math.cos(a);v.l([(x,y),(x-c*70,y-d*70)],R[r][3],1.8)
    for i in range(6):
        X,Y=x+c*l*i/6,y+d*l*i/6
        for e in(-1,1): feuille(v,X,Y,math.atan2(d,c)+e*.5,11,r,5,3.4)
        for e in(-1,1): v.l([(X,Y),(X+c*18+e*d*-7,Y+d*18+e*c*7)],R[r][5],.8)
    feuille(v,x+c*l,y+d*l,math.atan2(d,c),12,r,5,3.8)
def grenade(v,x=28,y=126,q=16):
    v.d(x,y,q,'grenat',2.4);v.f([(x-6,y-q+2),(x-8,y-q-8),(x-3,y-q-4),(x,y-q-10),(x+3,y-q-4),(x+8,y-q-8),(x+6,y-q+2)],'grenat',4,False,amb=2.8);v.f([(x-7,y-8),(x+5,y-7),(x+9,y+3),(x+3,y+11),(x-6,y+8),(x-10,y)],'ivoir2',6,amb=3)
    for a,b in((-5,-4),(0,-5),(4,-3),(-7,0),(-2.5,0),(2,1),(6,2),(-4,4.6),(0.6,5.6),(4,6)): v.d(x+a,y+b,2.2,'carmin',3.6,3)
def grappe(v,x=26,y=92,r='raisin2',q=6.4):
    v.r([(x+2,y-32),(x+1,y-22),(x,y-10)],3,3,'bois2',3,ventre=0)
    for a,b in((-12,0),(-1,-2),(10,0),(-17,8),(-7,9),(4,8),(15,9),(-12,18),(-1,18),(10,18),(-7,27),(4,27),(-2,36),(3,43)): v.d(x+a,y+b,q,r,2.1);v.d(x+a-2.2,y+b-2.4,1.2,r,5.4,0)
    for e,l in((-1,20),(1,17)): lierre(v,x+e*3,y-12,math.pi/2+e*1.2-math.pi if 0 else (-math.pi/2+e*1.15),l,'vigne')
def lierre(v,x,y,a,l,r='vigne',base=0):
    """feuille de lierre ou de vigne a cinq pointes, attachee en (x,y)"""
    T=v.T;P=v.M([(x,y)])[0];k=1 if T is None else T[2];v.T=(P[0],P[1],l*k/20,a);v.f([(0,0),(1,-7),(-1,-11),(7,-9),(11,-13),(13,-6),(21,0),(13,6),(11,13),(7,9),(-1,11),(1,7)],r,8,False,amb=2.8+base);[v.pli([(1,0),q],r,1,1.4) for q in((18,0),(9,-9),(9,9))];v.T=T
def harpe(v,x=26,y=112):
    """faucille d'adamant"""
    baton(v,x,y,'bois2',3,x1=x+4);v.r([(x,y+2),(x-13,y-26),(x-9,y-62),(x+14,y-86),(x+34,y-88)],12,2,'argentt',3,brins=1);v.f([(x-6,y-4),(x+6,y-6),(x+7,y+6),(x-5,y+7)],'orr',5,False,amb=2.8)
def ferule(v,x=26,y=58):
    baton(v,x,y,'olive',3.4,x1=x+4);[v.pli([(x-3,y+24+26*i),(x+5,y+24+26*i)],'olive',1.6) for i in range(4)];v.f([(x-8,y-4),(x+8,y-4),(x+5,y+9),(x-5,y+9)],'olive',5,False,amb=3);flamme(v,x,y,38,14)
def massue(v,x=22,y=40):
    v.f([(x-3,172),(x+3,172),(x+10,y+46),(x+13,y+14),(x+7,y-6),(x-7,y-7),(x-13,y+12),(x-10,y+46)],'bois2',14,amb=2.4)
    for a,b in((-6,6),(5,14),(-4,30),(6,42),(-3,56),(3,74)): v.d(x+a,y+b,3.2,'bois2',3);v.pli([(x+a-2,y+b),(x+a+2,y+b+1)],'bois2')
def cle(v,x=26,y=40):
    """grande cle de temple, coudee"""
    v.r([(x+2,168),(x+2,y+44),(x+2,y+18)],5,5,'orr',3.2,ventre=0);v.f(px.arc(x+2,y+6,13,13,0,359,5,24),'orr',4,False,amb=2.8);[v.f([(x-14,y+q),(x,y+q),(x,y+q+6),(x-9,y+q+6),(x-9,y+q+11),(x-14,y+q+11)],'orr',3,False,amb=3) for q in(66,84)];v.d(x+2,y+24,5,'orr',2.8)
def paon(v,x=26,y=40,b=(30,172)):
    """plume de paon"""
    v.r([b,(x-3,y+66),(x,y)],3,1.6,'orr',3,ventre=0)
    for i in range(15):
        for e in(-1,1): u=i/14;X,Y=x-3*u,y+8+78*u;v.r([(X,Y),(X+e*(12-3*u),Y-9),(X+e*(17-6*u),Y-20)],2.8,.9,'ecaille',3.6-.8*u,3)
    v.d(x,y,15,'ecaille',2.8,1,19);v.d(x,y+1,11,'orr',3,1,14);v.d(x,y+3,8,'mer2',3.2,1,9.4);v.d(x,y+5,4.8,'bleunuit',1.6,1,5.6)
def serpent(v,pts,w=8,r='ecaille',tete=1,sens=-1):
    """serpent d'apres une courbe locale ; la tete est au bout"""
    v.r(pts,w,w*.72,r,3.1,ventre=.1,bout=.05);P=v.courbe(pts);d=P[-1]-P[-4];a=math.atan2(d[1],d[0]);T=v.T;k=(1 if T is None else T[2])*w/8;v.T=(P[-1][0],P[-1][1],k,a)
    v.l([(9,0),(14,-.4)],'e8483c',1,False);v.l([(14,-.4),(17,-3)],'e8483c',1,False);v.l([(14,-.4),(17,2.4)],'e8483c',1,False);v.f([(-4,-3.4),(2,-5.8),(8,-3.8),(11,-.4),(8,3.4),(2,5.4),(-4,3.4)],r,6,amb=3.2)
    s=-1 if math.cos(a)>=0 else 1;v.d(4,s*2.4,1.9,'feu',4.6,3);v.c[v.ell(4.4,s*2.4,.8,1.3)]=C1('140a0c');v.l([(3,-s*2.2),(9.6,-s*1.4)],R[r][1],1,False);v.T=T
def pilos(v,r='bois2',bord=None):
    """bonnet conique de feutre, profil"""
    v.f([(-43,-21),(-40,-36),(-27,-56),(-6,-70),(4,-70),(20,-52),(32,-30),(36,-9),(22,-10),(0,-18),(-22,-23)],r,22,amb=2.5,force=4)
    v.pli([(-32,-30),(-16,-52),(-3,-66)],r,1.2,1);v.pli([(18,-18),(14,-44),(0,-66)],r,1.2,1.2);v.r([(-44,-24),(-22,-27),(2,-22),(22,-13),(37,-9)],7,7,bord or r,3.4,ventre=0)
def ailettes(v,x,y,e,k=1.,r='neige'):
    for i in range(4): v.r([(x,y+2*i),(x+e*(14-1*i)*k,y-(14-5*i)*k),(x+e*(27-3*i)*k,y-(30-9*i)*k)],8.4*k,1.8,r,3.9-.25*i,brins=1)
    v.d(x+e*2,y+3,4.6*k,'orr',2.8)
# ---- sortie
OUT=os.environ.get('SORTIE','sortie')
def rendre(f,flip=0,ferme=0): v=Vase(ferme);f(v);return v.c[:,::-1].copy() if flip else v.c.copy()
def _un(a):
    i,f,flip,D=a;o=rendre(f,flip);c=rendre(f,flip,1);Image.fromarray(o).save(f'{D}/avatars/{i}.webp',quality=90,method=6);d=(o!=c).any(2)
    if d.any(): Image.fromarray(np.dstack([np.where(d[...,None],c,0),d*255]).astype(np.uint8),'RGBA').save(f'{D}/clins/{i}.webp',lossless=True,method=6)
    return i,int(d.sum())
def sortir(T,D=OUT,seul=None):
    from concurrent.futures import ProcessPoolExecutor
    os.makedirs(D+'/avatars',exist_ok=True);os.makedirs(D+'/clins',exist_ok=True);L=[(i,f,fl,D) for i,(f,fl) in T.items() if not seul or i in seul]
    with ProcessPoolExecutor(4) as E: r=list(E.map(_un,L))
    print(r);return r
