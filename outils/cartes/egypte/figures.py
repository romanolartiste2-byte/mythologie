# Figures en bas-relief peint, à la manière des tombes : silhouettes courbes, gonflées puis éclairées, cernées d'or.
from moteur import *
ROUGE, OCRE, PEAUV, PEAUL = '9c4a2c', 'd8a25c', '3f8f5c', '2a4fa8'
def cr(P, n=10, ferme=True):  # courbe de Catmull-Rom
    P = np.array(P, float); Q = np.vstack([P[-1:], P, P[:2]]) if ferme else np.vstack([P[:1], P, P[-1:]]); t = np.linspace(0, 1, n, endpoint=False)[:, None]; o = []
    for i in range(len(Q) - 3): a, b, c, d = Q[i:i + 4]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(o + ([] if ferme else [P[-1:]]))
def membre(P, R, n=14):  # membre d'épaisseur variable -> polygone
    C = cr(P, n, False); r = np.interp(np.linspace(0, 1, len(C)), np.linspace(0, 1, len(R)), R); r = nd.gaussian_filter1d(r, n * .35, mode='nearest'); return C, r
class Relief:
    def __init__(s, W, H, S=1., ox=0., oy=0., sens=1, k=2):
        s.W, s.H, s.S, s.ox, s.oy, s.sens, s.k = W, H, S, ox, oy, sens, k; s.c = np.zeros((H, W, 3), np.float32); s.a = np.zeros((H, W), np.float32)
    def xy(s, P): P = np.asarray(P, float); return np.stack([s.ox + s.sens * P[:, 0] * s.S, s.oy + P[:, 1] * s.S], 1)
    def _dessin(s, polys, disques, traits):
        A = [s.xy(p) for p in polys]; pts = A + [np.vstack([s.xy(c) - (r * s.S).max(), s.xy(c) + (r * s.S).max()]) for c, r in disques] + [np.vstack([s.xy(p) - w * s.S, s.xy(p) + w * s.S]) for p, w in traits]; q = np.vstack(pts); x0, y0 = np.maximum(np.floor(q.min(0)).astype(int) - 4, 0); x1, y1 = np.minimum(np.ceil(q.max(0)).astype(int) + 5, [s.W, s.H])
        if x1 <= x0 or y1 <= y0: return None
        k = s.k; im = Image.new('L', ((x1 - x0) * k, (y1 - y0) * k)); D = ImageDraw.Draw(im); f = lambda P: [tuple(v) for v in (P - [x0, y0]) * k]
        for p in A: D.polygon(f(p), fill=255)
        for c, r in disques:
            for (x, y), rr in zip((s.xy(c) - [x0, y0]) * k, r * s.S * k): D.ellipse([x - rr, y - rr, x + rr, y + rr], fill=255)
        for p, w in traits: D.line(f(s.xy(p)), fill=255, width=max(1, int(w * s.S * k)), joint='curve')
        return np.asarray(im.resize((x1 - x0, y1 - y0), Image.BOX)).astype(np.float32) / 255, (slice(y0, y1), slice(x0, x1))
    def add(s, coul, polys=(), membres=(), traits=(), R=.12, cerne=None, ep=.012, motif=None, clip=None, em=0.):
        """R : rayon du bombé ; motif(X, Y, d)->couleur ; clip : masque précédent à respecter."""
        g = s._dessin(polys, membres, traits)
        if g is None: return None
        m, sl = g; m = m * (clip[sl] if clip is not None else 1); R = max(1.5, R * s.S); d = nd.distance_transform_edt(np.pad(m > .5, 1))[1:-1, 1:-1]; t = np.clip(d / R, 0, 1); h = G((R * np.sqrt(1 - (1 - t) ** 2)).astype(np.float32), max(.6, R * .06)); gy, gx = np.gradient(h); nz = 1 / np.sqrt(gx * gx + gy * gy + 1)
        L = np.clip((gx * .55 + gy * .62 + .56) * nz, 0, 1.4) * 1.12 + .30 + .35 * np.clip(-gx * nz, 0, 1) ** 2; c = np.array(hx(coul), np.float32) * np.ones(m.shape + (1,), np.float32)
        if motif: Y, X = np.mgrid[sl].astype(np.float32); c = motif((X - s.ox) / s.S * s.sens, (Y - s.oy) / s.S, d / s.S, c)
        c = c * L[..., None] + em * c
        if cerne: w = max(1., ep * s.S); b = np.clip(1.5 - np.abs(d - w * .6) / w * 1.0, 0, 1)[..., None] * (d <= w * 1.6)[..., None]; c = c * (1 - b) + np.array(hx(cerne)) * (.75 + .5 * L[..., None] * .6) * b
        s.c[sl] = s.c[sl] * (1 - m[..., None]) + c * m[..., None]; s.a[sl] = np.maximum(s.a[sl], m); M = np.zeros((s.H, s.W), np.float32); M[sl] = m; return M
