# Planche verticale « duat » : Nout, Chou et Geb, puis les douze heures de la nuit (Amdouat) creusées dans la roche. python duat.py [réduction]
import json
from moteur import *
import figures as F
RD = int(sys.argv[1]) if len(sys.argv) > 1 else 1   # 1 : plein format ; 2 ou 3 : essai rapide
W, H, Y0, E, PH = 3000, 4800, 1420, 1.25, 52; sp, cp = math.sin(math.radians(PH)), math.cos(math.radians(PH)); MUR = 116.
NX, NZ = int(W / E), int((H - Y0) / E / sp) + 150; s = Scene(NX, NZ, seed=5); PX, PY = s.X * E, Y0 + s.Z * E * sp
n1, n2, n3, n4 = bruit(NZ, NX, 260, 5, 1), bruit(NZ, NX, 60, 4, 2), bruit(NZ, NX, 14, 3, 3), bruit(NZ, NX, 4, 2, 4)
g = lambda x, y: (x / E, (y - Y0) / E / sp)   # écran -> sol
SAL = dict(h1=(500, 1905, 350, 125), h2=(790, 2275, 345, 135), h3=(440, 2650, 330, 130), h4=(800, 3035, 335, 125), h5=(450, 3470, 345, 175), h6=(1500, 4330, 540, 200), h7=(2430, 4235, 390, 170), h8=(2580, 3795, 320, 120), h9=(2230, 3440, 320, 115), h10=(2590, 3075, 320, 118), h11=(2215, 2720, 320, 120), h12=(2560, 2340, 340, 118), portes=(1500, 2030, 235, 270), juge=(1500, 2600, 385, 175), feu=(1500, 3060, 330, 140), roseaux=(1500, 3640, 440, 260))
dist = np.full((NZ, NX), 1e4, np.float32)
for k, (x, y, rx, ry) in SAL.items():
    q = np.abs((PX - x) / rx) ** 2.6 + np.abs((PY - y) / ry) ** 2.6; dist = np.minimum(dist, (q ** (1 / 2.6) - 1) * min(rx, ry / sp) / E)
def chemin(P, n=24): return F.cr(P, n, False)
FL = [chemin([(330, 1600), (360, 1760), (500, 1915), (860, 1990), (1010, 2150), (790, 2290), (420, 2360), (280, 2510), (440, 2665), (860, 2730), (1010, 2900), (800, 3050), (430, 3130), (250, 3290), (330, 3500), (520, 3640), (560, 3850), (760, 4060), (1080, 4260), (1500, 4400), (1950, 4390), (2330, 4320), (2700, 4210), (2760, 4000), (2560, 3820), (2200, 3700), (2040, 3560), (2230, 3460), (2600, 3340), (2780, 3200), (2590, 3095), (2200, 3000), (2040, 2850), (2215, 2740), (2570, 2620), (2780, 2470), (2560, 2360), (2280, 2240), (2300, 2080), (2560, 1960), (2660, 1800), (2680, 1600)], 20)]
COUL = [chemin(p) for p in ([(850, 2000), (1150, 1900), (1500, 1840)], [(1500, 1800), (1500, 2100), (1500, 2600)], [(1500, 2700), (1500, 3060)], [(1500, 3060), (1500, 3640)], [(1500, 3860), (1500, 4200)], [(1850, 2620), (1960, 2660), (2060, 2700)])]
def trace(L, w):
    a = Image.new('L', (NX, NZ), 255); D = ImageDraw.Draw(a)
    for P in L: D.line([g(*p) for p in P], fill=0, width=1)
    return nd.distance_transform_edt(np.asarray(a) > 0).astype(np.float32) - w
