// Presses. A button counts as pressed the moment the finger lifts off it. The browser's own click is not good enough here:
// the figures in the menus are redrawn several times a second, and a phone quietly drops the click when the button was
// redrawn, or anything new appeared on the page, between the finger going down and coming up.
const SLOP = 14;
export function taps(act) {
  const P = new Map(), touch = 'ontouchend' in window; let eat = 0, scrolled = -1e3;
  const same = (x, y, a) => { const b = document.elementFromPoint(x, y)?.closest?.('[data-a]'); if (b?.dataset.a === a) return b; const L = document.querySelectorAll(`[data-a="${CSS.escape(a)}"]`); return L.length === 1 ? L[0] : null; };
  const fire = (p, e) => { const b = p.b.isConnected ? p.b : same(p.ux, p.uy, p.a); if (!b || b.disabled) return; const f = document.activeElement; if (f && f !== b && /INPUT|TEXTAREA/.test(f.tagName)) f.blur(); eat = 1; act(b, e); };
  const up = e => {
    const p = P.get(e.pointerId); if (!p || p.up) return; p.b.classList.remove('press'); if (Math.hypot(e.clientX - p.x, e.clientY - p.y) > SLOP || scrolled > p.t) { P.delete(e.pointerId); return; }
    p.ux = e.clientX; p.uy = e.clientY; p.up = 1; if (!p.touch || !touch) { P.delete(e.pointerId); fire(p, e); } // a touch waits for the end of the same touch, a few lines down
  };
  const off = e => { const p = P.get(e.pointerId); if (p) { p.b.classList.remove('press'); P.delete(e.pointerId); } };
  const end = e => { // also where the browser is told not to follow up with a click of its own, which could land on whatever has appeared underneath
    for (const [id, p] of P) { if (!p.touch) continue; if (!p.up) { const t = [...e.changedTouches].find(t => Math.hypot(t.clientX - p.x, t.clientY - p.y) <= SLOP); if (!t || scrolled > p.t) { if (!e.touches.length) { p.b.classList.remove('press'); P.delete(id); } continue; } p.b.classList.remove('press'); p.ux = t.clientX; p.uy = t.clientY; } P.delete(id); if (e.cancelable) e.preventDefault(); fire(p, e); }
  };
  addEventListener('scroll', () => { scrolled = performance.now(); }, { capture: true, passive: true });
  addEventListener('pointerdown', e => {
    eat = 0; const b = e.target.closest?.('[data-a]'), now = performance.now(); if (!b || b.disabled || e.button > 0 || e.target.closest('[data-h],a[href],input,textarea')) return; if (now - scrolled < 90) return; // a finger that stops a moving list is not a press
    const p = { b, a: b.dataset.a, x: e.clientX, y: e.clientY, t: now, touch: e.pointerType === 'touch' }; P.set(e.pointerId, p); b.classList.add('press');
    // if the button is taken off the page while it is held, its events no longer reach the window, so listen on it as well
    e.target.addEventListener('pointerup', up, { once: true }); e.target.addEventListener('pointercancel', off, { once: true }); if (p.touch) e.target.addEventListener('touchend', end, { once: true, passive: false });
  }, { capture: true, passive: true });
  addEventListener('pointerup', up); addEventListener('pointercancel', off); addEventListener('touchend', end, { passive: false });
  // keyboards, screen readers and anything the lines above let through still arrive as a click
  document.addEventListener('click', e => { if (eat && e.detail) { eat = 0; return; } const b = e.target.closest?.('[data-a]'); if (b) act(b, e); });
}
