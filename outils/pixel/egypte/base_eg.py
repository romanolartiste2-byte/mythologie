"""Egypte : palettes et outils communs de la boutique de Thot (grille et dessin : ../px.py)"""
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from px import *
R.update({
'lapis':hx('060818 101a44 1a2c70 2846a0 4470cc 7aa4ec c4dcff'),
'lapisn':hx('050716 0b1130 121d4a 1b2d66 294286 4464ac 86a4d8'),
'turq':hx('041a1e 0a4448 127478 22a49c 50d0bc 98f0dc eafff8'),
'corna':hx('140406 4c100e 86200e c03e1a e86a30 fca45c ffe0b0'),
'cuivre':hx('12080a 3a1616 6a2e1e 98502c c47a42 e6a868 fcdca0'),
'ebene':hx('04050c 10121e 1e2234 323a52 56627e 8c9cb6 d8e6f4'),
'albatre':hx('1a1418 5c4c4c 8e7a70 bca890 dccdb0 f4ead0 fffdf0'),
'gres':hx('0e0a10 2c2028 4e3a36 765a44 a08258 c8ac78 ecd8a8'),
'papyrus':hx('140c08 4a3018 7c5a2c ac8644 d0b06a ecd698 fff4cc'),
'lune':hx('141a38 5c6c98 8c9cc4 b4c4e0 d8e4f0 f4f8f4 ffffff'),
'lotus':hx('06140e 0c3a34 14645a 2a9080 5cc0a4 a4e8c8 f0fff0'),
'biere':hx('100806 38160c 682c14 984820 c06e34 e09c58 f8d09c'),
'babouin':hx('0c0a12 2c2a36 4c4a58 747484 a0a2ae ccd0d4 f8faf4'),
})
K=R['noir'][0]
def teinte(s,m,de,vers,dt=0):
    """repeint une zone d'une rampe a l'autre, ton pour ton"""
    a=np.array(R[de]);b=np.array(R[vers],np.uint8);o=s.c.copy()
    for i in range(1,7): s.c[m&np.all(o==a[i],2)]=b[int(np.clip(i+dt,1,6))]
def grille(s): return np.mgrid[0:s.H,0:s.W]+.5
def plume(s,a,b,c,w0,w1,base=3.4,bout=.68,r='plume',bt='ebene',dt=0):
    """plume d'ibis : blanche, bout noir"""
    m=s.meche(a,b,c,w0,w1,r,base);yy,xx=grille(s);a,c=np.array(a,float),np.array(c,float);d=c-a;u=((xx-a[0])*d[0]+(yy-a[1])*d[1])/(d@d);teinte(s,m&(u>bout),r,bt,dt);return m
def rond(s,x,y,rx,ry,r,ray=None,c=1,**k):
    yy,xx=grille(s);m=((xx-x)/rx)**2+((yy-y)/ry)**2<1;s.pose(m,r,s.vol(m,ray or min(rx,ry),**k),c);return m
def cobra(s,x,y,r='or'):
    s.texte(x-2,y-4,'.kkk.\nkaabk\nkarbk\nkaabk\n.kabk\n..kak',{'k':R[r][1],'a':R[r][5],'b':R[r][3],'r':R['corna'][4]})
# petits signes : ankh, eau, soleil, plume, oeil, ibis, roseau, pain
S={'ankh':'.kk.\nk..k\n.kk.\nkkkk\n.kk.\n.kk.','eau':'.k..k.\nk.kk.k','ra':'.kkk.\nk...k\nk.k.k\nk...k\n.kkk.','maat':'.kk\nkkk\nkkk\nkk.\nkk.\nk..\nk..',
'oeil':'.kkkkk.\nk.kk..k\n.kkkkk.\n..k.k..\n..k..kk','ibis':'.kk....\nk.k....\nk..kkk.\n..kkkkk\n...kkk.\n...k.k.\n..kk.kk','roseau':'.k.\nkk.\nkk.\nkk.\n.k.\n.k.','pain':'.kk.\nkkkk','bouche':'.kkk.\nk...k\n.kkk.','was':'kk.\n.kk\n.k.\n.k.\n.k.\nk.k','main':'kkkkk\n..kkk','nfr':'..k..\n.kkk.\n..k..\n.kkk.\n.kkk.','djed':'kkk\n.k.\nkkk\n.k.\nkkk\n.k.\nkkk'}
