from chasse_jp import *
# ---- TSUCHIGUMO : la caverne et les toiles
def toile_a(s,cx,cy,R_,n=11,seed=1,ton=4):
    A=[i*2*math.pi/n+.2 for i in range(n)]
    for a in A: s.ligne([(cx,cy),(cx+R_*math.cos(a),cy+R_*.8*math.sin(a))],R['soie'][ton-1])
    for j in range(1,8):
        r=R_*j/8;P=[]
        for a in A+[A[0]]: P+=[(cx+r*math.cos(a),cy+r*.8*math.sin(a)),(cx+r*.9*math.cos(a+math.pi/n),cy+r*.72*math.sin(a+math.pi/n))]
        s.ligne(P[:-1],R['soie'][ton-1 if j%2 else ton-2])
def tsu_f(f):
    s=ciel('pourp',2.4,1.,100,(C,40),100,1.7);g=rr(5)
    for i in range(16): x=i*13+4*g.random();s.forme([(x-8,-3),(x+8,-3),(x+3,8+9*g.random()),(x,16+16*g.random()),(x-3,8)],'pierre',5,lisse=False,amb=1.5)
    toile_a(s,C,38,112,14,ton=3);toile_a(s,8,20,44,10,ton=4);toile_a(s,188,26,40,10,ton=4);sol(s,86,'pierre',2.4)
    for x,y,k,q in((14,88,.8,1),(28,92,.9,-1),(176,90,.85,-1),(8,97,.8,1)): crane(s,x,y,k,q)
    return s
def patte_a(s,P,w,ton):
    for i in range(3):
        a,b=np.array(P[i],float),np.array(P[i+1],float);w0,w1=w*(1-.24*i),w*(.82-.24*i);s.forme(capsule(a,b,w0,max(w1,1.1)),'encre',w0,amb=2.1+ton,force=4.6);L=np.hypot(*(b-a));d=(b-a)/L;n=np.array([-d[1],d[0]])
        for u in(.3,.62) if i<2 else(.4,): p=a+d*L*u;ww=w0+(w1-w0)*u;s.meche(p-n*ww*.95,p+d*1.4,p+n*ww*.95,3.4*w0/7,3*w0/7,'or',3.4+ton,0,False)
        for u in np.arange(.1,1,.13): p=a+d*L*u;ww=w0+(w1-w0)*u;[s.meche(p+n*e*ww*.8,p+n*e*(ww+2)+d,p+n*e*(ww+3.6)+d*2.6,1.3,.6,'encre',4.4+ton,0) for e in(-1,1)]
        s.forme(capsule(b,b+d*.1,max(w1,1.1)*1.12,max(w1,1.1)*1.12),'encre',w1,amb=2.8+ton)
