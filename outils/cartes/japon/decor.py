# Décor commun aux cartes japonaises : nuages d'or des paravents, cadre laqué, branche de cerisier.
from sdf import *
from moteur import bruit, ss, G, nd
from PIL import Image, ImageDraw, ImageFilter
def nuage_forme(D, x, y, L, h, r, k=1.):
    """Bande de nuage : barres arrondies décalées, comme sur les paravents (kinun)."""
    n = max(2, round(h / 34)); t = h / n * 1.12; c = r.uniform(.3, .7)
    for i in range(n):
        yy = y + i * h / n; l = L * r.uniform(.42, .72) if i not in (n // 2,) else L; cx = x + L * (.5 if l == L else np.clip(c + r.uniform(-.34, .34), l / L / 2, 1 - l / L / 2)); D.rounded_rectangle([cx - l / 2, yy, cx + l / 2, yy + t], t / 2, fill=255)
        if r.random() < .5: q = cx + l / 2 + t * r.uniform(.8, 1.6); e = t * r.uniform(1.2, 2.4); D.rounded_rectangle([q, yy + t * .1, q + e, yy + t * .9], t * .4, fill=255)
def nuages(im, bandes, seed=4, ombre=1.):
    H, W = im.shape[:2]; r = np.random.default_rng(seed); A = Image.new('L', (W, H)); D = ImageDraw.Draw(A)
    for x, y, L, h in bandes: nuage_forme(D, x, y, L, h, r)
    m = np.asarray(A.filter(ImageFilter.GaussianBlur(6))).astype(np.float32) / 255; m = np.clip((m - .5) * 5 + .5, 0, 1); d = nd.distance_transform_edt(m > .5).astype(np.float32); Y, X = np.mgrid[0:H, 0:W].astype(np.float32); n1, n3 = bruit(H, W, 160, 5, seed), bruit(H, W, 2.2, 2, seed + 3)
    c = 118; q = r.random((H // c + 2, W // c + 2)).astype(np.float32); fe = q[(Y // c).astype(int), (X // c).astype(int)]; jo = np.minimum(X % c, Y % c) < 1.6   # feuilles d'or carrées
    t = .98 + .09 * n1 + .10 * (fe - .5) + .05 * n3 - .07 * jo; o = np.stack([t * .96, t * .74, t * .33], -1); o *= (1 - .10 * (Y / H))[..., None]
    li = np.exp(-((d - 9) / 1.7) ** 2) * .65 + np.exp(-((d - 14) / 1.3) ** 2) * .4; o = o * (1 - li[..., None]) + np.array([1., .90, .62]) * li[..., None]; b = np.exp(-(d / 3.2) ** 2); o = o * (1 - .62 * b[..., None]) + np.array([.42, .20, .10]) * .62 * b[..., None]
    pt = ((X + 9 * ((Y // 18) % 2)) % 18 - 9) ** 2 + (Y % 18 - 9) ** 2 < 3.4; gr = pt & (d > 19) & (d < 19 + 60 * np.clip(n1 + .5, 0, 1.4)); o[gr] = o[gr] * .55 + np.array([1., .92, .66]) * .45   # points gaufrés
    s = G(np.roll(m, (16, 9), (0, 1)), 11) * .55 * ombre; im = im * (1 - s[..., None] * (1 - m[..., None])); return im * (1 - m[..., None]) + o * m[..., None], m
def fleur2d(D, x, y, r, c, coeur, a0=0):
    for k in range(5):
        a = math.radians(a0 + 72 * k - 90); X, Y = x + r * .52 * math.cos(a), y + r * .52 * math.sin(a); D.ellipse([X - r * .46, Y - r * .46, X + r * .46, Y + r * .46], fill=c)
        u, v = x + r * 1.0 * math.cos(a), y + r * 1.0 * math.sin(a); D.polygon([(u, v), (x + r * .72 * math.cos(a - .12), y + r * .72 * math.sin(a - .12)), (x + r * .72 * math.cos(a + .12), y + r * .72 * math.sin(a + .12))], fill=None)
    D.ellipse([x - r * .2, y - r * .2, x + r * .2, y + r * .2], fill=coeur)
def cadre(im, e=46):
    """Bordure de laque noire et rouge, filets d'or, semis de fleurs de cerisier en maki-e, ferrures dorées aux angles."""
    H, W = im.shape[:2]; A = Image.fromarray((np.clip(im, 0, 1) * 255).astype(np.uint8)); D = ImageDraw.Draw(A); T = lambda s, f=1: tuple(int(min(1, v * f) * 255) for v in hx(s)); r = np.random.default_rng(8)
    for q in ([0, 0, W, e], [0, H - e, W, H], [0, 0, e, H], [W - e, 0, W, H]): D.rectangle(q, fill=T('150d14'))
    for L, hor in ((W, 1), (H, 0)):
        n = round(L / 92)
        for i in range(n):
            p = (i + .5) * L / n
            for bord in (0, 1):
                m = e / 2 - 1 if not bord else (H if hor else W) - e / 2 + 1; x, y = (p, m) if hor else (m, p); f = i % 3
                if f == 0: fleur2d(D, x, y, 14, T(ORJ), T('b0301e'), r.uniform(0, 72))
                elif f == 1: fleur2d(D, x, y, 10, T('c8392a'), T(ORJ), r.uniform(0, 72)); [D.ellipse([x + a - 2, y + b - 2, x + a + 2, y + b + 2], fill=T(ORJ, .8)) for a, b in (((22, 6), (-20, -7)) if hor else ((6, 22), (-7, -20)))]
                else: [D.ellipse([x + (k * 11 if hor else 5 * math.sin(k * 2)) - 3.4, y + (5 * math.sin(k * 2) if hor else k * 11) - 2.4, x + (k * 11 if hor else 5 * math.sin(k * 2)) + 3.4, y + (5 * math.sin(k * 2) if hor else k * 11) + 2.4], fill=T('b8863a')) for k in (-2, -1, 0, 1, 2)]
    for o, l, c in ((0, 4, '8a1f18'), (4, 3, ORJ), (e - 9, 3, 'b8863a'), (e - 5, 6, '8a1f18'), (e + 1, 3, ORJ)): D.rectangle([o, o, W - 1 - o, H - 1 - o], outline=T(c), width=l)
    g = 118
    for sx in (0, 1):
        for sy in (0, 1):
            P = [(0, 0), (g, 0), (g - 10, 16), (g - 26, 24), (g - 30, e + 4), (e + 26, e + 4), (e + 8, e + 8), (e + 4, e + 26), (e + 4, g - 30), (24, g - 26), (16, g - 10), (0, g)]; F = lambda p: (W - 1 - p[0] if sx else p[0], H - 1 - p[1] if sy else p[1]); D.polygon([F(p) for p in P], fill=T('c8963a')); D.line([F(p) for p in P + P[:1]], fill=T('6a4214'), width=4); D.line([F((p[0] * .86 + 3, p[1] * .86 + 3)) for p in P[1:]], fill=T('f8dc8a'), width=2); x, y = F((e * .55, e * .55)); fleur2d(D, x, y, 19, T('f8dc8a'), T('8a1f18')); [D.ellipse([F((u, v))[0] - 4, F((u, v))[1] - 4, F((u, v))[0] + 4, F((u, v))[1] + 4], fill=T('f8dc8a')) for u, v in ((g - 34, 20), (20, g - 34))]
    q = np.asarray(A).astype(np.float32) / 255; yy, xx = np.mgrid[0:H, 0:W]; d = np.minimum.reduce([xx, yy, W - 1 - xx, H - 1 - yy]).astype(np.float32); return q * np.where(d > e + 4, 1 - .6 * np.exp(-(d - e - 4) / 18), 1)[..., None]
def branche(w, h, seed=3, sens=1, chemins=None, dens=1.):
    """Branche de cerisier en fleur (rendue en relief) : renvoie couleur et présence."""
    s = Sc(seed); r = s.r; F = []
    def tige(p, a, L, R, prof):
        n = max(3, int(L / 7)); 
        for i in range(n):
            a += r.normal(0, .13); q = (p[0] + 7 * math.cos(a), p[1] + 7 * math.sin(a), p[2] + r.normal(0, .5)); s.cap(p, q, max(.45, R * (1 - i / n * .75)), '4e3434', max(.4, R * (1 - (i + 1) / n * .75)), n=.35, mot=7, r2=1.6); p = q
            if prof and i > 0 and r.random() < .55: tige(p, a + r.choice([-1, 1]) * r.uniform(.35, .85), L * r.uniform(.24, .46), R * (1 - i / n * .75) * .55, prof - 1)
            if R * (1 - i / n) < 1.5 and r.random() < .75 * dens: F.append(p)
        F.append(p); F.append(p)
    for p, a, L, R in chemins: tige(p, a, L, R, 2)
    for p in F:
        x, y, z = p[0] + r.normal(0, 2.4), p[1] + r.normal(0, 2.4), p[2] + 3 + r.uniform(0, 3); R = r.uniform(2.1, 3.3); a0 = r.uniform(0, 6.28); c = ('fbd3de', 'f8b4c8', 'fde6ec', 'f39cb6')[r.integers(4)]
        if r.random() < .16: s.el(x, y, z, R * .5, R * .7, R * .5, 'e0567e'); continue
        for k in range(5): a = a0 + k * 1.2566; s.el(x + R * .62 * math.cos(a), y + R * .62 * math.sin(a), z + .25 * math.sin(a * 2), R * .56, R * .56, .55, c)
        s.el(x, y, z + .5, R * .22, R * .22, .4, 'c02a50'); [s.cap((x, y, z + .5), (x + R * .55 * math.cos(a0 + k * 1.2566 + .6), y + R * .55 * math.sin(a0 + k * 1.2566 + .6), z + 1.1), .11, 'f4d060') for k in range(5)]
    o = s.rend(w, h, 6, 0, 0, phi=0, yaw=0, sun=(-.5, .7, .75), amb=(.62, .58, .72), ss=2, fond=1); return o[..., :3], o[..., 3]
