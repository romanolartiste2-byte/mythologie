"""boite a outils des portraits egyptiens : tetes d'animaux, visages, perruques, couronnes, colliers, fonds

Toile de 84 x 84 unites (168 x 168 pixels). Lumiere venant de la gauche, lisere d'or a droite. Rien n'est modifie dans ../fin, tout est importe.
Reperes communs : (x,y) = milieu des yeux, k = taille (1 : tete de 25 unites de large ; .86 a .9 si une couronne doit tenir), sx = -1 museau a gauche, 1 a droite.
Ligne des couronnes : y - 11*k. Bas d'un embleme pose sur la perruque : y - 20*k.

PEAUX cuivre miel ambre sable acajou limon verdure (Osiris) azur (Amon) nuitee crue ; toute rampe de R convient. VISAGES : serein fin coeur rond long carre royal losange plein maigre adolescent,
  a retoucher par mots-cles (et=.6 yeux plus inclines, mc=-.3 bouche triste, nw=1.3 nez large...) ; age=0..1 ; homme=0/1 ; barbe=('jais',0 droite | 1 courbe).
TETES (s,x,y,k) de profil : ibis chacal faucon crocodile vautour serpent animal_seth ; de face : lionne chatte belier(cornes='torses'|'enroulees') hippo grenouille cobra taureau_e babouin bes_tete scarabee scorpion ; oreilles_vache se pose sur un visage.
  Une autre rampe donne une autre bete : chacal(r='argent') = Oupouaout, faucon(r='brunf', clair='creme') ou (r='chacal', clair='lin').
PERRUQUES tripartite tressee bouclee ronde enveloppante ; nemes, calotte, meche_enfant, coiffe_vautour, bandeau, ruban.
COURONNES c_blanche c_rouge c_double c_bleue c_atef c_plumes c_disque(cornes='corne') c_lune c_bes, uraeus, cornes_belier, plume_droite, plume_autruche.
EMBLEMES e_trone e_maison e_bouclier e_vase e_oie e_naos ; OBJETS ouas crosse_fleau sistre palette tige_papyrus ankh poing_e ailes_e leopard.
FONDS fond_etoiles fond_papyrus fond_mur fond_desert fond_nil fond_douat fond_soleil (x,y : centre de la lueur ; r : rampe). Le fond doit contraster avec la tete.

EXEMPLE, dans un fichier portraits_2.py a cote de celui-ci (modele complet : portraits_1.py) :
    from tetes import *
    @portrait('wepwawet')                              # tete animale sur un buste
    def _():
        s=fond_desert(); a=s.c.copy()                  # copie du fond, pour le lisere
        ouas(s,9,24)                                   # objet derriere le buste
        buste_animal(s,chacal,x=43,y=51,k=.9,dx=1,peau='cuivre',cou='argent',perr='jais',r='argent')
        lisere(s,a); return s
    @portrait('seshat')                                # visage humain
    def _():
        s=fond_etoiles(); a=s.c.copy()
        buste_humain(s,y=52,k=.88,peau='acajou',v='losange',perr=('tressee','jais'),tenue='fauve',fard='or',boucle='or',
            couronne=lambda s:bandeau(s,42,43,.88))    # tout ce qui se pose par-dessus la perruque
        lisere(s,a); return s
    planche(['wepwawet','seshat'],'essai.png',autres=['odin','zeus'])  # toujours regarder avant d'exporter
    exporter()                                         # img/avatars + img/clins (yeux clos, calcules par difference)
Regles : une forme = f(s,F([...points...]),'rampe',epaisseur) ; dessiner les yeux avec visage() ou oeil_b(), qui se ferment seuls quand FERME[0] vaut 1 ;
ne jamais tirer de hasard selon FERME, sinon le calque des yeux clos contient autre chose que les yeux. Pour une scene plus grande : bb.BAS=1 et la taille de bb avant l'import."""
import os,sys,math
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(ICI,'..','fin'))
import numpy as np
import bb
if not getattr(bb,'BAS',0): # toile du portrait : 84 x 84 unites ; pour une scene, fixer bb.BAS=1 et sa taille avant l'import
    bb.BAS=1;bb.W=bb.H=84;bb.SH=(int(84*bb.Z),int(84*bb.Z));bb._iy,bb._ix=np.mgrid[0:bb.SH[0],0:bb.SH[1]];bb.yy,bb.xx=(bb._iy+.5)/bb.Z,(bb._ix+.5)/bb.Z;bb.BB=bb._B[bb._iy%4,bb._ix%4]
from bb import *
xx,yy,BB,SH,W,H=bb.xx,bb.yy,bb.BB,bb.SH,bb.W,bb.H
for _n,_c in {
 # peaux
 'cuivre':'140808 4a1e16 7a3620 a8552f cc7c48 e8a870 fcd4a4','miel':'180c08 5c3418 905628 c08444 e0aa68 f6ce94 fff0cc','acajou':'0c0606 2c120e 4c2216 703722 965438 c07e58 e8b48c',
 'ambre':'180e0a 6a4026 a06a40 cc9864 e8be8c f8dcb4 fff6e0','sable':'160c0a 543020 86543a b47e58 d6a67c eecaa2 fff0d4','verdure':'04100c 0e3424 185238 28784e 46a068 80c88c c8f0c0','azur':'060a1c 142458 20408c 3264b8 5490dc 90c0f4 d8f0ff',
 'crue':'04101a 0c3040 14505c 20787c 40a098 7cccb8 ccf4e0','nuitee':'060818 141c4c 20307c 3450ac 5478d0 8cacec d0e4ff','limon':'0c0a06 2c2412 4a3e1e 6e602e 948646 bcb06c e6e0a4',
 # pierres, metaux, tissus
 'lapis':'060a1c 101c4a 1a2f78 2848a8 4068d0 78a0f0 c0d8ff','turquoise':'04141a 0a3a44 106470 1c9498 40c4b8 88ecd8 dcfff4','cornaline':'14060a 48100e 7c1e12 b03a1c dc6230 f69458 ffd0a0',
 'jais':'05060e 0e1126 181d3c 252c56 384474 5c6ca0 98a8d4','lotus':'140a1c 482454 78408a a868b4 d098d0 f0c8e4 fff0f8','papier':'140e08 5a4424 84683a ac8c52 cfb074 ead29c fff2d0','paroi':'0e0a0c 2c1e1a 48321f 6c4c2a 94703e bc985c e4c88c',
 # betes
 'chacal':'05060c 090c18 10162a 192340 293c60 4c6c9a a8cce8','ibis':'06060c 0f0f1a 191a2a 272a40 3c4360 6474a0 bcd0e4','brunf':'0c0706 24140f 3c2418 5c3a24 845836 b08452 dcb884','creme':'140e0c 6e5038 a07c54 cca878 e8cc9c f8e8c4 fffaea',
 'fauve':'140807 4a2412 7c4418 b06e24 d89c40 f4c870 fff2c4','mau':'0e0a0a 38302c 5c5046 847464 ae9c84 d6c8ac faf2dc','croco':'060c08 142418 24402a 3c6238 5f8848 90b05c ccd890','belier':'120c0a 4c382c 7c604a a88a6a ceb08c ecd6b4 fff6e0',
 'corne':'100c0c 3a2e2c 5e4e44 887460 b4a084 dccaa8 fff6dc','hippo':'0e0812 2e2234 4a3850 6c5470 927892 bca4b4 e6d4d8','rosee':'1a0a0c 5c2a2c 944a44 c47866 e4a68c f8d0b4 fff0dc','sethien':'100508 321018 561a1c 842c20 b04a2c d87c4c f6c08c',
 'scarabee':'04080e 0a1c30 103450 165a78 2090a0 5cd0c8 c8fff0','babouin':'0c0a0c 2a2628 464042 6a6260 948a80 c0b6a4 ece6d2','apophis':'08050c 241024 421838 6c2440 a03c40 d8704c ffc088','taureau_n':'07060a 14121c 24212e 383444 565064 847e90 c4bece'}.items(): R[_n]=hx(_c)
FERME=[0] # 1 : yeux clos (calque du clignement)
def loc(x,y,k=1,sx=1,a=0):
    """repere local : X,Y (tableaux) et F (points -> toile) ; sx=-1 : miroir, a : rotation"""
    c,q=math.cos(a),math.sin(a);u,v=(xx-x)*sx/k,(yy-y)/k;return u*c+v*q,-u*q+v*c,lambda P:[(x+sx*(p*c-r*q)*k,y+(p*q+r*c)*k) for p,r in P]
def ell(X,Y,x,y,a,b): return ((X-x)/a)**2+((Y-y)/b)**2<1
sym=lambda P:P+[(-a,b) for a,b in P[::-1]]
def f(s,P,r,ray=5,amb=2.4,force=4.2,cont=1,mat=None,lisse=True,d=0,dans=None):
    """forme pleine modelee ; d : ecart de ton par pixel ; dans : masque limite ; mat : matiere d'une autre rampe (loup, pierre, or...)"""
    m=s.masque(P,lisse) if isinstance(P,list) else P
    if dans is not None: m=m&dans
    s.pose(m,r,s.vol(m,ray,amb=amb,force=force,mat=mat or (r if isinstance(r,str) else None))+d,cont);return m
def poils(s,L,r,w=4,base=2.7,cont=0):
    for i,(a,b,c) in enumerate(L): s.meche(a,b,c,w,max(.6,w*.22),r,base+.3*((i*7)%3-1),cont)
def lisere(s,avant,col=(255,204,92),k=.74,ep=1):
    """lumiere d'or sur le bord droit de toute la silhouette ; avant : copie de s.c prise juste apres le fond"""
    m=nd.binary_opening(nd.binary_fill_holes(np.any(s.c!=avant,2)),np.ones((3,3)));q=int(2*Z/2)
    i=nd.binary_erosion(m,iterations=q);b=i&~np.roll(i,-ep*q,1);b|=i&~np.roll(np.roll(i,-ep*q,1),q,0);l=s.c.max(2)>24;b&=l&(np.roll(m,-3*q,1)==0);s.c[b]=(s.c[b]*(1-k)+np.array(col)*k).astype(np.uint8)
# ================================================================= fonds
def _lueur(x,y,rx,ry): return np.clip(1-np.hypot((xx-x)/rx,(yy-y)/ry),0,1)
def fond_etoiles(x=42,y=38,r='lapis',pas=12,ton=1.):
    """voute de tombeau : lapis et etoiles d'or a cinq branches, en rangs"""
    s=Toile(W,H);s.a[:]=True;s.pose(yy>-1,r,np.clip(ton+2.5*_lueur(x,y,52,46)+BB*.9,1,5),0)
    for j in range(int(H/pas)+2):
        for i in range(int(W/pas)+2):
            a,b=i*pas+(j%2)*pas/2-1,j*pas*.86+3;q=np.hypot(a-x,(b-y))<27
            for n in range(5): u=-math.pi/2+n*2*math.pi/5;s.ligne([(a,b),(a+2.4*math.cos(u),b+2.4*math.sin(u))],R['or'][3 if q else 4],1)
            s.px([a-.25],[b-.25],R['cornaline'][4],1)
    return s
def ombelle(s,x,y,h,k=1,ton=2.4,r='turquoise'):
    """tige et ombelle de papyrus"""
    s.forme([(x-.9*k,y),(x+.9*k,y),(x+1.3*k,y+h),(x-1.3*k,y+h)],r,2,lisse=False,amb=ton);X,Y,F=loc(x,y,k);m=s.masque(F([(-1.4,2),(-4,-3),(-9,-8),(-8,-10),(0,-11.4),(8,-10),(9,-8),(4,-3),(1.4,2)]));t=s.vol(m,5,amb=ton+.3);A=np.arctan2(X,3-Y);s.pose(m,r,t-1.1*(np.abs((A*7)%1-.5)>.34),1);s.pose(m&(Y<-8.6),'or',ton+.6-.05*X,0)
    for q in(-1,1): s.meche(*F([(q*.6,3),(q*2.6,0),(q*4.4,-3)]),2*k,.6,'verre',ton+.4)
def fond_papyrus(x=42,y=38,r='turquoise',tiges=((6,30,1),(20,14,1.2),(66,12,1.2),(79,28,1))):
    """fourre de papyrus dans la nuit"""
    s=Toile(W,H);s.a[:]=True;s.pose(yy>-1,r,np.clip(1+2.2*_lueur(x,y,50,48)+BB*.9,1,4),0)
    for a in range(0,90,7): s.meche((a,90),(a+2*math.sin(a),50),(a+4*math.sin(a*3),22+16*abs(math.sin(a*1.7))),2.6,.8,'crue',1.7,0)
    for a,b,k in tiges: ombelle(s,a,b,80,k,2.)
    return s
