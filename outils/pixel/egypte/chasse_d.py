"""Apchait, le devoreur au visage de chien, les demons aux couteaux, Visage-de-flamme"""
from chasse_base import *
# ---- APCHAIT : dans le tombeau, sur les bandelettes
def aps_f(f):
    s=ciel('brun',2.6,1.4,100,(40,44),110,2.);g=rr(3)
    for j in range(7): # blocs de pierre
        y=14*j-4;s.ligne([(0,y),(W,y)],R['brun'][1]);s.ligne([(0,y+1),(W,y+1)],R['brun'][4]);[s.ligne([(x,y),(x,y+14)],R['brun'][1]) for x in range(int(12+(j%2)*16),W,32)]
    # le mort qui leve sa lance, peint sur le mur
    x,y=164,52;s.pose((xx>140)&(xx<190)&(yy>16)&(yy<82),'pap',3.6+BB*.8,1);s.pose((xx>142)&(xx<188)&(yy>18)&(yy<80)&~((xx>143)&(xx<187)&(yy>19)&(yy<79)),'carn',3,0)
    s.forme([(x+2,77),(x+1,60),(x+12,60),(x+16,77)],'lin',5,amb=2.4);s.forme([(x-1,42),(x+14,42),(x+11,60),(x+2,60)],'cuivre',4,amb=2.4);rond(s,x+6,34,5,5.4,'cuivre',amb=2.5);s.forme([(x+4,27),(x+12,29),(x+14,42),(x+8,43),(x+6,34),(x+2,31)],'noir',4,amb=2.2);s.px([x+3],[34],R['noir'][0]);s.px([x+3.6],[34],R['noir'][0]);s.ligne([(x-20,62),(x+20,30)],R['bois'][6]);s.ligne([(x-20,63),(x+20,31)],R['bois'][2]);s.forme([(x-20,60),(x-25,68),(x-17,65)],'bronze',2,amb=3);s.meche((x+1,44),(x-6,48),(x-6,53),3.6,2.4,'cuivre',3);s.meche((x+13,44),(x+19,42),(x+14,36),3.6,2.4,'cuivre',3)
    x=18;s.forme([(x-2,58),(x+2,58),(x+3.6,96),(x-3.6,96)],'terre',3,lisse=False,amb=2);s.forme([(x-8,52),(x+8,52),(x+4,60),(x-4,60)],'terre',3,amb=2.4);flammes(s,x-5,x+5,52,18,f,4,2);halo(s,x,44,60,52,(255,170,70),.8)
    sol(s,86,'sable',2.);return s
