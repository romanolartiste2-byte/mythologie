/* ---------- Cartes vivantes : elles s'inclinent sous le doigt, et le reflet dépend de la rareté ---------- */
if (!CALME) {
  let c = null, x = 0, y = 0, r = null, prevu = 0;
  const pose = () => { prevu = 0; if (!c?.isConnected) return; const px = Math.min(1, Math.max(0, (x - r.left) / r.width)), py = Math.min(1, Math.max(0, (y - r.top) / r.height)), a = r.width > 200 ? 13 : 9; c.style.cssText = `--ry:${((px - .5) * 2 * a).toFixed(2)}deg;--rx:${((.5 - py) * 2 * a).toFixed(2)}deg;--mx:${(px * 100).toFixed(1)}%;--my:${(py * 100).toFixed(1)}%`; };
  const lache = () => { if (!c) return; c.classList.remove('vive'); c.style.setProperty('--rx', '0deg'); c.style.setProperty('--ry', '0deg'); c = null; };
  const bouge = e => {
    const n = e.target.closest?.('.tcg:not(.vide)');
    if (n !== c) { lache(); if (n) { c = n; r = n.getBoundingClientRect(); n.classList.add('vive'); } }
    if (c) { x = e.clientX; y = e.clientY; prevu ||= requestAnimationFrame(pose); }
  };
  document.addEventListener('pointermove', bouge, { passive: true }); document.addEventListener('pointerdown', bouge, { passive: true });
  ['pointercancel', 'pointerleave'].forEach(t => document.addEventListener(t, lache)); document.addEventListener('pointerup', e => { if (e.pointerType !== 'mouse') lache(); });
  addEventListener('scroll', lache, { passive: true, capture: true });
}
/* Tirage rare : la lumière part de derrière la carte. Plus c'est rare, plus il y en a. */
function gloire(el, ri) {
  if (CALME || ri < 3) return; const n = [14, 22, 34][ri - 3], g = document.createElement('div'); g.className = 'gloire g' + ri; g.setAttribute('aria-hidden', 'true');
  g.innerHTML = `<i class="gl-r"></i><i class="gl-h"></i>${Array.from({ length: n }, (_, i) => `<b style="--a:${Math.round(360 / n * i + Math.random() * 14)}deg;--d:${120 + Math.round(Math.random() * 130)}px;--t:${(.9 + Math.random() * .9).toFixed(2)}s;--w:${(Math.random() * .18).toFixed(2)}s"></b>`).join('')}`;
  el.prepend(g); el.closest('.ouverture')?.classList.add('sombre'); son('triomphe'); try { navigator.vibrate?.([[30], [40, 50, 60], [50, 40, 50, 40, 120]][ri - 3]); } catch (e) {}
}
