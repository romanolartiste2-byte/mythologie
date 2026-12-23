"""un visage par personnage : morphologie de base (mots) + variation propre a chacun"""
import math,hashlib
from bb import *
import bb
grille=lambda:(bb.xx,bb.yy)
FORMES={ # largeur front, pommettes, machoire, menton, longueur
 'ovale':(1,1,1,1,1),'ronde':(1.02,1.09,1.2,1.35,.92),'longue':(.92,.9,.92,1,1.13),'carree':(1.03,1.03,1.36,1.9,.98),'coeur':(1.05,1.04,.8,.7,.98),'fine':(.92,.92,.8,.75,1.05),'maigre':(.95,.93,.76,1.05,1.12),'large':(1.1,1.14,1.25,1.7,.94),'losange':(.9,1.08,.84,.9,1.05)}
MOTS={ # retouches : e* oeil, b* sourcil, n* nez, m* bouche
 'grandsyeux':dict(ew=1.16,eh=1.2),'petitsyeux':dict(ew=.8,eh=.72),'amande':dict(et=.2,eh=.86,ew=1.08),'tombants':dict(et=-.2,lid=.5),'percants':dict(eh=.76,et=.13,lid=.35),'lourds':dict(lid=.95,eh=1.02),'ecartes':dict(es=1.1),'serres':dict(es=-.9),
 'nezlong':dict(nl=2,nw=.95),'nezfin':dict(nw=.7),'aquilin':dict(nl=1.7,nb=1,nw=.92),'droit':dict(nl=.9,nd=1,nw=.86),'retrousse':dict(nl=-1.6,nw=.95),'nezlarge':dict(nw=1.5),'casse':dict(nx=1,nw=1.2,nl=.4),
 'pulpeuse':dict(mf=1.4,mw=1.02),'levresfines':dict(mf=.55),'grande':dict(mw=1.3),'petite':dict(mw=.76),'sourire':dict(mc=1.2),'rieur':dict(mc=2,mw=1.12),'triste':dict(mc=-1.1),'moue':dict(mc=-.6,mw=.86),'narquois':dict(ma=1.3,mw=1.05),
 'epais':dict(bt=1.6),'fins':dict(bt=.6),'arques':dict(ba=1.5),'plats':dict(ba=-1.5),'inquiets':dict(bi=-1.4),'severes':dict(bi=1.5),'joints':dict(bj=1,bt=1.3),
 'creux':dict(cr=1),'fossette':dict(fo=1),'grandesoreilles':dict(ea=1.35),'grain':dict(gr=1),'jeune':dict(yo=1),'pales':dict(pl=1),'pattes':dict(pa=1)}
def morpho(cle='',mots=()):
    h=hashlib.md5(('v'+cle).encode()).digest();j=lambda i:(h[i]/127.5-1) if cle else 0
    v=dict(fo_=FORMES['ovale'],ew=1+.05*j(0),eh=1+.07*j(1),et=.05*j(2),es=.35*j(3),lid=.12+.12*j(4),nl=.5*j(5),nw=1+.09*j(6),nb=0,nd=0,nx=0,mw=1+.08*j(7),mf=1+.13*j(8),mc=.3+.35*j(9),ma=.15*j(10),bt=1+.15*j(11),ba=.4*j(12),bi=.3*j(13),bj=0,cr=0,fo=0,ea=1+.08*j(14),gr=0,yo=0,pl=0,pa=0)
    for m in mots:
        if m in FORMES: v['fo_']=FORMES[m]
        elif m in MOTS: v.update({k:(x if k in('nb','nd','nx','bj','cr','fo','gr','yo','pl','pa') else x+(v[k]-dict(ew=1,eh=1,nw=1,mw=1,mf=1,bt=1,ea=1,mc=.3,lid=.12).get(k,0))*.6) for k,x in MOTS[m].items()})
    v['mots']=tuple(mots);v['fo_']=tuple(x+.018*j(15-i) for i,x in enumerate(v['fo_']));return v