def aps(f,h=0):
    s=Toile(W,H);b=1.1*S(f);cx=90;r='scara';e=fermes(h);g=0 if h else .8+.2*S(f,1)
    # pattes articulees, dentelees
    for q in(-1,1):
        for i,(P,w) in enumerate((([(26,46),(46,28),(58,38)],7),([(30,62),(54,54),(62,78)],7.4),([(24,76),(46,76),(50,97)],7.6))):
            A_=[(cx+q*x,y+b*(.6 if i else 1)) for x,y in P];s.forme(capsule(A_[0],A_[1],w*.62,w*.44),'olive',4,amb=1.9+(q<0)*.4);s.forme(capsule(A_[1],A_[2],w*.46,w*.24),'olive',3.4,amb=2.3+(q<0)*.4)
            for u in(.25,.5,.75): X=A_[1][0]+(A_[2][0]-A_[1][0])*u;Y=A_[1][1]+(A_[2][1]-A_[1][1])*u;s.meche((X,Y),(X+q*3,Y-1),(X+q*5.4,Y+2),2.4,.7,'olive',3)
            s.meche(A_[2],(A_[2][0]+q*1,A_[2][1]+4),(A_[2][0]-q*3,A_[2][1]+6),2.4,.8,'olive',2.6);s.meche(A_[2],(A_[2][0]+q*3,A_[2][1]+3),(A_[2][0]+q*4,A_[2][1]+6),2.4,.8,'olive',2.6)
    # elytres bombes
    m=s.forme([(cx-14,28+b),(cx-32,34+b),(cx-41,52+b),(cx-38,72+b),(cx-24,86+b),(cx,90+b),(cx+24,86+b),(cx+38,72+b),(cx+41,52+b),(cx+32,34+b),(cx+14,28+b),(cx,20+b)],r,24,amb=1.9,force=4.7)
    # corselet et tete large, vus de face
    m=s.forme([(cx-30,46+b),(cx-26,32+b),(cx-12,24+b),(cx,22+b),(cx+12,24+b),(cx+26,32+b),(cx+30,46+b),(cx+22,58+b),(cx,62+b),(cx-22,58+b)],r,14,amb=2.3,force=4.6)
    G=rr(9);[s.px([cx+(a-.5)*50],[28+26*c+b],R[r][1 if d>.4 else 6]) for a,c,d in G.random((60,3)) if ((a-.5)*50/26)**2+((26*c-13)/14)**2<.8]
    for q in(-1,1):
        s.ligne([(cx+q*3,16+b+8),(cx+q*2,40+b)],R[r][1]);[s.ligne([(cx+q*(33+1.4*i),56+7*i+b-i*i),(cx+q*(24+i),68+6*i+b-i*i)],R[r][1 if i%2 else 5]) for i in range(3)]
        s.meche((cx+q*24,34+b),(cx+q*30,42+b),(cx+q*24,54+b),3,1.6,'jaune',3,0)
        # antennes en eventail
        X,Y=cx+q*30,16+b+S(f,q);s.meche((cx+q*13,38+b),(cx+q*20,22+b),(X,Y),2.4,1.6,'olive',3.2,1,False)
        for i in range(4): u=math.radians(-100+34*i);s.meche((X,Y),(X+q*5*math.cos(u),Y+5*math.sin(u)),(X+q*11*math.cos(u),Y+11*math.sin(u)),3,2,'jaune',2.8-.15*i)
    # tete
    s.forme([(cx-19,54+b),(cx-17,43+b),(cx-8,37+b),(cx+8,37+b),(cx+17,43+b),(cx+19,54+b),(cx+12,65+b),(cx-12,65+b)],'noir2',9,amb=2.3,force=4.4);s.meche((cx-9,41+b),(cx,38.4+b),(cx+9,41+b),2.4,2.4,r,4,0,False)
    for q in(-1,1):
        x,y=cx+q*13.4,50+b;rond(s,x,y,7.6,7,'noir',6,amb=1.4)
        if e: s.ligne([(x-5,y),(x,y+2),(x+5,y)],R['jaune'][4])
        else:
            mm=((xx-x)/6.6)**2+((yy-y)/6)**2<1;fx=((xx+(np.floor(yy/1.5)%2)*.75)%1.5<.55)|(yy%1.5<.5);s.pose(mm,'braise',3.6-.9*((xx-x)*.4+(yy-y)*.6)/3-1.3*fx,0);s.pose((np.hypot(xx-x+2.4,yy-y+2.6)<1.4),'lin',6,0)
    # levres et mandibules : "va-t'en, toi aux levres ouvertes"
    s.forme([(cx-9,60+b),(cx+9,60+b),(cx+10,68+b+4*g),(cx+4,74+b+5*g),(cx-4,74+b+5*g),(cx-10,68+b+4*g)],'gueule',6,amb=2.2);s.forme([(cx-6,63+b),(cx+6,63+b),(cx+6,68+b+4*g),(cx,72+b+5*g),(cx-6,68+b+4*g)],'noir',5,cont=0,amb=.9,force=1)
    if g: [s.meche((cx+a,63+b),(cx+a*.95,66+b),(cx+a*.8,68.6+b),2,.7,'lin',4.6,0) for a in(-4.4,-1.6,1.6,4.4)]
    for q in(-1,1):
        o=5*g;s.meche((cx+q*12,60+b),(cx+q*(20+o),70+b),(cx+q*(3+o),84+b),8.4,1.2,'olive',2.8);s.ligne([(cx+q*(14+o*.6),66+b),(cx+q*(13.6+o),73+b),(cx+q*(8+o),80+b)],R['olive'][6]);[s.meche((cx+q*(13+o*.9-2.4*i),(70+4*i)+b),(cx+q*(10+o*.9-2.4*i),(71+4*i)+b),(cx+q*(8+o*.9-2.6*i),(70.6+4*i)+b),2.6,.7,'olive',3) for i in range(2)]
        s.meche((cx+q*5,68+b+2*g),(cx+q*8,76+b),(cx+q*5,82+b+S(f,q)),2.6,1.4,'cuir',3)
    # reflets irises
    for q in(-1,1): s.meche((cx-34,58+b),(cx-35,68+b),(cx-28,78+b),3.6,1,r,5.4,0) if q<0 else s.meche((cx+33,60+b),(cx+34,68+b),(cx+29,76+b),2.4,1,'bleus',3.6,0)
    return s