def etoiles_motif(pas, r, c='f0c860', fond=None):
    def f(X, Y, d, col):
        i = np.round(Y / (pas * .86)); u = X / pas + (i % 2) * .5; j = np.round(u); dx, dy = (u - j) * pas, Y - i * pas * .86; a = np.arctan2(dx, -dy); ra = np.hypot(dx, dy); br = r * (.32 + .68 * np.clip(1 - np.abs(((a * 5 / (2 * np.pi)) % 1 + .5) % 1 - .5) * 2.6, 0, 1) ** 1.3); k = np.clip((br - ra) / r * 6 + .5, 0, 1) * np.clip(d / (r * 1.1) - .6, 0, 1); return col * (1 - k[..., None]) + np.array(hx(c), np.float32) * 1.15 * k[..., None]
    return f
def bandes(L, axe=1, pas=.05):  # colliers, bracelets
    def f(X, Y, d, col): v = (np.hypot(X, Y) if axe == 2 else X if axe == 0 else Y) / pas; i = np.floor(v).astype(int) % len(L); return np.array([hx(q) for q in L], np.float32)[i] * np.where(v % 1 < .16, .55, 1)[..., None]
    return f
COL = [LAPIS, OR, TURQ, CORN, OR]
def tete(r, x, y, h, peau, perruque='1a2036', coiffe=None, barbe=False, longue=True, meche=0., ang=0.):
    """Tête de profil tournée vers la gauche ; h = hauteur menton-sommet ; (x, y) = centre."""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang)); f = lambda P: [(x + (a * ca + b * sa) * h, y + (b * ca - a * sa) * h) for a, b in P]; r.add(peau, [cr(f([(-.02, .30), (-.10, .55), (-.16, .72), (.30, .72), (.24, .50), (.22, .20)]), 8)], R=.14 * h, cerne=None)
    if longue: r.add(perruque, [cr(f([(-.24, -.44), (.04, -.56), (.34, -.44), (.46, -.12), (.44, .28), (.50 + meche, .86), (.26 + meche, .92), (.12, .55), (.08, .1)]), 8)], R=.12 * h, cerne=OR2, ep=.018 * h, motif=lambda X, Y, d, c: c * (1 + .28 * np.sin(((X - x) / h + .25 * ((Y - y) / h) ** 2) * 95))[..., None])
    r.add(peau, [cr(f([(-.33, -.40), (-.36, -.24), (-.345, -.12), (-.42, .015), (-.445, .06), (-.385, .095), (-.41, .15), (-.375, .185), (-.40, .235), (-.355, .28), (-.365, .38), (-.27, .435), (-.12, .37), (.08, .28), (.16, 0), (.12, -.40), (-.10, -.48)]), 8)], R=.13 * h, cerne=None)
    r.add(perruque, [cr(f([(-.35, -.30), (-.33, -.46), (-.08, -.57), (.20, -.53), (.40, -.32), (.42, .02), (.30, .30), (.17, .52), (.10, .30), (.115, .10), (.02, -.05), (-.01, -.22), (-.18, -.27)]), 8)], R=.10 * h, cerne=OR2, ep=.016 * h, motif=lambda X, Y, d, c: c * (1 + .28 * np.sin(np.arctan2((Y - y) / h + .1, (X - x) / h - .0) * 40))[..., None])
    r.add(OR, traits=[(f([(-.36, -.285), (-.17, -.245), (.02, -.20), (.41, -.12)]), .055 * h)], R=.03 * h)
    r.add('0c0c18', [cr(f([(-.335, -.06), (-.25, -.115), (-.13, -.075), (.02, -.045), (.02, -.02), (-.13, -.025), (-.24, -.01)]), 6)], R=.01); r.add('f6f0e0', [cr(f([(-.31, -.06), (-.25, -.095), (-.15, -.06), (-.24, -.03)]), 6)], R=.02 * h); r.add('0c0c18', membres=[(np.array(f([(-.245, -.062)])), np.array([.034 * h]))], R=.01); r.add('0c0c18', traits=[(cr(f([(-.34, -.17), (-.24, -.205), (-.08, -.17), (.01, -.13)]), 6, False), .026 * h)], R=.01); r.add('5a2418', traits=[(f([(-.39, .185), (-.29, .178)]), .018 * h)], R=.01)
    r.add(peau, [cr(f([(.05, -.03), (.12, -.05), (.14, .04), (.08, .12), (.05, .08)]), 6)], R=.04 * h, cerne=None)
    if barbe: r.add('1a2036', [cr(f([(-.35, .40), (-.24, .42), (-.27, .66), (-.38, .78), (-.36, .60)]), 6)], R=.05 * h, cerne=OR2, ep=.014 * h)
