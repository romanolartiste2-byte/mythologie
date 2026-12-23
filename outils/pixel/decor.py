from px import *
W,H=320,137
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.-.47
yy,xx=np.mgrid[0:H,0:W]+.5
def halo(c,x,y,rx,ry,col,k):
    """lumiere tramee par paliers"""
    d=np.clip(1-np.hypot((xx-x)/rx,(yy-y)/ry),0,1);n=np.floor(d*5+B[(yy-.5).astype(int)%4,(xx-.5).astype(int)%4]*.8+.3).clip(0,5)/5*k
    return np.clip(c+n[...,None]*np.array(col)*(.35+c/255*1.3),0,255).astype(np.uint8)
def ombre(c,m,k): c=c.astype(float);c[m]*=k;return c.astype(np.uint8)
def mur_bois(s,rg):
    r=R['bois'];s.a[:]=True;s.c[:]=r[1]
    for i,x in enumerate(range(0,W,15)):
        t=1.7+rg.random()*.7;m=np.zeros((H,W),bool);m[:,x+1:x+15]=True;g=nd.gaussian_filter(rg.random((H,W)),(7,.55));g=(g-g.mean())/g.std()
        s.pose(m,'bois',t+g*.42+np.where(xx<x+2.5,.7,0),0);s.c[:,x]=r[0]
        for y in(9,70): s.px([x+7],[y+rg.integers(0,4)],R['fer'][2])
def poutre(s,x0,y0,x1,y1,rg,t=3):
    m=np.zeros((H,W),bool);m[y0:y1,x0:x1]=True;h=x1-x0>y1-y0;g=nd.gaussian_filter(rg.random((H,W)),(.6,6) if h else (6,.6));g=(g-g.mean())/g.std();u=(yy-y0)/(y1-y0) if h else (xx-x0)/(x1-x0)
    s.pose(m,'bois',t+1.3-2.6*u+g*.45,2)
def fiole(s,x,y,r,rn=6):
    m=((xx-x)**2+(yy-(y-rn))**2)<rn*rn;m|=(abs(xx-x)<2)&(yy>y-2*rn-4)&(yy<y-rn);s.pose(m,r,s.vol(m,4,amb=2),1);s.forme([(x-2.5,y-2*rn-7),(x+2.5,y-2*rn-7),(x+2,y-2*rn-3),(x-2,y-2*rn-3)],'brun',2,lisse=False);s.px([x-3,x-3,x-2],[y-rn-1,y-rn,y-rn-3],R[r][6])
def pomme(s,x,y):
    m=((xx-x)**2+(yy-(y-5))**2)<27;s.pose(m,'or',s.vol(m,5,amb=2.4,force=4.4),1);s.ligne([(x,y-10),(x+1,y-13)],R['brun'][3]);s.forme([(x+1,y-12),(x+5,y-15),(x+6,y-12),(x+3,y-10.5)],'verre',2);s.px([x-2,x-3],[y-8,y-7],R['or'][6])
def pieces(s,L):
    for x,y,n,r in L:
        for k in range(n):
            m=(((xx-x-(k%2)*.8)/4.6)**2+((yy-(y-2*k))/1.9)**2)<1;s.pose(m,r,3.2+1.2*(xx<x)+.8*(yy<y-2*k)-(xx>x+3),1)
def bouclier(s,x,y,r,emb):
    m=((xx-x)**2+(yy-y)**2)<r*r;s.pose(m,'or' if emb else 'fer',s.vol(m,4,amb=2),1);m=((xx-x)**2+(yy-y)**2)<(r-2.5)**2
    a=np.arctan2(yy-y,xx-x);q=(np.floor((a+math.pi)/(math.pi/4))%2==0)
    if emb: s.pose(m,'bronze',s.vol(m,r,amb=1.6),1)
    else:
        s.pose(m&q,'rouge',s.vol(m,r,amb=1.6),0);s.pose(m&~q,'noir',s.vol(m,r,amb=2.6),0)
    m=((xx-x)**2+(yy-y)**2)<(r*.27)**2;s.pose(m,'fer' if not emb else 'or',s.vol(m,3,amb=2),1)
    if not emb:
        for k in range(8): u=k*math.pi/4+.39;s.px([x+(r-4)*math.cos(u)],[y+(r-4)*math.sin(u)],R['fer'][5])
    else: [s.px([x+(r*.62)*math.cos(k*math.pi/6)],[y+(r*.62)*math.sin(k*math.pi/6)],R['or'][6]) for k in range(12)]