def aps_d(s,f):
    # la momie rongee
    s.forme([(28,104),(34,93),(60,91),(104,92),(150,91),(178,95),(184,104)],'lin',9,amb=2.4,force=4);[s.ligne([(38+9*i,92),(30+9*i,99),(35+9*i,100)],R['lin'][2 if i%2 else 3]) for i in range(16)]
    for x,y,w in((70,94,8),(112,95,10),(140,93,6)): s.pose(((xx-x)/w)**2+((yy-y)/3)**2<1+.4*np.sin(xx*2.1),'brun',1.6+1.*(yy>y),1);[s.meche((x-w*.6+i*3,y-2),(x-w*.6+i*3+2,y-5),(x-w*.6+i*3+5+S(f,i),y-7),1.8,.8,'lin',4,0) for i in range(3)]
# ---- LE DEVOREUR D'ETERNITE : visage de chien, sourcils d'homme, lac de feu
def dev_f(f):
    s=ciel('sang',3.4,1.,76);halo(s,C,78,130,56,(255,90,20),.8)
    for x,h_,w in((10,46,16),(34,28,12),(160,30,13),(184,50,16)): s.forme([(x-w,84),(x-w*.5,84-h_*.6),(x-2,84-h_),(x+3,82-h_),(x+w*.6,84-h_*.5),(x+w,84)],'suieb',9,lisse=False,amb=1.5,force=4)
    m=yy>78+.8*np.sin(xx*.13+f*math.pi/4);s.pose(m,'braise',2.2+2.6*(np.sin(yy*1.3+np.sin(xx*.17+f*math.pi/4)*2.2)>.5)+BB,1);flammes(s,-4,56,82,20,f,9,3);flammes(s,136,196,82,20,f,9,6);return s