def nout():
    r = Relief(3000, 1480, 1., 0, 0); st = etoiles_motif(47, 15); b = '1d3c98'; m = lambda P, R: [membre(P, R, 26)]; k = dict(cerne=OR, ep=4.2)
    r.add('142c74', membres=m([(2300, 400), (2392, 620), (2430, 900), (2440, 1150), (2446, 1372)], [104, 84, 58, 56, 30]), R=70, motif=st, **k); r.add('142c74', [cr([(2478, 1352), (2478, 1412), (2300, 1414), (2340, 1390), (2414, 1360)])], R=24, **k)   # jambe arrière
    r.add('142c74', membres=m([(840, 420), (740, 640), (660, 900), (606, 1130), (560, 1330)], [66, 48, 40, 34, 22]), R=45, motif=st, **k); r.add('142c74', [cr([(540, 1320), (586, 1326), (590, 1372), (560, 1414), (486, 1416), (524, 1386)])], R=18, **k)
    # tronc : longue voûte
    tete(r, 596, 352, 236, '2a4fb0', '10173a', ang=52)
    r.add(b, membres=[membre([(800, 402), (980, 330), (1240, 300), (1520, 290), (1800, 288), (2060, 300), (2290, 360), (2452, 580), (2530, 870), (2548, 1150), (2560, 1376)], [92, 112, 98, 80, 84, 114, 128, 100, 66, 60, 33], 30)], polys=[cr([(930, 400), (1000, 500), (1062, 532), (1086, 510), (1090, 400), (1040, 340)])], R=92, motif=st, **k)
    r.add(b, [cr([(2596, 1352), (2598, 1416), (2400, 1418), (2446, 1392), (2524, 1362)])], R=26, **k)
    r.add(b, membres=m([(800, 380), (672, 620), (560, 880), (494, 1130), (440, 1330)], [84, 56, 45, 38, 24]), R=52, motif=st, **k); r.add(b, [cr([(418, 1318), (466, 1328), (470, 1376), (436, 1418), (352, 1420), (398, 1386)])], R=20, **k)
    # bijoux
    for (x, y), a, L, w in (((480, 1180), 104, 88, 46), ((590, 1172), 104, 78, 40), ((630, 700), 112, 116, 40), ((2553, 1270), 90, 118, 46), ((2442, 1262), 90, 104, 40)):
        a = math.radians(a); u, v = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)]); c = np.array([x, y])
        for j, q in enumerate((OR, TURQ, CORN, TURQ, OR)): o = (j - 2) * w / 5; r.add(q, [np.array([c + u * (o - w / 10) - v * L / 2, c + u * (o + w / 10) - v * L / 2, c + u * (o + w / 10) + v * L / 2, c + u * (o - w / 10) + v * L / 2])], R=4)
    for j, q in enumerate((OR, LAPIS, TURQ, CORN, OR, TURQ, OR)): r.add(q, traits=[(cr([(760 + j * 13, 292 - j * 2), (722 + j * 14, 372 + j * 4), (704 + j * 14, 470 + j * 7)], 10, False), 14)], R=6)
    return r
