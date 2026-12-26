# Carte des mondes du mythe : ciel, pont flottant, terre des roseaux, mer, palais du dragon, Yomi et pays des racines.
import json, sys
from decor import *
from mondes3d import M
f_ = lambda x: np.clip(x, 0, 3) ** .92 * 1.02
W, H = 3000, 4700; HZ, BORD, FALAISE = 2180, 2870, 1640
def ramp(x, pts): xs = [p[0] for p in pts]; return np.stack([np.interp(x, xs, [hx(p[1])[c] for p in pts]) for c in range(3)], -1).astype(np.float32)
def fond():
    Y, X = np.mgrid[0:H, 0:W].astype(np.float32); n1, n2, n3 = bruit(H, W, 420, 6, 3), bruit(H, W, 60, 5, 4), bruit(H, W, 3, 2, 5); r = np.random.default_rng(6)
    im = ramp(Y + 60 * n1, [(0, '0c1030'), (500, '161a48'), (1000, '2c2560'), (1500, '55336e'), (1900, '96506e'), (2100, 'd98a62'), (HZ, 'f2bc74')])
    # fleuve d'étoiles
    t = (Y - 60 - X * .30 - 90 * np.sin(X / 420)); vl = np.exp(-(t / 170) ** 2) * (.55 + .45 * n2) * (Y < 1500); im += np.clip(vl, 0, 1)[..., None] * np.array([.30, .32, .52]); 
    et = np.zeros((H, W), np.float32); m = 5200; xs, ys = r.integers(4, W - 5, m), (r.random(m) ** 1.5 * 1700).astype(int) + 4; v = r.random(m) ** 6; et[ys, xs] = .35 + v; keep = r.random(m) < .05 + np.clip(vl[ys, xs], 0, 1)
    e2 = np.zeros_like(et); e2[ys[keep], xs[keep]] = 1; im += (G(et, .8) * 2.2 + G(et * (et > .9), 3) * 9 + G(e2, .9) * 2)[..., None] * np.array([1., .95, .85]) * ss(1750, 1300, Y)[..., None]
    # lune
    lx, ly, R = 2270, 560, 455; d = np.hypot(X - lx, Y - ly); cr = np.clip(.90 + .07 * n1 + .06 * n2 + .02 * n3, 0, 1.1); lu = np.stack([cr * 1., cr * .97, cr * .86], -1) * (1 - .30 * (np.clip(d / R, 0, 1) ** 3))[..., None]; a = np.clip(R - d, 0, 1)[..., None]; im += (np.exp(-np.clip(d - R, 0, None) / 150) * .36 * (d > R))[..., None] * np.array([1., .93, .72]); im = im * (1 - a) + lu * a * .92
    # soleil de la Grotte, derrière la plaine du Ciel
    d = np.hypot(X - 1470, Y - 1330); im += (np.exp(-(d / 560) ** 2) * .62)[..., None] * np.array([1., .74, .36])   # halo doux (pas de rayons : ce motif rappellerait le drapeau de guerre)
    # mer vue de haut, de l'horizon au bord coupé
    p = np.clip((Y - HZ) / (BORD - HZ), 0, 1); s = ramp(p * 100 + 6 * n1, [(0, '8a7a8c'), (12, '3f6f96'), (45, '235a8c'), (100, '16406f')]); z = 1 / (.14 + p); u = (X - W / 2) * z * 1.05; w = 40000 - z * 620
    from fond import seigaiha
    q = seigaiha(u.astype(np.float32), w.astype(np.float32), 58.); li = np.zeros_like(q)
    for k in (.95, .68, .42): li = np.maximum(li, np.clip(1 - np.abs(q - k) * 16, 0, 1))
    s = s * (1 - .34 * (li * ss(.12, .5, p))[..., None]) + np.array(hx('a8d8e8')) * .34 * (li * ss(.12, .5, p))[..., None]; s += (np.exp(-((X - 1500) / 330) ** 2) * ss(.6, 0, p) * (.6 + .5 * np.sin(Y / 3 + 3 * n2)) * .35)[..., None] * np.array([1., .7, .4])
    bo = BORD + 26 * np.sin(X / 170) + 16 * n1 + 10 * np.sin(X / 61 + 1); hz = np.clip(Y - HZ, 0, 1)[..., None]; im = im * (1 - hz) + s * hz
    # profondeur de la mer
    pr = Y - bo; sm = ramp(pr + 70 * n1, [(0, '3aa0b8'), (120, '2380a4'), (500, '17598a'), (1100, '113a68'), (1850, '0a1c40')]); rai = np.clip(np.sin((X + pr * .42) / 88 + 1.6 * n1) + .4 * np.sin((X + pr * .42) / 37), 0, 2) * np.exp(-np.clip(pr, 0, None) / 900) * .13; sm += rai[..., None] * np.array([.55, .95, .95]); ca = np.abs(bruit(H, W, 44, 2, 8)); sm += (np.clip(.10 - ca, 0, .1) * np.exp(-np.clip(pr, 0, None) / 330) * 1.6)[..., None]
    a = np.clip(pr, 0, 1)[..., None]; im = im * (1 - a) + sm * a
    # roche du monde souterrain : strates éclairées
    fal = FALAISE + 90 * np.sin(Y / 260) + 70 * n1 + 26 * n2; st = np.sin((Y + 60 * n1 + 26 * n2) / 26) * .5 + .5; ht = 26 * n1 + 13 * n2 + 5 * bruit(H, W, 14, 3, 12) + 7 * st; gy, gx = np.gradient(ht); om = np.clip(1 + (-gx * .5 - gy * .62) * .55, .35, 1.7); ro = ramp(Y - BORD + 90 * n1, [(0, '6a5a44'), (90, '5f5058'), (700, '4a4258'), (1250, '4c4038'), (1900, '2c2422')]) * (.72 + .30 * st)[..., None] * om[..., None] * (1 + .06 * n3)[..., None]
    base = bo + 0; mr = np.clip((X - fal) / 2, 0, 1) * np.clip((Y - base + 40 * ss(fal, fal + 60, X)) / 2, 0, 1); so = np.exp(-np.clip(X - fal, 0, None) / 26); ro = ro * (1 - .45 * so[..., None]) + np.array(hx('58c0c0')) * (.22 * so)[..., None]
    bas = np.clip((Y - (H - 150 + 40 * n2 + 40 * n1)) / 2, 0, 1); mr = np.maximum(mr, bas)
    # filons d'or
    fi = np.exp(-(np.abs(bruit(H, W, 300, 4, 21)) / .012) ** 2) * .8; ro = ro * (1 - fi[..., None]) + np.array([.95, .72, .32]) * fi[..., None] * om[..., None]
    im = im * (1 - mr[..., None]) + ro * mr[..., None]
    # cavernes : (centre, demi-axes, teinte haute, teinte basse)
    for cx, cy, a, b, c1, c2, g in ((2290, 3400, 590, 330, '241c44', '6a4a9a', (.5, .32, .9)), (2290, 4200, 590, 310, '3a2418', 'a86a34', (1., .6, .28))):
        k = np.abs((X - cx) / a) ** 2.6 + np.abs((Y - cy) / b) ** 2.6 + .16 * n2 + .10 * n1; m = np.clip((1 - k) * 40, 0, 1); de = np.clip((Y - cy + b) / (2 * b), 0, 1); f = ramp(de, [(0, c1), (.75, c2), (1, c1)]) * (.72 + .2 * n2)[..., None]; f += (np.exp(-(((X - cx) / a / .8) ** 2 + ((Y - cy - b * .1) / b / .8) ** 2)) * .30)[..., None] * np.array(g); 
        o = np.exp(-np.clip(1 - k, 0, None) / .10); f *= (1 - .72 * o)[..., None]; im *= (1 - .55 * np.exp(-np.clip(k - 1, 0, None) / .10) * (k > 1) * mr)[..., None]; im = im * (1 - m[..., None]) + f * m[..., None]
        for _ in range(26):  # stalactites
            x = cx + r.uniform(-.86, .86) * a; yt = cy - b * (1 - abs((x - cx) / a) ** 2.6) ** (1 / 2.6) - 24; L = r.uniform(40, 125); l = r.uniform(10, 22); x0, x1, y0, y1 = int(max(0, x - l)), int(min(W, x + l)), int(yt), int(yt + L); yy, xx = np.mgrid[y0:y1, x0:x1]; mm = np.abs(xx - x) < l * (1 - (yy - yt) / L) ** .8; im[y0:y1, x0:x1][mm] = (np.array(hx(c1)) * .5 + ro[y0:y1, x0:x1][mm] * .7) * (1.05 - .55 * ((xx - x) / l)[mm][..., None])
    # boyau : de la pente du Yomi jusqu'à la caverne
    P = Image.new('L', (W, H)); D = ImageDraw.Draw(P); T = [(2700, 2900), (2790, 2990), (2740, 3090), (2640, 3180), (2560, 3250)]
    D.line(T, fill=255, width=92, joint='curve'); m = np.asarray(P.filter(ImageFilter.GaussianBlur(16))).astype(np.float32) / 255; m = np.clip((m + .10 * n2 - .45) * 9, 0, 1); im = im * (1 - m[..., None]) + np.array([.13, .09, .24]) * (1 + .4 * n2)[..., None] * m[..., None]
    # écume du bord de mer : griffes de vague
    A = Image.new('RGBA', (W, H)); D = ImageDraw.Draw(A)
    for x in range(-20, W + 30, 13):
        yb = BORD + 26 * math.sin(x / 170) + 16 * float(n1[BORD, min(W - 1, max(0, x))]) + 10 * math.sin(x / 61 + 1)
        if x > FALAISE + 120: continue
        q = r.uniform(9, 24); D.ellipse([x - q, yb - q * .8, x + q, yb + q * .7], fill=(236, 246, 246, 255)); [D.ellipse([x + a - 4, yb + b - 4, x + a + r.uniform(2, 6), yb + b + r.uniform(2, 6)], fill=(214, 238, 242, 235)) for a, b in r.normal(0, (22, 26), (3, 2))]
    e = np.asarray(A.filter(ImageFilter.GaussianBlur(1))).astype(np.float32) / 255; im = im * (1 - e[..., 3:]) + e[..., :3] * e[..., 3:]
    # bulles, algues, bancs de poissons
    A = Image.new('RGBA', (W, H)); D = ImageDraw.Draw(A)
    for _ in range(150): x, y, q = r.uniform(80, 1500), r.uniform(BORD + 70, H - 250), r.uniform(3, 11); D.ellipse([x - q, y - q, x + q, y + q], outline=(190, 236, 244, 120), width=2); D.ellipse([x - q * .5, y - q * .5, x - q * .1, y - q * .1], fill=(255, 255, 255, 150))
    for cx, cy, c, n, q in ((330, 3130, (248, 170, 70), 26, 1), (1330, 3080, (236, 96, 74), 20, -1), (1420, 4180, (240, 240, 255), 24, -1), (250, 3560, (120, 200, 240), 22, 1)):
        for _ in range(n): x, y = cx + r.normal(0, 95), cy + r.normal(0, 38); l = r.uniform(11, 18); D.ellipse([x - l, y - l * .42, x + l, y + l * .42], fill=c + (235,)); D.polygon([(x - q * l * .8, y), (x - q * l * 1.7, y - l * .5), (x - q * l * 1.7, y + l * .5)], fill=c + (235,)); D.ellipse([x + q * l * .5 - 2, y - 4, x + q * l * .5 + 2, y], fill=(20, 20, 40, 255))
    for _ in range(46):
        x = r.choice([r.uniform(70, 330), r.uniform(1360, 1600)]); y = H - 130 + r.uniform(-40, 30); L = r.uniform(160, 480); c = [(34, 110, 92), (52, 140, 100), (120, 70, 110)][r.integers(3)]; pts = [(x + 24 * math.sin(k * .55 + x) * (k / 16), y - L * k / 16) for k in range(17)]
        for k in range(16): D.line([pts[k], pts[k + 1]], fill=c + (225,), width=int(15 * (1 - k / 17)) + 2)
    e = np.asarray(A.filter(ImageFilter.GaussianBlur(.8))).astype(np.float32) / 255; return (im * (1 - e[..., 3:]) + e[..., :3] * e[..., 3:]).astype(np.float32)
