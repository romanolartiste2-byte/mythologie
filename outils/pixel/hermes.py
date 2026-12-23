from px import *
def aile(s,x,y,sx,L,r='plume',n=6,a0=-72,pas=17,b=0,ep=5.2,dessus=True):
    """aile deployee : remiges puis couvertures ; sx = cote"""
    for k in range(n):
        u=math.radians(a0+pas*k+b*3);l=L*(1-.085*k);dx,dy=math.cos(u)*sx,math.sin(u)
        s.meche((x+dx*2,y+dy*2),(x+dx*l*.55+sx*1.5,y+dy*l*.55-2),(x+dx*l,y+dy*l),ep,1.6,r,3.4-.25*k)
    if dessus:
        for k in range(n-1):
            u=math.radians(a0+8+pas*k+b*3);l=L*(.55-.05*k);dx,dy=math.cos(u)*sx,math.sin(u)
            s.meche((x,y),(x+dx*l*.5,y+dy*l*.5-1),(x+dx*l,y+dy*l),ep*.85,1.6,r,4.1-.25*k)
def serpents(s,x,y0,y1,amp,g):
    N=int((y1-y0)*3);P=[]
    for q in range(2):
        for i in range(N+1):
            t=i/N;a=t*math.pi*3.2+q*math.pi;w=amp*(1-.55*t);P.append((math.cos(a),q,x+math.sin(a)*w,y0+(y1-y0)*t,t))
    for av in(0,1):
        if av: baton(s,x,g)
        for q in range(2):
            Q=[p for p in P if p[1]==q and (p[0]>0)==bool(av)]
            m=np.zeros((s.H,s.W),bool);yy,xx=np.mgrid[0:s.H,0:s.W]+.5
            for _,_,a,b,t in Q: m|=((xx-a)**2+(yy-b)**2)<(2.35-.9*t)**2
            t=s.vol(m,2.4,amb=2.6,force=3.6);s.pose(m,'glace',t+(.8 if g else 0)-(1.1 if q else 0),1)
def baton(s,x,g):
    s.forme([(x-2.4,14),(x+2.4,14),(x+2.4,131),(x-2.4,131)],'or',2.5,lisse=False,amb=2.3)