def chou():
    r = Relief(1400, 1190, 1.075, 695, 1130); p = ROUGE; k = dict(cerne=OR, ep=3.2); f = lambda P: cr(P, 10)
    for q, z in ((-1, '86402a'), (1, p)):   # jambes en marche
        x = 48 * q; r.add(z, membres=[membre([(x * .55, -430), (x * 1.0, -250), (x * 1.5, -130), (x * 1.75, -22)], [50, 38, 29, 17], 16)], R=34, **k); r.add(z, [f([(x * 1.75 + 20, -34), (x * 1.75 + 22, 0), (x * 1.75 - 92, 2), (x * 1.75 - 66, -14), (x * 1.75 - 18, -32)])], R=14, **k)
    for q in (-1, 1): r.add(p, membres=[membre([(q * 86, -690), (q * 190, -672), (q * 232, -800), (q * 246, -922)], [32, 27, 23, 15], 18)], R=27, **k); r.add(p, [f([(q * 232, -910), (q * 262, -910), (q * 290, -958), (q * 252, -968), (q * 196, -962), (q * 214, -944)])], R=12, **k)
    r.add(p, [f([(-112, -716), (0, -726), (112, -716), (92, -640), (56, -540), (50, -470), (-50, -470), (-56, -540), (-92, -640)])], R=60, **k)
    r.add('f1e6cb', [f([(-60, -486), (60, -486), (92, -290), (20, -300), (-104, -292)])], R=46, motif=lambda X, Y, d, c: c * (.90 + .13 * np.sin((X + (Y + 480) * -.32 * np.sign(X)) / 5.2))[..., None], **k)
    r.add(OR, [np.array([(-62, -494), (62, -494), (60, -466), (-60, -466)])], R=10, motif=bandes([OR, TURQ, OR, CORN], 0, 14)); r.add(TURQ, [f([(-16, -468), (16, -468), (22, -330), (0, -318), (-22, -330)])], R=12, motif=bandes([TURQ, OR, CORN, OR], 1, 16), **k)
    r.add(LAPIS, [f([(-84, -722), (0, -740), (84, -722), (66, -654), (0, -626), (-66, -654)])], R=16, motif=lambda X, Y, d, c: bandes(COL, 2, 17)(X, Y + 760, d, c), **k)
    tete(r, 6, -810, 150, p, '141a30', barbe=True)
    r.add('f4ecd4', [f([(4, -884), (-16, -950), (-6, -1012), (24, -1034), (40, -1010), (24, -985), (30, -940), (16, -884)])], R=14, motif=lambda X, Y, d, c: c * (.86 + .16 * np.sin((Y + X * .8) / 3))[..., None], **k)
    for q in (-1, 1): [r.add(c, [np.array([(q * 228 + a, -826 + o), (q * 228 + a + 52, -826 + o), (q * 228 + a + 52, -818 + o), (q * 228 + a, -818 + o)])], R=3) for o, c in ((0, OR), (8, TURQ), (16, CORN), (24, OR)) for a in (-22,)]
    return r
def geb():
    r = Relief(1500, 420, 1., 750, 380); p = PEAUV; k = dict(cerne=OR, ep=3.2); f = lambda P: cr(P, 10)
    def feuilles(X, Y, d, c): u, v = X / 30 + np.floor(Y / 34) * .5, Y / 34; a, b = u % 1 - .5, v % 1 - .5; m = np.clip(1.3 - (np.abs(a) * 3.6 + np.abs(b + .1) * 2.2), 0, 1) * (d > 7); return c * (1 - .45 * m[..., None]) + np.array(hx('a9d46a')) * .45 * m[..., None]
    k2 = dict(k, motif=feuilles)
    r.add('2f7048', membres=[membre([(330, -108), (440, -30), (530, -14)], [30, 24, 16], 14)], R=24, **k)
    r.add('2f7048', membres=[membre([(-150, -70), (-330, -190), (-420, -60), (-450, -22)], [60, 44, 34, 18], 18)], R=42, **k2); r.add('2f7048', [f([(-430, -34), (-430, 0), (-540, 2), (-510, -16), (-466, -34)])], R=12, **k)
    r.add(p, membres=[membre([(-120, -56), (-340, -44), (-560, -30), (-640, -24)], [62, 46, 32, 18], 18)], R=44, **k2); r.add(p, [f([(-622, -42), (-620, -4), (-652, 0), (-672, -78), (-654, -86), (-644, -50)])], R=12, **k)
    r.add(p, membres=[membre([(-130, -62), (40, -58), (200, -92), (330, -150)], [66, 50, 58, 74], 18)], R=58, **k2)
    r.add('f1e6cb', [f([(-210, -118), (-60, -122), (10, -104), (6, -14), (-80, -6), (-220, -14)])], R=36, motif=lambda X, Y, d, c: c * (.9 + .13 * np.sin((X * .5 + Y) / 5))[..., None], **k)
    r.add(p, membres=[membre([(330, -170), (392, -74), (300, -22), (212, -16)], [34, 26, 22, 14], 16)], R=26, **k); r.add(LAPIS, [f([(268, -214), (390, -222), (420, -170), (340, -112), (270, -150)])], R=14, motif=lambda X, Y, d, c: bandes(COL, 2, 15)(X - 340, Y + 240, d, c), **k)
    tete(r, 356, -286, 128, p, '12301f', barbe=True)
    return r