def tsu(f,h=0):
    s=Toile(W,H);b=1.2*S(f);e=fermes(h);cx=C
    for q in(-1,1):
        for i,(P,w) in enumerate((([(16,40),(36,10),(66,14),(84,40)],6.4),([(20,46),(46,24),(76,38),(90,72)],6.8),([(18,56),(42,40),(62,60),(74,94)],7),([(14,60),(30,52),(42,70),(44,97)],7))):
            patte_a(s,[(cx+q*x,y+b*(1-.3*j)+(1.5*S(f,i+q) if j==3 and i==0 else 0)) for j,(x,y) in enumerate(P)],w,(q<0)*.5-.2)
    # abdomen
    m=s.forme([(cx-22,8+b),(cx,-2+b),(cx+22,8+b),(cx+30,28+b),(cx+20,48+b),(cx-20,48+b),(cx-30,28+b)],'encre',24,amb=2.1,force=4.8)
    for j in range(5): y=7+8*j+b;z=m&(np.abs(yy-y-((xx-cx)/16)**2)<1.7);s.pose(z,'or',s.vol(m,24,amb=1.9,force=4),0);z=m&(np.abs(yy-y-3.4-((xx-cx)/16)**2)<.7);s.pose(z,'laque',4,0)
    # tete d'oni-araignee
    cy=58+b;F=lambda P:[(cx+a,cy+c) for a,c in P];M=lambda q,P:F([(q*a,c) for a,c in P]);G=0 if h else 7+1.5*S(f,1)
    for q in(-1,1):
        for i in range(9): u=math.radians(-80+20*i);s.meche((cx+q*18*math.cos(u),cy-2+16*math.sin(u)),(cx+q*24*math.cos(u+.1),cy-3+22*math.sin(u+.1)),(cx+q*29*math.cos(u+.2),cy-4+27*math.sin(u+.2)),7,1,'encre',2.8+(q<0)*.6)
    if G: s.forme(F([(-12,10),(12,10),(11,18+G),(5,23+G),(-5,23+G),(-11,18+G)]),'macaque',6,amb=1.8);s.forme(F([(-10,11),(10,11),(8.6,17+G),(4,20+G),(-4,20+G),(-8.6,17+G)]),'noir',5,amb=.8,force=1);s.forme(F([(-5,15+G*.4),(5,15+G*.4),(3.4,20+G),(-3.4,20+G)]),'babou',4,cont=0,amb=2.4);[s.meche(*M(q,[(7,19+G),(7.6,14+G),(6.6,10+G)]),3.4,.8,'os',4.5) for q in(-1,1)]
    s.forme(F([(-12,-18),(0,-21),(12,-18),(19,-8),(18,4),(13,12),(5,15),(-5,15),(-13,12),(-18,4),(-19,-8)]),'macaque',12,amb=2.3,force=4.6)
    for q in(-1,1):
        s.forme(M(q,[(3,-4),(8,-8),(16,-7),(16,-1),(10,2),(5,1)]),'noir',3,cont=0,amb=.8,force=1);x,y=cx+q*9.6,cy-3
        if e: s.ligne(M(q,[(4,-2),(10,-.6),(16,-3)]),R['or'][4])
        else: m=np.hypot((xx-x)*.85,yy-y)<3.7;s.pose(m,'or',5+BB*.6-.8*(yy<y),0);s.pose(np.hypot(xx-x,yy-y)<1.4,'laque',2,0);s.pose(np.hypot(xx-x,yy-y)<.8,'noir',1,0);s.px([x-1.6],[y-1.6],R['lin'][6])
        s.forme(M(q,[(1.6,-6),(8,-11.6),(18.6,-11),(18,-6),(9,-7.4),(3.6,-2.6)]),'macaque',3.6,amb=3.2+(q<0)*.4,force=3.8)
        for a,c,r_ in((5.6,-14.4,1.7),(11.6,-14.6,1.5)): # petits yeux d'araignee
            s.pose(np.hypot(xx-cx-q*a,yy-cy-c)<r_,'noir' if e else 'laque',1 if e else 4.8,1);e or s.px([cx+q*a-.6],[cy+c-.7],R['lin'][6])
        s.ligne(M(q,[(6,3),(11,7),(11,12)]),R['macaque'][1]);s.ligne(M(q,[(8,2.6),(13,4.6),(16,3)]),R['macaque'][2])
        s.meche(*M(q,[(8,12.6),(9.6,19),(6.6,26)]),4.6,.8,'os',4.9)
    s.forme(F([(-3,-4),(3,-4),(5,4),(7,8),(0,10.4),(-7,8),(-5,4)]),'macaque',4,cont=0,amb=3.1,force=3.4);[s.px([cx+q*3,cx+q*3+.5],[cy+7.8]*2,R['noir'][0]) for q in(-1,1)]
    s.ligne(F([(-13,12),(-6,11.6),(0,13),(6,11.6),(13,12)]),R['noir'][0]);[s.meche(*F([(a,13),(a,15),(a,17)]),2.4,1,'os',4.7,0) for a in(-4.6,-1.6,1.6,4.6)];return s
def tsu_d(s,f):
    # un guerrier pris dans la soie, et le sabre de Raiko plante au sol
    x,y=170,40+.8*S(f,1);s.ligne([(x,-2),(x,y-16)],R['soie'][5]);s.forme([(x-6,y-14),(x,y-19),(x+6,y-14),(x+8,y),(x+5,y+18),(x,y+23),(x-5,y+18),(x-8,y)],'soie',8,amb=2.2,force=4.2);[s.ligne([(x-8,y-11+5*i),(x,y-9+5*i),(x+8,y-13+5*i)],R['soie'][2 if i%2 else 6]) for i in range(7)];s.forme([(x-4,y-13),(x+4,y-13),(x+4.4,y-7),(x-4.4,y-7)],'porc',3,amb=2.6);[s.ligne([(x+q*2.6-1,y-10),(x+q*2.6+1,y-10)],R['noir'][0]) for q in(-1,1)];s.forme([(x-5,y-13),(x-3,y-17),(x+3,y-17),(x+5,y-13)],'jais',2,amb=2.6)
    s.meche((40,70),(43,82),(45,96),3.6,3,'argent',4,1,False);s.forme([(35,69),(45,66.6),(45.6,69),(35.6,71.6)],'or',2,lisse=False,amb=3);s.forme(capsule((39,68),(36.6,57),1.9,1.7),'laque',2,amb=2.8);[s.px([38.6-.6*i],[66-3*i],R['or'][5]) for i in range(3)]
