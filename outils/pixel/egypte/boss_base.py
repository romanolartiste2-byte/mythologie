"""outils des boss egyptiens : couleurs, colonnes, ciel etoile, signes, coiffes. S'appuie sur ../fin sans rien y changer"""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fin'))
import monstres_g,bb,px
from monstres_g import *
from bb import *
from betes import S,rien
from geants import epaules,meches,poing
from visages import minois,morpho
C=96
R['lapis']=hx('06081a 101a4c 1a2f7c 2648ac 3c6cd0 74a0ec c4dcff')
R['turq']=hx('04141a 0a3a44 12606a 1c8c90 38bcb4 80e4d4 e0fff4')
R['carn']=hx('140406 4a0e10 7e1c16 b43420 dc5a30 f4925c ffd0a0')
R['pap']=hx('0c0a04 3a2a10 6a4e1e 9c7a34 c8a658 e6cc8a fff0c4')
R['croc']=hx('080a06 1a2414 303e20 4e5e2e 76843e a4ac5e d8d89a')
R['crocv']=hx('0c0a06 4a4020 7a6c38 a89854 ccbe7c e8dea8 fffbe0')
R['hippo']=hx('0a070c 2a1c2c 48344a 6a5064 8c7080 b49aa2 e0ccca')
R['babou']=hx('10080a 4a1a22 7c2e34 ac4c48 d07868 eca894 ffdcc8')
R['camail']=hx('0a0b12 262a38 454c5c 6c7686 98a2ac c6ccd0 f6f6f0')
R['sang']=hx('0c0306 2a060e 4c0a16 7a1420 a82a2c d4543c f8a064')
R['silex']=hx('08080c 1c1e28 34384a 525a6c 7c8896 b0bcc2 eef4f0')
R['vin']=hx('0e040c 340c26 5a143a 862050 b43c68 dc7490 ffc4cc')
R['eau']=hx('030816 081a3c 0c2e5e 124a86 1f72ac 4caccc b4eef0')
R['sable']=hx('120a06 44280e 74481c a87030 d09c4c ecc878 fff0bc')
R['cuivre']=hx('10060a 3e1a18 6c3022 9a4c30 c47444 e4a26c ffdcae')
R['fauve']=hx('140806 4a2412 7e451c b06e2c d89c4a f2c87c fff0c8')
R['duat']=hx('04050e 0a0c22 121638 1c2350 2c376c 4a5a94 8a9cc8')
ALIAS=dict(lapis='bleu',turq='bleu',carn='rouge',pap='terre',croc='x',crocv='x',hippo='cuir',babou='cuir',camail='loup',silex='pierre',vin='bleu',sable='terre',cuivre='peau',fauve='lionne',sang='x',eau='bleu',duat='bleu')
_mat=px.matiere;px.matiere=lambda r,b,s:_mat(ALIAS.get(r,r),b,s)
def mi(s,q,cx,P,r,ray=6,**k): return s.forme([(cx+q*x,y) for x,y in P],r,ray,**k) # q=-1 : miroir
def fermes(ferme): f=ferme or bb.cligne(bb.CL['n']);bb.CL['n']+=1;return f
def tourne(x,y,k=1,sx=1,a=0): return tr(x,y,k,sx,math.radians(a))
def rond(s,x,y,rx,ry,r,ray=None,cont=1,**k): m=((xx-x)/rx)**2+((yy-y)/ry)**2<1;s.pose(m,r,s.vol(m,ray or min(rx,ry),mat=r,**k),cont);return m
def soleil(s,x,y,r,ra='carn',rim='or'):
    m=np.hypot(xx-x,yy-y)<r;s.pose(m,rim,3.2+1.6*((xx-x)*-.6-(yy-y)*.7)/r+BB*.6,1);q=np.hypot(xx-x,yy-y)<r-1.8;s.pose(q,ra,3.6+1.7*(-(xx-x)*.55-(yy-y)*.7)/r+BB*.9,1);return m
