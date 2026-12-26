"""Etal, tuile, calques et portrait d'Inari. python3 export_inari.py [dossier img]"""
from scene_inari import *
import scene_inari as sc
I=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','img')
V='C';up=lambda c,k:Image.fromarray(c).resize((c.shape[1]*k,c.shape[0]*k),0)
F=compo(V,g=1)
up(F,4).save(f'{I}/shop/inari-f.webp',lossless=True,method=6);up(F[:,12:194],4).save(f'{I}/shop/inari-t.webp',lossless=True,method=6)
# calques : decor (avec le joyau, dont la flamme ondule) | personnage // yeux fermes | zones
vrai,joy=inari,sys.modules['inari']
def sans(v,b,cl,g): p=vrai(v,b,cl,g);sans.a=p.a.copy();p.a[:]=False;return p
def seul(v,b,cl,g):
    j=joy.joyau;joy.joyau=lambda *a:None
    try: return vrai(v,b,cl,g)
    finally: joy.joyau=j
sc.inari=seul;P=compo(V,g=1);Q=compo(V,cl=1,g=1);sc.inari=sans;sc.gerbe=lambda *a:None;nu=compo(V,g=1)
J=np.any(F!=P,2)&(xx>148)&(xx<184)&(yy<80);fond=np.where(J[...,None],F,nu);A=np.any(P!=nu,2)&(xx<190)
fond=np.where((np.any(P!=nu,2)&(yy>106)&(yy<117)&(xx>40)&(xx<190))[...,None],P,fond) # sous la robe, le decor garde ses couleurs : pas de jour quand elle respire
A&=~((yy>112)&(xx>60));Q2=np.any(Q!=P,2)&(xx<130)
f=np.clip(nd.gaussian_filter((J&(yy<60)).astype(float),1.6)*1.5,0,1);e=((yy>96)&(yy<115)&(xx>181)&(xx<303)).astype(float);e=np.clip(nd.gaussian_filter(e,1.2),0,1)*.35
net=~np.any(np.abs(nu.astype(int)-sc.decor().c.astype(int))>0,2);e=e*nd.binary_erosion(net,iterations=2);w=np.round(np.maximum(f,e)*12)/12
rgba=lambda c,m:np.dstack([np.where(m[...,None],c,0),m*255]).astype(np.uint8);un=np.ones((H,W),bool)
o=np.vstack([np.hstack([rgba(fond,un),rgba(P,A)]),np.hstack([rgba(Q,Q2&A),np.dstack([w*255,(f>e)*255,w*0,np.full((H,W),255)]).astype(np.uint8)])])
Image.fromarray(o,'RGBA').save(f'{I}/calques/inari.webp',lossless=True,quality=95,method=5)
# portrait : soleil d'or, petales
def tete(cl):
    s=Toile(178,137);s.a[:]=True;Y,X=np.mgrid[0:137,0:178];C=np.array(R['prune']);d=np.hypot(X-92,Y-34)
    s.c[:]=C[np.clip(np.rint(2.2-d/40+BAY[Y%4,X%4]*.9),0,3).astype(int)]
    m=d<33;s.pose(m,'laque',3.6-d/22+BAY[Y%4,X%4]*.7,0);s.pose((d>=33)&(d<35),'or',4-(X-92)/22,0)
    for x,y in((57,12),(126,18),(54,46),(131,52),(62,28),(121,4)): fleur(s,x,y,'laque','or',.8)
    p=vrai(V,3,cl,1);om=np.zeros_like(p.a);om[2:,2:]=p.a[:-2,:-2];s.c[om]=(s.c[om]*.5).astype(np.uint8);s.c[p.a]=p.c[p.a];return s.c[0:84,50:134]
a,b=tete(0),tete(1);up(a,2).save(f'{I}/avatars/inari.webp',lossless=True,method=6)
m=np.any(a!=b,2);Image.fromarray(rgba(b,m),'RGBA').resize((168,168),0).save(f'{I}/clins/inari.webp',lossless=True,method=6)
for n in('shop/inari-f','shop/inari-t','calques/inari','avatars/inari','clins/inari'): print(n,os.path.getsize(f'{I}/{n}.webp')//1024,'Ko',Image.open(f'{I}/{n}.webp').size)
if len(sys.argv)>2:
    t=Image.new('RGB',(W*4,H*4+336),(120,0,120));k=Image.fromarray(o,'RGBA').resize((W*4,H*4),0);t.paste(k,(0,0),k);t.paste(up(a,4),(0,H*4));t.paste(up(b,4),(340,H*4));t.save(sys.argv[2])
