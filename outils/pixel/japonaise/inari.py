"""Inari, marchande du Japon : jeune femme, renards blancs, gerbe de riz et joyau. python3 inari.py [dossier] -> planches"""
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from px import *
R.update({
'porc':hx('1a0c12 6a3840 a06a68 d09c90 ecc6b2 fae4d2 fffaf0'),
'jais':hx('04040a 0a0b16 12152a 1e2440 32406a 5a70a0 a0b4d8'),
'laque':hx('140408 420a14 741422 a42630 cc423c ec6e54 ffb08c'),
'soie':hx('1a1420 685c78 9a8ea6 c8bec8 e8e0da faf6ec ffffff'),
'renard':hx('16121e 6c6480 a098b0 ccc8d4 e8e6e8 faf8f4 ffffff'),
'prune':hx('0c0614 2a1440 44225e 623480 8650a2 ae7cc4 dcb4e8'),
'jade':hx('04140e 0c3c2c 166248 249070 50c09a 9ce8c8 ecfff4'),
'riz':hx('140c04 5a3a10 8e6218 c49030 e8bc50 fce088 fffad0'),
'bleute':hx('0a0e1c 1a2a50 28427a 3c62a4 6490cc 9cc0ec d8ecff'),
})
def mir(q,cx): return [(2*cx-x,y) for x,y in q][::-1]
def disque(s,x,y,r,ra,amb=2.4,cont=1,ry=None):
    yy,xx=np.mgrid[0:s.H,0:s.W]+.5;m=((xx-x)/r)**2+((yy-y)/(ry or r))**2<1;s.pose(m,ra,s.vol(m,r,amb=amb),cont);return m
