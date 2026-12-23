"""calques des marchands : decor | personnage // yeux fermes | zones // piece. python3 calques_m.py <dossier>"""
import sys,os
import scene
from scene import *
from PIL import Image
from scipy import ndimage as nd
D=sys.argv[1];F0=1
class V: # personnage invisible
    pass
def rendu(n,f,cl=False,vide=False,piece=None):
    m,nom=(nj,'njord') if n=='njord' else (hermes,'hermes');o=getattr(m,nom);cap={}
    def faux(b,c,*r):
        r=list(r)
        if piece is not None: r[1]=piece
        p=o(0,cl,*r);cap['a']=p.a.copy();
        if vide: p.a[:]=False
        return p
    setattr(m,nom,faux);c=compo(n,f).copy();setattr(m,nom,o);return c,cap['a']
for n in('njord','hermes'):
    ox=4 if n=='hermes' else 2;P,a=rendu(n,F0);Q,_=rendu(n,F0,cl=True);B,_=rendu(n,F0,vide=True)
    A=np.zeros((H,W),bool);h=min(H,a.shape[0]);A[:h,ox:ox+a.shape[1]]=a[:h]
    A&=np.any(P!=B,2)|nd.binary_erosion(np.any(P!=B,2)|~A,iterations=1);d=np.any(P!=B,2);A&=nd.binary_closing(d,iterations=2)
    fond=np.where(A[...,None],B,P);extra=[]
    if n=='hermes':
        P2,a2=rendu(n,F0,piece=-7);z=np.zeros((H,W),bool);z[40:78,ox+148:ox+176]=True
        co=np.any(P!=P2,2)&z&A&~nd.binary_erosion(np.zeros((H,W),bool));ys,xs=np.nonzero(co);print('piece',xs.min(),xs.max(),ys.min(),ys.max(),co.sum())
        A2=np.zeros((H,W),bool);A2[:h,ox:ox+a.shape[1]]=a2[:h];P=np.where(z[...,None],P2,P);A=np.where(z,A&A2,A);fond=np.where(z[...,None]&~A[...,None],P2,fond)
        P0,_=rendu(n,F0);extra=[co,P0]
    v=np.stack([rendu(n,f,vide=True)[0] for f in range(4)]).astype(float).std(0).max(2);v=np.clip(nd.gaussian_filter(nd.grey_opening(np.minimum(v/22,1),2),2)*1.7,0,1);v=np.round(v*12)/12
    v[:84]=0;v[:,152:]=0
    if n=='hermes': v[:]*=0
    rgba=lambda c,m:np.dstack([np.where(m[...,None],c,0),m*255]).astype(np.uint8);z0=np.zeros((H,W),bool)
    o=[np.hstack([rgba(fond,~z0),rgba(P,A)]),np.hstack([rgba(Q,np.any(Q!=(extra[1] if extra else P),2)&A),np.dstack([v*255,v*0,v*0,np.full((H,W),255)]).astype(np.uint8)])]
    if extra: o.append(np.hstack([rgba(extra[1],extra[0]),rgba(P,z0)]))
    Image.fromarray(np.vstack(o),'RGBA').save(f'{D}/{n}.webp',lossless=True,quality=95,method=5);print(n,(H,W),os.path.getsize(f'{D}/{n}.webp')//1024,'Ko',v.mean())