def etoile5(s,x,y,r=2.2,c='or',i=5):
    P=[(x+(r if k%2==0 else r*.38)*math.sin(k*math.pi/5),y-(r if k%2==0 else r*.38)*math.cos(k*math.pi/5)) for k in range(10)];s.pose(s.masque(P,False),c,np.full(SH,i),0)
def plafond(s,y0,y1,pas=12,c='or'):
    j=0
    y=y0
    while y<y1:
        for i in range(int(W/pas)+2): etoile5(s,i*pas+(j%2)*pas/2,y,2.4,c,4 if (i+j)%3 else 5)
        y+=pas*.62;j+=1
# signes simples, tires des vrais hieroglyphes
SG={'eau':'.......\n.a...a.\na.a.a.a\n...a...\n.......\n.a...a.\na.a.a.a\n...a...','roseau':'..aa.\n.aaa.\n.aaa.\n.aaa.\n..aa.\n..a..\n..a..\n..a..','ankh':'..a..\n.a.a.\n.a.a.\n..a..\naaaaa\n..a..\n..a..\n..a..','ra':'.aaa.\naa.aa\na.a.a\naa.aa\n.aaa.\n.....\n..a..\n..a..','plume':'.aa..\naaaa.\naaaa.\naa.a.\naaaa.\naa...\naaaa.\naa...','oeil':'.......\n.aaaaa.\na..aa.a\n.aaaaa.\n..a.a..\n..a..a.\n.aa...a\n.......','pain':'.....\n.....\n.aaa.\naaaaa\naaaaa\n.....\naaaaa\n.....','maison':'aaaaaaa\na.....a\na.....a\na.....a\na.....a\na.....a\naaa.aaa\n.......','vip':'......\n.a....\naa....\n.a....\n.a..a.\n.aaaaa\n......\n......','djed':'.aaa.\naaaaa\n.aaa.\naaaaa\n..a..\n..a..\n..a..\n.aaa.'}
def signes(s,x,y,h,noms,col,demi=1):
    """colonne de signes, 1 pixel fin par point"""
    for n in noms:
        L=SG[n].split('\n');w=len(L[0])
        for j,l in enumerate(L):
            for i,c in enumerate(l):
                if c=='a': s.px([x+(i-w/2)*demi],[y+j*demi],col,max(1,int(round(Z*demi))))
        y+=len(L)*demi+2
        if y>h: break
def colonne(s,x,y0,y1,w,r='sable',ton=0,cap=1,bandes=('lapis','carn','turq')):
    """colonne papyrus : fut, liens, chapiteau en ombelle, abaque"""
    s.forme([(x-w,y0+12),(x+w,y0+12),(x+w*1.08,y1),(x-w*1.08,y1)],r,w*1.1,lisse=False,amb=1.9+ton,force=4)
    for i,b in enumerate(bandes): s.forme([(x-w,y0+14+3.2*i),(x+w,y0+14+3.2*i),(x+w,y0+16.6+3.2*i),(x-w,y0+16.6+3.2*i)],b,w,lisse=False,amb=2.+ton)
    if cap:
        s.forme([(x-w*.8,y0+13),(x-w*1.1,y0+7),(x-w*1.75,y0+1),(x+w*1.75,y0+1),(x+w*1.1,y0+7),(x+w*.8,y0+13)],'turq',w*.9,amb=1.8+ton)
        for i in range(-3,4): u=i/3;s.meche((x+u*w*.6,y0+13),(x+u*w*.9,y0+7),(x+u*w*1.55,y0+1.4),2.2,1.4,('carn' if i%2 else 'or'),3+ton,0)
    s.forme([(x-w*1.2,y0-4),(x+w*1.2,y0-4),(x+w*1.2,y0+1),(x-w*1.2,y0+1)],r,2,lisse=False,amb=2.2+ton)
