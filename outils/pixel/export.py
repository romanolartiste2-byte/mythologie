import os,glob
from scene import *
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','img','shop','')
up=lambda c,k:Image.fromarray(c).resize((c.shape[1]*k,c.shape[0]*k),0)
P=Image.new('RGB',(960,822))
for j,n in enumerate(('njord','hermes')):
    F=[compo(n,f) for f in range(12)];L=[up(c,4) for c in F]
    L[0].save(D+n+'.webp',save_all=True,append_images=L[1:],duration=[130]*12,loop=0,lossless=True,quality=75,method=4)
    L[1].save(D+n+'-f.webp',lossless=True,quality=90,method=6);up(F[1][:,6 if n=='njord' else 20:][:,:182],4).save(D+n+'-t.webp',lossless=True,quality=90,method=6)
    for k,f in enumerate((0,5,10)): P.paste(up(F[f][:,:160],2),(k*320,j*411))

import objets
for k,v in objets.OBJ.items():
    for m,f in zip(('nordique','grecque'),v): up(f().c,4).save(f'{D}o-{k}-{m}.webp',lossless=True,quality=90,method=6)
import paquets
for k in paquets.PQ:
    s=paquets.paquet(k);a=np.dstack([s.c,s.a*255]).astype(np.uint8)[2:98,3:69];Image.fromarray(a).resize((66*4,96*4),0).save(f'{D}p-{k}.webp',lossless=True,quality=90,method=6)
def jeton(kind):
    s=Toile(14,14);yy,xx=np.mgrid[0:14,0:14]+.5
    if kind=='argent':
        s.forme([(2,4),(8,2),(12,5),(11,11),(5,12),(2,9)],'fer',4,lisse=False,amb=2.2,force=4.8);s.texte(5,4,'k.k\nkk.\nkk.\nk..\nk..',{'k':R['fer'][1]})
    elif kind=='drachme':
        m=(xx-7)**2+(yy-7)**2<30;s.pose(m,'or',s.vol(m,4,amb=2.4,force=4),1);s.texte(4,4,'.kk..\nkkkk.\nkwkwk\n.kkk.\nk.k.k',{'k':R['or'][1],'w':R['or'][6]})
    elif kind=='ambre': s.forme([(7,1.5),(12,6),(10,12),(4,12),(2,6)],'braise',5,lisse=False,amb=1.9,force=4.8);s.px([5,6,5],[4,4,5],R['braise'][6])
    else:
        m=(xx-7)**2+(yy-7)**2<26;s.pose(m,'bronze',s.vol(m,3,amb=2,force=4),1);s.texte(5,4,'.kk.\nk..k\nkkkk\nk...\n.kk.',{'k':R['bronze'][1]})
    return np.dstack([s.c,s.a*255]).astype(np.uint8)
for k in('argent','drachme','ambre','obole'): Image.fromarray(jeton(k)).resize((56,56),0).save(f'{D}j-{k}.webp',lossless=True,quality=90)
for f in sorted(glob.glob(D+'*')): print(os.path.basename(f),os.path.getsize(f)//1024,end=' | ')