def barque(L=560, jour=False, mehen=True):
    """Barque du soleil : coque de papyrus, naos, Rê (faucon le jour, bélier la nuit), Méhen et les rames."""
    r = Relief(L, int(L * .72), L / 200, L / 2, L * .60, k=3); k = dict(cerne=OR2, ep=.7); f = lambda P: cr(P, 8)
    x = np.linspace(-1, 1, 40); up = lambda v: -2 - 22 * np.abs(v) ** 3; coq = np.r_[np.c_[x * 84, up(x)], np.c_[x[::-1] * 76, 11 - 24 * np.abs(x[::-1]) ** 2.6]]
    for i in range(4): r.add('b9853f', traits=[([(52 - i * 5, -2), (70 - i * 5, 26)], 1.6)], R=1); r.add(OR, [f([(68 - i * 5, 20), (72 - i * 5, 19), (76 - i * 5, 34), (70 - i * 5, 33)])], R=2)
    r.add('3f9a58' if not jour else 'e0b04c', [coq], R=9, motif=lambda X, Y, d, c: c * (.86 + .16 * np.sin(Y * 2.2 + (X / 60) ** 2 * 4))[..., None], **k)
    for q in (-1, 1): r.add('58b56a', [f([(q * 82, -20), (q * 88, -34), (q * 80, -50), (q * 96, -54), (q * 104, -44), (q * 98, -28), (q * 90, -14)])], R=5, **k); r.add(CORN, [f([(q * 78, -48), (q * 96, -56), (q * 108, -46), (q * 98, -45), (q * 90, -48)])], R=3, **k)
    for u in (-46, -23, 0, 23, 46): r.add(OR, [np.array([(u - 1.6, -3 - 6 * abs(u / 84) ** 3), (u + 1.6, -3 - 6 * abs(u / 84) ** 3), (u + 1.6, 9 - 24 * abs(u / 76) ** 2.6), (u - 1.6, 9 - 24 * abs(u / 76) ** 2.6)])], R=1.5)
    for y, c in ((-6, 'c99a50'), (-60, 'c99a50')): pass
    r.add('26346e', [np.array([(-22, -5), (22, -5), (20, -58), (-20, -58)])], R=3, motif=etoiles_motif(9, 2.6) if not jour else None)
    # le dieu
    p = '2a4fa8' if not jour else ROUGE; r.add('f1e6cb', [f([(-7, -30), (8, -30), (9, -6), (-11, -6)])], R=5, **k); r.add(p, [f([(-9, -44), (9, -44), (6, -29), (-6, -29)])], R=5, **k); r.add(p, traits=[(cr([(-8, -42), (-14, -34), (-17, -36)], 6, False), 2.6)], R=1.5); r.add(OR, traits=[([(-17, -52), (-17, -5)], 1.1)], R=1); r.add(TURQ, [f([(-9, -45), (0, -47), (9, -45), (6, -40), (-6, -40)])], R=2, motif=bandes(COL, 1, 1.4))
    if jour: r.add('e8d4a0', [f([(-6, -52), (-2, -57), (5, -55), (6, -45), (-3, -45), (-5, -48), (-9.5, -47.5), (-8.5, -51)])], R=3, **k); r.add('1a1420', membres=[(np.array([(-3, -52.)]), np.array([1.1]))], R=1); r.add('1a1420', traits=[([(-3, -51), (-2, -46.5)], .9)], R=1); s = (0, -64)
    else: r.add('8a6a4a', [f([(-10, -48), (-9, -52), (-2, -56), (5, -55), (6, -45), (-3, -45), (-6, -46)])], R=3, **k); r.add('d9b060', traits=[(cr([(-16, -56), (-10, -59), (-4, -56), (2, -58), (9, -60), (15, -56)], 8, False), 1.7)], R=1); r.add('1a1420', membres=[(np.array([(-3.5, -52.)]), np.array([.9]))], R=1); s = (0, -65)
    r.add('ffb43c' if jour else 'e8602c', membres=[(np.array([s], float), np.array([6.6]))], R=6, cerne='ffe9a0', ep=.8, em=.9)
    for q in (-1, 1): r.add(OR, [np.array([(q * 23, -4), (q * 26, -4), (q * 25, -70), (q * 22, -70)])], R=1.5, **k)
    r.add('d9a83f', [f([(-30, -74), (-26, -80), (0, -82), (30, -78), (31, -72), (28, -70), (-28, -70)])], R=4, motif=bandes([LAPIS, OR, CORN, OR, TURQ, OR], 0, 4), **k)
    if mehen and not jour:   # Méhen, le serpent enroulé : il rejoint la barque à la sixième heure
        r.add('d9b23f', membres=[membre([(27, -5), (34, -20), (30, -50), (34, -84), (10, -92), (-24, -91), (-38, -84), (-42, -72)], [1.4, 2.6, 3.0, 3.2, 3.2, 3.2, 3.6, 2.6], 12)], R=3, motif=lambda X, Y, d, c: np.where((np.sin((X + Y) * 1.6) > .3)[..., None], c, np.array(hx('4a8a4a'))), **k)
    for u, c in ((-46, ROUGE), (44, 'b9793c'), (-62, OCRE)):   # équipage
        r.add('f1e6cb', [f([(u - 4, -20), (u + 4, -20), (u + 5, -6), (u - 6, -6)])], R=3, **k); r.add(c, [f([(u - 5, -30), (u + 5, -30), (u + 3, -19), (u - 3, -19)])], R=3, **k); r.add(c, membres=[(np.array([(u - .5, -34.)]), np.array([3.4]))], R=3); r.add('141a30', [f([(u - 3, -37), (u + 3, -38), (u + 5, -30), (u + 1, -29), (u, -34)])], R=2); r.add(c, traits=[([(u - 4, -28), (u - 9, -23), (u - 13, -26)], 2)], R=1)
    return r