# ---- NURIKABE : la route de la cote, la nuit
def nur_f(f):
    s=ciel('indigo',4.6,1.3,60);etoiles(s,60,46,'soie',14);lune(s,24,20,11);nuage_or(s,158,12,46);vagues(s,56,f,'indigo',2.6,9);crete(s,58,5,'jais',2.4,8,7);sol(s,70,'terre',2.);m=s.masque([(70,70),(122,70),(156,102),(30,102)],False);s.pose(m,'platre',2.4+BB*.6+.8*(bruit(5,.7,1.4,SH)>1.4),0);pin(s,14,82,54,1.,1,-.3,3);pin(s,182,84,46,.9,-1,-.3,5);return s
def nur(f,h=0):
    s=Toile(W,H);b=.9*S(f);e=fermes(h);r='platre'
    for q in(-1,1): # pieds
        s.forme([(C+q*14,86),(C+q*34,86),(C+q*39,95),(C+q*12,95)],r,6,amb=2.2);[s.forme(capsule((C+q*(15+7*i),92),(C+q*(16+7.4*i),95),3.6,3.2),r,3,amb=2.6) for i in range(4)]
    m=s.forme([(46,90),(47,40+b),(49,16+b),(58,9+b),(C,6+b),(136,8+b),(144,16+b),(146,42+b),(147,90),(120,92),(72,92)],r,15,amb=2.3,force=4.2,grain=.35)
    s.forme([(44,16+b),(58,4+b),(134,3+b),(149,15+b),(149,20+b),(134,11+b),(58,12+b),(44,21+b)],'jais',4,lisse=False,amb=2.6);[s.forme(capsule((50+8.4*i,8+b+max(0,2-i)*3+max(0,i-9)*3),(50+8.4*i,13+b+max(0,2-i)*3+max(0,i-9)*3),3.4,3.6),'jais',3,amb=2.8) for i in range(12)]
    # platre tombe : on voit le bambou et la terre
    for P in([(50,60),(62,56),(70,64),(66,76),(54,78)],[(126,22),(140,20),(142,34),(132,38)],[(122,76),(138,70),(143,84),(128,88)]):
        z=s.masque([(x,y+b*.6) for x,y in P]);s.pose(z,'terre',1.7+BB*.5+1.6*((xx%4)<1.4)-.7*((xx%4)>3.2)+1.1*(np.abs((yy%6)-3)<.8),1)
    for P in([(60,24),(66,32),(63,38),(70,46)],[(132,44),(126,52),(130,60),(124,68)],[(90,74),(94,80),(91,90)],[(74,80),(80,84)]): s.ligne([(x,y+b) for x,y in P],R[r][1],2);s.ligne([(x+1,y+b) for x,y in P],R[r][6])
    g=rr(2)
    for i in range(44): a,c,d=g.random(3);x,y=48+97*a,92-15*c*c;s.meche((x,y),(x+1,y-2),(x+2*d,y-4-3*d),2.6,.8,'mousse',2.2+2*d,0)
    # le visage : trois yeux et une bouche a crocs
    for x,y,k in((74,42,1.),(118,42,1.),(C,26,.86)):
        y+=b;s.forme([(x-13*k,y),(x-6*k,y-7*k),(x+6*k,y-7*k),(x+13*k,y),(x+6*k,y+6.4*k),(x-6*k,y+6.4*k)],r,4,amb=1.6);
        if e: s.ligne([(x-11*k,y),(x,y+3*k),(x+11*k,y)],R[r][0],3)
        else: z=s.masque([(x-11*k,y),(x-5*k,y-5*k),(x+5*k,y-5*k),(x+11*k,y),(x+5*k,y+5*k),(x-5*k,y+5*k)]);s.pose(z,'soie',4.6-.9*(yy<y-2*k)+BB*.3,1);d=np.hypot(xx-x-2*k,yy-y);s.pose(z&(d<4.2*k),'jade',3.4+1.3*(yy>y),0);s.pose(z&(d<1.9*k),'noir',1,0);s.px([x],[y-2*k],R['lin'][6])
        s.meche((x-14*k,y-3*k),(x,y-13*k),(x+14*k,y-3*k),4.6*k,2,r,3.9)
    s.forme([(C-6,40+b),(C+6,40+b),(C+11,54+b),(C,58+b),(C-11,54+b)],r,6,cont=0,amb=3,force=4);[s.pose(((xx-C-q*5)/2)**2+((yy-54-b)/1.4)**2<1,'noir',1,0) for q in(-1,1)]
    g_=0 if h else 4+1.4*S(f,1);s.forme([(68,64+b),(82,61+b),(C,63+b),(110,61+b),(124,64+b),(116,70+g_+b),(C,73+g_+b),(76,70+g_+b)],'noir',5,amb=.9,force=1);[s.meche((72+6.4*i,63+b),(72+6.4*i,65+b),(72+6.4*i,67.6+b),5,1.6,'os',4.2,1) for i in range(8)];[s.meche((C+q*17,71+g_+b),(C+q*18,65+b),(C+q*17,60+b),5,1,'os',4.7) for q in(-1,1)]
    return s
