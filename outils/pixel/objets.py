import sys
from px import *
W,H=96,60;yy,xx=np.mgrid[0:H,0:W]+.5
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.-.47
BB=B[(yy-.5).astype(int)%4,(xx-.5).astype(int)%4]
def rond(s,x,y,rx,ry,r,ray=None,c=1,**k):
    m=((xx-x)/rx)**2+((yy-y)/ry)**2<1;s.pose(m,r,s.vol(m,ray or min(rx,ry),**k),c);return m
def fond(m,r,sol='bois',hx0=48,hy=27):
    s=Toile(W,H);s.a[:]=True;d=np.hypot((xx-hx0)/54,(yy-hy)/36);s.pose(yy>0,r,1+3.1*np.clip(1-d,0,1)+BB*.8,0)
    m=yy>47;rg=np.random.default_rng(2);g=nd.gaussian_filter(rg.random((H,W)),(.5,5));g=(g-g.mean())/g.std();s.pose(m,sol,np.where(yy<48.6,5,3.1-.09*(yy-48))+g*.45-1.2*np.clip(np.abs(xx-48)/48-.4,0,1),1);return s
def ombre(s,x,w,y=50): m=(((xx-x)/w)**2+((yy-y)/2.6)**2<1);s.c[m]=(s.c[m]*.42).astype(np.uint8)
def etin(s,L,r='or'):
    for x,y,t in L:
        c=R[r]
        if t: s.texte(x-2,y-2,'..a..\n..b..\nabcba\n..b..\n..a..' if t>1 else '.....\n..b..\n.bcb.\n..b..\n.....',{'a':c[3],'b':c[5],'c':c[6]})
        else: s.px([x],[y],c[5])
def pomme(s,x,y,r=10,r_='or'):
    m=(((xx-x+r*.36)**2+(yy-y)**2)<(r*.86)**2)|(((xx-x-r*.36)**2+(yy-y)**2)<(r*.86)**2)|(((xx-x)/(r*.75))**2+((yy-y-r*.3)/(r*.78))**2<1)
    s.pose(m,r_,s.vol(m,r,amb=2.1,force=4.6),1);s.ligne([(x-2,y-r*.75),(x,y-r*.62),(x+2,y-r*.75)],R[r_][2]);s.ligne([(x,y-r*.7),(x+1,y-r*1.25)],R['brun'][2]);s.ligne([(x+1,y-r*.7),(x+2,y-r*1.25)],R['brun'][4])
    s.forme([(x+2,y-r*1.05),(x+6,y-r*1.6),(x+12,y-r*1.45),(x+8,y-r*.95)],'verre',2.5,amb=1.8);s.ligne([(x+4,y-r*1.1),(x+9,y-r*1.35)],R['verre'][1]);s.px([x-r*.6,x-r*.6,x-r*.45],[y-r*.35,y-r*.2,y-r*.5],R[r_][6])
def pomme_n(f=0):
    s=fond(0,'bois');ombre(s,48,28);pomme(s,35,28,10);pomme(s,60,29,10);pomme(s,48,23,11)
    m=(((xx-48)/27)**2+((yy-34)/17)**2<1)&(yy>35);s.pose(m,'brun',s.vol(m,9,amb=1.9,grain=.35),1);s.forme([(20,33),(76,33),(76,37.5),(20,37.5)],'or',2.5,lisse=False,amb=2.3)
    for x in range(25,74,7): s.texte(x,40,'.k.k.\nk.k.k\n.k.k.',{'k':R['brun'][1]});s.px([x+2],[35],R['or'][1])
    etin(s,((22,14,1),(74,12,2),(84,25,0),(13,27,0),(66,7,0)));return s
