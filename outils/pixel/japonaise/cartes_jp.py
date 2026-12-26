"""dos de carte, paquets et objets de l'etal, version japonaise. python3 cartes_jp.py <dossier d'essai> | --export"""
import os,sys
A=sys.argv[:];sys.argv=A[:1]
from atelier import *
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import objets as O
from objets import fond,ombre,etin
OR=R['or'];LA=R['laque'];RO=R['rose'];JA=R['jade'];K=(8,5,10)
def poser(w,h):
    O.W,O.H=w,h;O.yy,O.xx=np.mgrid[0:h,0:w]+.5;O.BB=O.B[(O.yy-.5).astype(int)%4,(O.xx-.5).astype(int)%4];return O.yy,O.xx
def fleur(s,x,y,g=1,c='rose'):
    p={'a':R[c][5],'b':R[c][4],'c':OR[5],'d':R[c][2],'e':R[c][6]}
    s.texte(int(x)-(3 if g else 2),int(y)-(3 if g else 2),'..eae..\n.daaad.\neaabaab\naabcbaa\n.abbba.\n.aadaa.\n..d.d..' if g else '..e..\naabaa\n.bcb.\n.aba.\n.d.d.',p)
def petale(s,x,y,k=0): s.texte(int(x),int(y),('ab.\n.ab','.ab\nab.','a\nb')[k%3],{'a':RO[5],'b':RO[3]})
def nue(s,x,y,w,r='or',a=2.7):
    """nuage d'or a bandes, comme sur les paravents"""
    xx,yy=O.xx,O.yy;M=np.zeros(xx.shape,bool);L=((-w*.3,-3.6,w*.5),(0,0,w),(w*.36,3.6,w*.52))
    for dx,dy,l in L: M|=np.hypot(np.maximum(np.abs(xx-x-dx)-l+2.2,0),yy-y-dy)<2.3
    s.pose(M,r,a,1)
    for dx,dy,l in L:
        m=np.hypot(np.maximum(np.abs(xx-x-dx)-l+2.2,0),yy-y-dy)<2.3;s.pose(m,r,np.where(yy-y-dy<-.9,5,np.where(yy-y-dy>1.2,3,4))-(xx>x+dx+l*.55)*.7,0);s.px([x+dx-l*.6,x+dx-l*.6+1],[y+dy-1.4]*2,R[r][6])
    return M
def vagues(s,y0,y1,x0,x1,r='indigo',t=8,f='or'):
    """seigaiha : ecailles de vagues"""
    xx,yy=O.xx,O.yy;z=(yy>=y0)&(yy<y1)&(xx>x0)&(xx<x1)
    for j,y in enumerate(np.arange(y0+t*.5,y1+t*1.4,t*.5)):
        for x in np.arange(x0-t+(j%2)*t,x1+t,2*t):
            d=np.hypot(xx-x,yy-y);m=z&(d<t)&(yy<y+1)
            s.pose(m,r,np.where(d>t-1.4,0,np.where(d>t-2.6,4.8,np.where((d>t*.36)&(d<t*.36+1.3),3.6,1.6+(d<t*.2)*2))),0)
            q=m&(d>t-2.6)&(d<=t-1.4);s.c[q]=R[f][4 if x<(x0+x1)/2 else 3]
def torii(s,x,y,k,r='laque',a=2.4):
    for sx in(-1,1): s.forme([(x+sx*13*k-2.4*k,y),(x+sx*11.6*k-2*k,y-30*k),(x+sx*11.6*k+2*k,y-30*k),(x+sx*13*k+2.4*k,y)],r,3*k,lisse=False,amb=a-(.6 if sx>0 else 0),force=4.4);s.forme([(x+sx*13*k-3*k,y-3*k),(x+sx*13*k+3*k,y-3*k),(x+sx*13*k+3*k,y),(x+sx*13*k-3*k,y)],'ombre',2,lisse=False,amb=2.6)
    s.forme([(x-17*k,y-23*k),(x+17*k,y-23*k),(x+17*k,y-19.6*k),(x-17*k,y-19.6*k)],r,2*k,lisse=False,amb=a);s.forme([(x-2*k,y-30*k),(x+2*k,y-30*k),(x+2*k,y-23*k),(x-2*k,y-23*k)],'or',2,lisse=False,amb=2.6)
    s.forme([(x-20*k,y-35*k),(x,y-32.6*k),(x+20*k,y-35*k),(x+18.4*k,y-29.4*k),(x-18.4*k,y-29.4*k)],r,3*k,lisse=False,amb=a+.2);s.forme([(x-22*k,y-39*k),(x,y-35.6*k),(x+22*k,y-39*k),(x+20.6*k,y-34*k),(x,y-31.6*k),(x-20.6*k,y-34*k)],'ombre',3*k,lisse=False,amb=2.6)
    s.ligne([(x-21*k,y-38*k),(x,y-35*k),(x+21*k,y-38*k)],OR[4])