def nur_d(s,f):
    # le voyageur : lanterne et baton pose au sol
    x,y=40,97;halo(s,x+16,74,34,30,(255,170,70),.7+.1*S(f));bonhomme(s,x,y,1.15,'laque',1);s.ligne([(x+3,y-17),(x+13,y-15)],R['porc'][4],3);s.meche((x+12,y-16),(x+20,y-7),(x+30,y-1),1.8,1.6,'bois',4.6,1,False);X,Y=x+14,y-30;s.ligne([(x+4,y-17),(x+12,y-24)],R['porc'][4],3);s.ligne([(x+11,y-24),(X,Y+1)],R['bois'][5]);s.forme([(X-4,Y+2),(X+4,Y+2),(X+5.4,Y+7),(X+4,Y+13),(X-4,Y+13),(X-5.4,Y+7)],'braise',5,amb=4,force=2);[s.ligne([(X-5,Y+3.6+2.3*i),(X+5,Y+3.6+2.3*i)],R['braise'][3]) for i in range(4)];[s.forme([(X-3,Y+a),(X+3,Y+a),(X+3,Y+a+1.6),(X-3,Y+a+1.6)],'jais',1,lisse=False,amb=2.6) for a in(1,12.6)]
# ---- UMIBOZU : mer plate, nuit sans lune
def umi_f(f):
    s=ciel('nuit',4.2,1.,58);etoiles(s,50,36,'soie',6);g=rr(3)
    for i in range(12): a,c,d=g.random(3);s.pose(((xx-W*a-2*S(f,i))/(30+20*d))**2+((yy-34*c)/(4+3*d))**2<1,'encre',2.6+(yy<34*c)+BB*.5,0)
    halo(s,C,40,120,60,(70,120,170),.55);vagues(s,60,f,'orage',2.,12);return s
def umi(f,h=0):
    s=Toile(W,H);b=1.4*S(f);e=fermes(h);r='encre'
    m=s.forme([(40,96),(46,72+b),(56,56+b),(58,34+b),(68,14+b),(84,4+b),(C,2+b),(108,4+b),(124,14+b),(134,34+b),(136,56+b),(146,72+b),(152,96)],r,34,amb=2.1,force=4.8)
    for i in range(12): y=60+3*i+b;s.pose(m&(np.abs(yy-y-1.4*np.sin(xx*.16+i))<.5)&(bruit(3,.6,3,SH)>.9),r,4.6,0)
    s.pose(m&(((xx-78)/14)**2+((yy-17-b)/7)**2<1)&(BB>-.05),r,5,0);s.pose(m&(((xx-75)/7)**2+((yy-14-b)/3)**2<1),r,6,0)
    s.pose(nd.binary_erosion(m,iterations=2)&~nd.binary_erosion(m,iterations=4)&(xx<C)&(yy<70),'orage',4.4,0)
    for q in(-1,1): # eau qui ruisselle
        for i in range(4): x=C+q*(20+9*i);s.ligne([(x,52+5*i+b),(x+q*1.4,60+5*i+b),(x+q,66+5*i+b+2*S(f,i))],R['orage'][5])
        x,y=C+q*19,36+b
        if e: s.ligne([(x-10,y),(x,y+3),(x+10,y)],R['ecume'][5],3)
        else:
            s.forme([(x-q*13,y+3),(x-q*9,y-5),(x+q*4,y-9),(x+q*14,y-8),(x+q*11,y+5),(x,y+9)],'encre',4,amb=1.,force=1.4);z=s.masque([(x-q*11,y+2.4),(x-q*7,y-2.4),(x+q*4,y-5.4),(x+q*11.6,y-5.8),(x+q*8.6,y+4),(x,y+6.6)]);d=np.hypot(xx-x-q*.6,yy-y);s.pose(z,'laque',3.2+2.6*np.clip(1-d/11,0,1)+BB*.6,0);s.pose(z&(d<2.2),'noir',1,0);s.px([x-1.6],[y-1.8],R['lin'][6])
        s.meche((x-q*14,y+1),(x-q*2,y-10),(x+q*17,y-13),7,2,r,4.2)
    s.ligne([(C-12,60+b),(C,58+b),(C+12,60+b)],R[r][5],2);return s