def comptoir(s,r,front,rg):
    m=yy>117;t=np.where(yy<118.6,5.2,np.where(yy<127,3.4,2.2));g=nd.gaussian_filter(rg.random((H,W)),(.5,7));g=(g-g.mean())/g.std();s.pose(m,r,t+g*.5,1);s.c[(yy>127)&(yy<128)]=R[r][0];s.c[(yy>128)&(yy<129)]=R[r][5]
    if front:
        for x in range(8,W,26): s.forme([(x-3,128),(x+3,128),(x+3,137),(x-3,137)],'fer',2,lisse=False,amb=1.7);s.px([x],[131],R['fer'][6])
def feu(s,x,y,w,h,f,rg0=1):
    for k in range(7):
        u=(k-3)/3;ph=f*math.pi/2+k*2.1;hh=h*(1-.5*abs(u))*(.8+.28*math.sin(ph));x0=x+u*w*.5;s.meche((x0,y+2),(x0+2.5*math.sin(ph+1),y-hh*.5),(x0+2*math.sin(ph),y-hh),w*.34,1,'braise',2.6 if k%2 else 3.4,0)
    for k in range(5):
        u=(k-2)/2;ph=f*math.pi/2+k*1.7;hh=h*.55*(1-.4*abs(u))*(.8+.25*math.sin(ph));x0=x+u*w*.32;s.meche((x0,y+2),(x0+1.5*math.sin(ph),y-hh*.5),(x0,y-hh),w*.25,1,'braise',5,0)
def nordique(f=0):
    rg=np.random.default_rng(11);s=Toile(W,H);mur_bois(s,rg)
    # forge de pierre a gauche, derriere le marteau
    m=(xx<64)&(yy<118);cel=np.zeros((H,W));
    for j,y in enumerate(range(-4,120,11)):
        for x in range(-12+(j%2)*9,66,18):
            q=np.zeros((H,W),bool);q[max(0,y):y+10,max(0,x):max(0,min(64,x+17))]=True
            if q.any(): s.pose(q,'pierre',s.vol(q,3,amb=1.5+rg.random()*.8,force=2.4,grain=.5),1)
    m=(((xx-38)/25)**2+((yy-104)/36)**2<1)&(yy<112);s.pose(m,'noir',np.full((H,W),1.),2)
    for k in range(14): x=16+k*3.4;q=((xx-x)**2+(yy-(109+(k%3)))**2)<8;s.pose(q,'braise' if k%3 else 'noir',s.vol(q,3,amb=1.5+(f+k)%3*.5,force=3),0)
    feu(s,38,107,34,34,f)
    poutre(s,0,0,W,11,rg,3);poutre(s,150,8,161,118,rg,2.8);poutre(s,304,8,315,118,rg,2.6)
    # etagere et objets
    poutre(s,163,92,303,97,rg,3.4)
    for x in(174,292): s.forme([(x-2,97),(x+2,97),(x+2,106),(x-2,102)],'fer',2,lisse=False,amb=1.6)
    bouclier(s,184,74,17,False)
    for x,o in((214,0),(226,1)): # epees
        s.forme([(x-2.6,60),(x+2.6,60),(x+2.2,88),(x,92),(x-2.2,88)],'fer',2.4,lisse=False,amb=2);s.ligne([(x,61),(x,86)],R['fer'][2]);s.forme([(x-6,57),(x+6,57),(x+6,60),(x-6,60)],'or',2,lisse=False);s.forme([(x-1.5,50),(x+1.5,50),(x+1.5,57),(x-1.5,57)],'cuir',2,lisse=False);m=((xx-x)**2+(yy-48.5)**2)<6;s.pose(m,'or',s.vol(m,2.5,amb=2.4),1)
    fiole(s,245,92,'glace',6);fiole(s,260,92,'rouge',5);
    s.forme([(272,79),(298,79),(298,92),(272,92)],'brun',4,lisse=False,amb=1.8,grain=.3);s.forme(arc(285,79.5,13,8,180,360,7.9),'brun',4,lisse=False,amb=2.2,grain=.3)
    for x in(276,294): s.forme([(x-1.5,73),(x+1.5,72),(x+1.5,92),(x-1.5,92)],'or',2,lisse=False,amb=2)
    s.forme([(282,79),(288,79),(288,85),(282,85)],'or',2,lisse=False,amb=2.4);s.px([285,285],[81,82],R['noir'][0])
    return s
