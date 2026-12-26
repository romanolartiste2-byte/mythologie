"""Monnaie du Japon : piece de bronze a trou carre, et pierre courbee (magatama). python3 jetons.py [dossier img]"""
from inari import *
I=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','img')
def sauve(s,n): Image.fromarray(np.dstack([s.c,s.a*255]).astype(np.uint8),'RGBA').resize((s.W*4,s.H*4),0).save(f'{I}/shop/j-{n}.webp',lossless=True,method=6)
s=Toile(20,20);yy,xx=np.mgrid[0:20,0:20]+.5;d=np.hypot(xx-10,yy-10);q=np.maximum(abs(xx-10),abs(yy-10))
m=(d<9)&(q>2.5);s.pose(m,'bronze',3.6-(xx-10)*.09-(yy-10)*.12,1);s.pose((d<9)&(d>7.2),'bronze',4.8-(xx-10)*.1-(yy-10)*.13,0);s.pose((q>2.5)&(q<4),'bronze',4.8-(xx-10)*.1-(yy-10)*.13,0)
for x,y in((9,4),(10,4),(9,15),(10,15),(4,9),(4,10),(15,9),(15,10)): s.px([x],[y],R['bronze'][1])
s.a[8:12,8:12]&=False
for i in range(8,12):
    for a,b in((i,7),(i,12),(7,i),(12,i)): s.px([a],[b],R['bronze'][0])
sauve(s,'mon')
s=Toile(20,20);m=(np.hypot(xx-9,yy-6.6)<5.2);t=s.masque([(4.5,8),(9,11.6),(14,8),(15.6,11.5),(13.6,15.6),(8,18),(7,17),(10,14.4),(9.6,11.8)]);m|=t
m&=np.hypot(xx-9,yy-6.4)>1.3;s.pose(m,'jade',s.vol(m,4,amb=2.8),1);s.px([6,7],[4,3],R['jade'][6]);sauve(s,'magatama')