riv = trace(FL, 0); dist = np.minimum(dist, np.minimum(riv - 50 - 8 * n1, trace(COUL, 34))) + 7 * n2 + .9 * n3
sol = dist < 0; bas = ss(4615, 4665, PY + 16 * n1); haut = ss(1660, 1610, PY + 16 * n2)
# roche de nuit : crêtes, strates et veines d'or
cre = 1 - np.abs(n1); cre2 = 1 - np.abs(bruit(NZ, NX, 90, 5, 8)); roc = MUR + 26 * cre2 * ss(0, 60, dist) + 40 * np.clip(cre, 0, 1) * ss(30, 150, dist) + 2.2 * n3 * ss(3, 14, dist) + .45 * n4; roc = roc * (1 - bas) - 6 * bas
s.h = np.where(sol, 1.2 * n3 + 1.0 * n4 + 3, roc).astype(np.float32); s.m = np.where(~sol & (dist < 4) & (bas < .02) & (haut < .02), MUR, 0).astype(np.float32)
c = ramp(n1 * .5 + n2 * .35 + .5, [(-.4, hx('1c2a58')), (.2, hx('2f3f7c')), (.6, hx('46508c')), (1.1, hx('665c92')), (1.6, hx('8a749c'))]); c *= (1 + .12 * n3 + .07 * n4 + .10 * np.sin(PY / 13 + 4 * n1 + PX / 90))[..., None]
ve = np.exp(-(np.abs(bruit(NZ, NX, 190, 4, 12)) / .034) ** 2) * ss(-.9, .2, n2) * ss(6, 26, dist); c = c * (1 - ve[..., None]) + np.array(hx(OR)) * 1.1 * ve[..., None]; s.e += (ve[..., None] * np.array([.20, .13, .035])).astype(np.float32)
li = ss(0, 1.5, dist) * ss(9, 6, dist); c = c * (1 - li[..., None]) + np.array(hx(OR)) * 1.15 * li[..., None]; s.e += (li[..., None] * np.array([.16, .10, .03])).astype(np.float32)
fl = ramp(n2 * .5 + .5, [(-.3, hx('8a7452')), (.5, hx('b0966a')), (1.3, hx('cdb482'))]) * (1 + .09 * n3 + .08 * n4)[..., None]; c = np.where(sol[..., None], fl, c)
# surface de la terre : désert, vallée verte
su = haut > .5; pay = ramp(n1 * .5 + n2 * .3 + .5, [(-.3, hx('b98a4a')), (.5, hx('d9ae62')), (1.2, hx('edc67c'))]) * (1 + .06 * n3)[..., None]; vert = ss(560, 380, np.abs(PX - 1500 - 60 * n1)) * ss(1640, 1590, PY); nil = np.abs(PX - 1500 - 90 * np.sin(PY / 46) - 24 * n2) < 34
pay = pay * (1 - vert[..., None]) + np.array(hx('4f8f48')) * (1 + .18 * n3 + .14 * n4)[..., None] * vert[..., None]; c = np.where(su[..., None], pay, c); s.h = np.where(su, MUR + 34 + 4 * n2 + 5 * np.sin(PX / 40 + 2 * n1 + PY / 9) * (1 - vert) * .5, s.h).astype(np.float32); s.w[su & nil & (PY < 1600)] = 1; s.h[su & nil & (PY < 1600)] = MUR + 31; c[su & nil & (PY < 1600)] = hx('3f9ad0')
ban = ~su & (haut > .02); c[ban] = np.array(hx('a5683c')); s.c = c.astype(np.float32); s.m[su] = 0; s.e[su | ban] = 0
# eaux de Noun tout en bas, et fleuve de la nuit
def eau(k, coul, niv=0., em=(0, 0, 0), am=.9):
    s.h[k] = (niv + am * (n4 + .8 * n3 + .9 * np.sin(PY / 7 + 1.4 * np.sin(PX / 21) + n2)))[k]; s.w[k] = 1; s.c[k] = (np.array(hx(coul)) * (1 + .10 * n3 + .16 * np.sin(PY / 9 + 2 * np.sin(PX / 16)))[..., None])[k]; s.e[k] = np.array(em, np.float32); s.m[k] = 0