def etal_n(s,rg):
    comptoir(s,'bois',True,rg)
    pomme(s,172,125);pomme(s,184,126);pomme(s,178,119)
    # corne a boire
    for k in range(9):
        u=k/8;m=((xx-(204+22*u))**2+(yy-(122-1.5*u-13*u*u))**2)<(1.2+3.9*u)**2;s.pose(m,'brun',s.vol(m,4,amb=1.7+1.2*u),1)
    m=(((xx-227)/4.2)**2+((yy-104.5)/5)**2)<1;s.pose(m,'or',s.vol(m,2,amb=2.6),1);m=(((xx-228)/2.6)**2+((yy-104)/3.4)**2)<1;s.pose(m,'noir',np.full((H,W),1.),0)
    pieces(s,((246,125,4,'or'),(256,126,2,'fer'),(263,124,5,'or'),(271,126,1,'or')))
    # bobine : le fil
    s.forme([(284,108),(300,108),(300,112),(284,112)],'brun',2,lisse=False);s.forme([(284,122),(300,122),(300,126),(284,126)],'brun',2,lisse=False);s.forme([(286,112),(298,112),(299,117),(298,122),(286,122),(285,117)],'or',5,amb=2.4)
    for y in(113,115,117,119,121): s.ligne([(286,y+1),(298,y)],R['or'][2])
    s.ligne([(298,120),(305,125),(312,123),(319,127)],R['or'][5])
