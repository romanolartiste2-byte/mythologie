// Dessine l'icône : node outils/icone.js (demande Playwright). La rune Mannaz (M) entre entrelacs nordique et clé grecque.
const { chromium } = require('playwright'), path = require('path');
const svg = (plein) => {
  const R = 222, k = plein ? .8 : 1; let nord = '', grec = '';
  const P = (r, a) => [256 + r * Math.cos(a), 256 + r * Math.sin(a)].map(v => v.toFixed(1)).join(' ');
  for (const s of [0, 1]) { let d = ''; for (let i = 0; i <= 160; i++) { const a = Math.PI * (.5 + i / 160); d += (i ? 'L' : 'M') + P(R + 12 * Math.sin(i / 160 * Math.PI * 9 + s * Math.PI), a); } nord += `<path d="${d}" stroke="#0a0f1a" stroke-width="13"/><path d="${d}" stroke="url(#or)" stroke-width="7"/>`; }
  const n = 9; for (let i = 0; i < n; i++) { const a0 = -Math.PI / 2 + Math.PI * i / n, w = Math.PI / n, q = (u, v) => P(R - 13 + 26 * v, a0 + w * u); grec += `M${q(0, 0)}L${q(0, 1)}L${q(.78, 1)}L${q(.78, .3)}L${q(.38, .3)}L${q(.38, .62)}M${q(0, 0)}L${q(1, 0)}`; }
  const rune = 'M176 372V148L336 262M336 372V148L176 262';
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512"><defs>
  <linearGradient id="or" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0b8"/><stop offset=".45" stop-color="#e3b04a"/><stop offset="1" stop-color="#96611c"/></linearGradient>
  <radialGradient id="n" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#2a6f7c"/><stop offset=".5" stop-color="#153049"/><stop offset="1" stop-color="#080d18"/></radialGradient>
  <radialGradient id="g" cx=".65" cy=".3" r=".9"><stop offset="0" stop-color="#d9713a"/><stop offset=".5" stop-color="#8a3418"/><stop offset="1" stop-color="#2b0e08"/></radialGradient>
  <filter id="o" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="7" stdDeviation="8" flood-color="#000" flood-opacity=".75"/></filter></defs>
  <rect width="256" height="512" fill="url(#n)"/><rect x="256" width="256" height="512" fill="url(#g)"/>
  <g transform="translate(256 256) scale(${k}) translate(-256 -256)" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="256" cy="256" r="196" stroke="url(#or)" stroke-width="5"/>${nord}<path d="${grec}" stroke="url(#or)" stroke-width="6" stroke-linejoin="miter" stroke-linecap="square"/>
  <path d="M256 66V446" stroke="#fff0b8" stroke-opacity=".35" stroke-width="2"/>
  <g filter="url(#o)"><path d="${rune}" stroke="#4a2a0a" stroke-width="50"/><path d="${rune}" stroke="url(#or)" stroke-width="38"/><path d="${rune}" stroke="#fff6d6" stroke-opacity=".55" stroke-width="4" transform="translate(-9 -7)"/></g></g></svg>`;
};
(async () => { const b = await chromium.launch(), p = await b.newPage();
  for (const [nom, t, plein] of [['mythbound-192', 192, 0], ['mythbound-512', 512, 0], ['mythbound-masque-512', 512, 1], ['mythbound-ios-180', 180, 1]]) {
    await p.setViewportSize({ width: t, height: t }); await p.setContent(`<style>body{margin:0}svg{width:${t}px;height:${t}px;display:block}</style>${svg(plein)}`); await p.screenshot({ path: path.join(__dirname, '../img', nom + '.png') }); }
  await b.close(); })();
