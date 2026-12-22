// Équilibre du duel : node outils/simule.js  (les deux camps jouent avec la même stratégie, puis selon le niveau)
const DM = require('../js/duel.js');
const caps = ['dmg', 'temps', 'crit', 'coeur', 'astuce', 'monnaie', 'xp'], V = { debutant: 'c6u3r1', moyen: 'c3u2r2e2l1', riche: 'c2u2r2e2l1m1', lourd: 'e3l4m3', novice: 'c7u2r1', veteran: 'c3u2r2e2l1', champion: 'c1u2r2e3l1m1' }, R = { c: 'common', u: 'uncommon', r: 'rare', e: 'epic', l: 'legendary', m: 'mythic' };
let id = 0; const deck = (v, star = 1, cap) => [...v.matchAll(/([curelm])(\d)/g)].flatMap(([, r, n]) => Array.from({ length: +n }, () => DM.carte({ id: ++id, rarete: R[r], bonus: cap || caps[Math.floor(Math.random() * 7)] }, star)));
function partie(d0, d1, n0, n1, p0, p1) { const e = DM.creer(d0, d1), n = [n0, n1], p = [p0, p1]; for (let k = 0; ; k = 1 - k) { DM.debut(e, k, Math.random() < p[k] ? true : false); while (DM.gagnant(e) === null && DM.ia(e, k, n[k])); DM.fin(e, k); const g = DM.gagnant(e); if (g !== null) return [g === 0, e.tour / 2]; } }
const N = 3000, serie = f => { let v = 0, t = 0; for (let i = 0; i < N; i++) { const [g, x] = f(); v += g; t += x; } return `${(v / N * 100).toFixed(0)} %  ${(t / N).toFixed(1)} tours`; };
console.log('premier joueur, decks égaux :', serie(() => partie(deck(V.moyen), deck(V.moyen), 1, 1, .5, .5)));
for (const j of ['debutant', 'moyen', 'riche', 'lourd']) for (const [n, a] of ['novice', 'veteran', 'champion'].entries()) console.log(j.padEnd(9), 'contre', a.padEnd(9), [.5, .75, .95].map(q => serie(() => partie(deck(V[j], j === 'riche' ? 3 : 1), deck(V[a], 1 + n), 1, n, q, [.1, .4, .7][n]))).join(' | '));
for (const c of caps) console.log('talent', c.padEnd(8), serie(() => partie(deck(V.moyen, 1, c), deck(V.moyen), 1, 1, .5, .5)));