def dev(f,h=0):
    s=Toile(W,H);b=1.1*S(f);cx=C;p='peauc';r='chienr'
    # corps de peau humaine
    torse(s,cx,72+b,46,p,.1,40)
    bras(s,[(cx-42,78+b),(cx-60,90+b),(cx-46,92)],p,(10,8,6),.3);bras(s,[(cx+42,78+b),(cx+61,84+b),(cx+52,66+b)],p,(10,8,6))
    # le coeur, vase ib, dans la main levee
    X,Y=cx+50,46+b
    for q in(-1,1): s.meche((X+q*8,Y+1),(X+q*14,Y-3),(X+q*10,Y-7),4,2,'carn',3)
    s.forme([(X-5,Y-10),(X+5,Y-10),(X+5,Y-7),(X+10.6,Y-2),(X+10,Y+7),(X+4,Y+14),(X-4,Y+14),(X-10,Y+7),(X-10.6,Y-2),(X-5,Y-7)],'carn',9,amb=2.6,force=4.6);s.forme([(X-6.4,Y-13),(X+6.4,Y-13),(X+5.4,Y-9),(X-5.4,Y-9)],'or',2,lisse=False,amb=2.8);s.pose((np.abs(yy-Y-.4)<.8)&(np.abs(xx-X)<9.8),'or',4,0);s.pose(((xx-X+5)/2)**2+((yy-Y+3)/1.4)**2<1,'carn',6,0)
    Y+=4
    for i in range(4): s.forme(capsule((X-7+4.6*i,Y+13),(X-7.6+4.8*i,Y+5+.8*abs(i-1.5)),2.4,2),p,2.6,amb=2.8)
    s.forme([(X-9,Y+11),(X+10,Y+11),(X+8,Y+19),(X-6,Y+19)],p,5,amb=2.6)
    # collier de coeurs
    s.meche((cx-24,72+b),(cx,92+b),(cx+24,72+b),2.4,2.4,'or',3,1,False)
    for a,yb in((-17,79),(-9,83),(0,84.6),(9,83),(17,79)): s.forme([(cx+a-3.6,yb+b),(cx+a-2.6,yb+4+b),(cx+a,yb+7+b),(cx+a+2.6,yb+4+b),(cx+a+3.6,yb+b),(cx+a+1.6,yb+1+b),(cx+a-1.6,yb+1+b)],'carn',2.6,amb=2.8)
    s.forme([(cx-13,56+b),(cx+13,56+b),(cx+19,72+b),(cx,80+b),(cx-19,72+b)],p,9,amb=1.9)
    # tete de levrier egyptien, de face
    k=1.3;cy=32+b;F=lambda P:[(cx+a*k,cy+c*k) for a,c in P];M=lambda q,P:F([(q*a,c) for a,c in P]);e=fermes(h);G=0 if h else 7+1.6*S(f,1)
    for q in(-1,1):
        s.forme(M(q,[(5,-13),(9,-23),(17,-27),(26,-22),(30,-12),(26,-9),(22,-15),(16,-12),(12,-5)]),r,5*k,amb=2.2+(q<0)*.4,force=4.4);s.forme(M(q,[(9,-14),(12,-21),(18,-23.6),(24,-20),(26,-14),(21,-17.6),(15,-14),(11.6,-9)]),'gueule',3*k,cont=0,amb=1.7)
    if G:
        s.forme(F([(-8,12),(8,12),(7.4,20+G),(4,26+G),(-4,26+G),(-7.4,20+G)]),r,4*k,amb=2.);s.forme(F([(-6.6,12),(6.6,12),(5.6,20+G),(2.6,23.6+G),(-2.6,23.6+G),(-5.6,20+G)]),'noir',3*k,amb=.8,force=1);s.forme(F([(-3.4,17+G*.3),(3.4,17+G*.3),(3,23+G),(0,25+G),(-3,23+G)]),'babou',3*k,cont=0,amb=2.8);s.ligne(F([(0,18+G*.5),(0,23+G)]),R['babou'][2])
        for q in(-1,1): s.meche(*M(q,[(4.8,22+G),(5.2,18+G),(4.6,14+G)]),2.2*k,.7,'lin',4.4)
    s.forme(F([(-9,-14),(0,-16),(9,-14),(13,-6),(12.6,1),(9.4,8),(8,16),(5.6,20.6),(0,21.6),(-5.6,20.6),(-8,16),(-9.4,8),(-12.6,1),(-13,-6)]),r,9*k,amb=2.4,force=4.5)
    s.forme(F([(-2.4,-14),(2.4,-14),(3.4,0),(4.6,12),(-4.6,12),(-3.4,0)]),'lin',4*k,cont=0,amb=2.6,force=3)
    for q in(-1,1):
        s.forme(M(q,[(4.4,-2),(8,-5),(12,-4),(11,.6),(7,1.4)]),'noir',3,cont=0,amb=.8,force=1);x,y=cx+q*8.2*k,cy-1.9*k
        if e: s.ligne(M(q,[(5,-1.6),(8,-.2),(11.6,-3)]),R['or'][4])
        else: s.pose(((xx-x)/(2.8*k))**2+((yy-y)/(2.2*k))**2<1,'braise',4.6+1.4*(yy>y),0);s.pose(np.hypot(xx-x,yy-y)<1.1*k,'noir',1,0);s.px([x-1.4*k],[y-1.3*k],R['lin'][6])
        # sourcils d'homme, sur une arcade de peau
        s.forme(M(q,[(2.6,-6.4),(8,-10.4),(14,-8.4),(13,-5),(8,-6.4),(4,-4)]),p,3*k,amb=3,force=3.6);[s.meche(*M(q,[(3.6+2.1*i,-5.6-1.3*min(i,2.6)),(4.4+2.1*i,-8.4-1.2*min(i,2.6)),(6.6+2.1*i,-9.4-1.1*min(i,2.4)+.6*max(0,i-3))]),2.4*k,.8,'noir',1.6,0) for i in range(5)]
        s.ligne(M(q,[(5.4,4),(7,10),(6.6,15)]),R[r][2]);[s.px([cx+q*(3.4+1.8*i)*k for i in range(3)],[cy+(13+2*j)*k]*3,R[r][1]) for j in range(2)];s.ligne(M(q,[(0,17),(3,19.6),(7.4,16.6)]),R['noir'][0])
        s.meche(*M(q,[(4.8,18),(5.4,22),(4.6,26 if G else 22)]),2.7*k,.8,'lin',4.9)
    s.forme(F([(-4.4,9.6),(0,8.4),(4.4,9.6),(3.6,13.6),(0,15.6),(-3.6,13.6)]),'noir',3*k,amb=2.6);[s.px([cx+q*2*k,cx+q*2*k+.5],[cy+12.4*k]*2,R['noir'][0]) for q in(-1,1)]
    if G: [s.meche(*F([(a,18.6),(a,20),(a,21.6)]),1.4*k,.7,'lin',4.6,0) for a in(-2.4,0,2.4)]
    return s
