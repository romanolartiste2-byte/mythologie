from px import *
def brokk(b=0,cl=False,ch=1.):
    """b : respiration 0/1, cl : yeux fermes, ch : chaleur du marteau"""
    s=Toile(178,137);P=R['peau'];cx=92
    # ---- fourrure arriere : cape de peau d'ours
    rg=np.random.default_rng(3);M=lambda q:[(2*cx-x,y) for x,y in q][::-1]
    for rang in range(3):
        for i in range(17):
            u=(i+.5*(rang%2))/16.5*2-1
            if abs(u)>1: continue
            x=cx+u*(47-3*rang);y=62+b-17*math.sqrt(max(0,1-u*u))+rang*9;s.meche((x,y),(x+u*8,y+8),(x+u*15+rg.normal(0,1.5),y+19+rg.random()*8),8,1,'fourrure',1.5+.25*rang)
    # ---- torse et tablier
    s.forme([(58,62+b),(cx,54+b),(126,62+b),(129,86),(122,124),(62,124),(55,86)],'peau',16,amb=1.1)
    s.forme([(69,74),(115,74),(119,124),(65,124)],'brun',7,lisse=False,amb=1.9,force=2.6,grain=.5)
    for sx in(0,1):
        q=[(68,60+b),(74,59+b),(76,80),(70,80)];s.forme(q if not sx else M(q),'cuir',3,lisse=False,amb=2.2)
    for y in range(80,122,7):
        for x in(69,114): s.texte(x-1,y-1,'oh.\nhfo\n.oo',{'o':R['fer'][1],'h':R['fer'][5],'f':R['fer'][3]})
    s.forme([(60,107),(124,107),(124,116),(60,116)],'cuir',4,lisse=False,amb=2)
    for x in(66,72,112,118): s.px([x,x+1],[111,111],R['or'][5]);s.px([x,x+1],[112,112],R['or'][2])
    s.forme([(82,104),(102,104),(105,111),(102,119),(82,119),(79,111)],'or',4,lisse=False,amb=2.1);s.texte(86,107,'''
....kk.....
..kkhhkk...
.kh.kk.hk..
kh.k..k.hk.
kh.k..k.hk.
.kh.kk.hk..
..kkhhkk...
....kk.....''',{'k':R['or'][1],'h':R['or'][6]})
    # ---- bras droit de l'image : poing sur le comptoir
    s.forme(capsule((133,70+b),(141,92),10,8.5),'peau',9,amb=1.7);s.ligne([(135,86),(139,89),(145,87)],P[2])
    s.forme(capsule((141,94),(136,113),9,7),'peau',8,amb=1.7)
    s.forme([(131.5,95),(150,97),(145,113),(128.5,111)],'cuir',7,lisse=False,amb=1.9)
    for t in(0,1): s.forme([(131.5-t*2.6,95+t*13),(150.5-t*4.4,97+t*13),(149.8-t*4.4,100+t*13),(131-t*2.6,98+t*13)],'or',2,lisse=False,amb=2.4)
    for k,(x,y) in enumerate(((134,102),(139,103),(144,104),(133,106),(138,107),(143,108))): s.px([x,x+1],[y,y],R['fer'][5]);s.px([x],[y+1],R['fer'][2])
    s.forme([(124,113),(144,114),(147,121),(144,127),(124,127),(121,120)],'peau',6,amb=1.9)
    for k in range(4): s.forme(capsule((125.5+k*5.3,120),(125+k*5.3,127),2.6,2.4),'peau',3,amb=2.3)
    s.forme(capsule((124,117),(133,119),2.6,2.3),'peau',3,amb=2.6);s.forme([(134,119),(140,119),(140,122),(134,122)],'or',2,lisse=False,amb=2.8)
    # ---- marteau
    s.forme([(17,55),(24,55),(25,131),(18,131)],'brun',3,lisse=False,amb=2.2)
    for y in range(62,130,5): s.ligne([(18,y+2),(24,y)],R['brun'][5]);s.ligne([(18,y+3),(24,y+1)],R['brun'][1])
    s.forme([(1,31),(5,27),(37,27),(41,31),(41,53),(37,57),(5,57),(1,53)],'fer',6,lisse=False,amb=1.6,force=4.4,grain=.35)
    for x in(6,36): s.forme([(x-2.5,25),(x+2.5,25),(x+2.5,59),(x-2.5,59)],'or',2.5,lisse=False,amb=2.4)
    br=R['braise'];g=(br[2],br[4],br[6]) if ch>.8 else (br[2],br[3],br[5]) if ch>.4 else (br[1],br[3],br[4])
    s.texte(12,31,'''
.........aa.........
........abba........
.......abccba.......
......abc..cba......
..a..abc.aa.cba..a..
.aba.ab.abba.ba.aba.
abcbaab.accba.baabcb
.abccba.abcca.abccba
.abccba.accba.abccba
bcbaabb.abcca.baabcb
.aba.ab..abba.ba.aba
..a..abc..aa.cba..a.
......abc..cba......
.......abccba.......
........abba........
.........aa.........''',{'a':g[0],'b':g[1],'c':g[2]})
    s.forme([(15,56),(26,56),(27,62),(14,62)],'or',2,lisse=False,amb=2.4)
    s.forme([(16,126),(26,126),(27,132),(15,132)],'or',2,lisse=False,amb=2.4)
    # ---- bras gauche de l'image, main sur le manche
    s.forme(capsule((51,70+b),(45,95),10,9),'peau',9,amb=2.3)
    s.forme(capsule((45,98),(27,92),9.5,7),'peau',8,amb=2.4);s.ligne([(42,88),(47,91),(53,89)],P[2])
    s.forme([(29,83),(44,87),(43,107),(28,101)],'cuir',7,lisse=False,amb=2.3)
    for x,dy in((28,0),(42.5,4.5)): s.forme([(x,82.5+dy),(x+3.4,83+dy),(x+3,102+dy),(x-.4,101+dy)],'or',2,lisse=False,amb=2.5)
    for x,y in((34,90),(38,91),(33,95),(38,97),(34,100)): s.px([x,x+1],[y,y],R['fer'][5]);s.px([x],[y+1],R['fer'][2])
    s.forme(capsule((27,86),(27,97),5,5),'peau',5,amb=2.4)
    for k in range(4): s.forme(capsule((15.5+(k==3),83+k*4.7),(25,83.6+k*4.7),2.5,2.6),'peau',3,amb=2.5)
    s.forme(capsule((26,81),(18,79),2.6,2.2),'peau',3,amb=2.7)
    # ---- epaulieres : trois lames de fer lisere or
    for sx in(0,1):
        F=(lambda q:M(q)) if sx else (lambda q:q);am=1.7 if sx else 2.2
        for k in(2,1,0):
            q=arc(54-1.5*k,76+7*k+b,18-.6*k,17,175,312,13 if k else 22);q=[(x,y) for x,y in q]
            s.forme(F(q),'fer',5.5,lisse=False,amb=am,force=4.4,grain=.2);bord_=arc(54-1.5*k,76+7*k+b,18-.6*k,17,178,308,0);bb=F(bord_[:15])
        s.forme(F([(39,64+b),(46,58+b),(56,57+b),(64,62+b),(63,72+b),(52,70+b),(41,74+b)]),'fer',8,amb=am,force=4.6)
        s.ligne(F([(36,77+b),(40,73+b),(52,69+b),(62,71+b)]),R['or'][5]);s.ligne(F([(36,78+b),(40,74+b),(52,70+b),(62,72+b)]),R['or'][3])
        for x,y in((44,66),(52,63),(59,65)): q=F([(x,y+b)])[0];s.texte(int(q[0])-1,int(q[1])-1,'.h.\nhok\n.k.',{'h':R['or'][6],'o':R['or'][4],'k':R['or'][1]})
    # ---- col de fourrure par-dessus
    for rang in range(3):
        for i in range(15):
            u=(i+.5*(rang%2))/14.5*2-1
            if abs(u)>1: continue
            x=cx+u*(29-1*rang);y=55+b+rang*3.5+5*(1-u*u);s.meche((x,y-4),(x+u*5,y+3),(x+u*11+rg.normal(0,1.2),y+9+rg.random()*4),6,1,'fourrure',2.2+.4*rang)
    # ---- tete
    hy=b
    s.forme([(78,30+hy),(82,20+hy),(92,17+hy),(102,20+hy),(106,30+hy),(105,44+hy),(92,52+hy),(79,44+hy)],'peau',10,amb=2.2)
    for x,d in((76,-1),(106,1)): s.forme([(x,33+hy),(x+3*d if d<0 else x+3,32+hy),(x+(3 if d>0 else -3),39+hy),(x,42+hy)],'peau',3);
    s.px([73,73,74],[41+hy,42+hy,43+hy],R['or'][5])
    # barbe : meches de l'arriere vers l'avant
    B=[]
    for rang,(y0,y1,n,larg,w) in enumerate(((44,96,9,27,6.5),(45,90,8,22,6),(46,80,7,17,5.5))):
        for i in range(n):
            u=(i/(n-1))*2-1;B.append((rang,abs(u),u,y0-7*abs(u)+hy,y1-24*abs(u)**1.5+rg.normal(0,2),larg,w))
    for rang,_,u,y0,y1,larg,w in sorted(B,key=lambda z:(z[0],-z[1])): s.meche((cx+u*13,y0),(cx+u*larg*1.1,(y0+y1)/2),(cx+u*larg*.72,y1),w,1.2,'roux',2.2+.35*rang)
    # tresse centrale
    for k in range(8):
        y=56+hy+k*5.;w=6.2-k*.33;d=1 if k%2 else -1;s.meche((cx-d*w*.55,y-1),(cx+d*w*.3,y+1),(cx+d*w*.62,y+6),w*.95,w*.5,'roux',3.1)
    for y in(74+hy,90+hy): s.forme([(87,y),(97,y),(97,y+5),(87,y+5)],'or',3,lisse=False,amb=2.6);s.px([89,92,95],[y+2]*3,R['or'][1])
    s.meche((cx,95+hy),(cx+1,99+hy),(cx-1,105+hy),6,1,'roux',2.8)
    for sx in(-1,1):
        x=cx+sx*13;s.meche((x,58+hy),(x+sx*3,68+hy),(x+sx*1,82+hy),5.5,3,'roux',3);s.forme([(x-2+sx*2,73+hy),(x+3+sx*2,73+hy),(x+3+sx*2,77+hy),(x-2+sx*2,77+hy)],'fer',2,lisse=False,amb=2.6)
    # moustache
    for sx in(-1,1):
        s.meche((cx+sx*1,46+hy),(cx+sx*9,45+hy),(cx+sx*13,60+hy),5.5,1.2,'roux',3.3);s.meche((cx+sx*1,46.5+hy),(cx+sx*7,46+hy),(cx+sx*8,57+hy),4.5,1,'roux',3.7)
    # visage pose a la main (24 x 17)
    k,a,q,c,d,e,f=P[0],P[1],P[2],P[3],P[4],P[5],P[6];o=R['braise'][5];ro=R['roux']
    s.texte(80,28+hy,'''
.rRRRrr........rrRRRRr..
rROORRRRr....rRROORRRRr.
.rkkRRRRRrccrRRRRRRkkr..
..qkkkkkRRddRRRkkkkkq...
..cqkwokkkefkkkwokkaq...
..dcqqkkaqefcakkqqqca...
..edcaaqccefdcqaaqcba...
...eeddccdefdcccddcb....
....eedcceefdccddcb.....
......dcceefddccb.......
.....cqadeffedaqb.......
.....qakaeffdakab.......
......aakqddqkaa........''',{'k':k,'a':a,'q':q,'c':c,'d':d,'e':e,'f':f,'b':a,'w':(R['lin'][5] if not cl else a),'o':(o if not cl else a),'r':ro[2],'R':ro[3],'O':ro[5]})
    # cicatrice
    s.px([98,98,99,99,100],[26+hy,27+hy,34+hy,35+hy,36+hy],R['rouge'][3])
    # ---- casque : calotte de fer, bandeau d'or a runes
    s.forme([(77,28+hy),(78,18+hy),(84,11+hy),(92,8+hy),(100,11+hy),(106,18+hy),(107,28+hy),(92,25+hy)],'fer',10,amb=1.5,force=4.8)
    s.forme([(90,7+hy),(94,7+hy),(95,27+hy),(92,31+hy),(89,27+hy)],'or',2.5,lisse=False,amb=2.4)
    s.forme([(76,24+hy),(92,21+hy),(108,24+hy),(108,29+hy),(92,26+hy),(76,29+hy)],'or',3,lisse=False,amb=2.4)
    for x,y in((80,26),(84,25),(99,25),(103,26)): s.px([x,x,x+1],[y+hy,y+1+hy,y+hy],R['or'][1])
    s.px([84,83,85],[14+hy,15+hy,13+hy],R['fer'][6])
    return s
if __name__=='__main__': brokk().vue(7).save('b.png')