def hermes(b=0,cl=False,g=0,piece=0.,ro=0,bat=0):
    s=Toile(178,137);P=R['chair'];cx=92;M=lambda q:[(2*cx-x,y) for x,y in q][::-1];rg=np.random.default_rng(5)
    H=R['brun'];h=[P[0],*hx('1c0e10 381a14 5c2e1c 86482a b06c3c dca060')]
    # ---- cape, pan arriere
    s.forme([(60,60+b),(124,60+b),(142,92),(147,128),(38,128),(44,92)],'bleu',9,amb=1.0)
    for x0,x1,x2 in((52,46,43),(60,55,52),(126,133,134),(134,140,142)): s.meche((x0,72+b),(x1,98),(x2,130),6,7,'bleu',2.2)
    # ---- bras droit de l'image, paume ouverte
    s.forme(capsule((120,72+b),(133,95),8.6,7),'chair',8,amb=1.8)
    # ---- torse, tunique, cuirasse
    s.forme([(78,50),(106,50),(109,62+b),(75,62+b)],'chair',6,amb=1.6)
    s.forme([(66,60+b),(80,57+b),(104,57+b),(118,60+b),(122,78),(114,100),(116,112),(68,112),(70,100),(62,78)],'bronze',15,amb=1.6,force=4.6)
    BR=R['bronze']
    for q in([(72,80),(78,84),(87,83),(91,79)],[(74,64+b),(82,62+b),(90,66+b)]): s.ligne(q,BR[1]);s.ligne(M(q),BR[1])
    s.ligne([(73,81),(78,85),(87,84)],BR[5]);s.ligne([(92,66+b),(92,104)],BR[1]);s.ligne([(91,68+b),(91,103)],BR[4])
    for y in(89,95,101):
        q=[(79,y),(84,y+1),(90,y-1)];s.ligne(q,BR[2]);s.ligne(M(q),BR[1]);s.ligne([(80,y+1),(84,y+2),(89,y+1)],BR[5])
    for sx in(0,1): 
        x=81 if not sx else 103;s.px([x-1,x,x,x+1],[76,75,77,76],BR[1]);s.px([x],[76],BR[6])
    # encolure doree, lanieres (pteruges)
    q=arc(cx,56+b,17,11,12,168,3);s.forme(q,'or',2,lisse=False,amb=2.5)
    for k in range(9): 
        x=67+k*5.6;s.forme([(x,113),(x+5,113),(x+5.2,129),(x+2.5,131),(x-.2,129)],'cuir',3,lisse=False,amb=2.1);s.px([x+2,x+3],[126,126],R['or'][5])
    s.forme([(65,107),(119,107),(119,114),(65,114)],'cuir',3,lisse=False,amb=2.2)
    s.forme([(85,104),(99,104),(102,110.5),(99,117),(85,117),(82,110.5)],'or',4,lisse=False,amb=2.2);s.texte(87,107,'k..k..k\nkk.k.kk\n.kkkkk.\n..kkk..\n...k...\n..kkk..\n...k...',{'k':R['or'][1]})
    # ---- avant-bras droit + main paume vers le haut
    s.forme(capsule((134,97),(149,91),7.4,5.2),'chair',7,amb=2);s.forme([(134,89),(147,85),(151,97),(139,104)],'bronze',7,lisse=False,amb=1.9)
    s.forme([(145.5,84.5),(149,83.8),(153,97),(149.5,98)],'or',2,lisse=False,amb=2.5);s.forme([(132.5,90),(136,88.6),(141,103.6),(137.5,105)],'or',2,lisse=False,amb=2.3)
    s.texte(140,90,'..k...\n.kkk..\nk.k.k.\n..k..k\n.k.k..\n......',{'k':BR[1]})
    s.forme([(151,88),(161,85),(168,86),(168,91),(161,95),(152,96)],'chair',4,amb=2.2)
    for k,(x,y) in enumerate(((172,79),(169.5,77.5),(166,77))): s.forme(capsule((166.5-k*2,87+.8*k),(x,y),2.3,1.9),'chair',2.4,amb=2.6)
    s.forme(capsule((155,88),(154,79),2.5,2),'chair',2.6,amb=2.8)
    # drachme qui tourne au-dessus de la paume
    yc=70-10*piece;w=float(np.interp(ro%4,range(5),[5.5,4,1.4,4,5.5]));O=R['or'];yy,xx=np.mgrid[0:s.H,0:s.W]+.5;m=((xx-162)/w)**2+((yy-yc)/5.5)**2<1;s.pose(m,'or',s.vol(m,3,amb=3,force=3.4),1)
    if w>3: s.texte(int(162-2),int(yc-2),'.kk.\nk..k\nkkkk\nk...\n.kk.',{'k':O[2]})
    for (x,y) in ((162+int(w)+3,yc-6),(162-int(w)-4,yc+3),(163,yc-10)) if int(ro)%2==0 else ((162+int(w)+2,yc+4),(162-int(w)-3,yc-5)): s.texte(int(x)-1,int(y)-1,'.o.\noho\n.o.',{'o':O[5],'h':O[6]})
    # ---- caducee
    x=21;aile(s,x+1,17,1,25,'or',5,-34,17,bat,4.6);aile(s,x-1,17,-1,20,'or',5,-34,17,bat,4.6)
    serpents(s,x,27,82,10,g)
    m=((xx-x)**2+(yy-14)**2)<20;s.pose(m,'or',s.vol(m,4,amb=2.4),1)
    for sx in(-1,1):
        s.forme(capsule((x+sx*6.5,28),(x+sx*2.5+sx*1.5,24),2.9,2),'glace',3,amb=3+.6*g+(-.6 if sx>0 else 0));s.px([x+sx*6],[27],R['noir'][0]);s.px([x+sx*2,x+sx*1],[23,22],R['rouge'][4])
    s.forme([(x-4,127),(x+4,127),(x+4,133),(x-4,133)],'or',2,lisse=False,amb=2.4)
    if g:
        gl=R['glace']
        for (px,py) in ((9,33),(33,41),(8,52),(34,60),(12,70),(30,75),(35,30),(7,43)): s.px([px],[py+(g>1)*-2],gl[4]);
        for (px,py) in ((6,38),(36,50),(10,62)): s.texte(px-1,py-1-(g>1)*2,'.a.\naba\n.a.',{'a':gl[3],'b':gl[5]})
    # ---- bras gauche de l'image
    s.forme(capsule((65,71+b),(52,95),8.8,7.6),'chair',8,amb=2.3);s.forme(capsule((52,98),(31,93),8,5.8),'chair',7,amb=2.4);s.ligne([(50,88),(55,91),(60,88)],P[2])
    s.forme([(33,85.5),(48,88.5),(47,106),(32,101)],'bronze',7,lisse=False,amb=2.2,force=4.6);s.texte(37,91,'..k...\n.kkk..\nk.k.k.\n..k..k\n.k.k..\n......',{'k':BR[1]})
    for x0,dy in((31,0),(46.5,3.6)): s.forme([(x0,84.6+dy),(x0+3.4,85.2+dy),(x0+3,102.4+dy),(x0-.4,101.5+dy)],'or',2,lisse=False,amb=2.6)
    s.forme(capsule((28.5,87),(28.5,98),4.4,4.4),'chair',5,amb=2.4)
    for k in range(4): s.forme(capsule((17.5+(k==3),85.4+k*4.3),(26.5,86+k*4.3),2.3,2.4),'chair',3,amb=2.6)
    s.forme(capsule((27.5,83),(20,81),2.4,2),'chair',3,amb=2.8)
    # ---- epaules : drape de la cape, fibule
    for k in range(6):
        t=k/5;s.meche((74-3*t,55+b+5*t),(62-4*t,55+b+7*t),(51+2*t,68+b+7*t),6,3.4,'bleu',3.4-.25*k)
        q=((110+3*t,55+b+5*t),(122+4*t,55+b+7*t),(133-2*t,68+b+7*t));s.meche(*q,6,3.4,'bleu',2.7-.25*k)
    for k in range(6):
        t=k/5;s.meche((72+2*t,54+b+4*t),(86,64+b+9*t),(109-2*t,57+b+6*t),4.6,4.2,'bleu',3.5-.3*k)
    m=((xx-111)**2+(yy-(63+b))**2)<30;s.pose(m,'or',s.vol(m,4,amb=2.5),1);s.texte(108,60+b,'..a..\n.aba.\nabca.\n.aba.\n..a..',{'a':R['rouge'][1],'b':R['rouge'][3],'c':R['rouge'][5]})
    # ---- cou, tete
    y=b
    s.forme([(83,46+y),(101,46+y),(102,58+y),(92,62+y),(82,58+y)],'chair',7,amb=1.1,force=3)
    # cheveux arriere
    for sx in(-1,1):
        for k in range(5): s.meche((cx+sx*(10+k),26+y+2*k),(cx+sx*(19-.4*k),34+y+3*k),(cx+sx*(15-1.2*k+rg.random()),47+y+2.2*k-6*(k>3)),6,2.2,h,2.6 if sx<0 else 2.1)
    s.forme([(79.5,26+y),(104.5,26+y),(105,38+y),(102,47+y),(96,54+y),(92,55+y),(88,54+y),(82,47+y),(79,38+y)],'chair',9,amb=2.5,force=3.6)
    a,q,c,d,e,f=P[1:];W=R['lin'][5];I=R['glace'][2];hh=h
    s.texte(81,29+y,'''
..............c.......
.hhhhhh......hhhhhhc..
hHHHHhhh....hhhHHhhhc.
.....chhbeebhhc....hb.
.akkkkk.bffb.kkkkkabc.
.kwIKwwkbffbkwIKwwkbc.
..cwKwc.cffb.cwKwcbcb.
...ccc..dffcb.cccc.cb.
f......ddffcb.....ccb.
ff.....dfffcbb...cccb.
.f.....dfffdcb..cccbb.
.......cbffbbb..ccbb..
..e....aabdbaa.ccccb..
.c.......bbbb..cccbb..
..c...e........cccb...
...c..bccddcbbccbb....
...caaaaaaaaaaaab.....
....c.rrRRrrbb.cb.....
.....c.eRRrc..cb......
......c.bbbb.ccb......
.......dfeedccb.......
........eedccb........'''.replace("'","'"),{'h':hh[1],'H':hh[3],'k':P[0],'a':a,'b':q,'c':c,'d':d,'e':e,'f':f,'w':W if not cl else c,'I':I if not cl else c,'K':P[0] if not cl else q,'r':(150,70,58),'R':(192,104,82)})
    # boucles du front
    for k,(x0,x1,x2,w) in enumerate(((104,107,103,5),(80,77,80,5.4),(100,104,101,5),(84,80,83,5),(96,100,98,4.6),(88,85,86,5),(92,94,93,4.6))):
        s.meche((x0,22+y),(x1,28+y),(x2,33+y-(3 if 82<x2<102 else -3)),w,1.4,h,3.2 if x0<92 else 2.6)
    # ---- petase aile
    for sx in(1,-1): aile(s,cx+sx*14,20+y,sx,23,'plume',6,-50,13.5,bat,4.8)
    s.forme([(64,27+y),(69,22.5+y),(80,20+y),(104,20+y),(115,22.5+y),(120,27+y),(113,29+y),(92,25.5+y),(71,29+y)],'bronze',5,amb=1.7,force=4.4)
    s.ligne([(66,27+y),(72,23.5+y),(82,21.4+y),(92,21+y)],BR[6])
    s.forme(arc(cx,21+y,14,13,180,360,13),'bronze',8,amb=1.6,force=4.8)
    s.forme([(78,19+y),(92,17.6+y),(106,19+y),(106,22.4+y),(92,21+y),(78,22.4+y)],'or',2,lisse=False,amb=2.6)
    s.px([83,84,85],[14+y,13+y,12+y],BR[6]);s.ligne([(92,9+y),(92,16+y)],BR[2]);s.ligne([(91,9+y),(91,16+y)],BR[5])
    for sx in(-1,1): m=((xx-(cx+sx*13.5))**2+(yy-(19.5+y))**2)<8;s.pose(m,'or',s.vol(m,3,amb=2.6),1)
    return s
if __name__=='__main__': hermes(g=1).vue(7).save('h.png')
