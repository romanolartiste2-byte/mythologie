from chasse_jp import *
# ---- NUE : le toit du palais, a deux heures du matin
def nue_f(f):
    s=ciel('indigo',4.,1.2,96);etoiles(s,60,60,'soie',21);lune(s,34,24,15,'os',56)
    g=rr(12)
    for i in range(34): a,b,c=g.random(3);x,y=60+132*a,8+58*b;d=1.6*S(f,a*6);rond(s,x+d,y,13+9*c,7+4*c,'encre',8,cont=0,amb=1.7+.9*c,force=2.6)
    for i in range(9): x=66+14*i;s.meche((x,40+14*g.random()),(x-10,34+8*g.random()),(x-15+2*S(f,i),40+20*g.random()),5,1,'encre',3.6,0)
    toit(s,C,82,104,18,'jais',.2,'or',6.);return s
def singe_t(s,cx,cy,k,h,f,g=1.):
    """tete de macaque : face rouge en coeur, favoris gris"""
    F=lambda P:[(cx+a*k,cy+b*k) for a,b in P];M=lambda q,P:F([(q*a,b) for a,b in P]);e=fermes(h);G=(7+1.4*S(f,1))*g
    for q in(-1,1):
        for j in range(3):
            for i in range(10): u=math.radians(-100+20*i);r0=17-2.6*j;s.meche((cx+q*r0*.8*math.cos(u)*k,cy+r0*math.sin(u)*k),(cx+q*(r0+4)*math.cos(u+.1)*k,cy+(r0+4)*math.sin(u+.1)*k),(cx+q*(r0+8)*math.cos(u+.3)*k,cy+(r0+7)*math.sin(u+.3)*k),6*k,1,'tanuki',1.9+.8*j+(q<0)*.4)
        s.forme(M(q,[(14,-6),(18,-10),(21,-7),(20,0),(16,2)]),'macaque',3*k,amb=2.2+(q<0)*.4)
    if G>.5:
        s.forme(F([(-10,8),(10,8),(9,14+G),(4,18+G),(-4,18+G),(-9,14+G)]),'macaque',5*k,amb=2.);s.forme(F([(-7.6,9),(7.6,9),(6.6,13+G),(3,15.6+G),(-3,15.6+G),(-6.6,13+G)]),'noir',4*k,amb=.8,force=1);s.forme(F([(-4,11+G*.5),(4,11+G*.5),(3,15+G),(-3,15+G)]),'babou',3*k,cont=0,amb=2.6)
        [s.meche(*M(q,[(5.6,14+G),(6,10+G),(5.4,7+G)]),2.7*k,.7,'lin',4.6) for q in(-1,1)]
    s.forme(F([(0,-10),(6,-14.5),(13,-12),(15,-4),(12,4),(10,11),(4,13.4),(-4,13.4),(-10,11),(-12,4),(-15,-4),(-13,-12),(-6,-14.5)]),'macaque',9*k,amb=2.4,force=4.4)
    for i in range(9): u=(i-4)/4;s.meche(*F([(u*12,-9-3*(1-u*u)),(u*14,-17-3*(1-u*u)),(u*17+2,-22-5*(1-u*u)+2*(i%2))]),5.6*k,1,'tanuki',3-.4*u)
    for q in(-1,1):
        s.forme(M(q,[(2.6,-5),(6,-8),(12,-7),(12.6,-2),(8,1),(4,-.4)]),'noir',3,cont=0,amb=.8,force=1);x,y=cx+q*7.6*k,cy-3.4*k
        if e: s.ligne(M(q,[(4,-3),(8,-1.6),(12,-4)]),R['macaque'][5])
        else: s.pose(np.hypot((xx-x)*.86,yy-y)<3.1*k,'or',4.6+1.3*(yy>y)+BB*.4,0);s.pose(np.hypot(xx-x,yy-y)<1.15*k,'noir',1,0);s.px([x-1.4*k],[y-1.3*k],R['lin'][6])
        s.forme(M(q,[(1.4,-6),(6,-10.4),(14.4,-9.4),(14,-5.6),(8,-7),(3,-3)]),'macaque',3*k,amb=3.2+(q<0)*.4,force=3.6);[s.ligne(M(q,[(4+i*2.4,1.6+i*.4),(6.6+i*2,4+i*1.6),(6.4+i*1.6,8+i)]),R['macaque'][2]) for i in range(2)]
        s.meche(*M(q,[(5.2,11.6),(6,16),(5,20.4)]),3.2*k,.7,'lin',4.9)
    s.forme(F([(-2.2,-4),(2.2,-4),(3.6,3),(5,6),(0,7.8),(-5,6),(-3.6,3)]),'macaque',3*k,cont=0,amb=3.1,force=3.4);[s.px([cx+q*2*k,cx+q*2.6*k],[cy+5.8*k]*2,R['noir'][0]) for q in(-1,1)]
    s.ligne(F([(-10,11),(-5,10),(0,11),(5,10),(10,11)]),R['noir'][0]);[s.meche(*F([(a,11),(a,12.6),(a,14)]),1.9*k,1,'lin',4.7,0) for a in(-2.8,-.9,.9,2.8)]