def branche(s,P,w0,w1,r='cuir'):
    for a,b,c in P: s.meche(a,b,c,w0,w1,r,2.4)
def dos():
    yy,xx=poser(100,140);s=Toile(100,140);s.a[:]=True;s.pose(yy>0,'noir',1.4);m=(xx>2)&(xx<98)&(yy>2)&(yy<138);s.pose(m,'or',np.where((xx<6)|(yy<6),4.6,np.where((xx>94)|(yy>134),2,3.2)),1)
    m=(xx>7)&(xx<93)&(yy>7)&(yy<133);s.pose(m,'laque',1.3+.5*(O.BB>0),1)
    # bord de laque rouge a croisillons (motif de feuilles de chanvre, simplifie)
    b=m&((xx<16)|(xx>84)|(yy<16)|(yy>124));u=(xx.astype(int)+yy.astype(int))%8;v=(xx.astype(int)-yy.astype(int))%8;s.pose(b,'laque',np.where((u==0)|(v==0),4,2.2)-(xx>84)*.5-(yy>124)*.5,0);q=b&(u==0)&(v==0);s.c[q]=OR[5]
    f=(xx>16)&(xx<84)&(yy>16)&(yy<124);s.pose(f,'or',np.where((xx<18)|(yy<18),4.8,2.6),1);f=(xx>18)&(xx<82)&(yy>18)&(yy<122);d=np.hypot((xx-50)/44,(yy-50)/54);s.pose(f,'jais',.9+3.1*np.clip(1-d,0,1)+O.BB*.8,1)
    # poussiere d'or
    rg=np.random.default_rng(5)
    for _ in range(64): x,y=rg.integers(20,80),rg.integers(20,96);s.c[y,x]=OR[[3,4,5][rg.integers(3)]]
    # soleil rouge et halo
    for k in range(24): u=math.radians(k*15);a,c=28,31+2*(k%2);s.ligne([(50+a*math.cos(u),50+a*math.sin(u)),(50+c*math.cos(u),50+c*math.sin(u))],OR[4 if k%2 else 3])
    r=np.hypot(xx-50,yy-50);s.pose(r<25.5,'or',s.vol((r<25.5)&(r>22),2,amb=2.8,force=4),1);s.pose(r<23,'laque',4-np.clip((xx-50+yy-50)/23*1.2,-.9,1.7)+O.BB*.6,1)
    # vagues d'or au pied
    vagues(s,97,121.6,18.4,81.6,'indigo',7)
    nue(s,31,67,13);nue(s,70,76,12);nue(s,70,41,9)
    torii(s,50,100,.86)
    # lac devant le torii : reflet
    for y,l in((101,16),(104,11),(108,13),(112,7)): s.ligne([(50-l,y),(50-l+5,y)],LA[4]);s.ligne([(50+l-5,y),(50+l,y)],LA[4])
    nue(s,28,93,9);nue(s,75,96,7)
    # branche de cerisier
    branche(s,[((82,21),(70,25),(58,24)),((74,23),(68,30),(60,33)),((66,24.5),(60,20),(54,20))],3.4,1.2);branche(s,[((18,44),(24,38),(26,27)),((21,41),(27,38),(33,37))],3,1.2)
    for x,y,g in((58,24,1),(67,24,1),(60,33,1),(54,21,0),(75,28,1),(77,21,0),(66,31,0),(26,27,1),(33,36,1),(22,35,0),(24,43,0)): fleur(s,x,y,g)
    for i,(x,y) in enumerate(((42,31),(38,46),(74,50),(26,57),(64,62),(46,42),(76,64),(23,84),(58,86),(35,60),(70,92))): petale(s,x,y,i)
    # coins de metal
    for x,y,sx,sy in((18,18,1,1),(82,18,-1,1),(18,122,1,-1),(82,122,-1,-1)): s.forme([(x-sx*2,y-sy*2),(x+sx*8,y-sy*2),(x+sx*5,y+sy*2),(x+sx*2,y+sy*5),(x-sx*2,y+sy*8)],'or',3,lisse=False,amb=2.5,force=4.6);s.px([x+sx],[y+sy],LA[4])
    return s
# ---- paquets : cadre commun, grille 72 x 100
import paquets as PA
def fondsoleil(s):
    yy,xx=O.yy,O.xx;I=s.masque([(19,23.5),(53,23.5),(57.5,29),(57.5,63),(53,68.5),(19,68.5),(14.5,63),(14.5,29)],False);return I
def garde(s,f):
    """dessine f sans sortir du cadre"""
    I=nd.binary_erosion(fondsoleil(s));q=s.c.copy();f();s.c[~I]=q[~I]
