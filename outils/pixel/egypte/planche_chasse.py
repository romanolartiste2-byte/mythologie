"""planche de controle des monstres caches : attend, touche. python3 planche_chasse.py <sortie.png>"""
from boss_base import *
from PIL import ImageFont
from chasse_a import A1
from chasse_b import A2
from chasse_c import A3
from chasse_d import A4
I_=[*A1,*A2,*A3,*A4];D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../img/boss');l,h=576,300
o=Image.new('RGB',(4*(l+8)+8,(len(I_)+1)//2*(h+26)+8),(18,16,24));d=ImageDraw.Draw(o);p=ImageFont.load_default(16)
for i,k in enumerate(I_):
    for j,z in enumerate('fh'): x,y=8+(i%2*2+j)*(l+8),6+i//2*(h+26);d.text((x+2,y),k+('' if z=='f' else ' (hit)'),(236,200,120),p);o.paste(Image.open(f'{D}/{k}-{z}.webp').convert('RGB').resize((l,h),0),(x,y+22))
o.save(sys.argv[1])
