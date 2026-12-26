# Un décor par lieu, d'après l'architecture ou le paysage réel (ou la scène du mythe quand le lieu est légendaire).
from sdf import *
CYP, CUIV, EAU, HERBE, PAILLE, OS = '6b4a3a', '5f8f86', '2f7fa8', '6f9a4e', 'cfa868', 'efe6d2'
def sol(s, a=46, c=40, col=HERBE, z=0, h=1.5, n=1.): s.el(0, -.8, z, a, h + .8, c, col, n=n, mot=5, r2=5., sol=1)
def eau(s, x, z, a, c, col=EAU, y=0): s.el(x, y - .2, z, a, 1.1, c, col, bri=.9, n=.35, r2=3., sol=1)
def rang(s, n, x0, x1, z0, z1, H=6): [s.lanterne(x0 + (x1 - x0) * k / (n - 1), z0 + (z1 - z0) * k / (n - 1), H) for k in range(n)]
def drapeau(s, x, z, H, c, y=0): s.cap((x, y, z), (x, y + H, z), .4, 'd8c8a0'); s.bo(x + 2.1, y + H * .32, z, 3.6, H * .66, .3, c)
def izumo(s):
    """Taisha-zukuri : plancher très haut, pignon en façade, escalier couvert sur le côté droit, chigi croisés ; grande corde du Kaguraden."""
    sol(s); s.bo(0, 0, -8, 58, 3, 46, PIER, mot=4)
    for u in (-13, 0, 13):
        for w in (-22, -8, 6): s.cy(u, 3, w, 1.7, 27, '8a5a3c')
    s.bo(0, 14, -8, 34, 1.6, 36, '9a6a44', mot=8); [s.cap((k * 16.5, 18, -25), (k * 16.5, 18, 9.5), .5, '8a5a3c') for k in (-1, 1)]; s.cap((-16, 18, 9.5), (4, 18, 9.5), .5, '8a5a3c')
    s.bo(0, 15.6, -8, 27, 13, 28, 'c79a68', mot=8); s.bo(6, 16, 6.2, 7, 9, .6, '6a4630'); s.toit(0, 27, -8, 40, 19, 46, CYP, 90, mot=10, or_=False)
    s.bo(0, 45, -8, 3, 2.6, 42, '5a3c2e')
    for w in (-22, -8, 6): s.cap((-3, 48.6, w), (3, 48.6, w), 1.2, 'e0b878')
    for w in (-26, 10): [s.cap((k * -4, 42, w), (k * 6.5, 57, w), .8, 'e8c288') for k in (-1, 1)]
    s.escalier(6, 9, 8, 14, 20, 11, c='b98a5c'); s.toit(6, 22, 20, 24, 7, 13, CYP, 90, mot=10, or_=False); [s.cy(6 + k * 4.5, 0, 30, .6, 22, '8a5a3c') for k in (-1, 1)]
    s.torii(-14, 40, 17, c='8d8a92', simple=True); s.corde((-22, 14, 40), (-6, 14, 40), 2.1, 1.2, 2); s.pin(-38, 18, 24); s.pin(36, 22, 20); s.pin(-36, -20, 26); s.cedre(38, -14, 30)
def ise(s):
    """Shimmei-zukuri : bois de cyprès nu, chaume, dix rondins, clôtures, à côté du terrain vide de la prochaine reconstruction."""
    sol(s, 48, 42, 'c9c2b4', n=.2); s.shimmei(0, -10, 36, 9, 18, pilotis=6); s.shimmei(-34, -24, 12, 5, 8, pilotis=3); s.shimmei(34, -24, 12, 5, 8, pilotis=3)
    for z in (12, 16.5):
        for x in np.arange(-32, 33, 2.6):
            if abs(x) > 6: s.bo(x, 0, z, 2., 6.5 - (z - 12) * .3, .6, 'c99b66')
        [s.cap((k * 6, 6.6, z), (k * 33, 6.6, z), .5, 'a8794c') for k in (-1, 1)]
    s.bo(0, 0, 14, 9, 9, 3, 'c99b66', mot=8); s.toit(0, 9, 14, 13, 5, 10, CHAUME, mot=2, or_=False); s.torii(0, 34, 19, c='c49a68', simple=True)
    for x, z in ((-44, 6), (-42, -10), (44, 4), (42, -12), (-24, -36), (24, -36), (0, -38), (-40, 26), (40, 24)): s.cedre(x, z, s.r.uniform(30, 40))
def fushimi(s):
    """Mille torii montant la colline, renards à la clé et à la gerbe, grand portail rouge."""
    sol(s); s.mont(12, -22, 40, 30, 1.2, '4f7a4a', 2.5, mot=5); s.salle(-20, -4, 30, 9, 17, toit=CYP, mot=10)
    for i in range(17): t = i / 16; a = t * 2.6; s.torii(16 + 13 * math.sin(a * 1.4), 24 - 34 * t, 10.5 - 3 * t, y=22 * t ** 1.3 * (t > .15), ang=-14 + 30 * math.cos(a * 1.4) * .6)
    s.torii(-20, 34, 23); s.bo(-31, 0, 40, 6, 5, 5, PIER, mot=4); s.bete(-31, 40, 1.15, y=5, ang=-10); s.bo(-7, 0, 41, 6, 5, 5, PIER, mot=4); s.bete(-7, 41, 1.15, y=5, ang=10); s.cap((-29.5, 11, 45), (-29.5, 13.5, 45), .5, ORJ); s.el(-5.6, 11.6, 45.2, .9, .9, .9, ORJ, bri=.8)
    s.bosq([(-42, 10), (-40, -18), (42, 6), (38, -34), (-8, -34)], 24, 'cedre'); s.cerisier(40, 28, 17)
def kyoto(s):
    """La capitale : pagode à cinq étages, pont de Gojo à boules de bronze, rues en damier."""
    sol(s, 48, 42, '8a9a62', n=.3); s.pagode(-20, -14, 23, 5, 8.2); eau(s, 6, 27, 11, 26); s.pont(6, 26, 40, 6, 9, c='a8643c'); [s.el(6 + u, 7.4 + 4 * (1 - abs(u) / 18), 26 + w, .95, 1.4, .95, ORJ, bri=.6) for u in (-17, -6, 6, 17) for w in (-5.1, 5.1)]
    s.salle(22, -18, 26, 8, 15, ang=0, toit=TUILE); 
    for i, x in enumerate((-40, -30, -20)):
        for z in (12, 24): s.salle(x, z, 7.5, 4, 6, base=.6, marches=0, gal=0, bois='6a4a38', corps='e8dcc4', toit=('56607a', '6b5a50')[i % 2])
    for i, x in enumerate((28, 38)):
        for z in (6, 18): s.salle(x, z, 7.5, 4, 6, base=.6, marches=0, gal=0, bois='6a4a38', corps='e8dcc4')
    s.cerisier(-2, 6, 17); s.cerisier(-36, -12, 15); s.cerisier(38, 34, 14); s.pin(0, -30, 20)
def kurama(s):
    """Porte rouge, escalier aux lanternes rouges dans les cèdres, et l'éventail du tengu."""
    s.mont(0, -10, 50, 46, 1.15, '456e4a', 2.6, mot=5, cr=.62); s.escalier(0, -2, 9, 26, 40, 16, y=0); s.salle(0, -14, 24, 8, 13, y=27, toit=CUIV, marches=0)
    for k in range(7): [(s.cy(q * 7, 25 - k * 3.9, 2 + k * 5.6, .4, 5, VERM), s.bo(q * 7, 30 - k * 3.9, 2 + k * 5.6, 2, 2.6, 2, 'ffd98a', em=.7), s.bo(q * 7, 32.4 - k * 3.9, 2 + k * 5.6, 3, .7, 3, VERM)) for q in (-1, 1)]
    for q in (-1, 1): s.cy(q * 7, 0, 42, 1.2, 11, VERM)
    s.toit(0, 11, 42, 25, 7, 13, TUILE, 0, 1., 1.6, 1); s.bosq([(-24, 8), (-34, 22), (24, 6), (34, 20), (-20, 24), (22, 24), (-14, -30), (16, -30), (-40, 2), (40, 0)], 27, 'cedre'); s.bosq([(-30, 36), (30, 37)], 15, 'cerisier')
def hiei(s):
    s.mont(0, -8, 50, 36, 1.0, '456e4a', 2.6, mot=5, cr=.55); s.salle(0, -4, 36, 9, 18, y=18, base=3, toit=CUIV, mot=1, marches=0); s.escalier(0, 10, 9, 18, 26, 11); s.pagode(-30, 4, 10, 2, 7, y=9); s.bosq([(-20, 20), (20, 20), (32, 8), (-38, 20), (38, 22), (26, -20), (-24, -22), (0, -28)], 24, 'cedre')
def yamato(s, x=0):
    """Kashihara : sanctuaire de Jimmu au pied du mont Unebi, corbeau à trois pattes."""
    sol(s); s.mont(4, -30, 34, 30, 1.2, '3f6f4a', 3, mot=5); s.salle(0, -4, 42, 9, 18, toit=CYP, mot=10, bois='a8744c', corps='e8d8b4'); [s.salle(k * 32, 6, 13, 6, 10, toit=CYP, mot=10, bois='a8744c', corps='e8d8b4', ang=90, marches=0) for k in (-1, 1)]; s.torii(0, 32, 20, c='c49a68', simple=True); rang(s, 3, -24, -12, 26, 26); rang(s, 3, 12, 24, 26, 26)
    x, y, z = 0, 25.5, 32; s.el(x, y, z, 1.6, 1.8, 3., '1c1a28'); s.el(x, y + 2.2, z + 2, 1.2, 1.2, 1.4, '1c1a28'); s.cap((x, y + 2, z + 3), (x, y + 1.7, z + 5), .5, ORJ, .15); [s.cap((x + k * 1, y + .5, z), (x + k * 7, y + 4.5, z - 1), 1.1, '1c1a28', .3) for k in (-1, 1)]; [s.cap((x + k, y - 1, z), (x + k, y - 3.6, z + .4), .28, ORJ) for k in (-1, 0, 1)]; s.bosq([(-42, -10), (42, -12), (-40, 26), (40, 26)], 22)
def miwa(s):
    """La montagne est le dieu : pas de salle pour lui, une salle de prière et le triple torii ; serpent et vase de saké."""
    sol(s); s.mont(0, -18, 46, 42, 1.0, '2f6448', 2.6, mot=5); s.salle(0, 12, 30, 8, 13, toit=CYP, mot=10, bois='8a5a3c', corps='d8c49c'); s.corde((-13, 10, 22), (13, 10, 22), 1.6, 1.8, 3)
    s.torii(0, 40, 15, c='8a5a3c', simple=True); s.torii(-13, 40, 10, c='8a5a3c', simple=True); s.torii(13, 40, 10, c='8a5a3c', simple=True); s.bosq([(-34, 14), (34, 14), (-42, 28), (42, 26), (-26, 26), (26, 26)], 28, 'cedre')
    P = [(24, 1.2, 40), (28, 1.2, 43), (33, 1.2, 40), (37, 1.4, 43), (40, 4, 41), (39, 7, 42)]; [s.cap(P[i], P[i + 1], 1.1, 'f6f2ea') for i in range(5)]
