"""les six objets de l'etal, version egyptienne (96x60)"""
from base_eg import *
import objets as O
from objets import fond,ombre,etin,W,H,yy,xx,BB
P=R['cuivre'];OR=R['or'];TU=R['turq']
def rayons(s,x,y,a,b,n,r='or',c=(3,5),d0=0):
    for k in range(n): u=d0+k*2*math.pi/n;s.ligne([(x+a*math.cos(u),y+a*math.sin(u)),(x+(b+3*(k%2))*math.cos(u),y+(b+3*(k%2))*math.sin(u))],R[r][c[k%2]])
def sol(s):
    """bord du sol : filet d'or et petite frise"""
    q=(yy>49.5)&(yy<50.5);s.c[q]=OR[3]
    for i,x in enumerate(range(2,W,8)): s.texte(x,53,'..a..\n.aba.\n..a..',{'a':R['turq'][2] if i%2 else R['corna'][2],'b':OR[4]})
def feuille(s,x,y,x2,y2,w,sg=1,r='verre',base=3):
    dx,dy=x2-x,y2-y;l=math.hypot(dx,dy);n=(-dy/l,dx/l);f=lambda t,e:(x+dx*t+n[0]*e*w,y+dy*t+n[1]*e*w)
    m=s.forme([f(0,0),f(.3,.85),f(.62,.8),f(1,0),f(.62,-.8),f(.3,-.85)],r,3.5,amb=base-1,force=3.6);s.ligne([f(.05,0),f(.9,0)],R[r][1]);return m
def ished(f=0):
    s=fond(0,'lapisn','gres',50,24);sol(s);ombre(s,48,26,51)
    # rameau du perseas sacre
    s.meche((-2,2),(30,-2),(60,5),6,4,'brun',2.8);s.meche((58,5),(76,7),(97,-1),4.4,3,'brun',2.4);s.meche((44,3),(47,8),(48,13),2.6,2,'brun',3)
    for a in((8,4,1,17),(20,2,24,15),(30,2,20,17),(66,7,60,19),(76,5,83,17),(90,3,92,17),(70,6,75,20)): feuille(s,*a,3.2,base=2.6)
    # la feuille ou Thot ecrit le nom : cartouche de lumiere
    feuille(s,82,6,72,34,7.6,base=3)
    s.texte(72,13,'...kkk.\n..k...k\n..k.a.k\n..kaaak\n..k.a.k\n.k....k\n.k.aa.k\n.kaaa.k\n.k..a.k\n.k....k\nk..aa.k\nk.a..ak\nk..aa.k\nk....k.\n.kkkk..\nkkkkkk.',{'k':OR[5],'a':OR[6]})
    # fruits d'or
    for x,y,r in((33,30,9.4),(57,31,8.6),(45,23,10.4)):
        m=((xx-x)/r)**2+((yy-y)/(r*1.02))**2<1;m|=(np.abs(xx-x)<1.6)&(yy>y+r-1)&(yy<y+r+1.4);s.pose(m,'or',s.vol(m,r,amb=2,force=4.7),1)
        s.texte(int(x)-3,int(y-r-1),'k.k.k.k\n.kkkkk.\n..kkk..',{'k':R['verre'][2]});s.px([x-2,x,x+2],[y-r]*3,R['verre'][4]);s.px([x-r*.5,x-r*.5,x-r*.36],[y-r*.35,y-r*.2,y-r*.5],OR[6])
        s.ligne([(x+r*.35,y+r*.2),(x+r*.1,y+r*.75)],OR[2])
    # coupe de faience aux lotus
    m=(((xx-45)/25)**2+((yy-34)/14)**2<1)&(yy>35);s.pose(m,'turq',s.vol(m,9,amb=1.7,force=4.4),1);s.forme([(38,46),(52,46),(55,51),(35,51)],'turq',3,lisse=False,amb=2);s.forme([(18.5,33),(71.5,33),(71.5,36.6),(18.5,36.6)],'turq',2.4,lisse=False,amb=2.8)
    for x in(27,36,45,54): s.texte(x-2,38,'k.k.k\n.kkk.\n.kkk.\n..k..\n..k..',{'k':TU[0]})
    s.ligne([(20,34),(70,34)],TU[6]);etin(s,((14,24,2),(62,16,1),(86,30,1),(8,38,0),(90,40,0),(28,12,0)));return s