def pomme_g(f=0):
    s=fond(0,'nuit','pierre',48,25)
    s.meche((0,6),(40,-3),(96,12),6,4,'brun',2.6,1);s.meche((52,4),(50,8),(48,14),3,2,'brun',3)
    for x,y,d in((12,9,-1),(24,6,1),(34,7,-1),(66,8,1),(78,12,-1),(88,13,1),(58,5,1)): s.forme([(x,y),(x+5*d,y+4),(x+7*d,y+12),(x+2*d,y+8)],'verre',3,amb=1.7);s.ligne([(x+d,y+2),(x+5*d,y+9)],R['verre'][1])
    # serpent Ladon
    P=[(86,54),(72,50),(60,53),(48,49),(34,52),(22,48),(17,38),(24,31),(30,35)]
    T=np.linspace(0,len(P)-1.001,150);m=np.zeros((H,W),bool);Q=[]
    for t in T:
        i=int(t);u=t-i;a,b,c,d=[np.array(P[min(max(j,0),len(P)-1)],float) for j in(i-1,i,i+1,i+2)];Q.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    for k,q in enumerate(Q): m|=(xx-q[0])**2+(yy-q[1])**2<(1.2+3*min(1,k/60))**2
    s.pose(m,'verre',s.vol(m,4,amb=1.7,force=4.6)+.8*((xx.astype(int)+yy.astype(int)*2)%5==0),1)
    s.forme([(26,30),(33,31),(40,36),(38,40),(30,40),(25,36)],'verre',4,amb=2.2);s.px([33],[34],R['or'][6]);s.px([34],[34],R['noir'][0]);s.ligne([(40,38),(45,39)],R['rouge'][4]);s.px([46,46],[38,40],R['rouge'][4]);s.ligne([(31,38),(38,38)],R['verre'][0])
    pomme(s,48,24,11);etin(s,((63,18,2),(32,20,1),(70,30,0),(58,38,1),(80,28,0)));return s
def source_n(f=0):
    s=fond(0,'mer','pierre');ombre(s,48,16)
    m=((xx-48)**2+(yy-34)**2<15.5**2)|((np.abs(xx-48)<4.5)&(yy>9)&(yy<24));s.pose(m,'mer',s.vol(m,14,amb=2.2,force=3.4),1)
    e=((xx-48)**2+(yy-34)**2<13.6**2)&(yy>27+1.2*np.sin(xx*.6));s.pose(e,'glace',s.vol(e,11,amb=2.1,force=3.6),0);w=e&(yy<28.8+1.2*np.sin(xx*.6));s.c[w]=R['glace'][5]
    rond(s,48,36,7.4,5.6,'lin',5,amb=2.8);rond(s,48.5,36,3.6,3.8,'bleu',3,c=0,amb=2.8);rond(s,48.5,36,1.6,1.9,'noir',2,c=0);s.px([47,46],[34,34],R['lin'][6])
    for a in((42,41,40,44),(55,41,57,44)): s.ligne([a[:2],a[2:]],R['rouge'][3])
    s.px([37,37,38,39,40],[31,33,29,27,25],R['lin'][6]);s.px([36,36],[34,36],R['glace'][6]);s.ligne([(45,12),(45,21)],R['glace'][5])
    s.forme([(42,8),(54,8),(54,12),(42,12)],'or',2,lisse=False,amb=2.4);s.forme([(44,2),(52,2),(53,8),(43,8)],'brun',3,lisse=False,amb=2.3,grain=.4)
    s.forme([(42,22),(54,22),(54,25),(42,25)],'cuir',2,lisse=False,amb=2.4);s.forme([(56,24),(60,27),(61,34),(57,37),(54,31)],'or',3,amb=2.3);s.texte(56,28,'k..\nkk.\nk.k\nk..',{'k':R['or'][1]})
    for x,y in((41,45),(53,46),(45,29),(57,31)): s.px([x],[y],R['glace'][6])
    etin(s,((24,22,2),(73,17,1),(77,36,2),(20,38,0),(30,11,0),(66,8,0)),'glace');return s
def source_g(f=0):
    s=fond(0,'mer','marbre');ombre(s,48,20)
    m=(((xx-48)/19)**2+((yy-20)/20)**2<1)&(yy>19);
    for sx in(-1,1):
        q=np.abs(np.hypot((xx-48-sx*19)/9,(yy-22)/13)-1)<.2;q&=(sx*(xx-48)>14);s.pose(q,'fer',s.vol(q,2.4,amb=2.4),1)
    s.pose(m,'fer',s.vol(m,13,amb=1.8,force=4.8),1);s.forme([(43,39),(53,39),(51,44),(58,48),(58,51),(38,51),(38,48),(45,44)],'fer',4,lisse=False,amb=2)
    e=(((xx-48)/19)**2+((yy-19)/4)**2<1);s.pose(e,'fer',np.full((H,W),5.),1);e=(((xx-48)/17)**2+((yy-19)/3)**2<1);s.pose(e,'glace',2.8+1.4*np.sin(xx*.8+yy*2)+(xx<46),0)
    s.ligne([(31,27),(38,29),(48,30),(58,29),(65,27)],R['or'][4]);s.ligne([(32,28),(38,30),(48,31),(58,30),(64,28)],R['or'][2])
    s.texte(40,32,'k..k.k.k..k\n.k.k.k.k.k.\n..kkkkkkk..\n....kkk....\n.....k.....',{'k':R['fer'][1]})
    # feuille d'or orphique qui flotte
    s.forme([(39,4),(58,2),(60,12),(41,14)],'or',5,lisse=False,amb=3);
    for y in(6,8,10): s.ligne([(43,y+.8),(56,y-.4)],R['or'][2])
    etin(s,((25,12,1),(72,13,2),(81,30,0),(16,28,1),(66,8,0),(33,15,0)),'glace');return s