def kofun(s, moat=2):
    """Tombe en trou de serrure : butte ronde, avant carré, douves et haniwa."""
    eau(s, 0, 0, 49, 40); s.el(0, -1, 0, 42, 3.4, 33, HERBE, n=.8, mot=5, r2=4.); eau(s, 0, 0, 37, 28, y=1.8)
    s.cy(0, 0, -11, 19, 6, '5b8f4c', 17, n=.8, mot=5, r2=3.); s.cy(0, 5.5, -11, 15, 6, '4f8648', 12.5, n=.8, mot=5, r2=3.); s.cy(0, 11, -11, 11, 6, '467c44', 7, n=.8, mot=5, r2=3.)
    s.bo(0, 0, 13, 32, 6, 22, '5b8f4c', fruit=3, mot=5); s.bo(0, 5.5, 13, 25, 5, 19, '4f8648', fruit=3, mot=5); s.bo(0, 10, 13, 17, 3.5, 17, '467c44', fruit=3, mot=5); s.bosq([(0, -11), (-5, -14), (5, -13), (-3, -6), (4, -7)], 12, 'pin', y=15); s.bosq([(-5, 14), (5, 15), (0, 10)], 9, 'pin', y=12)
    for a in np.linspace(0, 6.1, 26): x, z = 40 * math.cos(a), 31 * math.sin(a); s.cy(x, 2, z, .9, 3.6, 'c9784a', 1.1)
    s.torii(0, 30.5, 8, y=2, c='b0aab4', simple=True)
def sumiyoshi(s):
    """Quatre salles à toit droit, pont très courbé, lanternes des marins, le bol d'Issun-boshi."""
    sol(s); [s.salle(x, z, 17, 6.5, 13, ang=90, toit=CYP, mot=10, croupe=0, pig=0, marches=0) for x, z in ((-26, -24), (-4, -24), (-26, -2), (-4, -2))]; eau(s, 18, 24, 32, 10); s.pont(14, 25, 40, 13, 10); s.torii(30, -2, 20); rang(s, 3, 22, 40, 10, 10, 8); s.pin(36, -20, 26); s.pin(-42, 22, 22); s.pin(20, -30, 22)
    s.el(-20, 2.2, 28, 4.2, 2.2, 4.2, '7a2418', bri=.6); s.cap((-20, 3, 28), (-20, 8, 28), .9, 'f0c8a0'); s.el(-20, 9, 28, 1.3, 1.5, 1.3, 'f0c8a0'); s.cap((-17, 4, 29), (-14, 11, 29), .3, 'd8b070'); eau(s, -20, 28, 10, 6)
def awaji(s):
    """Izanagi Jingu, et le pilier d'Onogoro né du sel."""
    sol(s); s.salle(-6, -10, 34, 9, 18, toit=CYP, mot=10, bois='9a6a48', corps='e4d4b0'); s.torii(-6, 24, 20, c='a8a4ac', simple=True); s.roc(32, 12, 11, 7, 9); s.cy(32, 4, 12, 2.2, 26, 'e8dcc4'); s.corde((28, 18, 14), (36, 18, 14), 1.2, 1., 2); s.bosq([(-40, -10), (-36, 22), (20, -28), (40, -14)], 26); [s.cap((14 - k * 3, 0, 30), (15 - k * 3, 9 - k, 28), .6, 'c49a68') for k in (0,)]; rang(s, 2, -18, 6, 20, 20)
def takasago(s):
    """Le couple de pins jumeaux, avec le vieux Jo au râteau et la vieille Uba au balai."""
    sol(s, 46, 34, 'd9cba0', n=.3); eau(s, 0, -26, 46, 14)
    for q, c in ((-1, '2a5f46'), (1, '3f7a4c')):
        P = [(q * 14, 0, -4), (q * 9, 14, -4), (q * 13, 26, -3), (q * 5, 38, -4)]; [s.cap(P[i], P[i + 1], 3.2 - i * .7, '6a4232', 2.6 - i * .7, n=.8, mot=7, r2=2.5) for i in range(3)]
        for x, y, r in ((20, 26, 13), (6, 34, 11), (24, 38, 11), (10, 45, 12)): s.el(q * x, y, -4 + s.r.uniform(-4, 4), r, r * .34, r * .8, c, n=3., mot=5, r2=2.4)
    for x, c, m in ((-16, '5a6a8a', 1), (16, 'a8505a', 0)): s.cy(x, 1, 20, 3.6, 9, c, 1.8); s.el(x, 12, 20, 1.9, 2.2, 1.9, 'f0d0b0'); s.el(x, 13.4, 19.6, 2, 1.4, 2, 'f4f0ea'); s.cap((x + 3, 1, 23), (x + 1.4, 12, 22), .35, 'b98a56'); s.bo(x + 3.2, .6, 23.4, 5, 1.6, 1, 'd8b070')
    s.torii(0, 32, 13, c='a8a4ac', simple=True)
def himeji(s):
    """Le château du Héron blanc, et le puits d'Okiku."""
    sol(s); s.bo(0, 0, -4, 78, 7, 58, PIER, fruit=4, mot=4); s.chateau(6, -10, 32, 5, y=6, toit='7b8798'); s.chateau(-24, -4, 14, 3, y=6, toit='7b8798'); s.chateau(30, 6, 12, 2, y=6, toit='7b8798')
    for x0, x1, z in ((-36, -8, 20), (8, 36, 20)): s.bo((x0 + x1) / 2, 7, z, x1 - x0, 6, 2.4, 'f6f2ea'); s.toit((x0 + x1) / 2, 13, z, x1 - x0 + 2, 2.6, 6, '7b8798', or_=False)
    s.bosq([(-30, 32), (-14, 36), (28, 34), (40, 30)], 15, 'cerisier'); s.cy(8, 0, 36, 4, 4, PIER, mot=4); s.cy(8, 3.6, 36, 3, .6, '121020'); s.el(8, 9, 36, 1.5, 3.4, 1.2, 'dfeaff', em=.5); s.el(8, 13, 36, 1.3, 1.5, 1.2, 'dfeaff', em=.5); s.el(8, 13.6, 35.6, 1.6, 1.8, 1.3, '141420')
def mikami(s):
    """Le mille-pattes enroulé autour du mont Mikami, et le long pont de Seta."""
    s.mont(8, -10, 34, 46, 1.05, '3f7050', 3, mot=5); eau(s, -20, 26, 30, 14); s.pont(-14, 28, 52, 5, 7, c='a8643c'); prev = None
    for t in np.linspace(0, 1, 74):
        a = t * 6.2 * math.pi - .6; h = 6 + 34 * t; r = 34 * (1 - (h / 46) ** (1 / 1.05)) + 2.2; q = (8 + r * math.cos(a), h, -10 + r * math.sin(a))
        if prev: s.cap(prev, q, 2. - t * .5, 'a8321f' if len(s.P) % 4 < 2 else 'd8642c', bri=.4); b = (r + 4.2) / r; s.cap(q, (8 + r * b * math.cos(a), h - 3, -10 + r * b * math.sin(a)), .45, 'f0b040', .15)
        prev = q
    x, y, z = prev; s.el(x, y + 2, z, 3, 2.6, 3, 'c03a20'); [s.el(x + k * 1.6, y + 3, z + 2.2, .9, .9, .9, 'ffe070', em=1.) for k in (-1, 1)]; [s.cap((x + k, y + 3.6, z), (x + k * 6, y + 9, z + 1), .4, 'f0b040', .15) for k in (-1, 1)]; s.pin(38, 18, 18); s.pin(-42, 8, 18)
def ibuki(s):
    """Le dieu du mont Ibuki, en sanglier blanc, dans la grêle."""
    s.mont(0, -14, 50, 46, 1.2, '5d7566', 2.6, mot=7); s.mont(-26, 2, 26, 22, 1.2, '4a6f52', 3, mot=5); f = 1.
    B = 'f3f0ee'; s.el(9, 12.5, 26, 11, 7.6, 6.2, B); s.el(1, 14, 26.5, 8, 8, 6.2, B); s.cap((-2, 13.6, 27), (-9, 11, 28.5), 5.2, B, 3.6); s.cap((-9, 11, 28.5), (-16, 7.6, 30), 3.4, 'e9e2de', 1.9); s.el(-17.6, 7.2, 30.4, 1., 1.9, 1.9, 'd89a98')
    for i in range(14): x = -8 + i * 1.9; y = 16.4 + 5.2 * math.sin(math.pi * min(1, (i + 3) / 15)) - i * .12; s.cap((x, y - 3, 26.5), (x + 2.6, y + 2.6, 26.5), 1.1, 'd8d2d6', .15)
    [s.cap((-13, 7, 30 + k * 1.9), (-14.6, 11.6, 30 + k * 3.8), .75, 'fff6dc', .12) for k in (-1, 1)]; [s.cap((-6, 15, 28 + k * 2.6), (-4, 20.5, 28 + k * 4.4), 1.5, 'e6dcd8', .25) for k in (-1, 1)]; s.el(-9.4, 12.8, 32, .8, .8, .6, 'c02818', em=.8)
    [s.cap((x, 8, 26.5 + k * 3), (x + 1, 3, 26.5 + k * 3.2), 2.2, B, 1.3) or s.cap((x + 1, 3, 26.5 + k * 3.2), (x, .4, 26.5 + k * 3.2), 1.1, '6a5a58', 1.) for x in (0, 15) for k in (-1, 1)]; s.cap((19.5, 13, 26), (23, 10, 27), .5, B, .8)
    for _ in range(26): x, y, z = s.r.uniform(-40, 40), s.r.uniform(20, 50), s.r.uniform(5, 30); s.el(x, y, z, .8, .8, .8, 'eaf4ff', em=.3)
    s.bosq([(-36, 26), (36, 20), (34, 34)], 15)
def nobono(s):
    """Yamato Takeru, changé en grand oiseau blanc, quitte sa tombe."""
    sol(s); s.cy(0, 0, 0, 26, 9, '5b8f4c', 19, n=1, mot=5, r2=3.); s.cy(0, 8, 0, 17, 7, '4f8648', 9, n=1, mot=5, r2=3.); s.torii(0, 32, 13, c='a8a4ac', simple=True); x, y, z = 6, 34, 6
    s.cap((x - 7, y - 2, z), (x + 4, y + 2, z), 2.6, 'fbf8f2', 1.9); s.cap((x + 4, y + 2, z), (x + 13, y + 7, z), 1.4, 'fbf8f2', .7); s.el(x + 13.6, y + 7.4, z, 1.4, 1.2, 1.2, 'fbf8f2'); s.cap((x + 14.6, y + 7.4, z), (x + 19, y + 7.6, z), .5, '30303a', .1); s.cap((x - 8, y - 2, z), (x - 17, y - 6, z), .4, '30303a')
    for k in (-1, 1):
        for i in range(8): t = i / 7; s.cap((x + 2 - 4 * t, y + 2, z + k), (x + 4 - 17 * t, y + 15 - 7 * t * t - (k > 0) * 7, z + k * (20 - 6 * t)), 1.1, 'fbf8f2' if t < .7 else '2a2a36', .45)
    s.bosq([(-36, -8), (36, -12), (-34, 22), (38, 20)], 22); 