nun = bas > .55; eau(nun, '16255e', -6, (.015, .035, .10), 1.2)
sec = ss(1, .9, ((PX - 800) / 420) ** 2 + ((PY - 3040) / 190) ** 2)   # Rosetau : le fleuve disparaît dans le sable
r1 = (riv < 27 * (1 - .92 * sec) + 4 * n2) & (sol | (riv < 30)) & ~su & ~nun; eau(r1, '2f78c8', -2, (.012, .05, .12)); rive = sol & ~r1 & (riv < 44 + 6 * n2) & (sec < .5); s.c[rive] = (np.array(hx('6f8a5a')) * (1 + .1 * n3)[..., None])[rive]
def dans(k, f=1., e=2.6, b=.05): x, y, rx, ry = SAL[k]; return (np.abs((PX - x) / rx) ** e + np.abs((PY - y) / ry) ** e) ** (1 / e) + b * n2 < f
def teinte(k, coul, a=.7, f=1.): m = dans(k, f) & (s.w < .5) & sol; s.c[m] = s.c[m] * (1 - a) + (np.array(hx(coul)) * (1 + .1 * n3 + .08 * n4)[..., None])[m] * a
def lam(x, y, z, coul, p, f=1.): q = g(x, y); s.lam.append((q[0], z, q[1], *(np.array(hx(coul)) ** 1.4 * f * 1.35), p))
def torche(x, y, f=1.): a, b = g(x, y); s.disque(a, b, 2.4, 20, '7a5530'); s.disque(a, b, 4.6, 24, 'ffb040', b=s.base(a, b) - 20 if 0 else 0, dome=6, em=(1.5, .75, .18)); lam(x, y, 40, 'ffb45a', 62, 1.5 * f)
def momie(x, y, h=24, c='efe6cc', t='3f8f5c', cou='f4ecd4'): a, b = g(x, y); s.disque(a, b, h * .20, h * .72, c, b=0, dome=3); s.disque(a, b, h * .15, h * .86, t, b=0, dome=3); s.disque(a, b, h * .11, h * 1.12, cou, b=0, dome=3)
r = np.random.default_rng(9)
# --- surface : horizons (akhet), pyramides, butte première
def mont(x, y, rx, ry, h, c='b0663c'):
    d = np.hypot((PX - x) / rx, (PY - y) / ry); t = h * np.clip(1 - d, 0, 1) ** .85 * (1 + .16 * np.abs(n3) + .1 * n2); k = t > 3; s.h = np.where(k, np.maximum(s.h, MUR + 30 + t), s.h).astype(np.float32); s.c[k] = (np.array(hx(c)) * (1 + .12 * np.sin(s.h / 5 + n2) + .1 * n3)[..., None])[k]; s.w[k] = 0; s.m[k] = 0
for x, k in ((150, 1), (560, 1), (2500, 1), (2900, 1)): mont(x, 1545, 175, 70, 150, 'b9683e' if x < 1500 else 'd39a4e')
for x, y, L in ((880, 1530, 62), (965, 1560, 48), (1035, 1582, 30)): a, b = g(x, y); s.pyramide(a, b, L, L * .72, b=MUR + 33)
a, b = g(1960, 1545); s.disque(a, b, 60, MUR + 33 + 10, '4a6f9a', b=0); s.w[np.hypot(s.X - a, s.Z - b) < 60] = 1; s.disque(a, b, 40, MUR + 52, '2a1f2a', b=0, dome=12); s.pyramide(a, b, 26, 30, 'e9bd55', b=MUR + 62)
for x, y in ((1230, 1560), (1290, 1520), (1650, 1550), (1710, 1590), (1180, 1600), (1760, 1530), (1330, 1590), (1640, 1600), (1100, 1545)): a, b = g(x, y); s.palmier(a, b, 34, 13)
# --- portes entre les heures et sept portes de l'Osiris
def porte(x, y, L=120, H=62, c='d8bd84'): a, b = g(x, y); z = s._f(a, b, L * .55); s.pylone(a, b, L, H, c, mat=False, porte=.34, ep=16)
for i in range(7):
    y, x = 1838 + i * 68, 1500 + 62 * (-1) ** i; a, b = g(x, y); porte(x, y, 168, 54, ('e4cf9c', 'd98a5a', '6fb8b0', 'e4cf9c', '8f8fd0', 'd98a5a', 'e9c35a')[i]); s.bloc(a, b + 8, 32, 5, 26, '2a1420', b=0, em=(1.0, .55, .12)); lam(x, y + 26, 26, 'ffc060', 58, 1.5)
    s.boudin([(a - 50, b + 20), (a - 40, b + 24), (a - 30, b + 17), (a - 18, b + 22), (a - 10, b + 18)], [1, 2.4, 2.8, 2.6, 2.4], lambda u, v: np.where((np.sin(u * 1.3) > 0)[..., None], hx('c4502e'), hx('e9bd55')))