def motif(s,m,art,pal,px=9,py=9,dx=0,dy=0):
    """petit motif brode repete, seulement dans le masque m et sur les tons clairs"""
    L=art.strip().split('\n')
    for y,x in zip(*np.nonzero(m)):
        j,i=(y+dy)%py,(x+dx+((y+dy)//py%2)*(px//2))%px
        if j<len(L) and i<len(L[0]) and L[j][i]!='.' and tuple(s.c[y,x])!=(0,0,0): s.c[y,x]=pal[L[j][i]]
def magatama(s,x,y,sx=1,r='jade',k=1):
    disque(s,x,y,2.9*k,r,3);s.meche((x+1.2*sx*k,y),(x+2.6*sx*k,y+3*k),(x-.6*sx*k,y+6*k),3.6*k,1.2,r,2.9);s.px([x],[y],R[r][0]);s.px([x-1],[y-1],R[r][6])
def gerbe(s,x,g=0):
    """gerbe de riz mur tenue comme un baton"""
    rg=np.random.default_rng(3)
    s.forme([(x-7,134),(x-5.6,100),(x-6,66),(x-8,54),(x+8,54),(x+6,66),(x+5.6,100),(x+7,134)],'riz',6,lisse=False,amb=2.0,force=3.8)
    for k in range(6): s.ligne([(x-5+k*2+(k>2),133),(x-4+k*1.6,98),(x-5+k*2,56)],R['riz'][2 if k%2 else 5-(k>2)*2])
    E=[(-1,30,20),(1,30,20),(-1,24,9),(1,24,10),(-1,17,2),(1,17,3),(-1,9,-3),(1,9,-2)]
    for sx,dx,h in E:
        a=(x+sx*2,56);b=(x+sx*dx*.5,20+h*.2);c=(x+sx*dx*.86,30+h*1.5)
        s.meche(a,b,c,2,1.2,'riz',2.6)
        for i in range(8):
            t=.42+.58*i/7;px=(1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0];py=(1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]
            for q in(-1,1): disque(s,px+q*1.6,py+1+.5*q,1.8,'riz',3.3-.5*(sx>0)+(.7 if g and (i+int(g))%3==0 else 0),1,2.5)
    for y0 in(62,66): s.forme([(x-8,y0-1),(x+8,y0-1),(x+7,y0+2.4),(x-7,y0+2.4)],'laque',2,lisse=False,amb=2.6)
    s.meche((x+5,67),(x+11,72),(x+8,80),2.6,1.6,'laque',3);s.meche((x+4,67),(x+5,74),(x+3,82),2.6,1.6,'laque',2.6)
def joyau(s,x,y,g=0):
    """joyau qui exauce les voeux (hoju), entoure de flammes"""
    for sx in(-1,1):
        for (dx,h,w) in((5,-15,4.6),(8,-8,4),(8,0,3.4)): s.meche((x+sx*3,y+5),(x+sx*(dx+4),y+2+h*.3),(x+sx*(dx-2),y+h-(g%2)*sx),w,1,'braise',3.3-.5*(sx>0),2)
    s.meche((x,y),(x+2,y-10),(x-1+(g%2)*2,y-19),6,1,'braise',3.4,2)
    m=s.masque([(x,y-9),(x+3,y-4.5),(x+6,y),(x+5,y+5),(x,y+7),(x-5,y+5),(x-6,y),(x-3,y-4.5)]);s.pose(m,'glace',s.vol(m,5,amb=3,force=3.4),1)
    s.px([x-3,x-3,x-2],[y-1,y,y-2],(255,255,255))
def fleur(s,x,y,r='or',c='laque',k=1):
    for i in range(5):
        u=-math.pi/2+i*2*math.pi/5;disque(s,x+2.6*k*math.cos(u),y+2.6*k*math.sin(u),1.9*k,r,2.8)
    disque(s,x,y,1.5*k,c,3.4,0)
def main_paume(s):
    s.forme([(150,88),(160,85.4),(167,86),(167,90),(160,94),(151,95)],'porc',4,amb=2.4)
    for k,(x,y) in enumerate(((171.5,79),(169,76.6),(165.5,76))): s.forme(capsule((165.5-k*2,87+.8*k),(x,y),1.9,1.3),'porc',2.2,amb=2.9)
    s.forme(capsule((154,88),(153,79.5),2.1,1.4),'porc',2.2,amb=3)
def visage(s,cx,y,cl=0):
    P=R['porc'];J=R['jais'];L=R['laque'];yy,xx=np.mgrid[0:s.H,0:s.W]+.5
    m=s.masque([(cx-12.4,27+y),(cx,22+y),(cx+12.4,27+y),(cx+12.6,36+y),(cx+11.8,42+y),(cx+9.6,47.6+y),(cx+6,51.8+y),(cx+2.2,53.8+y),(cx-2.2,53.8+y),(cx-6,51.8+y),(cx-9.6,47.6+y),(cx-11.8,42+y),(cx-12.6,36+y)])
    # teint uni comme sur une estampe : trois tons, ombre du cote droit et sous les cheveux
    u=(xx-cx)/12.5;v=(yy-(38+y))/15;di=nd.distance_transform_edt(m);bas=(yy>43+y);ton=np.where((u>.55)&(di<4)|bas&(di<2.6)&(u>-.35),4,5);ton=np.where((np.hypot((u+.12)/.5,(v+.62)/.22)<1)|(np.hypot((u+.5)/.24,(v-.28)/.13)<1),6,ton);ton=np.where(v<-.72,4,ton);ton=np.where(bas&(di<1.5)&(u>.1),3,ton)
    s.pose(m,'porc',ton,1)
    w=(255,253,248);pal={'k':P[0],'q':(110,52,58),'b':J[3],'B':J[2],'r':L[4],'R':L[5],'l':L[2],'m':L[4],'M':L[6],'w':w,'I':(150,78,20),'i':(255,190,64),'n':P[3],'d':P[4],'D':P[3],'h':P[6],'g':(246,194,176)}
    s.texte(int(cx-11),int(30+y),"""
......................
...BBBB........BBBB...
..bBBBBb......bBBBBb..
......................
......................
......................
.......................
r....................r
rRk................kRr
.rkkkkk........kkkkkr.
..kwIikq......qkiIwk..
...wqIIw......wIIqw...
......................
......................
.gg.........d.......gg
gggg........d......ggg
.gg.......nddn.....gg.
......................
........D....D........
.........llll.........
..........mm..........
......................
......................""" if not cl else """
......................
...BBBB........BBBB...
..bBBBBb......bBBBBb..
......................
......................
......................
......................
......................
r....................r
rR..................Rr
.rk......k..k......kr.
..kkkkkkkk..kkkkkkkk..
...q.q.q......q.q.q...
......................
.gg.........d.......gg
gggg........d......ggg
.gg.......nddn.....gg.
......................
........D....D........
.........llll.........
..........mm..........
......................
......................""",pal)
def cheveux_dos(s,cx,b,style):
    if style=='haniwa':
        for sx in(-1,1):
            for k in range(3): s.meche((cx+sx*(9+k),28+b),(cx+sx*(16-k),40+b),(cx+sx*(11+k),56+b),6,3,'jais',2.6-.4*(sx>0))
        return
    # longue chevelure droite, jusqu'au comptoir
    s.forme([(cx-14,24+b),(cx+14,24+b),(cx+20,50+b),(cx+25,84),(cx+27,128),(cx-27,128),(cx-25,84),(cx-20,50+b)],'jais',12,amb=1.3,force=3)
    for sx in(-1,1):
        for k in range(5): s.meche((cx+sx*(12+k*.6),30+b),(cx+sx*(18+k*1.2),62+b),(cx+sx*(14+k*3),128),5.4,5,'jais',2.7-.25*k-.5*(sx>0))
def cheveux_front(s,cx,b,style):
    J=R['jais']
    # calotte, raie au milieu, bandeaux qui encadrent le visage
    s.forme([(cx-14,37+b),(cx-15.5,26+b),(cx-10.5,16.5+b),(cx,13+b),(cx+10.5,16.5+b),(cx+15.5,26+b),(cx+14,37+b),(cx+11.4,30+b),(cx+6,26+b),(cx,23.4+b),(cx-6,26+b),(cx-11.4,30+b)],'jais',9,amb=1.8,force=3.8)
    for sx in(-1,1):
        for k in range(4): s.meche((cx+sx*.6,14.5+b+k*2.4),(cx+sx*(12.5-k*1.4),16.5+b+k*1.8),(cx+sx*(14-k*1.4),31+b-k*2),3.4,2,'jais',3.0-.25*k-.5*(sx>0),0)
        long=62 if style!='haniwa' else 50
        for k in range(3): s.meche((cx+sx*(14+k*1.3),26+b+k),(cx+sx*(16.4+k*1.5),42+b),(cx+sx*(13.4+k*2.2),long+b+k*3),4,3,'jais',3.1-.3*k-.5*(sx>0))
    s.ligne([(cx,14+b),(cx,24+b)],J[0])
    for x in range(int(cx-10),int(cx-3)): s.px([x],[int(20+b+abs(x-(cx-6))*.35)],J[5])
    for x in range(int(cx+5),int(cx+10)): s.px([x],[int(20.5+b+abs(x-(cx+7))*.35)],J[4])
def coiffe(s,cx,b,style):
    O=R['or'];L=R['laque']
    if style=='haniwa': # chignon plat des statuettes haniwa, peigne
        s.forme([(cx-17,10+b),(cx-15,5+b),(cx,3+b),(cx+15,5+b),(cx+17,10+b),(cx+14,15+b),(cx,17+b),(cx-14,15+b)],'jais',7,amb=2,force=4)
        for k in range(7): s.meche((cx-1+k*.3,10+b),(cx-10+k*3,6+b),(cx-15+k*5,12+b),2.6,1.4,'jais',3-.15*k,0)
        s.forme([(cx-4,2.6+b),(cx+4,2.6+b),(cx+3.4,18+b),(cx-3.4,18+b)],'laque',3,lisse=False,amb=2.6)
        s.forme([(cx-9,18+b),(cx+9,18+b),(cx+8,22+b),(cx-8,22+b)],'or',3,lisse=False,amb=2.6)
        for k in range(6): s.px([cx-7+k*3]*2,[20+b,21+b],O[1])
        fleur(s,cx+13,15+b,'laque','or',.9)
        return
    # couronne doree des danseuses de sanctuaire : bandeau, plaque au soleil, epis de riz
    s.forme([(cx-14,22+b),(cx-8,19.2+b),(cx,18.4+b),(cx+8,19.2+b),(cx+14,22+b),(cx+14,25.4+b),(cx+8,22.6+b),(cx,21.8+b),(cx-8,22.6+b),(cx-14,25.4+b)],'or',2.4,lisse=False,amb=2.7)
    H=.95 if style=='cour' else .72
    for sx in(-1,1):
        for (dx,h) in((4,15),(8,12),(11.5,8)):
            s.meche((cx+sx*dx,20+b),(cx+sx*(dx+2),20+b-h*H*.6),(cx+sx*(dx+4),20+b-h*H),2.6,1.4,'or',3.1-.5*(sx>0))
            for i in range(3): disque(s,cx+sx*(dx+2+i*.9),20+b-h*H*(.45+.24*i),1.5,'riz',3.5-.5*(sx>0),1,2)
    disque(s,cx,14+b,6,'or',2.5);disque(s,cx,14+b,3.4,'laque',3)
    s.px([cx-2,cx-1],[12+b,11+b],R['laque'][6])
    s.forme([(cx-2.4,5+b),(cx,1.6+b),(cx+2.4,5+b),(cx,8.6+b)],'glace',2.4,lisse=False,amb=3)
    if style=='cour': # pendeloques
        for sx in(-1,1):
            for d,n in((14,6),(17,4)):
                for i in range(n): s.px([cx+sx*d],[25+b+i*3],O[5]);s.px([cx+sx*d],[26+b+i*3],O[3])
                disque(s,cx+sx*d,26+b+n*3,1.6,'laque',3.4)
    for sx in(-1,1): fleur(s,cx+sx*14,24.5+b,'laque','or',.95)
T={ # tenues : robe, dessous, ceinture, coiffure, motif
'A':dict(robe='soie',plis=['laque','or','laque'],cein='laque',st='mix',mot='or'),
'B':dict(robe='soie',plis=['jade','soie'],cein='laque',st='haniwa',mot='laque'),
'C':dict(robe='laque',plis=['soie','riz','jade','prune','soie'],cein='or',st='cour',mot='or')}
def manche(s,bras,ouv,r,plis,cote):
    """manche large : bras (polygone), puis bords superposes a l'ouverture"""
    m=s.forme(bras,r,11,amb=2.0 if cote>0 else 2.4,force=4.4)
    return m
def inari(v='A',b=0,cl=0,g=0):
    s=Toile(178,137);K=T[v];cx=92;r=K['robe'];st=K['st'];O=R['or'];L=R['laque']
    cheveux_dos(s,cx,b,st)
    # ---- corps : robe et jupe
    m=s.forme([(76,58+b),(108,58+b),(120,66+b),(121,90),(118,108),(128,136),(56,136),(66,108),(63,90),(64,66+b)],r,14,amb=2.0,force=4.2)
    if v!='C':
        s.forme([(66,108),(118,108),(127,137),(57,137)],'laque' if v=='A' else 'soie',9,lisse=False,amb=2.1)
        for k in range(7): x=70+k*7.4;s.ligne([(x,110),(x+(x-cx)*.22,136)],R['laque' if v=='A' else 'soie'][1 if v=='A' else 2]);s.ligne([(x+1,110),(x+1+(x-cx)*.22,136)],R['laque' if v=='A' else 'soie'][5])
        if v=='B':
            for k in range(8): x=62+k*8;s.forme([(x,134),(x+4,127),(x+8,134)],'laque',2,lisse=False,cont=0,amb=2.6)
    # ---- cou
    s.forme([(86,46+b),(98,46+b),(99,58+b),(103,62+b),(92,74+b),(81,62+b),(85,58+b)],'porc',6,amb=1.7,force=3)
    yk,xk=np.mgrid[0:s.H,0:s.W]+.5;co=(np.abs(xk-cx)<6.2)&(yk>50+b)&(yk<70+b);fb=57.4+b-((xk-cx)/6)**2*2.4
    s.pose(co,'porc',np.where(yk<fb,2,np.where(xk-cx>2.6,3,4)),0)
    # ---- cols croises, du dessous vers le dessus (pan gauche de l'image par-dessus : on ferme a droite du porteur)
    N=K['plis'];n=len(N)
    ep=2.6 if n>3 else 3.2
    for i,c in enumerate(N+[r]):
        o=5.6+i*ep;w=ep+1.2 if i<n else 7
        # pan droit de l'image dessous, pan gauche dessus
        s.forme([(cx+o,55+b),(cx+o+w,57+b),(cx-3+(o+w)*.18,79+b+o*1.05+w*.9),(cx-5+o*.1,77+b+o*1.05)],c,3,lisse=False,amb=2.0,cont=2 if i==n else 1)
        s.forme([(cx-o,55+b),(cx-o-w,57+b),(cx+2-(o+w)*.1,80+b+o*1.05+w*.9),(cx+4,76+b+o*1.05)],c,3,lisse=False,amb=2.7,cont=1)
    # ---- ceinture
    s.forme([(66,96),(118,96),(119,109),(65,109)],K['cein'],6,lisse=False,amb=2.1,force=4)
    if v=='A':
        s.ligne([(66,98),(118,98)],O[5]);s.ligne([(66,107),(118,107)],O[4])
        for x in range(70,118,8): s.texte(x,101,'.o.\no.o\n.o.',{'o':O[5]})
    if v=='B':
        for x in range(67,117,6): s.texte(x,99,'..w..\n.www.\nwwwww',{'w':R['soie'][4]})
        s.meche((93,109),(90,118),(84,130),6,4.4,'laque',3);s.meche((95,109),(98,118),(101,132),6,4.4,'laque',2.6)
        s.forme([(87,97),(98,97),(100,103),(98,109),(87,109),(85,103)],'laque',4,lisse=False,amb=2.6)
    if v=='C':
        for x in range(68,117,7): s.texte(x,100,'..r..\n.rrr.\nrr.rr\n.rrr.\n..r..',{'r':L[3]})
        s.forme([(64,101),(120,101),(120,104),(64,104)],'jade',2,lisse=False,amb=2.8)
    # ---- bras droit de l'image : manche large qui tombe, paume ouverte
    P2=[(110,60+b),(121,64+b),(133,78),(151,85),(154,97),(151,122),(143,130),(129,126),(123,108),(114,94)]
    for i,c in enumerate(N[::-1][:3]):
        d=(3-i)*2.2;s.forme([(148,84),(153+d,86),(156+d,98),(153+d,124+d*.4),(145,131+d*.5),(140,118)],c,3,amb=2.0)
    mr=s.forme(P2,r,11,amb=1.8,force=4.4)
    s.meche((124,72+b),(131,92),(130,120),2.4,1.2,r,1.4,0);s.meche((136,84),(143,98),(141,122),2.2,1.2,r,1.6,0);s.meche((117,70+b),(121,84),(122,100),2,1,r,1.5,0)
    main_paume(s)
    # ---- bras gauche de l'image : manche, main qui tient la gerbe
    gerbe(s,24,g)
    P1=[(74,60+b),(63,64+b),(52,78),(36,88),(34,99),(37,122),(45,131),(59,127),(64,110),(72,94)]
    for i,c in enumerate(N[::-1][:3]):
        d=(3-i)*2.2;s.forme([(40,86),(35-d,88),(32-d,99),(35-d,123+d*.4),(43,131+d*.5),(48,118)],c,3,amb=2.6)
    ml=s.forme(P1,r,11,amb=2.4,force=4.4)
    s.meche((60,72+b),(53,92),(56,120),2.4,1.2,r,2.0,0);s.meche((48,86),(42,100),(46,122),2.2,1.2,r,2.1,0);s.meche((67,70+b),(63,84),(63,100),2,1,r,1.9,0)
    # broderies
    if v=='A': 
        for q,x,y in((ml,45,108),(mr,136,106),(ml,54,86),(mr,124,82)): fleur(s,x,y,'or','laque',1.05)
        for q in(ml,mr):
            e=q&~nd.binary_erosion(q,iterations=3)&(np.mgrid[0:s.H,0:s.W][0]>112)
            s.c[e]=np.where(np.any(s.c[e]<120,1)[:,None],L[2],L[4])
    if v=='B':
        yy=np.mgrid[0:s.H,0:s.W][0]
        for q in(ml,mr):
            e=q&(yy>112)&(yy<117);s.c[e]=L[4];e=q&(yy>118)&(yy<120);s.c[e]=L[3]
    if v=='C':
        for x,y in((45,108),(54,88),(47,121),(136,104),(125,84),(140,118)): fleur(s,x,y,'or','soie',1.15)
    # main gauche de l'image sur la gerbe
    s.forme(capsule((36,93),(29,92.5),4.6,4.4),'porc',5,amb=2.5)
    for k in range(4): s.forme(capsule((18.4+(k==3)*1.2,87+k*3.6),(28,87.4+k*3.6),1.8,2.),'porc',2.6,amb=2.9)
    s.forme(capsule((29.5,85.5),(22,82.6),2.,1.5),'porc',2.4,amb=3)
    joyau(s,162,66,g)
    # ---- collier
    if v!='C':
        for sx in(-1,1):
            for i,(x,y) in enumerate(((11,61),(9.4,65),(7.4,68.6),(4.6,71.6))): disque(s,cx+sx*x,y+b,1.7,'jade' if i%2 else 'laque',3.2-.4*(sx>0))
        magatama(s,cx-1,73+b,1,'jade',1.15)
        if v=='B':
            for sx in(-1,1):
                for i,(x,y) in enumerate(((14.5,64),(13,70),(10.6,75.6),(7,80.4),(3.4,83.4))):
                    magatama(s,cx+sx*x,y+b,sx,'jade' if i%2==0 else 'glace',.8)
            magatama(s,cx,85+b,1,'laque',1.1)
    # ---- tete
    visage(s,cx,b,cl);cheveux_front(s,cx,b,st);coiffe(s,cx,b,st)
    return s
def renard(s,X,Y,k=1,sx=1,objet='cle',cl=0):
    """renard blanc assis, tourne vers la gauche ; (X,Y) = sol"""
    q=lambda L:[(X+sx*x*k,Y+y*k) for x,y in L];p=lambda x,y:(X+sx*x*k,Y+y*k);F='renard';L=R['laque'];C=R[F]
    M=lambda a,b,c,w0,w1,r=F,t=2.6,cont=1: s.meche(p(*a),p(*b),p(*c),w0*k,max(1,w1*k),r,t,cont)
    # queue en panache
    s.forme(q([(10,-1),(22,-1),(34,-4),(43,-13),(46,-26),(43,-40),(36,-52),(26,-62),(27,-50),(24,-40),(20,-28),(19,-16),(12,-9)]),F,10*k,amb=2.3,force=4)
    for a,b,c,w in(((22,-6),(38,-14),(36,-36),5),((24,-14),(33,-22),(30,-42),4.6),((32,-6),(45,-18),(41,-38),4.6)): M(a,b,c,w,1,F,2.7,0)
    # corps
    s.forme(q([(-5,-46),(6,-47),(14,-34),(20,-16),(20,-1),(-6,0),(-9,-16),(-10,-34)]),F,11*k,amb=2.1,force=4)
    s.forme(q([(4,-16),(12,-20),(20,-14),(22,-4),(18,0),(4,0),(1,-7)]),F,8*k,amb=2.4,force=3.8)
    s.forme(capsule(p(0,-26),p(1,-4),4.4*k,2.9*k),F,4*k,amb=2);s.forme(capsule(p(-1,-2),p(3,-2),2.4*k,2.6*k),F,3*k,amb=2.4)
    s.forme(capsule(p(-6,-28),p(-8,-4),4.6*k,3*k),F,4*k,amb=2.7);s.forme(capsule(p(-11,-2),p(-7,-2),2.4*k,2.6*k),F,3*k,amb=2.9)
    s.forme(capsule(p(6,-2),p(14,-2),2.2*k,2.8*k),F,3*k,amb=2.8)
    for i in range(6): M((-8+i*2.6,-42),(-10+i*2.8,-34),(-9+i*2.2,-24+abs(i-2.5)*2),4.4,1,F,3.2-.2*i)
    # bavoir rouge des renards de sanctuaire, grelot
    s.forme(q([(-12,-45),(-3,-41),(8,-45),(9,-40),(3,-31),(-4,-28),(-11,-33),(-13,-40)]),'laque',5*k,amb=2.5);s.ligne(q([(-11,-34),(-4,-30),(3,-32.5)]),R['or'][4])
    disque(s,*p(-3,-39),2.5*k,'or',2.8);s.px([int(p(-3,-38)[0])],[int(p(-3,-38)[1])],R['or'][0])
    # oreilles, tete, museau
    for a in([(-1,-60),(5,-80),(10,-58)],):
        s.forme(q(a),F,4*k,lisse=False,amb=2.1);s.forme(q([(2.4,-62),(5.2,-74),(7.4,-60)]),'laque',2*k,lisse=False,cont=0,amb=2)
    for a,b,c in(((6,-56),(14,-52),(13,-44)),((5,-52),(11,-46),(9,-39))): M(a,b,c,6,1,F,2.4)
    s.forme(q([(-14,-61),(-5,-65),(5,-62),(9,-54),(5,-46),(-3,-43),(-12,-45),(-22,-46.5),(-25,-50),(-23,-52.5),(-17,-55)]),F,8*k,amb=2.7,force=3.6)
    s.forme(q([(-14,-59),(-13,-79),(-4,-62)]),F,4*k,lisse=False,amb=2.8);s.forme(q([(-11.8,-62),(-11.8,-73),(-7,-63)]),'laque',2*k,lisse=False,cont=0,amb=2.4)
    s.ligne(q([(-23,-48),(-16,-47),(-12,-48.6)]),C[1])
    disque(s,*p(-24.4,-51),1.7*k,'noir',2.4,0)
    # oeil fendu, traits rouges
    if cl: s.ligne(q([(-15,-54.6),(-12,-53.6),(-8,-55.6)]),C[0])
    else:
        s.ligne(q([(-15.4,-54),(-12,-56.4),(-6,-58.4)]),C[0]);s.ligne(q([(-14,-54),(-9,-55.4)]),(255,196,60));s.ligne(q([(-11.4,-55.6),(-11.4,-53.8)]),C[0]);s.ligne(q([(-13.4,-52.8),(-8,-54)]),C[0])
    s.ligne(q([(-6,-57.2),(-2,-60)]),L[4]);s.ligne(q([(-7,-54.6),(-2,-56)]),L[4])
    s.ligne(q([(-8,-49.6),(-2,-50.6)]),L[4]);s.ligne(q([(-8,-47.6),(-3,-47)]),L[4])
    s.texte(int(p(-9,-62)[0])-1,int(p(-9,-62)[1])-1,'.r.\nrrr\n.r.',{'r':L[4]})
    x,y=p(-19,-45)
    if objet=='cle':
        s.forme([(x-14*k,y-1.4),(x+5*k,y-1.4),(x+5*k,y+1.4),(x-14*k,y+1.4)],'or',2,lisse=False,amb=2.8)
        s.forme([(x-14*k,y),(x-14*k,y+7*k),(x-11*k,y+7*k),(x-11*k,y)],'or',2,lisse=False,amb=2.8);s.forme([(x-9*k,y),(x-9*k,y+5*k),(x-7*k,y+5*k),(x-7*k,y)],'or',2,lisse=False,amb=2.6)
        s.meche((x+5*k,y),(x+8*k,y+4*k),(x+6*k,y+12*k),2.4,1.4,'laque',3)
    elif objet=='rouleau':
        s.forme([(x-9*k,y-2.6*k),(x+7*k,y-2.6*k),(x+7*k,y+2.8*k),(x-9*k,y+2.8*k)],'soie',3,lisse=False,amb=2.6);s.forme([(x-2.4*k,y-2.6*k),(x+.8*k,y-2.6*k),(x+.8*k,y+2.8*k),(x-2.4*k,y+2.8*k)],'laque',2,lisse=False,amb=2.8)
if __name__=='__main__':
    D=sys.argv[1] if len(sys.argv)>1 else '.'
    im=Image.new('RGB',(178*4*3,137*4),(40,34,52))
    for i,v in enumerate('ABC'): im.paste(inari(v,g=1).vue(4,(40,34,52)),(178*4*i,0))
    im.save(D+'/inari.png')
    t=Toile(110,95);renard(t,48,92);t.vue(6,(40,34,52)).save(D+'/renard.png')