def shinoda(s):
    """Kuzunoha, renarde blanche, dans son bois ; feuilles de kudzu et petit autel."""
    sol(s); s.bete(4, 16, 3., ang=-6); s.salle(-20, -6, 13, 6, 9, toit=CYP, mot=10, base=5, marches=0); [s.torii(-20, z, 11 + z * .12) for z in (14, 22, 30)]
    s.bosq([(-40, -8), (-34, -26), (-14, -28), (6, -28), (24, -24), (40, -14), (38, 6), (-42, 20)], 30, 'cedre'); s.bosq([(26, -4)], 22, 'cerisier'); [s.el(s.r.uniform(16, 42), 1.6, s.r.uniform(18, 36), 3.4, 1., 2.6, '5fae58', n=.6, mot=5, r2=1.) for _ in range(12)]; [s.el(s.r.uniform(18, 40), 3, s.r.uniform(20, 34), .7, 1.6, .7, 'a86ac8') for _ in range(7)]
def yoshino(s):
    s.mont(-8, -12, 46, 32, 1.0, '6f8a5a', 3, mot=5); s.mont(24, -4, 28, 20, 1.0, '7f955f', 3, mot=5)
    for _ in range(46):
        x, z = s.r.uniform(-44, 44), s.r.uniform(-20, 34); h = max(0, 32 * (1 - math.hypot(x + 8, z + 12) / 46), 20 * (1 - math.hypot(x - 24, z + 4) / 28)); s.el(x, h + 4, z, s.r.uniform(4, 6), s.r.uniform(3, 4.4), 5, ('f6a3bd', 'fbc4d4', 'f08cac')[s.r.integers(3)], n=2., mot=5, r2=1.8)
    s.salle(-6, 6, 26, 9, 15, y=20, toit=CYP, mot=10, marches=0); s.escalier(-6, 18, 7, 20, 22, 10)
def katsuragi(s):
    """Hitokotonushi, le dieu d'un seul mot : sanctuaire et son vieux ginkgo doré."""
    sol(s); s.mont(-10, -22, 42, 34, 1.1, '3f6f4a', 3, mot=5); s.salle(-10, 6, 28, 8, 14, toit=CYP, mot=10); s.torii(-10, 34, 17); s.cy(26, 0, 12, 3.4, 22, '7a5a48', 2, n=1, mot=7, r2=2.)
    for x, y, z, r in ((26, 34, 12, 12), (18, 27, 14, 9), (34, 27, 14, 9), (26, 25, 20, 9), (26, 44, 12, 7)): s.el(x, y, z, r, r * .85, r, 'f0b830', n=3, mot=5, r2=1.8)
    [s.el(s.r.uniform(14, 42), .8, s.r.uniform(14, 34), 1.6, .5, 1.2, 'f0b830') for _ in range(22)]; s.bosq([(-42, 14), (-36, 30)], 24, 'cedre')
def oe(s):
    """Le palais de fer de Shuten-doji sur le mont Oe : portail aux cornes, feux verts, massue."""
    s.mont(0, -8, 50, 40, .9, '4a4654', 2.6, mot=7, cr=.55); y = 20; s.bo(0, y, -10, 52, 8, 30, '3a3844', fruit=2, mot=4); s.salle(0, -12, 30, 9, 18, y=y + 7, toit='3a2230', corps='6a2420', cm=3, bois='1c1a26', marches=0); s.salle(0, -12, 17, 7, 10, y=y + 27, toit='3a2230', corps='6a2420', bois='1c1a26', marches=0, base=0, gal=0)
    s.escalier(0, 5, 9, 20, 26, 12, c='6a6474'); [s.cy(k * 8, 0, 34, 2., 17, '1c1a26') for k in (-1, 1)]; s.toit(0, 17, 34, 26, 7, 12, '3a2230', 0, 1., 2.4, 1); [s.cap((k * 5, 23, 34), (k * 11, 33, 35), 1.6, OS, .2) for k in (-1, 1)]
    s.cap((30, 0, 34), (36, 22, 30), 1.3, '2a2a36', 3.4); [s.el(30 + 6 * t + 3 * math.cos(a), 22 * t, 34 - 4 * t + 3 * math.sin(a), .9, .9, .9, 'b8b8c8', bri=.7) for t in (.5, .65, .8, .95) for a in (0, 1.5, 3., 4.5)]
    for x, z in ((-16, 34), (16, 34), (-22, 6), (22, 6)): Y = 0 if z > 20 else 20; s.cy(x, Y, z, 1.6, 6, '2a2a36', 2.4); s.el(x, Y + 8, z, 2, 3.6, 2, '7dffb0', em=1.3); s.lam.append((x, Y + 9, z + 2, .4, 1.3, .7, 12))
    [s.roc(x, z, 6, 9, 5, col='4a4654') for x, z in ((-38, 20), (40, 10), (-34, -14), (36, -18))]
def tango(s):
    """Urashima et la tortue, devant le petit sanctuaire de la côte de Tango."""
    sol(s, 47, 40, 'e2d2a4', n=.3); eau(s, 0, 30, 46, 14); s.salle(-22, -14, 22, 7, 13, toit=CYP, mot=10, bois='9a6a48', corps='e4d4b0'); x, z = 14, 20
    s.el(x, 4, z, 14, 8, 11, '5a7a48', mot=9); s.el(x, 2.6, z, 15, 3, 12, 'c9b06a'); s.cap((x + 12, 4, z + 2), (x + 20, 10, z + 4), 3, '9ab070', 2.6); s.el(x + 21, 11, z + 4.4, 4, 3.3, 3.2, '9ab070'); s.el(x + 23, 12, z + 7, .7, .8, .5, '14141c'); [s.cap((x + a, 2.4, z + b * 9), (x + a * 1.5, .8, z + b * 16), 2.4, '9ab070', 1.4) for a in (-8, 8) for b in (-1, 1)]
    s.cap((x - 1, 11, z), (x - 1, 17, z), 2.4, '3f6f9a', 1.8); s.el(x - 1, 20.4, z, 2, 2.3, 2, 'f0cda8'); s.el(x - 1, 21.6, z - .4, 2.1, 1.7, 2., '1c1a24'); s.cap((x - 3, 14, z + 1), (x - 5, 12, z + 4), .8, '3f6f9a'); s.cap((x - 5, 11, z + 4), (x - 14, 30, z + 8), .3, 'b98a56'); s.bosq([(-40, 4), (-38, -26), (6, -26), (30, -22)], 24)
def oki(s):
    """Falaises et arche des îles Oki, avec le lièvre qui veut traverser."""
    eau(s, 0, 4, 49, 40); s.roc(-14, -8, 24, 26, 18, col='8a6a5c'); s.roc(18, -10, 16, 20, 13, col='9a7262'); s.el(-14, 21, -8, 19, 5, 14, '5f8f50', n=2, mot=5, r2=2.5); s.el(18, 16, -10, 12, 4, 9, '5f8f50', n=2, mot=5, r2=2.5); s.roc(28, 18, 6, 15, 5, col='8a6a5c'); s.roc(41, 18, 5, 13, 5, col='8a6a5c'); s.cap((28, 14, 18), (41, 12, 18), 3.6, '8a6a5c', 3.2, n=2, mot=7, r2=3.)
    s.bosq([(-20, -12), (-8, -14), (18, -12)], 13, 'pin', y=22); s.roc(-20, 24, 13, 5, 8, col='8a6a5c'); s.bete(-20, 26, 1.7, y=4, oreilles=2, queue=0, ang=30)
def inaba(s):
    """Le lièvre blanc et la file de requins (wani), sur la plage de Hakuto."""
    eau(s, 0, -4, 49, 34); s.el(0, -1, 32, 46, 3, 14, 'e6d4a2', n=.4, r2=4.)
    for i in range(6): x, z = -34 + 12.5 * i, -20 + 7 * i + 4 * math.sin(i * 1.7); s.el(x, 1.2, z, 7.4, 2.6, 3.2, '4f6a80', bri=.5); s.el(x - .5, .9, z + 1., 6.8, 1.8, 2.8, 'cfdbe0'); s.cap((x - 1, 3, z), (x - 3, 7.4, z), 1.6, '46607a', .2); s.cap((x - 6.5, 1.4, z), (x - 10, 4.4, z), 1.1, '46607a', .2); s.el(x + 5, 2.4, z + 2, .5, .5, .5, '101018')
    s.bete(4, 2, 1.9, y=4.5, oreilles=2, queue=0, ang=20); s.salle(24, 34, 15, 6, 9, toit=CYP, mot=10, base=2); s.torii(2, 38, 12, c='a8a4ac', simple=True); s.pin(40, 28, 19); s.pin(-34, 34, 18); [s.cap((-24 + k * 2, 1, 36), (-24 + k * 2.6, 8, 36), .4, 'a87a4c') or s.cap((-24 + k * 2.6, 8, 36), (-24 + k * 2.6, 12, 36), 1.1, '7a4a30') for k in range(5)]
def daisen(s): s.mont(0, -4, 50, 52, 1.3, '62707e', 2.6, mot=7); s.mont(-22, 14, 24, 18, 1.1, '3f6f4a', 3, mot=5); s.mont(26, 12, 22, 16, 1.1, '3f6f4a', 3, mot=5); s.el(0, 46, -4, 5, 5, 5, 'f4f4fa', n=2, r2=2.); s.salle(-4, 26, 20, 7, 11, y=5, toit=CYP, mot=10); s.corde((-14, 16, 22), (24, 16, 20), 1.8, 4, 4); s.bosq([(-34, 26), (30, 28), (14, 34), (-20, 36)], 18, 'cedre')
def sanbe(s): [s.mont(x, z, r, h, 1.15, '5f8a56', 3, mot=5) for x, z, r, h in ((-14, -10, 34, 36), (18, -6, 30, 30), (4, 12, 24, 20))]; s.cy(-14, 33, -10, 3, 5, '7a5236'); s.corde((-14, 36, -8), (34, 6, 34), 2., 1, 5); s.bosq([(-38, 18), (36, 12), (-24, 28)], 16)
def miho_cape(s):
    """Ebisu (Kotoshironushi) pêche au cap Miho : sa barque, sa daurade, son sanctuaire à double toit."""
    eau(s, 0, 12, 49, 34); s.el(-6, -2, -20, 42, 9, 17, '5f8f50', n=2, mot=5, r2=4.); s.salle(-22, -14, 15, 7, 11, y=6, toit=CYP, mot=10, bois='9a6a48', corps='e4d4b0', marches=0); s.salle(0, -14, 15, 7, 11, y=6, toit=CYP, mot=10, bois='9a6a48', corps='e4d4b0', marches=0); s.pin(28, -18, 24, y=3); s.pin(-40, -16, 20, y=3); s.torii(-10, 2, 13, c='a8a4ac', simple=True)
    x, z = 12, 24; [s.cap((x - 14 + i * 4, 2.6 + abs(i - 3.5) * .5, z), (x - 10 + i * 4, 2.6 + abs(i - 2.5) * .5, z), 3.1 - abs(i - 3) * .45, 'a8744c') for i in range(7)]; s.cap((x, 4, z), (x, 11, z), 3.4, '3f7a5a', 2.4); s.el(x, 14.6, z, 2.6, 2.6, 2.4, 'f4d0a8'); s.cy(x, 16, z, 2.7, 5, '23202c', 1.4); s.cap((x + 2, 9, z + 2), (x + 19, 24, z + 2), .35, 'd8b070', .15); s.cap((x + 19, 24, z + 2), (x + 21, 9, z + 2), .12, 'ffffff'); s.el(x + 21, 7, z + 2, 2., 4., 1.3, 'e8584a', bri=.5); s.cap((x + 21, 3.4, z + 2), (x + 21, .8, z + 2), .5, 'e8584a', 1.7)
