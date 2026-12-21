/* Decision tree: <sc-decide>. One question at a time, a visible trail that leans to one side or the other, and a recommendation with its reasons.
   JSON: {title, intro, theme, invented, sides:{left:{id,label,short},right:{id,label,short}}, start, questions:[{id,ask,short,help,options:[{text,lean:'left id|right id|none',why,next:'question id',end:'result id'}]}],
          rules:[{side,min,result}], otherwise:'result id', results:[{id,title,text,side,only_if:[text],changes:[text]}]}
   An option with "end" stops there. After the last question the first rule that holds gives the result. */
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
  customElements.get('sc-decide') || customElements.define('sc-decide', class extends Part {
    get css() { return `
      .body{margin-top:18px;display:grid;gap:24px}
      .q .n{color:var(--dim);font-size:15px}
      .q h4{font-size:21px;line-height:1.28;margin-top:2px;text-wrap:balance}
      .q .help{margin-top:6px;color:var(--dim)}
      .opts{margin-top:14px;display:grid;gap:8px}
      .opts button{width:100%;background:var(--panel);border:1.5px solid var(--accent);border-radius:22px;padding:10px 18px;font-weight:600}
      .opts button:hover{background:var(--accent);color:var(--onaccent)}
      .poles{display:flex;justify-content:space-between;font-size:13px;font-weight:600;color:var(--dim);line-height:1.2}
      .poles span:last-child{text-align:right}
      .trail li{display:grid;grid-template-columns:minmax(0,1fr) 104px;gap:12px;align-items:stretch}
      .trail .head{align-items:end;padding-bottom:6px}
      .trail button{padding:8px 0;font-size:15px;line-height:1.3;width:100%}
      .trail button span{display:block;color:var(--dim);font-size:14px}.trail button b{font-weight:600;text-decoration:underline;text-decoration-color:var(--line);text-underline-offset:3px}
      .trail button:hover b{text-decoration-color:var(--accent)}
      .lane{position:relative;background:var(--panel)}
      .lane::before{content:"";position:absolute;left:50%;top:0;bottom:0;border-left:1.5px dashed var(--line)}
      .lane svg{position:absolute;inset:0;width:100%;height:100%}.lane line{stroke:var(--accent);stroke-width:3;vector-effect:non-scaling-stroke}
      .lane i{position:absolute;top:50%;width:14px;height:14px;margin:-7px;border-radius:50%;background:var(--accent)}
      .lane i.none{background:var(--panel);border:3px solid var(--accent)}
      .empty{color:var(--dim);font-size:15px}
      .res h4{font-size:24px;line-height:1.2;color:var(--accent)}
      .res>p{margin-top:8px}.res h5{margin:18px 0 0;font-size:16px}
      .res ul{margin-top:4px}.res li{padding:6px 0 6px 24px;position:relative;font-size:15.5px}
      .res li::before{position:absolute;left:0;color:var(--accent);font-weight:700}
      .for li::before{content:"+"}.against li::before{content:"\\2212";color:var(--warn)}.cond li::before{content:"";width:11px;height:11px;border:2px solid var(--accent);border-radius:2px;top:12px}.turn li::before{content:"\\21BB"}
      .res .btn{margin-top:18px}
      @container (min-width:640px){.q h4{font-size:27px}.opts button{padding:12px 22px}.res h4{font-size:30px}}
      @container (min-width:860px){.body{grid-template-columns:minmax(0,1.25fr) minmax(320px,1fr);gap:48px}.body{min-height:330px}}`; }
    check(d) {
      const q = new Set(d.questions.map(x => x.id)), r = new Set(d.results.map(x => x.id)); need(q.size && r.size > 1, 'needs questions and at least two results');
      for (const x of d.questions) for (const o of x.options) { need(!o.next || q.has(o.next), `unknown question ${o.next}`); need(!o.end || r.has(o.end), `unknown result ${o.end}`); need(o.why, `an answer to ${x.id} has no reason`); }
      for (const k of d.rules || []) need(r.has(k.result), `unknown result ${k.result}`); need(r.has(d.otherwise), 'otherwise must name a result');
    }
    build(app, d) {
      this.d = d; this.said = []; this.q = el('div', { class: 'q', tabindex: '-1' }); this.trail = el('div');
      app.append(el('h3', {}, d.title), d.intro ? el('p', { class: 'intro' }, d.intro) : '', el('div', { class: 'body' }, this.q, this.trail)); this.show();
    }
    get(id) { return this.d.questions.find(q => q.id === id); }
    // where the answers so far lead: another question, or a result
    where() {
      const d = this.d, n = this.said.length; if (!n) return { ask: this.get(d.start || d.questions[0].id) };
      const { q, o } = this.said[n - 1]; if (o.end) return { result: o.end, early: true };
      const next = o.next ? this.get(o.next) : d.questions[d.questions.indexOf(q) + 1];
      if (next && !this.said.some(s => s.q === next)) return { ask: next };
      const rule = (d.rules || []).find(k => this.said.filter(s => s.o.lean === k.side).length >= k.min); return { result: rule ? rule.result : d.otherwise };
    }
    say(q, o) { this.said.push({ q, o }); this.show(true); }
    back(i) { this.said.length = i; this.show(true); }
    show(focus) {
      const w = this.where(), d = this.d;
      if (w.ask) this.q.replaceChildren(el('p', { class: 'n' }, `Question ${this.said.length + 1}`), el('h4', {}, w.ask.ask), w.ask.help ? el('p', { class: 'help' }, w.ask.help) : '', el('div', { class: 'opts' }, w.ask.options.map(o => el('button', { type: 'button', on: { click: () => this.say(w.ask, o) } }, o.text))));
      else {
        const r = d.results.find(x => x.id === w.result), last = this.said[this.said.length - 1].o, yes = this.said.filter(s => w.early ? s.o === last : r.side ? s.o.lean === r.side : s.o.lean !== 'none'), no = this.said.filter(s => r.side && s.o.lean !== r.side && s.o.lean !== 'none');
        const list = (t, c, a) => a && a.length ? [el('h5', {}, t), el('ul', { class: c }, a.map(x => el('li', {}, x)))] : '';
        this.q.replaceChildren(el('div', { class: 'res' }, el('h4', {}, r.title), el('p', {}, r.text), list(w.early ? 'The answer that decides it' : 'Why, from your answers', 'for', yes.map(s => s.o.why)), list('What speaks against it', 'against', no.map(s => s.o.why)), list('It holds only if', 'cond', r.only_if), list('What would change it', 'turn', r.changes), el('button', { type: 'button', class: 'btn', on: { click: () => this.back(0) } }, 'Start again')));
      }
      const L = d.sides.left, R = d.sides.right, x = s => s.o.lean === L.id ? 14 : s.o.lean === R.id ? 86 : 50;
      this.trail.replaceChildren(this.said.length ? el('ol', { class: 'trail', 'aria-label': 'Your answers' }, el('li', { class: 'head' }, el('span', { class: 'note' }, 'Your answers. Choose one to change it.'), el('div', { class: 'poles', 'aria-hidden': 'true' }, el('span', {}, L.short || L.label), el('span', {}, R.short || R.label))),
        this.said.map((s, i) => { const a = i ? (x(this.said[i - 1]) + x(s)) / 2 : 50, b = i < this.said.length - 1 ? (x(this.said[i + 1]) + x(s)) / 2 : x(s), dot = el('i', { class: s.o.lean === L.id || s.o.lean === R.id ? '' : 'none' }); dot.style.left = x(s) + '%'; const ln = (x1, y1, x2, y2) => svg('line', { x1, y1, x2, y2 });
          return el('li', {}, el('button', { type: 'button', on: { click: () => this.back(i) } }, el('span', {}, s.q.short || s.q.ask), el('b', {}, s.o.text), el('span', { class: 'sr' }, `Leans to ${s.o.lean === L.id ? L.label : s.o.lean === R.id ? R.label : 'neither side'}`)), el('div', { class: 'lane', 'aria-hidden': 'true' }, svg('svg', { viewBox: '0 0 100 100', preserveAspectRatio: 'none' }, ln(a, 0, x(s), 50), i < this.said.length - 1 ? ln(x(s), 50, b, 100) : ''), dot)); }))
        : el('p', { class: 'empty' }, d.empty || `Your answers will build a trail here, leaning towards ${L.label.toLowerCase()} or ${R.label}.`));
      if (focus) { this.q.setAttribute('aria-label', w.ask ? w.ask.ask : 'Recommendation'); this.q.focus({ preventScroll: true }); const t = this.q.getBoundingClientRect().top; if (t < 0 || t > innerHeight * .7) this.q.scrollIntoView({ block: 'start', behavior: still() ? 'auto' : 'smooth' }); }
    }
  });
})();