def dev_d(s,f):
    flammes(s,20,172,103,15,f,15,8);braises(s,26,f)
    for i in range(3): u=(f/8+i/3)%1;halo(s,30+66*i,40-20*u,22,10,(120,60,60),.25)
# ---- LES DEMONS AUX COUTEAUX : premiere porte de la maison d'Osiris, papyrus d'Ani
def dem_f(f):
    s=ciel('stuc',4.8,4.2,90);s.pose(yy<13,'turq',2.6+BB*.6,1)
    for i in range(20): x=5+10*i;s.forme([(x-3.4,13),(x-2,8),(x-3,3),(x,-1),(x+3,3),(x+2,8),(x+3.4,13)],('carn','lapis','vert')[i%3],3,amb=2.6)
    lisiere(s,13);s.pose((yy>19)&(yy<20),'carn',3,0)
    # la porte
    for x in(5,187): s.forme([(x-8,20),(x+8,20),(x+8,88),(x-8,88)],'carn',5,lisse=False,amb=2.4);signes(s,x,26,84,('ankh','djed','plume','oeil','ra','vip') if x<90 else ('oeil','eau','ankh','roseau','djed','pain'),R['jaune'][5])
    for x,n in((64,('ra','oeil','pain')),(128,('plume','vip','eau')),(33,('pain','roseau')),(160,('djed','ankh'))): signes(s,x,23,46,n,R['stuc'][1])
    s.pose((yy>87),'stuc',2.4+BB*.6,1);s.pose((yy>87)&(((xx+8*(np.floor((yy-87)/5)%2))%16<.7)|((yy-87)%5<.6)),'stuc',1.4,0);s.pose((yy>87)&(yy<88.6),'or',4.4,0);return s
