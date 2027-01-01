// Letters that need an answer stay on the screen until they get one: a card when they arrive, a line with words once put aside.
import { EVENTS, WD } from '../sim/data.js';
import { RM } from '../sim/tour.js';
import { I } from './icons.js';
import { sfx } from './audio.js';
const $ = s => document.querySelector(s), usd = v => '$' + Math.round(v).toLocaleString('en-US'), esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]), cap = s => s ? s[0].toUpperCase() + s.slice(1) : s;
const WHERE = { range: 'bays', putt: 'putt', course: 'holes', cup: 'holes', hall: 'hall', lawn: 'screen' };
export const PostUI = {
  // what the card says about one letter. a: what the first button does
  about(m) {
    const s = this.sim, S = this.S, left = m.exp - S.day, by = left < 1 ? 'Answer today' : left < 2 ? 'Answer by tomorrow night' : 'Answer by ' + s.when(m.exp); if (m.kind !== 'event') { const i = s.mailInfo(m); return { t: i.t, d: i.b, by, a: ['go:inbox:' + m.id, 'Answer'], icon: m.kind === 'vip' ? 'vip' : m.kind === 'inc' ? 'bell' : 'rival', last: left < 1 }; }
    const e = EVENTS.find(x => x.id === m.ev), v = (m.sure || m.q) * m.n; return { t: `${e.name}, ${s.when(m.day)}`, d: `${cap(m.who)}, ${m.n} guests. ${m.sure ? `They have agreed to ${usd(v)}.` : `Worth about ${usd(v)}.`}`, by, a: m.sure ? ['accept:' + m.id, 'Accept'] : ['go:inbox:' + m.id, 'Quote a price'], icon: 'mail', last: left < 1 };
  },
  // the ones still waiting: last day first, then the newest
  waiting() { const S = this.S; return S.mail.filter(m => m.exp >= S.day).sort((a, b) => a.exp - b.exp || b.id - a.id); },
  post() {
    let e = this.pe; if (!e) { e = this.pe = document.createElement('div'); e.id = 'post'; e.setAttribute('role', 'alert'); $('#toasts').before(e); this.aside = new Set(); this.known = new Set(); }
    const S = this.S, L = this.waiting(); if (this.pfor !== S.mail) { if (this.pfor === undefined || this.pin !== this.sim) for (const m of L) this.known.add(m.id + m.kind); this.pfor = S.mail; this.pin = this.sim; } const k0 = m => m.id + m.kind, up = m => !this.aside.has(k0(m) + (m.exp <= S.day ? '!' : ''));
    for (const m of L) if (!this.known.has(k0(m))) { this.known.add(k0(m)); this.fresh = k0(m); sfx.post(); if (S.ping && this.G.started) this.stopFor(m); }
    const here = this.open === 'events' && !this.menu && this.sub.events === 'letters', show = L.length && !here && $('#modal').hidden && this.G.started !== false, m = show && (L.find(x => k0(x) === this.fresh && up(x)) || L.find(up)), slim = this.open && !this.desk.on || this.desk.open, k = !show ? '' : m ? [k0(m), m.q, m.exp - S.day, L.length, slim].join() : 'n' + L.length + slim; if (k === this.pk) return; const was = this.pk; this.pk = k; e.hidden = !k; if (!k) { this.room(0); return; }
    if (m) { const i = this.about(m); e.className = 'on' + (slim ? ' slim' : '') + (i.last ? ' last' : '') + (String(was).split(',')[0] === k0(m) ? '' : ' in'); e.innerHTML = `<button class="pm" data-a="go:inbox:${m.id}">${I[i.icon] || I.mail}<span><b>${esc(i.t)}</b><em>${esc(i.d)}</em><u>${i.by}${L.length > 1 ? `, ${L.length - 1} more waiting` : ''}</u></span></button><div class="pb"><button class="btn" data-a="${i.a[0]}">${i.a[1]}</button>${m.kind === 'event' && m.sure ? `<button class="btn alt" data-a="go:inbox:${m.id}">See the letter</button>` : ''}<button class="btn alt" data-a="later:${k0(m)}">Later</button></div>`; }
    else { e.className = 'pill'; e.innerHTML = `<button data-a="tab2:letters">${I.mail}<span>${L.length > 1 ? L.length + ' letters need an answer' : L[0].kind === 'event' ? 'A request needs an answer' : 'A letter needs an answer'}</span></button>`; }
    this.room(e.offsetHeight + 7);
  },
  room(h) { $('#hud').style.setProperty('--ph', h + 'px'); }, // what the other notices leave free
  later(k) { const m = this.S.mail.find(m => m.id + m.kind === k); this.aside.add(k); if (m && m.exp <= this.S.day) this.aside.add(k + '!'); this.fresh = null; this.post(); },
  // for players who would rather the clock stopped
  stopFor(m) { const i = this.about(m), v = this.G.speed; this.G.setSpeed(0); this.held = v || this.held || 1; this.modal(`<div class="letter"><div class="scr">A letter for you</div><h2>${esc(i.t)}</h2><p>${esc(i.d)}</p><div class="rw">${i.by}</div><div class="btns"><button class="btn" data-a="${i.a[0]}">${i.a[1]}</button><button class="btn alt" data-a="later:${m.id + m.kind}">Later</button></div></div>`); },
  goOn() { if (this.held && $('#modal').hidden) { const v = this.held; this.held = 0; if (!this.G.speed) this.G.setSpeed(v); } },
  // what is on today, said in the morning, and again with a button when it begins
  today() { const S = this.S, L = (this.sim.runs || []).filter(e => e.st < 2 && e.kind !== 'tour' && !e.quiet); if (!L.length) return; const n = e => (e.kind === 'event' ? EVENTS.find(x => x.id === e.id).name : e.title || 'An event') + (e.n > 1 ? `, ${e.n} people` : ''); this.toast('events', 'On today', L.map(n).join('. ') + '.', 'diary', 2); },
  begins(e) { if (RM[e.id] && e.kind === 'tour') return; const d = EVENTS.find(x => x.id === e.id && e.kind === 'event'), w = WHERE[e.where] || (this.S.up.club ? 'club' : 'bays'); this.toast('party', e.title, d ? `${cap(e.who)} and ${e.n - 1} guests are arriving now.` : 'It is starting now.', 'map:' + w, 2.5, 'on', [['go:map:' + w, 'Watch']]); },
  pingRow() { return `<button class="tog ${this.S.ping ? 'on' : ''}" data-a="ping">Stop the clock when a letter arrives<i></i></button>`; }
};