def osiris(L=220):
    r = Relief(L, int(L * 1.35), L / 100, L * .46, L * 1.27, k=4); k = dict(cerne=OR, ep=.8); f = lambda P: cr(P, 8)
    r.add('b9893f', [np.array([(-16, 0), (44, 0), (44, -8), (-16, -8)])], R=3, **k); r.add('e0b04c', [f([(10, -8), (42, -8), (44, -62), (36, -64), (34, -38), (8, -38)])], R=5, motif=bandes([LAPIS, OR, CORN, OR, TURQ, OR], 1, 4), **k)
    r.add('f3ecd8', [f([(-10, -8), (-6, -12), (-8, -40), (6, -46), (10, -72), (30, -74), (34, -56), (30, -38), (8, -34), (6, -8), (-18, -7)])], R=9, motif=lambda X, Y, d, c: c * (.93 + .08 * np.sin(X * 1.1 + Y * 1.4))[..., None], **k)
    r.add(PEAUV, traits=[(cr([(24, -64), (6, -58), (-2, -60)], 8, False), 5)], R=3); r.add(OR, traits=[(cr([(0, -40), (-2, -70), (-7, -78), (-12, -74)], 8, False), 2)], R=1); r.add(LAPIS, traits=[([(4, -52), (-10, -80)], 2)], R=1)
    r.add(TURQ, [f([(8, -76), (32, -76), (30, -66), (18, -62), (8, -68)])], R=4, motif=lambda X, Y, d, c: bandes(COL, 2, 3)(X - 20, Y + 84, d, c), **k); r.add(PEAUV, [f([(10, -92), (8, -86), (11, -78), (24, -76), (28, -94), (14, -98)])], R=6, **k); r.add('0c0c18', traits=[([(11, -90), (18, -89)], 1.6)], R=1); r.add('141a30', [f([(10, -79), (14, -78), (11, -68), (7, -66)])], R=2)
    r.add('f6f0dc', [f([(9, -93), (12, -108), (17, -124), (20, -129), (24, -124), (28, -108), (30, -90), (22, -96)])], R=7, **k)
    for q in (-1, 1): r.add('3f9ac0', [f([(20 + q * 7, -96), (20 + q * 15, -110), (20 + q * 13, -122), (20 + q * 8, -118), (20 + q * 7, -106)])], R=3, **k)
    return r