def corps_demon(s,cx,b,r,q,f,h,larg=1.,ton=0,lame=-78,tri=1):
    """gardien assis, enveloppe comme une momie, un couteau dresse sur les genoux"""
    X=lambda a:cx+q*a*larg
    s.forme([(X(-15),66),(X(15),66),(X(15),92),(X(-15),92)],'pap',4,lisse=False,amb=2);s.forme([(X(-13),70),(X(9),70),(X(9),89),(X(-13),89)],'lapis',3,lisse=False,amb=2);[s.ligne([(X(-13),73+4*i),(X(9),73+4*i)],R['or'][4]) for i in range(4)];s.forme([(X(-19),50+b),(X(-14),50+b),(X(-13),68),(X(-18),68)],'pap',2,lisse=False,amb=2.4)
    s.forme([(X(-13),70),(X(-15),54+b),(X(-9),44+b),(X(8),44+b),(X(12),56+b),(X(23),62),(X(26),70),(X(24),88),(X(29),92),(X(29),95),(X(12),95),(X(11),76),(X(-6),76)],r,10,amb=2.4+ton,force=4.5)
    for i in range(5): pli(s,[(X(-10+3*i),72-1.4*i),(X(2+4*i),70-1*i),(X(13+2*i),76+3.4*i)],r,.7,1.2)
    pli(s,[(X(12),58+b),(X(8),64),(X(-4),68)],r,.8,1.4)
def collier_d(s,x,y,l): collier(s,x,y,l,12,('or','carn','turq','lapis','or'))
def main_couteau(s,x,y,r,f,a=-80,l=34):
    couteau(s,x,y-3,l,a);s.forme([(x-6,y-3),(x+5,y-4),(x+6,y+4),(x-5,y+5)],r,4,amb=2.6);[s.forme(capsule((x-4+3*i,y-3),(x-3.6+3*i,y+3.4),1.8,1.6),r,2.4,amb=2.9) for i in range(4)]