def lisiere(s,y,r=('or','lapis','turq','carn'),t=0):
    """frise : filets d'or et cases de couleur"""
    s.pose((yy>y)&(yy<y+5),'or',3.4+t+BB*.5,1)
    k=np.floor(xx/6).astype(int)
    for i,c in enumerate(('lapis','turq','carn')): s.pose((yy>y+1)&(yy<y+4)&(k%3==i)&((xx%6)>.6),c,3.6+t-.8*((yy-y)>2.6),0)
def bandes_perruque(s,q,cx,P,r='lapis',r2='or',n=9,ray=6,ton=0,pas=4.2):
    """pan de coiffe raye en travers"""
    m=mi(s,q,cx,P,r,ray,amb=2+ton+(.3 if q<0 else -.2));y=(yy+.12*abs(xx-cx));z=m&((y%pas)<1.3);s.pose(z,r2,s.vol(m,ray,amb=2.4+ton+(.2 if q<0 else -.3)),0);return m
def collier(s,cx,y,l,h,rg=('or','turq','carn','lapis','or'),ton=0,ch=1.):
    """grand collier ousekh en rangs de perles"""
    n=len(rg)
    for i,r in list(enumerate(rg))[::-1]:
        a=(i+1)/n;rx,ry=l*(.42+.58*a),h*(.3+.7*a);m=(((xx-cx)/rx)**2+((yy-y)/ry)**2<1)&(yy>y-1)
        if not m.any(): continue
        th=np.arctan2((yy-y)/ry,(xx-cx)/rx);t=3.4+ton-1.5*(xx-cx)/l;nb=int(rx*1.5*ch);p=(th*nb/math.pi)%1
        s.pose(m,r,t+1.1*(np.abs(p-.45)<.24)-1.4*(np.abs(p-.5)>.4),1)
def uraeus(s,x,y,k,f=0,r='or',v='carn'):
    s.meche((x,y+7*k),(x+2.2*k,y+3*k),(x,y-1*k),2.6*k,2.4*k,r,3,1,False)
    s.forme([(x-3*k,y),(x-3.4*k,y-4*k),(x-1.6*k,y-7.4*k),(x+1.6*k,y-7.4*k),(x+3.4*k,y-4*k),(x+3*k,y),(x,y+4*k)],r,3*k,amb=2.6);s.forme([(x-1.4*k,y),(x-1.6*k,y-4*k),(x+1.6*k,y-4*k),(x+1.4*k,y)],v,2*k,cont=0,amb=2.8)
    s.forme([(x-1.7*k,y-6*k),(x-1.4*k,y-9.4*k),(x+1.4*k,y-9.4*k),(x+1.7*k,y-6*k),(x,y-4.6*k)],r,2*k,amb=3.2);s.px([x-1*k,x+.6*k],[y-7.6*k]*2,R['carn'][3])
def lotus(s,x,y,k,r='lin',b='turq',ton=0):
    for i in(-2,2,-1,1,0): s.meche((x,y+3*k),(x+i*2.2*k,y-1*k),(x+i*3.2*k,y-(7-abs(i)*1.4)*k),4*k,1,r,3+ton-.15*i,1)
    for i in(-1,1): s.meche((x,y+3.6*k),(x+i*2.6*k,y+1.4*k),(x+i*4.6*k,y-2.4*k),3*k,1,b,2.6+ton)
def papyrus(s,x,y,h,k=1,f=0,ton=0,r='mousse',seed=1):
    d=1.2*S(f,x*.3);s.meche((x,y),(x+1+d*.4,y-h*.5),(x+3*math.sin(x)+d,y-h),2.4*k,1.3*k,r,2.6+ton);X,Y=x+3*math.sin(x)+d,y-h;g=rr(int(x*7)+seed)
    for i in range(17): u=(i/16*2-1)*1.25;l=(11+2.6*g.random())*k;s.meche((X,Y+1),(X+math.sin(u)*l*.45,Y-math.cos(u)*l*.7),(X+math.sin(u)*l,Y-math.cos(u)*l*.86),1.5*k,.8,r,2.4+(i%3)*.6+ton-.3*u,0);s.px([X+math.sin(u)*l],[Y-math.cos(u)*l*.86],R['pap'][4 if ton<0 else 5])
    s.meche((X,Y+4*k),(X-.4,Y),(X,Y-4*k),3*k,1,'croc',3+ton)