def balance(L=300):
    r = Relief(L, L, L / 100, L / 2, L * .95, k=4); k = dict(cerne=OR2, ep=.6); f = lambda P: cr(P, 8); r.add(OR, [np.array([(-1.8, 0), (1.8, 0), (1.4, -78), (-1.4, -78)])], R=2, **k); r.add(OR, [f([(-14, 0), (-8, -5), (8, -5), (14, 0)])], R=3, **k); r.add(OR, [f([(-38, -73), (0, -77), (38, -73), (38, -70), (0, -72), (-38, -70)])], R=2, **k)
    r.add('f4ecd4', [f([(-2, -78), (-5, -88), (0, -96), (5, -94), (3, -88), (3, -78)])], R=3, **k)
    for q in (-1, 1): r.add('d9c08a', traits=[([(q * 36, -71), (q * 27, -36)], .7), ([(q * 36, -71), (q * 45, -36)], .7)], R=.6); r.add(OR, [f([(q * 36 - 12, -37), (q * 36 + 12, -37), (q * 36 + 6, -31), (q * 36 - 6, -31)])], R=2, **k)
    r.add(CORN, [f([(-42, -44), (-39, -48), (-33, -48), (-30, -44), (-32, -38), (-40, -38)])], R=4, cerne='ffc890', ep=.6, em=.4); r.add('b03a26', [np.array([(-38.5, -48), (-33.5, -48), (-34, -52), (-38, -52)])], R=1.5); r.add('fdf6e0', [f([(34, -38), (32, -50), (36, -62), (42, -60), (39, -54), (40, -46), (37, -38)])], R=3, em=.5, **k); return r
def ammit(L=200):
    r = Relief(L, int(L * .7), L / 100, L / 2, L * .64, k=4); k = dict(cerne=OR2, ep=.8); f = lambda P: cr(P, 8)
    r.add('6a5a6a', [f([(8, -34), (34, -36), (44, -22), (42, 0), (32, 0), (30, -12), (22, -12), (20, 0), (10, 0), (8, -14)])], R=8, **k); r.add('c9934a', [f([(-20, -40), (14, -38), (18, -20), (4, -14), (-6, -14), (-8, 0), (-22, 0), (-16, -14), (-24, -24)])], R=7, **k); r.add('a8652f', [f([(-24, -44), (-10, -50), (2, -40), (0, -24), (-12, -18), (-24, -26)])], R=6, motif=lambda X, Y, d, c: c * (1 + .25 * np.sin(X * 1.5 + Y))[..., None], **k)
    r.add('5a8a4a', [f([(-8, -48), (-18, -52), (-26, -48), (-48, -40), (-49, -36), (-26, -36), (-10, -34)])], R=5, motif=lambda X, Y, d, c: c * (1 + .22 * np.sin(X * 2) * np.sin(Y * 2))[..., None], **k); r.add('f4ecd4', traits=[([(-47, -38), (-24, -39)], 1)], R=.6); r.add('ffd23c', membres=[(np.array([(-21., -48.)]), np.array([1.7]))], R=1, em=.6); r.add(CORN, [f([(-12, -52), (0, -52), (2, -44), (-8, -42)])], R=3, motif=bandes([LAPIS, OR, CORN], 0, 2), **k); return r
def scarabee(L=360):
    r = Relief(L, int(L * .8), L / 100, L / 2, L * .5, k=4); k = dict(cerne=OR, ep=.7); f = lambda P: cr(P, 8)
    for q in (-1, 1):
        for j, c in enumerate((LAPIS, TURQ, CORN)): r.add(c, [f([(q * 8, -6 + j * 5), (q * 24, -16 + j * 6), (q * (48 - j * 6), -14 + j * 8), (q * (42 - j * 6), -6 + j * 8), (q * 20, -2 + j * 5), (q * 8, 2 + j * 4)])], R=3, motif=lambda X, Y, d, cc: cc * (.8 + .25 * (np.sin(X * 2.1) > -.4))[..., None], **k)
        r.add('16306e', traits=[(cr([(q * 7, -8), (q * 14, -20), (q * 8, -27)], 8, False), 2), (cr([(q * 8, 12), (q * 14, 22), (q * 8, 30)], 8, False), 2)], R=1)
    r.add('1f4fa8', [f([(0, -14), (10, -10), (13, 4), (9, 18), (0, 22), (-9, 18), (-13, 4), (-10, -10)])], R=10, **k); r.add(OR, traits=[([(0, -6), (0, 21)], .9), (cr([(-11, -5), (0, -2), (11, -5)], 8, False), .9)], R=.6); r.add('1a3f8a', [f([(-8, -12), (0, -17), (8, -12), (0, -8)])], R=4, **k); r.add('ffb43c', membres=[(np.array([(0., -31.)]), np.array([8.5]))], R=8, cerne='fff0b0', ep=.8, em=1.); return r
