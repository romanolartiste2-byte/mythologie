"""Fusionne les fichiers de contenu partiels et vérifie toutes les références croisées.
Usage : python3 outils/fusion.py [nordique|grecque]"""
import json, os, sys
os.chdir(os.path.join(os.path.dirname(__file__), '..'))
MY = sys.argv[1] if len(sys.argv) > 1 else 'nordique'
B = 'data/' + MY + '/'
RB = 'data/' if MY == 'nordique' else B
def lire(f, d=None):
    try: return json.load(open(f, encoding='utf-8'))
    except FileNotFoundError: return d
def ecrire(f, x): json.dump(x, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
for nom in ('lecons', 'histoires'):
    parts = [p for p in (lire(B + nom + '-a.json'), lire(B + nom + '-b.json')) if p]
    if parts: ecrire(B + nom + '.json', [x for p in parts for x in p])
L, H, P, M = (lire(B + f + '.json', []) for f in ('lecons', 'histoires', 'personnages', 'mondes'))
F, R = lire(B + 'frise.json', []), lire(B + 'runes.json', [])
med, vid = lire(RB + 'medias.json', {'images': {}, 'liens': {}}), lire(RB + 'videos.json', {}) or {}
ids = lambda xs: {x['id'] for x in xs}
lid, hid, pid, mid = ids(L), ids(H), ids(P), ids(M)
err = []
def chk(ref, ens, ou):
    if ref and ref not in ens: err.append(f'{ou} -> {ref} inconnu')
for l in L:
    for x in l.get('personnages', []): chk(x, pid, 'lecon ' + l['id'])
    for x in l.get('histoires', []): chk(x, hid, 'lecon ' + l['id'])
    for q in l.get('quiz', []):
        if not 0 <= q['bonne'] < len(q['choix']): err.append('quiz ' + l['id'])
for h in H:
    chk(h.get('lecon'), lid, 'histoire ' + h['id'])
    for x in h.get('personnages', []): chk(x, pid, 'histoire ' + h['id'])
for p in P:
    for k in ('pere', 'mere'): chk(p.get(k), pid, 'perso ' + p['id'])
    for k in ('conjoints', 'enfants'):
        for x in p.get(k) or []: chk(x, pid, 'perso ' + p['id'])
    chk(p.get('lecon'), lid, 'perso ' + p['id']); chk(p.get('monde'), mid, 'perso ' + p['id'])
GR = set((lire(B + 'jeu.json', {}) or {}).get('groupes', []))
for p in P:
    if p.get('groupe') not in GR: err.append(f"perso {p['id']} groupe {p.get('groupe')}")
for x in L + H + P + M:
    for f in x.get('fiction') or []:
        if f.get('type') not in ('game', 'film', 'series', 'book', 'comic', 'music') or not f.get('work') or not f.get('note'): err.append(f"fiction {x['id']}")
for m in M:
    for x in m.get('personnages', []): chk(x, pid, 'monde ' + m['id'])
for f in F: chk(f.get('lecon'), lid, 'frise ' + f['id'])
for b in (lire(B + 'jeu.json', {}) or {}).get('boss', []): chk(b.get('perso'), pid, 'boss ' + b['id'])
for k, v in med.get('liens', {}).items():
    if v not in med['images']: err.append(f'lien image {k} -> {v}')
for k, m in med.get('images', {}).items():
    if not os.path.exists(m['fichier']): err.append('fichier manquant ' + m['fichier'])
cles = {'lecon': lid, 'histoire': hid, 'perso': pid, 'monde': mid}
for k in list(med.get('liens', {})) + list(vid):
    t, _, i = k.partition(':')
    if t in cles and i not in cles[t]: err.append('clé inconnue ' + k)
print(f'{len(L)} leçons, {len(H)} histoires, {len(P)} personnages, {len(M)} mondes, {len(F)} frise, {len(R)} runes, '
      f'{len(med.get("images", {}))} images, {sum(len(v) for v in vid.values())} vidéos')
manq = [f'lecon:{i}' for i in lid if f'lecon:{i}' not in med.get('liens', {})] + [f'histoire:{i}' for i in hid if f'histoire:{i}' not in med.get('liens', {})]
if manq: print('Sans image :', ', '.join(sorted(manq)))
print('\n'.join(err) if err else 'Références : OK')
sys.exit(1 if err else 0)