def eau_nout(f=0):
    s=fond(0,'nuit','gres',40,24);sol(s)
    for x,y in((6,8),(14,16),(24,5),(36,10),(10,28),(48,4),(20,36),(30,20)): s.px([x],[y],R['lin'][6]);
    for x,y in((8,20),(28,14)): s.texte(x-2,y-2,'..a..\naaaaa\n.aaa.\n.a.a.',{'a':OR[4]})
    # le sycomore
    s.forme([(76,14),(88,14),(88,34),(94,52),(72,52),(78,36)],'brun',7,amb=1.8,grain=.35);s.ligne([(82,30),(81,42),(78,50)],R['brun'][1]);s.ligne([(86,32),(88,46)],R['brun'][1])
    rg=np.random.default_rng(8)
    for x,y,r in((93,14,10),(72,6,10),(84,3,11),(62,10,7),(80,17,11),(92,25,7),(70,17,8)):
        m=np.zeros((H,W),bool)
        for k in range(14): u=k*2*math.pi/14;m|=(xx-x-r*.72*math.cos(u))**2+(yy-y-r*.66*math.sin(u))**2<(r*.34)**2
        m|=((xx-x)/r)**2+((yy-y)/(r*.9))**2<.9;s.pose(m,'verre',s.vol(m,r*.8,amb=1.5,force=3.6,grain=.9),1)
    for x,y in((66,18),(75,24),(90,30),(60,12),(73,10),(86,12),(94,18)): O.rond(s,x,y,2,2,'corna',2,amb=2.8)
    # les bras de la deesse sortent du feuillage
    s.forme(capsule((76,24),(61,15),3.6,2.7),'cuivre',4,amb=2.5);s.forme([(66,14.6),(70.4,17),(67.6,22.6),(63.4,20)],'or',3,lisse=False,amb=2.5);s.ligne([(68.4,16.2),(65.8,21.4)],TU[4])
    # vase hes incline
    c_,q_=math.cos(math.radians(-52)),math.sin(math.radians(-52));X=lambda a,b:(51+a*c_-b*q_,17+a*q_+b*c_)
    s.forme([X(a,b) for a,b in((-3,-13),(3,-13),(2.4,-9.5),(5.8,-5),(5.4,0),(3,8),(3.6,12),(-3.6,12),(-3,8),(-5.4,0),(-5.8,-5),(-2.4,-9.5))],'or',5,amb=2.1,force=4.8)
    s.ligne([X(-5,-1),X(5,-1)],TU[4]);s.ligne([X(-5,1),X(5,1)],R['corna'][3]);s.ligne([X(-4,3),X(4,3)],TU[4])
    s.forme(capsule((79,32),(64,29),3.6,2.7),'cuivre',4,amb=2.1);s.forme([(68.6,26.4),(73,27.4),(71.6,33.4),(67.4,32.4)],'or',3,lisse=False,amb=2.4);s.ligne([(71,27.4),(69.6,33)],TU[4])
    s.forme(capsule((64,29),(59,25),2.6,2),'cuivre',3,amb=2.8)
    for k in range(3): s.forme(capsule((61-1.2*k,14.6+2.6*k),(56-1.*k,16.6+2.6*k),1.5,1.3),'cuivre',2,amb=3)
    # l'eau : filet et lignes brisees
    x0,y0=X(0,-13)
    m=np.zeros((H,W),bool)
    for t in np.linspace(0,1,40): x=x0-9*t+2*t*t;y=y0+1+(40-y0)*t*t+3*t;m|=(xx-x)**2+(yy-y)**2<(1.8+1.3*t)**2
    s.pose(m,'glace',s.vol(m,3,amb=3,force=3)+.8*np.sin(yy*1.4+xx),1)
    # coupe d'albatre
    cx=int(x0-7);ombre(s,cx,17,51)
    m=(((xx-cx)/15)**2+((yy-39)/11)**2<1)&(yy>39);s.pose(m,'albatre',s.vol(m,8,amb=2.1,force=4.4),1);s.forme([(cx-5,48),(cx+5,48),(cx+7,51.4),(cx-7,51.4)],'albatre',2,lisse=False,amb=2.4)
    e=((xx-cx)/15)**2+((yy-39)/3.4)**2<1;s.pose(e,'albatre',np.full((H,W),5.4),1);e=((xx-cx)/13)**2+((yy-39)/2.3)**2<1;s.pose(e,'glace',3.4+1.5*np.sin(np.hypot((xx-cx)/4,yy-39)*2.6),0)
    s.texte(cx-6,43,'.k..k..k..k.\nk.kk.kk.kk.k',{'k':R['albatre'][2]})
    for dx,dy in((-9,-5),(8,-6),(-5,-9),(11,-2),(5,-10)): s.px([cx+dx],[39+dy],R['glace'][6]);s.px([cx+dx],[40+dy],R['glace'][4])
    etin(s,((12,40,1),(44,34,1),(40,27,0)),'glace');return s