torche(1310, 1960); torche(1690, 2030); torche(1310, 2130)
# h1 : l'entrée, babouins et cobras lumineux
porte(300, 1838, 150, 70); torche(250, 1960); torche(760, 1900); lam(500, 1890, 70, 'ffcf80', 110, 1.1)
# h2 : Wernès, champs de céréales
teinte('h2', '5f9a48', .85)
for _ in range(620):
    x, y = r.uniform(460, 1120), r.uniform(2150, 2400); a, b = g(x, y)
    if dans('h2', .93)[int(b), int(a)] and s.w[int(b), int(a)] < .5: s.touffe(a, b, r.uniform(2, 3.4), r.uniform(7, 14), ('d9b04a', '8fae4a', 'e6c665')[r.integers(3)], .1)
lam(640, 2230, 80, 'ffe08a', 120, 1.25); lam(980, 2290, 80, 'b8f08a', 110, 1.)
# h3 : les eaux d'Osiris
k = dans('h3', .86) & sol; eau(k, '2a86b8', -1, (.01, .06, .10))
for x, y in ((240, 2610), (330, 2720), (560, 2600), (655, 2700), (440, 2590)): a, b = g(x, y); s.disque(a, b, 26, 5, '6f8a4a', b=0); [momie(x + q, y, 27) for q in (-16, 0, 16)]
lam(330, 2640, 70, '6fd8e8', 120, 1.3); lam(580, 2660, 70, 'a8e8c0', 110, 1.1); torche(715, 2600, .7)
# h4 : Rosetau, sable et chemin en zigzag barré de feu
teinte('h4', 'e0b468', .95); m = dans('h4') & (s.w < .5); s.h[m] += (3.2 * np.sin(PX / 11 + PY / 20 + 2 * n1))[m]
P = [(500, 2970), (600, 3085), (690, 2975), (790, 3090), (890, 2975), (985, 3085), (1080, 3000)]; d = trace([np.array(P, float)], 0); k = (d < 13) & dans('h4', 1.05); s.h[k] = 1; s.c[k] = hx('2f2440'); k = (d >= 13) & (d < 17) & dans('h4', 1.0); s.h[k] = 15; s.c[k] = hx('c98f4e')
def serp(P, R, c1, c2, h0=0., f=.5, em=None, z=1.): q = np.array([g(*p) for p in F.cr(P, 12, False)]); n = len(q); u = np.linspace(0, 1, n); rr = R * np.minimum(1, np.minimum(.12 + u * 7, .75 + (1 - u) * 5)) ; s.boudin(q, rr, lambda a, v: np.where(((np.sin(a * f) > .1) & (np.abs(v) < .72))[..., None], np.array(hx(c1)), np.array(hx(c2))) * (1.1 - .35 * v * v)[..., None], h0, em); return q[-1]
serp([(560, 2985), (620, 2960), (680, 3000), (740, 2965)], 4.5, 'c4502e', 'e9bd55'); serp([(850, 3110), (900, 3080), (950, 3115), (1010, 3090)], 4.5, '35b3ad', 'e9bd55')
a, b = g(745, 3030); s.disque(a, b, 7, 6, 'ff6a20', b=0, dome=12, em=(1.6, .5, .08)); lam(745, 3030, 26, 'ff7a30', 60, 2.); lam(620, 2990, 80, 'ffcf8a', 120, 1.); lam(980, 3030, 80, 'ffc070', 110, .9)
# h5 : caverne de Sokar, ovale de sable tenu par le double lion, lac de feu
x, y = 450, 3450; q = np.hypot((PX - x) / 235, (PY - y) / 88); k = (q > .93) & (q < 1.05) & dans('h5', 1.04); s.h[k] = 20; s.c[k] = hx('d9a550'); s.w[k] = 0; k = q <= .93; s.h[k] = 2 + (n3)[k]; s.c[k] = np.array(hx('e6b45c')) * (1 + .1 * n3[k])[..., None]; s.w[k] = 0; s.e[k] = (.05, .03, .0)
a, b = g(450, 3440); t = 58 * np.clip(1 - np.hypot(s.X - a, (s.Z - b) * 1.2) / 52, 0, 1) ** .8; k = t > 1; s.h[k] = np.maximum(s.h, 2 + t)[k]; s.c[k] = hx('c98a4a')
q = np.abs((PX - 450) / 190) ** 2.6 + np.abs((PY - 3600) / 26) ** 2.6; k = (q < 1) & sol; eau(k, 'c23a10', -1, (.85, .22, .02), 1.6); lam(330, 3600, 24, 'ff5a20', 70, 2.); lam(570, 3600, 24, 'ff5a20', 70, 2.); lam(450, 3470, 90, 'ffdf90', 120, 1.3)
# salle des deux Maât
teinte('juge', '3a3560', .75); m = dans('juge', .96); s.c[m & (((PX // 44 + PY // 34) % 2) > 0)] *= 1.35; a, b = g(1500, 2508)
for i, (yy, L, h) in enumerate(((2512, 330, 9), (2500, 290, 16), (2488, 250, 23))): a, b = g(1500, yy); s.bloc(a, b, L, 50 - i * 10, h, ('d8bd84', 'c4502e', 'e9bd55')[i], b=0)
for x in (1175, 1265, 1355, 1645, 1735, 1825):
    for y in (2515, 2725) if x not in (1355, 1645) else (2500,): a, b = g(x, y); s.disque(a, b, 10, 74, 'e2c78e', b=0); s.disque(a, b, 10.5, 60, 'c4502e', b=0) if 0 else None; s.disque(a, b, 14, 82, '35b3ad', b=0); s.bloc(a, b, 20, 20, 88, 'e9bd55', b=0)
for i in range(14): momie(1190 + i * 47.7, 2560 + 0, 17, ('efe6cc', 'd9c9f0')[i % 2], '9c4a2c')
lam(1500, 2560, 90, 'ffdca0', 150, 1.9); torche(1215, 2660); torche(1785, 2660); torche(1420, 2720, .5); torche(1580, 2720, .5)
# lac de feu gardé par quatre babouins
q = np.maximum(np.abs(PX - 1500) / 205, np.abs(PY - 3040) / 66); k = (q < 1.12) & dans('feu'); s.h[k] = 13; s.c[k] = hx('c98f4e'); s.w[k] = 0; k = q < 1; eau(k, '7a1c08', 5, (0, 0, 0), 2.2); fe = ss(.05, .5, np.abs(bruit(NZ, NX, 34, 4, 31)) + .15 * n3); s.e[k] = (np.array([1.0, .27, .03]) * (.18 + .9 * fe)[..., None])[k]
for x in (1330, 1500, 1670): lam(x, 3040, 34, 'ff6a28', 105, 1.5)
teinte('feu', '6a3a34', .5)
# champ des roseaux : îlots, canaux, sycomore
m = dans('roseaux', .97) & sol; eau(m, '2f9ab8', -1, (.0, .035, .05)); r2 = np.random.default_rng(4); ilots = [(1215, 3530, 105, 48), (1500, 3500, 140, 42), (1790, 3530, 105, 48), (1190, 3665, 95, 50), (1500, 3640, 150, 62), (1812, 3665, 95, 50), (1335, 3768, 115, 38), (1665, 3768, 115, 38)]
for i, (x, y, rx, ry) in enumerate(ilots):
    q = np.abs((PX - x) / rx) ** 4 + np.abs((PY - y) / ry) ** 4 + .10 * n2; k = q < 1; s.h[k] = 6 + .8 * n4[k]; s.w[k] = 0; s.c[k] = (np.array(hx(('5fae4a', '7fb84a', 'd9b84a')[i % 3])) * (1 + .12 * n3 + .14 * np.sin((PX + PY * .4) / 4.6))[..., None])[k]; s.e[k] = (.02, .03, .0)
    for _ in range(120):
        u, v = r2.uniform(-1, 1, 2)
        if u ** 4 + v ** 4 < .8: a, b = g(x + u * rx * .95, y + v * ry * .9); s.touffe(a, b, r2.uniform(1.8, 3), r2.uniform(7, 17), ('e6c65a', '8fcf5a', '4fa04a')[(i + int(r2.integers(2))) % 3], .12)
    for u in (-.75, .8): a, b = g(x + u * rx, y - ry * .3); s.palmier(a, b, 36, 11)
a, b = g(1500, 3630); s.touffe(a, b, 32, 40, '4fa84e', 0); [s.touffe(a + 20 * math.cos(q), b + 18 * math.sin(q), 12, 30, '5fb85a', .1) for q in np.linspace(0, 5.6, 8)]
for x in (1240, 1500, 1760): lam(x, 3600, 130, 'fff0b0', 175, 1.5)
lam(1380, 3790, 90, 'c8ffb0', 130, 1.)
# h6 : minuit, le corps du soleil ; tombes royales ; serpent aux nombreux visages
teinte('h6', '2f3a7a', .8); k = dans('h6', .97) & (s.w < .5) & (r.random((NZ, NX)) < .0025); s.e[nd.binary_dilation(k)] = (.8, .62, .25); a, b = g(1500, 4275)
for i, q in enumerate((92, 74, 56)): s.disque(a, b, q, 5 + 5 * i, ('c98f4e', LAPIS, 'e9bd55')[i], b=0)
t = np.linspace(-.35, 5.9, 60); serp([(1500 + 132 * math.cos(v), 4278 + 80 * math.sin(v)) for v in t[::4]], 9, '35b3ad', 'e9bd55', 0, .35)
for x in (1050, 1150, 1850, 1950): a, b = g(x, 4245); s.bloc(a, b, 62, 40, 34, 'e2c78e', b=0, fruit=.08); s.disque(a, b, 17, 36, 'f0dcae', b=0, dome=17); s.bloc(a, b + 20, 16, 4, 24, '1a1420', b=0)
for i in range(16): momie(1130 + i * 49, 4478 - 26 * math.sin(i / 15 * math.pi) * -0 , 22, 'efe6cc', '9c4a2c', ('f4ecd4', 'c4502e')[i % 2])
lam(1500, 4285, 95, 'ffd070', 190, 1.9); lam(1120, 4320, 80, '9fb0ff', 130, 1.1); lam(1880, 4320, 80, '9fb0ff', 130, 1.1)
# h7 : le banc de sable d'Apophis
q = ((PX - 2430) / 265) ** 2 + ((PY - 4215) / 88) ** 2 + .12 * n2; k = q < 1; s.h[k] = (3 + 13 * np.sqrt(np.clip(1 - q, 0, 1)) + n3)[k]; s.w[k] = 0; s.c[k] = (np.array(hx('dcae66')) * (1 + .1 * n3)[..., None])[k]
ta = serp([(2215, 4245), (2260, 4165), (2330, 4150), (2350, 4230), (2400, 4275), (2455, 4215), (2440, 4150), (2505, 4125), (2560, 4180), (2545, 4255), (2600, 4285), (2655, 4225), (2625, 4160)], 21, '8a1f1a', '3a1a2a', 12, .22); s.disque(ta[0], ta[1], 25, 36, '6a1a1c', b=0, dome=13); [s.disque(ta[0] + q * 11, ta[1] + 12, 3.6, 46, 'ffe040', b=0, dome=2, em=(1.5, 1.1, .1)) for q in (-1, 1)]; [s.disque(ta[0] + q * 5, ta[1] + 23, 2, 28, 'fff4dc', b=0) for q in (-1, 1)]
for x, y in ((2275, 4170), (2395, 4262), (2475, 4150), (2560, 4225)): a, b = g(x, y); s.bloc(a, b, 5, 14, 62, 'd8dce8', ang=20, b=0); s.bloc(a, b, 10, 4, 65, OR, ang=20, b=0)
lam(2430, 4190, 110, 'ff9a6a', 170, 1.7); lam(2200, 4270, 70, 'ffd890', 100, 1.3); lam(2690, 4300, 70, 'ff7a50', 100, 1.)
# h8 : les cryptes voûtées ; h9 : les rameurs ; h10 : les noyés ; h11 : les fosses de feu ; h12 : le serpent
for i in range(5): x = 2330 + i * 125; a, b = g(x, 3742); s.bloc(a, b, 74, 46, 40, 'd8bd84', b=0, mur=0); s.disque(a, b, 25, 42, 'e9d3a0', b=0, dome=10); s.bloc(a, b + 22.5, 24, 4, 30, '120c18', b=0); s.e[s._f(a, b + 24.5, 2)] = (.5, .32, .08); lam(x, 3785, 22, 'ffc060', 45, 1.5)
lam(2580, 3820, 80, 'ffd9a8', 130, 1.3)
for i in range(12): x = 1985 + i * 44.5; a, b = g(x, 3402 + 8 * (i % 2)); s.disque(a, b, 5.2, 24, 'f1e6cb', b=0); s.disque(a, b, 5.6, 32, ROU if 0 else '9c4a2c', b=0); s.disque(a, b, 4.4, 42, '141a30', b=0, dome=3); s.bloc(a + 8, b + 6, 2.4, 2.4, 52, OR, b=0); s.bloc(a + 8, b + 6, 6, 3, 14, 'c98f4e', b=0)
lam(2120, 3440, 70, 'ffdca0', 110, 1.3); lam(2350, 3440, 70, 'ffdca0', 110, 1.2)
q = np.maximum(np.abs(PX - 2590) / 235, np.abs(PY - 3060) / 60); k = q < 1.09; s.h[k] = 12; s.c[k] = hx('d8bd84'); s.w[k] = 0; eau(q < 1, '2f9ad0', 2, (.02, .09, .15), 1.4)
for i, (x, y) in enumerate(((2430, 3050), (2520, 3095), (2610, 3045), (2700, 3090), (2760, 3040), (2470, 3118))): a, b = g(x, y); s.bloc(a, b, 26, 6, 7, 'b9764a', ang=18 * (-1) ** i, b=0); s.disque(a + 15, b, 4.5, 8, '141a30', b=0, dome=3); s.bloc(a - 2, b, 5, 24, 5.6, 'b9764a', ang=18 * (-1) ** i, b=0)
lam(2480, 3070, 80, '80e8ff', 120, 1.6); lam(2700, 3080, 80, '80e8ff', 110, 1.4)
teinte('h11', '5a3038', .6)
for i, (x, y) in enumerate(((1990, 2712), (2085, 2690), (2185, 2682), (2290, 2690), (2395, 2712))): a, b = g(x, y); s.disque(a, b, 31, 15, 'a5683c', b=0); q = np.hypot(s.X - a, s.Z - b); k = q < 24; eau(k, '8a2008', 4, (1.25, .38, .05), 2.); lam(x, y, 34, 'ff6020', 62, 2.1); s.disque(a + 6 * (-1) ** i, b, 4, 15, '1a1014', b=0, dome=3)
en = [(2270, 2395), (2330, 2330), (2420, 2380), (2520, 2310), (2620, 2375), (2710, 2305), (2790, 2360), (2825, 2300)]; ta = serp(en, 17, 'e9bd55', '2f8f5f', 2, .3); s.disque(ta[0], ta[1], 21, 26, '3f9a5a', b=0, dome=10); [s.disque(ta[0] + q * 9, ta[1] + 10, 3, 36, 'ffe89a', b=0, em=(.9, .7, .2)) for q in (-1, 1)]
for i in range(9): x = 2320 + i * 52; momie(x, 2432, 19, 'f1e6cb', ('9c4a2c', 'd8a25c')[i % 2], '141a30')
lam(2420, 2340, 90, 'ffdf8a', 130, 1.7); lam(2700, 2330, 90, 'ffcf70', 130, 1.9)
for x, y in ((640, 3850), (900, 4170), (2100, 2120), (2560, 1960), (2660, 1780), (400, 2480), (1010, 2900), (2780, 4010), (2050, 3590), (2770, 3220), (2045, 2880), (2770, 2500), (290, 3290), (900, 1985)): torche(x + 52, y + 8, .6)
lam(330, 1650, 215, 'ff7040', 150, .55); lam(2700, 1650, 215, 'ffd070', 160, .8); [lam(x, 4735, 60, '6fa0ff', 170, 1.3) for x in range(200, 3000, 430)]
if __name__ == '__main__':
    import time; t0 = time.time(); w, h = W // RD, (H - Y0 + 260) // RD
    o = s.rend(w, h, E / RD, v0=-260 / E, phi=PH, tex=frise(), ss_=2 if RD < 3 else 1, amb=(.19, .22, .42), sunc=(.30, .32, .50), sun=(-.5, .75, .35), spec=.05); print('relief', round(time.time() - t0, 1), flush=True); np.save(f'duat_r{RD}.npy', o.astype(np.float16))
    json.dump(dict(base={}), open('duat_sol.json', 'w')); np.save('duat_h.npy', s.h[::2, ::2].astype(np.float16))