def yomi(s):
    """Yomotsu Hirasaka : deux pierres dressées, la corde, et le grand rocher qui ferme l'entrée du pays des morts."""
    sol(s, 46, 38, '5a7a50'); s.roc(4, -14, 34, 34, 20, col='6a6676'); s.el(4, 9, 3, 11, 14, 6, '0c0a14'); s.roc(8, 8, 11, 12, 7, col='a29eaa'); [(s.bo(x, 0, 24, 5, 21, 4.5, 'a8a4ac', a, fruit=1, mot=0, n=1.2, r2=3.)) for x, a in ((-15, 6), (15, -5))]; s.corde((-15, 19, 25), (15, 19, 25), 1.3, 2.5, 3)
    s.pin(-34, 8, 24); s.pin(36, 4, 22); s.cap((-28, 0, 24), (-28, 9, 24), .9, '6a4232'); [s.el(-28 + 5 * math.cos(a), 12 + 3 * math.sin(a * 2), 24 + 4 * math.sin(a), 3.6, 3, 3.6, '5a9a50', n=1.6, mot=5, r2=1.6) for a in range(6)]; [s.el(-28 + 6 * math.cos(a * 2.1), 10 + a % 3 * 2, 24 + 5 * math.sin(a * 2.1) + 1.5, 1.3, 1.3, 1.3, 'f7a07a') for a in range(8)]; [s.el(4 + dx, 2, 13, 5, 1.4, 3, '6a5a98', em=.35) for dx in (-8, 3, 12)]; s.lam.append((4, 5, 8, .5, .3, 1.1, 9))
def orochi(s):
    """Yamata no Orochi : huit têtes au-dessus de huit cuves de saké."""
    s.mont(0, -20, 40, 22, 1.0, '4f6f4a', 3, mot=5); s.el(0, 6, -10, 15, 10, 11, '3f7a4a', n=1, mot=9)
    for i in range(8):
        a = -1.35 + 2.7 * i / 7; x1, z1 = 42 * math.sin(a), 4 + 28 * math.cos(a); H = 30 - 7 * abs(math.sin(a)) + (i % 2) * 7; P = [(9 * math.sin(a), 8, -8), (18 * math.sin(a), H * .75, -5 + 7 * math.cos(a)), (30 * math.sin(a), H, 2 + 16 * math.cos(a)), (x1 * .94, H * .62, z1 - 3)]
        T = np.linspace(0, 1, 9); B = [tuple((1 - t) ** 3 * P[0][j] + 3 * t * (1 - t) ** 2 * P[1][j] + 3 * t * t * (1 - t) * P[2][j] + t ** 3 * P[3][j] for j in range(3)) for t in T]
        for k in range(8): s.cap(B[k], B[k + 1], 3.4 - k * .16, ('3f7f4c', '4c8f58')[k % 2], 3.2 - k * .16, mot=9); s.cap((B[k][0], B[k][1] + 2.6, B[k][2]), (B[k][0], B[k][1] + 5.2, B[k][2] - .6), .8, 'c03a20', .1)
        hx_, hy_, hz_ = B[-1]; d = np.array([x1 - hx_ * .8, -4, 5.]); d /= np.linalg.norm(d); q = tuple(np.array(B[-1]) + d * 6); s.el(hx_, hy_ + .6, hz_, 3.1, 2.9, 3.1, '4c8f58'); s.cap((hx_, hy_ + .4, hz_), q, 2.4, '4c8f58', 1.4); s.cap((hx_, hy_ - 2, hz_), (q[0], q[1] - 2.6, q[2]), 1.2, 'c84030', .7)
        for k in (-1, 1): s.el(hx_ + k * 1.7, hy_ + 2.1, hz_ + 1.9, .85, .85, .85, 'ff5030', em=1.4); s.cap((hx_ + k * 1.4, hy_ + 2.6, hz_ - .5), (hx_ + k * 3, hy_ + 7, hz_ - 3), .6, OS, .1)
        s.cy(x1, 0, z1 + 5, 3.2, 6.4, '9a6a44', 3.6, mot=8); s.cy(x1, 6.2, z1 + 5, 3., .5, 'e8dca8', bri=.8); s.add(5, x1, 3.2, z1 + 5, 3.4, .4, 0, 'd8b070')
    s.cap((6, 10, -18), (30, 6, -30), 6, '3f7a4a', 3, mot=9); s.cap((30, 6, -30), (42, 16, -28), 3, '3f7a4a', .8, mot=9)
def suga(s):
    """Suga : la première maison de Susanoo et Kushinada, sous les nuages en clôture multiple."""
    sol(s); s.shimmei(0, -6, 26, 8, 15)
    for r, z in ((32, 0), (38, 0)):
        for a in np.arange(.55, 2 * math.pi + 1.05 - .0, .16):
            if abs(((a - math.pi / 2 + math.pi) % (2 * math.pi)) - math.pi) > .28: s.bo(r * math.cos(a), 0, r * .84 * math.sin(a), 2.6, 7, .8, 'c09460', math.degrees(a) + 90)
    for x, y, z, r in ((-26, 36, -14, 11), (-12, 41, -16, 13), (4, 43, -16, 14), (20, 40, -15, 12), (32, 35, -13, 9)): s.el(x, y, z, r, r * .42, r * .6, 'f8f2f0', n=2, em=.15, r2=4.)
    s.torii(0, 40, 13, c='c49a68', simple=True); s.bosq([(-44, -8), (44, -10)], 22, 'cedre')
def suwa(s):
    """Suwa : les quatre troncs dressés (onbashira) aux coins du sanctuaire, au bord du lac."""
    sol(s); eau(s, 0, 36, 40, 12); s.salle(0, -6, 26, 9, 14, toit=CYP, mot=10, bois='8a5a3c', corps='d8c49c'); s.salle(0, 8, 13, 9, 9, ang=90, toit=CYP, mot=10, bois='8a5a3c', corps='d8c49c', croupe=0, pig=0, marches=0); s.corde((-8, 10, 17), (8, 10, 17), 1.5, 1.6, 3); [s.salle(k * 25, -2, 13, 6, 10, toit=CYP, mot=10, bois='8a5a3c', corps='d8c49c', marches=0) for k in (-1, 1)]
    for x, z, h in ((-36, 18, 44), (36, 18, 40), (-36, -24, 36), (36, -24, 32)): s.cy(x, 0, z, 2.1, h, 'c69a6a', 1.5); s.cy(x, h, z, 1.5, 2.5, 'e8c898', .3)
    s.bosq([(-24, -28), (0, -30), (24, -30), (-46, -4), (46, 0)], 32, 'cedre')
def fuji(s): s.mont(0, -8, 54, 58, 1.35, '4d5f86', 1., mot=6, cr=.93); s.bosq([(-44, 30), (-34, 37), (-22, 40), (36, 34), (45, 26)], 14, 'cerisier'); s.torii(4, 42, 15); s.bosq([(24, 40), (-10, 43)], 14, 'pin'); [s.el(x, y, z, r, r * .2, r * .4, 'fbe6d8', n=1.5, em=.2, r2=4.) for x, y, z, r in ((-34, 26, 14, 16), (32, 32, 6, 15), (-20, 21, 22, 10))]
def miho(s):
    """La plage de Miho : la robe de plumes accrochée au vieux pin, Fuji au loin."""
    eau(s, 10, -10, 48, 32); s.el(-6, -1, 24, 44, 3, 18, 'e2d2a4', n=.4, r2=4.); s.mont(24, -30, 20, 20, 1.3, '5a6f98', .8, mot=6, cr=.93); P = [(-16, 0, 20), (-10, 14, 20), (-18, 26, 19), (-4, 36, 18)]; [s.cap(P[i], P[i + 1], 3.4 - i * .8, '6a4232', 2.7 - i * .8, n=.8, mot=7, r2=2.5) for i in range(3)]; s.cap((-10, 15, 20), (14, 23, 22), 1.6, '6a4232', .7)
    for x, y, z, r in ((-20, 28, 18, 13), (-2, 38, 18, 12), (16, 26, 22, 8), (-30, 22, 20, 8)): s.el(x, y, z, r, r * .32, r * .8, PIN, n=3, mot=5, r2=2.4)
    for i in range(7): s.cap((2 + i * 1.5, 19.5, 23), (1 + i * 2.1, 6 + 2 * math.sin(i), 25 + math.sin(i * 2)), 1., ('f6b8d0', 'fbe6b0', 'a8dcf0', 'f6d8f0')[i % 4], .8, em=.25); s.cap((2, 14, 24), (-8, 9, 28), .5, 'f6d8f0', .3, em=.25)
    s.bosq([(-38, 24), (30, 28), (38, 20)], 18); s.bosq([(20, 36)], 13)
def kamakura(s):
    """Tsurugaoka Hachiman : grand escalier, sanctuaire rouge, scène de danse de Shizuka."""
    s.mont(0, -24, 48, 34, 1., '3f6f4a', 3, mot=5); s.bo(0, 0, -12, 60, 17, 30, PIER, fruit=2, mot=4); s.salle(0, -13, 40, 9, 17, y=17, base=2, marches=0, toit=CUIV); s.escalier(0, 3, 14, 17, 22, 14); s.salle(0, 34, 15, 6, 12, base=4, toit=CUIV, cm=0, corps='7a2a1c', gal=0, marches=0); s.cap((-16, 0, 12), (-16, 14, 12), 1.7, '7a5a48'); [s.el(-16 + a, 18 + b, 12, 6, 5, 6, 'f0b830', n=2, mot=5, r2=1.8) for a, b in ((0, 5), (-4, 0), (4, 0))]
    s.torii(28, 30, 19); s.bosq([(-30, 32), (-38, 22), (40, 22)], 16, 'cerisier'); s.bosq([(-40, -8), (42, -8)], 26, 'cedre')