def dem(f,h=0):
    s=Toile(W,H);b=1.*S(f)
    # a gauche : le serpent
    bg=1.*S(f,1);x=40;corps_demon(s,x,bg,'vert',1,f,h,.95);corps(s,[(x-2,54+bg),(x-6,42+bg),(x-2,32+bg)],8,7.6,'olive','pap',-1,n=60);collier_d(s,x-1,46+bg,15);tete_serp(s,x+2,29+bg,.84,1,0 if h else .5,h,'olive','pap',a=2,oe='braise',f=f,sourcil='jaune');main_couteau(s,x+20,60+bg*.4,'cuivre',f,-76,30)
    # a droite : le crocodile
    bd=1.*S(f,2);x=152;corps_demon(s,x,bd,'carn',-1,f,h,.95);collier_d(s,x+1,46+bd,15);s.forme([(x-8,48+bd),(x-9,30+bd),(x+2,22+bd),(x+10,30+bd),(x+11,48+bd)],'croc',8,amb=2);ecailles(s,s.masque([(x-8,48+bd),(x-9,30+bd),(x+2,22+bd),(x+10,30+bd),(x+11,48+bd)]),'croc',xx,yy,3.4,1);croco(s,x+1,33+bd,.72,-1,0.05 if h else .45,h,f=f);main_couteau(s,x-20,60+bd*.4,'cuivre',f,-104,30)
    # au centre : le lievre, de face
    cx,cy,k=C,45+b,1.24;r='oie'
    s.forme([(cx-25,104),(cx-27,84+b),(cx-22,68+b),(cx-10,62+b),(cx+10,62+b),(cx+22,68+b),(cx+27,84+b),(cx+25,104)],'ivoire',14,amb=2.3,force=4.4);[pli(s,[(cx-24,76+7*i+b),(cx,82+7*i+b),(cx+24,76+7*i+b)],'ivoire',.7,1.3) for i in range(4)]
    collier(s,cx,63+b,23,14,('or','carn','turq','lapis','or'))
    F=lambda P:[(cx+a*k,cy+c*k) for a,c in P];M=lambda q,P:F([(q*a,c) for a,c in P]);e=fermes(h)
    for q in(-1,1):
        t=1.2*S(f,q);s.forme(M(q,[(2,-12),(2.4,-24),(6+t*.3,-35),(10+t*.5,-37),(13+t*.4,-32),(12.6,-22),(9,-11)]),r,5*k,amb=2.4+(q<0)*.4,force=4.4);s.forme(M(q,[(4,-13),(4.6,-24),(7.4+t*.3,-33),(9.6+t*.5,-34),(11+t*.4,-30),(10.4,-21),(7.4,-13)]),'gueule',3*k,cont=0,amb=2.4);s.forme(M(q,[(7+t*.4,-34),(10+t*.5,-37),(13+t*.4,-33),(11+t*.4,-31)]),'noir',2*k,cont=0,amb=2.4)
        for i in range(4): u=math.radians(10+20*i);s.meche(F([(q*11*math.cos(u),2+10*math.sin(u))])[0],F([(q*15*math.cos(u),4+13*math.sin(u))])[0],F([(q*16*math.cos(u+.1),6+15*math.sin(u+.1))])[0],5*k,1,r,2.6+(q<0)*.4)
    s.forme(F([(-7,-13),(0,-14.6),(7,-13),(12,-6),(13,2),(10.6,9),(6,14),(0,15.4),(-6,14),(-10.6,9),(-13,2),(-12,-6)]),r,10*k,amb=2.5,force=4.4)
    for i in range(5): s.meche(*F([(-4+2*i,-9),(-4.6+2.3*i,-12),(-5+2.5*i,-15.4)]),2.6*k,.8,r,3.2,0)
    for q in(-1,1):
        s.forme(M(q,[(5,-5.6),(10,-7),(13.4,-2),(11,2.4),(7,1.6)]),'ivoire',2.6,cont=0,amb=2.8);x,y=cx+q*9.4*k,cy-2.4*k
        if e: s.ligne(M(q,[(6,-2.4),(9.4,-1),(12.6,-3)]),R['noir'][0],);s.ligne(M(q,[(6,-1.6),(9.4,-.2),(12.6,-2.2)]),R['noir'][0])
        else: rond(s,x,y,3.4*k,3.6*k,'noir',3,amb=1);s.pose((np.hypot(xx-x,(yy-y)*.95)<3*k),'braise',3.2+1.6*(yy>y+1),0);s.pose(np.hypot(xx-x,yy-y)<1.7*k,'noir',1,0);s.px([x-1.6*k,x-1.6*k+.5],[y-1.7*k]*2,R['lin'][6])
        s.meche(*M(q,[(3.4,-6.6),(8.4,-10.4),(14,-6)]),2.8*k,1,r,3.7)
        s.forme(M(q,[(0,5),(3.4,3.8),(7,6),(6.8,10),(3.4,12),(.4,10.4)]),'ivoire',3.4*k,cont=0,amb=3+(q<0)*.3);[s.px([cx+q*(3+1.6*i)*k for i in range(3)],[cy+(7+1.6*j)*k]*3,R[r][2]) for j in range(2)];[s.ligne(M(q,[(6,7+1.4*j),(13,6+2.6*j),(20,6.6+4*j)]),R['lin'][5]) for j in range(3)]
    s.forme(F([(-2,-8),(2,-8),(2.8,3),(-2.8,3)]),r,3*k,cont=0,amb=3.1,force=3);s.forme(F([(-2.8,3),(0,2),(2.8,3),(0,6)]),'babou',2*k,amb=2.6);s.ligne(F([(0,6),(0,9)]),R['noir'][0]);[s.ligne(M(q,[(0,9),(2.4,10.8),(5.4,9.6)]),R['noir'][0]) for q in(-1,1)];[s.forme(F([(q*1.2-1.1,10.4),(q*1.2+1.1,10.4),(q*1.2+.9,14.2),(q*1.2-.9,14.2)]),'lin',1.4,lisse=False,amb=3.4) for q in(-1,1)]
    # deux couteaux croises dans les mains
    for q in(-1,1): couteau(s,cx+q*7,91+b*.5,36,-90+q*34);s.forme([(cx+q*2,85+b*.5),(cx+q*13,85+b*.5),(cx+q*14,94+b*.5),(cx+q*2,95+b*.5)],'cuivre',5,amb=2.6);[s.forme(capsule((cx+q*(3+3*i),86+b*.5),(cx+q*(3.6+3*i),93+b*.5),1.9,1.7),'cuivre',2.6,amb=2.9) for i in range(4)]
    return s
