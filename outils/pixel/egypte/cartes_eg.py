"""dos de carte, paquets et monnaies, version egyptienne. python3 cartes_eg.py <dossier d'essai> | --export"""
from base_eg import *
import objets as O,objets_eg # avant paquets, qui change la grille d'objets
TU=R['turq'];OR=R['or'];CO=R['corna']
R['violet']=hx('0e0718 27104a 45207c 6c38b0 9c62da c89cf0 f0dcff')
def poser(w,h):
    O.W,O.H=w,h;O.yy,O.xx=np.mgrid[0:h,0:w]+.5;O.BB=O.B[(O.yy-.5).astype(int)%4,(O.xx-.5).astype(int)%4];return O.yy,O.xx
def oudjat(s,x,y):
    """oeil d'Horus, 33 x 24"""
    s.texte(x-16,y-10,'''
.......kkkkkkkkkkkkk.............
...kkkkooooooooooooookkkk........
.kkoooooooooooooooooooooookkk....
koooookkkkkkkkkkkkkkkoooooooookk.
kookkk..............kkkkkoooooook
.kk.....kkkkkkkkk........kkkkkkk.
.....kkkaaaaaaaaakkkk............
...kkaakkkkkkkkkkaaaakkkk........
.kkaakkwwtttttkwwkkkaaaaakkkkkk..
kaakkwwwttccctwwwwwwkkkaaaaaaaakk
kakwwwwwtckkctwwwwwwwwkkkkkkkkkk.
.kkkwwwwttcccttwwwwwwkkk.........
...kkkwwwtttttwwwwkkkaak.........
....kaakkkkkkkkkkkaaaak..........
.....kaaaaaaaaaaaaakkk...........
......kkkkkaakkkaaakk............
.........kaak..kkaaakk...........
.........kaak....kkaaakk....kkk..
........kaak.......kkaaakk.kaaak.
........kaak.........kkaaakkakaak
.......kaak............kkaaakkaak
.......kaak..............kkaaaaak
........kk.................kkkkk.''',{'k':R['lapis'][0],'o':OR[4],'a':OR[5],'w':R['lin'][5],'t':TU[3],'c':TU[1]})
def scarabee(s,x,y,k=1.,r='turq'):
    """scarabee vu de dessus"""
    for sx in(-1,1):
        for (a,b,c) in(((7,-7),(12,-13),(8,-18)),((9,1),(15,1),(17,6)),((7,8),(13,12),(12,18))): s.meche((x+sx*a[0]*k,y+a[1]*k),(x+sx*b[0]*k,y+b[1]*k),(x+sx*c[0]*k,y+c[1]*k),3.6*k,2*k,'or',3.4-(.7 if sx>0 else 0),pointe=False)
    s.forme([(x-5*k,y-13*k),(x-2*k,y-15*k),(x,y-13*k),(x+2*k,y-15*k),(x+5*k,y-13*k),(x+6*k,y-9*k),(x-6*k,y-9*k)],'lapis',3,lisse=False,amb=2.4)
    s.forme([(x-8*k,y-9*k),(x+8*k,y-9*k),(x+9.6*k,y-3*k),(x-9.6*k,y-3*k)],r,4*k,amb=2.4,force=4.4)
    m=s.masque([(x-9.6*k,y-3*k),(x,y-4.4*k),(x+9.6*k,y-3*k),(x+10*k,y+5*k),(x+6*k,y+12*k),(x,y+14*k),(x-6*k,y+12*k),(x-10*k,y+5*k)]);s.pose(m,r,s.vol(m,9*k,amb=2.1,force=4.6),1)
    s.ligne([(x,y-3*k),(x,y+13*k)],R[r][0])
    for q in(3.4,6.4):
        for sx in(-1,1): s.ligne([(x+sx*q*k,y-2*k),(x+sx*(q+.6)*k,y+4*k),(x+sx*q*.7*k,y+10*k)],R[r][2])
    s.ligne([(x-9*k,y-3*k),(x+9*k,y-3*k)],OR[4]);s.px([x-6*k,x-5*k],[y-7*k]*2,R[r][6])
