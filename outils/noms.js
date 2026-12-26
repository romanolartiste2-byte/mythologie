// Contrôle : aucun nom ne doit rester sans explication dans les leçons et les histoires.
// Usage : servir le dossier (python3 -m http.server 8790), puis `node outils/noms.js`.
// Affiche les noms propres sans fiche ni entrée de glossaire qui n'ont pas encore été relus.
// Une fois chaque nom vérifié (expliqué dans la phrase, ou ajouté au glossaire) : `node outils/noms.js --relu`.
const fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const LISTE = path.join(__dirname, 'noms-relus.json'), relu = fs.existsSync(LISTE) ? JSON.parse(fs.readFileSync(LISTE)) : {};
(async () => {
  const b = await chromium.launch(); let total = 0;
  for (const m of ['nordique', 'grecque', 'egyptienne', 'japonaise']) {
    const c = await b.newContext({ serviceWorkers: 'block' }), p = await c.newPage();
    await p.addInitScript(x => localStorage.setItem('mytho-choix', x), m); await p.goto('http://localhost:8790/');
    await p.waitForFunction("typeof D!='undefined' && (D.histoires?.length || D.lecons?.length > 1) && NOMS.size > 90 && D.glossaire?.length"); await p.waitForTimeout(800);
    const r = await p.evaluate(async m => {
      const lg = await (await fetch('data/' + m + '/longs.json')).json(), long = v => typeof v === 'string' ? v : (v.s || []).map(x => typeof x === 'string' ? x : Array.isArray(x) ? x.slice(1).join('\n') : x.texte || '').join('\n'), O = {};
      const src = [...D.lecons.map(l => ['lecon-' + l.id, [l.avant, ...l.sections.map(s => s.texte)].join('\n')]), ...D.personnages.map(q => ['perso-' + q.id, q.resume]), ...(D.mondes || []).map(w => ['monde-' + w.id, w.description]), ...(D.frise || []).map(f => ['frise-' + f.id, f.texte]), ...(D.cartes.planches || []).flatMap(p => p.lieux.map(l => ['lieu-' + l.id, l.t])), ...D.histoires.map(h => ['histoire-' + h.id, h.texte + '\n' + long(lg[h.id] || '')])];
      const bas = new Set(src.flatMap(x => x[1].match(/\b\p{Ll}{3,}\b/gu) || [])), re = /\p{Lu}[\p{L}'’-]*(?: (?:of |the |and )?(?:el-)?\p{Lu}[\p{L}'’-]*)*/gu;
      for (const [id, t0] of src) for (const x of t0.replace(/\*/g, '').matchAll(re)) {
        const w = x[0].split(' '), reste = [...w];
        for (let i = 0; i < w.length; i++) for (let j = w.length; j > i; j--) if (NOMS.get(cleNom(w.slice(i, j).join(' ')))) for (let k = i; k < j; k++) reste[k] = null;
        reste.forEach(s => { const n = s?.replace(/['’]s?$/, ''); if (n && n.length > 2 && /^\p{Lu}/u.test(n) && !bas.has(n.toLowerCase())) O[n] ??= id; });
      }
      return O;
    }, m);
    if (process.argv.includes('--relu')) relu[m] = Object.keys(r).sort();
    else { const n = Object.entries(r).filter(([k]) => !relu[m]?.includes(k)); total += n.length; console.log(`${m} : ${n.length} nom(s) à expliquer`); n.forEach(([k, id]) => console.log(`  ${k} (${id})`)); }
    await c.close();
  }
  await b.close(); if (process.argv.includes('--relu')) fs.writeFileSync(LISTE, JSON.stringify(relu) + '\n'); process.exit(total ? 1 : 0);
})();