def neith(f=0):
    s=fond(0,'corna','gres',48,26);s.pose(yy<47,'corna',1+2.0*np.clip(1-np.hypot((xx-48)/50,(yy-27)/34),0,1)+BB*.7,0);rayons(s,48,27,26,34,16);q=s.c[:47].copy();s2=fond(0,'corna','gres',48,26);s2.c[:47]=q;s=s2;sol(s);ombre(s,48,24,52)
    def fleche(x1,y1,x2,y2):
        d=np.array([x2-x1,y2-y1],float);l=np.hypot(*d);d/=l;n=np.array([-d[1],d[0]]);p=lambda a,b:tuple(np.array([x1,y1])+d*a+n*b)
        s.forme([p(0,-.9),p(l-4,-.9),p(l-4,.9),p(0,.9)],'papyrus',2,lisse=False,amb=2.8)
        s.forme([p(l-5,-1.4),p(l-7,-4.4),p(l+4,0),p(l-7,4.4),p(l-5,1.4)],'bronze',3,lisse=False,amb=2.7,force=4.4)
        for sg in(-1,1): s.forme([p(1,sg*.8),p(-2,sg*4),p(7,sg*4),p(10,sg*.8)],'turq' if sg<0 else 'corna',2,lisse=False,amb=2.6)
    # deux fleches croisees derriere
    fleche(19,51,79,5);fleche(77,51,17,5)
    # bouclier de peau, haut arrondi
    q=lambda e:[(30+e,52-e),(29+e,30),(31+e,16+e*.4),(38+e*.5,6+e),(48,3+e),(58-e*.5,6+e),(65-e,16+e*.4),(67-e,30),(66-e,52-e)]
    def boucl(e): 
        P_=q(e);return s.masque([P_[0],P_[0]]+P_[1:-1]+[P_[-1],P_[-1]])
    m=boucl(0);s.pose(m,'or',s.vol(m,4,amb=2,force=4.6),1);m=boucl(3.2);s.pose(m,'albatre',s.vol(m,14,amb=3,force=3),1)
    z=nd.gaussian_filter(np.random.default_rng(17).random((H,W)),3.6);z=(z-z.mean())/z.std();t=m&(z>.62);s.pose(t,'cuir',s.vol(m,14,amb=1.4,force=3),0)
    # embleme : ecusson de Neith et arc double
    O.rond(s,48,27,12.6,12.6,'or',3,amb=2.3);O.rond(s,48,27,10.2,10.2,'lapis',10,amb=1.7,force=4)
    for a,b in(((41,34),(55,20)),((55,34),(41,20))):
        s.ligne([(a[0]+1,a[1]),(b[0]+1,b[1])],R['lapis'][0]);s.ligne([a,b],OR[5])
        d=1 if b[0]>a[0] else -1;s.px([b[0],b[0]-d,b[0],b[0]-2*d,b[0]],[b[1],b[1],b[1]+1,b[1],b[1]+2],OR[6]);s.px([a[0]-d,a[0],a[0]-d,a[0]+d],[a[1],a[1]+1,a[1]-1,a[1]+1],R['corna'][5])
    O.rond(s,48,27,3.2,4.6,'corna',3,amb=2.6);s.ligne([(48,24),(48,30)],OR[5])
    for x in(37,48,59): O.rond(s,x,46,1.6,1.6,'or',2,amb=2.8)
    etin(s,((12,22,2),(84,22,1),(88,38,0),(8,38,0),(28,6,0),(70,8,1)));return s