def umi_d(s,f):
    b=1.4*S(f,1);m=yy>84+1.*np.sin(xx*.12+f*math.pi/4);Z_=s.c.copy();vagues(s,84,f,'orage',2.4,12);[s.pose(((xx-x)/(9+3*S(f,x)))**2+((yy-85)/1.6)**2<1,'ecume',5+BB,0) for x in(44,150)]
    x,y=62,86+b;halo(s,x-14,y-14,26,22,(255,170,70),.7)
    s.forme([(x-34,y-6),(x-20,y),(x,y+2),(x+20,y),(x+38,y-10),(x+34,y+4),(x+20,y+9),(x-20,y+9),(x-30,y+3)],'bois',5,lisse=False,amb=3,force=4);s.ligne([(x-32,y-3),(x-20,y+3),(x,y+4.6),(x+20,y+3),(x+36,y-6)],R['brun'][5]);[s.ligne([(x+a,y+4),(x+a,y+9)],R['bois'][1]) for a in(-20,-8,6,18)]
    bonhomme(s,x+8,y+2,1.05,'indigo',1,'chignon')
    # la louche sans fond, tendue a bout de bras : on voit le ciel au travers
    X,Y=x+36,y-27;s.ligne([(x+10,y-15),(x+17,y-18)],R['porc'][4],4);s.meche((x+11,y-15),(x+22,y-20),(X-4,Y+3),2.2,2,'os',4,1,False);s.forme([(X-7,Y-6),(X+7,Y-6),(X+6,Y+6),(X-6,Y+6)],'cuir',6,lisse=False,amb=2.9,force=4);[s.ligne([(X+a,Y-5),(X+a*.86,Y+5)],R['cuir'][2]) for a in(-3,0,3)];s.ligne([(X-6.4,Y),(X+6.4,Y)],R['or'][4],2);s.pose(((xx-X)/7)**2+((yy-Y+6)/2.4)**2<1,'nuit',4.4,1);s.pose(((xx-X)/5.4)**2+((yy-Y-6)/1.4)**2<1,'nuit',4.4,1)
    s.ligne([(x-14,y),(x-14,y-20)],R['bois'][5],2);s.forme([(x-18,y-20),(x-10,y-20),(x-9,y-14),(x-10,y-9),(x-18,y-9),(x-19,y-14)],'braise',5,amb=4,force=2);[s.ligne([(x-18.6,y-18+2.4*i),(x-9.4,y-18+2.4*i)],R['braise'][3]) for i in range(4)]
# ---- NAMAZU : sous la pierre de Kashima
def maison(s,x,y,k,a,ton=0):
    F=tr(x,y,k,1,math.radians(a));s.forme(F([(-9,0),(-9,-10),(9,-10),(9,0)]),'platre',4,lisse=False,amb=2.6+ton);s.forme(F([(-4,0),(-4,-7),(3,-7),(3,0)]),'bois',2,lisse=False,amb=1.8+ton);[s.ligne(F([(q,0),(q,-10)]),R['bois'][3]) for q in(-6.4,6)];s.forme(F([(-14,-9),(-7,-18),(7,-18),(14,-9)]),'jais',4,lisse=False,amb=2.8+ton);[s.ligne(F([(d*.5,-17.4),(d,-9.6)]),R['jais'][1]) for d in(-10,-5,0,5,10)]
