import sys;from essai import *;from lieux3d import *
N=list(LISTE);i=int(sys.argv[1]);N=(sys.argv[2:] or N)[i*14:(i+1)*14]
print(i,N);planche([scene(n) for n in N],f'c{i}.png',5,300,300/126)
