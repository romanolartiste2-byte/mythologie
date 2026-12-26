from sdf import *
from fond import W, H, LO0, LA1, K, R1, R2, mercy, np
def pos(lo, la): return (np.radians(lo - LO0) * K, (mercy(LA1) - mercy(la)) * K)
def posR(R, lo, la): k = R['w'] / np.radians(R['larg']); return R['x'] + np.radians(lo - R['lo0']) * k, R['y'] + (mercy(R['la1']) - mercy(la)) * k
# lieu : longitude, latitude, taille, décalage de lisibilité
MAIN = dict(silla=(129.22, 35.84, 230, 0, 0), oki=(133.25, 36.2, 190, 0, 0), munakata=(130.45, 33.95, 170, -70, -60), dazaifu=(130.535, 33.52, 170, 20, 20), saga=(130.30, 33.25, 160, -70, 70), takachiho=(131.30, 32.71, 200, 10, 20), kasasa=(130.2, 31.42, 170, -40, 0), udo=(131.466, 31.65, 180, 60, 10), dannoura=(130.955, 33.965, 200, 10, -90), iyo=(132.77, 33.87, 160, 20, 20), kibitsu=(133.85, 34.67, 190, -20, -10), yashima=(134.10, 34.355, 170, 25, 40),
 himeji=(134.694, 34.839, 170, 0, -30), takasago=(134.80, 34.745, 140, 75, 70), tango=(135.25, 35.73, 180, 0, -20), kumano=(135.77, 33.84, 150, 40, 20), dojoji=(135.174, 33.914, 160, -30, 40), nachi=(135.89, 33.67, 0, 0, 0), ataka=(136.41, 36.42, 190, -20, 0), koshi=(137.86, 37.04, 190, 0, -10), suwa=(138.08, 36.0, 190, 0, 0), ikaho=(138.92, 36.49, 170, -10, 0), morinji=(139.55, 36.24, 170, 45, 10), fuji=(138.727, 35.36, 250, 0, 0), ashigara=(139.0, 35.32, 150, 100, -5), miho=(138.525, 34.995, 180, -40, 60), kamakura=(139.556, 35.326, 170, 70, 40), enoshima=(139.48, 35.30, 150, 0, 150), edo=(139.76, 35.69, 210, 50, -30), nasu=(140.0, 37.1, 200, 0, 0), hiraizumi=(141.11, 39.0, 210, 0, 0))
IZ = dict(izumo=(132.685, 35.402, 260, 10, 0), sanbe=(132.62, 35.14, 190, 20, 20), suga=(133.02, 35.34, 170, 0, 20), orochi=(133.18, 35.155, 220, 40, 30), mihocape=(133.32, 35.565, 200, 0, -20), yomi=(133.155, 35.435, 170, 40, 0), daisen=(133.546, 35.371, 220, 20, 0), inaba=(134.13, 35.525, 230, 0, 0))
KI = dict(oe=(135.11, 35.45, 200, 10, 40), ibuki=(136.406, 35.418, 190, 0, 30), kurama=(135.771, 35.118, 150, -60, -40), hiei=(135.834, 35.067, 140, 50, 0), kyoto=(135.76, 35.0, 180, -50, 10), fushimi=(135.773, 34.967, 160, 0, 125), mikami=(135.99, 35.03, 170, 90, 40), nobono=(136.47, 34.88, 160, 0, 0), ise=(136.725, 34.455, 210, -20, 10), sumiyoshi=(135.493, 34.612, 170, -10, -40), sakai=(135.488, 34.564, 160, -30, 80), shinoda=(135.44, 34.50, 130, 60, 150), katsuragi=(135.70, 34.45, 140, 20, 40), kashihara=(135.786, 34.488, 150, 60, -55), miwa=(135.853, 34.529, 150, 170, -10), yoshino=(135.858, 34.357, 170, 130, 80), awaji=(134.852, 34.46, 150, 50, 20))
MAIN['kumano'] = (135.77, 33.84, 150, 40, 20); MAIN['nachi'] = (135.89, 33.67, 170, 120, 60)
MAIN = {k: (a, b, int(c * 1.24), d, e) for k, (a, b, c, d, e) in MAIN.items()}; IZ = {k: (a, b, int(c * 1.28), d, e) for k, (a, b, c, d, e) in IZ.items()}; KI = {k: (a, b, int(c * 1.2), d, e) for k, (a, b, c, d, e) in KI.items()}
MAIN['navire'] = (127.6, 41.3, 420, 1930, 2700)
T = {k: v[2] for d in (MAIN, IZ, KI) for k, v in d.items() if v[2]}
XY = {k: (pos(v[0], v[1])[0] + v[3], pos(v[0], v[1])[1] + v[4]) for k, v in MAIN.items()} | {k: (posR(R2, v[0], v[1])[0] + v[3], posR(R2, v[0], v[1])[1] + v[4]) for k, v in IZ.items()} | {k: (posR(R1, v[0], v[1])[0] + v[3], posR(R1, v[0], v[1])[1] + v[4]) for k, v in KI.items()}
if __name__ == '__main__':
    from PIL import Image, ImageDraw
    A = Image.open('f_japon.png').convert('RGB')
    for q, R in (('kinki', R1), ('izumo', R2)): A.paste(Image.open(f'f_{q}.png').convert('RGB'), (R['x'], R['y']))
    D = ImageDraw.Draw(A)
    for k, (x, y) in XY.items():
        if k in T: L = T[k] * .42; D.ellipse([x - L, y - L * .9, x + L, y + L * .5], outline='red', width=5); D.text((x - 30, y - 10), k, fill='white', font_size=34)
    v = MAIN; A.thumbnail((1500, 1500)); A.save('v.png')
