import sys; from roche import *
q=sys.argv[1]; P=int(sys.argv[2]); t=time.time()
if q=='roche': c,z,m=rendre(P); np.savez('f_roche.npz',c=c.astype(np.float16),z=z.astype(np.float16),m=m)
else:
    V=bruit3(); print('bruit',round(time.time()-t,1),flush=True)
    a=dict(ciel=(0,0,W//P,2500//P,P,0,330.,-1150.,2560.,1180.,-300.,22.,7.2),terre=(400,1640,2200//P,820//P,P,3,350.,-120.,2560.,1150.,300.,14.,4.6),devant=(300,640,2400//P,720//P,P,1,330.,-60.,2560.,1000.,200.,14.,4.6),anneaux=(300,3560,2400//P,560//P,P,2,800.,-1300.,1500.,4350.,-150.,18.,4.6))[q]; np.save(f'f_{q}.npy',nuage(V,*a).astype(np.float16))
print(q,round(time.time()-t,1))