def enoshima(s):
    """Enoshima : l'île, sa passerelle, Benten au luth et le dragon apaisé."""
    eau(s, 0, 6, 49, 40); s.roc(10, -10, 30, 13, 20, col='7a7068'); s.el(10, 11, -10, 26, 9, 17, '4f8248', n=3, mot=5, r2=3.5); s.pagode(24, -12, 9, 3, 5, y=17); s.salle(4, -8, 17, 6, 10, y=16, base=2, marches=0, toit=CUIV); s.torii(-8, 10, 11, y=5); s.pont(-28, 20, 38, 3, 6, ang=-28)
    t = np.linspace(0, 1, 34); X, Y, Z = -8 + 46 * t, 1 + 9 * np.abs(np.sin(t * 8.2)) * (1 - .1 * t) + 17 * np.clip(t - .8, 0, 1) ** 1. * 5 * .9, 34 - 8 * t; R = 1.2 + 2 * np.sin(np.pi * np.clip(t * .9 + .08, 0, 1))
    for i in range(33): a, b = (X[i], Y[i] - 2, Z[i]), (X[i + 1], Y[i + 1] - 2, Z[i + 1]); s.cap(a, b, R[i], ('3f8f8a', '4fa39a')[i % 2], R[i + 1], mot=9); s.cap((a[0], a[1] + R[i] * .7, a[2]), (a[0] - .8, a[1] + R[i] + 2.2, a[2]), .7, ORJ, .1)
    x, y, z = X[-1], Y[-1] - 1, Z[-1]; s.el(x, y + 1, z, 3.6, 3, 3, '3f8f8a'); s.cap((x - 1, y + .6, z + 1), (x - 7, y - 1, z + 3), 2.3, '4fa39a', 1.5); [s.cap((x + 1, y + 3, z + k * 1.4), (x + 6, y + 9, z + k * 3), .75, ORJ, .15) for k in (-1, 1)]; s.el(x - 2, y + 2.6, z + 2.8, .9, .9, .7, 'ffe070', em=1.); [s.cap((x - 6, y, z + 3 + k), (x - 11, y + 4, z + 4 + k * 3), .3, ORJ, .1) for k in (-1, 1)]
    s.bosq([(-10, -14), (34, -2)], 14, y=9)
def edo(s):
    """Edo : le grand donjon noir et doré, ses douves, Nihonbashi et les maisons basses."""
    sol(s, 49, 42, '8a9a62', n=.3); eau(s, 0, 20, 48, 8); s.bo(0, 0, -10, 74, 9, 36, PIER, fruit=4, mot=4); s.chateau(6, -12, 28, 5, y=8, toit='4a5262'); [s.chateau(x, 0, 9, 2, y=8, toit='4a5262') for x in (-28, 32)]; s.bo(-10, 9, 6, 50, 5, 2, 'f6f2ea'); s.toit(-10, 14, 6, 52, 2.4, 5.4, '4a5262', or_=False); s.pont(0, 21, 26, 4, 8, ang=90, c='8a4a30')
    for i, x in enumerate((-40, -29, -18, 16, 27, 38)): s.salle(x, 36, 8, 4.4, 7, base=.6, marches=0, gal=0, bois='4a342c', corps=('e8dcc4', 'd8c49c')[i % 2]); s.bo(x, 1, 40.6, 5, 2.6, .3, ('2f5a8a', 'a83a2c')[i % 2])
    s.bosq([(-20, -2), (22, 2), (-38, 10), (42, 8)], 14)
def ashigara(s):
    """Kintaro, sa hache et son ours au mont Ashigara."""
    s.mont(0, -20, 48, 40, 1.05, '4a7850', 2.6, mot=5); sol(s, 44, 26, HERBE, 20); x, z = 12, 20
    s.el(x, 9, z, 10, 8, 7.5, '5a3a2a', n=1.4, mot=5, r2=1.4); s.el(x - 11, 15, z + 2, 6, 5.4, 5.4, '5a3a2a', n=1., mot=5, r2=1.4); s.el(x - 16, 13.4, z + 3.4, 3, 2.3, 2.6, 'b08a62'); s.el(x - 18.6, 14.4, z + 4, 1., .8, 1., '14101a'); [s.el(x - 10, 20.4, z + 2 + k * 4, 1.8, 1.8, 1.4, '5a3a2a') for k in (-1, 1)]; s.el(x - 14, 17, z + 6.4, .6, .7, .5, '14101a'); [s.cap((x + a, 5, z + k * 4), (x + a, 0, z + k * 4.4), 2.6, '4a2e22', 2.4) for a in (-6, 7) for k in (-1, 1)]
    s.cap((x + 1, 16, z), (x + 1, 22, z), 3.4, 'c8301e', 2.8); s.bo(x + 1, 17, z + 3.2, 5, 5, .6, ORJ); s.el(x + 1, 26.6, z, 3.4, 3.4, 3.2, 'e8a07a'); s.el(x + 1, 28, z - .6, 3.7, 2.6, 3.3, '14101a'); s.cap((x + 3.6, 22, z + 1), (x + 9, 26, z + 2), 1.1, 'e8a07a'); s.cap((x + 8.4, 20, z + 2.4), (x + 11, 38, z + 2), .6, '8a5a3c'); s.bo(x + 7.6, 32, z + 2.2, 7, 6.4, 1., 'c8d0dc', bri=.9); [s.cap((x + 1, 16.4, z + k * 3), (x - 1, 11, z + k * 7.6), 1.3, 'e8a07a') for k in (-1, 1)]
    s.salle(-26, 6, 15, 6, 10, base=1, toit=CHAUME, mot=2, bois='6a4a38', corps='b89468', marches=0, gal=0); s.bosq([(-40, 18), (-34, 32), (36, 4), (40, 22), (30, -2), (-10, -2)], 24, 'cedre')