def barque(s,x,y,k,f=0,ombre=0,soleil_=1,pers=1,rame=1):
    """barque solaire : coque a proue et poupe en papyrus, cabine, disque"""
    F=lambda P:[(x+a*k,y+b*k) for a,b in P]
    s.forme(F([(-24,-9),(-20,-3),(-12,1),(0,2.4),(12,1),(20,-3),(24,-10),(26,-9),(23,0),(14,6.4),(0,8.4),(-14,6.4),(-22,1),(-27,-8)]),'or',4*k,amb=2.4,force=4)
    for a in(-14,-7,0,7,14): s.ligne(F([(a,2+(-abs(a)*.08)),(a*.97,7.4-abs(a)*.12)]),R['or'][2])
    for q in(-1,1): s.forme(F([(q*25,-9),(q*22,-15),(q*24,-18),(q*28,-18),(q*30,-15),(q*27,-9)]),'turq',3*k,amb=2.4);s.forme(F([(q*24.4,-9.6),(q*27.6,-9.6),(q*26.8,-6.6),(q*23.6,-6.6)]),'carn',2*k,lisse=False,amb=2.6)
    if rame: s.meche(*F([(16,-1),(20,6),(22,13)]),1.6*k,1,'brun',3);s.forme(F([(20,10),(23,9),(26,17),(23,18)]),'brun',2*k,amb=2.6)
    if pers:
        s.forme(F([(-8,1.6),(-8,-12),(8,-12),(8,1.6)]),'pap',5*k,lisse=False,amb=2.);s.forme(F([(-9.4,-12),(-8,-14.6),(8,-14.6),(9.4,-12)]),'or',2*k,lisse=False,amb=2.6);s.forme(F([(-6,1.6),(-6,-10.6),(6,-10.6),(6,1.6)]),'noir',4*k,lisse=False,cont=0,amb=.8,force=1)
def rampe_eau(s,y,f,r='mer',ton=2.4,ligne=1.,seed=0):
    m=yy>y+.8*np.sin(xx*.11+f*math.pi/4);t=ton+1.5*(np.sin(yy*1.25+np.sin(xx*.19+f*math.pi/4)*1.8)>.62)*ligne+BB*.6+1.6*(yy<y+1.8);s.pose(m,r,t,1);return m
def eclair(s,P,r='lin',c=None):
    for d,q in((1.2,3),(-1,3),(.6,5),(0,6)): s.ligne([(x+d,y) for x,y in P],(R[c or 'ecume'] if q<5 else R[r])[q])
def ombre(a):
    """ombre portee du personnage sur le decor, sans repasser par le bord oppose"""
    m=np.zeros_like(a);y,x=int(2*Z),int(4*Z);m[y:,x:]=a[:-y,:-x];return m&~a
def compose(D,k,f,h=0):
    bb.CL.update(f=f,n=0);F_,C_,V=D[k];s=F_(f);p=C_(f,h);m=ombre(p.a);s.c[m]=(s.c[m]*.55).astype(np.uint8)
    s.c[p.a]=np.clip(p.c[p.a]*.55+np.array([255,235,215])*.45,0,255).astype(np.uint8) if h else p.c[p.a]
    V(s,f);return s.c
def monter(D,titre,k=4,n=1,h=0,cols=2):
    L=list(D);o=Image.new('RGB',(cols*(W*k+8),((len(L)*(2 if h else 1)+cols-1)//cols)*(H*k+8)));i=0
    for q in L:
        for z in((0,1) if h else (0,)): o.paste(Image.fromarray(compose(D,q,n,z)).resize((W*k,H*k),0),(i%cols*(W*k+8),i//cols*(H*k+8)));i+=1
    o.save(titre)