def p_std(s):
    yy,xx=O.yy,O.xx
    def f():
        r=np.hypot(xx-36,yy-41);s.pose(r<16,'laque',4.1-np.clip((xx-36+yy-41)/16*1.2,-.8,1.6)+O.BB*.6,1);vagues(s,59,69,14,58,'indigo',6);nue(s,22,48,8);nue(s,52,43,7);torii(s,36,63,.62)
        branche(s,[((58,27),(48,29),(40,27))],2.6,1)
        for x,y,g in((41,28,1),(50,28,1),(56,32,0),(47,34,0)): fleur(s,x,y,g)
        for i,(x,y) in enumerate(((24,32),(29,40),(46,49),(20,41))): petale(s,x,y,i)
    garde(s,f)
def p_gods(s):
    """le miroir du soleil, huit petales, et le collier de pierres courbees"""
    yy,xx=O.yy,O.xx
    for k in range(24): u=math.radians(k*15);s.ligne([(36+18*math.cos(u),43+18*math.sin(u)),(36+(21 if k%2 else 19.6)*math.cos(u),43+(21 if k%2 else 19.6)*math.sin(u))],OR[5 if k%2 else 3])
    t=np.arctan2(yy-43,xx-36);r=np.hypot(xx-36,yy-43);m=r<15.4+1.7*np.abs(np.sin(4*t));s.pose(m,'or',s.vol(m,4,amb=2.4,force=4.6),1);q=r<11.6;s.pose(q,'or',1.4,0);q=r<10.6;s.pose(q,'glace',np.clip(5-(xx-36+yy-43)*.15+O.BB*.8,1.6,6),0)
    s.ligne([(30,46),(40,36)],(255,255,255));s.ligne([(31,48),(43,36)],(255,255,255))
    for k in range(8): u=math.radians(22.5+45*k);O.rond(s,36+14*math.cos(u),43+14*math.sin(u),1.7,1.7,'laque',1.5,c=0,amb=3)
    # collier
    for k in range(9): a=math.radians(20+17.5*k);x,y=36+19*math.cos(a),47+15.6*math.sin(a);O.rond(s,x,y,2.1,2.1,'jade' if k%2 else 'or',2,amb=2.7,force=4.6)
    s.texte(32,59,'.kkkk..\nkbccak.\nkckcaak\n.kcaaak\n..kaaak\n.kkaak.\nkaaak..\n.kkk...',{'k':JA[0],'a':JA[3],'b':JA[6],'c':JA[5]})
def mag(s,x,y,k,r='jade'):
    yy,xx=O.yy,O.xx;m=(np.hypot(xx-x+1*k,yy-y+4*k)<6.6*k)|s.masque([(x-6*k,y-3*k),(x-1*k,y+3*k),(x+5*k,y-4*k),(x+8*k,y+2*k),(x+5*k,y+8*k),(x-2*k,y+11*k),(x-4*k,y+9.4*k),(x,y+6*k)])
    t=np.hypot(xx-x+1*k,yy-y+5*k)<1.7*k;s.pose(m,r,s.vol(m,5*k,amb=2.5,force=4.6),1);s.c[t]=R[r][1];s.c[t&(yy>y-5*k)]=R[r][2];s.px([x-4*k],[y-7*k],R[r][6]);return m
def p_monstres(s):
    """masque d'oni"""
    yy,xx=O.yy,O.xx
    for sx in(-1,1):
        o=.6 if sx>0 else 0
        s.forme([(36+sx*17,42),(36+sx*21.6,38),(36+sx*20,49),(36+sx*15.6,51)],'onir',3,amb=2.4-o)
    for a in range(-3,4): s.meche((36+a*3.6,36),(36+a*3.6,29),(36+a*3+1.6,25+abs(a)*.6),5,1.4,'jais',3)
    for sx in(-1,1): s.meche((36+sx*9,37),(36+sx*17.5,33),(36+sx*13.5,22.4),7.4,1.6,'os',4-.8*(sx>0))
    s.forme([(20,38),(25,33),(36,31.4),(47,32),(52,38),(52,50),(47,60),(41,66),(31,66),(25,60),(20,50)],'onir',12,amb=2.3,force=4.4)
    # sourcils, yeux
    for sx in(-1,1):
        o=.7 if sx>0 else 0
        s.meche((36+sx*3,43),(36+sx*8,36),(36+sx*15,37),4.4,2,'jais',2.6)
        s.forme([(36+sx*4,44.6),(36+sx*9,41),(36+sx*14,42.6),(36+sx*11,47),(36+sx*6,47.4)],'or',2.4,amb=3.4,force=3);s.c[(np.abs(xx-36-sx*8.6)<1.1)&(np.abs(yy-44.4)<1.7)]=K
        s.meche((36+sx*5,49),(36+sx*12,49),(36+sx*15,56),2.6,1.2,'onir',4.4-o,0)
    s.forme([(33,43),(39,43),(41.4,50),(38.6,53),(33.4,53),(30.6,50)],'onir',4,amb=2.9,force=4.8);s.px([33,34,38,39],[52]*4,K)
    # gueule
    s.forme([(26,56),(36,54.6),(46,56),(43.4,63),(28.6,63)],'sang',3,amb=.8,force=1)
    for x in(31,34,37,40): s.forme([(x-.6,56),(x+2,56),(x+1.6,58.6),(x-.2,58.6)],'os',1,lisse=False,amb=4,cont=0)
    for sx in(-1,1): s.forme([(36+sx*9.4,62.6),(36+sx*6.4,62.6),(36+sx*8.4,54)],'os',1.6,lisse=False,amb=3.8);s.forme([(36+sx*7.6,55.8),(36+sx*5.4,55.8),(36+sx*6.4,60.4)],'os',1,lisse=False,amb=4,cont=0)
    s.px([25,26,26],[37,36,38],R['onir'][6])