from fiches import VIS
fiche=lambda k:morpho(k,VIS.get(k,()))
V0=morpho()
# ---- pieces dessinees a la main, oeil gauche (coin externe a gauche), lumiere venant de la gauche
# k cil, w blanc, W blanc a l'ombre, i iris fonce, I iris clair, K pupille, h reflet, d ombre de peau, l paupiere claire, . rien
YEUX={
'f':"""
..ddddd.
..kkkkk.
.kkkkkkk
k.whKiWk
..wIiIw.
...ddd..""",
'f_grand':"""
...dddd.
..kkkkk.
.kkkkkkk
k.whKiWk
..wiKiWk
..wIIIw.
...ddd..""",
'f_amande':"""
...dddd.
k..kkkk.
.kkkkkkk
..whKiWk
...wIiw.
....dd..""",
'f_lourd':"""
..ddddd.
..llllll
.kkkkkkk
k.wiKiWk
..wIIIw.
...ddd..""",
'f_percant':"""
...dddd.
k.kkkkk.
.kkkkkkk
..whKiWk
...ddddd""",
'f_tombant':"""
...dddd.
...kkkkk
..kkkkkk
.kwhKiWk
k.wIiIw.
..dddd..""",
'm':"""
.dddddd.
.kkkkkk.
.kwhKiWk
..wIiIw.
...dddd.""",
'm_grand':"""
..ddddd.
.kkkkkk.
.kwhKiWk
..wiKiW.
..wIIIw.
...ddd..""",
'm_percant':"""
.dddddd.
.kkkkkkk
..whKiWk
...dddd.""",
'm_petit':"""
..ddddd.
..kkkkk.
..whKiW.
..ddddd.""",
'm_lourd':"""
.dddddd.
.lllllll
.kkkkkkk
..wiKiW.
..dllld.
...ddd..""",
'm_tombant':"""
..dddddd
..kkkkkk
.kwhKiWk
k.wIiIw.
.ddddd..""",
'clos':"""
........
..ddddd.
k.llllll
.kkkkkkk
..k.k.k."""}
# nez, axe a la colonne 4 : f/e plan eclaire, b/c ombre, a narine
NEZ={
'f_droit':"""
...e.c..
...f.c..
...f.c..
...fc...
...fc...
...fec..
..effcb.
..cfecb.
...b.a..""",
'f_fin':"""
........
...e.c..
...f.c..
...f....
...fc...
...fc...
...fec..
..cfecb.
...b.a..""",
'f_retrousse':"""
........
...e.c..
...e.c..
...ec...
...ec...
...fc...
..effec.
..bcbab.
........""",
'f_large':"""
...e.c..
...ee.c.
...fe.c.
...fe...
...fe...
..eff...
.cefeec.
.bcecbb.
..a.ba..""",
'f_aquilin':"""
...e.c..
..efe.c.
..efe.c.
...fe.c.
...fe...
...fe...
..efec..
..befcb.
...bab..""",
'm_droit':"""
..bffb..
..cffcb.
..cffcb.
..dffcb.
..dffcb.
..dffdc.
.cefffcb
.bdffdbb
..aabaa.""",
'm_fin':"""
..cfeb..
...fe.b.
...fe.b.
...fe.b.
...fe.b.
...ffc..
..dffec.
..bdfcb.
...a.a..""",
'm_retrousse':"""
..bfeb..
..cfe.b.
..cfe.b.
...fe.b.
...fe.c.
..dffec.
..effedb
..babab.
........""",
'm_large':"""
.bdffdb.
.cdffdcb
.cdffdcb
..dffdcb
..dffdcb
.ddfffdb
.cefffecb
.bdeffdbb
..aabbaa.""",
'm_aquilin':"""
..bffb..
.cdffdcb
.cefffdb
..dfffcb
..cdffcb
...dffcb
..ceffdb
..bdffcb
...baab.""",
'm_casse':"""
..bffb..
..cdffcb
...dfffb
...dffcb
..dffcb.
..dffdb.
.cefffdb
.bdffdbb
..aabaa."""}
# bouches, axe au milieu : m trait, r levre a l'ombre, R levre, H reflet, b/c ombre de peau, w dents
BOUCHES={
'f':"""
...rr.rr...
..rRRrRRr..
.mmmmmmmmm.
...RHRRr...
....rrr....
....ccc....""",
'f_petite':"""
...........
...rRrRr...
..mmmmmmm..
...RHRr....
....rr.....
....cc.....""",
'f_pulpeuse':"""
...rr.rr...
..rRRrRRr..
.rRRRRRRRr.
.mmmmmmmmm.
..RHHRRRr..
...RRRRr...
....ccc....""",
'f_sourire':"""
...........
m..rRrRr..m
.mrRRRRRrm.
..mmmmmmm..
...RHRRr...
....rrr....
....ccc....""",
'f_rieur':"""
...........
m.rRRrRRr.m
.mwwwwwwwm.
..mwwwwwm..
...mmmmm...
...RHRRr...
....ccc....""",
'f_triste':"""
...rr.rr...
..rRRrRRr..
..mmmmmmm..
.m.RHRRr.m.
....rrr....
....ccc....""",
'f_fine':"""
...........
...rr.rr...
.mmmmmmmmm.
...RHRr....
...........
....ccc....""",
'f_narquois':"""
..........m
...rRrRr.m.
.mmrRRRmm..
...mmmm....
...RHRr....
....rr.....
....ccc....""",
'm':"""
...........
..c.....b..
.mmmmmmmmm.
...rHRrr...
....bbb....
....ddd....""",
'm_large':"""
...........
.c.......b.
mmmmmmmmmmm
...rHRRrr..
....bbbb...
....ddd....""",
'm_sourire':"""
...........
m.........m
.mm.....mm.
...mmmmm...
...rHRrr...
....bbb....
....ddd....""",
'm_triste':"""
...........
..cc...bb..
..mmmmmmm..
.m.rHRrr.m.
....bbb....
....ddd....""",
'm_fine':"""
...........
...........
.mmmmmmmmm.
....crr....
....bbb....
...........""",
'm_narquois':"""
...........
.........m.
.......mm..
.mmmmmm....
...rHRr....
....bbb....
....ddd....""",
'm_cri':"""
..mmmmmmm..
.mwwwwwwwm.
.mkkkkkkkm.
.mkkrrrkkm.
.mkrRRRrkm.
..mwwwwwm..
...mmmmm...""",
'm_rieur':"""
...........
m.........m
.mwwwwwwwm.
..mwwwwwm..
...mmmmm...
...rHRr....
....bb....."""}
LIG={k:[l for l in v.strip('\n').split('\n')] for D_ in(YEUX,NEZ,BOUCHES) for k,v in D_.items()}
SP_={id(D_):{k:v.strip('\n').split('\n') for k,v in D_.items()} for D_ in(YEUX,NEZ,BOUCHES)}
def choix(D_,sexe,mots,ordre,defaut):
    for m,c in ordre:
        if m in mots and sexe+c in D_: return SP_[id(D_)][sexe+c]
    return SP_[id(D_)][defaut]