def nasu(s):
    """La pierre qui tue : le rocher fendu, la corde, les fumées, et l'ombre dorée du renard à neuf queues."""
    sol(s, 47, 40, 'a89c8c', n=1.); s.mont(0, -30, 40, 28, 1.1, '6a6a70', 2.6, mot=7); s.roc(-7, 10, 11, 15, 10, col='7a7480'); s.roc(12, 12, 8, 11, 8, col='7a7480'); s.corde((-19, 9, 19), (20, 8, 20), 1.6, 1.6, 4); [s.roc(s.r.uniform(-42, 42), s.r.uniform(-4, 36), s.r.uniform(2, 5), 3, 3, col='8f8a90') for _ in range(20)]; s.torii(28, 34, 13)
    for i in range(9):
        a = -1.25 + 2.5 * i / 8; t = np.linspace(0, 1, 9); r = 40 * t; b = a * (.55 + .75 * t) + .10 * np.sin(t * 5) * np.sign(a + .001); X, Y = r * np.sin(b), 13 + r * np.cos(b) * 1.0; R = .6 + 3.1 * np.sin(np.pi * t ** 1.25) ** .8
        for k in range(8): s.cap((X[k], Y[k], -8 - i % 2 * 2), (X[k + 1], Y[k + 1], -8 - i % 2 * 2), max(.3, R[k]), ('e8a83c', 'f0bc58', 'f8dca0', 'fffaf0')[min(3, k // 2)], max(.3, R[k + 1]), em=.22)
    for _ in range(16): x, z = s.r.uniform(-32, 32), s.r.uniform(0, 30); s.el(x, s.r.uniform(2, 9), z, 3.4, 2., 3., 'd8dcc0', n=1.6, em=.25, r2=2.)
def hiraizumi(s):
    """Hiraizumi : la salle d'or, et le dernier combat de Benkei debout sur le pont."""
    sol(s); s.bo(-10, 0, -10, 34, 4, 32, PIER, mot=4); s.salle(-10, -10, 21, 10, 19, y=4, base=1, corps='e9bd55', cm=0, bois='f0cc70', toit='6a6048', marches=0); [s.bo(-10 + u, 5.5, -.2, 5, 9, .4, '8a5a20') for u in (-6, 6)]; eau(s, 20, 26, 28, 10); s.pont(18, 28, 38, 7, 9, c='8a4a30'); x, y, z = 18, 8, 28
    s.cap((x, y, z), (x, y + 8, z), 3.4, '26242e', 2.6); s.el(x, y + 11.6, z, 2.4, 2.6, 2.3, 'e0b48c'); s.el(x, y + 12.8, z - .4, 2.9, 2.2, 2.7, 'f4f0ea'); s.cap((x + 5, y - 1, z + 2), (x + 5, y + 19, z + 2), .5, '6a4030'); s.cap((x + 5, y + 19, z + 2), (x + 8, y + 25, z + 2), .9, 'dfe6f0', .15, bri=.9); s.cap((x + 2.4, y + 7, z + 1), (x + 5, y + 8, z + 2), 1.2, '26242e')
    for a, b in ((-7, 14), (-5, 5), (6, 3), (8, 12)): s.cap((x, y + 5, z + 2), (x + a, y + b, z + 7), .22, 'e8dcc4')
    s.bosq([(-42, -4), (-38, 22), (24, -22), (42, -10)], 27, 'cedre'); s.bosq([(-26, 30)], 17, 'cerisier')
def ataka(s):
    """La barrière d'Ataka : palissade, tour de guet, lances, drapeaux et le rouleau vide de Benkei."""
    sol(s, 47, 40, 'cbb98a', n=.4); eau(s, -30, -28, 26, 14)
    for x in np.arange(-44, 45, 3.):
        if abs(x) > 8: s.cy(x, 0, 2, 1.3, 14, '9a7048', .5)
    [s.cap((k * 9, h, 3.4), (k * 44, h, 3.4), .7, '6a4630') for k in (-1, 1) for h in (4, 10)]; [s.cy(k * 8, 0, 2, 1.7, 17, '6a4630') for k in (-1, 1)]; s.toit(0, 17, 2, 25, 7, 13, CHAUME, 0, 0, .5, mot=2, or_=False); [s.cap((-34 + a, 0, -14 + b), (-34 + a * .7, 24, -14 + b * .7), .8, '6a4630') for a in (-6, 6) for b in (-6, 6)]; s.bo(-34, 24, -14, 14, 1, 14, 'a87a4c', mot=8); s.toit(-34, 32, -14, 19, 7, 19, CHAUME, 0, 1., 1, mot=2, or_=False); [s.cap((-34 + a * 5, 24, -14 + b * 5), (-34 + a * 5, 33, -14 + b * 5), .5, '6a4630') for a in (-1, 1) for b in (-1, 1)]
    s.salle(26, -18, 25, 7, 13, toit=CHAUME, mot=2, bois='6a4a38', corps='d8c49c'); [drapeau(s, x, 8, 21, c) for x, c in ((-20, 'f4f0ea'), (-14, 'f4f0ea'), (15, 'f4f0ea'), (21, 'f4f0ea'))]; [s.cap((x, 0, 14), (x + 1, 17, 12), .35, '6a4630') or s.cap((x + 1, 17, 12), (x + 1.3, 21, 11.6), .6, 'dfe6f0', .1, bri=.9) for x in (30, 34, 38)]
    for x, c, h in ((0, '26242e', 9), (-7, 'f0e8d8', 7), (7, '3f5a8a', 7)): s.cap((x, 1, 24), (x, h, 24), 2.4, c, 1.8); s.el(x, h + 3.2, 24, 1.8, 2, 1.8, 'e8c09a'); s.el(x, h + 4.4, 23.6, 1.9, 1.2, 1.8, '1c1a24')
    s.cap((-3, 8, 27), (3, 8, 27), .5, ORJ); s.bo(0, 3.6, 27.2, 5.4, 4.6, .3, 'f8f2e4', em=.2); s.pin(40, 20, 20); s.pin(-40, 24, 20)
def dojoji(s):
    """Dojoji : la pagode à trois étages et le serpent Kiyohime autour de la cloche en feu."""
    sol(s); s.pagode(-26, -14, 19, 3, 9); s.salle(14, -18, 32, 9, 16, toit=TUILE); x, z = 8, 22; s.cy(x, 0, z, 8.6, 15, '5f8f7a', 7.4, bri=.7); s.el(x, 15, z, 7.4, 4, 7.4, '5f8f7a', bri=.7); s.add(5, x, 1.5, z, 8.7, .8, 0, '8fb89a'); s.add(5, x, 11, z, 7.9, .5, 0, '8fb89a'); s.add(5, x, 20, z, 1.8, .7, 0, '8fb89a', ang=0); prev = None
    for t in np.linspace(0, 1, 40): a = t * 5 * math.pi + 1; r = 10.8 - 1.6 * t; q = (x + r * math.cos(a), 1.6 + 16 * t, z + r * math.sin(a)); prev and s.cap(prev, q, 1.8, ('e8f0e0', 'b8d0b0')[len(s.P) % 2], mot=9); prev = q
    q = (x + 2, 25, z + 8); s.cap(prev, (x + 7, 23, z + 4), 1.7, 'e8f0e0'); s.cap((x + 7, 23, z + 4), q, 1.7, 'e8f0e0', 1.9); s.el(*q, 2.6, 2.3, 3., 'e8f0e0'); [s.cap((q[0] + k, q[1] + 1.8, q[2] - 1), (q[0] + k * 2.6, q[1] + 6, q[2] - 2.4), .5, ORJ, .1) for k in (-1, 1)]; [s.el(q[0] + k * 1.2, q[1] + .9, q[2] + 2.4, .5, .5, .5, 'ff4020', em=1.5) for k in (-1, 1)]; [s.cap((q[0], q[1], q[2] - 1.4), (q[0] + k * 4, q[1] - 7, q[2] - 2), 1.1, '1c1a24', .3) for k in (-1, 0, 1)]
    for i in range(15): a = i * .42; r = 13 + (i % 3); s.cy(x + r * math.cos(a), 0, z + r * math.sin(a), 1.8, s.r.uniform(5, 10), ('ff8a30', 'ffc048')[i % 2], .1, em=1.1)
    s.lam.append((x, 6, z + 14, 1.1, .5, .15, 12)); s.lam.append((x - 12, 6, z + 4, 1.1, .5, .15, 12)); s.bosq([(-42, 14), (38, 4), (-30, 28)], 18, 'cerisier'); s.pin(42, 26, 20)
def nachi(s):
    """Nachi : la cascade sacrée de 133 mètres et la pagode rouge à trois étages."""
    s.roc(12, -18, 34, 50, 16, col='6f6a72'); s.el(12, 40, -20, 33, 9, 16, '3f7048', n=3, mot=5, r2=3.); s.el(-14, 6, -10, 24, 14, 14, '3f7048', n=4, mot=5, r2=3.5)
    for k in range(5): s.cap((18 + k * 1.5, 45, -4), (17 + k * 2., 3, 1), .9, 'eaf6fb', 1.6, em=.35, n=.8, r2=2.)
    eau(s, 22, 10, 17, 9); [s.el(21 + s.r.uniform(-8, 8), 3, 4 + s.r.uniform(-2, 3), 3.2, 2.4, 2.4, 'f4fbff', n=1.4, em=.3, r2=2.) for _ in range(8)]; s.pagode(-20, 14, 19, 3, 8, y=0); s.torii(24, 26, 13, c='a8a4ac', simple=True); s.corde((17, 40, -1), (28, 40, -1), 1., .8, 2); s.bosq([(-40, 4), (-38, 28), (42, 4), (40, 22), (4, 28)], 26, 'cedre')
def kumano(s): sol(s); s.mont(-10, -28, 44, 28, 1., '3f6f4a', 2.6, mot=5); [s.salle(x, -4, 16, 7, 12, toit=CYP, mot=10, bois='8a5a3c', corps='e4d4b0', ang=0) for x in (-28, 0, 28)]; s.bo(-36, 0, 14, 72, 0.1, .1, BOIS); [s.bo(x, 0, 13, 5, 5, .7, '8a5a3c') for x in range(-40, 41, 6) if abs(x) > 5]; s.torii(0, 34, 24, c='5a5662', simple=True); s.el(0, 27.4, 34, 4., 3, 1, ORJ, bri=.5); s.bosq([(-44, -14), (44, -14), (-34, 28), (34, 30), (-22, 32)], 30, 'cedre')
def kibitsu(s):
    """Kibitsu : le grand toit à deux pignons, le long corridor en pente, et la pêche de Momotaro sur la rivière."""
    sol(s); s.mont(-10, -28, 38, 24, 1., '3f6f4a', 3, mot=5); [s.toit(x, 14, -12, 24, 15, 30, CYP, 90, 0, 1, mot=10) for x in (-29, -10)]; s.bo(-19, 0, -12, 40, 3, 26, PIER, mot=4); s.bo(-19, 3, -12, 34, 12, 20, BLANC, mot=3); [s.cy(x, 3, 1, 1, 12, VERM) for x in (-36, -28, -20, -12, -3)]
    for i in range(9): x, z, y = 6 + i * 4, -4 + i * 3.6, 9 - i; s.bo(x, 0, z, 4.6, y + 6, .8, 'e4d4b0', 42); s.toit(x, y + 5.4, z, 6.4, 3.4, 9, TUILE, 42, 0, .2, or_=False)
    eau(s, -16, 28, 30, 9); x, z = -16, 30; s.el(x - 2.4, 6.4, z, 6.4, 6.8, 6, 'f9a48c', bri=.3); s.el(x + 2.4, 6.4, z, 6.4, 6.8, 6, 'fbb89c', bri=.3); s.cap((x, 12, z), (x, 14.6, z), 1.3, 'f9a48c', .4); [s.el(x + k * 6, 13, z, 5, .7, 2., '5fa84a') for k in (-1, 1)]; s.bosq([(38, -16), (42, 34)], 20)
def dannoura(s):
    """Dan-no-ura : la porte du sanctuaire d'Akama, les bateaux Heike (rouge) et Genji (blanc), un petit roi noyé."""
    eau(s, 0, 8, 49, 38); s.el(-14, -1, -18, 34, 6, 13, '6f8a5a', n=1.4, mot=5, r2=4.); s.bo(-14, 4, -18, 28, 11, 9, 'f6f2ea', fruit=0); s.el(-14, 6, -13.4, 4.6, 7, 1.2, '1c1422'); s.bo(-14, 15, -18, 29, 1.2, 10, VERM); s.salle(-14, -18, 18, 7, 8, y=16, base=0, marches=0, toit=TUILE)
    for x, z, c, f in ((-24, 20, 'c8301e', 1), (18, 6, 'c8301e', 1), (26, 28, 'f6f2ea', 1), (-2, 32, 'f6f2ea', 1)): bateau(s, x, z, c)
    for i in range(6): a = i * 1.05; s.cap((2 + 4 * math.cos(a), 2, 15 + 3 * math.sin(a)), (2 + 8 * math.cos(a), .6, 15 + 6 * math.sin(a)), .7, 'b0452e', .2)
    s.el(2, 2.4, 15, 5, 2.4, 4.2, 'b0452e'); [s.el(2 + k * 1.6, 4.2, 16.6, .8, .5, .5, '1c0c10') for k in (-1, 1)]; s.pin(12, -20, 20, y=3); s.pin(-42, -16, 18, y=2); [s.el(x, 6, z, 1.6, 2.6, 1.6, 'a8d0ff', em=1.1) for x, z in ((-36, 6), (36, 14), (8, -2))]
def bateau(s, x, z, c, f=1.):
    for i in range(8): s.cap((x + (i - 4) * 2.8, 2.2 + max(0, abs(i - 4) - 1) ** 2 * .22, z), (x + (i - 3) * 2.8, 2.2 + max(0, abs(i - 3) - 1) ** 2 * .22, z), 2.7 - abs(i - 3.5) * .32, '8a5a3c')
    s.cap((x, 3, z), (x, 21, z), .5, '6a4630'); s.bo(x - 1, 8, z + .6, 11, 11, .5, c); s.bo(x - 1, 12.4, z + 1, 11.2, 2, .3, ORJ if c != 'f6f2ea' else '3a3f58'); s.salle(x + 5.5, z, 5, 3, 3.4, y=3.4, base=0, marches=0, gal=0, bois='6a4630', corps='c79a68', toit=CYP, mot=10); drapeau(s, x - 8, z, 11, c, y=3); [s.el(x + k * 2.5 - 2, 6.4, z + 1.6, .9, 1.7, .9, ('3a3f58', '7a2a24')[k % 2]) for k in range(3)]
def yashima(s):
    """Yashima : l'éventail rouge au disque d'or, en haut de sa perche, et Nasu no Yoichi à cheval dans les vagues."""
    eau(s, 0, 6, 49, 40); s.el(6, -1, -26, 38, 15, 12, '5f8f50', n=2.5, mot=5, r2=4.); s.bo(6, 8, -26, 46, 7, 13, '6f9a58', fruit=5, mot=5); x, z = 24, 4; bateau(s, x, z, 'c8301e'); s.cap((x - 6, 3, z), (x - 6, 36, z), .45, 'd8c8a0')
    for i in range(11): a = -1.15 + 2.3 * i / 10; s.cap((x - 6, 35, z), (x - 6 + 12 * math.sin(a), 35 + 12 * math.cos(a), z), .5, 'd8301e', 1.35, em=.15)
    s.el(x - 6, 43, z + 1, 3.6, 3.6, .8, 'ffd860', em=.5); x, z = -22, 22; s.el(x, 7, z, 8, 4.6, 3.8, '3a2a26'); [s.cap((x + a, 5, z + k * 2), (x + a, -1, z + k * 2), 1.2, '3a2a26') for a in (-5, 5) for k in (-1, 1)]; s.cap((x + 6, 9, z), (x + 11, 16, z), 2.6, '3a2a26', 1.8); s.cap((x + 11, 16, z), (x + 15.5, 13.6, z), 1.9, '3a2a26', 1.2); s.cap((x + 5, 12, z), (x + 9.6, 18, z), 1.1, '14101a')
    s.cap((x, 11, z), (x + 1, 18, z), 2.6, 'a83a2c', 2.2, mot=9); s.el(x + 1.4, 21.4, z, 1.9, 2, 1.8, 'e8c09a'); s.el(x + 1.2, 22.8, z, 2.3, 1.5, 2.2, '23202c'); [s.cap((x + 1, 24, z + k * .4), (x + 2.4, 28, z + k * 3), .35, ORJ, .1) for k in (-1, 1)]; A = [(x + 4 + 4.4 * math.cos(a), 18 + 9.5 * math.sin(a), z + 1) for a in np.linspace(-1.35, 1.35, 9)]; [s.cap(A[i], A[i + 1], .35, '1c1a24') for i in range(8)]; s.cap((x + 1, 18, z + 1), (x + 13, 20, z + 1), .25, 'e8dcc4'); s.cap(A[0], (x + 1, 18, z + 1), .1, 'f8f2e4'); s.cap(A[-1], (x + 1, 18, z + 1), .1, 'f8f2e4')
def iyo(s):
    """Le cerisier du seizième jour, en fleur dans la neige."""
    s.el(0, -1, 4, 46, 4, 36, 'eef0f8', n=1., r2=6.); s.cap((0, 0, 4), (-2, 18, 4), 3.6, '4a3030', 2.4, n=.8, mot=7, r2=2.); [s.cap((-2, 16, 4), q, 1.5, '4a3030', .8) for q in ((-18, 28, 4), (14, 30, 6), (-4, 36, 0), (2, 27, 14))]
    for x, y, z, r in ((-18, 31, 4, 10), (14, 33, 6, 10), (-3, 40, 0, 11), (4, 30, 15, 8), (-10, 27, 14, 7), (22, 25, 8, 6), (-28, 25, 6, 6)): s.el(x, y, z, r, r * .75, r, SAK, n=3, mot=5, r2=1.8)
    [s.el(s.r.uniform(-26, 26), 2.8, s.r.uniform(8, 34), .9, .4, .9, 'fbc0d0') for _ in range(34)]; s.salle(-30, -16, 17, 6, 11, toit='f4f6fc', bois='6a4a38', corps='d8c49c', marches=0); s.lanterne(24, 28, 9); s.lanterne(-26, 26, 8); s.pin(34, -10, 22, c='8fb0a8'); s.pin(38, 16, 16, c='8fb0a8')
def dazaifu(s):
    """Dazaifu Tenmangu : le pont rouge, le bœuf couché, et le prunier volant à côté de la salle."""
    sol(s); s.salle(0, -14, 40, 9, 17, toit=CYP, mot=10); s.toit(0, 11, 1, 14, 5, 12, CYP, 90, 0, 1, mot=10); [s.cy(k * 5, 0, 6, .9, 12, VERM) for k in (-1, 1)]; eau(s, 0, 28, 30, 9); s.pont(0, 28, 34, 8, 9, ang=0); s.cap((26, 0, 6), (27, 11, 6), 1.7, '4a3030', 1.1); [s.el(27 + a, 14 + b, 6 + c, 5, 3.6, 5, 'fbe4ea', n=2, mot=5, r2=1.5) for a, b, c in ((0, 5, 0), (-5, 0, 2), (6, 1, 0), (1, 0, 6))]; s.bosq([(-28, 6)], 15, 'cerisier')
    x, z = 33, 26; s.bo(x, 0, z, 15, 2, 9, PIER, mot=4); s.el(x + 1, 5, z, 6.4, 3.4, 3.8, '7a4a34', bri=.6); s.el(x - 6, 6.6, z + 1, 2.6, 2.3, 2.2, '7a4a34', bri=.6); [s.cap((x - 6, 8.4, z + 1 + k * 1.4), (x - 7, 10.6, z + 1 + k * 3.4), .55, '7a4a34', .15) for k in (-1, 1)]; s.pin(-42, -8, 26); s.pin(42, -12, 26); s.torii(-34, 30, 15, c='a8a4ac', simple=True)
def takachiho(s):
    """Takachiho : les gorges aux colonnes de basalte, la cascade, et la descente du ciel sur les nuages."""
    eau(s, 4, 22, 14, 22, '2f9a8a')
    for q in (-1, 1):
        for i in range(34): x, z = q * s.r.uniform(17, 44), s.r.uniform(-34, 34); h = 24 + 10 * (1 - z / 34) + s.r.uniform(-5, 5); s.cy(x, 0, z, 5.2, h, ('6a6470', '7a727a', '5a5662')[i % 3], 4.4, n=.8, mot=7, r2=2.5); s.el(x, h + .6, z, 5.8, 2.6, 5.8, '4f8248', n=1.8, mot=5, r2=2.)
    s.roc(0, -28, 22, 32, 10, col='6a6470'); s.el(0, 30, -28, 20, 5, 9, '4f8248', n=2, mot=5, r2=2.); [s.cap((8 + k * 1.3, 29, -16), (7 + k * 1.8, 1, -8), .8, 'eaf6fb', 1.4, em=.4, n=.6, r2=2.) for k in range(4)]
    for x, y, z, r in ((-30, 46, -10, 12), (-12, 50, -14, 14), (8, 49, -14, 13), (27, 45, -10, 11)): s.el(x, y, z, r, r * .4, r * .6, 'fbeccc', n=2, em=.3, r2=4.)
    s.el(-2, 56, -12, 5, 4, 4, 'ffe9a0', em=1.); s.bosq([(-34, 14), (34, 10)], 14, 'cedre', y=28)
def kasasa(s):
    """Le cap Kasasa : la salle d'accouchement en feu de Konohanasakuya et l'arbre en fleur."""
    eau(s, 0, 14, 49, 34); s.el(-4, -1, -8, 42, 9, 24, '6f9a50', n=2, mot=5, r2=4.); s.salle(-16, -6, 20, 8, 12, y=7, base=1, toit=CHAUME, mot=2, bois='6a4a38', corps='b89468', marches=0); [s.cy(-16 + 14 * math.cos(a), 7, -6 + 10 * math.sin(a), 2.2, s.r.uniform(8, 15), ('ff8a30', 'ffc048', 'ff5a28')[i % 3], .1, em=1.1) for i, a in enumerate(np.linspace(.2, 5.9, 11))]; s.lam.append((-16, 14, 8, 1.2, .55, .15, 14)); s.cerisier(16, -6, 28, y=7); s.torii(4, 14, 12, y=3, c='c49a68', simple=True); s.pin(-42, -8, 18, y=3); s.roc(32, 20, 6, 6, 5); s.roc(-34, 24, 5, 5, 4)
def udo(s):
    """Udo : le sanctuaire rouge dans la grotte face à la mer, où Toyotama accoucha."""
    eau(s, 0, 28, 48, 18); s.roc(0, -10, 44, 40, 22, col='7a7068'); s.el(0, 32, -14, 36, 9, 17, '4f8248', n=3, mot=5, r2=3.); s.el(0, 10, 9, 23, 17, 8, '1a1420'); s.salle(0, 12, 25, 8, 9, base=5, toit=CYP, mot=10, marches=0); s.escalier(0, 20, 7, 5, 9, 5); [s.roc(x, z, 4, r, 4, col='6a6068') for x, z, r in ((-32, 24, 6), (34, 26, 8), (22, 36, 4), (-20, 38, 5))]; s.torii(-24, 28, 12, y=0); s.bosq([(-20, -8), (18, -10)], 13, 'pin', y=37)
def silla(s):
    """Silla : tertres royaux couverts d'herbe, tour Cheomseongdae, palais coréen aux couleurs vives."""
    sol(s); [s.el(x, 0, z, a, h, a * .9, '7fae58', n=.6, mot=5, r2=2.) for x, z, a, h in ((-28, -14, 17, 15), (-6, -24, 14, 12), (-34, 14, 12, 10))]; s.salle(18, -14, 34, 9, 17, toit='4a5a5c', bois='b03a2c', corps='3f8a72', cm=3); s.salle(22, 28, 15, 6, 10, toit='4a5a5c', bois='b03a2c', corps='3f8a72'); x, z = -8, 22; [s.cy(x, i * 2., z, 6 - i * .28 + max(0, i - 7) * .1, 1.8, ('c2b8a4', 'aea48f')[i % 2], 5.8 - i * .28 + max(0, i - 7) * .1) for i in range(11)]; s.bo(x, 22, z, 10, 1.6, 10, 'c2b8a4'); s.bo(x, 9, z + 4.6, 3, 3, 2, '1a1420'); s.pin(42, 10, 20); s.pin(-44, -4, 18)
def saga(s): sol(s); s.bo(0, 0, -4, 66, 6, 46, PIER, fruit=3, mot=4); s.chateau(-6, -10, 25, 4, y=5, toit='56607a'); s.salle(24, 0, 17, 7, 12, y=5, base=1, marches=0); s.bo(-20, 6, 16, 36, 4, 1.6, 'f6f2ea'); s.bosq([(-38, 26), (40, 24)], 16, 'cerisier'); x, z = 12, 32; s.el(x, 5, z, 8, 5.6, 5, '1c1a26', n=.8, mot=5, r2=1.5); s.el(x - 8, 10, z + 1.5, 4.2, 3.8, 3.8, '1c1a26'); [s.cap((x - 8 + k * 2, 12.6, z + 1.5), (x - 8 + k * 2.8, 16.6, z + 1.5), 1.3, '1c1a26', .2) or s.el(x - 8.6 + k * 1.5, 10.8, z + 5, .8, 1., .5, 'ffe040', em=1.4) for k in (-1, 1)]; [s.cap((x + 7, 6, z), q, 1.1, '1c1a26', .8) for q in ((x + 14, 14, z), (x + 16, 9, z + 3))]; [s.cap((x + a, 3, z + k * 2.6), (x + a - 1, 0, z + k * 3), 1.3, '1c1a26') for a in (-4, 4) for k in (-1, 1)]
def morinji(s):
    """Le temple Morinji : le tanuki-bouilloire sur sa corde raide, éventail et ombrelle."""
    sol(s); s.salle(0, -18, 42, 9, 17, toit=CHAUME, mot=2, bois='6a4a38', corps='e8dcc4'); [s.cy(x, 0, 18, 1., 20, '8a5a3c') for x in (-30, 30)]; s.cap((-30, 20, 18), (30, 20, 18), .4, 'e8dcc4'); x, y, z = 2, 20, 18; [s.cap((x + k * 3, y + 5, z), (x + k * 2.4, y + .6, z), 1.4, '7a5236') for k in (-1, 1)]; s.el(x, y + 10, z, 7.6, 6.6, 6.6, '3a3844', bri=.6); s.add(5, x, y + 10, z, 7.6, .6, 0, '55525f'); s.cap((x + 6, y + 12, z), (x + 11, y + 16, z), 1.3, '3a3844', .9); s.el(x - 1, y + 18.6, z + 1, 4, 3.6, 3.6, '8a6040'); s.el(x - 1, y + 17.6, z + 4, 1.8, 1.4, 1.5, 'e8d4b4'); s.el(x - 1, y + 18.2, z + 5.4, .6, .5, .5, '14101a'); [s.el(x - 1 + k * 1.8, y + 19.4, z + 3.8, 1.1, 1.1, .6, '2a1c18') or s.el(x - 1 + k * 2.8, y + 22, z, 1.3, 1.5, .8, '6a4630') for k in (-1, 1)]
    s.cap((x - 6, y + 11, z), (x - 13, y + 15, z), 1.1, '7a5236'); [s.cap((x - 13, y + 15, z), (x - 13 + 7 * math.sin(a), y + 15 + 7 * math.cos(a), z), .3, 'c8301e', .9) for a in np.linspace(-1.2, 1.2, 8)]; s.cap((x - 5, y + 8, z - 5), (x - 12, y + 4, z - 9), 2, '8a6040', 2.6); [s.toit(x_, 9, 34, 9, 4, 9, 'c8301e' if x_ < 0 else '3f6f9a', 0, 1, .4, 0, 0, or_=False) or s.cy(x_, 0, 34, .4, 10, '8a5a3c') for x_ in (-36, 36)]; s.bosq([(-42, -8), (42, -10)], 20)
def ikaho(s):
    """Ikaho : la rue en escalier des bains, vapeur et lanternes."""
    s.mont(0, -26, 48, 40, 1.05, '4a7850', 2.6, mot=5); s.escalier(0, -10, 12, 28, 48, 20); [s.salle(q * 17, z, 13, 8, 10, y=26 - (z + 10) * .56 - 4, base=5, marches=0, gal=0, bois='6a4a38', corps='e0c898', toit=TUILE) for q in (-1, 1) for z in (-6, 9, 24)]; [s.el(s.r.uniform(-30, 30), s.r.uniform(18, 46), s.r.uniform(-12, 10), 6, 3, 4, 'f4f0ee', n=2.4, em=.2, r2=3.) for _ in range(9)]; [s.bo(q * 8, 28 - k * 6, -4 + k * 10, 1.8, 2.6, 1.8, 'ffb050', em=1.) for q in (-1, 1) for k in range(5)]; s.bosq([(-38, 24), (38, 26), (-38, 4), (38, 2)], 18, 'cerisier')
def koshi(s):
    """Koshi : la princesse Nunakawa et les jades de la rivière, à Itoigawa."""
    s.mont(-6, -24, 46, 40, 1.1, '66727c', 2.6, mot=7); [s.el(8 + 4 * math.sin(i * .5), .3, 2 + i * 4, 6 + i * .5, 1.3, 5, '3fa0a8', bri=.9, n=.3, r2=3.) for i in range(11)]; s.salle(-24, 10, 22, 7, 12, toit=CHAUME, mot=2, bois='8a5a3c', corps='c9a878'); [s.roc(s.r.uniform(-4, 24), s.r.uniform(8, 38), 3.6, 3, 3, col=('5fc08a', '8fdcae', 'e8f4ec')[i % 3]) for i in range(15)]; s.add(5, 30, 7, 20, 6, 2, 0, '4fc08a', bri=.9); s.roc(30, 20, 7, 5, 6); s.bosq([(-42, 20), (40, 0), (38, 34), (-8, -4)], 20, 'cedre')
def munakata(s):
    """Munakata et l'île interdite d'Okinoshima, aux trois déesses."""
    eau(s, 0, 4, 49, 40); s.roc(8, -14, 27, 34, 16, col='6f7068'); s.el(8, 25, -14, 20, 10, 13, '3f7048', n=4, mot=5, r2=3.); s.el(-24, -1, 22, 24, 5, 13, '6f9a50', n=1, mot=5, r2=4.); s.salle(-26, 20, 21, 7, 11, y=3, base=2, toit=CYP, mot=10, marches=0); s.torii(16, 14, 15, c='a8a4ac', simple=True); bateau(s, 28, 30, 'f6f2ea'); [s.el(x, 36 + k * 5, 2, 1.9, 1.9, 1.9, 'fff2c0', em=1.2) for k, x in enumerate((-6, 8, 22))]; s.pin(-42, 22, 16, y=2)
def navire(s):
    """Takarabune : le bateau au trésor des sept dieux du bonheur, qui arrive au Nouvel An."""
    eau(s, 0, 10, 49, 24); t = np.linspace(-1, 1, 23); X = 38 * t; Y = 4.5 + 11 * np.abs(t) ** 2.6 + 6 * np.clip(t, 0, 1) ** 4
    for i in range(22):
        for z, y, r, c in ((14, -1.5, 3., '7a2a1e'), (6, -1.5, 3., '7a2a1e'), (17, 1.8, 1.5, 'c8402c'), (3, 1.8, 1.5, 'c8402c'), (17.4, 3.8, .7, ORJ), (2.6, 3.8, .7, ORJ), (10, -2, 5, '5a2018')): f = 1 - .75 * abs(t[i]) ** 3; g = 1 - .75 * abs(t[i + 1]) ** 3; s.cap((X[i], Y[i] + y, 10 + (z - 10) * f), (X[i + 1], Y[i + 1] + y, 10 + (z - 10) * g), r, c)
    x, y = 39, 21; s.cap((36, 17, 10), (41, 25, 10), 2.8, '3f8f8a', 2.2, mot=9); s.el(41.5, 27, 10, 3.2, 2.6, 2.6, '3f8f8a'); s.cap((42, 27, 10), (47, 25.6, 10), 2., '4fa39a', 1.3); [s.cap((40.6, 29, 10 + k), (36, 34, 10 + k * 2.6), .7, ORJ, .12) for k in (-1, 1)]; s.el(43.4, 28.6, 12.2, .8, .8, .6, 'ffe070', em=1.); [s.cap((46, 26, 10 + k), (49, 31, 10 + k * 4), .3, ORJ, .1) for k in (-1, 1)]
    s.cy(-2, 4, 8, 1.1, 56, '7a4a30', .8); s.cap((-20, 53, 9), (16, 53, 9), .8, '7a4a30'); s.cap((-19, 17, 11), (15, 17, 11), .7, '7a4a30')
    for i in range(12): x = -18.5 + i * 3.02; s.cap((x, 52, 10.4), (x + .4, 35, 14.5), 1.75, ('f4ead2', 'ece0c4')[i % 2]); s.cap((x + .4, 35, 14.5), (x + .3, 18, 11.6), 1.75, ('f4ead2', 'ece0c4')[i % 2])
    for a in range(5): s.el(-1.6 + 4.6 * math.sin(a * 1.2566), 36 + 4.6 * math.cos(a * 1.2566), 16.4, 2.9, 2.9, .7, 'd8412c')
    s.el(-1.6, 36, 16.9, 2., 2., .8, ORJ, bri=.6); s.el(-2, 61, 8, 1.5, 1.5, 1.5, ORJ, bri=.8)
    G = [(-27, 'c8402c', 'f0c8a0', 'dos'), (-19, '3f7a5a', 'f4d0a8', 'ebisu'), (-11, '4a4a6a', 'e0b08c', 'bis'), (13, 'f0a0b8', 'fbe6d8', 'ben'), (20, 'e8dcc4', 'f4d0a8', 'hot'), (26, 'c9a24a', 'f0d0b0', 'fuk'), (31.5, '7a5a8a', 'f0d0b0', 'jur')]
    for x, c, p, q in G:
        y = 8 + 11 * (abs(x) / 38) ** 2.6; z = 14; s.cap((x, y, z), (x, y + 6, z), 3. if q != 'hot' else 3.8, c, 2.); s.el(x, y + 9.6, z, 2.1, 2.2, 2., p); s.cap((x - 2.4, y + 5, z + 1), (x - .5, y + 3, z + 3), .9, c)
        if q == 'ebisu': s.cy(x, y + 10.6, z, 2.2, 3.6, '23202c', 1.1); s.cap((x + 2, y + 5, z + 2), (x + 6, y + 15, z + 3), .25, 'd8b070'); s.el(x - 2.6, y + 3.6, z + 3, 1.2, 2., .9, 'e8584a')
        elif q == 'dos': s.el(x, y + 11.4, z, 2.6, 1.2, 2.4, '23202c'); s.el(x - 4, y + 6, z - 1, 3.2, 3.6, 3, 'e8dcc4'); s.cap((x + 2, y + 5, z + 2), (x + 4, y + 9, z + 2), .4, '8a5a3c'); s.cap((x + 3, y + 9, z + 2), (x + 5.4, y + 9, z + 2), 1.1, ORJ)
        elif q == 'bis': s.cy(x, y + 11, z, 2.1, 2.6, ORJ, 1.); s.cap((x + 3, y, z + 2), (x + 3, y + 16, z + 2), .35, 'dfe6f0'); s.bo(x - 3, y + 5, z + 2.4, 1.8, 3.6, 1.8, ORJ)
        elif q == 'ben': s.el(x, y + 11, z - .6, 2.4, 1.8, 2.2, '1c1a24'); s.cap((x - 2.4, y + 3.6, z + 3), (x + 3, y + 8, z + 3), 1.4, 'a8643c', .4)
        elif q == 'hot': s.el(x, y + 4, z + 2.4, 3, 2.8, 2.2, p)
        elif q == 'fuk': s.el(x, y + 12, z, 1.9, 3.6, 1.8, p); s.cap((x, y + 8.4, z + 1.6), (x, y + 5, z + 2.6), .9, 'f8f4ee', .2)
        else: s.cap((x, y + 8.4, z + 1.6), (x, y + 5, z + 2.6), .9, 'f8f4ee', .2); s.cap((x + 2.6, y, z + 2), (x + 3, y + 13, z + 2), .35, '8a5a3c')
    for x, z, c in ((-4, 15, ORJ), (3, 16, 'd8412c'), (7, 14, ORJ)): s.el(x, 8.6, z, 2.8, 2.2, 2.2, c, bri=.6)
    [s.cap((-40 + k * 13, .6, 24 + 2 * math.sin(k)), (-32 + k * 13, .6, 25), .7, 'eaf6fb', .1) for k in range(7)]
LISTE = dict(navire=navire, izumo=izumo, ise=ise, fushimi=fushimi, kyoto=kyoto, kurama=kurama, hiei=hiei, kashihara=yamato, miwa=miwa, sakai=kofun, sumiyoshi=sumiyoshi, awaji=awaji, takasago=takasago, himeji=himeji, mikami=mikami, ibuki=ibuki, nobono=nobono, shinoda=shinoda, yoshino=yoshino, katsuragi=katsuragi, oe=oe, tango=tango, oki=oki, inaba=inaba, daisen=daisen, sanbe=sanbe, mihocape=miho_cape, yomi=yomi, orochi=orochi, suga=suga, suwa=suwa, fuji=fuji, miho=miho, kamakura=kamakura, enoshima=enoshima, edo=edo, ashigara=ashigara, nasu=nasu, hiraizumi=hiraizumi, ataka=ataka, dojoji=dojoji, nachi=nachi, kumano=kumano, kibitsu=kibitsu, dannoura=dannoura, yashima=yashima, iyo=iyo, dazaifu=dazaifu, takachiho=takachiho, kasasa=kasasa, udo=udo, silla=silla, saga=saga, morinji=morinji, ikaho=ikaho, koshi=koshi, munakata=munakata)
def scene(n): s = Sc(sum(map(ord, n))); LISTE[n](s); return s