def bouclier_n(f=0):
    s=fond(0,'braise','bois');s.pose((yy<47),'rouge',1+2.6*np.clip(1-np.hypot((xx-48)/50,(yy-27)/34),0,1)+BB*.8,0)
    for k in range(16): u=k*math.pi/8;s.ligne([(48+27*math.cos(u),27+27*math.sin(u)),(48+(33+3*(k%2))*math.cos(u),27+(33+3*(k%2))*math.sin(u))],R['braise'][4 if k%2 else 3])
    ombre(s,48,22);rond(s,48,27,25,25,'fer',4,amb=2,force=4.6);m=(xx-48)**2+(yy-27)**2<21.5**2;a=np.arctan2(yy-27,xx-48);v=s.vol(m,20,amb=1.7,force=3.6);q=np.floor((a+math.pi)/(math.pi/4)+.25*np.sin(np.hypot(xx-48,yy-27)*.25))%2==0
    s.pose(m,'noir',v,1);s.pose(m&q,'or',v+.2,0);s.pose(m&~q,'rouge',v+.3,0);e=nd.binary_dilation(m&q)&m&~q;s.c[e]=R['noir'][0]
    for k in range(8): u=k*math.pi/4+.39;rond(s,48+18.5*math.cos(u),27+18.5*math.sin(u),1.7,1.7,'fer',2,amb=3)
    m=np.abs(np.hypot(xx-48,yy-27)-12)<1.3;s.pose(m,'fer',s.vol(m,2,amb=2.4),1);rond(s,48,27,7.5,7.5,'fer',7,amb=1.9,force=4.9);rond(s,48,27,2.5,2.5,'or',2.5,amb=2.6)
    etin(s,((17,12,2),(80,14,1),(83,38,2),(12,34,0),(72,6,0)),'or');return s
def bouclier_g(f=0):
    s=fond(0,'bleu','marbre');ombre(s,48,22)
    rond(s,48,27,25,25,'or',4,amb=1.9,force=4.6)
    for k in range(20): 
        u=k*math.pi/10;s.px([48+22.6*math.cos(u)],[27+22.6*math.sin(u)],R['or'][1])
    rond(s,48,27,20.5,20.5,'bronze',20,amb=1.5,force=4.6)
    # gorgoneion
    for k in range(13):
        u=math.pi*(1.02+.96*k/12)+(.0);x0,y0=48+7*math.cos(u),25+6*math.sin(u);d=1 if k%2 else -1;x2,y2=48+(16+k%3)*math.cos(u+.1*d),26+(15+k%2)*math.sin(u+.1*d);s.meche((x0,y0),((x0+x2)/2+d*3,(y0+y2)/2),(x2,y2),3.4,2.4,'verre',2.8);s.px([x2],[y2],R['or'][6])
    for sx in(-1,1):
        for k in range(3): s.meche((48+sx*8,27+3*k),(48+sx*13,28+4*k),(48+sx*(15-3*k),34+3.5*k),3.2,2.2,'verre',2.5);
    s.forme([(39.5,22),(48,18.5),(56.5,22),(57,31),(53,38),(48,40),(43,38),(39,31)],'peau',8,amb=2.4)
    s.texte(40,24,'.kkk.......kkk..\nkkkkkk...kkkkkk.\n.kwIIwk.kwIIwk..\n..kwwk.f.kwwk...\n...kk..fb.kk....\n.......fb.......\n......afba......\n...kkkkkkkkkk...\n..kwRwwwwwwRwk..\n...kkRrrrrRkk...\n.....kRRRRk.....\n......krrk......',{'k':R['noir'][0],'w':R['lin'][6],'I':R['braise'][3],'f':R['peau'][6],'b':R['peau'][2],'a':R['peau'][1],'R':R['rouge'][3],'r':R['rouge'][4]})
    etin(s,((18,10,1),(79,10,2),(84,33,0),(13,30,2),(70,5,0)),'or');return s
