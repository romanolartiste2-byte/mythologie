# Assemblage de la planche « duat » : ciel, figures, relief rendu par duat.py, barque aux différentes heures, bordure.
import json
from moteur import *
import figures as F
RD = int(sys.argv[1]) if len(sys.argv) > 1 else 1; W, H, Y0, E = 3000, 4800, 1420, 1.25; sp, cp = math.sin(math.radians(52)), math.cos(math.radians(52))
hs = np.load('duat_h.npy')
def sol(x, y):  # ligne d'écran où se trouve un point du sol (hauteur comprise)
    z = (y - Y0) / E / sp; return y - float(hs[int(z / 2), int(x / E / 2)]) * cp * E
Y, X = np.mgrid[0:H, 0:W].astype(np.float32); B = lambda e, sd, o=5: grand(bruit(H // 4, W // 4, e // 4, o, sd), H, W); n1, n2 = B(700, 1), B(240, 2)
im = np.stack([np.interp(Y, [0, 500, 1000, 1330, 1480], v) for v in ([.018, .030, .075, .20, .34], [.030, .055, .115, .17, .22], [.105, .185, .30, .33, .30])], -1)
im += (np.clip(.5 + .6 * n1 + .3 * n2, 0, 1.6) ** 2 * ss(1400, 200, Y) * .05)[..., None] * np.array([.55, .7, 1.5])
def halo(x, y, r, c, f=1., p=1.1):
    global im
    im += (np.exp(-(np.hypot(X - x, Y - y) / r) ** p) * f)[..., None] * np.array(hx(c))
halo(330, 1330, 420, 'ff5a28', .75); halo(2700, 1330, 470, 'ffc050', .8)
r = np.random.default_rng(6)
for _ in range(1500):
    x, y = int(r.integers(4, W - 5)), int(r.random() ** 1.3 * 1300) + 4; v = r.random() ** 4; im[y:y + 2, x:x + 2] += (.10 + v * .8) * (1 - y / 1700)
A = Image.new('L', (W * 2, 2700)); D = ImageDraw.Draw(A)
for _ in range(150): x, y, q = r.uniform(80, W - 80), r.uniform(70, 1150), r.uniform(6, 15); etoile5(D, 2 * x, 2 * y, 2 * q, int(110 + 145 * (q - 6) / 9))
a = np.asarray(A.resize((W, 1350), Image.LANCZOS)).astype(np.float32)[..., None] / 255; im[:1350] = im[:1350] * (1 - a) + np.array(hx('f4cf78')) * 1.05 * a
# course du soleil : disques pâles d'est en ouest
for i, t in enumerate(np.linspace(.13, .87, 9)):
    x, y = 2650 - t * 2200, 1240 - 620 * math.sin(math.pi * t); d = np.hypot(X - x, Y - y); im += (ss(17, 14, d) * .34 + np.exp(-(d / 40) ** 1.2) * .10)[..., None] * np.array(hx('ffc860'))
def colle(R, x, y, lum=1., omb=.5, lueur=None):
    global im
    P = 44; ra, rc = np.pad(R.a, P), np.pad(R.c, ((P, P), (P, P), (0, 0))); h, w = ra.shape; x0, y0 = int(x) - P, int(y) - P; X0, Y0_, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h); q = (slice(Y0_ - y0, Y1 - y0), slice(X0 - x0, X1 - x0)); s = (slice(Y0_, Y1), slice(X0, X1)); a = ra[q][..., None]
    if omb: im[s] *= 1 - omb * G(np.roll(ra, (10, 8), (0, 1)), 7)[q][..., None] * (1 - a)
    if lueur: im[s] += G(ra, 16)[q][..., None] * (1 - a) * np.array(hx(lueur)) * .5
    im[s] = im[s] * (1 - a) + rc[q] * lum * a
def disque(x, y, R, c, c2, halo_=1.):
    global im
    d = np.hypot(X - x, Y - y); im += (np.exp(-(d / (R * 2.4)) ** 1.1) * .75 * halo_)[..., None] * np.array(hx(c2)); m = ss(R + 1.5, R - 1.5, d)[..., None]; im = im * (1 - m) + np.array(hx(c)) * (1.15 + .35 * np.clip(1 - np.hypot(X - x + R * .3, Y - y + R * .3) / R, 0, 1))[..., None] * m
# soleils des deux horizons (derrière les montagnes)
disque(355, 1295, 92, 'f0562a', 'ff5020'); disque(2700, 1285, 100, 'ffd45a', 'ffb030', 1.2)
an = np.arctan2(Y - 1285, X - 2700); im += ((.5 + .5 * np.sin(an * 22)) ** 5 * np.exp(-np.hypot(X - 2700, Y - 1285) / 330) * .4 * (Y < 1400))[..., None] * np.array(hx('ffd080'))
colle(F.nout(), 0, 0, 1.0, .5, 'e9bd55'); disque(520, 560, 40, 'ff7a34', 'ff5a20', .9)
# relief
o = np.load(f'duat_r{RD}.npy').astype(np.float32); o = np.stack([grand(o[..., k], H - Y0 + 260, W) for k in range(4)], -1); q = slice(Y0 - 260, H); al = np.clip(o[..., 3:], 0, 1); col = o[..., :3]; dessus = ss(1650, 1560, Y[q])[..., None]; ch = np.exp(-((X[q] - 330) / 800) ** 2)[..., None] * np.array([.75, .22, .10]) + np.exp(-((X[q] - 2700) / 900) ** 2)[..., None] * np.array([1.0, .72, .32]); col = col * (1 + dessus * (np.array([.75, .42, .0]) + ch * .8)); im[q] = im[q] * (1 - al) + col * al
colle(F.geb(), 750, 1455 - 380 - 30, 1.05, .55); colle(F.chou(), 850 - 45, 1455 - 1130 - 30, 1.05, .5)
b = F.barque(520, True); colle(b, 1905, 610, 1.08, .3, 'ffd060'); halo(2165, 720, 150, 'ffc040', .35, 1.4)
sc = F.scarabee(330); colle(sc, 2700 - 165, 1175, 1.1, .4, 'ffd060')
def pied(R, x, y, bas, **k): colle(R, x - R.W / 2, sol(x, y) - R.H * bas, **k)
def hal(x, y, R, c, f): y = sol(x, y); s = (slice(max(0, int(y - R * 3)), min(H, int(y + R * 3))), slice(max(0, int(x - R * 3)), min(W, int(x + R * 3)))); im[s] += (np.exp(-(np.hypot(X[s] - x, Y[s] - y) / R) ** 1.3) * f)[..., None] * np.array(hx(c))
for x, y, L, sens in ((560, 1905, 250, 1), (880, 2255, 230, -1), (440, 2660, 220, 1), (1620, 4395, 260, 1), (2300, 3440, 230, -1), (2230, 4300, 200, 1), (2600, 1915, 200, 1)):
    R = F.barque(L, mehen=(x, y) not in ((560, 1905), (880, 2255), (440, 2660)))   # heures 1 à 3 : naos sans Méhen
    if sens > 0: R.c, R.a = R.c[:, ::-1], R.a[:, ::-1]
    pied(R, x, y, .70, lum=1.0, omb=.45, lueur='ffb040'); hal(x, y - 50, 80, 'ffb040', .22)
colle(F.osiris(120), 1500 - 56, sol(1500, 2488) - 158, 1.1, .5, 'ffd080'); pied(F.balance(190), 1500, 2665, .95, lum=1.1, lueur='ffd080'); pied(F.ammit(120), 1650, 2680, .90, lum=1.0)
for x, y in ((390, 1900), (460, 1880), (610, 1880), (680, 1900)): pied(F.babouin(66), x, y - 14, .94)
for x, y in ((1240, 2990), (1760, 2990), (1240, 3115), (1760, 3115)):
    R = F.babouin(78)
    if x < 1500: R.c, R.a = R.c[:, ::-1], R.a[:, ::-1]
    pied(R, x, y, .94, lum=1.05)
a = F.lion(150); pied(a, 190, 3462, .94); a.c, a.a = a.c[:, ::-1], a.a[:, ::-1]; pied(a, 712, 3462, .94); pied(F.faucon(96), 450, 3440, .94, lum=1.1, lueur='ffd070')
sc = F.scarabee(190); colle(sc, 1500 - 95, sol(1500, 4275) - 118, 1.15, .4, 'ffd060'); hal(1500, 4275, 130, 'ffc050', .22)
# brumes de la nuit et lueurs
lu = np.clip(im - .95, 0, 2)[::4, ::4]; im += grand(G(lu, (6, 6, 0))[..., 0], H, W)[..., None] * np.array([1, .8, .5]) * .9 + grand(G(lu, (20, 20, 0))[..., 0], H, W)[..., None] * np.array([1, .6, .3]) * .7
br = np.clip(.4 + .6 * n2, 0, 1) * ss(4560, 4760, Y) * .5; im = im * (1 - br[..., None]) + np.array([.05, .09, .24]) * br[..., None]
im = film(im * 1.2, 1.0); vg = 1 - .45 * np.clip(np.hypot((X - W / 2) / W * 1.2, (Y - H / 2) / H * 1.05) - .45, 0, 1); im *= vg[..., None]; im = cadre(np.clip(im, 0, 1) ** .92); im = np.clip(im, 0, 1)
A = Image.fromarray((im * 255).astype(np.uint8)); A.save('duat.png'); A.resize((800, 1280), Image.LANCZOS).save('duat_v.png')
