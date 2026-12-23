import sys
sys.argv=['x','x'];src=open('flamme.py').read().split('L=[')[0];exec(src)
from scipy import ndimage as nd
L=[np.array(un(f)) for f in range(8)];a=L[1];h,w=a.shape[:2];v=np.stack(L).astype(float)[...,:].std(0).max(2)/40;v=np.clip(nd.gaussian_filter(np.minimum(v,1),2)*1.6,0,1);v[int(h*.72):]=0
v=nd.gaussian_filter(v,(2,1));v=np.round(np.clip(v,0,1)*12)/12;z=np.zeros_like(a)
Image.fromarray(np.vstack([np.hstack([a,z]),np.hstack([z,np.dstack([v*255,v*0+255,v*0,np.full(v.shape,255)]).astype(np.uint8)])]),'RGBA').save('flamme.webp',lossless=True,quality=95,method=5);print(a.shape)