def eclair(s,P,r='glace'):
    for d,c in((1.6,R[r][3]),(0,R[r][6])):
        for e in((-1,0),(1,0),(0,1),(0,-1)) if d else ((0,0),): s.ligne([(x+e[0],y+e[1]) for x,y in P],c)
def marteau_n(f=0):
    s=fond(0,'mer','pierre',48,24);eclair(s,[(0,4),(10,9),(8,14),(20,18),(17,23),(25,26)]);eclair(s,[(95,0),(84,8),(87,13),(75,17),(78,22),(70,25)]);eclair(s,[(50,0),(46,3),(51,6)])
    ombre(s,48,14)
    s.forme([(44,34),(52,34),(51.5,52),(44.5,52)],'cuir',4,lisse=False,amb=2.2)
    for y in(37,41,45,49): s.ligne([(45,y+1.5),(51,y-.5)],R['cuir'][1]);s.ligne([(45,y+.5),(51,y-1.5)],R['cuir'][6])
    rond(s,48,54,4.2,4,'or',4,amb=2.3);rond(s,48,54.5,1.5,1.5,'noir',2,c=0)
    s.forme([(42,31),(54,31),(55,36),(41,36)],'or',3,lisse=False,amb=2.3)
    s.forme([(24,14),(30,9),(66,9),(72,14),(72,27),(66,32),(54,32),(48,34.5),(42,32),(30,32),(24,27)],'fer',7,lisse=False,amb=1.8,force=4.7,grain=.3)
    for x in(33,63): s.forme([(x-2.5,8),(x+2.5,8),(x+2.5,33),(x-2.5,33)],'or',2.4,lisse=False,amb=2.3);s.px([x]*5,[12,16,20,24,28],R['or'][1])
    g=R['glace'];s.texte(39,12,'.........a........\n....aa..aba..aa...\n...abbaabcbaabba..\n..abaabbcacbbaaba.\n.aba..abca.acba.ab\n.ab..abca...acba.a\n.aba.acba...abca.a\n..abaabcba.abcbaab\n...abbcabcbcbacbba\n....abaabcbaaba...\n.....a..aba..a....\n.........a........',{'a':g[2],'b':g[4],'c':g[6]})
    s.px([27,28,29],[14,13,12],R['fer'][6]);etin(s,((14,30,2),(82,31,2),(36,44,0),(62,42,1),(6,40,0),(90,20,0)),'glace');return s
def marteau_g(f=0):
    s=fond(0,'rouge','pierre',56,30);ombre(s,50,34,54)
    # enclume
    s.forme([(16,34),(28,32),(82,32),(82,39),(66,41),(62,48),(70,55),(34,55),(42,48),(38,41),(26,39)],'fer',5,lisse=False,amb=1.5,force=4.4,grain=.3);s.ligne([(28,33),(81,33)],R['fer'][6])
    # lame rougie
    s.forme([(44,28),(78,28),(86,30.5),(78,33),(44,33)],'braise',2.6,lisse=False,amb=3,force=3)
    # marteau d'Hephaistos, leve
    s.forme([(12,3),(16,0),(45,19),(42,24)],'brun',3,lisse=False,amb=2.4);
    for k in range(4): s.ligne([(17+6*k,4+4*k),(15+6*k,7+4*k)],R['or'][4])
    s.forme([(39,20),(51,3),(64,12),(53,29)],'bronze',7,lisse=False,amb=1.8,force=4.7)
    s.forme([(42.5,24),(38,20.5),(41,16),(46,19)],'or',2.4,lisse=False,amb=2.5);s.forme([(48,6),(52,1),(66,11),(62,16)],'or',2.6,lisse=False,amb=2.4)
    s.texte(47,13,'..k...\n.kkk..\nk.k.k.\n..k..k\n.k.kk.\n..k...',{'k':R['bronze'][1]})
    rg=np.random.default_rng(4)
    for k in range(26): u=-math.pi*rg.random();d=6+20*rg.random();x,y=62+d*math.cos(u)*1.2,29+d*math.sin(u)*.9;s.px([x,x+math.cos(u)],[y,y+math.sin(u)],R['braise'][3+k%4])
    etin(s,((72,16,2),(84,22,1),(30,26,1)),'braise');return s
