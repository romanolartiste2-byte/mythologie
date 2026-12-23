"""feu de la serie de jours : petit brasier anime, fond transparent. python3 flamme.py <dossier>"""
import sys
from bb import *
from PIL import Image
def un(f):
    s=Toile(48,60);flammes(s,18,30,44,46,f,3,11);flammes(s,9,39,44,33,f,7,5);flammes(s,12,36,45,20,f,6,3)
    for x,w in((13,9),(24,12),(35,9)): s.forme([(x-w/2,42),(x,37),(x+w/2,42),(x,47)],'brun',3,amb=2.2)
    s.forme([(6,43),(42,43),(38,51),(30,55),(18,55),(10,51)],'bronze',5,amb=2.2,force=4)
    s.forme([(4,41),(44,41),(44,45),(4,45)],'or',2,lisse=False,amb=2.8)
    for x in(13,24,35): s.forme([(x-1.6,48),(x,46.4),(x+1.6,48),(x,49.6)],'rouge',1.5,amb=3.4)
    s.forme([(17,54),(31,54),(33,59),(15,59)],'bronze',3,lisse=False,amb=1.8)
    a=np.dstack([s.c,s.a.astype(np.uint8)*255]);return Image.fromarray(a,'RGBA').resize((s.PW*2,s.PH*2),0)
L=[un(f) for f in range(8)];D=sys.argv[1]
L[0].save(D+'/flamme.webp',save_all=True,append_images=L[1:],duration=120,loop=0,lossless=True,quality=80,method=6);L[1].save(D+'/flamme-f.webp',lossless=True,quality=90,method=6)