def p_mortels(s):
    """casque de samourai"""
    yy,xx=O.yy,O.xx
    # protege-nuque, lames lacees
    for j in range(4):
        w=15+j*2.6;y=46+j*4.6;s.forme([(36-w,y),(36+w,y),(36+w+2.4,y+5),(36-w-2.4,y+5)],'laque',3,lisse=False,amb=2.2,force=3.8)
        for x in np.arange(36-w+2,36+w,3.2): s.px([x,x],[y+1.4,y+2.6],OR[4])
    s.pose((np.hypot((xx-36)/10.4,(yy-57)/10)<1),'noir',.8,1)
    # visage de fer : regard et moustache
    s.forme([(27,55),(36,57),(45,55),(44,62),(39,67),(33,67),(28,62)],'fer',5,amb=1.7,force=4);s.ligne([(30,62),(36,60.6),(42,62)],R['noir'][0]);s.ligne([(31,59.6),(27,62)],R['lin'][5]);s.ligne([(41,59.6),(45,62)],R['lin'][5])
    for sx in(-1,1): s.c[(np.abs(xx-36-sx*4.6)<2)&(np.abs(yy-52.4)<.9)]=R['braise'][5]
    # bol du casque
    s.forme([(20,47),(21,38),(27,31),(36,28.6),(45,31),(51,38),(52,47),(36,44.6)],'jais',10,amb=2.3,force=4.8)
    for a in(-10,-5,0,5,10): s.ligne([(36+a*.35,30),(36+a,37),(36+a*1.15,45)],OR[3 if a>0 else 4])
    s.forme([(17.6,47),(36,43.4),(54.4,47),(56,50.6),(36,47.6),(16,50.6)],'or',2.4,lisse=False,amb=2.7,force=4.4)
    # cornes d'or
    for sx in(-1,1): s.meche((36+sx*3,43),(36+sx*17,40),(36+sx*15.6,24.6),5.6,1.6,'or',3.5-(.8 if sx>0 else 0))
    r=np.hypot(xx-36,yy-39.6);s.pose(r<4.6,'or',s.vol(r<4.6,3,amb=2.8),1);s.pose(r<2.8,'laque',4.2-(xx-36)*.3,0)
def p_reliques(s):
    """marteau de la chance"""
    yy,xx=O.yy,O.xx
    for k in range(20): u=math.radians(k*18+5);s.ligne([(36+17*math.cos(u),44+17*math.sin(u)),(36+20.6*math.cos(u),44+20.6*math.sin(u))],OR[4 if k%2 else 2])
    s.meche((40,46),(46,54),(52,63),4.8,4.2,'laque',2.9,pointe=False);O.rond(s,52,63,3,3,'or',3,amb=2.6)
    # tete du marteau : tonneau penche
    m=s.forme([(20,44),(41,29),(48,39),(27,54)],'or',8,lisse=False,amb=2.1,force=4.8)
    for t in(.2,.5,.8): x,y=20+21*t,44-15*t;s.ligne([(x,y),(x+7,y+10)],OR[1]);s.ligne([(x+1,y),(x+8,y+10)],OR[6])
    O.rond(s,23.5,49,4.6,6.6,'laque',5,amb=2.4,force=4.4);O.rond(s,23.5,49,2.6,4,'or',3,c=0,amb=2.8)
    s.texte(31,37,'..k..\n.kak.\nkaaak\n.kak.\n..k..',{'k':LA[1],'a':LA[4]})
    for x,y in((22,29),(29,26),(50,51),(20,60),(33,62),(43,59)): O.rond(s,x,y,2.7,2.3,'or',2,amb=3);s.px([x],[y],OR[1])
    for x,y,r in((26,60,'jade'),(38,64,'laque')): O.rond(s,x,y,2.2,2.2,r,2,amb=3)
    etin(s,((49,31,2),(18,36,1),(42,26,1)))