def corne(s,x0,y0,x1,y1,w,cour,r='brun',n=60):
    m=np.zeros((H,W),bool);t=np.zeros((H,W))
    for k in range(n):
        u=k/(n-1);x=x0+(x1-x0)*u+cour*math.sin(u*math.pi)*.55;y=y0+(y1-y0)*u+cour*math.sin(u*math.pi);q=(xx-x)**2+(yy-y)**2<(1+w*u**.8)**2;m|=q
    s.pose(m,r,s.vol(m,w,amb=2.1,force=4.4)+.5*np.sin(np.hypot(xx-x1,yy-y1)*1.1),1);return m
def hydromel_n(f=0):
    s=fond(0,'cuir','bois',50,24);ombre(s,48,26)
    P=[(16,46),(26,49),(38,47),(48,41),(56,32),(62,21),(65,13)];m=np.zeros((H,W),bool);n=len(P);Q=[]
    for t in np.linspace(0,n-1.001,140):
        i=int(t);u=t-i;a,b,c,d=[np.array(P[min(max(j,0),n-1)],float) for j in(i-1,i,i+1,i+2)];Q.append((t/(n-1),.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)))
    for u,q in Q: m|=(xx-q[0])**2+(yy-q[1])**2<(1+9.6*u**.9)**2
    m&=(yy-13)>-.28*(xx-65)-2;s.pose(m,'fourrure',s.vol(m,9,amb=2.2,force=4.6,grain=.25),1)
    for u0 in(.33,.62):
        j=int(u0*139);q=Q[j][1];d=Q[j+3][1]-Q[j-3][1];d/=np.hypot(*d);v=np.abs((xx-q[0])*d[0]+(yy-q[1])*d[1])<1.9;z=v&nd.binary_dilation(m)&((xx-q[0])**2+(yy-q[1])**2<160);s.pose(z,'or',s.vol(z,2,amb=2.6)-.09*(yy-q[1]),1)
    e=(((xx-66)*.96+(yy-11)*-.26)/12.4)**2+(((xx-66)*.26+(yy-11)*.96)/4.6)**2;s.pose(e<1,'or',np.where(xx<66,5,3.4),1);s.pose(e<.72,'or',np.where(yy<11,1.6,2.4),0)
    for x,y,r in((59,11,3),(64,9,3.6),(69,8.4,3.4),(74,8.6,2.8),(67,12,3),(72,11,3),(62,13,2.4)): rond(s,x,y,r,r*.86,'lin',3,amb=3.2,c=0)
    s.ligne([(56,14),(56,19)],R['or'][5]);s.px([56,55,57],[20,20,20],R['or'][6]);s.px([57],[14],R['lin'][5])
    rond(s,16,46,3,3,'or',3,amb=2.6)
    # pied de laiton
    s.forme([(40,46),(45,45),(50,54),(46,54)],'or',2,lisse=False,amb=2.4);s.forme([(34,47),(38,48),(33,55),(29,55)],'or',2,lisse=False,amb=2.4)
    s.texte(46,30,'k...k\nkk.kk\nk.k.k\nk...k\nk...k',{'k':R['fourrure'][1]})
    etin(s,((80,22,1),(28,16,2),(40,9,0),(86,8,0),(20,30,0)));return s
def hydromel_g(f=0):
    s=fond(0,'nuit','marbre',48,24);ombre(s,48,18)
    for sx in(-1,1):
        for k in range(6): u=math.radians(-62+17*k);l=23*(1-.09*k);x=48+sx*13;s.meche((x,28),(x+sx*math.cos(u)*l*.5+sx*2,28+math.sin(u)*l*.5-3),(x+sx*math.cos(u)*l,28+math.sin(u)*l),5.2,1.6,'plume',3.4-.25*k)
        for k in range(4): u=math.radians(-52+17*k);l=12*(1-.09*k);x=48+sx*13;s.meche((x,28),(x+sx*math.cos(u)*l*.5,28+math.sin(u)*l*.5-1),(x+sx*math.cos(u)*l,28+math.sin(u)*l),4.4,1.6,'plume',4.2-.25*k)
    m=(((xx-48)/17)**2+((yy-19)/21)**2<1)&(yy>18);s.pose(m,'or',s.vol(m,12,amb=1.7,force=4.9),1);s.forme([(44,39),(52,39),(50.5,45),(58,49),(58,52),(38,52),(38,49),(45.5,45)],'or',4,lisse=False,amb=2);rond(s,48,42,4.2,2.6,'or',3,amb=2.6)
    e=(((xx-48)/17)**2+((yy-18)/4)**2<1);s.pose(e,'or',np.full((H,W),5.),1);e=(((xx-48)/15)**2+((yy-18)/3)**2<1);s.pose(e,'glace',3+1.4*np.sin(xx*.9+yy*2),0)
    s.texte(40,25,'....kk..........\n...kkkkk........\n..kk.kkkk....k..\n.....kkkkkkkkkk.\n......kkkkkkk.k.\n.....kk...k.kk..\n....k.....k...k.\n.....k...k...k..',{'k':R['or'][1]})
    for x,y in((40,12),(47,8),(54,11),(60,13),(36,14)): s.px([x,x],[y,y+1],R['glace'][5])
    etin(s,((22,44,1),(74,42,2),(48,4,1),(12,10,0),(84,12,0)),'glace');return s