def patte_t(s,P,w,ton,q):
    """patte de tigre : rayures, griffes"""
    for a,b,u,v in((P[0],P[1],w,w*.8),(P[1],P[2],w*.82,w*.62)):
        m=s.forme(capsule(a,b,u,v),'tigre',u*.95,amb=2.+ton,force=4.4);A,B=np.array(a),np.array(b);n=max(2,int(np.hypot(*(B-A))/6))
        for i in range(n): c=A+(B-A)*(i+.6)/n;d=(B-A)/np.hypot(*(B-A));N_=np.array([-d[1],d[0]]);z=np.zeros(SH,bool)
        for i in range(n):
            c=A+(B-A)*(i+.6)/n
            for e in(-1,1): s.meche(c+N_*e*u*.95,c+N_*e*u*.5+d*1.6,c+N_*e*u*.05+d*.4,3,.8,'noir',1.6,0)
    x,y=P[2];s.forme([(x-w*1.1,y-3),(x+w*1.1,y-3),(x+w*1.35,y+4),(x+w,y+7),(x-w,y+7),(x-w*1.35,y+4)],'tigre',5,amb=2.5+ton)
    for i in range(3): s.forme(capsule((x+(i-1)*w*.74,y+1),(x+(i-1)*w*.8,y+5.4),2.7,2.7),'tigre',2.6,amb=2.8+ton);s.meche((x+(i-1)*w*.8,y+6.4),(x+(i-1)*w*.84+q*.6,y+9),(x+(i-1)*w*.84+q*.2,y+11.4),2.6,.7,'os',4.4)
def nue(f,h=0):
    s=Toile(W,H);b=1.1*S(f);d=1.6*S(f,2)
    corps(s,[(150,74),(172,70),(182,52),(170,36),(156,34+d),(148,26+d)],7,5,'verre','peste',-1,n=200);tete_serp(s,142,20+d,.8,-1,0 if h else .7,h,'verre','peste',-6,f=f)
    patte_t(s,[(140,62+b),(156,72),(150,82)],8.4,-.2,1);patte_t(s,[(120,66+b),(124,76),(122,86)],7.6,-.5,1)
    m=s.forme([(66,50+b),(84,36+b),(112,32+b),(140,40+b),(154,58+b),(148,74+b),(124,82),(92,82),(68,74+b)],'tanuki',22,amb=2.,force=4.6);g=rr(4)
    for i in range(80): a,c,e=g.random(3);x,y=74+76*a,40+b+38*c;(m[int(y*Z),int(x*Z)] and s.meche((x,y),(x+4,y+1),(x+7,y+4+2*e),2.6,.7,'tanuki',2.1+1.9*e-1.6*c,0))
    patte_t(s,[(100,58+b),(104,74),(94,84)],9.4,.2,-1);patte_t(s,[(58,58+b),(42,70),(40,84)],9.6,.4,-1)
    singe_t(s,72,42+b,1.24,h,f,0 if h else 1);return s
def nue_d(s,f):
    # la fleche de Yorimasa part du jardin
    x,y=22+1.5*S(f),62;a=math.radians(-34);u=np.array([math.cos(a),math.sin(a)]);p=np.array([x,y]);s.meche(p-u*22,p,p+u*12,1.6,1.4,'os',4,1,False);s.meche(p+u*11,p+u*15,p+u*20,4.4,.7,'argent',4.4)
    for i in range(4): q=p-u*(20-3*i);[s.meche(q,q+np.array([-u[1],u[0]])*e*2-u*2,q+np.array([-u[1],u[0]])*e*3.8-u*5,2.6,.8,'lin' if i%2 else 'laque',4) for e in(-1,1)]