def grecque(f=0):
    rg=np.random.default_rng(21);s=Toile(W,H);s.a[:]=True;s.pose(yy>0,'nuit',5.6-4.2*(1-yy/100)+B[(yy-.5).astype(int)%4,(xx-.5).astype(int)%4]*.9,0)
    st=rg.random((70,2))
    for a,b in st: x,y=int(a*W),int(b*70);s.px([x],[y],R['nuit'][6] if (x+int(f))%5 else R['lin'][5])
    m=((xx-252)**2+(yy-60)**2)<13**2 if False else ((xx-205)**2+(yy-62)**2)<12**2;s.pose(m,'lin',4.6+np.where((xx-201)**2+(yy-58)**2<60,1.2,0)-np.where(((xx-209)**2+(yy-66)**2)<14,1.2,0)-np.where(((xx-202)**2+(yy-67)**2)<6,1,0),0)
    # montagnes, temple, mer
    for a,b,t,seed in((92,20,2.4,1),(99,13,1.4,2)):
        r2=np.random.default_rng(seed+30);l=a-b*np.abs(np.interp(np.arange(W),np.linspace(0,W,14),r2.random(14)));l=l-3*np.interp(np.arange(W),np.linspace(0,W,60),r2.random(60));m=yy>l[None,:];s.pose(m,'nuit',t+.8*(yy-l[None,:]<1.5),0)
    m=yy>100;s.pose(m,'mer',2+1.6*(nd.gaussian_filter(rg.random((H,W)),(.4,4))>.53)+2.4*(np.abs(xx-205+2*np.sin(yy*2+f*1.6))<(yy-98)*.55)*((yy.astype(int)+int(f))%2==0),0)
    for x in(226,): 
        for k in range(5): s.ligne([(x+k*4,84),(x+k*4,91)],R['marbre'][4])
        s.ligne([(x-2,91),(x+18,91)],R['marbre'][4]);s.ligne([(x-2,83),(x+18,83)],R['marbre'][5]);s.ligne([(x-1,82),(x+8,79),(x+17,82)],R['marbre'][4])
    # colonnes
    for x in(160,304):
        m=(np.abs(xx-x)<10)&(yy>14)&(yy<118);u=(xx-x)/10;s.pose(m,'marbre',3.6-2.1*u+np.where(((xx-x)%4)<1.1,-1.2,0),2);s.forme([(x-14,8),(x+14,8),(x+10,16),(x-10,16)],'marbre',3,lisse=False,amb=2.2)
        s.ligne([(x+3,40),(x+5,46),(x+2,51),(x+4,57)],R['marbre'][1])
    m=yy<9;s.pose(m,'marbre',np.where(yy<2,4.6,3)-.6*((xx//12)%2)*(yy>3),2)
    # tenture derriere Hermes
    m=(xx<128)&(yy>9);u=np.sin(xx*.42+np.sin(yy*.05)*1.4);s.pose(m&(xx<126-10*np.sin(yy/118*2.4)),'rouge',2.0+.95*u-.5*(yy/137),1)
    s.ligne([(0,12),(140,12)],R['or'][4]);s.ligne([(0,13),(140,13)],R['or'][2])
    # balustrade, amphores
    m=(yy>95)&(yy<101)&(xx>170)&(xx<294);s.pose(m,'marbre',4.4-.45*(yy-95),1)
    for x in range(176,292,9): s.forme([(x-1.5,101),(x+1.5,101),(x+2.6,108),(x+1.5,117),(x-1.5,117),(x-2.6,108)],'marbre',2.5,amb=1.4)
    for x,h,rr in((186,1.,9),(268,.8,8)):
        y=95;s.forme([(x-3,y),(x+3,y),(x+rr,y-14*h),(x+rr-1,y-22*h),(x+3,y-28*h),(x+3,y-34*h),(x+5,y-37*h),(x-5,y-37*h),(x-3,y-34*h),(x-3,y-28*h),(x-rr+1,y-22*h),(x-rr,y-14*h)],'terre',7,amb=1.8)
        for sx in(-1,1): s.ligne([(x+sx*4,y-34*h),(x+sx*8,y-32*h),(x+sx*8,y-25*h)],R['noir'][1]);
        q=s.c[int(y-19*h):int(y-10*h),x-rr+1:x+rr-1]
        for y0 in(-9,-22): s.ligne([(x-rr+1,y+y0*h),(x+rr-2,y+y0*h)],R['noir'][1])
        s.texte(x-6,int(y-20*h),'k.kkk.kkk.k.\nk.k.k.k.k.k.\nk.k.kkk.k.k.\nk.k.....k.k.\nkkk.kkk.kkk.' if h==1 else '...kk.......\n..kkkk.k....\n.kk.kkkk....\n...kkkk.....\n..k.k.k.....',{'k':R['noir'][1]})
    return s
def etal_g(s,rg):
    comptoir(s,'marbre',False,rg)
    for x in range(4,W,14): s.texte(x,130,'kkkkkkkkk.\nk.......k.\nk.kkkkk.k.\nk.k...k.k.\nk.kkk.k.kk',{'k':R['marbre'][1]})
    pomme(s,166,125);pomme(s,178,126);pomme(s,172,119)
    bouclier(s,210,108,17,True)
    # cratere de vin
    s.forme([(235,104),(255,104),(253,113),(248,119),(249,124),(241,124),(242,119),(237,113)],'terre',6,amb=2);s.ligne([(237,109),(253,109)],R['noir'][1]);s.forme([(233,101),(257,101),(257,104),(233,104)],'terre',2,lisse=False,amb=2.6);s.ligne([(236,102),(254,102)],R['rouge'][2])
    pieces(s,((266,125,3,'or'),(275,126,5,'fer'),(281,123,2,'or')))
    s.forme([(292,107),(308,107),(308,111),(292,111)],'brun',2,lisse=False);s.forme([(292,122),(308,122),(308,126),(292,126)],'brun',2,lisse=False);s.forme([(294,111),(306,111),(307,117),(306,122),(294,122),(293,117)],'rouge',5,amb=2.6)
    for y in(112,114,116,118,120): s.ligne([(294,y+1),(306,y)],R['rouge'][2])
    s.ligne([(306,120),(311,125),(319,124)],R['rouge'][4])

def noatun(f=0):
    """hangar a bateaux ouvert sur la mer"""
    rg=np.random.default_rng(31);s=Toile(W,H);mur_bois(s,rg);bb=B[(yy-.5).astype(int)%4,(xx-.5).astype(int)%4]
    A=(xx<150)&(yy>9)&(yy<118)
    s.pose(A,'nuit',np.clip(1.6+(yy/84)*4.6+bb*.9,1,6),0)
    au=A&(yy>58);s.pose(au,'terre',np.clip(1.8+(yy-58)/22*3.2+bb*1.1,1,6),0);tr=A&(yy>50)&(yy<=58+bb*7)&(yy>52+bb*7);s.pose(tr,'nuit',np.full((H,W),5.),0)
    for a,b in rg.random((26,2)): s.px([int(a*148)],[int(10+b*34)],R['lin'][5] if (int(a*99)+int(f))%4 else R['nuit'][6])
    for (cx_,cy,l) in((30,60,20),(118,54,24),(70,66,16),(142,66,12)):
        m=A&((((xx-cx_)/l)**2+((yy-cy)/2.2)**2)<1);s.pose(m,'terre',np.where(yy<cy,3.2,5.4),0)
    # soleil bas et fjord
    m=A&((xx-47)**2+(yy-80)**2<9**2);s.pose(m,'braise',np.full((H,W),6.)-(np.hypot(xx-47,yy-80)>7),0)
    for a0,b0,t,sd in((82,22,2.2,3),(86,12,1.2,4)):
        r2=np.random.default_rng(sd);X=np.arange(W);pr=np.interp(X,np.linspace(0,150,12),r2.random(12))*(.35+np.abs(X-52)/110);l=a0-b0*pr-3*np.interp(X,np.linspace(0,150,50),r2.random(50));m=A&(yy>l[None,:])&(yy<88);s.pose(m,'nuit',t+1.3*(yy-l[None,:]<1.4),0)
    m=A&(yy>=86);w=np.sin(yy*1.9+f*math.pi/2+np.sin(xx*.21)*1.5);s.pose(m,'mer',1.9+.03*(yy-86)+1.1*(w>.55),0)
    r=m&(np.abs(xx-47+2*np.sin(yy*1.7+f*1.6))<3+(yy-86)*.28)&((yy.astype(int)+int(f))%2==0);s.pose(r,'braise',np.where(yy<98,5,4.),0)
    # proue sculptee d'un navire a quai
    oy=[0,0,1,1][int(f)]
    s.forme([(128,60+oy),(130,44+oy),(127,33+oy),(131,24+oy),(138,20+oy),(144,24+oy),(141,30+oy),(138,36+oy),(141,48+oy),(143,62+oy)],'brun',5,amb=2.2)
    s.meche((137,17+oy),(143,14+oy),(148,15+oy),4,1,'or',3.4)
    s.forme([(127,27+oy),(133,26+oy),(139,27+oy),(136,32+oy),(128,34+oy),(120,35+oy),(121,32+oy)],'brun',3,amb=1.8)
    s.forme([(141,20+oy),(135,16+oy),(130,18+oy),(125,20+oy),(120,18.5+oy),(117,21+oy),(119,25+oy),(126,26.5+oy),(134,28+oy),(141,28+oy)],'brun',4,amb=2.7)
    s.px([121,124,127],[27+oy,27+oy,28+oy],R['lin'][6]);s.px([122,125],[32+oy,32+oy],R['lin'][6]);s.px([131,132,132],[20+oy,20+oy,21+oy],R['braise'][6]);s.px([131],[21+oy],R['braise'][3]);s.ligne([(129,18+oy),(134,18+oy)],R['or'][5]);s.px([119],[21+oy],R['brun'][0])
    s.ligne([(121,30+oy),(117,30+oy),(115,28+oy)],R['rouge'][4])
    for k in range(5): s.meche((138+.3*k,20+5*k+oy),(143,18+5*k+oy),(147-.5*k,21+5*k+oy),4,1,'rouge',3-.2*k)
    for k in range(5): s.ligne([(131+.3*k,34+5*k+oy),(137+.6*k,36+5*k+oy)],R['or'][4])
    # poutraison
    poutre(s,0,0,W,11,rg,3);poutre(s,150,8,161,118,rg,2.8);poutre(s,304,8,315,118,rg,2.6)
    # entrelacs sur le poteau
    for k in range(9): s.texte(152,16+k*11,'..k..\n.k.k.\nk.h.k\n.k.k.\n..k..',{'k':R['bois'][1],'h':R['or'][4]})
    # filet et flotteurs pendus a la poutre
    for i in range(11):
        x=166+i*13;s.ligne([(x,10),(x+7,17+3*math.sin(i)),(x+13,10)],R['fourrure'][6]);s.ligne([(x+7,17+3*math.sin(i)),(x+13,24+2*math.sin(i+1)),(x+20,17+3*math.sin(i+1))],R['fourrure'][5])
    for x,y,r_ in((180,24,'onde2'),(300,22,'onde2')): q=(xx-x)**2+(yy-y)**2<18;s.pose(q,'glace',s.vol(q,4,amb=1.8),1)
    poutre(s,163,92,303,97,rg,3.4)
    for x in(174,292): s.forme([(x-2,97),(x+2,97),(x+2,106),(x-2,102)],'fer',2,lisse=False,amb=1.6)
    bouclier(s,184,74,17,False)
    # balance de marchand
    s.forme([(228,64),(231,64),(231,91),(228,91)],'or',2,lisse=False,amb=2.4);s.forme([(222,89),(237,89),(237,92),(222,92)],'or',2,lisse=False,amb=2.2);b=[0,1,0,-1][int(f)]
    s.ligne([(213,64+b),(229,62),(246,64-b)],R['or'][5]);s.ligne([(213,65+b),(229,63),(246,65-b)],R['or'][2])
    for x,o in((213,b),(246,-b)):
        s.ligne([(x,65+o),(x-6,78+o)],R['or'][3]);s.ligne([(x,65+o),(x+6,78+o)],R['or'][3]);q=(((xx-x)/8)**2+((yy-(78+o))/5)**2<1)&(yy>78+o);s.pose(q,'or',s.vol(q,4,amb=2.2),1)
        for dx in(-3,1): q=(((xx-x-dx)/2.8)**2+((yy-(77+o))/2)**2<1);s.pose(q,'fer' if x<229 else 'braise',s.vol(q,2,amb=2.4),1)
    # coffre
    s.forme([(272,79),(298,79),(298,92),(272,92)],'brun',4,lisse=False,amb=1.8,grain=.3);s.forme(arc(285,79.5,13,8,180,360,7.9),'brun',4,lisse=False,amb=2.2,grain=.3)
    for x in(276,294): s.forme([(x-1.5,73),(x+1.5,72),(x+1.5,92),(x-1.5,92)],'or',2,lisse=False,amb=2)
    s.forme([(282,79),(288,79),(288,85),(282,85)],'or',2,lisse=False,amb=2.4);s.px([285,285],[81,82],R['noir'][0])
    # la mouette de Skadi, sur le coffre
    x,y=284,70;s.forme([(x-7,y-9),(x+1,y-12),(x+7,y-8),(x+13,y-3),(x+6,y-2),(x,y),(x-6,y-3)],'plume',5,amb=2.8);s.forme([(x-1,y-9),(x+6,y-7),(x+15,y-2),(x+4,y-4)],'fer',3,lisse=False,amb=1.8);q=(xx-x+7)**2+(yy-y+12)**2<13;s.pose(q,'plume',s.vol(q,3.6,amb=3.2),1)
    s.px([x-8],[y-13],R['noir'][0]);s.ligne([(x-14,y-11),(x-11,y-11)],R['or'][4]);s.px([x-14],[y-10],R['or'][3]);s.px([x-1,x-1,x+2,x+2],[y+1,y+2,y+1,y+2],R['or'][4])
    return s
