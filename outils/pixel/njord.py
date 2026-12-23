from px import *
R['argent']=hx('0d0e16 2c3344 50596c 808c9c b0bcc6 dde4e6 ffffff')
R['hale']=hx('140a0c 472824 78463a a86e52 cc9672 e8c09a fbe4c6')
R['onde']=hx('04121a 0a3040 125064 1c7a8a 3cacb0 84dcd2 e0fff4')
R['phoque']=hx('080a10 141a26 222c3c 344256 4c5e74 7088a0 a8bccc')
def rame(s,x,ch):
    """rame de gouverne : pelle en haut, rune de l'eau"""
    s.forme([(x-2.6,56),(x+2.6,56),(x+2.6,131),(x-2.6,131)],'brun',3,lisse=False,amb=2.5)
    for y in range(104,128,5): s.ligne([(x-2,y+2),(x+2,y)],R['cuir'][5]);s.ligne([(x-2,y+3),(x+2,y+1)],R['cuir'][1])
    s.forme([(x-3,58),(x-7,52),(x-11,42),(x-11.5,28),(x-9.5,12),(x-4,3),(x,1.5),(x+4,3),(x+9.5,12),(x+11.5,28),(x+11,42),(x+7,52),(x+3,58)],'brun',9,amb=2.1,force=4.6)
    [s.ligne([(x+u,8+abs(u)*.9),(x+u*1.1,42-abs(u)*.4)],R['brun'][2]) for u in(-8,-3,4,8)];s.forme([(x-10,13),(x-4.4,3.2),(x,1.2),(x+4.4,3.2),(x+10,13),(x+6,11.5),(x+3,8),(x,12),(x-3,8),(x-6,11.5)],'fer',3,lisse=False,amb=2.4)
    for px_,py in((x-7,9),(x,5),(x+6,9)): s.px([px_],[py],R['fer'][6])
    s.forme([(x-11.4,43),(x+11.6,43),(x+10.6,49),(x-10.4,49)],'or',2.6,lisse=False,amb=2.4)
    for k in range(-8,10,4): s.px([x+k],[45.5],R['or'][1]);s.px([x+k+1],[46.5],R['or'][6])
    s.forme([(x-4.4,55),(x+4.4,55),(x+3.8,62),(x-3.8,62)],'or',2,lisse=False,amb=2.5)
    g=R['onde'];a,b,c=(g[3],g[5],g[6]) if ch>.6 else (g[2],g[4],g[5]) if ch>.3 else (g[2],g[3],g[5])
    s.texte(int(x)-6,15,'''
.....aa......
....abba.....
....abcba....
....abbcba...
....ab.bcba..
....ab..bcba.
....ab...bba.
....ab....a..
....ab.......
....ab.......
....ab.......
....ab.......
....aba......
.....a.......
.aa...aa...a.
abba.abba.aba
a..aba..aba.a
.aa.a.aa.a.a.
abba.abba.aba
a..aba..aba.a''',{'a':a,'b':b,'c':c})
    s.forme([(x-4,127),(x+4,127),(x+4,133),(x-4,133)],'or',2,lisse=False,amb=2.4)