PQ={'std':('jais',p_std,'or'),'gods':('laque',p_gods,'or'),'monsters':('ombre',p_monstres,'or'),'mortals':('indigo',p_mortels,'or'),'relics':('prune',p_reliques,'or')}
def paquet(k): poser(72,100);r,f,a=PQ[k];s=PA.pochette(r,a);f(s);return s
# ---- objets de l'etal, 96 x 60
def scene_o(r,sol='bois',x=48,y=25):
    s=fond(0,r,sol,x,y);yy,xx=O.yy,O.xx;s.c[(yy>49.5)&(yy<50.5)]=OR[3]
    for i,x in enumerate(range(3,96,9)): s.texte(x,53,'.a.\naba\n.a.',{'a':(LA if i%2 else R['rose'])[3 if i%2 else 2],'b':OR[4]})
    return s
def o_pomme():
    s=scene_o('laque');nue(s,16,14,13);nue(s,82,22,12);ombre(s,48,26,51)
    # rameau de tachibana avec huit feuilles
    s.meche((97,2),(70,2),(40,14),4.4,2.4,'cuir',2.8);s.meche((66,4),(54,12),(54,22),2.6,1.6,'cuir',2.8)
    for a,b,c,d in((84,3,92,15),(74,4,66,15),(60,7,68,20),(50,10,36,6),(42,13,28,19),(78,2,80,14),(56,6,48,0),(90,2,97,10)):
        x,y=c-a,d-b;l=math.hypot(x,y);n=(-y/l,x/l);q=lambda t,e:(a+x*t+n[0]*e,b+y*t+n[1]*e);s.forme([q(0,0),q(.35,3.4),q(.7,2.8),q(1,0),q(.7,-2.8),q(.35,-3.4)],'feuille',3,amb=2.3);s.ligne([q(.1,0),q(.9,0)],R['feuille'][1])
    for x,y,r in((35,29,8.6),(62,30,8.4),(48.5,23,10)):
        m=O.rond(s,x,y,r,r*.92,'kaki',r,amb=2.3,force=4.6);s.texte(int(x)-2,int(y-r*.9),'k.k.k\n.kkk.\n..k..',{'k':R['feuille'][2]})
        for dx,dy in((2,2),(-2,3),(4,-1),(0,5),(5,3)): s.px([x+dx*r/9],[y+dy*r/9],R['kaki'][2])
        s.px([x-r*.5,x-r*.4,x-r*.55],[y-r*.35,y-r*.48,y-r*.2],R['kaki'][6])
    # plateau de bois clair sur pied (sanbo)
    s.forme([(20,35),(76,35),(73,41),(23,41)],'vieux',4,lisse=False,amb=2.3);s.forme([(29,41),(67,41),(65,51),(31,51)],'vieux',4,lisse=False,amb=1.9);O.rond(s,48,46,3.6,3,'vieux',3,amb=.6);s.ligne([(21,36),(75,36)],R['vieux'][6])
    s.forme([(40,36),(56,36),(48,43)],'soie',3,lisse=False,amb=2.8)
    etin(s,((20,27,2),(76,30,1),(48,8,1),(87,40,0),(10,38,1)));return s
def o_source():
    yy,xx=O.yy,O.xx;s=scene_o('orage');q=s.c.copy()
    # rais de lumiere sous la mer et bulles
    for a in(14,34,62,80): m=(np.abs(xx-a-(yy*.35))<3.4)&(yy<46);s.pose(m,'eau',2.4+O.BB*.9-yy*.02,0)
    for x,y,r in((12,30,2),(16,20,1.4),(84,14,2.4),(88,30,1.6),(28,10,1.6),(74,34,1.4)): O.rond(s,x,y,r,r,'eau',1.4,amb=3.6);s.px([x-.6],[y-.6],(255,255,255))
    # corail
    for x,sx in((8,1),(89,-1)):
        for a,b,c in(((x,50),(x-2*sx,42),(x+3*sx,33)),((x,46),(x+6*sx,42),(x+8*sx,35)),((x,48),(x-5*sx,44),(x-5*sx,38))): s.meche(a,b,c,3.4,1.8,'laque',3,pointe=False)
    ombre(s,48,22,51)
    # coupe de laque et eau qui brille
    s.forme([(40,45),(56,45),(59,51),(37,51)],'laque',3,lisse=False,amb=2);m=(np.hypot((xx-48)/22,(yy-32)/15)<1)&(yy>32);s.pose(m,'laque',s.vol(m,9,amb=2,force=4.6),1)
    O.rond(s,48,32,22,5.2,'or',3,amb=2.6);O.rond(s,48,32,19.6,3.8,'eau',9,amb=3.4,c=0);s.ligne([(36,32),(46,32)],(255,255,255));s.ligne([(50,33),(58,33)],R['eau'][6])
    for x in(38,48,58): s.texte(x-3,38,'.aa.aa.\na..a..a\n.......',{'a':OR[4]})
    # le bijou que Hoori a laisse tomber dans la coupe
    for k in range(14): u=k*2*math.pi/14;s.ligne([(48+9*math.cos(u),18+9*math.sin(u)),(48+(12 if k%2 else 14)*math.cos(u),18+(12 if k%2 else 14)*math.sin(u))],R['eau'][5 if k%2 else 4])
    mag(s,48,17.4,1.05);etin(s,((30,24,1),(66,20,2),(70,8,1),(24,40,0),(60,26,0)));return s
