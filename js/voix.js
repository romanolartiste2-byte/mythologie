/* ---------- Prononciation ----------
   Écrite à l'anglaise (syllabe forte en capitales) et lue par la voix du téléphone : rien n'est envoyé ni téléchargé.
   Nordique : proche du vieux norrois, avec l'orthographe d'origine pour une voix islandaise si l'appareil en a une.
   Grec : prononciation anglaise usuelle. */
const PRONS = parMytho('prons');
const VOIX_OK = 'speechSynthesis' in window && 'SpeechSynthesisUtterance' in window;
if (VOIX_OK) speechSynthesis.getVoices(); // certains téléphones ne chargent la liste qu'à la première demande
function dire(nom, orig, lent) {
  const v = speechSynthesis.getVoices(), is = orig && v.find(x => /^is\b/i.test(x.lang)), en = v.find(x => /^en[-_]GB/i.test(x.lang)) || v.find(x => /^en/i.test(x.lang));
  const u = new SpeechSynthesisUtterance(is ? orig : nom); u.lang = is ? is.lang : en ? en.lang : 'en-GB'; if (is || en) u.voice = is || en; u.rate = lent ? .45 : .8;
  u.onerror = e => { if (!/cancel|interrupt/.test(e.error)) toast('This device has no voice for that name.'); };
  speechSynthesis.cancel(); speechSynthesis.speak(u);
}
const boutonVoix = (nom, orig = '') => VOIX_OK ? `<button class="voix" data-voix="${esc(nom)}" data-orig="${esc(orig)}" aria-label="Listen to ${esc(nom)}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5zM15 9a4 4 0 0 1 0 6M17.5 6.5a8 8 0 0 1 0 11"/></svg></button>` : '';
function pronHTML(p) { const [t, o] = (PRONS[MYTHO][p.id] || '').split('|'); return t ? `<p class="pron">${boutonVoix(p.nom.replace(/^The /, ''), o)}<em>${esc(t)}</em>${VOIX_OK ? `<button class="voix-l" data-voix="${esc(p.nom.replace(/^The /, ''))}" data-orig="${esc(o || '')}" data-lent>Slowly</button>` : ''}</p>` : ''; }
document.addEventListener('click', e => { const b = e.target.closest('[data-voix]'); if (b) dire(b.dataset.voix, b.dataset.orig, 'lent' in b.dataset); });
