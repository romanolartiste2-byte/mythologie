import numpy as np, math, os, urllib.request, io, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
def tuile(z,x,y):
    f=f'tuiles/{z}_{x}_{y}.png'
    if not os.path.exists(f):
        for k in range(5):
            try:
                b=urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png',timeout=30).read(); open(f,'wb').write(b); break
            except Exception as e: err=e
        else: raise err
    a=np.asarray(Image.open(f).convert('RGB')).astype(np.float32)
    return a[...,0]*256+a[...,1]+a[...,2]/256-32768
def merc(lon,lat,z):
    n=256*2**z; s=np.sin(np.radians(lat)); return (lon+180)/360*n,(0.5-np.log((1+s)/(1-s))/(4*np.pi))*n
def mosaique(z,lo0,lo1,la0,la1):
    x0,y0=merc(lo0,la1,z); x1,y1=merc(lo1,la0,z)
    X0,Y0,X1,Y1=int(x0//256),int(y0//256),int(x1//256),int(y1//256)
    L=[(x,y) for x in range(X0,X1+1) for y in range(Y0,Y1+1)]
    M=np.zeros(((Y1-Y0+1)*256,(X1-X0+1)*256),np.float32)
    with ThreadPoolExecutor(24) as ex:
        for (x,y),t in zip(L,ex.map(lambda p:tuile(z,*p),L)): M[(y-Y0)*256:(y-Y0+1)*256,(x-X0)*256:(x-X0+1)*256]=t
    return M,X0*256,Y0*256
if __name__=='__main__':
    for n,a in dict(med=(8,7,45.2,31,47.6),grece=(9,19,29.6,34.4,42),nord=(7,-32,40,46,73)).items():
        M,x,y=mosaique(*a); np.savez(f'{n}.npz',M=M.astype(np.float32),x=x,y=y,z=a[0]); print(n,M.shape,M.min(),M.max())