def dos():
    yy,xx=poser(100,140);s=Toile(100,140);s.a[:]=True;s.pose(yy>0,'noir',1.6);m=(xx>2)&(xx<98)&(yy>2)&(yy<138);s.pose(m,'or',np.where((xx<6)|(yy<6),4.6,np.where((xx>94)|(yy>134),2,3.2)),1)
    m=(xx>7)&(xx<93)&(yy>7)&(yy<133);d=np.hypot((xx-50)/52,(yy-70)/74);s.pose(m,'lapis',1.1+2.8*np.clip(1-d,0,1)+O.BB*.8,1)
    # bord : bandes d'email
    for i,y in enumerate(range(9,130,5)):
        for x in(9,86): s.pose((xx>x)&(xx<x+5)&(yy>y)&(yy<y+4),('corna','turq','lapisn','turq')[i%4],np.where(xx<x+2,4.4,3.2)-(.7 if x>50 else 0),0);s.c[(xx>x)&(xx<x+5)&(yy>y+4)&(yy<y+5)]=OR[4]
    for x in(15,84): s.c[(xx>x)&(xx<x+1)&(yy>8)&(yy<132)]=OR[4 if x<50 else 3]
    # frises de lotus haut et bas
    for x in range(18,82,8):
        for hb in(0,1):
            g='k.k.k.k\nk.kbk.k\nkkbbbkk\n.kbbbk.\n..kkk..\n...a...'.split('\n');g=g[::-1] if hb else g;s.texte(x,(10 if not hb else 124),'\n'.join(g),{'k':OR[4],'b':(TU if (x//8)%2 else CO)[4],'a':TU[3]})
    for y in(18,121): s.c[(yy>y)&(yy<y+1)&(xx>16)&(xx<84)]=OR[4]
    # etoiles
    for x,y in((24,27),(76,27),(24,113),(76,113),(50,25),(50,115),(22,44),(78,44),(22,96),(78,96)): s.texte(x-2,y-2,'..a..\nbaaab\n.aaa.\n.b.b.',{'a':OR[5],'b':OR[4]})
    # anneau de corde (cartouche) autour
    q=np.abs(np.hypot((xx-50)/33,(yy-70)/40)-1)<.085;q&=~((np.abs(xx-50)<37)&(np.abs(yy-62)<17)&False);s.pose(q,'or',s.vol(q,2.6,amb=2.4,force=4.4)+.9*np.sin((np.arctan2((yy-70)/40,(xx-50)/33))*44),1)
    s.forme([(36,107.5),(64,107.5),(64,111.5),(36,111.5)],'or',2.4,lisse=False,amb=2.5);s.ligne([(37,109.4),(63,109.4)],TU[4])
    # rayons du soleil
    for k in range(15): u=math.radians(-170+k*160/14);s.ligne([(50+12*math.cos(u),45+12*math.sin(u)),(50+(17+3*(k%2))*math.cos(u),45+(17+3*(k%2))*math.sin(u))],OR[5 if k%2 else 3])
    # ailes deployees vers le haut : trois rangs d'email
    for sx in(-1,1):
        o=.8 if sx>0 else 0
        for k in range(9):
            t=k/8;a=(50+sx*(9+1.5*k),72+1.3*k*(1-t*.6));u=math.radians(58-116*t);L=17.5+6.5*math.sin(t*2.6);s.meche(a,(a[0]+sx*L*.5*math.cos(u)+sx*1,a[1]+L*.5*math.sin(u)+1.6),(a[0]+sx*L*math.cos(u)*.8,a[1]+L*math.sin(u)-2*t),5.6,2.6,'lapis',3.7-o*.7+.13*k)
        for k in range(8):
            t=k/7;a=(50+sx*(8+1.4*k),71+1.*k*(1-t*.6));u=math.radians(56-112*t);L=12+4*math.sin(t*2.6);s.meche(a,(a[0]+sx*L*.5*math.cos(u),a[1]+L*.5*math.sin(u)+1),(a[0]+sx*L*math.cos(u)*.8,a[1]+L*math.sin(u)-1.5*t),5,2.4,'turq',3.7-o*.7+.13*k)
        for k in range(7):
            t=k/6;a=(50+sx*(7+1.2*k),70+.8*k*(1-t*.6));u=math.radians(52-104*t);L=7+2.2*math.sin(t*2.6);s.meche(a,(a[0]+sx*L*.5*math.cos(u),a[1]+L*.5*math.sin(u)+.6),(a[0]+sx*L*math.cos(u)*.8,a[1]+L*math.sin(u)-t),4.4,2,'corna',3.8-o*.7+.12*k)
        s.meche((50+sx*7,64),(50+sx*18,67),(50+sx*23,51),4,2,'or',3.9-o*.7)
    scarabee(s,50,75,1.05)
    O.rond(s,50,46,9.4,9.4,'or',8,amb=2.4,force=4.4);O.rond(s,50,46,7.2,7.2,'corna',7,amb=2.7,force=4.2,c=0);s.px([46,46,47],[43,44,42],CO[6])
    # anneau chen, en bas
    q=np.abs(np.hypot(xx-50,yy-99)-4)<1.5;s.pose(q,'or',s.vol(q,1.7,amb=2.7),1);s.forme([(43,103),(57,103),(57,105.6),(43,105.6)],'or',2,lisse=False,amb=2.6);O.rond(s,50,99,2,2,'corna',2,c=0,amb=3);return s
# ---- paquets
import paquets as PA
def oeil(s):
    for k in range(18):
        u=math.radians(k*20+10);a,b=(17,23 if k%2 else 20);s.ligne([(36+a*1.05*math.cos(u),46+a*math.sin(u)),(36+min(b,21)*math.cos(u),46+b*.95*math.sin(u))],R['lapis'][5 if k%2 else 4])
    oudjat(s,36,45)
def faucon(s):
    """tete de faucon, disque solaire, trait sur la joue"""
    yy,xx=O.yy,O.xx
    m=(np.hypot(xx-38,yy-32)<7.6);s.pose(m,'or',s.vol(m,7,amb=2.5,force=4.4),1);m=(np.hypot(xx-38,yy-32)<6);s.pose(m,'corna',s.vol(m,6,amb=2.8,force=4),0)
    s.texte(27,27,'.kk.\nkaak\nkrak\nkaak\n.kak\n.kaak\n..kk',{'k':OR[1],'a':OR[5],'r':CO[3]})
    # perruque rayee
    m=s.forme([(31,40),(39,37),(47,39.6),(52,48),(55,60),(53,67.6),(24,67.6),(27,58),(29,48)],'lapis',10,amb=2.2,force=4.2);z=m&((yy+.02*(xx-34)**2)%5<1.6)&nd.binary_erosion(m);s.pose(z,'or',s.vol(m,10,amb=2.6,force=3.6),0)
    # face blanche, calotte et moustache noires
    s.forme([(21,48),(25,42),(32,39),(40,41),(43.4,48),(42,56),(37,61),(29,60),(24.6,55)],'plume',8,amb=2.8,force=3.6)
    q=s.masque([(21.6,47),(25,41.4),(32,38.4),(40,40.4),(43.6,47),(42.6,53),(40,53),(39,48.6),(35.6,46),(29,45),(24,47.6)]);s.pose(q,'ebene',s.vol(q,4,amb=2.4,force=4),1)
    q=s.masque([(29,49),(33.4,49),(34.6,54),(33.4,59.4),(30.4,58.6),(30.8,54)]);s.pose(q,'ebene',2.4+.8*(xx<32),0)
    # oeil rond cerne d'or
    s.texte(27,44,'..ooooo.\n.okkkkoo\nokkCCkko\nokkCwkkoo\n.okkkkoo\n..ooooo',{'k':R['ebene'][0],'o':OR[5],'C':CO[3],'w':R['lin'][6]})
    # bec crochu, cire jaune et pointe sombre
    s.forme([(25.6,47.4),(22,46.6),(18,49.4),(16.6,53.6),(17.6,58),(20.4,55.4),(25.6,54.4)],'ebene',4,amb=2.9,force=4.4);s.forme([(25.8,47.6),(22.6,46.6),(20.8,50),(22,54.6),(25.8,54.2)],'or',3,amb=2.7,cont=0);s.ligne([(20,54),(26,52.6)],R['ebene'][0]);s.px([23],[49],OR[1])
    # collier
    q=(np.abs(np.hypot((xx-38)/16,(yy-55)/12)-.86)<.14)&(yy>61);s.pose(q,'turq',s.vol(q,2,amb=2.8),1)
def apophis(s):
    yy,xx=O.yy,O.xx
    # anneaux du serpent
    for q,(cx,cy,rx,ry) in enumerate(((36,61,17,6),(36,54,13.6,5.4))):
        e=np.abs(np.hypot((xx-cx)/rx,(yy-cy)/ry)-.8)<.36;s.pose(e,'verre',s.vol(e,4,amb=1.8,force=4.4)+.7*((xx.astype(int)+2*yy.astype(int))%5==0),1)
        for k in range(8): u=math.radians(20+20*k);s.px([cx+rx*.8*math.cos(u)],[cy+ry*1.05*math.sin(u)],OR[4])
    s.meche((44,54),(54,42),(38,35),9,8,'verre',2.8,pointe=False)
    # tete, gueule ouverte
    s.forme([(44,29),(36,25.6),(27,27),(18,31),(17,35),(24,36.4),(32,37.6),(40,40),(46,37)],'verre',5,amb=2.4,force=4.6)
    s.forme([(38,39),(31,40),(23,43.6),(25,46.6),(34,46),(42,43)],'verre',3,amb=1.8);s.forme([(37,38),(24,37),(24,42.4),(33,41)],'rouge',3,amb=2.2,cont=0)
    s.forme([(20,35.6),(22.6,36),(21.8,41.6)],'lin',1,lisse=False,amb=4);s.forme([(27,37),(29,37),(28.4,40.6)],'lin',1,lisse=False,amb=4);s.px([26],[42],R['lin'][6])
    s.texte(28,29,'kkkkk.\n.koook\n..kkk.',{'k':R['verre'][0],'o':R['braise'][5]});s.px([31],[30],K);s.px([19],[32],R['verre'][0])
    s.ligne([(24,41),(17,45),(14.6,44)],R['rouge'][5]);s.ligne([(17,45),(16,48)],R['rouge'][5])
    for k in range(5): s.forme([(34+3*k,26.6+1.4*k+.2*k*k),(37+3*k,22.6+2*k),(38+3*k,28.4+1.6*k+.2*k*k)],'corna',1.5,lisse=False,amb=2.8)
    # le couteau du chat de Ra
    s.forme([(50,63),(53,66),(36,46.6),(31.6,44.6),(34,49)],'fer',2,lisse=False,amb=3) if False else None
def pectoral(s): scarabee(s,36,49,.92,'lapis');O.rond(s,36,30,5,5,'or',5,amb=2.6,force=4.4);O.rond(s,36,30,3.4,3.4,'corna',3,c=0,amb=2.8);s.px([34],[29],CO[6])
def rouleau(s):
    yy,xx=O.yy,O.xx
    for k in range(9): u=math.radians(-160+17.5*k);s.ligne([(36+10*math.cos(u),45+10*math.sin(u)),(36+(18+2*(k%2))*math.cos(u),45+(18+2*(k%2))*math.sin(u))],TU[4 if k%2 else 2])
    s.forme([(20,50),(52,50),(52,64),(20,64)],'papyrus',9,lisse=False,amb=3,force=2.6)
    for x in(24,30,36,42,47): s.texte(x-1,53,('k.k\n.k.\nkkk\n.k.\nk.k\n...\nkk.\n.kk' if x%4 else 'kkk\nk.k\n...\n.k.\nkk.\n...\nkkk\n.k.'),{'k':R['papyrus'][1]})
    for x in(18.4,53.6): s.forme([(x-3,47),(x+3,47),(x+3,67),(x-3,67)],'papyrus',3,lisse=False,amb=2.2);s.forme([(x-2,44.4),(x+2,44.4),(x+2,47),(x-2,47)],'or',2,lisse=False,amb=2.6);O.rond(s,x,57,3.2,2,'corna',2,c=0,amb=2.6)
    # l'ankh de lumiere qui sort du livre
    q=np.abs(np.hypot((xx-36)/4.8,(yy-32)/6.2)-.78)<.25;q|=(np.abs(xx-36)<1.3)&(yy>37)&(yy<49);q|=(np.abs(yy-40)<1.3)&(np.abs(xx-36)<7);s.pose(q,'turq',s.vol(q,2,amb=3.6,force=2.6),1);O.etin(s,((26,33,1),(46,30,2),(47,42,0),(24,43,0)),'turq')
PQ={'std':('lapis',oeil,'or'),'gods':('lapisn',faucon,'or'),'monsters':('corna',apophis,'or'),'relics':('turq',pectoral,'or'),'magicians':('violet',rouleau,'or')}
def paquet(k):
    PA.prep();PA.yy,PA.xx=O.yy,O.xx;r,f,a=PQ[k];s=PA.pochette(r,a);f(s)
    return s
# ---- monnaies
def jeton(k):
    s=Toile(14,14);yy,xx=grille(s)
    if k=='deben': # anneau d'or pese, avec sa coupure
        d=np.hypot(xx-7,yy-7);m=(d<6)&(d>2.5);s.pose(m,'or',s.vol(m,1.9,amb=2.6,force=4.2),1);s.px([9,10,10],[3,2,3],OR[1]);s.px([4,4],[9,10],OR[2]);s.px([7,8,6],[11,11,11],CO[3])
    else:
        s.texte(0,0,'''
....kkkkkk....
...kabkkbak...
.k.kbccccbk.k.
kbkkccccccdkbk
kbkhhccccbbkbk
.khhcccccbbbk.
.kkkkkkkkkkkk.
khhcckckcbbbbk
khhccckccbbbbk
khhccckccbbbdk
kkhccckccbbdkk
kbkcccccbbdkbk
kbkkccccbdkkbk
.k..kkkkkk..k.''',{'k':TU[0],'a':TU[5],'b':TU[3],'c':TU[4],'d':TU[2],'h':TU[6]})
        s.px([6,7],[7,7],TU[1]);s.ligne([(6,8),(6,11)],TU[1])
    return s
def rgba(s): return np.dstack([s.c,s.a*255]).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='--export':
        I=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','img','shop','');op=dict(lossless=True,quality=90,method=6)
        poser(96,60)
        for k,v in objets_eg.OBJ.items(): Image.fromarray(v().c).resize((384,240),0).save(f'{I}o-{k}-egyptienne.webp',**op)
        Image.fromarray(dos().c).resize((400,560),0).save(I+'dos-egyptienne.webp',**op)
        for k in PQ: Image.fromarray(rgba(paquet(k))[2:98,3:69]).resize((264,384),0).save(f'{I}p-egyptienne-{k}.webp',**op)
        for k in('deben','faience'): Image.fromarray(rgba(jeton(k))).resize((56,56),0).save(f'{I}j-{k}.webp',**op)
    else:
        S_=Image.new('RGB',(5*330+20,1300),(30,30,44));S_.paste(dos().vue(6),(0,0))
        for i,k in enumerate(('deben','faience')): S_.paste(jeton(k).vue(16,(30,30,44)),(640+i*250,20))
        for i,k in enumerate(PQ): S_.paste(paquet(k).vue(4,(30,30,44)),(i*330,845))
        s=Toile(40,30);oudjat(s,18,13);S_.paste(s.vue(10),(640,300));S_.save(sys.argv[1]+'/c.png')