def o_bouclier():
    yy,xx=O.yy,O.xx;s=scene_o('jais')
    # serpents endormis dans l'ombre
    for x,sx in((13,1),(83,-1)):
        for j,(rx,ry) in enumerate(((11,3.6),(8.6,3.2))): e=np.abs(np.hypot((xx-x)/rx,(yy-46+j*5)/ry)-.75)<.4;s.pose(e,'ecaille',s.vol(e,3,amb=2,force=4)+.7*((xx.astype(int)+yy.astype(int)*2)%5==0),1)
        s.meche((x-sx*5,40),(x,34),(x+sx*6,36.6),5,4,'ecaille',2.8,pointe=False);O.rond(s,x+sx*7,36.6,4,2.9,'ecaille',3,amb=2.6);s.ligne([(x+sx*6,35.6),(x+sx*8,35.6)],R['ecaille'][0]);s.ligne([(x+sx*11,37),(x+sx*13,38)],LA[4])
    # echarpe flottante
    c=lambda t:(20+62*t,13+7*math.sin(t*2*math.pi*1.05-.6));T=np.linspace(0,1,40);U=[(c(t)[0]-1.5,c(t)[1]-5.4-1.6*math.sin(t*9)) for t in T];V=[(c(t)[0]+1.5,c(t)[1]+5.6+1.4*math.sin(t*7+1)) for t in T]
    s.forme([(19,8),(12,12),(9,22),(12,28),(7,36),(20,33),(24,27),(23,19),(27,15)],'rose',3,lisse=False,amb=1.7,force=3);s.forme([(80,8),(91,6),(94,15),(90,22),(95,33),(82,30),(80,22),(77,16)],'rose',3,lisse=False,amb=1.6,force=3)
    m=s.masque(U+V[::-1],False);w=np.sin(xx*.34+yy*.5);s.pose(m,'rose',2.9+.9*w-(xx>70)*.4+O.BB*.5,1)
    for d,col in((-3.4,6),(3.8,2),(4.6,5)): s.ligne([(c(t)[0],c(t)[1]+d) for t in T],RO[col])
    for a,b in(((13,14),(12,27)),((17,12),(17,31)),((21,17),(20,28))): s.ligne([a,b],RO[4 if a[0]<16 else 2])
    for a,b in(((84,10),(86,28)),((89,9),(90,20))): s.ligne([a,b],RO[4 if a[0]<86 else 2])
    s.ligne([(8,34),(19,31)],OR[4]);s.ligne([(82,28),(94,31)],OR[4])
    for t in(.1,.3,.52,.74,.93): fleur(s,c(t)[0],c(t)[1],0,'soie')
    for x in(8,11,14,17,20): s.ligne([(x,35-(x-8)*.15),(x-1,38)],OR[4])
    for x in(83,86,89,92,95): s.ligne([(x,31+(x-83)*.2),(x,35)],OR[3])
    # lune d'echarpe : l'air tourne
    for a,b in((30,39),(40,43),(54,42),(64,38)): s.ligne([(a,b),(a+4,b-1),(a+7,b)],R['jais'][5])
    ombre(s,48,16,51);O.rond(s,48,44,13,5.4,'laque',5,amb=2);O.rond(s,48,41.6,13,3.4,'or',3,amb=2.6);O.rond(s,48,41.6,11,2.4,'ombre',3,c=0,amb=1.4)
    etin(s,((48,31,2),(38,28,1),(60,33,1),(6,10,0),(52,5,1)));return s