# ---- OMUKADE : le mille-pattes enroule autour du mont Mikami
def omu_f(f):
    s=ciel('indigo',3.6,1.1,80);etoiles(s,70,50,'soie',31);nuage_or(s,30,14,44);nuage_or(s,172,10,40)
    crete(s,66,14,'jais',2.6,33,9);m=s.forme([(14,84),(46,52),(70,22),(82,14),(94,20),(116,48),(152,84)],'mousse',26,amb=1.7,force=4,grain=.3);g=rr(8)
    for i in range(110):
        a,c,e=g.random(3);x,y=18+130*a,18+64*c
        if m[int(y*Z),int(x*Z)]: s.meche((x,y+3),(x-.6,y),(x,y-4-2*e),5,.8,'mousse',1.5+1.3*e+(x<76)*.7,0)
    vagues(s,84,f,'indigo',2.4,10);return s
def pattes_m(s,Q,i0,i1,pas,w,l,f,r='tigre',c=(-1,1)):
    D=np.gradient(Q,axis=0);D/=np.linalg.norm(D,axis=1,keepdims=True)+1e-6
    for i in range(i0,i1,pas):
        n=np.array([-D[i][1],D[i][0]]);z=math.sin(i*.8+f*math.pi/4)*.35
        for q in c: p=Q[i]+n*q*w*.8;a=p+n*q*l*.6+D[i]*z*l;e=p+n*q*l+D[i]*(z*l-l*.45);s.meche(p,a,e,3.,.8,r,3.2-.5*(q>0))
def tronc_m(s,P,w0,w1,n,f,l=9,t=0,pas=5):
    Q=spl(P,n);pattes_m(s,Q,3,n-2,pas,(w0+w1)/2,l,f);corps(s,P,w0,w1,'laque','tigre',1,False,n=n,ton=t);D=np.gradient(Q,axis=0);D/=np.linalg.norm(D,axis=1,keepdims=True)+1e-6
    for i in range(3,n-2,pas): w=w0+(w1-w0)*i/n;N_=np.array([-D[i][1],D[i][0]]);s.meche(Q[i]-N_*w*.96,Q[i]+D[i]*1.8,Q[i]+N_*w*.96,1.5,1.3,'laque',1.,0,False);s.meche(Q[i]-N_*w*.5-D[i]*1.6,Q[i]-N_*w*.2-D[i]*.6,Q[i]+N_*w*.1-D[i]*1.5,1.5,.8,'laque',5.4+t,0)
    return Q
