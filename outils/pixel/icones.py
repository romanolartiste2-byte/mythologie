"""petites icones 32x32 des etapes d'expedition"""
import sys;from px import *
I={}
def ic(n):
    def d(g): I[n]=g;return g
    return d
@ic('fight')
def a(s):
    for q in(1,-1):
        X=lambda P:[(16+q*(x-16),y) for x,y in P]
        s.forme(X([(25,2),(29,2),(29,6),(13,22),(10,19)]),'fer',3,lisse=False,amb=2.6);s.forme(X([(7,17),(15,25),(13,27),(5,19)]),'or',2,lisse=False,amb=2.6);s.forme(X([(8,22),(10,24),(5,29),(3,27)]),'cuir',2,lisse=False,amb=2.6)
@ic('elite')
def b(s):
    s.forme([(5,12),(8,5),(16,2),(24,5),(27,12),(25,19),(21,21),(21,28),(11,28),(11,21),(7,19)],'lin',9,amb=2.2);[s.forme([(16+q*3,11),(16+q*9,11),(16+q*8,17),(16+q*3,16)],'noir',3,amb=1) for q in(-1,1)];[s.px([16+q*6],[13],R['braise'][4]) or s.px([16+q*6-1],[13],R['braise'][3]) for q in(-1,1)];s.forme([(16,17),(18,21),(14,21)],'noir',2,lisse=False,amb=1);[s.ligne([(x,24),(x,28)],R['noir'][0]) for x in(13,16,19)]
@ic('rest')
def c(s):
    s.forme(capsule((5,28),(26,24),2.4,2.4),'brun',2,amb=2.6);s.forme(capsule((6,24),(27,28),2.4,2.4),'brun',2,amb=3)
    for p,t,w in(((10,24,6,16,11,8),2.6,8),((21,24,27,17,21,10),2.6,8),((16,25,10,12,17,2),3.2,11),((16,25,20,17,16,10),5,6)): s.meche(p[:2],p[2:4],p[4:],w,1,'braise',t,1 if t<5 else 0)
@ic('treasure')
def d(s):
    s.forme([(3,15),(29,15),(28,28),(4,28)],'brun',5,lisse=False,amb=2.4);s.forme([(3,15),(5,6),(11,4),(21,4),(27,6),(29,15)],'cuir',5,lisse=False,amb=2.8)
    for x in(8,24): s.forme([(x-1.5,5),(x+1.5,5),(x+1.5,28),(x-1.5,28)],'or',2,lisse=False,amb=2.6)
    s.forme([(3,14),(29,14),(29,17),(3,17)],'or',2,lisse=False,amb=2.8);s.forme([(13,13),(19,13),(19,21),(13,21)],'or',3,lisse=False,amb=3);s.px([15,16,15,16],[16,16,18,17],R['noir'][0])
@ic('boss')
def e(s):
    s.forme([(4,24),(2,8),(9,15),(16,3),(23,15),(30,8),(28,24)],'or',5,lisse=False,amb=2.6);s.forme([(4,23),(28,23),(28,29),(4,29)],'or',3,lisse=False,amb=2.3)
    for x,r in((9,'verre'),(16,'rouge'),(23,'verre')): m=s.masque(capsule((x,25.5),(x,26.5),2,2));s.pose(m,r,s.vol(m,2,amb=3),1)
    [s.px([x,x],[y,y-1],R['lin'][6]) for x,y in((2,8),(16,3),(30,8))]
@ic('event')
def g(s):
    s.forme([(6,6),(25,4),(26,26),(7,28)],'peste',8,lisse=False,amb=3.2);s.forme(capsule((5,6),(26,4),2.6,2.6),'peste',2.6,amb=2.6);s.forme(capsule((6,28),(27,26),2.6,2.6),'peste',2.6,amb=2.4)
    s.texte(12,9,'.kkkk.\nkk..kk\n....kk\n...kk.\n..kk..\n..kk..\n......\n..kk..\n..kk..',{'k':R['rouge'][2]})
if __name__=='__main__':
    R['peste']=hx('0a0a06 4a3a18 7a6028 a88c44 d0b870 ecdca0 fff6d0');D=sys.argv[1];o=Image.new('RGB',(6*200,200),(30,30,40))
    for i,(n,g_) in enumerate(I.items()):
        s=Toile(32,32);g_(s);im=np.dstack([s.c,s.a*255]).astype(np.uint8);im=Image.fromarray(im,'RGBA').resize((128,128),0);im.save(f'{D}/n-{n}.webp',lossless=True,quality=90);o.paste(im,(i*200+36,36),im)
    o.save('ic.png')