def o_marteau():
    yy,xx=O.yy,O.xx;s=scene_o('ocre',x=50,y=34)
    # forge au fond, corde sacree
    for x in range(0,97,3): y=5+2.6*math.sin(x/96*math.pi);s.px([x,x+1,x+2],[y,y+1,y+2],R['vieux'][5]);s.px([x,x+1],[y+2,y+3],R['vieux'][2]);s.px([x+1,x+2],[y,y+1],R['vieux'][3])
    for x in(18,48,78): s.texte(x,8,'aab\naab\n.baa\n.baa\naab\naa.',{'a':R['soie'][5],'b':R['soie'][3]})
    # enclume et braises
    ombre(s,48,34,51);s.forme([(18,40),(78,40),(74,46),(62,47),(64,52),(32,52),(34,47),(22,46)],'ombre',5,lisse=False,amb=3);s.ligne([(19,41),(77,41)],R['ombre'][6])
    # lame courbe avec ligne de trempe
    m=s.meche((22,37),(52,35),(86,17),6.4,5,'fer',3.6);
    T=[((1-t)**2*22+2*t*(1-t)*52+t*t*86,(1-t)**2*37+2*t*(1-t)*35+t*t*17) for t in np.linspace(.04,.93,40)]
    for i,(x,y) in enumerate(T): s.px([x],[y+1+.8*math.sin(i*1.4)],(255,255,255));s.px([x],[y-1.6],R['fer'][2])
    # garde ronde et poignee tressee
    s.meche((22,37),(13,37.6),(3,36),5.6,5.2,'soie',3,pointe=False)
    for x in(5,9,13,17): s.texte(x-1,35,'k.k\n.k.\nk.k',{'k':R['indigo'][2]})
    O.rond(s,22.4,37,2.4,5.6,'or',3,amb=2.5,force=4.8)
    # petite renarde blanche, forgeronne d'Inari
    s.forme([(58,27),(66,24),(73,28),(75,40),(56,40)],'renard',6,amb=2.7);s.forme([(55.6,20),(56.4,9),(62.4,15.6),(66.8,15.6),(72.6,9),(73.4,20),(69.6,25),(66.4,30),(64.6,31.4),(62.8,30),(59.4,25)],'renard',6,amb=3.1)
    for x,d in((57.6,1),(71.4,-1)): s.ligne([(x,12.4),(x+d*1.6,17)],LA[4]);s.ligne([(x+d,13.6),(x+d*2,17)],LA[3])
    for sx in(-1,1): s.ligne([(64.6+sx*2.4,21.6),(64.6+sx*5,19.6)],K);s.px([64.6+sx*5.4],[21.4],LA[4])
    s.px([64,65,64,65],[29.6,29.6,30.4,30.4],K);s.px([64,65],[17.6,18.6],LA[4]);s.forme([(58,31),(63,33),(68,33),(73,31),(73,33.6),(68,35.4),(62,35.4),(58,33.6)],'laque',2,lisse=False,amb=2.6);O.rond(s,65,36,1.8,1.8,'or',2,amb=2.8)
    s.meche((74,40),(88,42),(88,29),6,3,'renard',3.1)
    for x,y,c in((36,29,5),(40,25,4),(33,24,3),(46,28,5),(30,30,4),(44,20,3),(38,18,4),(50,23,4)): s.px([x,x+1],[y,y],R['braise'][c])
    etin(s,((40,31,2),(84,14,2),(28,16,1),(90,24,0)),'braise');return s
def o_hydromel():
    yy,xx=O.yy,O.xx;s=scene_o('foret' if 'foret' in R else 'feuille');nue(s,14,12,12);nue(s,86,30,10);ombre(s,36,18,51);ombre(s,72,14,51)
    # boule de cedre suspendue
    s.ligne([(70,0),(70,6)],R['vieux'][4]);m=np.hypot(xx-70,yy-15)<9.6;s.pose(m,'feuille',np.clip(s.vol(m,9,amb=1.9,force=4.2)+((xx.astype(int)*3+yy.astype(int)*5)%7<2)*1.1-.3,0,6),1);s.forme([(62,5),(78,5),(75,8.4),(65,8.4)],'vieux',2,lisse=False,amb=2.6)
    # cruche blanche a col, corde rouge
    m=s.forme([(31,8),(41,8),(40,16),(41,22),(50,29),(51,40),(46,51),(26,51),(21,40),(22,29),(31,22),(32,16)],'nacre',10,amb=2.4,force=4.6)
    s.forme([(29,6),(43,6),(43,9),(29,9)],'nacre',2,lisse=False,amb=3);s.forme([(31,17),(41,17),(41,21),(31,21)],'laque',2,lisse=False,amb=2.6);s.meche((40,20),(48,22),(47,29),2.4,1.6,'laque',3);s.meche((39,21),(43,25),(41,30),2.2,1.6,'laque',2.6)
    # serpent blanc de Miwa peint en bleu
    s.ligne([(28,46),(33,43),(39,45),(43,41),(38,37),(31,38),(28,34),(33,31),(38,32)],R['indigo'][4]);s.ligne([(28,47),(33,44),(39,46),(44,41)],R['indigo'][3]);s.px([39,40],[31,32],R['indigo'][2]);s.px([41],[31],LA[4])
    s.px([25,25,26],[31,33,29],(255,255,255))
    # coupes plates empilees
    for j,(w,y) in enumerate(((13,47),(10.4,41.6),(8,37))): m=(np.hypot((xx-72)/w,(yy-y+1)/5)<1)&(yy>y-1);s.pose(m,'laque',s.vol(m,4,amb=2.2,force=4.4),1);O.rond(s,72,y-1,w,1.8,'or',2,amb=2.7);O.rond(s,72,y-1,w-2,1,'laque' if j<2 else 'nacre',2,c=0,amb=2 if j<2 else 4)
    s.forme([(68,47),(76,47),(77,51),(67,51)],'laque',2,lisse=False,amb=1.9)
    for x,y in((58,30),(56,24),(60,18)): O.rond(s,x,y,1.3,1.6,'nacre',1,amb=4)
    etin(s,((54,12,2),(88,12,1),(88,44,0),(16,34,1),(10,42,0)));return s