def omu(f,h=0):
    s=Toile(W,H);b=1.2*S(f);e=fermes(h)
    tronc_m(s,[(70,20),(84,17),(98,24)],3,4,40,f,6,-.6);tronc_m(s,[(52,44),(76,38),(104,38),(116,46)],4.6,5.6,70,f,8,-.3);tronc_m(s,[(30,70),(56,62),(92,60),(128,66),(140,72)],6,8,90,f,10,0)
    tronc_m(s,[(196,96),(180,86),(172,66),(168,46),(156,34+b)],12,12.6,64,f,17,.3,7)
    # la tete, de face, sur le lac
    cx,cy,k=140,40+b,1.;F=lambda P:[(cx+a*k,cy+c*k) for a,c in P];M=lambda q,P:F([(q*a,c) for a,c in P])
    for q in(-1,1): s.meche(*M(q,[(9,-16),(20,-34+2*S(f,q)),(44,-30+3*S(f,q+1))]),3.4,1,'tigre',3.4);[s.ligne(M(q,[(16+5*i,-26-1.4*i),(17+5*i,-23-1.4*i)]),R['tigre'][1]) for i in range(4)]
    s.forme(F([(-14,8),(14,8),(12,24),(5,30),(-5,30),(-12,24)]),'noir',6,amb=1.,force=1.4);s.forme(F([(-7,14),(7,14),(5,24),(-5,24)]),'gueule',5,cont=0,amb=1.8)
    [s.meche(*F([(a,12),(a*.96,17),(a*.8,21)]),3,.8,'os',4.4,0) for a in(-7.4,-2.6,2.6,7.4)]
    s.forme(F([(-12,-20),(0,-23),(12,-20),(21,-9),(22,4),(15,12),(6,15),(-6,15),(-15,12),(-22,4),(-21,-9)]),'laque',14,amb=2.4,force=4.8);s.forme(F([(-3,-22),(3,-22),(4,6),(0,12),(-4,6)]),'laque',4,cont=0,amb=3.,force=3.2)
    for q in(-1,1):
        o=0 if h else 5+1.6*S(f,1);s.meche(*M(q,[(17,8),(27+o,24),(4+o,37)]),10,1.4,'tigre',2.9);s.ligne(M(q,[(20,13),(22+o,22),(13+o,31)]),R['tigre'][6]);s.meche(*M(q,[(9+o,34),(6+o,36),(3+o,37.4)]),3.4,.8,'noir',1.8,0)
        rond(s,cx+q*12*k,cy-3*k,7.4,7,'noir',5,amb=1.2);x,y=cx+q*12*k,cy-3*k
        if e: s.ligne([(x-5,y),(x,y+2),(x+5,y)],R['braise'][4])
        else: m=np.hypot(xx-x,yy-y)<5.9;s.pose(m,'braise',3.4+2.4*np.clip(1-np.hypot(xx-x,yy-y)/5,0,1)+BB*.5,0);s.pose(np.hypot((xx-x)*2.2,yy-y)<3.4,'noir',1,0);s.px([x-2.6],[y-2.8],R['lin'][6])
        s.meche(*M(q,[(3,-7),(11,-16),(22,-11)]),5,1.4,'laque',4+(q<0)*.4)
        for i in range(3): s.ligne(M(q,[(4+3*i,4+i*.4),(6+3.6*i,9)]),R['laque'][1])
    return s
def omu_d(s,f):
    for q in(-1,1): halo(s,140+q*12,37+1.2*S(f),17,14,(255,130,40),.35+.08*S(f,q))
    # le pont de Seta et l'archer
    P=[(-6,86),(14,78),(38,76),(62,82)];Q=spl(P,40);[s.forme([(x-1,y),(x+1,y),(x+1,102),(x-1,102)],'laque',1.4,lisse=False,amb=2) for x,y in Q[4::9]];s.forme([tuple(p) for p in Q]+[(x,y+3.6) for x,y in Q[::-1]],'laque',2,lisse=False,amb=2.6);[s.forme([(x-.9,y-7),(x+.9,y-7),(x+.9,y),(x-.9,y)],'laque',1.2,lisse=False,amb=2.8) for x,y in Q[2::6]];s.ligne([(x,y-6) for x,y in Q],R['laque'][5])
    x,y=36,75;s.forme([(x-4.6,y-13),(x+4,y-13),(x+6,y+1),(x-7,y+1)],'indigo',4,amb=2.8);[s.ligne([(x-5+i*.4,y-10+2.6*i),(x+4.6,y-10+2.6*i)],R['or'][4]) for i in range(4)];s.forme(capsule((x,y-17),(x,y-15),3.2,3),'porc',3,amb=3);s.forme([(x-5,y-17),(x-3,y-22),(x+3,y-22),(x+5,y-17)],'jais',3,amb=2.6);[s.meche((x+q,y-21),(x+q*4,y-24),(x+q*3.4,y-28),1.8,.7,'or',4) for q in(-1,1)]
    s.ligne([(x+3,y-10),(x+13,y-14)],R['porc'][4],3);[s.ligne([(x+13+3*math.cos(u)-2,y-14+11*math.sin(u)),(x+13+3*math.cos(u+.25)-2,y-14+11*math.sin(u+.25))],R['laque'][4],2) for u in np.linspace(-1.5,1.3,12)];s.ligne([(x+2,y-10),(x+22,y-18)],R['os'][6]);s.px([x+22,x+23],[y-18]*2,R['ecume'][6])
A1={'nue':(nue_f,nue,nue_d),'giant-centipede':(omu_f,omu,omu_d)}
if __name__=='__main__': sauve(A1,sys.argv[2:])