def bobine(s,x,y,r):
    s.forme([(x-13,y+14),(x+13,y+14),(x+13,y+19),(x-13,y+19)],'brun',2.6,lisse=False,amb=2.2,grain=.3);s.forme([(x-10,y-12),(x+10,y-12),(x+12,y),(x+10,y+13),(x-10,y+13),(x-12,y)],r,10,amb=1.9,force=4.6)
    for k in range(-11,13,2): w=11-abs(k)*.1;s.ligne([(x-w,y+k+1),(x+w,y+k-1)],R[r][2] if k%4 else R[r][1]);s.ligne([(x-w+1,y+k),(x-w+8,y+k-1)],R[r][6])
    s.forme([(x-13,y-18),(x+13,y-18),(x+13,y-13),(x-13,y-13)],'brun',2.6,lisse=False,amb=2.4,grain=.3)
def ciseaux(s,x,y,r='fer'):
    s.meche((x,y+16),(x-3,y+4),(x+7,y-14),5,1.4,r,3.3);s.meche((x+12,y+16),(x+15,y+4),(x+5,y-14),5,1.4,r,2.7)
    m=np.abs(np.hypot((xx-x-6),(yy-y-17))-7)<1.5;m&=yy>y+15;s.pose(m,r,s.vol(m,2,amb=2.6),1)
def fil_n(f=0):
    s=fond(0,'nuit','bois',44,26);ombre(s,38,18,53);ombre(s,70,12,52);bobine(s,38,32,'or');ciseaux(s,64,27)
    P=[(49,40),(56,46),(60,38),(64,30),(70,33),(76,28),(84,30),(95,20)]
    for a,b in zip(P,P[1:]): s.ligne([(a[0],a[1]+1),(b[0],b[1]+1)],R['or'][2]);s.ligne([a,b],R['or'][5])
    s.texte(33,13,'k.k.k\nkkk.k\n..kkk',{'k':R['brun'][1]});etin(s,((20,14,2),(60,10,1),(82,12,2),(12,30,0),(54,22,0),(90,40,0)));return s
def fil_g(f=0):
    s=fond(0,'rouge','marbre',46,26);ombre(s,34,14,53);ombre(s,66,16,52)
    # fuseau
    s.forme([(32.5,2),(35.5,2),(36,56),(32,56)],'brun',2,lisse=False,amb=2.6);m=(((xx-34)/9.5)**2+((yy-26)/14)**2<1);s.pose(m,'rouge',s.vol(m,9,amb=2.2,force=4.8),1)
    for k in range(-12,13,2): w=9*math.sqrt(max(0,1-(k/14)**2));s.ligne([(34-w,26+k+1),(34+w,26+k-2)],R['rouge'][2 if k%4 else 1])
    rond(s,34,45,11,3.6,'marbre',3,amb=2.6);rond(s,34,2.5,2.4,2.4,'or',2,amb=2.6);ciseaux(s,60,27,'bronze')
    P=[(42,30),(50,38),(56,30),(62,34),(68,26),(76,30),(84,24),(95,30)]
    for a,b in zip(P,P[1:]): s.ligne([(a[0],a[1]+1),(b[0],b[1]+1)],R['rouge'][2]);s.ligne([a,b],R['rouge'][5])
    etin(s,((18,14,1),(52,10,2),(84,12,1),(12,34,0),(90,42,0)));return s
OBJ={'pomme':(pomme_n,pomme_g),'source':(source_n,source_g),'bouclier':(bouclier_n,bouclier_g),'marteau':(marteau_n,marteau_g),'hydromel':(hydromel_n,hydromel_g),'fil':(fil_n,fil_g)}
if __name__=='__main__':
    S=Image.new('RGB',(3*390,4*250),'#111')
    for k,(n,v) in enumerate(OBJ.items()):
        for j in(0,1): S.paste(v[j]().vue(4),(k%3*390,(k//3*2+j)*250))
    S.save('objets.png')
