"""dos des cartes, une version par mythologie"""
import objets as O,sys
from px import *
W,H=100,140;O.W,O.H=W,H;O.yy,O.xx=np.mgrid[0:H,0:W]+.5;yy,xx=O.yy,O.xx;O.BB=O.B[(yy-.5).astype(int)%4,(xx-.5).astype(int)%4];rond=O.rond
R['argent']=hx('0d0e16 2c3344 50596c 808c9c b0bcc6 dde4e6 ffffff')
def cadre(r,acc):
    s=Toile(W,H);s.a[:]=True;s.pose(yy>0,'noir',1.6);m=(xx>2)&(xx<98)&(yy>2)&(yy<138);s.pose(m,acc,np.where((xx<6)|(yy<6),4.6,np.where((xx>94)|(yy>134),2,3.2)),1)
    m=(xx>7)&(xx<93)&(yy>7)&(yy<133);d=np.hypot((xx-50)/52,(yy-70)/74);s.pose(m,r,1.1+3*np.clip(1-d,0,1)+O.BB*.8,1);return s
def nord():
    s=cadre('mer','argent')
    # entrelacs du bord
    for y in range(12,128,10):
        for x in(9,86): s.texte(x,y,'.k.k.\nk.k.k\n.kgk.\nk.k.k\n.k.k.',{'k':R['argent'][3],'g':R['or'][5]})
    for x in range(20,80,10):
        for y in(9,126): s.texte(x,y,'.k.k.\nk.k.k\n.kgk.\nk.k.k\n.k.k.',{'k':R['argent'][3],'g':R['or'][5]})
    # couronne de runes
    P=[(50+31*math.cos(k*math.pi/6),70+38*math.sin(k*math.pi/6)) for k in range(12)];q=np.abs(np.hypot((xx-50)/31,(yy-70)/38)-1)<.13;s.pose(q,'pierre',s.vol(q,4,amb=2.4),1)
    G=['k..\nkk.\nk.k\nk..\nk..','kk.\nk.k\nkk.\nk..\nk..','k.k\nkkk\nk.k\nk.k\nk.k','.k.\nkkk\nk.k\n.k.\n.k.','k..\nkkk\nk.k\nkkk\nk..','.k.\n.kk\n.k.\nkk.\n.k.']
    for i,(x,y) in enumerate(P): s.texte(int(x)-1,int(y)-2,G[i%6],{'k':R['glace'][5]})
    # Mjolnir
    s.forme([(47,58),(53,58),(52.6,38),(47.4,38)],'cuir',3,lisse=False,amb=2.5);[s.ligne([(47.6,y+1),(52.4,y-1)],R['cuir'][1]) for y in(42,46,50,54)];rond(s,50,37,4,4,'or',4,amb=2.4)
    s.forme([(31,60),(35,56),(65,56),(69,60),(69,72),(64,77),(55,77),(50,83),(45,77),(36,77),(31,72)],'argent',8,lisse=False,amb=1.9,force=4.7)
    s.forme([(44,54),(56,54),(57,59),(43,59)],'or',2,lisse=False,amb=2.5);s.texte(41,62,'....a..a..a....\n..aba.aba.aba..\n.ab.babcbab.ba.\nab.b.bcccb.b.ba\n.ab.babcbab.ba.\n..aba.aba.aba..\n....a..a..a....',{'a':R['glace'][3],'b':R['glace'][5],'c':R['glace'][6]})
    s.ligne([(35,58),(43,58)],R['argent'][6]);O.etin(s,((33,42,2),(68,46,1),(50,95,2),(38,92,0),(62,91,0)),'glace');return s
def grec():
    s=cadre('bleu','or')
    for y in range(10,130,8):
        for x in(9,86): s.texte(x,y,'kkkkk\nk...k\nk.k.k\nk.kkk\nk....\nkkkkk',{'k':R['or'][4 if x<50 else 3]})
    for x in range(18,82,8):
        for y in(9,126): s.texte(x,y,'kkkkkkk\nk.....k\nk.kkk.k\nk.k.k.k\nk.kk..k',{'k':R['or'][4]})
    # couronne de laurier
    for sx in(-1,1):
        for k in range(11):
            u=math.radians(80-15.5*k);x,y=50+sx*30*math.cos(u),70+38*math.sin(u);d=1 if k%2 else -1;tx,ty=sx*math.sin(u),-math.cos(u);nx,ny=math.cos(u)*sx,math.sin(u)
            for e in(-1,1): s.meche((x,y),(x+tx*4+nx*e*5,y+ty*4+ny*e*5),(x+tx*10+nx*e*5,y+ty*10+ny*e*5),4.6,1,'or',3.2 if e<0 else 2.4)
    # foudre de Zeus
    for k in range(12): u=k*math.pi/6;s.ligne([(50+15*math.cos(u),70+15*math.sin(u)),(50+21*math.cos(u),70+21*math.sin(u))],R['or'][5 if k%2 else 3])
    s.forme([(55,42),(38,73),(48,73),(42,99),(63,65),(52,65),(62,42)],'or',6,lisse=False,amb=2.6,force=4.4);s.ligne([(56,45),(42,70)],R['or'][6]);s.ligne([(50,66),(60,66)],R['or'][6])
    O.etin(s,((36,50,1),(66,88,2),(34,88,0),(67,50,0)),'or');return s
if __name__=='__main__':
    D=sys.argv[1]
    for n,f in(('nordique',nord),('grecque',grec)): Image.fromarray(f().c).resize((W*4,H*4),0).save(f'{D}/dos-{n}.webp',lossless=True,quality=90,method=6)