POS = dict(lune=(2270, 640), tanabata=(1000, 640), tissage=(560, 1420), riviere=(2430, 1470), grotte=(1500, 1420), pont_ciel=(770, 1985), descente=(2300, 2010), tokoyo=(285, 2450), onogoro=(790, 2640), onigashima=(2650, 2530), roseaux=(1590, 2640), boulder=(2640, 2850), ryugu=(800, 4170), tortue=(1290, 3330), meduse=(300, 3380), yomi_bas=(2290, 3500), racines=(2290, 4300))
TEINTE = dict(ryugu=(.80, .98, 1.02), tortue=(.8, 1., 1.05), meduse=(.85, 1., 1.1), lune=(.95, .97, 1.08))
def pose(im, n):
    x, y = POS[n]; o = np.load(f'sm/{n}.npy'); L = M[n][1]; h, w = o.shape[:2]; cy = {'pont_ciel': .52, 'ryugu': .80 * 1.12, 'descente': .74}.get(n, .74); x0, y0 = int(x - L * .53), int(y - L * cy); s = (slice(max(0, y0), min(H, y0 + h)), slice(max(0, x0), min(W, x0 + w))); o = o[s[0].start - y0:s[0].stop - y0, s[1].start - x0:s[1].stop - x0]
    a, sol, om = o[..., 3], np.clip(o[..., 5], 0, 1), o[..., 4]; f = np.clip(nd.distance_transform_edt(np.pad(a > .5, 1))[1:-1, 1:-1] / (L * (.05 if n in ('roseaux', 'onogoro', 'onigashima', 'tokoyo') else .02)), 0, 1); al = np.where(nd.maximum_filter(sol, 5) * (sol > .02) > .3, f * f * (3 - 2 * f), a); hh, ww = a.shape; yy, xx = np.mgrid[0:hh, 0:ww]; bd = np.clip(np.minimum.reduce([xx, ww - 1 - xx, yy, hh - 1 - yy]) / (L * .06), 0, 1); om = om * bd * (1 - a) * (0 if n in ('lune', 'grotte', 'tissage', 'riviere') else .8)
    c = f_(o[..., :3] / np.maximum(a, .02)[..., None]) * np.array(TEINTE.get(n, (1, 1, 1))); im[s] = im[s] * (1 - om[..., None] * np.array([.55, .5, .36])) * (1 - al[..., None]) + c * al[..., None]