def o_fil():
    yy,xx=O.yy,O.xx;s=scene_o('prune')
    # mont Miwa au clair de lune
    r=np.hypot(xx-76,yy-13);s.pose(r<8,'argent',5.2-np.clip((xx-73+yy-10)*.13,0,2)+O.BB*.7,0);f=25+np.abs(xx-72)**1.25*.42;m=(yy>f)&(yy<47);s.pose(m,'violet',1.2+(xx<72)*.6+O.BB*.7+1.4*((yy-f)<1.4),0);nue(s,88,40,8)
    torii(s,74,48,.42)
    ombre(s,25,17,51)
    # bobine
    m=s.forme([(13,18),(37,18),(35,34),(37,49),(13,49),(15,34)],'laque',9,lisse=False,amb=2.2,force=4.6)
    for y in range(20,49,2): s.ligne([(14,y+1),(25,y+2),(36,y)],LA[2 if y%4 else 1]);s.ligne([(15,y),(22,y+1)],LA[5])
    for y in(16,50): O.rond(s,25,y,14.6,3.2,'vieux',3,amb=2.4,force=4.4)
    O.rond(s,25,15,4,1.3,'vieux',2,amb=1)
    # aiguille et fil qui s'en va par la porte
    s.meche((44,6),(38,15),(31,25),2.4,1,'argent',4.4);s.px([44],[6],K)
    L=[(44,6),(52,3),(60,10),(56,20),(47,25),(45,33),(54,37),(66,34),(73,38),(74,46)]
    Q=[]
    for i in range(len(L)-1):
        a,b,c,d=[np.array(L[min(max(j,0),len(L)-1)],float) for j in(i-1,i,i+1,i+2)]
        for u in np.linspace(0,1,9): Q.append(tuple(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)))
    for a,b in zip(Q,Q[1:]): s.ligne([(a[0],a[1]+1),(b[0],b[1]+1)],LA[1]);s.ligne([a,b],LA[5])
    etin(s,((90,10,1),(60,26,1),(50,14,0),(8,10,1),(84,26,0),(40,38,1)));return s
OBJ={'pomme':o_pomme,'source':o_source,'bouclier':o_bouclier,'marteau':o_marteau,'hydromel':o_hydromel,'fil':o_fil}
def objet(k): poser(96,60);return OBJ[k]()
def rgba(s): return np.dstack([s.c,s.a*255]).astype(np.uint8)
if __name__=='__main__':
    if A[1]=='--export':
        I=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','img','shop','');op=dict(lossless=True,quality=90,method=6)
        for k in OBJ: Image.fromarray(objet(k).c).resize((384,240),0).save(f'{I}o-{k}-japonaise.webp',**op)
        Image.fromarray(dos().c).resize((400,560),0).save(I+'dos-japonaise.webp',**op)
        for k in PQ: Image.fromarray(rgba(paquet(k))[2:98,3:69]).resize((264,384),0).save(f'{I}p-japonaise-{k}.webp',**op)
    else:
        S_=Image.new('RGB',(5*300+20,1140),(30,30,44));S_.paste(dos().vue(5),(0,0))
        for i,k in enumerate(PQ): S_.paste(paquet(k).vue(4,(30,30,44)),(i*300,720))
        for i,k in enumerate(OBJ): S_.paste(objet(k).vue(5),(520+i%2*490,i//2*240)) if 0 else None
        S_.save(A[1]+'/cj.png');T=Image.new('RGB',(2*590,3*370),'#111')
        for i,k in enumerate(OBJ): T.paste(objet(k).vue(6),(i%2*590,i//2*370))
        T.save(A[1]+'/oj.png')
