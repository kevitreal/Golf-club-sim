// Getting from one menu to the next without scrolling sideways. On the phone a menu with many pages opens on a board that
// shows all of them, each with its latest news; on the iPad there is room to keep them all in sight along the top.
// Also here: prices that turn green by themselves as soon as there is enough money.
import { MEDIA, TROPHIES, fits } from '../sim/data.js';
import { canBuyLand, forSale } from '../sim/company.js';
import { LOTS, phases } from '../sim/homes.js';
import { SLOTS } from '../sim/tour.js';
import { I } from './icons.js';
import { sfx } from './audio.js';
const num = v => Math.round(v).toLocaleString('en-US'), usd = v => (v < 0 ? '−$' : '$') + num(Math.abs(v)), short = v => v >= 1e6 ? '$' + (v / 1e6).toFixed(v >= 1e7 ? 1 : 2) + 'M' : usd(v), pl = (n, w) => `${num(n)} ${w}${Math.round(n) === 1 ? '' : 's'}`, esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]), cap = s => s[0].toUpperCase() + s.slice(1);
const ICON = { letters: 'mail', diary: 'events', host: 'green', pass: 'ticket', tour: 'cup', spon: 'board', media: 'horn', ideas: 'star', reports: 'chart', brand: 'bag', clubs: 'clubs', homes: 'homes', bank: 'bank', members: 'reg', buzz: 'buzz', trophies: 'cup', rival: 'rival', set: 'dials' };
const BRIEF = { pass: 'Passes', ideas: 'Ideas', tour: 'Cups', brand: 'Brand', clubs: 'Clubs' }; // names short enough to stand side by side on the iPad
// one line of news for each page
const NEWS = {
  letters: ({ S }) => S.mail.length ? `${S.mail.length} to answer` : 'Nothing in the post',
  diary: ({ S, s }) => { const d = Math.min(...S.cal.filter(c => c.day >= S.day).map(c => c.day)); return isFinite(d) ? `Next one is ${s.when(d)}` : 'Nothing booked'; },
  host: ({ S, s }) => { const n = s.hosts().filter(c => s.compOpen(c) && !S.cool['c_' + c.id] && !S.cal.some(x => x.id === c.id && x.kind === 'comp')).length, w = s.news1('c'); return n ? `${n} ready${w ? `, ${w} new` : ''}` : 'None ready today'; },
  ideas: ({ S, s }) => { if (S.promo) return `${S.promo.name}, ${pl(S.promo.left, 'day')} left`; const n = s.ideas().filter(p => !s.lacks(p).length && !(p.need && !p.need(S.up, S)) && !(S.promoCool[p.id] > S.day)).length, w = s.news1('p'); return n ? `${n} ready${w ? `, ${w} new` : ''}` : 'Nothing just now'; },
  pass: ({ S }) => { const n = Object.values(S.pass.L).filter(p => p.on).length; return n ? `${n} on sale` : 'None on sale'; },
  tour: ({ S, s, ui }) => s.tourOn() ? 'Being played now' : S.tour.p ? `${ui.sim.title(S.tour.p)}, ${s.when(S.tour.p.day)}` : s.std().v ? `Next: ${s.nextRung().name}` : 'Needs eighteen holes',
  spon: ({ S, s }) => s.standing < 15 ? 'They call at 15 prestige' : `${Object.keys(S.spon.on).length} of ${SLOTS.filter(x => fits(x.w)).length} names up`,
  media: ({ S }) => { const t = MEDIA.reduce((a, m) => a + m.cost[S.media[m.id] || 0], 0); return t ? `${usd(t)} a day` : 'Switched off'; },
  reports: ({ s }) => { const n = s.today2().own; return `${n >= 0 ? '+' : ''}${usd(n)} ${s.multi() ? 'here ' : ''}today`; },
  brand: ({ S, s }) => { const n = S.brand && Object.keys(S.brand.L).length; return n ? `${pl(n, 'product')} on sale` : S.brand ? 'Nothing on sale yet' : s.brandOpen() ? 'Ready to launch' : 'Design your crest'; },
  clubs: ({ S }) => S.co?.f ? `${esc(S.co.f.name)}: ${pl(S.co.f.d, 'day')} to go` : S.co && forSale(S).some(k => canBuyLand(S, k)) ? 'Land for sale' : S.co ? Object.keys(S.co.o).length > 1 ? 'The valley, the coast, the city' : `Go to ${esc(Object.values(S.co.o)[0].name)}` : ['coast', 'city'].some(k => canBuyLand(S, k)) ? 'Land for sale' : 'Just this one, so far',
  homes: ({ S }) => { const n = phases(S.up); return n ? `${Object.keys(S.homes.L).length} of ${LOTS.filter(l => l.ph < n).length} sold` : 'No streets yet'; },
  bank: ({ S, s }) => { const o = (S.loan || 0) + (S.loan2 || 0); return o >= 1 ? `You owe ${short(o)}` : `${short(s.credit(1))} on offer`; },
  members: ({ S, s }) => `${num(S.mem.reduce((a, b) => a + Math.floor(b), 0))} of ${num(s.memberCap())}`,
  buzz: ({ S, ui }) => ui.unread ? pl(ui.unread, 'new post') : `${S.rating.toFixed(1)} stars`,
  trophies: ({ S }) => `${Object.keys(S.trophy).length} of ${TROPHIES.length}`,
  rival: ({ S, s }) => { const a = Math.round(s.standing), b = Math.round(S.rival.p); return a === b ? `Level at ${a}` : a > b ? `You lead, ${a} to ${b}` : `They lead, ${b} to ${a}`; },
  set: () => 'Name, sound, saves'
};
export const NavUI = {
  count(k) { return k === 'letters' ? this.S.mail.length : k === 'buzz' ? this.unread : 0; },
  // every page of a menu on one board
  hub(subs) { const c = { S: this.S, s: this.sim, ui: this }; return `<div class="hub ${subs.length % 2 ? 'odd' : ''}">${subs.map(([k, n]) => { const q = this.count(k); return `<button data-a="sub:${k}">${I[ICON[k]]}<span><b>${n}</b><small>${NEWS[k](c)}</small></span>${q ? `<em class="n">${q > 99 ? '99+' : q}</em>` : ''}</button>`; }).join('')}</div>`; },
  // the line above a page: plain tabs when they all fit, a way back to the board on the phone, every page with its icon on the iPad
  head(subs, sub, t) {
    const n = k => { const q = k === sub ? 0 : this.count(k); return q ? `<span class="n">${q > 99 ? '99+' : q}</span>` : ''; };
    if (subs.length < 5) return ['few', subs.map(([k, nm]) => `<button class="${k === sub ? 'on' : ''}" data-a="sub:${k}">${nm}${n(k)}</button>`).join('')];
    if (this.desk.on) return ['all', subs.map(([k, nm]) => `<button class="${k === sub ? 'on' : ''}" data-a="sub:${k}" aria-label="${nm}">${I[ICON[k]]}${BRIEF[k] || nm}${n(k)}</button>`).join('')];
    return ['one', `<button class="bk" data-a="menu" aria-label="Back to all of ${t}">${I.back}<span>${t}</span></button><b>${subs.find(x => x[0] === sub)[1]}</b>`];
  },
  // called after every redraw and several times a second: what you can pay for is green, and the rest fills up as the money comes in
  afford() {
    const c = this.S.cash; for (const b of document.querySelectorAll('[data-c]')) {
      const v = +b.dataset.c, ok = c >= v, was = !b.classList.contains('off'); if (ok !== was) { b.classList.toggle('off', !ok); if ('alt' in b.dataset) b.classList.toggle('alt', ok); if (b.dataset.on) b.textContent = ok ? b.dataset.on : b.dataset.off; if (ok) { b.classList.add('ready'); sfx.note(); } }
      if (!ok) { const p = Math.max(0, Math.floor(c / v * 100)); if (b.pc !== p) { b.pc = p; b.style.setProperty('--p', p + '%'); } }
    }
    for (const b of document.querySelectorAll('[data-n]')) { const d = +b.dataset.n - c, t = d > 0 ? `You need ${usd(d)} more.${b.dataset.more || ''}` : b.dataset.ok || ''; if (b.textContent !== t) b.textContent = t; }
  }
};
