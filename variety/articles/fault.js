/* Fault finder: <sc-fault>. A symptom, a list of suspects and checks to run in any order; each result crosses suspects off, and the learner names the cause.
   JSON: {title, intro, theme, invented, symptom, causes:[{id,text}], checks:[{id,text}], cases:[{id,cause,verdict,fix,lesson,results:{check id:{text,clears:[cause id],proves:'cause id'}}}]} */
(() => {
  // <shared> written by build.py from _base.js and variety/core.py: do not edit here
  const THEMES = {"maximo": {"main": "#1F5FBF", "deep": "#0B2447", "soft": "#DCE9FA", "pop": "#FF8A3D"}, "mri": {"main": "#1E6B4A", "deep": "#0C2B1F", "soft": "#DDF0E6", "pop": "#F2B632"}, "powerbi": {"main": "#B8860B", "deep": "#2E2304", "soft": "#FBF0CF", "pop": "#2D7DD2"}, "oracle": {"main": "#C0392B", "deep": "#3A0F0A", "soft": "#FBE1DD", "pop": "#2A9D8F"}, "java": {"main": "#8E6CCF", "deep": "#26184A", "soft": "#ECE4FA", "pop": "#F4A259"}, "devops": {"main": "#5DAE57", "deep": "#17351A", "soft": "#E3F4E1", "pop": "#E4572E"}};
  const rgb = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16));
  const mix = (a, b, p) => { const x = rgb(a), y = rgb(b); return '#' + x.map((v, i) => Math.round(v + (y[i] - v) * p).toString(16).padStart(2, '0')).join(''); };
  const lum = c => { const v = rgb(c).map(k => (k /= 255) <= .03928 ? k / 12.92 : ((k + .055) / 1.055) ** 2.4); return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]; };
  const contrast = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
  // moves a colour towards another one only as far as text on these grounds needs (4.6 to 1)
  const legible = (c, to, grounds) => { for (let p = 0; p <= 1; p += .05) { const m = mix(c, to, p); if (grounds.every(g => contrast(m, g) >= 4.6)) return m; } return to; };
  const roles = (T, dark) => {
    const panel = dark ? mix(T.deep, '#ffffff', .07) : '#ffffff', tint = dark ? mix(T.deep, T.main, .32) : mix(T.soft, '#ffffff', .35), to = dark ? '#ffffff' : T.deep, g = [panel, tint];
    return { ground: dark ? mix(T.deep, '#000000', .35) : mix(T.soft, '#ffffff', .72), panel, tint, ink: dark ? '#f4f7fb' : '#16202c', dim: legible(dark ? '#a9b6c6' : '#5c6673', to, g),
      line: dark ? mix(T.deep, '#ffffff', .3) : mix(T.main, '#ffffff', .62), accent: legible(T.main, to, g), onaccent: dark ? mix(T.deep, '#000000', .35) : '#ffffff',
      pop: T.pop, warn: legible(dark ? '#ff7a45' : '#d9480f', to === '#ffffff' ? to : '#5a1a00', g), good: legible(dark ? '#4cc38a' : '#2e9e6b', dark ? to : '#06351f', g) };
  };
  const vars = o => Object.entries(o).map(([k, v]) => `--${k}:${v}`).join(';');
  const BASE_CSS = `
    :host{display:block;container-type:inline-size;font:inherit;line-height:1.45;text-align:left}
    *,*::before,*::after{box-sizing:border-box}
    .app{background:var(--ground);color:var(--ink);padding:16px 12px;border-radius:6px;font-size:16px;overflow-wrap:break-word}
    p,ul,ol,h3,h4{margin:0;padding:0}ul,ol{list-style:none}
    h3{font-size:20px;line-height:1.25;font-weight:700;text-wrap:balance}
    button{font:inherit;color:inherit;background:none;border:0;padding:0;margin:0;text-align:left;cursor:pointer;min-height:44px}
    button:disabled{cursor:default}
    .btn{border:1.5px solid var(--accent);color:var(--accent);background:var(--panel);border-radius:4px;padding:8px 14px;font-weight:600;font-size:15px}
    .btn:hover{background:var(--tint)}.btn.main{background:var(--accent);color:var(--onaccent)}
    :focus{outline:none}:focus-visible{outline:3px solid var(--pop);outline-offset:2px;box-shadow:0 0 0 2px var(--ink)}
    .note{font-size:13px;color:var(--dim)}.invented{margin-top:14px}.intro{color:var(--dim);margin-top:4px;max-width:68ch}
    .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
    slot{display:none}
    @media print{.app{display:none}slot{display:block}}
    @media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
    @container (min-width:640px){.app{padding:24px}h3{font-size:23px}}`;
  const CAPS = [[/\bDb2\b/g, 'DB2'], [/\bOracle\b/g, 'ORACLE'], [/\bSQL Server\b/g, 'SQL SERVER']];
  const house = s => CAPS.reduce((t, [a, b]) => t.replace(a, b), String(s));
  // builds elements; every string becomes a text node, never markup
  const fill = (n, kids) => { for (const k of kids.flat(9)) if (k != null && k !== false) n.append(k instanceof Node ? k : house(k)); return n; };
  const el = (tag, at = {}, ...kids) => { const n = document.createElement(tag); for (const [k, v] of Object.entries(at)) { if (v == null || v === false) continue; if (k === 'on') for (const e in v) n.addEventListener(e, v[e]); else n.setAttribute(k, v === true ? '' : v); } return fill(n, kids); };
  const svg = (tag, at = {}, ...kids) => { const n = document.createElementNS('http://www.w3.org/2000/svg', tag); for (const k in at) n.setAttribute(k, at[k]); return fill(n, kids); };
  const still = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
  const need = (ok, msg) => { if (!ok) throw new Error(msg); };
  // straight or bent link between two boxes {x,y,w,h}, cut at their edges; returns path data plus the arrow head
  const link = (a, b, bend = 0, gap = 5) => {
    const A = [a.x + a.w / 2, a.y + a.h / 2], B = [b.x + b.w / 2, b.y + b.h / 2], dx = B[0] - A[0], dy = B[1] - A[1];
    const C = [(A[0] + B[0]) / 2 - dy * bend, (A[1] + B[1]) / 2 + dx * bend];
    const cut = (r, o, to) => { const vx = to[0] - o[0], vy = to[1] - o[1], k = Math.min((r.w / 2 + gap) / Math.abs(vx || 1e-6), (r.h / 2 + gap) / Math.abs(vy || 1e-6)); return [o[0] + vx * k, o[1] + vy * k]; };
    const s = cut(a, A, C), e = cut(b, B, C), n = Math.atan2(e[1] - C[1], e[0] - C[0]), f = v => v.toFixed(1), h = 8;
    const at = p => [0, 1].map(i => (1 - p) ** 2 * s[i] + 2 * p * (1 - p) * C[i] + p * p * e[i]);
    return { at, d: `M${f(s[0])} ${f(s[1])}Q${f(C[0])} ${f(C[1])} ${f(e[0])} ${f(e[1])}`, head: [2.6, 0, -2.6].map(q => q ? `${f(e[0] + h * Math.cos(n + q))},${f(e[1] + h * Math.sin(n + q))}` : `${f(e[0])},${f(e[1])}`).join(' ') };
  };
  const box = (n, origin) => { const r = n.getBoundingClientRect(), o = origin.getBoundingClientRect(); return { x: r.left - o.left, y: r.top - o.top, w: r.width, h: r.height }; };
  class Part extends HTMLElement {
    // data comes from the JSON block inside the element, or from element.data = {...}; anything wrong leaves the readable fallback in place
    connectedCallback() { if (this.data_) return this.start_(); if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => this.read_(), { once: true }); else this.read_(); }
    disconnectedCallback() { this.stop && this.stop(); this.eye_ && this.eye_.disconnect(); }
    set data(d) { this.data_ = d; if (this.isConnected) this.start_(); }
    get data() { return this.data_; }
    read_() { if (this.data_ || !this.isConnected) return; const s = this.querySelector('script[type="application/json"]'); if (!s) return; try { this.data_ = JSON.parse(s.textContent); } catch (e) { console.error(`${this.localName}: ${e.message}`); return; } this.start_(); }
    start_() {
      const d = this.data_;
      try {
        need(d && d.title, 'title is missing'); this.check(d);
        const T = THEMES[this.getAttribute('theme') || d.theme || 'maximo']; need(T, 'unknown theme');
        const L = vars(roles(T, false)), D = vars(roles(T, true));
        const css = new CSSStyleSheet(); css.replaceSync(`:host{${L}}@media (prefers-color-scheme:dark){:host(:not([mode="light"])){${D}}}:host([mode="dark"]){${D}}${BASE_CSS}${this.css}`);
        this.disconnectedCallback();
        const app = el('div', { class: 'app', role: 'group', 'aria-label': d.title });
        const root = this.shadowRoot || this.attachShadow({ mode: 'open' }); root.adoptedStyleSheets = [css]; root.replaceChildren(app, el('slot'));
        this.build(app, d);
        if (d.invented) app.append(el('p', { class: 'note invented' }, 'Invented data'));
        if (this.resize) { this.eye_ = new ResizeObserver(() => this.resize()); this.eye_.observe(app); }
      } catch (e) { console.error(`${this.localName}: ${e.message}`); if (this.shadowRoot) { this.shadowRoot.adoptedStyleSheets = []; this.shadowRoot.replaceChildren(el('slot')); } }
    }
  }
  // </shared>
  customElements.get('sc-fault') || customElements.define('sc-fault', class extends Part {
    get css() { return `
      .sym{margin-top:14px;font-size:19px;line-height:1.35;font-weight:600;max-width:56ch}
      .body{margin-top:20px;display:grid;gap:26px}
      h4{font-size:17px;margin-bottom:6px}
      .cause{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 12px;align-items:center;border-top:1.5px solid var(--line);padding:6px 0;min-height:58px}
      .cause .t{position:relative;font-weight:600;line-height:1.3}
      .cause.out .t{color:var(--dim);font-weight:400}.cause.out .t span{text-decoration:line-through;text-decoration-thickness:2px}
      .cause.out small{font-size:13.5px;display:block;color:var(--dim);font-weight:400}.cause small:empty{display:none}
      .cause.lit .t{color:var(--accent)}.cause.lit small{display:block;font-size:13.5px;font-weight:400}
      .cause.bad .t{color:var(--warn)}
      .checks li+li{margin-top:8px}
      .run{width:100%;background:var(--panel);border:1.5px solid var(--line);border-radius:4px;padding:10px 12px;display:grid;grid-template-columns:22px minmax(0,1fr);gap:10px;font-weight:600;line-height:1.3;align-items:start}
      .run:hover:not([aria-disabled=true]){border-color:var(--accent)}
      .run i{width:20px;height:20px;border:2px solid var(--accent);border-radius:50%;font:700 12px/16px inherit;font-style:normal;font-size:12px;line-height:16px;text-align:center;color:var(--accent)}
      .run[aria-disabled=true]{cursor:default;background:none;font-weight:400;color:var(--dim)}.run[aria-disabled=true] i{background:var(--accent);color:var(--onaccent)}
      .run em{display:block;font-style:normal;color:var(--ink);font-weight:600;margin-top:3px}
      .ro{display:block;font-size:14px;margin-top:3px}
      .say{margin-top:20px;background:var(--panel);border:2px solid var(--accent);border-radius:4px;padding:14px 16px}.say.bad{border-color:var(--warn)}.say h4{font-size:20px;color:var(--accent);margin:0}.say.bad h4{color:var(--warn)}.say p{margin-top:8px;max-width:70ch}
      .say .btn{margin-top:14px}.say:empty{display:none}
      .count{color:var(--dim);font-size:15px;margin-top:10px}
      @container (min-width:640px){.sym{font-size:23px}}
      @container (min-width:860px){.body{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px}}`; }
    check(d) {
      const c = new Set(d.causes.map(x => x.id)), k = d.checks.map(x => x.id); need(d.cases.length, 'needs a case');
      for (const s of d.cases) {
        need(c.has(s.cause), `case ${s.id}: unknown cause`); const out = new Set();
        for (const id of k) { const r = s.results[id]; need(r && r.text, `case ${s.id}: no result for ${id}`); for (const x of r.clears || []) { need(c.has(x) && x !== s.cause, `case ${s.id}: ${id} clears a wrong suspect`); out.add(x); } need(!r.proves || r.proves === s.cause, `case ${s.id}: ${id} proves the wrong cause`); }
        need(out.size === c.size - 1, `case ${s.id}: some suspects can never be ruled out`);
      }
    }
    build(app, d) { this.d = d; this.app = app; this.i = 0; this.body = el('div'); app.append(el('h3', {}, d.title), d.intro ? el('p', { class: 'intro' }, d.intro) : '', this.body); this.fresh(); }
    fresh() {
      const d = this.d; this.c = d.cases[this.i]; this.done = []; this.over = false; this.tries = 0;
      this.rows = Object.fromEntries(d.causes.map(x => { const n = { small: el('small'), btn: el('button', { type: 'button', class: 'btn', 'aria-label': `Name this cause: ${x.text}`, on: { click: () => this.name(x) } }, 'Name it') }; n.row = el('li', { class: 'cause' }, el('div', { class: 't' }, el('span', {}, x.text), n.small), n.btn); return [x.id, n]; }));
      this.btns = Object.fromEntries(d.checks.map(x => { const n = { i: el('i', { 'aria-hidden': 'true' }), em: el('em') }; n.b = el('button', { type: 'button', class: 'run', on: { click: () => this.run(x) } }, n.i, el('span', {}, x.text, n.em)); return [x.id, n]; }));
      this.count = el('p', { class: 'count' }); this.out = el('div', { class: 'say', role: 'status', tabindex: '-1' });
      this.body.replaceChildren(el('p', { class: 'sym' }, d.symptom), el('div', { class: 'body' }, el('div', {}, el('h4', {}, 'Run a check'), el('ul', { class: 'checks' }, d.checks.map(x => el('li', {}, this.btns[x.id].b)))), el('div', {}, el('h4', {}, 'Suspects'), el('ul', {}, d.causes.map(x => this.rows[x.id].row)), this.count, this.out)));
      this.tally();
    }
    cleared() { return new Set(this.done.flatMap(k => this.c.results[k].clears || [])); }
    tally() { const left = this.d.causes.length - this.cleared().size, n = this.done.length; this.count.textContent = n ? `${n} ${n === 1 ? 'check' : 'checks'} run, ${left} ${left === 1 ? 'suspect' : 'suspects'} left.` : 'Run a check to start crossing suspects off, or name the cause if you are sure.'; }
    run(x) {
      if (this.done.includes(x.id) || this.over) return; this.done.push(x.id); const r = this.c.results[x.id], n = this.btns[x.id], no = this.done.length;
      n.i.textContent = no; fill(n.em, [r.text]); if ((r.clears || []).length) n.em.after(el('span', { class: 'ro' }, 'Rules out: ' + r.clears.map(id => this.d.causes.find(q => q.id === id).text.toLowerCase()).join('; '))); n.b.setAttribute('aria-disabled', 'true'); n.b.setAttribute('aria-live', 'polite');
      for (const id of r.clears || []) { const w = this.rows[id]; if (!w.row.classList.contains('out')) { w.row.classList.remove('bad'); w.row.classList.add('out'); w.small.textContent = `Ruled out by check ${no}`; w.btn.style.visibility = 'hidden'; } }
      if (r.proves) { const w = this.rows[r.proves]; w.row.classList.add('lit'); w.small.textContent = `Check ${no} points here`; }
      this.out.replaceChildren(); this.tally();
    }
    name(x) {
      const c = this.c, d = this.d, right = x.id === c.cause; this.out.className = 'say' + (right ? '' : ' bad');
      if (!right) { this.tries++; const k = d.checks.find(q => (c.results[q.id].clears || []).includes(x.id)); this.rows[x.id].row.classList.add('bad'); this.out.replaceChildren(el('h4', {}, 'Not this one'), el('p', {}, `The evidence will not support it. Try this check: ${k.text.replace(/\.$/, '').toLowerCase()}.`)); this.out.focus({ preventScroll: true }); return; }
      this.over = true; const left = d.causes.filter(q => q.id !== x.id && !this.cleared().has(q.id)), seen = this.done.some(k => c.results[k].proves), n = this.done.length, more = d.cases.length > 1;
      for (const q of d.causes) this.rows[q.id].btn.style.visibility = 'hidden'; this.rows[x.id].row.classList.add('lit'); for (const q of d.checks) this.btns[q.id].b.setAttribute('aria-disabled', 'true');
      const how = !seen && left.length ? `You are right, but it was still a guess: ${left.length} other ${left.length === 1 ? 'suspect was' : 'suspects were'} open. ${this.proof()}` : seen && left.length ? 'You found the direct evidence, so the other suspects no longer mattered.' : `You reached it with ${n} ${n === 1 ? 'check' : 'checks'}. ${this.proof()}`;
      this.out.replaceChildren(el('h4', {}, c.verdict), el('p', {}, how), el('p', {}, el('b', {}, 'Fix: '), c.fix), el('p', {}, el('b', {}, 'Root cause note: '), c.lesson), more ? el('button', { type: 'button', class: 'btn main', on: { click: () => { this.i = (this.i + 1) % d.cases.length; this.fresh(); this.btns[d.checks[0].id].b.focus({ preventScroll: true }); this.body.scrollIntoView({ block: 'nearest', behavior: still() ? 'auto' : 'smooth' }); } } }, 'Same symptom, another cause') : el('button', { type: 'button', class: 'btn', on: { click: () => this.fresh() } }, 'Start again'));
      this.out.focus({ preventScroll: true }); if (this.out.getBoundingClientRect().bottom > innerHeight) this.out.scrollIntoView({ block: 'nearest', behavior: still() ? 'auto' : 'smooth' });
    }
    proof() { const k = this.d.checks.find(q => this.c.results[q.id].proves); return k ? `The most direct check: ${k.text.replace(/\.$/, '').toLowerCase()}.` : ''; }
  });
})();