def ptah(f=0):
    s=fond(0,'lapisn','gres',52,28);s.pose(yy<47,'bronze',1+1.9*np.clip(1-np.hypot((xx-54)/50,(yy-28)/34),0,1)+BB*.7,0);sol(s);ombre(s,54,36,52)
    # bloc de calcaire a demi grave
    s.forme([(10,34),(76,34),(76,52),(10,52)],'albatre',6,lisse=False,amb=2.1,force=3.4,grain=.25);s.forme([(10,34),(18,28.4),(84,28.4),(76,34)],'albatre',9,lisse=False,amb=4.4,cont=1);s.forme([(76,34),(84,28.4),(84,47),(76,52)],'albatre',9,lisse=False,amb=1.2,force=1.6)
    s.ligne([(12,36),(74,36)],R['albatre'][2]);s.ligne([(12,50),(74,50)],R['albatre'][2])
    for x,n in((15,'djed'),(24,'was'),(56,'nfr')):
        for d,c in(((1,1),R['albatre'][6]),((0,0),R['albatre'][1])): s.texte(x+d[0],39+d[1],S[n],{'k':c})
    s.texte(64,40,'.kkkkk.\nk.....k\nk.kkk..\nk.k....\nkkk....',{'k':R['albatre'][3]})
    q=(xx>33)&(xx<50)&(yy>37)&(yy<50);s.pose(q,'lapisn',2.2+BB*.6,1)
    s.texte(35,37,'''
....kkkkk....
...kabbbak...
...kbk.kbk...
...kabkbak...
....kabak....
.kkkkkbkkkkk.
kabbbbcbbbbak
.kkkkkbkkkkk.
.....kbk.....
.....kbk.....
....kabak....
....kkkkk....''',{'k':R['turq'][1],'a':TU[4],'b':TU[5],'c':TU[6]})
    s.c=np.clip(s.c+(np.clip(1-np.hypot((xx-41.5)/15,(yy-43)/11),0,1)[...,None]*np.array((20,90,84))),0,255).astype(np.uint8)
    # herminette de cuivre : manche coude, lame ligaturee
    s.forme([(26,2),(33,-1),(42,3),(60,13),(78,21),(93,25),(92.6,30),(77,26.4),(57,19),(40,10),(31,9),(26,7)],'brun',5,amb=2.5,force=4.6,grain=.3);s.ligne([(40,4),(60,14),(78,22),(90,25)],R['brun'][6])
    s.forme([(21,-2),(26.6,-2),(27.4,9),(25,22),(26,31.6),(18.6,31.6),(19.4,20),(19.6,8)],'bronze',4,lisse=False,amb=2.5,force=4.8);s.ligne([(21.4,2),(21.4,24)],R['bronze'][6]);s.ligne([(19,31),(25.6,31)],R['lin'][6])
    for k in range(4): s.forme([(18.6,2+2.4*k),(34,1.4+2.6*k),(34,3+2.6*k),(18.6,3.6+2.4*k)],'papyrus',1.5,lisse=False,amb=2.6+.5*(k%2))
    s.forme([(66,14.6),(71.4,17),(69.6,24.6),(64.4,22.4)],'or',3,lisse=False,amb=2.4);s.ligne([(69,16),(67,23.4)],TU[4])
    s.forme([(88,23),(94,24.4),(94,31),(87.6,29.4)],'or',3,lisse=False,amb=2.4)
    # eclats
    rg=np.random.default_rng(4)
    for k in range(26): u=-math.pi*(.02+.9*rg.random());d=6+15*rg.random();x,y=24+d*math.cos(u)*1.3,31+d*math.sin(u)*.8;s.px([x,x+math.cos(u)],[y,y+math.sin(u)],R['braise'][3+k%4])
    s.forme([(44,20),(47,18.6),(48,21.6),(45,23)],'albatre',2,lisse=False,amb=3);s.forme([(9,17),(12,15.6),(12.6,19),(10,20)],'albatre',2,lisse=False,amb=3)
    etin(s,((8,8,2),(54,6,1),(84,10,1),(90,42,0),(34,24,1),(74,4,0)),'or');return s
