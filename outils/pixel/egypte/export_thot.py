"""image fixe, tuile et calques de Thot. python3 export_thot.py [dossier img]"""
import os,sys
from tresor import *
I=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','img')
up=lambda c,k:Image.fromarray(c).resize((c.shape[1]*k,c.shape[0]*k),0)
F,_,_=compo(1);up(F,4).save(f'{I}/shop/thoth-f.webp',lossless=True,quality=90,method=6)
up(F[:,20:202],4).save(f'{I}/shop/thoth-t.webp',lossless=True,quality=90,method=6)
# calques : decor | personnage // oeil ferme | zones // plume | vide
P,A,_=compo(1,piece=False);Q,_,_=compo(1,cl=True,piece=False);fond,_,_=compo(1,vide=True,piece=False)
ys,xs=np.nonzero(A|np.any(F!=P,2));pi=np.any(F!=P,2)&(xx>150)&(xx<181)&(yy<80)&(yy>50)
# l'ombre portee de la plume reste hors du calque : seuls les pixels de la plume
import thot
p=thot.thot(0,False,True);p0=thot.thot(0,False,False);co=np.zeros((H,W),bool);co[:,4:4+p.W]=p.a&~p0.a;co|=False
ys,xs=np.nonzero(co);print('piece x',xs.min(),xs.max(),'y',ys.min(),ys.max(),'(axe du shader : 165,64 ; limites 10,3 x 8,2)')
v=np.stack([compo(f,vide=True,piece=False)[0] for f in range(4)]).astype(float).std(0).max(2)>1;v&=(yy>85)&(yy<96)&(xx>154)&(xx<300)
w=nd.binary_closing(v,np.ones((3,5)));w=nd.binary_erosion(w,np.ones((3,3)),border_value=0);v=np.clip(nd.gaussian_filter(w.astype(float),.8)*.9,0,1)
v=np.maximum(v,.4*np.clip(1.6-np.maximum(np.abs(xx-14.5)/8,np.abs(yy-51)/30),0,1)*(yy>31)*(xx<26));v=np.round(v*12)/12
rgba=lambda c,m:np.dstack([np.where(m[...,None],c,0),m*255]).astype(np.uint8);z0=np.zeros((H,W),bool)
o=np.vstack([np.hstack([rgba(fond,~z0),rgba(P,A)]),np.hstack([rgba(Q,np.any(Q!=P,2)&A),np.dstack([v*255,v*0,v*0,np.full((H,W),255)]).astype(np.uint8)]),np.hstack([rgba(F,co),rgba(P,z0)])])
f=f'{I}/calques/thoth.webp';Image.fromarray(o,'RGBA').save(f,lossless=True,quality=95,method=5);print(o.shape,os.path.getsize(f)//1024,'Ko')