def nam_f(f):
    s=ciel('aube',4.8,1.6,26);nuage_or(s,30,7,34,2.4);nuage_or(s,164,5,34,2.4);z=.7*S(f,2)
    maison(s,24,28,.86,-9+z);maison(s,50,28,.8,7-z);maison(s,146,28,.82,-6-z);maison(s,172,29,.9,10+z);torii(s,C,28,44,20,'laque',.2)
    m=yy>27+1.2*np.sin(xx*.2)+.8*np.sin(xx*.53);s.pose(m,'terre',2.-.012*(yy-28)+BB*.7+.8*(bruit(8,1.4,2.4,SH)>1.3),1);s.pose(m&(yy<30.5),'mousse',3.6+BB,0)
    g=rr(7);[rond(s,W*a,36+60*c,3+4*d,2+3*d,'pierre',3,amb=2) for a,c,d in g.random((26,3))]
    q=s.masque([(6,102),(8,70),(26,48),(60,40),(C,38),(132,40),(166,48),(184,70),(187,102)]);s.pose(q,'orage',1.5+BB*.5+.5*(np.sin(yy*.9+f*math.pi/4)>.7),1);return s
def nam(f,h=0):
    s=Toile(W,H);b=1.2*S(f);e=fermes(h);r='silure';cy=74+b
    corps(s,[(150,86),(172,84),(184,68),(176,54+2*S(f,1))],15,5,r,None,1,False,n=120);[s.meche((177,58+2*S(f,1)),(172+q*8,48),(168+q*16,40+2*S(f,q)),8,2,r,2.8) for q in(0,1)]
    for q in(-1,1):
        x=C+q*48;s.forme([(x,80+b),(x+q*22,74+b+2*S(f,q)),(x+q*30,86+b),(x+q*20,97),(x+q*2,96)],r,7,amb=2.3);[s.ligne([(x+q*4,84+b),(x+q*(24-2*i),80+5*i+b)],R[r][1]) for i in range(4)]
    m=s.forme([(C-56,82+b),(C-52,64+b),(C-34,51+b),(C-12,46+b),(C+12,46+b),(C+34,51+b),(C+52,64+b),(C+56,82+b),(C+44,98),(C,104),(C-44,98)],r,28,amb=2.1,force=4.8)
    g=rr(3)
    for a,c,d in g.random((70,3)):
        x,y=C-54+108*a,46+36*c;m[int(y*Z),int(x*Z)] and rond(s,x,y,1.2+2*d,.8+1.2*d,r,3,cont=0,amb=1.2)
    s.pose(m&(((xx-C+24)/14)**2+((yy-57-b)/4)**2<1)&(BB>-.1),r,5.6,0)
    G=0 if h else 5+1.5*S(f,1)
    s.forme([(C-46,80+b),(C-24,75+b),(C,74+b),(C+24,75+b),(C+46,80+b),(C+36,89+G+b),(C,93+G+b),(C-36,89+G+b)],'gueule',9,amb=1.7);s.forme([(C-38,81+b),(C,77+b),(C+38,81+b),(C+28,86+G+b),(C,88+G+b),(C-28,86+G+b)],'noir',6,cont=0,amb=.8,force=1);[s.meche((C+x,79.6+b+abs(x)*.05),(C+x,81+b),(C+x,82.6+b),2.4,.8,'os',4.2,0) for x in range(-32,33,4)]
    s.meche((C-48,80+b),(C,68+b),(C+48,80+b),6,5,r,3.6,1,False);[s.pose(((xx-C-q*7)/1.8)**2+((yy-69-b)/1.2)**2<1,'noir',1,1) for q in(-1,1)]
    for q in(-1,1):
        x,y=C+q*33,64+b;s.forme([(x-9,y+1),(x-6,y-6),(x+6,y-6),(x+9,y+1),(x+5,y+6),(x-5,y+6)],r,5,amb=2.9)
        if e: s.ligne([(x-6,y),(x,y+2),(x+6,y)],R[r][0],3)
        else: d=np.hypot(xx-x,yy-y);s.pose(d<5.2,'or',4.6+BB*.6-.8*(yy<y-2),1);s.pose(((xx-x)/2.7)**2+((yy-y)/1.7)**2<1,'noir',1,0);s.px([x-2],[y-2.4],R['lin'][6])
        # grands barbillons
        s.meche((C+q*42,78+b),(C+q*74,60+b+3*S(f,q)),(C+q*88,84+4*S(f,q+1)),4.4,1,r,3.6);s.meche((C+q*20,91+G+b),(C+q*30,98+b),(C+q*42,97+2*S(f,q)),3,1,r,3.6)
    # la pierre-clef sur la tete
    s.forme([(C-14,56+b*.5),(C-17,40),(C-12,28),(C-5,24),(C+6,24),(C+13,29),(C+17,41),(C+14,56+b*.5),(C,60+b*.5)],'pierre',12,amb=2.9,force=4.6,grain=.5);s.pose(((xx-C)/7)**2+((yy-28)/2.6)**2<1,'pierre',2.2,1)
    # corde sacree
    s.meche((C-17,41),(C,49),(C+17,41),4.4,4.4,'os',3.6,1,False);[s.ligne([(C-14+4*i,41+3.4*math.sin(math.pi*(i+.5)/8)),(C-12.4+4*i,45+3.4*math.sin(math.pi*(i+.5)/8))],R['os'][1]) for i in range(8)]
    for x in(-9,0,9): y=47-abs(x)*.16;s.texte(C+x-1.5,y,'aaa\n.aa\naa.\n.aaa\n..aa',{'a':R['lin'][6]})
    return s