def biere(f=0):
    s=fond(0,'corna','gres',48,24);s.pose(yy<47,'lapis',1+2.2*np.clip(1-np.hypot((xx-48)/50,(yy-25)/34),0,1)+BB*.7,0);sol(s)
    # disque et cornes de vache derriere le col
    O.rond(s,48,8.6,8,7.6,'or',8,amb=2.5,force=4.4)
    for sx in(-1,1): s.meche((48+sx*6,17),(48+sx*21,14),(48+sx*15,-1),5.4,1.4,'albatre',4.2-(.8 if sx>0 else 0))
    ombre(s,48,22,52)
    m=s.forme([(41,17),(55,17),(56,22),(63,29),(65,37),(61,46),(54,52),(42,52),(35,46),(31,37),(33,29),(40,22)],'biere',13,amb=1.8,force=4.7)
    # bandes bleues
    for y0,y1,r in((22,24,'lapis'),(45,47,'lapis'),(48,49.4,'turq')): q=m&(yy>y0)&(yy<y1);s.pose(q,r,s.vol(m,13,amb=2.4,force=4),0)
    # col et mousse rouge
    s.forme([(39,13),(57,13),(56,18.4),(40,18.4)],'biere',3,lisse=False,amb=2.4)
    for x,y,r in((40.5,14.6,2.4),(45,14.4,2.4),(51,14.4,2.4),(55.5,14.6,2.4)): O.rond(s,x,y,r,r*.86,'albatre',3,amb=3.2,c=1);
    for x,y,r in((41,14.4,2),(45,14.2,2),(48,14.2,2),(51,14.2,2),(55,14.4,2)): O.rond(s,x,y,r,r*.8,'albatre',3,amb=3.6,c=0)
    s.forme([(57,13),(60,15),(60.4,24),(58.6,27),(57,24)],'corna',2,amb=2.8);s.forme([(38,14),(36.4,17),(36.6,22),(38.6,21)],'albatre',2,amb=3.4)
    # visage d'Hathor : perruque, oreilles de vache
    for sx in(-1,1):
        s.meche((48+sx*3,25),(48+sx*11,27),(48+sx*9,43),5.2,3.4,'lapis',3-(.8 if sx>0 else 0));s.ligne([(48+sx*7,31),(48+sx*10,31)],OR[4]);s.ligne([(48+sx*7,36),(48+sx*10.4,36)],OR[4])
        s.forme([(48+sx*6,30),(48+sx*13,27.6),(48+sx*14,30.4),(48+sx*8,34)],'cuivre',2,amb=2.8-(.5 if sx>0 else 0))
    s.forme([(41.6,27),(48,25.4),(54.4,27),(54.6,34),(52,40),(48,42),(44,40),(41.4,34)],'cuivre',6,amb=2.9,force=3.4)
    s.texte(41,26,'''
.oooooooooooo.
.kkkk....kkkk.
kk..kk..kk..kk
kwkkwk..kwkkwk
.kkkkkk.kkkkk.
......db......
......db......
.....ddbb.....
......bb......
....rrRRrr....
.....rrrr.....''',{'k':P[0],'o':OR[5],'w':R['lin'][6],'d':P[6],'b':P[2],'r':R['corna'][3],'R':R['corna'][5]})
    s.forme([(42,43),(54,43),(56,45),(40,45)],'turq',2,lisse=False,cont=0,amb=3)
    # coupe de faience et chalumeau
    ombre(s,78,12,51);q=(((xx-78)/10)**2+((yy-39)/12)**2<1)&(yy>39);s.pose(q,'turq',s.vol(q,6,amb=2,force=4.4),1);e=((xx-78)/10)**2+((yy-39)/2.6)**2<1;s.pose(e,'turq',np.full((H,W),5.),1);e=((xx-78)/8.4)**2+((yy-39)/1.7)**2<1;s.pose(e,'corna',3.6-.1*(xx-78),0)
    s.texte(75,43,'k.k.k.k\n.kkkkk.\n..kkk..\n...k...',{'k':TU[0]});s.ligne([(82,39),(90,22)],R['papyrus'][5]);s.ligne([(83,39),(91,22)],R['papyrus'][2])
    # sistre pose a gauche
    ombre(s,18,9,51);q=np.abs(np.hypot((xx-18)/7,(yy-23)/10.4)-.84)<.17;q&=yy<31.6;s.pose(q,'or',s.vol(q,2,amb=2.6),1)
    for y in(17,21.5,26): s.ligne([(9.6,y+1),(26.4,y-1)],R['bronze'][5]);s.px([9,27],[y+1,y-1],OR[6]);s.px([15,20],[y+1,y],OR[3])
    s.forme([(15,31),(21,31),(20,35),(20.4,50),(15.6,50),(16,35)],'turq',3,lisse=False,amb=2.4);s.ligne([(16,36),(20,36)],OR[5]);s.ligne([(16,46),(20,46)],OR[5])
    etin(s,((8,10,1),(74,20,1),(88,10,2),(30,44,0),(66,32,0),(30,8,0)));return s