CX,CY=26,26
def tete_px(p,iris,lev,so,ferme,dur,age,masc,v,mots,ouverte=0,cou=1,lueur=0,cyclope=0):
    """tete de face, 1 pixel = 1 unite, posee par plans de lumiere puis pieces dessinees. rend (rgb,alpha,reperes)"""
    P=[np.array(c,float) for c in R[p]];n=np.array(R['noir'][0],float);L=[np.array(c,float) for c in R[lev]];I_=[np.array(c,float) for c in R[iris]];Bl=[np.array(c,float) for c in R['lin']];S_=[np.array(c,float) for c in R[so]]
    h,w=62,53;Y,X=np.mgrid[0:h,0:w];X=X-CX;Y=Y-CY;T=np.zeros((h,w),int);sexe='m' if masc>=.9 else 'f' if masc==0 else 'm';jeune=0<masc<.9
    fw,fp,fm,fc,fl=v['fo_'];g=.6+.4*0;fz=lambda a:1+(a-1)*.9;fw,fp,fm=fz(fw),fz(fp),fz(fm);bas=int(round(19*(1+(fl-1)*.9)))
    mm=masc if masc else 0
    K=[(-22,4),(-20,8.6),(-17,11.4),(-12,13*fw),(-5,13.4*fw),(1,13.2*fp),(6*fl,12.6*(fp*.6+fm*.4)),(11*fl,(10.2+1.1*mm)*fm),(14.5*fl,(7.6+1.5*mm)*fm),(17*fl,(4.6+1.5*mm)*(.5+.5*fc)),(bas,(2.2+1.6*mm)*(.5+.5*fc))]
    HW=np.interp(np.arange(-CY,h-CY),[a for a,_ in K],[b for _,b in K],left=-9,right=-9);hw=HW[:,None];M=np.abs(X)<=np.round(hw)
    # cou
    c_=5.6+1.2*mm;Mc=(np.abs(X)<=np.round(c_+np.clip(Y-24,0,9)*.5))&(Y>9)&(Y<32)&bool(cou);T[Mc]=2;T[Mc&(X<-c_*.35)&(Y>bas+2)]=3;T[Mc&(X>c_*.5)]=1
    T[Mc&(np.abs(X-1)<1)&(Y>bas+4)&(Y<27)]=1 if mm else 2
    # oreilles
    for sx in(-1,1):
        e=(((X-sx*(HW[CY]+1.2))/2.3)**2+((Y-.5)/(4.2*v['ea']))**2<1)&~M;T[e]=3 if sx<0 else 2;T[e&(np.abs(X-sx*(HW[CY]+1))<1)&(np.abs(Y)<2)]=1
    b0=4 if mm else 5
    if p in('mort','pale','claire') or mm==0 and Z>1: b0=4
    u=X/np.maximum(hw,1);t=np.full((h,w),b0);el=lambda x,y,a,b:((X-x)/a)**2+((Y-y)/b)**2<1
    t[u>.34+.10*np.sin(Y*.35)]-=1;t[u>.80]-=1;t[(u<-.88)&(Y>-14)]-=1
    ex=6.5+(1 if v['es']>.6 else -1 if v['es']<-.6 else 0)*.5;exi=int(round(ex+.01))
    if mm: t[el(-4,-12,6,3.4)]=b0+1;t[el(-5,-13,3,1.4)]=min(6,b0+2)
    else: t[el(-4,-11.5,5.5,4)]=b0+1;t[el(-5,-12.6,2.6,1.6)]=6
    t[(Y>bas-1.6)]-=1;t[el(-7.4,6,3.6,2.2)&(u>-.86)]=min(6,b0+1);t[el(-8,5.4,1.9,1.1)]=6
    creux=v['cr'] or age
    if mm or creux: t[(u<-.5)&(u>-.86)&(Y>9)&(Y<14*fl)]-=1;t[(u>.42)&(u<.8)&(Y>8)&(Y<14*fl)]-=1
    if creux: t[el(-9.4,10,2.4,2.6)|el(9.2,10,2.6,2.8)]-=1
    if mm:
        for sx in(-1,1): t[el(sx*exi,-3.6,4.6,2.2)]-=1
    t[el(-1,bas-3,2.6,1.4)]=min(6,b0+1)
    T=np.where(M,np.clip(t,1,6),T);A=M|(T>0);C=np.zeros((h,w,3))
    for i in range(1,7): C[T==i]=P[i]
    if v['fo']: C[CY+bas-2:CY+bas,CX]=P[2]
    if not mm and p not in('mort','pale') and not v['pl']:
        for sx in(-1,1): q=el(sx*8.6,7.4,3.2,1.7)&M;C[q]=C[q]*.82+np.array([214,84,84])*.18
    # contour, un peu moins dur du cote eclaire
    D=A|np.roll(A,1,0)|np.roll(A,-1,0)|np.roll(A,1,1)|np.roll(A,-1,1);ct=D&~A;C[ct]=n;A=D
    bm=M&(Y>bas-1)&False
    tr=(Y>bas)&(Y<=bas+1)&(np.abs(X)<=np.round(np.interp(bas,[a for a,_ in K],[b for _,b in K]))+1);C[tr&A]=n
    for y in range(int(6*fl),bas+1): 
        r=int(round(HW[y+CY]))+1;q=(np.abs(X)==r)&(Y==y);C[q]=n;A|=q
    def pose(L_,x0,y0,D_,mir=False,garde=()):
        for j,l in enumerate(L_):
            q=l[::-1] if mir else l
            for i,c in enumerate(q):
                if c=='.' or c not in D_: continue
                a,b=x0+i+CX,y0+j+CY
                if 0<=a<w and 0<=b<h: C[b,a]=D_[c]
    ds=max(1,b0-2);peau={'a':P[1],'b':P[2],'c':P[max(1,b0-1)],'d':P[b0],'e':P[min(6,b0+1)],'f':P[6],'l':P[min(6,b0+1)]}
    # yeux
    o=[('grandsyeux','_grand'),('percants','_percant'),('amande','_amande'),('petitsyeux','_petit'),('petitsyeux','_percant'),('lourds','_lourd'),('tombants','_tombant'),('serres','_petit')]
    E_=SP_[id(YEUX)]['clos'] if ferme else choix(YEUX,sexe,mots,o,sexe)
    lash=next(j for j,l in enumerate(E_) if 'k' in l)
    for sx in(-1,1):
        x0=-exi-4 if sx<0 else exi-3;oy=-1-lash-(0 if ferme else 1)
        dd=dict(k=n,w=Bl[5],W=Bl[4],i=I_[2],I=I_[4],K=n,h=Bl[6],d=P[ds] if sx<0 else P[max(1,ds-0)],l=peau['l'] if sx<0 else P[b0])
        if lueur: dd.update(w=I_[5],W=I_[4],i=I_[5],I=I_[6],K=Bl[6],h=Bl[6],d=P[1])
        if cyclope: continue
        L_=[l for l in E_]
        if sx>0: # le reflet reste du cote de la lumiere
            L_=[l.replace('hKi','iKh') for l in L_]
        pose(L_,x0,oy,dd,mir=sx>0)
        # sourcils
        bi=int(round(np.clip(v['bi']+dur*.8,-2,3)));ba=1 if v['ba']>1 else -1 if v['ba']<-1 else 0;ep=v['bt']*(1.5 if mm else 1)
        yb=-7-(1 if any('grand' in m for m in mots) else 0)+(1 if mm and dur>1 else 0);cs=S_[2] if mm else S_[1] if so=='noir' else S_[2];hi=S_[4]
        long_=7 if mm else 8;d0=-1 if v['bj'] else 0
        for i in range(d0,long_+1):
            z=i/long_;yy_=yb-(1.6+ba*.8)*math.sin(min(1,max(0,z)*1.35)*math.pi*.62)+bi*(1-z)*.8-bi*z*.35+(1.4 if z>.85 else 0);xx_=exi-4+i
            th=2 if ep>1.15 and .0<=z<.8 else 1
            for q in range(th+(1 if ep>1.9 and .1<z<.6 else 0)): a,b=sx*xx_+CX,int(round(yy_))+q+CY;C[b,a]=(hi if mm and q==0 and .25<z<.6 and sx<0 else cs)
        if v['bj']: C[CY+yb+1,CX+sx]=cs*.5+P[3]*.5
        if age or v['lid']>.6 and mm: C[CY+4,CX+sx*(exi-1):CX+sx*(exi-1)+3]=P[ds]
    if cyclope:
        q=el(0,-5,8.4,5);C[q]=Bl[5];C[q&(Y<-7)]=Bl[3];C[el(0,-4.6,3.9,3.9)&q]=I_[3];C[el(-.4,-3.6,2.7,2.4)&q]=I_[5];C[el(0,-4.8,1.9,1.9)]=n;C[el(-1.6,-6.2,1.2,1.2)]=Bl[6];q2=el(0,-5,9.6,6.2)&~q;C[q2&(Y<-5)]=n;C[q2&(Y>=-5)]=P[ds]
        if ferme: C[el(0,-5,8.4,5)]=P[ds];C[(np.abs(Y+3)<1)&(np.abs(X)<8)]=n
        q3=el(0,-9.6,11.4,4.2)&~el(0,-7.4,11.4,4.);C[q3]=S_[2];C[q3&(X<0)&(Y<-12)]=S_[4]
    # nez
    no=[('aquilin','_aquilin'),('casse','_casse'),('retrousse','_retrousse'),('nezlarge','_large'),('nezfin','_fin'),('droit','_droit')]
    N_=choix(NEZ,sexe,mots,no,sexe+'_droit' if mm else 'f_fin');nl=1 if 'nezlong' in mots else -1 if 'petite' in mots and not mm and 'retrousse' in mots else 0
    if nl>0: N_=N_[:4]+[N_[4]]+N_[4:]
    pose(N_,-4,-3,peau);ny=-3+len(N_)-1
    # bouche
    bo=[('rieur','_rieur'),('narquois','_narquois'),('sourire','_sourire'),('triste','_triste'),('pulpeuse','_pulpeuse'),('levresfines','_fine'),('moue','_petite'),('moue','_triste'),('petite','_petite'),('petite','_fine'),('grande','_large')]
    B_=SP_[id(BOUCHES)]['m_cri'] if ouverte else choix(BOUCHES,sexe,mots,bo,sexe);mi=0 if ouverte else next(j for j,l in enumerate(B_) if 'm' in l and 'mmm' in l);by=int(round(ny+(bas-ny)*.43))-(2 if ouverte else 0)
    ld=dict(m=P[1]*.75 if mm else L[1]*.7+P[1]*.3,r=L[3]*.6+P[2]*.4 if mm else L[3]*.7+P[3]*.3,R=L[4]*.45+P[4]*.55 if mm else L[4]*.72+P[5]*.28,H=P[5]*.6+L[5]*.4 if mm else L[6]*.6+P[6]*.4,w=np.array(R['or'][5],float) if v.get('dents') else Bl[6]);ld.update(k=n,b=P[2],c=P[max(1,b0-(1 if mm else 2))],d=P[min(6,b0+1)])
    pose(B_,-5,by-mi,ld)
    if v['gr']: C[CY+by-1,CX+7]=P[1]
    if age:
        for sx in(-1,1):
            for j in range(5): C[CY+ny+j,CX+sx*(4+j//2+1)]=P[max(1,b0-1-(sx>0))]
        for y,x0,x1 in((-15,-6,5),(-12,-4,6)): C[CY+y,CX+x0:CX+x1]=P[b0-1]
        for sx in(-1,1): C[CY-1,CX+sx*(exi+5)]=P[ds];C[CY+1,CX+sx*(exi+5)]=P[ds]
    if dur>1.5 or v['bi']>1.2: C[CY-7:CY-4,CX-1]=P[ds];C[CY-7:CY-4,CX+1]=P[ds]
    return np.clip(C,0,255).astype(np.uint8),A,dict(by=by,bas=bas,ny=ny)
def epx(C,A):
    """agrandit x2 en gardant des bords nets (Scale2x)"""
    k=(C.astype(np.int32)@np.array([65536,256,1])+1)*A;q=np.pad(k,1,mode='edge');h_,g,d,b=q[:-2,1:-1],q[1:-1,:-2],q[1:-1,2:],q[2:,1:-1];h,w=A.shape;O=np.repeat(np.repeat(k,2,0),2,1);ok=(h_!=b)&(g!=d)
    O[::2,::2]=np.where(ok&(g==h_),g,k);O[::2,1::2]=np.where(ok&(h_==d),d,k);O[1::2,::2]=np.where(ok&(g==b),g,k);O[1::2,1::2]=np.where(ok&(b==d),d,k)
    a=O>0;O=np.maximum(O-1,0);return np.stack([O>>16,(O>>8)&255,O&255],2).astype(np.uint8),a
def minois(s,cx,cy,k=1,p='chair',iris='or',lev='rouge',so='noir',ferme=0,dur=0,bouche=1,age=0,masc=0,v=None,**kw):
    v=v or V0;ferme=ferme or bb.cligne(bb.CL['n']);bb.CL['n']+=1;C,A,q=tete_px(p,iris,lev,so,ferme,dur,age,masc,v,v.get('mots',()),**kw);f=k*Z;N=1
    while f>1.3*N and N<4: C,A=epx(C,A);N*=2
    f/=N;h,w=A.shape;H_,W_=int(round(h*f)),int(round(w*f))
    jy=np.minimum(((np.arange(H_)+.5)/f).astype(int),h-1);jx=np.minimum(((np.arange(W_)+.5)/f).astype(int),w-1);C=C[jy][:,jx];A=A[jy][:,jx]
    x0,y0=int(round(cx*Z-(CX+.5)*N*f)),int(round(cy*Z-(CY+.5)*N*f));a0,b0=max(0,x0),max(0,y0);a1,b1=min(s.c.shape[1],x0+W_),min(s.c.shape[0],y0+H_)
    if a1<=a0 or b1<=b0: return q
    A=A[b0-y0:b1-y0,a0-x0:a1-x0];C=C[b0-y0:b1-y0,a0-x0:a1-x0];s.c[b0:b1,a0:a1][A]=C[A]
    if hasattr(s,'a'): s.a[b0:b1,a0:a1]|=A
    return q
