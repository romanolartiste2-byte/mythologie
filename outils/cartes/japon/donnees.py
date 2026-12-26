import numpy as np,sys
from relief import mosaique
Z=dict(japon=(8,126.5,146,29.5,42.6),kinki=(10,134.6,137.2,33.4,35.6),izumo=(10,132.3,134.6,34.7,35.75))
for n in sys.argv[1:]:
    a=Z[n];M,x,y=mosaique(*a);np.savez(n+'.npz',M=M.astype(np.float32),x=x,y=y,z=a[0]);print(n,M.shape,M.min(),M.max())