def tyet(f=0):
    s=fond(0,'lapisn','gres',52,26);q=s.c.copy();rayons(s,54,24,23,29,14,'turq',(2,3),.2);s.c[46:]=q[46:];sol(s);ombre(s,54,15,52);ombre(s,17,10,52)
    # noeud d'Isis en cornaline
    c='corna'
    for sx in(-1,1):
        s.meche((54+sx*3.4,27),(54+sx*17,30),(54+sx*10.6,48),6.4,4.8,c,3-(.8 if sx>0 else 0),pointe=False)
        s.meche((54+sx*1,26),(54+sx*22,19),(54+sx*13,33.6),5.6,4,c,3.5-(.9 if sx>0 else 0),pointe=False)
    q=(np.abs(np.hypot((xx-54)/9.4,(yy-13.4)/11.4)-.76)<.25);s.pose(q,c,s.vol(q,3.2,amb=2.2,force=4.8),1)
    s.forme([(50.6,27),(57.4,27),(59.4,51),(48.6,51)],c,4.6,lisse=False,amb=2.1,force=4.8);s.ligne([(52,31),(51,48)],R[c][5])
    s.forme([(47,22.6),(61,22.6),(62,28.4),(46,28.4)],'or',3,lisse=False,amb=2.3,force=4.6);s.ligne([(47,25.4),(61,25.4)],TU[4]);s.px([50,54,58],[25]*3,R['corna'][5])
    s.forme([(47.4,47.6),(60.6,47.6),(61,51.6),(47,51.6)],'or',2.4,lisse=False,amb=2.4)
    for x in(50,53,56): s.px([x],[49],TU[4])
    # fuseau egyptien : fusaiole en haut, fil d'or
    s.forme([(16,2),(18.4,2),(19,51),(15.6,51)],'brun',2,lisse=False,amb=2.8)
    q=((xx-17)/8.6)**2+((yy-30)/13)**2<1;s.pose(q,'or',s.vol(q,8,amb=2.1,force=4.7),1)
    for k in range(-11,12,2): w=8.4*math.sqrt(max(0,1-(k/13)**2));s.ligne([(17-w,30+k+1),(17+w,30+k-2)],OR[2 if k%4 else 1])
    O.rond(s,17,13.4,9.6,3.4,'albatre',3,amb=2.5);O.rond(s,17,12.6,3,1.2,'albatre',2,c=0,amb=1.8);s.ligne([(17,2),(20,4)],OR[5])
    # le fil passe dans la boucle et file
    Q=[(24,27),(31,32),(36,26),(41,16),(46,10),(53,11)];T=[(56,12),(64,9),(70,14),(76,22),(82,18),(88,20),(97,12)]
    for L in(Q,T):
        for d,cc in((1,OR[1]),(0,OR[5])):
            for a,b in zip(L,L[1:]): s.ligne([(a[0],a[1]+d),(b[0],b[1]+d)],cc)
    # perles enfilees
    for x,y,r in((76,22,'turq'),(83,18.6,'lapis'),(70,14.4,'corna'),(89,19.4,'or')): O.rond(s,x,y,3,3,r,3,amb=2.4,force=4.6)
    etin(s,((34,10,1),(78,36,2),(88,34,0),(32,42,0),(72,4,0),(6,20,0),(90,44,1)));return s
OBJ={'pomme':ished,'source':eau_nout,'bouclier':neith,'marteau':ptah,'hydromel':biere,'fil':tyet}
if __name__=='__main__':
    D=sys.argv[1];S_=Image.new('RGB',(3*580+0,2*366),'#111')
    for k,(n,v) in enumerate(OBJ.items()): S_.paste(v().vue(6),(k%3*580,k//3*366))
    S_.save(D+'/o.png')