def nam_d(s,f):
    for k,(a,c,d) in enumerate(rr(4).random((14,3))): u=(c+f/8)%1;x,y=W*a,30+24*u;s.pose(np.hypot(xx-x,yy-y)<.9+d,'terre',3.8,1)
# ---- LE SQUELETTE DE SOMA : le palais en ruine
def soq_f(f):
    s=ciel('nuit',2.4,1.,100,(130,34),100,1.8);lune(s,30,20,12,'os',40)
    s.pose((yy<5),'bois',2.6+BB*.5,1);[s.forme([(x-4,-2),(x+4,-2),(x+4,92),(x-4,92)],'bois',4,lisse=False,amb=2.3) for x in(6,72)]
    # paravent dechire et bambou
    m=s.masque([(10,40),(68,40),(68,88),(10,88)],False)&~s.masque([(28,40),(56,40),(50,52),(58,60),(46,66),(36,58),(30,64),(24,52)],False);s.pose(m,'or',2.6+BB*.6+.7*(bruit(8,.8,1.6,SH)>1.4)-1.2*((xx%19.4)<.8),1);[s.meche((18+a,86),(16+a+3*math.sin(a),70),(20+a*1.02,58),2,.8,'mousse',2,0) for a in(0,4,36,42)]
    sol(s,86,'bois',3.4,l=14);[s.ligne([(0,y),(192,y)],R['bois'][1]) for y in(89.6,94,99)];return s
def soq(f,h=0):
    s=Toile(W,H);b=1.3*S(f);e=fermes(h);r='os'
    # cage thoracique et colonne
    for i in range(6): s.forme(capsule((150-1.*i,52+9*i+b),(150-1.*i,57+9*i+b),6-.2*i,5.4),r,5,amb=1.8);
    for i in range(5):
        for q in(-1,1): Y=56+9.4*i+b;L=33-2*abs(i-1.5);s.meche((150,Y),(150+q*L*1.25,Y-7),(150+q*L*.72,Y+11),5.4,3.4,r,2.6+(q<0)*.4-.12*i,1,False)
    s.forme([(146,56+b),(154,56+b),(153,88+b),(147,88+b)],r,4,amb=2.6)
    for q in(-1,1): s.meche((150+q*6,51+b),(150+q*24,45+b),(150+q*42,52+b),6,5,r,3,1,False)
    # bras gauche qui ecarte le store
    s.forme(capsule((110,54+b),(94,82+b),4.6,3.8),r,4,amb=2.7);s.forme(capsule((94,82+b),(76,58+b),3.6,2.8),r,4,amb=3);s.forme(capsule((97,84+b),(80,62+b),2,1.8),r,2,amb=2.4);rond(s,94,83+b,5.4,5,r,5,amb=2.8);s.forme([(70,50+b),(80,50+b),(82,59+b),(74,62+b),(68,57+b)],r,5,amb=2.7)
    for i in range(4):
        P=[(70+3.6*i,52+b),(62+5*i,42+b-abs(i-1.5)),(58+6.6*i,30+b+2*abs(i-1.4)),(55+6.4*i,22+b+3*abs(i-1.4))]
        for a,c in zip(P,P[1:]): s.forme(capsule(a,c,2.3,1.9),r,2.4,amb=2.9)
    s.forme(capsule((82,58+b),(90,50+b),2.3,2),r,2.4,amb=2.9);s.forme(capsule((90,50+b),(92,42+b),2.1,1.7),r,2.4,amb=2.9)
    s.forme(capsule((190,54+b),(200,86+b),5,4),r,4,amb=2)
    # le crane, tourne vers la gauche
    x,y,k=138,30+b,1.5;F=tourne(x,y,k,-1,6);G=0 if h else 4.4+1.2*S(f,1)
    s.forme(F([(-6,9+G),(4,12+G),(13,11+G),(15.4,15+G),(11,19+G),(1,18+G),(-8,12+G),(-11,3),(-7,1)]),r,5*k,amb=2.2);s.forme(F([(-4,8),(14,9),(13,13+G),(2,13+G),(-5,9+G)]),'noir',4,cont=0,amb=.8,force=1);[s.forme(F([(3+2.4*i,11.4+G),(4.9+2.4*i,11.4+G),(4.7+2.4*i,14.6+G),(3.1+2.4*i,14.4+G)]),'os',1.6*k,lisse=False,amb=3) for i in range(5)]
    m=s.forme(F([(-17,-4),(-15,-13),(-7,-19.6),(4,-20),(13,-15),(17,-6),(16.6,0),(17,5),(14.6,9.6),(3,9.6),(-3,6),(-10,7),(-15.6,3)]),r,14*k,amb=2.5,force=4.8)
    for P in([(-12,-13),(-8,-9),(-10,-5),(-6,-1)],[(-2,-19),(-3,-14),(1,-12)]): s.ligne(F(P),R[r][1])
    s.meche(*F([(-9,2),(-3,2.6),(3,4.4)]),2.4*k,1.6*k,r,3.4,1,False)
    for a,c,l in((3.6,-3,5.1),(13,-3.6,3.5)):
        s.forme(F([(a-l,c),(a-l*.6,c-4.4),(a+l*.5,c-4.6),(a+l,c-.6),(a+l*.5,c+4),(a-l*.6,c+4)]),'noir',4,amb=.8,force=1);p=F([(a,c)])[0]
        if not e: d=np.hypot(xx-p[0],yy-p[1]);s.pose(d<3.4,'glace',3+2.4*np.clip(1-d/3.4,0,1),0);s.pose(d<1.2,'lin',6,0)
        s.meche(*F([(a-l*1.1,c-3),(a,c-7.4),(a+l*1.1,c-3)]),3.4*k,1.6*k,r,4)
    s.forme(F([(9,1),(10.6,-.4),(12,3.6),(10,4.6),(8.4,4)]),'noir',2,amb=.8,force=1);[s.forme(F([(3.6+2.4*i,8),(5.6+2.4*i,8),(5.4+2.4*i,11.6),(3.8+2.4*i,11.6)]),'os',1.6*k,lisse=False,amb=3.4) for i in range(5)];return s