# ---- TEKA-HRA, VISAGE DE FLAMME : la porte entre deux heures
def tek_f(f):
    s=ciel('nuit',2.4,1.2,100)
    for j in range(8): s.pose(np.abs(yy-6-12*j)<.5,'nuit',1,0)
    # deux murs a pointes, la porte ouverte sur la nuit
    for q in(-1,1):
        s.forme([(C+q*34,20),(C+q*102,20),(C+q*102,104),(C+q*34,104)],'violet',10,lisse=False,amb=1.6,force=3)
        for i in range(7): x=C+q*(39+9.6*i);s.forme([(x-4,21),(x-2,12),(x-3.4,6),(x,-2),(x+3.4,6),(x+2,12),(x+4,21)],'bleus',3,amb=2.3);s.ligne([(x,2),(x,18)],R['bleus'][5])
        s.pose((yy>20)&(yy<23)&((xx-C)*q>34),'or',3.8+BB*.6,1);x=C+q*46;s.forme([(x-8,28),(x+8,28),(x+8,100),(x-8,100)],'bois',3,lisse=False,amb=2.6);[s.forme([(x-7,34+20*i),(x+7,34+20*i),(x+7,38+20*i),(x-7,38+20*i)],'bronze',2,lisse=False,amb=2.6) for i in range(4)]
        signes(s,C+q*66,30,92,('oeil','eau','vip','ra','roseau','ankh') if q<0 else ('ankh','plume','maison','djed','oeil','pain'),R['or'][5]);signes(s,C+q*80,30,92,('djed','roseau','pain','plume','eau','oeil') if q<0 else ('ra','vip','roseau','eau','plume','ankh'),R['or'][4])
    halo(s,C,40,96,62,(255,130,40),.9);sol(s,92,'nuit',2.4);z=(yy>92)&(np.abs(xx-C)<44);s.pose(z&(np.sin(yy*1.7+xx*.07)>.3),'braise',2.2,0);return s
def tek(f,h=0):
    s=Toile(W,H);b=1.1*S(f);r='minium';v='jaune';cy=36+b
    # criniere de flammes
    g=rr(7)
    for c_,(n,l,w,t) in enumerate(((22,36,11,2.2),(18,28,9,3.6),(14,20,7,5))):
        for i in range(n): u=math.radians(-205+230*(i+.5*(c_%2))/(n-1));L=l*(.8+.35*g.random())*(1+.12*math.sin(f*math.pi/2+i*2.1));d=.18*math.sin(f*math.pi/4+i*1.3);s.meche((C+13*math.cos(u),cy+12*math.sin(u)),(C+(13+L*.55)*math.cos(u+d),cy+(12+L*.5)*math.sin(u+d)),(C+(13+L)*math.cos(u-d*.6),cy+(12+L*.86)*math.sin(u-d*.6)-3),w,1,'braise',t-.4*(i%2),1 if c_==0 else 0)
    # il se dresse sur la queue : corps droit, deux boucles au sol
    P=[(C+22,80),(C+17,66),(C-6,62),(C-8,50+b),(C,38+b)];corps(s,P,10.6,9.4,r,v,1,n=130)
    corps(s,[(C+58,98),(C+44,90),(C+20,96),(C-20,97),(C-34,88),(C-16,82),(C+14,84),(C+22,74)],3,9.4,r,v,-1,n=230)
    [module(s,(np.hypot((xx-x)/4,(yy-y)/2.6)<1)&s.a,r,-1.2) for x,y in((C-22,92),(C-4,95),(C+16,94),(C+34,91),(C+18,72),(C-2,82))]
    face_serp(s,C,cy,1.36,h,0 if h else .62+.16*S(f,1),r,v,'braise',f)
    return s
def tek_d(s,f): braises(s,30,f)
A4={'apshait':(aps_f,aps,aps_d),'eternal-devourer':(dev_f,dev,dev_d),'demons-with-knives':(dem_f,dem,rien),'gate-serpent-flame-face':(tek_f,tek,tek_d)}
if __name__=='__main__': sauve(A4,sys.argv[2:])