def faucon(L=150):
    r = Relief(L, L, L / 100, L / 2, L * .94, k=4); k = dict(cerne=OR, ep=1.); f = lambda P: cr(P, 8); r.add('4f6a9c', [f([(-6, -74), (10, -72), (20, -50), (26, -22), (34, 2), (24, 0), (14, -14), (-2, -12), (-14, -30), (-14, -54)])], R=12, motif=lambda X, Y, d, c: c * (.85 + .25 * (np.sin(Y * .9 + X * .5) > 0))[..., None], **k); r.add('f0dcae', [f([(-14, -54), (-6, -58), (0, -36), (-4, -14), (-14, -30)])], R=6, **k); r.add('e8d4a0', [f([(-14, -66), (-10, -80), (4, -84), (14, -74), (10, -60), (-6, -56)])], R=9, **k); r.add('3a3a44', [f([(-13, -72), (-22, -66), (-20, -58), (-13, -64)])], R=3); r.add('0c0c18', membres=[(np.array([(-4., -73.)]), np.array([3.]))], traits=[([(-4, -72), (-2, -60)], 2.4)], R=1); r.add('c98a3c', traits=[([(-2, -14), (-4, 0), (-12, 0)], 3), ([(6, -14), (6, 0), (-2, 0)], 3)], R=2); return r
def lion(L=170):  # avant-train d'Aker
    r = Relief(L, L, L / 100, L / 2, L * .94, k=4); k = dict(cerne=OR, ep=1.); f = lambda P: cr(P, 8); r.add('d9a550', [f([(40, -48), (10, -50), (-10, -40), (-12, -14), (-40, -12), (-44, 0), (44, 0), (46, -30)])], R=14, **k); r.add('a8652f', [f([(-8, -78), (14, -76), (26, -56), (18, -34), (0, -24), (-14, -36)])], R=9, motif=lambda X, Y, d, c: c * (1 + .3 * np.sin(np.arctan2(Y + 55, X) * 26))[..., None], **k); r.add('e6b660', [f([(-10, -72), (4, -74), (10, -56), (2, -42), (-14, -42), (-24, -46), (-24, -54), (-14, -60)])], R=9, **k); r.add('0c0c18', traits=[([(-13, -62), (-3, -61)], 2.2), ([(-23, -48), (-14, -47)], 1.2)], membres=[(np.array([(-23., -53.)]), np.array([2.]))], R=1); r.add('e6b660', membres=[(np.array([(8., -74.)]), np.array([5.]))], R=4, **k); return r
def babouin(L=90):
    r = Relief(L, L, L / 100, L / 2, L * .94, k=4); k = dict(cerne=OR, ep=1.2); f = lambda P: cr(P, 8); r.add('8f7a86', [f([(-4, -70), (14, -66), (26, -36), (28, 0), (-20, 0), (-16, -10), (-6, -14), (-12, -40)])], R=14, motif=lambda X, Y, d, c: c * (1 + .2 * np.sin(Y * 1.2 + X * .4))[..., None], **k); r.add('c98a6a', [f([(-6, -76), (6, -78), (8, -64), (-6, -58), (-22, -58), (-22, -66)])], R=7, **k); r.add('0c0c18', membres=[(np.array([(-7., -70.)]), np.array([2.]))], R=1); r.add('8f7a86', traits=[([(-6, -46), (-22, -56), (-24, -74)], 7), ([(2, -46), (-12, -60), (-12, -80)], 6)], R=3); return r
if __name__ == '__main__':
    A = np.zeros((2300, 3000, 3), np.float32) + np.array(hx('16204a')) * .7
    def p(r, x, y): h, w = r.a.shape; h, w = min(h, 2300 - y), min(w, 3000 - x); a = r.a[:h, :w, None]; A[y:y + h, x:x + w] = A[y:y + h, x:x + w] * (1 - a) + r.c[:h, :w] * a
    p(nout(), 0, 0); p(geb(), 750, 1040); p(chou(), 850, 360); x = 20
    for r in (barque(), barque(560, True), osiris(), balance(), ammit(), scarabee(), faucon(), lion(), babouin()): p(r, x, 1600); x += r.W + 20
    Image.fromarray((np.clip(A, 0, 1) * 255).astype(np.uint8)).save('fig.png')
