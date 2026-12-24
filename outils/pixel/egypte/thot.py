"""Thot, tete d'ibis sacre. Meme grille qu'Hermes (178x137)."""
from base_eg import *
def bras_or(s,pts,g,n=3):
    """large bracelet d'or a rangs d'email"""
    s.forme(pts,'or',5,lisse=False,amb=2.1,force=4.4)
def thot(b=0,cl=False,piece=True,g=1):
    s=Toile(178,137);yy,xx=grille(s);cx=92;P=R['cuivre'];O=R['or'];E=R['ebene'];y0=b
    # ---- manteau de plumes d'ibis, derriere : grandes remiges blanches a bout noir
    for sx in(1,-1):
        dt=-(.9 if sx>0 else 0)
        for k in range(9): # remiges
            plume(s,(cx+sx*(29-2.2*k),62+b),(cx+sx*(60-5.2*k),76+b),(cx+sx*(56-5*k),114+1.2*k),7.6,3.4,3.7-.1*k+dt,.9)
        for k in range(8): # couvertures, bout noir court
            plume(s,(cx+sx*(28-2*k),60+b),(cx+sx*(54-4.8*k),67+b),(cx+sx*(52.5-4.8*k),94+1.5*k),7,2.6,4.2-.1*k+dt,.86)
    # ---- bras droit de l'image
    s.forme(capsule((121,71+b),(131,94),7.8,6.4),'cuivre',8,amb=1.7)
    # ---- torse
    s.forme([(80,50),(104,50),(110,62+b),(74,62+b)],'cuivre',6,amb=1.4)
    T=s.forme([(64,63+b),(76,58+b),(108,58+b),(120,63+b),(121,72),(115,86),(110,99),(111,116),(73,116),(74,99),(69,86),(63,72)],'cuivre',14,amb=2.1,force=4.2)
    s.ligne([(73,84),(79,88),(87,87),(91,84)],P[2]);s.ligne([(93,84),(98,87),(105,87),(111,83)],P[1])
    s.ligne([(92,85),(92,104)],P[2]);s.ligne([(91,88),(91,103)],P[4])
    s.ligne([(84,93),(82,99),(84,104)],P[2]);s.ligne([(101,93),(103,99),(101,104)],P[1]);s.px([92,92],[106,107],P[1])
    # echarpe de lin plisse, en travers
    B=s.masque([(67,61+b),(80,59+b),(114,99),(111,111)],False)&T
    u=(xx-67)*.62-(yy-61)*.56;s.pose(B,'lin',4.1+1.5*np.sin(u*1.45)-.02*(xx-67),1)
    for q in([(80,60+b),(113,99)],[(67,63+b),(110,111)]): s.ligne(q,O[4])
    # pagne et ceinture
    m=(yy>110)&(yy<137)&(np.abs(xx-cx)<21+.16*(yy-110));s.pose(m,'lin',3.6+1.4*np.sin((xx-cx)*1.15)-.05*np.abs(xx-cx-(-8)),1)
    s.forme([(71,104),(113,104),(114,112),(70,112)],'or',4,lisse=False,amb=2.2)
    for k in range(10):
        x=int(72+4.3*k);s.texte(x,107,'aa\naa',{'a':R['turq'][4] if k%2 else R['corna'][3]});s.px([x],[107],R['turq'][6] if k%2 else R['corna'][5])
    s.forme([(84,102),(100,102),(102,108),(100,116),(84,116),(82,108)],'or',4,lisse=False,amb=2.4)
    s.forme([(86.5,104.5),(97.5,104.5),(97.5,113.5),(86.5,113.5)],'lapis',4,lisse=False,amb=2,cont=1);s.texte(89,106,S['oeil'].replace('.....','.....'),{'k':O[5]})
    # ---- avant-bras droit et paume offerte
    s.forme(capsule((132,96),(149,91),6.8,4.8),'cuivre',7,amb=1.9)
    s.forme([(135,88.6),(147.5,85),(151.5,96.5),(139.5,103)],'or',7,lisse=False,amb=1.9,force=4.4)
    s.forme([(139,88.8),(144,87.4),(148,98),(143,100.4)],'lapis',5,lisse=False,amb=2.2,cont=0);s.ligne([(141,88),(145,99)],R['turq'][4]);s.px([142,143,144],[91,94,97],R['corna'][4])
    s.forme([(151,88),(161,85),(168,86),(168,91),(161,95),(152,96)],'cuivre',4,amb=2.2)
    for k,(x,y) in enumerate(((173,80),(170.5,78.5),(167,78))): s.forme(capsule((166.5-k*2,87+.8*k),(x,y),2.2,1.7),'cuivre',2.4,amb=2.6)
    s.forme(capsule((155,88),(153.5,80),2.4,1.8),'cuivre',2.6,amb=2.8)
    # ---- armilles des bras
    s.forme([(117.5,80),(133.5,76.5),(135.5,82.5),(119.5,86.5)],'or',4,lisse=False,amb=1.8);s.ligne([(119.5,83),(134,79.5)],R['turq'][3])
    # ---- grand collier : rangs d'email
    r=np.hypot((xx-cx)/1.36,yy-(45+b));a=np.arctan2(yy-(45+b),(xx-cx)/1.36);C=(yy>55.5+b+.24*np.clip(np.abs(xx-cx)-15,0,40));lum=1.15*np.cos(a-2.3)-.1
    D=C&(r<37.4)&(r>10)
    e=nd.binary_dilation(D)&~D;s.c[e]=K;s.a|=e
    for r0,r1,ra,n,t in((10,14,'or',0,3.4),(14,17,'turq',22,3.6),(17,18.2,'or',0,4),(18.2,21.2,'corna',26,3.4),(21.2,22.4,'or',0,4),(22.4,25.6,'lapis',30,3.8),(25.6,26.8,'or',0,4.2),(26.8,29.4,'corna',36,3.6),(29.4,30.4,'or',0,4.2),(30.4,33,'turq',40,3.9),(33,34,'or',0,4.2),(34,37.4,'lapis',44,4.4)):
        m=D&(r>=r0)&(r<r1);v=t+lum
        if n:
            f=(a*n/math.pi*1.02)%1;v=v+.9*np.cos((f-.4)*6.28)-(f>.86)*2.2-.35*(r-r0)
        s.pose(m,ra,v,0)
    def EP():
        for sx in(-1,1):
            for k in range(5):
                u=math.radians(12+17*k);x0,y_=cx+sx*(29+.4*k),59.5+b+.9*k;L=17-1.2*k
                plume(s,(x0,y_),(x0+sx*L*.6*math.cos(u)+sx*2,y_+L*.45*math.sin(u)-1.5),(x0+sx*L*math.cos(u),y_+L*math.sin(u)),5.4,2,4.4-(1.1 if sx>0 else 0)-.12*k,.78)
            q=lambda L:[(cx+sx*x,y+b) for x,y in L]
            s.forme(q([(26,56),(31,55.5),(34,58),(34.5,62),(31,65),(27,64)]),'or',4,amb=2.7 if sx<0 else 2.1);s.px([cx+sx*31],[60+b],K);s.px([cx+sx*30,cx+sx*32],[60+b,60+b],R['corna'][4]);s.ligne(q([(30,62),(32,64)]),R['or'][1])
    # epaules : fermoirs a tete de faucon simplifies, boutons d'or
    for sx in(-1,1): s.c[:]=s.c
    EP()
    # ---- bras gauche de l'image : leve, il ecrit
    s.forme(capsule((65,71+b),(55,95),8,7),'cuivre',8,amb=2.3)
    s.forme([(51.5,78),(67.5,83.5),(65.5,89.5),(49.5,84)],'or',4,lisse=False,amb=2.3);s.ligne([(51,81.5),(66,87)],R['turq'][4])
    s.forme(capsule((54,97),(41,79),7.2,4.8),'cuivre',7,amb=2.3);s.ligne([(58,91),(55,90),(52,87)],P[2])
    s.forme([(36.5,82.5),(45.5,75.5),(54.5,87),(44.5,95)],'or',7,lisse=False,amb=2.3,force=4.4)
    s.forme([(39.5,85.5),(48,79),(51.8,84),(43,91)],'lapis',5,lisse=False,amb=2.8,cont=0);s.ligne([(41.5,88.5),(50,81.8)],R['turq'][4]);s.px([43,45,48],[87,85,83],R['corna'][4])
    # main et calame
    s.forme([(33,73),(39,67),(45,69),(46,75),(41,80),(36,79)],'cuivre',5,amb=2.4)
    s.meche((67,41),(50,58),(24,84),4.2,2.6,'papyrus',3.6,pointe=False)
    for x,y in((60,48.5),(52,57)): s.ligne([(x-1.5,y-1.5),(x+1.5,y+1.5)],R['papyrus'][1])
    s.forme([(26,79),(30,82.5),(24,87),(21.5,86.5)],'ebene',2,lisse=False,amb=2.4)
    for k,(x,y,x2,y2) in enumerate(((44,67,36,70),(45.5,70.5,36.5,74),(45,74.5,38,77.5))): s.forme(capsule((x,y),(x2,y2),2.2,1.9),'cuivre',2.6,amb=2.9-.2*k)
    s.forme(capsule((40,65.5),(33.5,72),2.1,1.8),'cuivre',2.4,amb=3)
    # ---- perruque : pan arriere et pans de devant
    def pan(q,cxl,amb,ph=0):
        m=s.masque(q);v=s.vol(m,7,amb=amb,force=3.8);s.pose(m,'lapis',v,1);z=((yy-y0+.10*(xx-cxl)**2/4+ph)%6)<1.9;s.pose(m&z&nd.binary_erosion(m),'or',v+.6,0);return m
    pan([(101,40+y0),(107,46+y0),(112,60+y0),(114,69+y0),(112,75+y0),(103,75+y0),(100,68+y0),(98,56+y0)],107,1.3)
    # cou d'ibis, peau nue et noire
    N=s.forme([(86,40+y0),(105,40+y0),(103,48+y0),(102,56+y0),(105,66+y0),(88,68+y0),(85,54+y0)],'ebene',7,amb=2,force=4)
    for k in range(5): s.ligne([(93,47+4*k+y0),(98,48.5+4*k+y0),(102,47.5+4*k+y0)],E[1])
    # tete et bec
    bec=[(108,29.5+y0),(116,30.3+y0),(125,33.6+y0),(133,40+y0),(138.6,49+y0),(141,60+y0),(139,60.4+y0),(134.6,51.5+y0),(128,44.4+y0),(119.5,40.6+y0),(111,39.6+y0),(106,38+y0)]
    m=s.masque(bec);s.pose(m,'ebene',s.vol(m,4.2,amb=2.3,force=4.7),1)
    s.ligne([(110,35.5+y0),(118,35.8+y0),(126,39.6+y0),(132.5,45.6+y0),(136.8,53+y0),(139,58+y0)],E[0])
    s.ligne([(112,33+y0),(118,33.4+y0),(122,34.8+y0)],E[1]);s.px([112,113],[32+y0,32+y0],E[0])
    s.ligne([(114,31+y0),(120,32.2+y0),(127,36+y0),(133,42+y0)],E[5]);s.px([118,119,120,121],[31+y0,32+y0,32+y0,33+y0],E[6])
    s.forme([(84,33+y0),(88,25+y0),(96,21.5+y0),(104,23+y0),(110,28+y0),(112,33+y0),(110,39+y0),(105,43+y0),(96,45+y0),(87,43+y0)],'ebene',10,amb=2.4,force=4.4)
    s.ligne([(110,30+y0),(111,34+y0),(109,39+y0)],E[1])
    # pan de gauche, calotte
    pan([(82,27+y0),(75,35+y0),(71,48+y0),(69,62+y0),(69,72+y0),(71,77+y0),(81,77+y0),(85,70+y0),(87,58+y0),(90,44+y0),(92,33+y0),(90,26+y0)],77,2.0,2)
    q=[(78,33+y0),(80,24+y0),(87,18+y0),(96,17+y0),(103,20+y0),(106,24+y0),(100,24+y0),(95,28+y0),(92,35+y0),(89,42+y0),(80,42+y0)]
    m=s.masque(q);v=s.vol(m,8,amb=2.1,force=4);s.pose(m,'lapis',v,1);z=(np.hypot(xx-106,(yy-(39+y0))*.95)%5.2)<1.8;s.pose(m&z&nd.binary_erosion(m),'or',v+.5,0)
    # bandeau d'or au bord de la perruque
    s.meche((106,24.4+y0),(94,24+y0),(90.5,43+y0),2.6,2.4,'or',3.6,pointe=False)
    # oeil : cerne d'or, trait oudjat turquoise
    s.texte(98,27+y0,'''
...ggggg....
.ggkkkkkg...
gkkwIIkkkg..
gkwIIKIwkkgg
.gkkIIIkkg..
..ggkkkgg...
...tgg.t....
...t....tt..
..tt......t.
..t.......t.
.........tt.'''.replace('g','g') if not cl else '''
...ggggg....
.gg.....g...
g........g..
gkkkkkkkkkgg
.gkkkkkkkg..
..ggggggg...
...t...t....
...t....tt..
..tt......t.
..t.......t.
.........tt.''',{'g':O[5],'k':E[0],'w':R['lin'][6],'I':R['corna'][4],'K':E[0],'t':R['turq'][4]})
    # ---- couronne lunaire : croissant et disque
    s.forme([(88,16.5+y0),(98,16.5+y0),(100,20.5+y0),(86,20.5+y0)],'or',3,lisse=False,amb=2.4)
    yl=9.2+y0;d=np.hypot(xx-93,yy-yl);w=(np.hypot(xx-93,yy-(yl+.5))<12)&(np.hypot(xx-93,yy-(yl-5.2))>10.6);s.pose(w,'or',s.vol(w,3,amb=2.5,force=4.4),1)
    m=d<7.4;s.pose(m,'lune',4.4+1.1*(np.hypot(xx-91,yy-yl+1.5)<4.6)-1.1*(np.hypot(xx-91.6,yy-yl+1.4)>6.8)-.9*(np.hypot(xx-95.5,yy-yl-2)<2.2)-.6*(np.hypot(xx-91,yy-yl+2.6)<1.4)-.9*(np.hypot(xx-90.5,yy-yl+2)>7.6),1)
    # ---- plume de Maat au-dessus de la paume, et sa lueur (piece mobile)
    if piece:
        px_,py_=161,64
        TQ=[R['turq'][1],R['turq'][2],R['turq'][3],R['turq'][5],R['lin'][6],R['lin'][6],R['lin'][6]]
        s.meche((px_-2.4,py_+6.8),(px_-4.4,py_-1),(px_+1,py_-5),5,3.2,TQ,3.7);s.meche((px_-.2,py_-4.6),(px_+4.8,py_-6.8),(px_+4.4,py_-1.2),3.2,1.4,TQ,3.7)
        s.ligne([(px_-3,py_+6),(px_-3,py_),(px_+1,py_-3.6)],R['turq'][3])
        for k in range(2): s.px([px_-5+k*.4],[py_+1+2*k],R['turq'][3])
        for x,y in((px_-8,py_-5),(px_+4,py_+4)): s.texte(x-1,y-1,'.a.\naba\n.a.',{'a':R['turq'][4],'b':R['turq'][6]})
        s.px([px_+7,px_+2],[py_+1,py_+7],R['turq'][5])
    return s
if __name__=='__main__':
    D=sys.argv[1];t=thot();t.vue(7,(40,60,130)).save(D+'/t.png')