def soq_d(s,f):
    # Takiyasha et son rouleau
    x,y=30,97;halo(s,x+14,y-22,30,26,(120,220,230),.55+.08*S(f))
    s.forme([(x-14,y+3),(x-9,y-18),(x-4,y-30),(x+5,y-30),(x+9,y-18),(x+15,y+3)],'laque',8,amb=2.4,force=4.4);s.forme([(x-4,y-30),(x+3,y-30),(x+2,y+3),(x-3,y+3)],'prune',3,cont=0,amb=2.6);[s.texte(x+a,y-c,'.a.\naba\n.a.',{'a':R['or'][5],'b':R['fleur'][5]}) for a,c in((-9,8),(6,10),(-7,17),(9,2),(5,19))]
    s.meche((x-5,y-36),(x-14,y-20),(x-11,y+1),9,4,'jais',2.6);s.forme(capsule((x+1,y-37),(x+1,y-34),4.7,4),'porc',4.4,amb=3.1);s.meche((x+4,y-41),(x-5,y-43),(x-6,y-33),6,5,'jais',2.8);[s.ligne([(x+a,y-37),(x+a+1.6,y-36.6)],R['noir'][0]) for a in(0,3.4)];s.px([x+2.4],[y-33],R['laque'][4]);s.meche((x-2,y-42),(x+2,y-47),(x+7,y-45),1.7,1,'or',4)
    s.ligne([(x+5,y-25),(x+13,y-25)],R['laque'][4],5);b=S(f,1);s.meche((x+13,y-34),(x+16+b,y-22),(x+14+b,y-8),6,6,'platre',4,1,False);[s.ligne([(x+12.4+b*.3,y-31+3*i),(x+16+b*.4,y-31+3*i)],R['noir'][1]) for i in range(7)];s.forme(capsule((x+9,y-34),(x+18,y-34),1.5,1.5),'or',1.6,amb=3)
A2={'tsuchigumo':(tsu_f,tsu,tsu_d),'nurikabe':(nur_f,nur,nur_d),'umibozu':(umi_f,umi,umi_d),'namazu':(nam_f,nam,nam_d),'skeleton-of-soma':(soq_f,soq,soq_d)}
if __name__=='__main__': monter({k:A2[k] for k in sys.argv[2:] or A2},sys.argv[1],3)