def fond_mur(x=42,y=38,r='paroi',bande='lapis',signes=1):
    """paroi peinte : frise, registres de signes, filet d'or au sol"""
    s=Toile(W,H);s.a[:]=True;g=bruit(31,2,2,SH);s.pose(yy>-1,r,np.clip(1.6+2.5*_lueur(x,y,50,48)+BB*.8+.16*g,1,5),0)
    f_=(np.abs(bruit(32,3,2,SH))<.02);module(s,f_,r,-1)
    n=0
    for c in(3,W-11):
        s.pose((np.abs(xx-c-4)<4.6)&(yy>9),r,2.2+BB*.5+.8*_lueur(x,y,60,60),0)
        for q in(c-.6,c+8.6): s.ligne([(q,9),(q,H)],R['cornaline'][2],1)
        for j in range(8 if signes else 0): signe(s,c+4,14.5+9.4*j,(j*3+n)%8,('lapis','cornaline','turquoise')[(j+n)%3],3.2)
        n+=5
    s.pose(yy<8,bande,2.2+BB*.5,0)
    for a in range(0,W+6,6): s.forme([(a-1.8,8),(a-2.4,4),(a-.8,2.6),(a-1.8,.4),(a+1.8,.4),(a+.8,2.6),(a+2.4,4),(a+1.8,8)],('cornaline','or','turquoise')[(a//6)%3],2,lisse=False,amb=2.2)
    s.ligne([(0,8.6),(W,8.6)],R['or'][4],2);return s
def signe(s,x,y,i,r,t=3):
    """petits signes decoratifs : eau, soleil, oeil, roseau, pain, oiseau, noeud, colonne"""
    c=R[r][int(round(t))];l=lambda *P,w=None:s.ligne([(x+a,y+b) for a,b in P],c,w or 2)
    if i==0: [l((-3,q),(-2,q-1),(-1,q),(0,q-1),(1,q),(2,q-1),(3,q),w=1) for q in(-1.6,.4,2.4)]
    elif i==1: s.pose((np.hypot(xx-x,yy-y)<3)&~(np.hypot(xx-x,yy-y)<1.2),r,t,0)
    elif i==2: l((-3,0),(-1,-1.6),(1.4,-1.4),(3,0),(1,1),(-1,1),(-3,0),w=1);l((.4,1),(-.6,3),w=1);l((1.4,1),(3,2.8),w=1);s.px([x-.4],[y-.7],c)
    elif i==3: s.forme([(x-.6,y+3.4),(x-1.6,y-1),(x,y-3.4),(x+1.6,y-1),(x+.6,y+3.4)],r,2,cont=0,amb=t-.6)
    elif i==4: s.pose(ell(xx,yy,x,y+1.6,3,3)&(yy<y+1.6),r,t,0)
    elif i==5: s.forme([(x-3,y-1.6),(x-1.6,y-3),(x-.4,y-1.6),(x+3,y+1.6),(x+.6,y+2),(x-1.4,y+.6)],r,2,cont=0,amb=t-.6);l((-.2,1.4),(-.2,3.4),(1.2,3.4),w=1)
    elif i==6: ankh(s,x,y,.42,r,t)
    else: l((0,-3),(0,3.2));l((-2,3.2),(2,3.2),w=1);[l((-1.8,q),(1.8,q),w=1) for q in(-2.6,-1.4,-.2)]
def fond_desert(x=42,y=38,r='sethien',dune='cornaline',tempete=1):
    """crepuscule du desert rouge"""
    s=Toile(W,H);s.a[:]=True;s.pose(yy>-1,r,np.clip(1+.035*yy+1.8*_lueur(x,y,46,44)+BB*.9,1,5),0)
    if tempete: s.pose((bruit(33,1.6,9,SH)>.75)&(yy<56),r,2.4-1.2*(yy<20)+BB*.6,0)
    crete(s,66,16,dune,1.8,5,6,1);crete(s,78,14,dune,2.4,9,5,1);return s
def fond_nil(x=42,y=38,r='lapis'):
    """le Nil la nuit, lotus et reflets de lune"""
    s=Toile(W,H);s.a[:]=True;s.pose(yy>-1,r,np.clip(1+2.2*_lueur(x,y,50,44)+BB*.9,1,4),0);etoiles(s,34,40,'or');crete(s,53,6,'crue',1.4,4,8,1)
    s.pose(yy>53,'crue',np.clip(1.7+BB*.6+1.5*((np.sin(yy*2.1+1.7*np.sin(xx*.21+yy*.6))>.72)),1,5),0)
    for a,b,k in((7,60,.9),(77,64,1),(72,56,.6)): lotus(s,a,b,k)
    return s
def fond_douat(x=42,y=40,r='nuitee',feu=1):
    """la Douat : portes gardees, braseros, tenebres"""
    s=Toile(W,H);s.a[:]=True;s.pose(yy>-1,r,np.clip(.8+1.9*_lueur(x,y,46,46)+BB*.9,1,4),0)
    for q in(-1,1):
        a=42+q*38;s.pose(np.abs(xx-a)<8,'jais',np.clip(1.6+BB*.6-.5*((yy%11)<.6)-.5*(((xx+5.5*((yy//11)%2))%9)<.5),1,3),1);[s.ligne([(a-8,b),(a+8,b)],R['or'][3],1) for b in(10,12)]
        if feu: flammes(s,a-4,a+4,34,14,1,4,3+q);s.forme([(a-5,34),(a+5,34),(a+2,38),(a-2,38)],'or',2,lisse=False,amb=1.8);s.forme([(a-.8,38),(a+.8,38),(a+.8,84),(a-.8,84)],'or',1,lisse=False,amb=1.6);halo(s,a,28,20,22,(255,150,60),.5)
    return s
def fond_soleil(x=42,y=38,r='cornaline'):
    """aube : disque et rayons au ras de l'horizon"""
    s=Toile(W,H);s.a[:]=True;A=np.arctan2(yy-y,xx-x);s.pose(yy>-1,r,np.clip(1.2+3.2*_lueur(x,y,60,60)+.7*((A*14/math.pi)%2<1)+BB*.9,1,6),0);return s
# ================================================================= petits elements
def disque_(s,x,y,r,ra,amb=2.4,cont=1): m=np.hypot(xx-x,yy-y)<r;s.pose(m,ra,s.vol(m,r,amb=amb,mat='or' if ra=='or' else None),cont);return m
def ankh(s,x,y,k=1,r='or',t=None):
    X,Y,F=loc(x,y,k);m=(ell(X,Y,0,-5,3.6,4.6)&~ell(X,Y,0,-5,1.7,2.7))|((np.abs(X)<1.1+.05*np.abs(Y))&(Y>-1.4)&(Y<8))|((np.abs(Y)<1.1+.06*np.abs(X))&(np.abs(X)<5.4));s.pose(m,r,s.vol(m,1.4,amb=2.5) if t is None else t,1 if t is None else 0)
def lotus(s,x,y,k=1,r='lotus'):
    X,Y,F=loc(x,y,k)
    for a in(-1,1,-.62,.62,-.3,.3,0): s.meche(*F([(a*2,2),(a*8,-1-3*(1-abs(a))),(a*8.4,-4-7*(1-abs(a)))]),4.4*k,.8,r if abs(a)<.9 else 'verre',3.2)
def uraeus(s,x,y,k=1,r='or'):
    """cobra dresse au front"""
    X,Y,F=loc(x,y,k);f(s,F([(-1.4,4),(-3.4,-1),(-3,-5),(-1.4,-7),(-1.6,-9.4),(0,-10.6),(1.6,-9.4),(1.4,-7),(3,-5),(3.4,-1),(1.4,4)]),r,2.4*k,2.5);[s.pose((np.abs(X)<1.5)&(np.abs(Y-b)<.5),c,3.4,0) for b,c in((-4.6,'lapis'),(-2.8,'cornaline'),(-1,'lapis'))];s.px([x-.9*k,x+.7*k],[y-9*k]*2,R['cornaline'][3],1)
def anneau(s,x,y,r,ra='or'): m=(np.hypot(xx-x,yy-y)<r)&(np.hypot(xx-x,yy-y)>r-1.2);s.pose(m,ra,3.6-.5*(xx-x),1)
def plume_droite(s,x,y,h,w,k=1,r=('lapis','turquoise','cornaline'),a=0,bord='or'):
    """haute plume de faucon, a barbes colorees ; y : base"""
    X,Y,F=loc(x,y,k,1,a);m=s.masque(F([(-w*.62,0),(-w*.92,-h*.5),(-w,-h*.84),(-w*.6,-h*.97),(0,-h),(w*.6,-h*.97),(w,-h*.84),(w*.92,-h*.5),(w*.62,0)]));s.pose(m,bord,s.vol(m,1.6*k,amb=2.6),1);i=nd.binary_erosion(m,iterations=max(1,int(Z*.8)));v=(Y+np.abs(X)*.9)/3.1;n=np.floor(v).astype(int)
    for j,c in enumerate(r): s.pose(i&(n%len(r)==j),c,3.5-.32*X-1.2*((v%1)<.2),0)
    s.pose(i&(np.abs(X)<.42),'or',4.6,0)
def plume_autruche(s,x,y,h,k=1,sx=1,r='lin',a=0,w=4.6):
    """plume de Maat : hampe droite, pointe recourbee"""
    X,Y,F=loc(x,y,k,sx,a);m=s.masque(F([(-.8,0),(-w*.8,-h*.18),(-w,-h*.6),(-w*.6,-h*.9),(w*.3,-h),(w*1.25,-h*.93),(w*1.5,-h*.8),(w*1.1,-h*.74),(w*.9,-h*.5),(w*.8,-h*.18),(.8,0)]));t=s.vol(m,3.4*k,amb=2.8,mat='plume');s.pose(m,r,t-1.3*(np.abs(((Y+np.abs(X)*1.3)/1.9)%1-.5)>.36),1);s.pose(m&(np.abs(X-.02*Y)<.4)&(Y>-h*.9),'papier',3,0)
# ================================================================= bustes, colliers
def torse(s,x,y,k=1,r='cuivre',l=31,tenue=None,cou=1,sein=0):
    """epaules larges et droites, vues de face ; y : hauteur des yeux ; tenue : rampe d'une robe, 'momie' : bandelettes"""
    X,Y,F=loc(x,y,k);h=(H-y)/k+4
    if cou: f(s,F(sym([(6.2,8),(5.6,18),(7.6,24),(0,26)])),r,5*k,2.7,3.4);module(s,(Y<19.+.02*X*X)&(np.abs(X)<7)&(Y>8),r,-.9)
    t=tenue if tenue not in(None,'momie') else 'lin' if tenue else r
    m=s.masque(F(sym([(4,22),(9,23),(l*.62,24.6),(l*.93,27.6),(l*1.02,34),(l*1.02,h)])));n=60;e=nd.distance_transform_edt(np.vstack([m,np.repeat(m[-1:],n,0)]))[:-n]/Z/k
    s.pose(m,t,3.9-.045*X-1.1*(e<1.6)*(X>0)+1.1*((e>1)&(e<3.4)&(X<8))-.9*ell(X,Y,0,40,14,17)+BB*.45,1)
    if tenue=='momie':
        for q in(-1,1): module(s,m&(np.abs(((X*q*.5+Y)/3.1)%1-.5)>.4)&(X*q>0),t,-1.3)
    elif tenue: [module(s,m&(np.abs(((np.abs(X)+a)/2.6+Y*.03)%1-.5)>.42),t,-1) for a in(0,)]
    else:
        pli(s,F([(-l*.55,27),(-9,28.6),(-3,30)]),r,.6*k,1);pli(s,F([(l*.55,27),(9,28.6),(3,30)]),r,.6*k,1)
    return m
RANGS=('or','lapis','or','cornaline','turquoise','or','lapis')
def collier(s,x,y,k=1,rangs=RANGS,r0=7.4,ep=2.05,perles='turquoise',ecr=.74):
    """large collier ousekh : rangs concentriques de perles, gouttes au bord"""
    X,Y,F=loc(x,y+19*k,k);D=np.hypot(X,Y/ecr);A=np.degrees(np.arctan2(X,Y/ecr));bas=(Y>-1.5)|(np.abs(X)>6);n=len(rangs);r1=r0+n*ep;m=(D<r1)&(D>r0-.35)&bas&(Y>-2.6+.02*np.abs(X));s.pose(m,'noir',1.2,1)
    lum=3.7-X*.075-.02*Y
    for i,c in enumerate(rangs):
        q=(D-r0-i*ep)/ep;b=m&(q>0)&(q<1)
        if c=='or': s.pose(b&(q<.86),'or',lum+1.*(q<.4)-1*(q>.66),0);continue
        w=360/(2*math.pi*(r0+(i+.5)*ep)/1.7);u=((A+w*.5*(i%2))/w)%1;s.pose(b&(q<.86)&(u>.17),c,lum+.9*(q<.45)*(u<.6)-.6*(u>.8),0)
    if perles:
        N=int(r1*2.1);
        for j in range(-N//2,N//2+1):
            a=math.radians(j*180/N*.98);p=(r1+.5)*math.sin(a),(r1+.5)*math.cos(a)*ecr
            if p[1]>1: q=F([p])[0];s.pose(ell(xx,yy,q[0],q[1]+.5*k,.95*k,1.5*k),perles,lum+.6-1.2*(xx>q[0]+.2),1)
    return m
def pectoral(s,x,y,k=1,quoi='scarabee'):
    disque_(s,x,y,3.6*k,'or',2.4);disque_(s,x,y,2.1*k,quoi if quoi in R else 'turquoise',2.6)
# ================================================================= perruques
def _coque(l,b,h=21.5): return sym([(5,-h),(12.5,-h+3),(l-2,-10),(l,0),(l+.6,12),(l,b)])
def perruque(s,x,y,k=1,r='jais',st='tripartite',plein=0,l=18.5,b=33,bout='or',oreilles=None,raie=0,front=-9.6,dos=1):
    """a appeler deux fois pour un visage humain : dos=1 avant torse et visage, puis dos=0 ; plein=1 : sans ouverture (tete animale)
    st : tripartite, tressee, bouclee (nubienne courte), ronde (calotte courte), enveloppante"""
    X,Y,F=loc(x,y,k);court=st in('bouclee','ronde');bb_=4 if st=='bouclee' else 2 if st=='ronde' else b;h=22.5 if st=='enveloppante' else 21.2;l+=1.5*(st=='enveloppante')
    P=_coque(l-(2.4 if court else 0),bb_,h);C=s.masque(F(P))
    if dos and not plein: s.pose(C&(Y<(bb_-1)),r,1.3+.3*(X<0),1);return
    ouv=(np.abs(X)<(11.9+.6*np.clip(-Y/9,-1,0)))&(Y>front+.028*X*X*(1 if raie else .8)) if not plein else np.zeros(SH,bool)
    if plein: ouv=(np.abs(X)<8.4)&(Y>16)
    if court: ouv|=Y>(-2.4 if st=='ronde' else 3.4)
    if not court: ouv|=(np.abs(X)<9.6)&(Y>8)
    m=C&~ouv;t=s.vol(m,6*k,amb=2.2,force=4)
    if st=='bouclee':
        s.pose(m,r,1.4,1);u,v=X/2.7,Y/2.5
        for j in range(-9,5):
            for i in range(-8,9):
                a,c=(i+.5*(j%2))*2.75,j*2.45;q=F([(a,c)])[0]
                if 0<=q[0]<W and 0<=q[1]<H and m[int(q[1]*Z),int(q[0]*Z)]: n=np.hypot(xx-q[0],yy-q[1])<1.45*k;s.pose(n&m,r,3.3-.09*a-.05*c-1.1*(xx-q[0]+yy-q[1])/k,0)
    else:
        ax=np.abs(X);haut=Y<-4;rad=np.arctan2(X,-(Y-6))*13 if not raie else (ax-(-Y-21)*0)
        g=np.where(haut,rad,X);p=1.75 if st!='tressee' else 2.7;w=(g/p)%1
        if st=='tressee': v=(Y+.5*np.floor(g/p))/2.2%1;t=t-1.2*(w<.16)+.8*(np.hypot(w-.45,v-.45)<.28)-.7*(v<.16)
        else: t=t-1.15*(w<.3)+.65*((w>.45)&(w<.72))
        if raie: t=t-1.2*((ax<.4)&(Y<front))
        s.pose(m,r,t,1)
        if bout and not court:
            q=m&(Y>b-7)&(Y<b-1.5);s.pose(q&(np.abs(((Y-b)/2.75)%1-.5)<.33),bout,3.4-.1*X+.6*(np.abs((g/p)%1-.5)<.2),0)
    if oreilles: oreille(s,x,y,k,oreilles)
    return m
def oreille(s,x,y,k,r,dx=12.4,b=None):
    """oreilles humaines degagees devant la perruque, comme sur les statues ; b : rampe d'une boucle"""
    for q in(-1,1): X,Y,F=loc(x,y,k,q);f(s,F([(dx-1.4,-3),(dx+.6,-4.6),(dx+2.8,-3),(dx+2.4,1.4),(dx+.4,4.6),(dx-1.2,3)]),r,2*k,2.6 if q<0 else 1.9);s.ligne(F([(dx+.4,-2.6),(dx+1.5,-1.6),(dx+.6,1.6)]),R[r][2],1);(disque_(s,*F([(dx+.6,6.4)])[0],1.7*k,b,2.6) if b else 0)
# ================================================================= visages humains
# fr front, po pommettes, ma machoire, me menton, L longueur | ew eh oeil, et inclinaison, es ecart, pa paupiere lourde | sb arc, se epaisseur, si pente du sourcil | nl nw nez, nb busque | mw mf mc bouche
V0=dict(fr=1,po=1,ma=1,me=1,L=1,ew=1,eh=1,et=.25,es=0,pa=0,sb=1,se=1,si=0,nl=0,nw=1,nb=0,mw=1,mf=1,mc=.4)
VISAGES={
 'serein':{},
 'fin':dict(fr=.95,po=.95,ma=.86,me=.8,L=1.03,ew=1.06,et=.5,nw=.8,mw=.88,mf=.9),
 'coeur':dict(fr=1.04,po=1.02,ma=.8,me=.66,L=.97,ew=1.1,eh=1.12,et=.4,sb=1.4,nw=.82,nl=-.6,mw=.86,mf=1.25),
 'rond':dict(fr=1,po=1.07,ma=1.12,me=1.15,L=.92,ew=1.04,eh=1.1,sb=1.3,nl=-.7,nw=.95,mw=.95,mf=1.2,mc=.9),
 'long':dict(fr=.93,po=.93,ma=.92,me=.95,L=1.13,ew=1,eh=.85,et=.35,pa=.5,sb=.8,nl=1.2,nb=.6,nw=.92,mw=.95,mf=.95,mc=.2),
 'carre':dict(fr=1.02,po=1.02,ma=1.2,me=1.55,L=1,eh=.86,sb=.5,se=1.35,si=.3,nw=1.22,nl=.4,mw=1.16,mf=1,mc=.1),
 'royal':dict(fr=1,po=1.04,ma=1.04,me=1.1,L=1.05,ew=1.05,eh=.92,sb=.9,se=1.15,nl=.8,nb=1,nw=1.02,mw=1.08,mf=1.1,mc=.5),
 'losange':dict(fr=.9,po=1.08,ma=.9,me=.85,L=1.04,ew=1.08,eh=.9,et=.7,es=.2,sb=1.1,nw=.9,mw=1,mf=1.3,mc=.1),
 'plein':dict(fr=1.03,po=1.1,ma=1.2,me=1.3,L=.98,ew=.98,eh=1,nw=1.35,mw=1.18,mf=1.5,mc=.6),
 'maigre':dict(fr=.98,po=.98,ma=.82,me=.9,L=1.1,ew=.96,eh=.82,pa=.7,sb=.8,nl=1,nb=1,nw=.95,mw=1,mf=.6,mc=-.2),
 'adolescent':dict(fr=1.02,po=1,ma=.92,me=.92,L=.93,ew=1.08,eh=1.15,sb=1.1,se=.85,nl=-.8,nw=.85,mw=.86,mf=1.1,mc=.7)}
def visage(s,x,y,k=1,peau='cuivre',v='serein',iris='brunf',fard='turquoise',levres='cornaline',age=0,homme=1,kohl=1,barbe=None,**kw):
    """visage de face, lisse et hieratique ; v : nom de VISAGES ou dict ; kw : retouches ; age 0..1 ; rend les reperes en unites"""
    v={**V0,**({a:V0[a]+(b-V0[a])*1.3 for a,b in VISAGES[v].items()} if isinstance(v,str) else v),**kw};X,Y,F=loc(x,y,k);L=v['L'];n=R['noir'][0]
    M=s.masque(F(sym([(0,-17.5),(7.5*v['fr'],-16.6),(12*v['fr'],-10),(12.5*v['po'],-2),(12*v['po'],4*L),((9.9+.5*homme)*v['ma'],10.6*L),(6*v['me'],15.4*L),(2.6*v['me'],17.8*L)])))
    hw=np.maximum((M.sum(1)/Z/k/2)[:,None],1);u=X/hw;t=np.full(SH,4.);d=BB*.35
    t-=(u+d*.3>.36+.09*np.sin(Y*.4));t-=(u+d*.2>.78);t-=(u<-.9)*(Y>-8);t+=ell(X,Y,-3.6,-11.5,6,3.4);t+=ell(X,Y,-4.6,-12.6,2.6,1.3)
    ex,mY=5.6+v['es'],12.4*L+.25*v['nl'];bas=17.8*L
    t+=ell(X,Y,-7.4,5.2*L,2.9,1.7);t+=.8*ell(X,Y,6,5.4*L,2,1.2);t-=(Y>bas-1.6);t+=ell(X,Y,-.8,bas-2.8,2.4,1.2)
    for q in(-1,1): t-=.9*ell(X,Y,q*(ex-1.6),-2.8,3.4,1.7)
    if homme or age: t-=.8*ell(X,Y,-8.2,10*L,1.9,3.6);t-=.8*ell(X,Y,7.6,10*L,2,3.6)
    if age: t-=age*(ell(X,Y,-8.6,8.4,2,2.8)|ell(X,Y,8.4,8.4,2.2,3));[t.__isub__(age*trait(s,F([(q*3.2,6.8+v['nl']),(q*5,9.4),(q*5.6,12.4)]),.6)) for q in(-1,1)];[t.__isub__(age*trait(s,F([(-6,a),(0,a-.8),(5,a)]),.5)) for a in(-12.6,-10.2)]
    # nez
    ny=7+v['nl'];nw=v['nw'];ax=.0+.35*v['nb']*np.exp(-((Y-1.4)/2)**2)
    h=(Y>-3.4)&(Y<ny);w=.7+.17*np.clip(Y+3,0,20)*nw;t-=1.1*(h&(X>.35+ax)&(X<w+.5+ax));t+=1.*(h&(X>-.75)&(X<.4+ax)&(Y>-2));t-=.7*(h&(X<-.75)&(X>-w-.2)&((Y<-1)|(Y>ny-3.2)&(X<-w+.6)))
    t+=ell(X,Y,-.5,ny-.4,1.5*nw,1.);t=np.where(ell(X,Y,2.3*nw,ny+.2,1.15*nw,1.),2.6,t);t=np.where(ell(X,Y,-2.3*nw,ny+.2,1.1*nw,.9),3.6,t);t-=1.1*ell(X,Y,.3,ny+1.9,2.7*nw,.85)
    for q in(-1,1): t=np.where(ell(X,Y,q*1.35*nw,ny+1,.75*nw,.42),1,t)
    t-=.5*((np.abs(X)<.4)&(Y>ny+1.6)&(Y<mY-1.6));t-=1.*ell(X,Y,.4,mY+2.9,2.6*v['mw'],.75)
    s.pose(M,peau,t,1)
    # bouche
    mw,mf=4.3*v['mw'],v['mf'];um=X/mw;c=mY-v['mc']*um*um*.9;mf*=1 if homme else 1.12;b=np.clip(1-um*um,0,1);arc_=.34*np.exp(-(X/.8)**2);q_=.5 if homme else .8;LV=np.array(R[levres],float)*q_+np.array(R[peau],float)*(1-q_);LV=[tuple(int(a) for a in q) for q in LV]
    s.pose((np.abs(um)<1)&(Y<c+.1)&(Y>c-1.35*mf*b**.6+arc_),LV,2.7-.25*um,0);s.pose((np.abs(um)<.86)&(Y>c)&(Y<c+1.75*mf*np.clip(1-(um/.86)**2,0,1)**.6),LV,3.9-.7*um+1.2*ell(X,Y,-.8,mY+.75*mf,1.1,.4),0)
    s.c[(np.abs(um)<1.06)&(np.abs(Y-c)<.27)]=R[peau][1]
    # yeux a l'egyptienne
    ew,eh=3.5*v['ew'],1.95*v['eh'];I=R[iris];B_=R['lin']
    for q in(-1,1):
        u=(X*q-ex)/ew;yc=Y+v['et']*u+1.;b=np.clip(1-np.abs(u)**2.2,0,1);ht=-eh*b**.75*(1-.12*u);bs=eh*.62*b**.8;pt=.4*v['pa']*eh;dd=M|(np.abs(X)<14.5)
        s.pose((np.abs(u)<1.12)&(yc<ht)&(yc>ht-2.1)&M,fard if fard else peau,(3.6 if q<0 else 2.8)-.8*(yc<ht-1.6),0)
        o=(np.abs(u)<1)&(yc>ht)&(yc<bs)
        if FERME[0]:
            s.pose(o,fard if fard else peau,4.2 if q<0 else 3.2,0);s.c[(np.abs(u)<1.02)&(yc>bs-.45)&(yc<bs+.55)]=n
        else:
            s.pose(o,'lin',4.9-.8*(yc<ht+.8)-.5*(q*u>.5),0);ci=np.hypot(X*q-ex+.1,(yc+.15*eh)*1.0);ri=1.75*min(1.1,v['eh']+.08);s.pose(o&(ci<ri),iris,3.+1.7*(yc>.15)-1*(ci>ri-.5),0);s.c[o&(ci<.85)]=n;s.px([x+(q*ex-1.15)*k],[y+(-1-v['et']*0-.95)*k],R['lin'][6],2 if k>.7 else 1)
        ka=n if kohl else R[peau][1]
        s.c[(np.abs(u)<1.04)&(yc<=ht+.28+pt)&(yc>ht-.72)&dd]=ka;s.c[(np.abs(u)<1)&(yc>=bs-.05)&(yc<bs+.5)]=ka
        if kohl: s.c[(u>.9)&(u<1.95)&(np.abs(yc-.15-.25*(u-1))<.72-.2*(u-1))&dd]=ka;s.c[(u<-.9)&(u>-1.25)&(np.abs(yc-.3)<.35)]=ka
        us=np.clip((u+1.15)/3.,0,1);ys=-5.7-v['sb']*1.5*np.sin(np.clip(us*1.25+.3,0,1)*math.pi/2)*np.where(us>.62,1-(us-.62)*1.2,1)+v['si']*(1-us)*2.2+age*.3;es_=(.85-.45*us)*v['se']*(1 if homme else .72);s.c[(u>-1.15)&(u<1.85)&(np.abs(Y-ys)<es_)&dd]=n if age<.8 else R['argent'][3]
    if barbe: fausse_barbe(s,x,y+bas*k,k,*(barbe if isinstance(barbe,tuple) else (barbe,)))
    return dict(bas=bas,my=mY)
def fausse_barbe(s,x,y,k=1,r='jais',courbe=0):
    """barbe postiche tressee ; courbe=1 : barbe divine au bout releve"""
    X,Y,F=loc(x,y,k);m=s.masque(F([(-2.6,-1.4),(2.6,-1.4),(2.9,8),(2.6+courbe*1.4,14),(1+courbe*3.4,16.4),(-.6+courbe*2,15.6),(-2.3+courbe,13),(-2.9,8)]));s.pose(m,r,s.vol(m,2.6*k,amb=2.5)-1.3*(((Y+np.abs(X)*.7)/2)%1<.28),1);s.ligne(F([(-2.6,-.8),(-9.6,-5.6)]),R[r][1],1);s.ligne(F([(2.6,-.8),(9.6,-5.6)]),R[r][1],1)
# ================================================================= couronnes : x, y = milieu du front (ligne de la couronne), k
def c_blanche(s,x,y,k=1,h=1.,l=1.):
    X,Y,F=loc(x,y,k);P=[(12.6*l,1),(13.2*l,-7*h),(9.6*l,-18*h),(5.4*l,-25*h),(4.6*l,-28.6*h),(5*l,-31.6*h),(2.6*l,-34*h)];m=f(s,F(sym(P)+[(0,-2.6)]),'lin',9*k,2.6,3.6);s.ligne(F([(-12.4*l,.4),(-6,-1.6),(0,-2.4),(6,-1.6),(12.4*l,.4)]),R['or'][4],2);return m
def _spirale(s,x,y,k,sx=1):
    P=[(0,0),(-4,-6),(-9,-11)]+[(-12+(4.4-.55*i)*math.cos(.3-i*.75),-13.4+(4.4-.55*i)*math.sin(.3-i*.75)) for i in range(1,8)];X,Y,F=loc(x,y,k,sx);q=spl(F(P),60);m=np.zeros(SH,bool)
    for a in q: m|=np.hypot(xx-a[0],yy-a[1])<.95*k
    s.pose(m,'or',s.vol(m,1*k,amb=2.8),1)
def c_rouge(s,x,y,k=1,r='cornaline',spire=1):
    X,Y,F=loc(x,y,k);f(s,F([(5,-9),(6.4,-20),(8,-29),(12.6,-29.6),(14.4,-12),(12,-6)]),r,3.4*k,2.2);m=f(s,F([(-12.6,1),(-14.6,-11.6),(-12,-12.8),(0,-11.4),(12,-12.8),(14.6,-11.6),(12.6,1),(0,-2.6)]),r,8*k,2.3);s.pose(m&(Y<-10.6),r,4.6-.06*X,0);s.ligne(F([(-12.4,.4),(-6,-1.6),(0,-2.4),(6,-1.6),(12.4,.4)]),R['or'][4],2)
    if spire: _spirale(s,x+3*k,y-10*k,k)
def c_double(s,x,y,k=1):
    X,Y,F=loc(x,y,k);f(s,F([(6,-9),(7.6,-21),(9.6,-28),(13.8,-28),(15,-12),(12,-6)]),'cornaline',3.4*k,2.2);f(s,F(sym([(11,-8),(9.8,-19),(5.4,-28),(4.6,-32),(5,-35),(2.6,-37.4)])),'lin',8*k,2.6,3.6);c_rouge(s,x,y,k,spire=0);_spirale(s,x+2*k,y-11*k,k)
def c_bleue(s,x,y,k=1):
    """khepresh : casque bleu seme de pastilles d'or"""
    X,Y,F=loc(x,y,k);m=f(s,F(sym([(0,-22),(5,-23.4),(11,-20),(16.4,-14),(16,-6),(13,1.4)])+[(0,-2.4)]),'lapis',9*k,2.3);c=((X+1.35*(np.floor(Y/2.4)%2))%2.7)-1.35,(Y%2.4)-1.2;s.pose(m&(np.hypot(*c)<.62),'or',3.8-.1*X,0);module(s,m&(np.abs(np.abs(X)-10.4+.25*(Y+10))<.4),'lapis',-1.6);s.pose(m&(Y>-3.4+.02*X*X)&(Y<2),'or',3.6-.1*X,0)
def cornes_belier(s,x,y,k=1,r='corne',l=20):
    """paire de longues cornes horizontales torsadees"""
    for q in(-1,1):
        X,Y,F=loc(x,y,k,q);Q=spl(F([(2,0),(l*.32,1.8),(l*.58,-1.8),(l*.82,-.4),(l*1.06,-4)]),70);m=np.zeros(SH,bool);v=np.zeros(SH)
        for i,a in enumerate(Q): e=np.hypot(xx-a[0],yy-a[1])<(2.7-1.9*i/70)*k;v[e]=i;m|=e
        s.pose(m,r,s.vol(m,2*k,amb=2.8)-1.1*((v/5.5+.12*Y)%1<.28),1)
def c_atef(s,x,y,k=1,h=.92,cornes=1):
    if cornes: cornes_belier(s,x,y-3*k,k,'or',21)
    for q in(-1,1): plume_autruche(s,x+q*8.6*k,y-1*k,27*h,k,q,'lin',.16)
    X,Y,F=loc(x,y,k);m=f(s,F(sym([(8.4,1),(9.4,-7*h),(7,-17*h),(3.8,-24*h),(3.4,-28*h)])+[(0,-2.4)]),'lin',7*k,2.7,3.4);module(s,m&(np.abs((X/2.2)%1-.5)>.4),'lin',-.8);disque_(s,x,y-29*h*k,3.6*k,'or',2.6);s.ligne(F([(-8.4,.4),(0,-2.2),(8.4,.4)]),R['or'][4],2)
def c_plumes(s,x,y,k=1,h=33,mortier='cornaline',disque=1,cols=('lapis','turquoise','cornaline')):
    """mortier et deux hautes plumes (Amon, Min, Montou)"""
    for q in(-1,1): plume_droite(s,x+q*4.9*k,y-7*k,h,4.8,k,cols if q<0 else cols)
    X,Y,F=loc(x,y,k);f(s,F([(-12.4,1.4),(-12.8,-7.4),(-11,-9),(0,-8),(11,-9),(12.8,-7.4),(12.4,1.4),(0,-2)]),mortier,7*k,2.3);s.ligne(F([(-12.4,.6),(-6,-1.4),(0,-2),(6,-1.4),(12.4,.6)]),R['or'][4],2)
    if disque: disque_(s,x,y-11*k,4.4*k,'or',2.5)
def c_disque(s,x,y,k=1,r=9,ra='cornaline',cornes=None,serpent=1,cer='or'):
    """disque solaire ; cornes='corne' : lyre des cornes de vache ; y : bas du disque"""
    if cornes:
        for q in(-1,1): X,Y,F=loc(x,y,k,q);s.forme([tuple(p) for p in F([(1,2.4),(8,1.6),(r+4.4,-4),(r+6.4,-12),(r+3.6,-21),(r+2.4,-22),(r+3,-13),(r+1.4,-6),(6,-2),(1,-1)])],cornes,2.6*k,amb=2.6)
    cy=y-r*k;D=np.hypot(xx-x,yy-cy)/k;m=D<r;t=s.vol(m,r*k,amb=2.8,force=3.6);s.pose(m,cer,t,1);i=D<r-1.5;s.pose(i,ra,s.vol(i,r*k,amb=2.9,force=3.4),0)
    if serpent: uraeus(s,x,y+1.5*k,.85*k)
def c_lune(s,x,y,k=1,r=8):
    X,Y,F=loc(x,y-r*k,k);m=(np.hypot(X,Y)<r+3)&(np.hypot(X,Y+4.6)>r+1.4)&(Y>-3);s.pose(m,'or',s.vol(m,2*k,amb=2.8),1);m=np.hypot(X,Y+1.6)<r-.6;s.pose(m,'argent',s.vol(m,r*k,amb=3)-.9*(ell(X,Y,2,0,2,1.6)|ell(X,Y,-2.4,-4,1.6,1.2)|ell(X,Y,2.4,-5,1,1)),1)
def nemes(s,x,y,k=1,a='or',b='lapis',dos=0,b_=31):
    """nemes raye ; dos=1 avant le visage, puis dos=0"""
    X,Y,F=loc(x,y,k);C=s.masque(F(sym([(4,-20.6),(11,-18.6),(15,-12),(19,-1),(22.5,9),(20,13.4),(14.6,13.6),(13.6,b_)])))
    if dos: s.pose(C,b,1.3,1);return
    m=C&~((np.abs(X)<11.6)&(Y>-9.6+.02*X*X)&(Y<18))&~((np.abs(X)<7.4)&(Y>15));t=s.vol(m,6*k,amb=2.4);v=np.where(np.abs(X)<14.6,np.where(Y<-6,np.hypot(X*.8,Y-4)*.62,Y*.6-np.abs(X)*.12),Y*.55+np.abs(X)*.36);q=v%1.9<1.05;s.pose(m,a,t,1);s.pose(m&q,b,t,0);s.pose(m&(Y>-12.4+.02*X*X)&(Y<-9)&(np.abs(X)<13.4),'or',4.2-.08*X,0)
def bandeau(s,x,y,k=1,r='or',gemmes='cornaline',e=2.4,l=17):
    X,Y,F=loc(x,y,k);m=(np.abs(X)<l)&(np.abs(Y-.018*X*X)<e/2);s.pose(m,r,3.8-.1*X,1);[s.pose(m&(np.abs(X-i*4)<1)&(np.abs(Y-.018*X*X)<e/2-.4),gemmes if i%2==0 else 'turquoise',3.6,0) for i in range(-4,5)] if gemmes else 0
def calotte(s,x,y,k=1,r='lapis'):
    """calotte lisse et ajustee de Ptah ; y : hauteur des yeux"""
    X,Y,F=loc(x,y,k);m=s.masque(F([(0,-19.6)]+sym([(8,-18),(12.6,-11.6),(13.8,-3),(12.6,-1),(11.4,-5.6),(7.6,-9.6)])));s.pose(m,r,s.vol(m,8*k,amb=2.5),1);s.ligne(spl(F([(-12.4,-1.4),(-11,-6),(-7.4,-9.8),(0,-10.6),(7.4,-9.8),(11,-6),(12.4,-1.4)]),40),R['or'][4],2)
def meche_enfant(s,x,y,k=1,r='jais',q=1):
    """tresse de l'enfance, sur le cote"""
    F=loc(x,y,k,q)[2];[f(s,F([(13+.5*i-3,-9+4.6*i),(14.4+.5*i,-11.6+4.6*i),(17.4+.4*i,-9+4.6*i),(14.6+.5*i,-4+4.6*i)]),r,3*k,2.8) for i in range(8)];f(s,F([(14,26),(20.6,26),(20,29.6),(14.6,29.6)]),'or',2*k,2.6,lisse=False);f(s,F([(11,-11),(17,-11.6),(17.4,-8),(11.6,-7.6)]),'or',2*k,2.7,lisse=False)
def leopard(s,x,y,k=1):
    """peau de panthere nouee sur les epaules"""
    X,Y,F=loc(x,y,k);m=f(s,F([(-32,26),(-14,23),(0,30),(14,23),(32,26),(32,44),(-32,44)]),'fauve',9*k,2.4,mat='lionne')
    for a,b,c in rr(5).random((46,3)):
        p=F([(-31+62*a,25+13*b)])[0];d=np.hypot((xx-p[0]),(yy-p[1])*1.2)/k;s.pose(m&(d<1.7)&((d>.8)|(c>.6)),'brunf',2-.9*(c<.5),0)
def ruban(s,x,y,k=1,r='cornaline',q=1): bandeau(s,x,y,k,r,None,1.9);[s.meche(*loc(x,y,k,q)[2]([(16,3),(20+3*i,9),(19+5*i,20+3*i)]),3*k,1.8,r,3) for i in(0,1)]
def oreilles_vache(s,x,y,k=1,r='fauve',int_='rosee'):
    """oreilles de vache d'Hathor et Bat, a hauteur des yeux"""
    for q in(-1,1): X,Y,F=loc(x,y,k,q);f(s,F([(11.4,-2.4),(16,-5.6),(22.5,-4.8),(26,-.6),(21,3.6),(15,4),(11.6,2)]),r,3*k,2.6 if q<0 else 2);f(s,F([(14.4,-1),(18,-2.8),(23,-1),(18.6,1.8),(14.8,1.8)]),int_,2*k,2.3,cont=0)
def coiffe_vautour(s,x,y,k=1,cols=('or','lapis','or','turquoise'),l=18.4):
    """depouille de vautour : ailes repliees sur les tempes, tete au front ; se pose sur une perruque ; y : hauteur des yeux"""
    X,Y,F=loc(x,y,k);m=s.masque(F(sym([(4,-22.4),(12.5,-20),(l-.6,-11),(l+.6,1),(l+1.6,12),(l-3,17),(12.4,9),(11.4,-3)])+[(0,-11)]));m&=~((np.abs(X)<11.3)&(Y>-10+.02*X*X));t=s.vol(m,6*k,amb=2.4)
    D=np.hypot(X,(Y+9)*.9);A=np.arctan2(X,-(Y+9)-.01);ph=np.where(Y>-9,Y*.42+np.abs(X)*.12,(np.abs(X)-6)*.3-.9);n=np.floor(ph+.0).astype(int);g=np.where(Y>-9,np.abs(X)/2.3+.5*(n%2),A*4.6+.5*(n%2))%1;v=ph-np.floor(ph)
    s.pose(m,'or',t,1)
    for i,c in enumerate(cols): s.pose(m&(n%len(cols)==i),c,t-1.4*(v+.9*(g-.5)**2*4*.35>.86)-1.2*(np.abs(g-.0)<.12)+.5*(v<.3),0)
    f(s,F([(-3,-9),(-3.4,-14),(-1,-18.6),(2.6,-19),(5.6,-16),(6.6,-12),(5,-9.6),(4.4,-12.6),(2.4,-13),(3,-9)]),'or',2.4*k,2.9);s.px([x+1.6*k],[y-15.8*k],R['noir'][0],2)
# ================================================================= tetes d'animaux
# (x,y) = centre du crane, k = taille (1 : comme une tete humaine), sx = sens du museau (-1 gauche) pour les profils
def oeil_b(s,x,y,k=1,iris='or',sx=1,a=0,w=3.2,h=2.1,fente=None,kohl=2.6,larme=0,pau='chacal',blanc=0):
    """oeil d'animal cerne de khol ; +X vers le museau ; fente : 'v' chat, 'h' belier, None rond ; larme : trait sous l'oeil"""
    X,Y,F=loc(x,y,k,sx,a);n=R['noir'][0];b=np.clip(1-np.abs(X/w)**2,0,1);ht,bs=-h*b**.7,h*.8*b**.8;o=(np.abs(X)<w)&(Y>ht)&(Y<bs);c=nd.binary_dilation(o,iterations=max(1,int(round(.42*k*Z)+.5)));s.c[c]=n
    if kohl: s.c[(X<0)&(X>-w-kohl)&(np.abs(Y-.2*(X+w)*-1-.1)<.62+.12*(X+w))&(X<-w*.7)]=n;s.c[(X>w*.8)&(X<w+1.5)&(np.abs(Y-.55*(X-w)-.2)<.45)]=n
    if larme: s.c[(Y>0)&(Y<h+larme)&(np.abs(X-w*.55-.16*Y)<.62)]=n
    if FERME[0]: s.pose(o,pau,3.6-.9*(Y>0),0);s.c[(np.abs(X)<w)&(Y>bs-.8)&(Y<bs+.3)]=n;return
    s.pose(o,iris,3.6+1.3*(Y>0)-1.2*(Y<ht+.8),0)
    if blanc: s.pose(o&(np.abs(X)>w*.62),'lin',4.4,0)
    s.c[o&(np.abs(X)<(.62 if h>1.6 else .5)*(1-(Y/h)**2)+.18 if fente=='v' else (np.abs(Y)<.55)&(np.abs(X)<w*.55) if fente=='h' else np.hypot(X,Y+.1)<h*.55)]=n;s.px([x-.9*k],[y-.95*k],R['lin'][6],2 if k>.7 else 1)
def _bouche(s,F,P,l=1): s.ligne(spl(F(P),30),R['noir'][0],l)
def ibis(s,x,y,k=1,sx=-1,r='ibis',iris='cornaline',cou=1):
    """ibis sacre : crane nu et noir, long bec courbe vers le bas (portee 34 k)"""
    X,Y,F=loc(x,y,k,sx)
    if cou: m=f(s,F([(-8,0),(-9.4,12),(-12,30),(9,30),(5,16),(6.6,4)]),r,6*k,2.2);[pli(s,F([(-9.4-.3*i,7+3.6*i),(-2,9.4+3.6*i),(5.6,7+3.6*i)]),r,.6*k,1.2) for i in range(6)]
    B=spl(F([(6,.6),(14,-.2),(22,2.6),(29,9.6),(33,20)]),90);m=np.zeros(SH,bool);v=np.zeros(SH);w=np.zeros(SH);D=np.gradient(B,axis=0);D/=np.hypot(D[:,0],D[:,1])[:,None]
    for i,q in enumerate(B): d=np.hypot(xx-q[0],yy-q[1]);e=d<(3.9-2.7*(i/90)**.8)*k;m|=e;c=((xx-q[0])*-D[i,1]+(yy-q[1])*D[i,0])/k*sx;w=np.where(e,c,w);v[e]=i
    s.pose(m,'brunf' if r=='creme' else 'chacal',2.9-.62*w-.012*v+.8*(v%9<1.4)*(v<40),1);s.c[m&(np.abs(w-.5)<.32)&(v<84)]=R['noir'][0]
    m=f(s,F([(-10.4,-1.6),(-7,-8.6),(0,-10.6),(6.6,-8),(10.4,-3),(10.4,2.6),(5,6.6),(-3,7.4),(-9,4.4)]),r,7*k,2.5,mat='pierre');[pli(s,F([(-8,-1+3*i),(-4,1+3*i),(1,4.4+1.6*i)]),r,.5*k,.9) for i in range(2)];pli(s,F([(8,-5),(9.4,-.4),(8,4)]),r,.7*k,1.4);_bouche(s,F,[(11,1.8),(6,2.6),(2.4,3.6)])
    oeil_b(s,*F([(2.4,-2.6)])[0],k,iris,sx,0,3,2.2,None,3.4,pau=r)
def chacal(s,x,y,k=1,sx=-1,r='chacal',iris='or',int_='rosee',cou=1):
    """chacal : museau fin, stop doux, oreilles hautes et droites"""
    X,Y,F=loc(x,y,k,sx)
    if cou: f(s,F([(-10,0),(-12,14),(-15,31),(10,31),(7,16),(6,6)]),r,8*k,2.1,mat='loup')
    f(s,F([(-1.6,-7),(-1,-19),(3.4,-31),(7.2,-21),(6.6,-8)]),r,3*k,2.1);f(s,F([(1.6,-10),(1.8,-19),(3.8,-26),(5.4,-19),(5,-9)]),int_,2.4*k,1.5,cont=0)
    m=f(s,F([(-12,6),(-12,-4),(-7,-10.6),(0,-11.6),(6.6,-8.6),(11,-5),(19,-3),(26,-1.8),(29.6,.2),(29.4,3.4),(26,5.6),(18,7.2),(11,10),(4,13.6),(-5,15)]),r,8*k,2.4,4.4,mat='loup')
    module(s,m&(Y>4.6)&(X>7),r,-1);module(s,m&(np.abs(Y+4.6-.13*X)<1)&(X>8)&(X<26),r,1);pli(s,F([(-8,-2),(-6,4),(0,9),(5,10)]),r,.7*k,1.1);pli(s,F([(9.6,-3.8),(10.6,-.6),(9,2)]),r,.6*k,.9)
    f(s,F([(-11,-4),(-12.6,-18),(-8,-33),(-2.4,-22),(-.4,-9)]),r,3.6*k,2.6);f(s,F([(-8.4,-7),(-9.4,-18),(-7.4,-27),(-4.4,-20),(-3,-9)]),int_,2.6*k,2,cont=0);[s.meche(*F([(-8.6+2*i,-6),(-8+1.6*i,-11),(-8+1.2*i,-17+2*i)]),1.8*k,.6,r,3.6,0) for i in range(3)]
    f(s,F([(26.4,-2.2),(29.4,-1.6),(31,.8),(29,2.8),(26.8,1)]),'noir',2*k,2.6);_bouche(s,F,[(29,3.4),(22,4.6),(14,5),(9.4,3.4)],2 if k>.8 else 1);[s.px(*F([(15+3*i,1.4+.5*(i%2))])[0],R[r][1]) for i in range(4)]
    oeil_b(s,*F([(5.4,-3.4)])[0],k,iris,sx,.12,3.1,1.9,None,4,1.6,pau=r)
def faucon(s,x,y,k=1,sx=-1,r='brunf',clair='creme',iris='or',bec='chacal',cou=1,mous='brunf'):
    """faucon pelerin : bec crochu, cire jaune, moustache sous l'oeil"""
    X,Y,F=loc(x,y,k,sx)
    if cou:
        m=f(s,F([(-11,4),(-14,16),(-16,31),(12,31),(9,16),(8,6)]),clair,9*k,2.2)
        for j in range(8):
            for i in range(-7,7): a,b=F([(i*3+1.5*(j%2),10+2.9*j)])[0];s.pose(m&(np.abs(np.hypot(xx-a,yy-b)-1.5*k)<.4*k)&(yy>b),r,2.4,0)
    f(s,F([(9.6,1),(15.6,2.6),(15,5.4),(10,6.4),(7,4)]),bec,2*k,2);f(s,F([(9,-6.8),(14.6,-7),(19.4,-3.6),(21,2),(19.2,7.4),(17.4,3.6),(12.6,2.8),(8.6,3)]),bec,4*k,2.8,4.6)
    f(s,F([(9,-7),(13.6,-7.2),(14.6,-3),(12.6,1.6),(9,2)]),'or',2.4*k,2.6);s.px(*F([(12.6,-4)])[0],R['noir'][0],2)
    m=f(s,F([(-13,4),(-13.4,-5),(-8,-12.6),(1,-14.4),(8.6,-11),(11.6,-6),(11,2),(8,8),(2,13.6),(-8,15)]),clair,9*k,2.6);g=.6*np.sin(X*1.9)
    s.pose(m&((Y<-3.6+.26*X+g*.5)&(X<14)|(X<-7.4+.25*np.abs(Y-2)+g)),r,s.vol(m,9*k,amb=2.6,mat='loup')-1*((np.floor((X+Y)/2.1)+np.floor((X-Y)/2.1))%3<1),0)
    f(s,F([(2,-1),(9,-1),(8.6,3),(6.6,9),(4,14),(3.4,8),(1,4)]),mous,3*k,2.2,cont=0);_bouche(s,F,[(18,3.4),(12,3.2),(7.6,3.2)])
    oeil_b(s,*F([(4.6,-4.2)])[0],k*1.08,iris,sx,.05,3.1,2.5,None,4.4,pau=r)
def crocodile(s,x,y,k=1,sx=-1,r='croco',ventre='papier',iris='or',g=2.4,cou=1):
    """crocodile du Nil : museau long et bossele, dents visibles gueule fermee ; g : ouverture"""
    X,Y,F=loc(x,y,k,sx)
    if cou: m=f(s,F([(-11,0),(-14,16),(-17,31),(11,31),(8,16),(4,8)]),r,8*k,2);ecailles(s,m,r,X+40,Y+40,3.4,1);v=s.masque(F([(3,12),(7,31),(12,31),(8,12)]))&m;s.pose(v,ventre,3-.9*(Y%2.6<.7),0)
    J=lambda P:[(a,b+g*max(0,a)/30) for a,b in P]
    f(s,F(J([(-10,6),(2,7),(12,5.4),(22,4.6),(31,4.4),(34,6),(31,8.8),(20,10.6),(8,14),(-5,15.4)])),ventre,5*k,2,mat='creme');m=f(s,F(J([(-10,5),(2,6.4),(12,5),(22,4.2),(31,4),(33,5.4),(22,6.6),(10,8.4),(0,11),(-9,11)])),r,3*k,1.9,cont=0)
    for i in range(9): a=6+3.1*i;s.meche(*F(J([(a,6.2-.05*i),(a+.3,4),(a+.4,2.2-.1*i)])),1.9*k,.6,'lin',4.4,1)
    m=f(s,F([(-13,8),(-13,-3),(-8,-7.6),(-3,-8.4),(1,-10.4),(5.4,-8.6),(9,-4.4),(17,-2.6),(25,-2.8),(29.6,-5),(34,-3.6),(36,0),(33.4,3),(28,2.4),(23,3.4),(16,3),(10,5),(2,7),(-5,10)]),r,7*k,2.6,4.6);ecailles(s,m&(X<11),r,X+40,Y+40,3.1,1);ecailles(s,m&(X>=11)&(Y<1.6),r,X+40,Y+40,2.2,.9);module(s,m&(Y>.4+.02*(X-14)**2*.3)&(X>8),r,.9)
    for a,b in((-9,-6.6),(-5,-8),(12,-4.2),(16,-3.2),(20,-3)): f(s,F([(a-1.6,b+1),(a,b-1.7),(a+1.8,b+1)]),r,1.4*k,3)
    s.px(*F([(32.4,-3)])[0],R['noir'][0],2);[s.meche(*F([(a,1.8+.4*(i%2)),(a+.3,4),(a+.4,6.4+.5*(i%3))]),2.2*k,.6,'lin',4.8,1) for i,a in enumerate((8,11.6,15,18.6,22,25.6,29,32))]
    f(s,F([(-3.4,-7),(-1,-10.8),(4,-11),(7.4,-7.6),(7,-4),(1,-2.6),(-3,-4)]),r,3*k,3);oeil_b(s,*F([(2.2,-6.6)])[0],k*.95,iris,sx,0,3,2.1,'v',3,pau=r)
def _museau_felin(s,X,Y,F,k,y,l,h,clair,nez,moust=1):
    for q in(-1,1): f(s,ell(X,Y,q*l*.86,y,l,h),clair,3.6*k,2.9 if q<0 else 2.3,cont=0)
    s.c[(np.abs(X)<.35)&(Y>y-h*.7)&(Y<y+h*.72)]=R['noir'][1];q=np.abs(X);s.c[(np.abs(Y-(y+h*.72+.5-1.6*((q-l*.75)/l)**2*1.2))<.42)&(q<l*1.55)]=R['noir'][0]
    f(s,F([(-l*.62,y-h*.98),(0,y-h*1.16),(l*.62,y-h*.98),(l*.34,y-h*.36),(0,y-h*.1),(-l*.34,y-h*.36)]),nez,2*k,2.6)
    for q in(-1,1):
        for i in range(3): s.px(*F([(q*(l*.7+i*l*.34),y+(.2*h if i%2 else -.1*h))])[0],R['noir'][1],1)
        if moust: [s.ligne(spl(F([(q*l*1.3,y-.3+1.1*i),(q*l*2.3,y-1.6+1.6*i),(q*l*3.2,y-1+2.4*i)]),14),R['lin'][5],1) for i in range(3)]
def lionne(s,x,y,k=1,r='fauve',clair='creme',iris='or',colere=1,gueule=0):
    """lionne de face, sans criniere : oreilles rondes, larmier noir ; gueule=1 : crocs decouverts"""
    X,Y,F=loc(x,y,k)
    for q in(-1,1):
        G=loc(x,y,k,q)[2];f(s,G([(6.6,-13),(8.6,-19.6),(14,-21.4),(18.4,-17),(17.6,-10.6),(13,-7)]),r,3.4*k,2.6 if q<0 else 2);f(s,G([(9.4,-13),(10.8,-17.4),(14.2,-18.4),(16,-14.8),(14.4,-10.6)]),'brunf',2.4*k,1.8,cont=0);[s.meche(*G([(9.4+i*1.4,-9.6),(10.6+1.6*i,-13),(12+1.7*i,-15.8+i)]),2*k,.6,clair,3.4,0) for i in range(3)]
        [s.meche(*G([(12-.6*i,-2+4*i),(17-.4*i,3+4*i),(16.4-1.6*i,10+4*i)]),6*k,1.4,r,(2.7 if q<0 else 2.1)-.1*i) for i in range(4)]
    m=f(s,F(sym([(7,-17.4),(13,-11.4),(15,-3),(13.4,5),(10,11),(7.6,17),(3.4,19.6)])),r,9*k,2.5,4.4,mat='lionne');module(s,(np.abs(X)>4)&m&(np.abs(Y+9.6-.22*np.abs(X))<.7),r,-1)
    f(s,F(sym([(2.8,-12),(3.2,-3),(4.8,5),(3,9)])),r,3.4*k,3.2,cont=0);[pli(s,F([(q*(1.4+i*2),-16+i*.6),(q*(1.6+i*2.2),-13),(q*(1+i*1.4),-10)]),r,.5*k,1) for q in(-1,1) for i in range(2)]
    for q in(-1,1):
        G=loc(x,y,k,q)[2];f(s,G([(4.4,1.4),(10,2.4),(12,5),(8,7),(5,5.4)]),clair,2.4*k,2.6 if q<0 else 2,cont=0);oeil_b(s,*G([(7.2,-2.6)])[0],k,iris,-q,-.3*0-.22*colere,3.7,2.1,None,2.6,3.4,pau=r)
        if colere: s.meche(*G([(3,-3.4),(7,-6.6),(13,-8)]),3.4*k,1,r,3.6 if q<0 else 2.8)
    f(s,F(sym([(3.6,15.4),(3,19.6)])),clair,3*k,2.5)
    if gueule: f(s,F(sym([(6,12.6),(6.4,17),(3,20.4)])),'rouge',3*k,1.4,force=1.4);[s.meche(*loc(x,y,k,q)[2]([(4.2,13),(4.3,16),(3.8,18.4)]),2.4*k,.7,'lin',5) for q in(-1,1)];[s.meche(*loc(x,y,k,q)[2]([(3,20.4),(3.1,18.6),(2.8,17)]),1.8*k,.6,'lin',4.6) for q in(-1,1)]
    _museau_felin(s,X,Y,F,k,11,5,4.2,clair,'cornaline' if r!='fauve' else 'rosee',1)
def chatte(s,x,y,k=1,r='mau',clair='mau',iris='turquoise',boucles=1,raies='brunf'):
    """chatte de face : grandes oreilles pointues, yeux verts fendus, anneaux d'or, raies en M"""
    X,Y,F=loc(x,y,k)
    for q in(-1,1):
        G=loc(x,y,k,q)[2];f(s,G([(2.6,-10.6),(5,-20),(9.6,-29),(13.2,-20),(14,-6),(9,-5)]),r,3.6*k,2.8 if q<0 else 2.1);f(s,G([(5.4,-11),(7,-19),(9.6,-24.6),(11.6,-18),(11.6,-8.6)]),'rosee',2.6*k,2,cont=0);[s.meche(*G([(5.4+1.5*i,-8.6),(6+1.6*i,-13),(6.8+1.4*i,-18+i)]),1.8*k,.5,clair,4.4,0) for i in range(3)]
    m=f(s,F([(0,-14)]+sym([(6,-13.6),(12,-9.4),(14.6,-1),(13.4,6),(8.4,11.6),(3.4,14.6)])),r,8*k,2.8,4.2,mat='loup');A=np.abs(X)
    for b,c,w in(((0,-13.4),(0,-6),.5),((2.8,-13),(2.2,-7.4),.55),((5.6,-12),(6.4,-7),.6)): [s.meche(*loc(x,y,k,q)[2]([b,((b[0]+c[0])/2+.3,(b[1]+c[1])/2),c]),1.5*k,.6,raies,2,0) for q in(-1,1)]
    for q in(-1,1):
        G=loc(x,y,k,q)[2];[s.meche(*G([(13.4-i*.8,1.6+3*i),(10.6-i*.6,2.8+3*i),(8-i*.4,2.6+2.6*i)]),1.6*k,.5,raies,2,0) for i in range(3)]
        oeil_b(s,*G([(6.1,-1.6)])[0],k,iris,-q,-.28,4,2.7,'v',2.6,pau=r)
        if boucles: (anneau(s,*G([(14,-6)])[0],3*k) if q>0 or boucles>1 else 0)
    f(s,F(sym([(1.7,-4),(1.7,2),(2.6,6)])),r,2.4*k,3.4,cont=0);_museau_felin(s,X,Y,F,k,8.6,3.3,3.,clair,'rosee')
def belier(s,x,y,k=1,cornes='torses',r='belier',iris='or',laine='creme',l=33):
    """belier de face ; cornes : 'torses' (longues, horizontales, ondulees : Khnoum), 'enroulees' (Amon), None"""
    X,Y,F=loc(x,y,k)
    if cornes=='torses': cornes_belier(s,x,y-13*k,1.15*k,'corne',l/1.15)
    for q in(-1,1): G=loc(x,y,k,q)[2];f(s,G([(7,-7),(14,-8.4),(21,-5),(24,0),(18,1),(11,-1)]),r,3*k,2.7 if q<0 else 2.1);f(s,G([(11,-5.4),(16,-5.6),(21,-2),(16,-1.6)]),'rosee',2*k,2,cont=0)
    m=f(s,F(sym([(7,-16),(10.6,-9),(10,-1),(7.4,8),(7,15),(5,20),(2,21.6)])),r,7*k,2.5,4.4,mat='loup');f(s,F(sym([(3.4,-8),(3.6,2),(4.4,11),(2.6,14)])),r,3.6*k,3.3,cont=0)
    for q in(-1,1):
        G=loc(x,y,k,q)[2];module(s,m&ell(X*q,Y,6.4,4.4,1.7,5),r,-1);oeil_b(s,*G([(6.9,-3.8)])[0],k*.98,iris,-q,.1,3.2,2.2,'h',3,pau=r);s.meche(*G([(3.6,-5.6),(7,-8.4),(11,-6.6)]),2.6*k,1,r,3.6 if q<0 else 2.8)
        s.meche(*G([(1,17.4),(3.2,16.4),(4.4,13.8)]),1.8*k,.7,'noir',1.6,0)
    _bouche(s,F,[(-5,19),(-2,18.4),(0,17.4),(2,18.4),(5,19)]);s.ligne(F([(0,15.4),(0,17.4)]),R['noir'][1],1)
    for j,n in((0,5),(1,6),(2,5)):
        for i in range(n): u=(i/(n-1)*2-1);a,b=F([(u*(6.4+j*1.2),-18.6+j*3.4+1.6*u*u)])[0];disque_(s,a,b,2.5*k,laine,2.6-.3*u);s.ligne([(a-.8*k,b),(a+.2*k,b-.6*k),(a+.6*k,b+.5*k)],R[laine][2],1)
    if cornes=='enroulees':
        for q in(-1,1):
            G=loc(x,y,k,q)[2];Q=spl(G([(4,-13)]+[(14.4+(11.4-.92*i)*.86*math.cos(-2.35+i*.6),-1.6+(12.4-1.*i)*math.sin(-2.35+i*.6)) for i in range(12)]),150);v=np.full(SH,-1.);m=np.zeros(SH,bool)
            for i,a in enumerate(Q): e=np.hypot(xx-a[0],yy-a[1])<(3.7-2.8*(i/150)**1.2)*k;v[e]=i;m|=e
            t=s.vol(m,3*k,amb=2.9)-1.1*((v/6.5)%1<.26)-.012*v;s.pose(m,'corne',t,1);g=np.zeros(SH,bool)
            for ax_ in(0,1): g|=np.abs(v-np.roll(v,1,ax_))>18
            s.c[g&m]=R['corne'][1]
def hippo(s,x,y,k=1,r='hippo',iris='or',g=5.5,rose='rosee'):
    """hippopotame de face : mufle enorme, narines hautes, defenses ; g : ouverture de la gueule"""
    X,Y,F=loc(x,y,k)
    for q in(-1,1): G=loc(x,y,k,q)[2];f(s,G([(6.4,-14),(7.4,-20),(11,-21.6),(14,-18.6),(12,-13)]),r,2.6*k,2.7 if q<0 else 2);f(s,G([(8.4,-15.6),(9.4,-18.8),(12,-18),(11,-14.6)]),rose,1.6*k,2,cont=0)
    if g:
        f(s,F(sym([(13,16),(15,17+g),(12,23.6+g),(5,26+g)])),r,5*k,2);f(s,F(sym([(11.6,15),(12.4,17+g),(9,20.4+g),(4,21.4+g)])),'rouge',4*k,1.6,force=2.4);f(s,F(sym([(5,17+g*.5),(6,20+g),(3,21.2+g)])),rose,3*k,2.5,cont=0)
        for q in(-1,1): G=loc(x,y,k,q)[2];s.meche(*G([(9.2,21.4+g),(10.6,18+g*.6),(8.8,14.6+g*.3)]),4*k,1.4,'corne',4);[s.meche(*G([(1.4+2.6*i,21.4+g),(1.5+2.6*i,20+g),(1.4+2.6*i,18+g)]),2*k,1.2,'lin',4.2) for i in(0,1)]
    m=f(s,F(sym([(6,-17),(10.4,-13),(11.8,-5),(11.6,2),(14,9)])),r,8*k,2.5,mat='pierre');f(s,F(sym([(3.6,-12),(4,-3),(6,6)])),r,4*k,3.1,cont=0)
    m=f(s,F(sym([(5,.6),(12,2),(17.4,7.6),(18.4,14),(14,18.4),(6,17.2)])),r,8*k,2.6,4.4)
    for q in(-1,1):
        G=loc(x,y,k,q)[2];f(s,G([(4.6,4.6),(7.6,1.8),(11,3.6),(11.4,8),(8,10),(5,8.4)]),r,2.6*k,3.2,cont=0);s.pose(ell(X*q,Y,8.2,5.6,1.9,1.4),'noir',1,0);[s.px(*G([(8+3*(i%3),11.6+2.4*(i//3))])[0],R[r][1],2) for i in range(6)];f(s,G([(4.6,-7.6),(7.4,-12.6),(12,-11.4),(12.8,-6.4),(9,-3.6)]),r,3*k,2.9 if q<0 else 2.3);oeil_b(s,*G([(8.6,-7.8)])[0],k*.9,iris,-q,0,3,2,None,2.4,pau=r);pli(s,G([(5,-2.6),(8.6,-1.4),(12,-3)]),r,.6*k,1.1)
    pli(s,F([(-8,14.6),(0,13),(8,14.6)]),r,.6*k,.9)
def grenouille(s,x,y,k=1,r='verre',ventre='papier',iris='or'):
    """grenouille de face : yeux en dome, bouche immense"""
    X,Y,F=loc(x,y,k);f(s,F(sym([(8,1),(17,4),(17.6,12),(11,18.4)])+[(0,2)]),ventre,8*k,2.7);[pli(s,F([(-12+i,13+2*i),(0,15.4+2*i),(12-i,13+2*i)]),ventre,.5*k,.8) for i in range(2)]
    m=f(s,F([(0,-8.6)]+sym([(8,-9),(14,-6),(18.4,0),(20,5.6),(12,10)])),r,8*k,2.6);[s.pose(ell(X,Y,a,b,c,c*.75)&m,r,1.9,0) for a,b,c in((-3,-6,1.8),(4,-3.4,2.2),(-9,1.6,1.7),(12,2.6,1.8),(-14.4,4,1.2),(1,2,1.2))]
    s.ligne(spl(F([(-20,5),(-12,9),(0,10.6),(12,9),(20,5)]),40),R['noir'][0],2);s.px(*F([(-2,.6)])[0],R['noir'][0],2);s.px(*F([(2,.6)])[0],R['noir'][0],2)
    for q in(-1,1): G=loc(x,y,k,q)[2];f(s,ell(X*q,Y,10.4,-8.6,6.6,6.4),r,5*k,2.8 if q<0 else 2.3);oeil_b(s,*G([(10.8,-9)])[0],k*1.1,iris,-q,0,3.7,3.1,'h',0,pau=r)
def cobra(s,x,y,k=1,r='or',iris='cornaline',motif=('lapis','turquoise','cornaline'),langue=1):
    """cobra dresse de face, capuchon ouvert"""
    X,Y,F=loc(x,y,k);m=f(s,F(sym([(5,-8),(12,-3),(18,7),(18.6,18),(14,28),(10,36),(10,48)])),r,9*k,2.3,mat='or');A=np.abs(X)
    c=m&(A<5.4-.02*(Y-10));s.pose(c,'papier',3.7-.12*X-1.6*((Y%3)<.7),0);s.c[m&(np.abs(A-5.8+.02*(Y-10))<.35)]=R['noir'][0];v=(Y+.55*A)/3.6;n=np.floor(v).astype(int);z=nd.binary_erosion(m,iterations=int(1.7*Z*k))&(A>6.6)
    for i,q in enumerate(motif): s.pose(z&(n%3==i)&(v%1>.18),q,3.6-.09*X-.9*(v%1>.8),0)
    f(s,F(sym([(5,-19.4),(8.4,-14),(8.6,-8),(5.4,-2.6),(2.4,-.4)])),r,6*k,2.8,4.4);pli(s,F([(-3,-18),(0,-14),(3,-18)]),r,.5*k,1);_bouche(s,F,[(-5,-4.6),(0,-3),(5,-4.6)]);[s.px(*F([(q*1.4,-6)])[0],R['noir'][0]) for q in(-1,1)]
    if langue: s.ligne(F([(0,-1),(0,4)]),R['rouge'][4],1);s.ligne(F([(0,4),(-1.6,7)]),R['rouge'][4],1);s.ligne(F([(0,4),(1.6,7)]),R['rouge'][4],1)
    for q in(-1,1): oeil_b(s,*loc(x,y,k,q)[2]([(5.2,-10.6)])[0],k*.86,iris,-q,-.35,3,1.9,'v',2,pau=r)
def vautour(s,x,y,k=1,sx=-1,r='rosee',plumes='brunf',iris='brunf',cou=1):
    """vautour fauve : tete et cou nus, collerette de duvet"""
    X,Y,F=loc(x,y,k,sx)
    if cou:
        f(s,F([(-8,0),(-11,12),(-8,24),(8,24),(4,13),(6,4)]),r,5*k,2.2);[pli(s,F([(-10+.2*i,8+3.4*i),(-3,9.6+3.4*i),(4.6,8+3.4*i)]),r,.6*k,1.1) for i in range(4)]
        for j in range(3): [s.meche(*F([(-13+3*i,17+3*j),(-15+3.4*i,21+3*j),(-14.6+3.5*i,27+4*j)]),5*k,1.4,'creme' if j<2 else plumes,2.9) for i in range(10)]
    f(s,F([(7,1),(14,2.8),(17,4.4),(13,7),(7,6)]),'chacal',2*k,2);f(s,F([(7,-6),(14,-6.4),(20.6,-3.4),(23,2.4),(21.4,8.4),(19,4.6),(13.6,3),(7,3)]),'chacal',4*k,2.9,4.6);f(s,F([(7,-6.4),(12.4,-6.8),(13.6,-2),(11,2.6),(7,2.6)]),'corne',2.4*k,2.3)
    f(s,F([(-10,2),(-9,-6.6),(-2,-10.6),(5,-9),(9.6,-4.6),(9,2.4),(3,7),(-5,7.6)]),r,7*k,2.6);poils(s,[F([(-9+2.4*i,-7-1.6*math.sin(i*.8)),(-9.6+2.4*i,-9.4-1.6*math.sin(i*.8)),(-11+2.6*i,-11-1.6*math.sin(i*.8))]) for i in range(5)],'creme',1.8*k,3.4);s.px(*F([(11,-3)])[0],R['noir'][0],2);_bouche(s,F,[(19,4),(12,3),(5,3.4)]);pli(s,F([(-6,2),(-2,5),(3,5)]),r,.5*k,1)
    oeil_b(s,*F([(3,-3)])[0],k,iris if iris!='brunf' else 'or',sx,0,2.8,2,None,3,pau=r)
def taureau_e(s,x,y,k=1,r='taureau_n',tache=1,iris='or',cornes='corne'):
    """taureau Apis de face : robe noire, triangle blanc au front"""
    X,Y,F=loc(x,y,k)
    for q in(-1,1): G=loc(x,y,k,q)[2];f(s,G([(8,-14),(14,-14.6),(18.4,-19),(18.6,-26.6),(21.4,-20),(19.4,-12.6),(13.6,-9.6),(8,-9.6)]),cornes,2.8*k,2.8 if q<0 else 2.3);f(s,G([(9,-8),(16,-9),(22.6,-5.6),(23,-2),(16,-1),(10,-3)]),r,3*k,2.9 if q<0 else 2.2);f(s,G([(13,-6),(18,-6),(21,-4),(16,-2.8)]),'rosee',2*k,1.8,cont=0)
    m=f(s,F(sym([(8,-16.4),(12,-9),(10.6,1),(8.4,9),(9.8,15),(8,20.6),(3.4,22.6)])),r,8*k,2.6,4.4,mat='loup')
    if tache: f(s,F([(-6,-14),(0,-12.6),(6,-14),(2.4,-5),(0,2),(-2.4,-5)]),'lin',4*k,2.8,3,cont=0)
    f(s,F(sym([(5,9.6),(9.4,13),(9,19),(4.6,22.2)])),'rosee',5*k,2.1,cont=0);[pli(s,F([(q*4,-15),(q*5,-18),(q*2,-20)]),r,.5,1) for q in(-1,1)]
    for q in(-1,1): G=loc(x,y,k,q)[2];oeil_b(s,*G([(7.6,-4)])[0],k,iris,-q,.12,3.2,2.2,None,2.4,pau=r);s.meche(*G([(6,15.6),(4,14.6),(3.6,12.6)]),2.4*k,.8,'noir',1.4,0);pli(s,G([(4,-7.4),(8,-8.6),(12,-6.4)]),r,.7*k,1)
    _bouche(s,F,[(-6,20),(0,18.6),(6,20)])
def babouin(s,x,y,k=1,r='babouin',face='rosee',iris='or',gueule=0):
    """babouin hamadryas de face : grande cape argentee, museau long et nu ; gueule=1 : crocs"""
    X,Y,F=loc(x,y,k)
    for j in range(4):
        for q in(-1,1): [s.meche(*loc(x,y,k,q)[2]([(3+1.2*i-j*.4,-17+2.6*i+j),(14+1.*i-j*1.6,-17+4.4*i+j),(17.4+.8*i-j*2-.12*i*i,-3+5*i+2*j)]),5.4*k,1,r,(3.2 if q<0 else 2.6)-.12*i+.15*j) for i in range(6)]
    f(s,F([(0,-23)]+sym([(9,-21),(15,-13),(14,-4),(9,2)])),r,9*k,2.4,mat='loup');f(s,F(sym([(6,-15),(9.6,-8),(8.6,0),(8,8),(8.4,13),(5,17.4)])),face,6*k,2.2,cont=1);f(s,F(sym([(2.6,-5),(3.4,4),(4.6,10)])),face,3*k,3.2,cont=0)
    [s.meche(*F([(u*5,-22),(u*10,-18),(u*10,-10.6+2.4*abs(u))]),5*k,1.4,r,3.4-.4*u) for u in np.linspace(-1,1,6)]
    for q in(-1,1): G=loc(x,y,k,q)[2];oeil_b(s,*G([(4.6,-4.6)])[0],k*.88,iris,-q,-.15,2.9,1.9,None,1.4,pau=face);s.meche(*G([(.6,-7),(5,-9.8),(9.4,-6)]),3.2*k,1.2,face,3.2 if q<0 else 2.5);[pli(s,G([(4+1.2*i,0+.6*i),(5+1.*i,5),(5.4+.6*i,9.6)]),face,.5*k,1) for i in range(2)];s.pose(ell(X*q,Y,2.1,11,1.2,.9),'noir',1,0)
    if gueule: f(s,F(sym([(6,13.6),(6.6,18),(4,22)])),'rouge',3*k,1.5,force=1.4);[s.meche(*loc(x,y,k,q)[2]([(4.4,13.6),(4.8,17.4),(4,21)]),2.8*k,.7,'lin',5) for q in(-1,1)]
    else: _bouche(s,F,[(-6.4,15.4),(-3,14),(0,13.4),(3,14),(6.4,15.4)])
def animal_seth(s,x,y,k=1,sx=-1,r='sethien',iris='or',int_='rosee',cou=1):
    """l'animal de Seth : museau long et busque vers le bas, hautes oreilles a bout carre"""
    X,Y,F=loc(x,y,k,sx)
    if cou: f(s,F([(-10,0),(-12,14),(-15,31),(10,31),(7,16),(6,6)]),r,8*k,2.1,mat='loup')
    for P,Q,b in(([(1.4,-8),(2,-20),(1.4,-33),(4,-35),(9,-34),(9.6,-31.6),(7.4,-20),(7,-7)],[(3.6,-11),(4,-20),(3.6,-31),(7,-31),(5.6,-20),(5.4,-10)],2.1),([(-9.4,-6),(-10.4,-20),(-13,-32.6),(-11,-35),(-5,-35.4),(-3.6,-33),(-3.4,-20),(-1,-8)],[(-7,-9),(-8,-20),(-9.8,-31.6),(-6,-32),(-5.4,-20),(-3.6,-10)],2.7)): f(s,F(P),r,3.4*k,b,lisse=True);f(s,F(Q),int_,2.4*k,b-.7,cont=0)
    m=f(s,F([(-12,6),(-12,-4),(-7,-10.6),(0,-11.6),(7,-9.6),(13,-8),(20,-4.6),(26,1.6),(29.6,9),(29.6,13),(26.4,14.4),(23.4,11.6),(18,8),(12,8.4),(5,12),(-5,15)]),r,8*k,2.5,4.4,mat='loup');module(s,m&(Y>3+.0*X)&(X>8)&(Y>(X-8)*.62),r,-1);pli(s,F([(-8,-2),(-6,4),(0,8.6),(5,9)]),r,.7*k,1.1);[pli(s,F([(14+3*i,-5+2.4*i),(15+2.6*i,-1+2.4*i)]),r,.5*k,.9) for i in range(3)]
    f(s,F([(27,8),(29.8,9),(30.4,12.6),(28,13.6),(26.6,11)]),'noir',1.8*k,2.6);_bouche(s,F,[(27.4,14),(22,8.8),(16,5.6),(10,4.4)],2 if k>.8 else 1)
    s.meche(*F([(0,-6),(5,-9.4),(11,-6.4)]),3*k,1,r,3.6);oeil_b(s,*F([(5,-3.6)])[0],k,iris,sx,.2,3.2,1.9,None,4,pau=r)
def scarabee(s,x,y,k=1,r='scarabee',filet='or'):
    """bousier sacre vu de dessus, tete en haut (haut. 40 k)"""
    X,Y,F=loc(x,y,k)
    for q in(-1,1):
        G=loc(x,y,k,q)[2]
        for P in([(8,-7),(15,-12),(13,-20),(8,-23)],[(11,1),(19,-1),(21,6),(19,12)],[(9,10),(17,13),(16,21),(11,25)]):
            Q=spl(G(P),24);m=np.zeros(SH,bool)
            for i,a in enumerate(Q): m|=np.hypot(xx-a[0],yy-a[1])<(1.9-.04*i)*k
            s.pose(m,r,s.vol(m,1.6*k,amb=2.4),1);[s.meche(Q[i],Q[i]+np.array([q*1.6,-.6])*k,Q[i]+np.array([q*2.6,-1.6])*k,1.6*k,.5,r,3,1) for i in(12,16,20)]
    f(s,F(sym([(2.4,-17.4),(4,-19.6),(6,-17),(8.6,-17),(8.8,-13),(6,-9.6)])+[(0,-9)]),r,3*k,2.5);m=f(s,F(sym([(8,-12.4),(13,-8.6),(13.6,-2.6),(8,-1)])),r,6*k,2.8,4.6);s.ligne(spl(F([(-13,-2.4),(0,-.6),(13,-2.4)]),20),R[filet][5],2)
    m=f(s,F([(-13.2,-1.6),(-14.4,8),(-10.4,18),(-3,22.4),(-.2,22),(-.2,.6)]),r,8*k,3,4.4);m2=f(s,F([(13.2,-1.6),(14.4,8),(10.4,18),(3,22.4),(.2,22),(.2,.6)]),r,8*k,2.4,4.4)
    for i in range(1,5): module(s,(m|m2)&(np.abs(np.abs(X)-i*2.9*np.sqrt(np.clip(1-((Y-4)/21)**2,0,1)))<.3),r,-1.3)
    s.ligne(F([(0,-.4),(0,21.6)]),R[filet][5],2)
    if not FERME[0]:
        for q in(-1,1): disque_(s,*F([(q*6.6,-13.4)])[0],1.5*k,'or',3.4)
    else:
        for q in(-1,1): disque_(s,*F([(q*6.6,-13.4)])[0],1.5*k,r,2)
def serpent(s,x,y,k=1,sx=-1,r='apophis',ventre='papier',iris='or',g=1.,crochets=1,a=0):
    """tete de grand serpent de profil ; g : ouverture de la gueule"""
    X,Y,F=loc(x,y,k,sx,a);G=8*g;J=lambda P:[(p,q+G*np.clip((p+8)/34,0,1)**.8) for p,q in P]
    f(s,F(J([(-13,4),(-2,5),(10,4),(21,3),(24,4.4),(21,7),(9,9),(-3,12),(-13,11)])),r,5*k,2.1);f(s,F(J([(-8,8),(6,7),(21,5.4),(20,7),(9,9),(-3,12),(-11,11)])),ventre,3*k,2.4,cont=0)
    if g>.2:
        f(s,F([(-6,3),(8,2),(23,2)]+J([(22,4),(10,4.4),(-2,5)])),'rouge',5*k,1.2,force=2.2,cont=0);q=F([(0,4+G*.3),(12,4.6+G*.62),(25,1.6+G*.7),(32,3+G*.9),(31,-1+G*.6)]);s.ligne(spl(q[:3],20),R['cornaline'][4],2);s.ligne([q[2],q[3]],R['cornaline'][4],1);s.ligne([q[2],q[4]],R['cornaline'][4],1)
    m=f(s,F([(-14,6),(-15,-3),(-9,-9.4),(0,-11.6),(8,-9),(16,-6),(23,-4),(27,-.6),(26.6,3),(21,4),(10,3),(0,5),(-7,8)]),r,8*k,2.5,4.6);ecailles(s,m&(X<13+1.5*np.sin(Y)),r,X+40,Y+40,2.5,.9);module(s,m&(Y>.4)&(X>6),r,.8);s.px(*F([(24,-1.8)])[0],R['noir'][0],2)
    if crochets:
        for p,l in((21,8.6),(17.4,5.4)): s.meche(*F([(p,2.6),(p+.6,2.6+l*.55*min(1,.4+g)),(p-1.6,2.6+l*min(1,.4+g))]),2.6*k,.6,'lin',5)
        s.meche(*F(J([(20,4),(20.6,1),(19.4,-1)])),2*k,.6,'lin',4.6)
    f(s,F([(-3,-10.4),(4,-11.2),(12,-7),(10,-5.2),(2,-6.8)]),r,2.6*k,3.2);oeil_b(s,*F([(4.8,-4)])[0],k*1.1,iris,sx,.22,3.4,2.2,'v',3,pau=r)
def scorpion(s,x,y,k=1,r='or'):
    """scorpion vu de dessus, pinces en haut, queue relevee sur le dos (haut. 30 k)"""
    X,Y,F=loc(x,y,k)
    for q in(-1,1):
        G=loc(x,y,k,q)[2];[s.meche(*G([(3,-2+3*i),(9+.6*i,-4+3.6*i),(11,2+4*i)]),1.9*k,.7,r,3) for i in range(4)];s.meche(*G([(2.4,-6),(9,-7),(9.4,-13)]),2.6*k,2,r,3,1,False);f(s,G([(8,-12),(7.4,-17),(9,-21),(10,-17),(11,-20.6),(12.4,-16),(11.4,-12)]),r,2*k,2.8)
    f(s,F(sym([(2.6,-8),(4,-4),(4.4,3),(2.6,9)])),r,4*k,2.5);[pli(s,F([(-4,-3+2.4*i),(0,-2.2+2.4*i),(4,-3+2.4*i)]),r,.5*k,1.4) for i in range(5)]
    for i,(a,b) in enumerate(((0,10),(1.6,13.6),(5,16),(9,15.4),(11.4,12))): disque_(s,*F([(a,b)])[0],(2.3-.18*i)*k,r,2.6)
    s.meche(*F([(12,11),(14,7),(11,4.6)]),2.6*k,.6,'cornaline',3);[s.px(*F([(q,-6)])[0],R['noir'][0],1) for q in(-1.2,1.2)]
def bes_tete(s,x,y,k=1,peau='sable',criniere='cornaline',langue=1):
    """Bes de face : masque de lion nain, criniere-barbe, langue tiree"""
    X,Y,F=loc(x,y,k)
    for j in(1,0):
        for i in range(19): u=math.radians(-28+i*236/18);a,b=math.cos(u),math.sin(u);s.meche(*F([((14-j)*a,1+(12.4)*b),((19+2*j)*a+1,2+(17+3*j)*b),((21.6+4*j)*a,4+(20.6+5*j)*b)]),6*k,1.4,criniere,2.7-.5*a-.6*j)
    for q in(-1,1): G=loc(x,y,k,q)[2];f(s,G([(11,-6),(13.4,-12),(18,-13),(20.6,-9),(18,-3.4),(13,-1)]),peau,3*k,2.8 if q<0 else 2.1);f(s,G([(13.4,-6),(15.4,-10),(18.4,-9),(16.6,-4.6)]),'rosee',2*k,1.7,cont=0)
    m=f(s,F(sym([(7,-15),(13,-11.6),(15.4,-4),(14.6,3),(11,8),(6,10.6)])),peau,9*k,2.4,4.2,mat='sable')
    [pli(s,F([(-7+i,-12.4+2*i),(0,-10.6+2*i),(7-i,-12.4+2*i)]),peau,.7*k,1.2) for i in range(2)]
    for q in(-1,1):
        G=loc(x,y,k,q)[2];f(s,G([(3,2),(9,1),(12.4,4),(9,8),(4,7.4)]),peau,3*k,3 if q<0 else 2.4,cont=0);oeil_b(s,*G([(7,-2)])[0],k*1.02,'brunf',-q,-.1,3.7,2.8,None,2.2,pau=peau,blanc=1);s.meche(*G([(2,-4.4),(7,-8.8),(14,-6)]),3.4*k,1.2,criniere,2.4);pli(s,G([(3.4,2.4),(6,4.4),(7,8)]),peau,.7*k,1.4);s.meche(*G([(1,6.2),(6,6),(10.6,10)]),3.4*k,1,criniere,3.2)
    f(s,F(sym([(1.8,-4),(2.4,1),(4.8,4.4),(3,6.4)])),peau,3*k,3,cont=0);[s.pose(ell(X,Y,q*2.4,5.2,1.1,.7),'noir',1,0) for q in(-1,1)]
    f(s,F([(-6.4,8),(0,7),(6.4,8),(4.6,11.4),(0,12.4),(-4.6,11.4)]),'rouge',3*k,1.2,force=1);s.pose((np.abs(X)<4.8)&(np.abs(Y-8.5)<.75)&(np.abs((X/1.9)%1-.5)<.4),'lin',5,0)
    if langue: f(s,F(sym([(2.8,10),(3.2,15),(1.6,18.4)])),'cornaline',2.6*k,3);s.ligne(F([(0,11),(0,16)]),R['cornaline'][2],1)
def c_bes(s,x,y,k=1,h=22):
    """couronne de hautes plumes de Bes"""
    for i in(-2,2,-1,1,0): plume_droite(s,x+i*4.6*k,y-3*k,h-1.6*abs(i),3.4,k,('turquoise','lapis') if i%2 else ('cornaline','or'),i*.13)
    X,Y,F=loc(x,y,k);f(s,F([(-12,1),(-12.8,-4.6),(0,-6.6),(12.8,-4.6),(12,1),(0,-1.4)]),'or',4*k,2.5)
# ================================================================= emblemes et objets tenus
def e_trone(s,x,y,k=1):
    """hieroglyphe d'Isis ; y : bas"""
    X,Y,F=loc(x,y,k);f(s,F([(-6.4,0),(-6.4,-7),(-1.4,-7),(-1.4,-13),(3,-13),(3,-20),(7.4,-20),(7.4,0)]),'or',3*k,2.5,lisse=False);f(s,F([(-4.4,-1.8),(-4.4,-5),(.6,-5),(.6,-11),(5.4,-11),(5.4,-1.8)]),'lapis',2*k,2.4,cont=0,lisse=False);s.ligne(F([(-6.4,-7.3),(-1.6,-7.3)]),R['or'][6],1)
def e_maison(s,x,y,k=1):
    """hieroglyphe de Nephthys : corbeille sur une maison"""
    X,Y,F=loc(x,y,k);f(s,F([(-6,0),(-6,-12),(6,-12),(6,0)]),'or',3*k,2.5,lisse=False);f(s,F([(-4,-1.8),(-4,-10),(4,-10),(4,-1.8)]),'cornaline',2*k,2,cont=0,lisse=False);f(s,F([(-1,-1.8),(-1,-6),(4,-6),(4,-1.8)]),'or',2*k,2.5,cont=0,lisse=False);m=ell(X,Y,0,-19.4,9.4,7)&(Y>-19.4);s.pose(m,'turquoise',s.vol(m,4*k,amb=2.6)-1.2*(np.abs((X/2.6+.5*np.floor(Y/1.8))%1-.5)>.36),1);s.ligne(F([(-9.4,-19.6),(9.4,-19.6)]),R['or'][5],2)
def e_bouclier(s,x,y,k=1):
    """bouclier et fleches croisees de Neith"""
    for q in(-1,1): X,Y,F=loc(x,y-9*k,k,q);s.ligne(F([(-10,8),(9,-8)]),R['or'][4],2);f(s,F([(7,-9),(13,-11.4),(10.4,-5.4)]),'fer',2*k,3,lisse=False);[s.ligne(F([(-10-i*1.2+3,8+i-2.6),(-13-i*1.2+3,7.4+i-2.6)]),R['cornaline'][4],1) for i in range(3)]
    X,Y,F=loc(x,y-9*k,k);m=f(s,F(sym([(4.4,-9),(3,-4),(3,4),(4.4,9)])),'cornaline',3*k,2.6,lisse=True);f(s,F(sym([(2.2,-6),(1.4,0),(2.2,6)])),'or',2*k,2.6,cont=0)
def e_vase(s,x,y,k=1):
    """vase rond de Nout"""
    X,Y,F=loc(x,y,k);f(s,F(sym([(3,-15),(3,-11.6),(8,-8),(8.4,-3),(4,0)])),'turquoise',6*k,2.6);f(s,F([(-4.6,-17),(4.6,-17),(4,-14.4),(-4,-14.4)]),'or',2*k,2.7,lisse=False);s.ligne(spl(F([(-7.8,-7.6),(0,-6.4),(7.8,-7.6)]),16),R['or'][4],2)
def e_oie(s,x,y,k=1,sx=-1):
    """oie de Geb"""
    X,Y,F=loc(x,y,k,sx);f(s,F([(-14,-7),(-8,-10),(0,-10.4),(7,-8),(8,-4),(3,-.4),(-6,-.6)]),'creme',5*k,2.4);[s.meche(*F([(3-3*i,-9+i*.6),(-4-3*i,-8+i),(-11-2.4*i,-5.6+i*1.4)]),4*k,1.2,'brunf',3) for i in range(3)];s.meche(*F([(5,-6),(10.6,-9),(7,-17)]),4.4*k,3.2,'creme',3,1,False);f(s,F([(4.4,-17),(6,-20.4),(9.6,-20),(11,-17.4),(8.6,-15.4),(5.4,-15.4)]),'creme',3*k,2.8);f(s,F([(10,-19),(15.4,-17),(10.4,-16)]),'cornaline',2*k,3);s.px(*F([(8.4,-18.2)])[0],R['noir'][0],2);[s.ligne(F([(a,-1),(a+.6,1.6)]),R['cornaline'][3],2) for a in(-1,2.6)]
def e_naos(s,x,y,k=1,r='or'): X,Y,F=loc(x,y,k);m=f(s,F([(-10,0),(-10.6,-8),(10.6,-8),(10,0)]),r,4*k,2.5,lisse=False);s.pose(m&(np.abs((X/3)%1-.5)>.36)&(Y>-6.4)&(Y<-1.4),'lapis',2.6,0)
def _hampe(s,x,y0,y1,r='or',w=1.1): s.forme([(x-w,y0),(x+w,y0),(x+w,y1),(x-w,y1)],r,1.4,lisse=False,amb=2.7)
def ouas(s,x,y=14,k=1,r='or',sx=1,djed=0):
    """sceptre ouas : tete d'animal stylisee ; djed=1 : sceptre compose de Ptah"""
    _hampe(s,x,y+3*k,H+4,r);X,Y,F=loc(x,y,k,sx);f(s,F([(-1.2,5),(-2,1),(-5.4,-5.6),(-2.6,-4),(0,-3.4),(6,-2),(9.4,2),(9,3.6),(5,1.6),(1.4,2),(1.2,5)]),r,2.4*k,2.8);s.px(*F([(1.6,-1)])[0],R['cornaline'][3],2)
    if djed: [f(s,F([(-5,a),(5,a),(4.4,a+2),(-4.4,a+2)]),r if i%2 else 'turquoise',1.4*k,2.6,lisse=False) for i,a in enumerate((12,15.4,18.8,22.2))]
def poing_e(s,x,y,k=1,r='cuivre',q=1):
    """main fermee de face, doigts horizontaux"""
    X,Y,F=loc(x,y,k,q);f(s,F([(-4.6,-4.4),(3,-5),(5.4,-2),(5.4,4),(3,6),(-4,5.6),(-5.4,1)]),r,3.4*k,2.4);[s.forme([tuple(p) for p in F([(-5.2,-3.6+2.4*i),(2.4,-4+2.4*i),(3,-2.2+2.4*i),(-4.8,-1.6+2.4*i)])],r,1.4*k,amb=2.8) for i in range(4)]
def crosse_fleau(s,x,y,k=1,peau='verdure'):
    """sceptres croises d'Osiris, tenus sur la poitrine ; (x,y) : croisement"""
    X,Y,F=loc(x,y,k)
    def bat(P,w=1.1):
        Q=spl(F(P),60);m=np.zeros(SH,bool);v=np.zeros(SH)
        for i,a in enumerate(Q): e=np.hypot(xx-a[0],yy-a[1])<w*k;m|=e;v[e]=i
        t=s.vol(m,1.1*k,amb=2.8);s.pose(m,'or',t,1);s.pose(m&((v/9)%1<.45),'lapis',t,0)
    bat([(8,8),(-6,-8),(-13,-16),(-15.6,-21),(-13,-25),(-9.4,-23.4),(-9.6,-20)]);bat([(-8,8),(6,-8),(14,-18)])
    for i in range(3): [f(s,F([(a+i*2.6-1,b),(a+i*2.6+1,b),(a+i*2.6+1.4+.4*j,b+4),(a+i*2.6-1.2+.4*j,b+4)]),('cornaline','or','turquoise')[(j+i)%3],1.4*k,2.6,lisse=False) for j,(a,b) in enumerate(((13.4,-18),(14,-13.6),(14.8,-9.2)))]
    for q in(-1,1): poing_e(s,x+q*7*k,y+7*k,k*.9,peau,q)
def sistre(s,x,y,k=1):
    """sistre d'Hathor et Bastet ; y : bas de l'arceau"""
    _hampe(s,x,y,H+4,'turquoise',1.3*k);X,Y,F=loc(x,y,k);m=ell(X,Y,0,-10,6.4,10.6)&~ell(X,Y,0,-10,4.4,8.4)&(Y<-1);s.pose(m,'or',s.vol(m,1.2*k,amb=2.8),1);[(s.ligne(F([(-7.6,a),(7.6,a-1)]),R['or'][5],1),disque_(s,*F([(-1.6+2*(i%2),a-.4)])[0],1.4*k,'cornaline',3)) for i,a in enumerate((-14,-10,-6))];f(s,F([(-5,2),(-5.6,-2),(5.6,-2),(5,2)]),'or',2*k,2.7)
def tige_papyrus(s,x,y=18,k=1): ombelle(s,x,y,80,k,2.7,'verre')
def palette(s,x,y,k=1,a=-.12):
    """palette de scribe et calames"""
    X,Y,F=loc(x,y,k,1,a);f(s,F([(-5,-14),(5,-14),(5,18),(-5,18)]),'corne',4*k,2.4,lisse=False);[s.pose(ell(X,Y,q,-9.6,1.7,1.7),c,3,1) for q,c in((-2.2,'noir'),(2.2,'cornaline'))];f(s,F([(-1.8,-4),(1.8,-4),(1.8,14),(-1.8,14)]),'noir',1,1,cont=0,lisse=False);[s.ligne(F([(q,-5),(q*1.2,12)]),R['papier'][5],1) for q in(-.8,.8)]
def ailes_e(s,x,y,k=1,cols=('lapis','turquoise','or'),env=34,haut=30,n=9):
    """grandes ailes levees de part et d'autre, a trois rangs de plumes (Isis, Nephthys, Maat)"""
    for q in(-1,1):
        X,Y,F=loc(x,y,k,q)
        for j,(l,w) in enumerate(((1,6.4),(.72,5.6),(.46,5))):
            for i in range(n): u=math.radians(24-i*104/(n-1));a,b=math.cos(u),math.sin(u);s.meche(*F([(10+3*a,4+6*b),(8+env*l*.62*a,2+haut*l*.7*b),(6+env*l*a*1.04,(haut*l*1.08)*b-2)]),w*k,2.2,cols[(j+(i%2 if j==0 else 0))%len(cols)],2.9-.35*(q>0)+.12*(i%3))
def etoiles_peau(s,m,n=60,seed=4,r='or'):
    """petites etoiles sur la peau ou la robe (Nout)"""
    for a,b,c in rr(seed).random((n,3)):
        i,j=int(b*(SH[0]-3))+1,int(a*(SH[1]-3))+1
        if m[i,j]: s.c[i,j]=R[r][5];(s.c.__setitem__((slice(i-1,i+2),j),R[r][4]),s.c.__setitem__((i,slice(j-1,j+2)),R[r][4]),s.c.__setitem__((i,j),R[r][6])) if c>.6 else 0
# ================================================================= bustes complets
def buste_animal(s,tete,x=42,y=50,k=.9,dx=2,dy=0,kt=None,peau='cuivre',cou='creme',perr='lapis',lp=18.5,bout='or',tenue=None,rangs=RANGS,perles='turquoise',l=31,bandeau_=None,**kw):
    """corps humain, collier et perruque, tete animale par-dessus ; tete(s,x,y,k,**kw) ; dx,dy : decalage de la tete"""
    torse(s,x,y,k,peau,l,tenue,cou=0);X,Y,F=loc(x,y,k);f(s,F([(-9,6),(-9.6,30),(9.6,30),(9,6)]),cou,9*k,2,mat='loup')
    if rangs: collier(s,x,y+1.5*k,k,rangs,perles=perles)
    if perr: perruque(s,x,y,k,perr,plein=1,bout=bout,l=lp)
    if bandeau_: bandeau(s,x,y-11*k,k,'or',bandeau_)
    if 'cou' in tete.__code__.co_varnames[:tete.__code__.co_argcount]: kw['cou']=0 # le cou du buste suffit : collier et perruque restent visibles
    tete(s,x+dx*k,y+dy*k,kt or k,**kw)
def buste_humain(s,x=42,y=50,k=.88,peau='miel',v='serein',perr=('tripartite','jais'),tenue=None,rangs=RANGS,perles='turquoise',l=None,homme=0,oreilles=1,bout='or',raie=0,boucle=None,couronne=None,**kw):
    """buste humain complet ; kw passe a visage() (iris, fard, levres, age, barbe, retouches) ; couronne(s) dessinee a la fin"""
    if perr: perruque(s,x,y,k,perr[1],perr[0],dos=1)
    torse(s,x,y,k,peau,l or (31 if homme else 27),tenue)
    if rangs: collier(s,x,y,k,rangs,perles=perles)
    q=visage(s,x,y,k,peau,v,homme=homme,**kw)
    if perr: perruque(s,x,y,k,perr[1],perr[0],dos=0,bout=bout,raie=raie)
    if oreilles: oreille(s,x,y,k,peau,b=boucle)
    if couronne: couronne(s)
    return q
# ================================================================= rendu et export
PORTRAITS={}
def portrait(i):
    """decorateur : enregistre la fonction qui dessine le portrait d'identifiant i et rend sa Toile"""
    def d(g): PORTRAITS[i]=g;return g
    return d
def rendre(i,ferme=0):
    FERME[0]=ferme;s=PORTRAITS[i]();FERME[0]=0;return s.c.copy()
def exporter(ids=None,racine=os.path.join(ICI,'..','..','..')):
    """ecrit img/avatars/<id>.webp (168x168) et img/clins/<id>.webp (seuls les pixels qui changent)"""
    r={}
    for i in ids or PORTRAITS:
        a,b=rendre(i),rendre(i,1);assert a.shape==(168,168,3),a.shape;Image.fromarray(a).save(f'{racine}/img/avatars/{i}.webp',quality=82,method=6);d=np.any(a!=b,2);r[i]=int(d.sum())
        if d.any(): Image.fromarray(np.dstack([np.where(d[...,None],b,0),d*255]).astype(np.uint8),'RGBA').save(f'{racine}/img/clins/{i}.webp',lossless=True,method=6)
    return r
def planche(ids,chemin,n=6,q=336,autres=()):
    """planche de controle ; autres : portraits deja exportes a mettre a cote"""
    racine=os.path.join(ICI,'..','..','..');L=[Image.open(f'{racine}/img/avatars/{a}.webp').convert('RGB') for a in autres]+[Image.fromarray(rendre(i)) for i in ids];o=Image.new('RGB',(n*(q+4),-(-len(L)//n)*(q+4)),(12,14,26));[o.paste(im.resize((q,q),0),(j%n*(q+4)+2,j//n*(q+4)+2)) for j,im in enumerate(L)];o.save(chemin)