def njord(b=0,cl=False,ch=1.):
    s=Toile(178,137);P=R['hale'];cx=92;M=lambda q:[(2*cx-x,y) for x,y in q][::-1];rg=np.random.default_rng(3)
    yy,xx=np.mgrid[0:s.H,0:s.W]+.5
    # ---- manteau bleu de mer
    s.forme([(58,58+b),(126,58+b),(143,78),(149,116),(35,116),(41,78)],'mer',12,amb=1.6,force=3.6)
    for x0,x1,x2 in((50,44,40),(57,52,49),(127,133,137),(134,141,145)): s.meche((x0,74+b),(x1,96),(x2,115),7,7,'mer',2.9 if x0<92 else 2.3)
    # ---- broigne : ecailles d'argent
    s.forme([(64,60+b),(cx,54+b),(120,60+b),(122,86),(118,126),(66,126),(62,86)],'phoque',14,amb=1.2)
    for j in range(12,-1,-1):
        for i in range(11):
            x=66+i*5.2+(j%2)*2.6;y=60+j*4.4+b*(j<5)
            if x>119 or y>112: continue
            l=1-abs(x-84)/42;m=(np.abs(xx-x)<2.7)&(yy>y-3)&(yy<=y);m|=((xx-x)/2.8)**2+((yy-y)/3.4)**2<1;m&=yy>y-3
            s.pose(m,'fer' if (i*3+j*5)%23 else 'onde',1.5+2.*l+(yy<y)*.5-.5*(xx-x)/2.7+(np.hypot((xx-x)/2.8,(yy-y)/3.4)>.72)*(yy>y)*.8,3)
    # galon d'or du col ouvert et ceinture
    s.forme([(63,106),(121,106),(121,115),(63,115)],'cuir',4,lisse=False,amb=2)
    for x in(68,74,110,116): s.px([x,x+1],[110,110],R['or'][5]);s.px([x,x+1],[111,111],R['or'][2])
    m=(xx-cx)**2+(yy-111)**2<92;s.pose(m,'or',s.vol(m,5,amb=2,force=4.6),1);m=(xx-cx)**2+(yy-111)**2<44;s.pose(m,'mer',s.vol(m,6,amb=1.8),1)
    # noeud de navire : petit knorr
    s.texte(86,105,'......b.....\n......b.....\n..aaaabaaa..\n..acacbcac..\n..acacbcac..\n..aaaabaaa..\nb.....b....b\nbb....b...bb\n.bbbbbbbbbb.\n..bbbbbbbb..',{'a':R['lin'][6],'b':R['or'][5],'c':R['rouge'][4]})
    # ---- bras droit de l'image, main posee sur le comptoir
    s.forme(capsule((132,70+b),(141,93),10.5,9),'mer',9,amb=2);s.ligne([(134,82),(139,86),(147,83)],R['mer'][1]);s.ligne([(135,90),(141,93),(148,90)],R['mer'][1])
    s.forme(capsule((141,95),(136,113),8.6,6.6),'hale',8,amb=1.9)
    s.forme([(132,94),(150,96),(146,109),(130,107)],'cuir',7,lisse=False,amb=2)
    for x,y in((136,99),(141,100),(145,101),(135,103),(140,104),(144,105)): s.px([x],[y],R['cuir'][6]);s.px([x+1],[y+1],R['cuir'][1])
    for t in(0,1): s.forme([(131.6-t*2,93+t*13),(151-t*4.4,95+t*13),(150.3-t*4.4,98.4+t*13),(131-t*2,96.4+t*13)],'or',2,lisse=False,amb=2.5)
    s.forme([(124,113),(144,114),(147,121),(144,127),(124,127),(121,120)],'hale',6,amb=2.1)
    for k in range(4): s.forme(capsule((125.5+k*5.3,120),(125+k*5.3,127),2.6,2.4),'hale',3,amb=2.5)
    s.forme(capsule((124,117),(133,119),2.6,2.3),'hale',3,amb=2.8);s.forme([(129,119.4),(134,119.4),(134,122.4),(129,122.4)],'fer',2,lisse=False,amb=2.8);s.px([131,132],[120,120],R['onde'][5])
    # ---- rame et bras gauche de l'image
    rame(s,21,ch)
    s.forme(capsule((52,70+b),(45,95),10.5,9.4),'mer',9,amb=2.7);s.ligne([(43,82),(48,85),(55,82)],R['mer'][1]);s.ligne([(42,90),(48,93),(54,90)],R['mer'][1])
    s.forme(capsule((45,98),(28,92),8.8,6.6),'hale',8,amb=2.5)
    s.forme([(30,83.5),(45,87),(44,106),(29,100.6)],'cuir',7,lisse=False,amb=2.4)
    for x,y in((35,90),(39,91),(34,95),(39,96),(35,99)): s.px([x],[y],R['cuir'][6]);s.px([x+1],[y+1],R['cuir'][1])
    for x,dy in((28.6,0),(43,4.3)): s.forme([(x,82.6+dy),(x+3.4,83.1+dy),(x+3,102.6+dy),(x-.4,101.6+dy)],'or',2,lisse=False,amb=2.6)
    s.forme(capsule((27.5,86),(27.5,97),4.8,4.8),'hale',5,amb=2.5)
    for k in range(4): s.forme(capsule((16+(k==3),84+k*4.6),(25.4,84.6+k*4.6),2.5,2.5),'hale',3,amb=2.6)
    s.forme(capsule((26.4,81.6),(18.6,79.6),2.6,2.2),'hale',3,amb=2.9)
    # ---- col en peau de phoque, deux fibules
    for rang in range(3):
        for i in range(17):
            u=(i+.5*(rang%2))/16.5*2-1
            if abs(u)>1: continue
            x=cx+u*(43-5*rang);y=57+b+rang*4+7*(1-u*u)-3*(rang==0);s.meche((x,y-5),(x+u*5,y+2),(x+u*11+rg.normal(0,1.2),y+10+rg.random()*4),7,1,'phoque',2.3+.45*rang)
    for sx in(-1,1):
        x,y=cx+sx*31,69+b;m=((xx-x)/6.4)**2+((yy-y)/5.4)**2<1;s.pose(m,'or',s.vol(m,5,amb=2.3 if sx<0 else 1.9,force=4.6),1)
        s.texte(int(x)-3,int(y)-2,'..kkk..\n.k.k.k.\nkkk.kkk\n.k.k.k.\n..kkk..',{'k':R['or'][1]});s.px([x],[y],R['onde'][5])
    # perles de verre et d'ambre entre les fibules (cachees en partie par la barbe)
    for k in range(11):
        u=k/10*2-1;x=cx+u*25;y=72+b+11*(1-u*u);q=(xx-x)**2+(yy-y)**2<5.6;s.pose(q,('braise','onde','argent')[k%3],s.vol(q,2.4,amb=2.4),1)
    # ---- cheveux arriere, longs et pousses par le vent
    y=b
    for sx in(-1,1):
        for k in range(7): s.meche((cx+sx*(8+k),17+y+2.4*k),(cx+sx*(20-.3*k),30+y+3*k),(cx+sx*(21-1.6*k+rg.random()*2),62+y+1.8*k),7,1.6,'argent',2.5 if sx<0 else 2)
    # ---- cou, tete, oreilles
    s.forme([(83,44+y),(101,44+y),(103,60+y),(81,60+y)],'hale',6,amb=1.1)
    s.forme([(78.5,26+y),(82,17+y),(92,14+y),(102,17+y),(105.5,26+y),(104.5,42+y),(100,50+y),(92,53+y),(84,50+y),(79.5,42+y)],'hale',10,amb=2.5,force=3.7)
    # barbe pleine : longue, tressee au bout, meches de mer
    B=[]
    for rang,(y0,y1,n,larg,w) in enumerate(((44,87,9,23,6.4),(45,83,8,19,6),(46,76,7,15,5.4))):
        for i in range(n):
            u=(i/(n-1))*2-1;B.append((rang,abs(u),u,y0-8*abs(u)+y,y1-22*abs(u)**1.5+rg.normal(0,1.6)+y,larg,w))
    for rang,_,u,y0,y1,larg,w in sorted(B,key=lambda z:(z[0],-z[1])): s.meche((cx+u*13,y0),(cx+u*larg*1.12,(y0+y1)/2),(cx+u*larg*.6-2*(rang==0),y1),w,1.2,'argent',2.2+.38*rang)
    for sx in(-1,1):
        x=cx+sx*7
        for k in range(5): yk=63+y+k*4.4;w=5-k*.45;d=1 if (k%2)^(sx>0) else -1;s.meche((x-d*w*.5,yk),(x+d*w*.35,yk+2),(x+d*w*.55,yk+6),w,w*.5,'argent',3.5)
        s.forme([(x-3,84+y),(x+3,84+y),(x+3,88.4+y),(x-3,88.4+y)],'or',2,lisse=False,amb=2.7);s.px([x-1,x+1],[86+y]*2,R['or'][1]);s.meche((x,88+y),(x+1,91+y),(x-1,96+y),4.6,1,'argent',3)
    for sx in(-1,1):
        s.meche((cx+sx*.5,43+y),(cx+sx*9,42+y),(cx+sx*13,58+y),5.6,1.2,'argent',3.5);s.meche((cx+sx*.5,44+y),(cx+sx*7,44+y),(cx+sx*8,55+y),4.6,1,'argent',4)
    s.ligne([(89,48+y),(95,48+y)],hx('8a4a44')[0]);s.ligne([(90,49+y),(94,49+y)],hx('b46c5c')[0])
    # ---- visage : regard clair, rides du large
    k,a,q,c,d,e,f=P;A=R['argent'];o=R['onde']
    s.texte(80,26+y,'''
......dc......cd........
..hHHHhhc....chhHHHh....
.hHWWWHHhc..chHHWWHHh...
hHhhhhHHHkbbkHHHhhhhHh..
.h.kkkkkhbffbhkkkkk.hb..
...kwOokkbffbkkwOokk.b..
..c.bwobbbffbbbwobb.cb..
.f.ccbbccdffcbccbbcc.b..
.fe.ccccddffcbbccc..bb..
..fee...dfffcbb...ccb...
...cffe.dfffdcb.cccb....
....bcc.dfffdcb.ccb.....
......bcabffbacbb.......
.......bcaddacb.........''',{'k':k,'a':a,'b':q,'c':c,'d':d,'e':e,'f':f,'h':A[2],'H':A[4],'W':A[6],'w':(R['lin'][6] if not cl else c),'O':(o[4] if not cl else c),'o':(o[1] if not cl else q)})
    for q_ in([(85,22+y),(90,21+y)],[(94,21+y),(99,22+y)]): s.ligne(q_,c)
    # ---- meches du front, bandeau d'or a vague
    for k_,(x0,x1,x2,y2,w) in enumerate(((100,108,107,40,6),(84,75,77,40,6),(97,105,105,31,6),(87,78,79,31,6),(94,100,102,23,6),(90,83,81,23,6))):
        s.meche((x0,13+y),(x1,18+y),(x2,y2+y),w,1.4,'argent',3.5 if x0<92 else 2.7)
    s.meche((96,11+y),(88,8+y),(79,20+y),6,2,'argent',3.9);s.meche((90,11+y),(99,7+y),(106,20+y),6,2,'argent',3.1);s.meche((88,13+y),(92,8+y),(98,13+y),6,3,'argent',4)
    s.forme([(77,19.6+y),(84,18.4+y),(92,18+y),(100,18.4+y),(107,19.6+y),(107,23.4+y),(100,22.2+y),(92,21.8+y),(84,22.2+y),(77,23.4+y)],'or',2.4,lisse=False,amb=2.6)
    for x in(80,84,99,103): s.px([x,x+1],[20.6+y,21+y],R['or'][1])
    s.forme([(92,14.6+y),(95.8,19.6+y),(92,25+y),(88.2,19.6+y)],'onde',3,lisse=False,amb=2.6,force=4.4);s.px([91,91],[17+y,18+y],R['onde'][6])
    return s
if __name__=='__main__': njord().vue(7).save('n.png')