if __name__ == '__main__':
    if sys.argv[1:] == ['fond']: im = fond(); np.save('mfond.npy', im); A = Image.fromarray((np.clip(im, 0, 1) * 255).astype(np.uint8)); A.thumbnail((1000, 1600)); A.save('v.png'); sys.exit()
    im = np.load('mfond.npy')
    [pose(im, n) for n in ('lune', 'tanabata')]
    # la Plaine du Ciel repose sur des bancs de nuages d'or
    im, _ = nuages(im, [(120, 1170, 700, 90), (2150, 1230, 720, 90), (900, 1130, 420, 60)], 9, .6)
    [pose(im, n) for n in ('tissage', 'riviere', 'grotte')]
    im, _ = nuages(im, [(40, 1560, 1150, 170), (1880, 1600, 1180, 150), (820, 1650, 1400, 170), (-90, 1420, 330, 110), (2820, 1400, 330, 120), (400, 1800, 520, 80), (-100, 800, 330, 90), (330, 900, 560, 80), (1240, 180, 420, 70), (-80, 60, 500, 110), (1700, 50, 420, 70)], 4)
    im, _ = nuages(im, [(2560, 1890, 480, 80), (1480, 1960, 380, 60), (-60, 1960, 330, 60)], 12, .7); [pose(im, n) for n in ('pont_ciel', 'descente')]
    [pose(im, n) for n in ('tokoyo', 'onigashima', 'onogoro', 'roseaux', 'boulder', 'meduse', 'tortue', 'ryugu', 'yomi_bas', 'racines')]
    c, a = branche(1000, 760, 23, chemins=[((4, 6, 0), -.30, 88, 5.), ((4, -20, -3), -1.0, 62, 3.4)], dens=1.0); s = (slice(0, 760), slice(0, 1000)); om = G(np.roll(a, (26, 18), (0, 1)), 9); im[s] = im[s] * (1 - .4 * om[..., None] * (1 - a[..., None])); im[s] = im[s] * (1 - a[..., None]) + f_(c)
    im = cadre(np.clip(im, 0, 1)); A = Image.fromarray((np.clip(im, 0, 1) * 255).astype(np.uint8)); A.save('worlds.png'); json.dump(POS, open('worlds.json', 'w')); A.resize((1060, round(H * 1060 / W)), Image.LANCZOS).save('v.png')
