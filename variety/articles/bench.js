/* Before and after bench: <sc-bench>. Two versions of one flow on the same board, with a divider to drag; changed parts carry numbers.
   The flow runs left to right when there is room and top to bottom on a phone; the divider always cuts across the flow, so labels stay whole.
   JSON: {title, intro, theme, invented, steps, lanes, start, before:{label,count,nodes,links}, after:{...}, changes:[{title,before,after,parts:[node id]}]}
   node: {id,at:[step,lane],span:[steps,lanes],kind:'start|stop|test|task|data',text}   link: [from,to,'no'] ('no' = rejected or negative line) */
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
  customElements.get('sc-bench') || customElements.define('sc-bench', class extends Part {
    get css() { return `
      .names{display:flex;justify-content:space-between;gap:16px;margin-top:16px;font-size:15px}.names b{display:block;font-size:17px}.names div:last-child{text-align:right}.names div:last-child b{color:var(--accent)}
      .board{position:relative;margin-top:8px;border:1.5px solid var(--line);overflow:clip;overflow-clip-margin:24px}
      .side{position:absolute;inset:0;background:var(--ground)}.side.after{background:var(--panel)}
      .side svg{position:absolute;inset:0;width:100%;height:100%}.side path{fill:none;stroke:var(--dim);stroke-width:1.75}.side polygon{fill:var(--dim)}
      .side.after path{stroke:var(--accent)}.side.after polygon{fill:var(--accent)}
      .side .no path{stroke:var(--warn);stroke-dasharray:5 4}.side .no polygon{fill:var(--warn)}
      .n{position:absolute;display:flex;align-items:center;justify-content:center;text-align:center;font-size:13px;line-height:1.18;padding:2px;background:var(--panel);border:1.5px solid var(--dim);color:var(--ink);border-radius:3px}
      .after .n{border-color:var(--accent)}
      .n.start,.n.stop{border-radius:24px}.n.start{background:var(--ink);color:var(--panel);border-color:var(--ink)}
      .n.test{border-style:double;border-width:3px;border-radius:12px;padding:0}.n.data{background:var(--accent);color:var(--onaccent);font-weight:600;font-size:14px}
      .n.mark{border-color:var(--warn)}.after .n.mark{border-color:var(--accent);background:var(--tint)}.after .n.data.mark{background:var(--accent)}
      .n.now{outline:4px solid var(--pop);outline-offset:1px}
      .n i{position:absolute;right:-8px;top:-9px;min-width:20px;height:20px;border-radius:10px;background:var(--warn);color:var(--panel);font:700 12px/20px inherit;font-style:normal;font-size:12px;line-height:20px}.after .n i{background:var(--accent);color:var(--onaccent)}
      .cut{position:absolute;z-index:3;touch-action:none;cursor:ew-resize;width:44px;margin-left:-22px;top:0;bottom:0}
      .cut::before{content:"";position:absolute;left:20px;width:4px;top:0;bottom:0;background:var(--ink)}
      .cut::after{content:"\\25C2\\2009\\25B8";position:absolute;left:0;bottom:-18px;width:44px;height:36px;line-height:36px;text-align:center;background:var(--ink);color:var(--panel);border-radius:18px;font-size:18px}
      .down .cut{cursor:ns-resize;width:auto;height:44px;margin:-22px 0 0;left:0;right:0;bottom:auto}
      .down .cut::before{left:0;right:0;width:auto;top:20px;bottom:auto;height:4px}.down .cut::after{content:"\\25B4\\2009\\25BE";left:auto;right:-10px;top:4px;bottom:auto}
      .cut:focus-visible{outline:none;box-shadow:none}.cut:focus-visible::after{outline:3px solid var(--pop);outline-offset:2px}
      .bar{display:flex;flex-wrap:wrap;gap:8px;margin-top:28px}.down+.bar{margin-top:12px}
      .list{margin-top:20px;display:grid;gap:0 32px}
      .list button{width:100%;padding:12px 0;border-top:1.5px solid var(--line);display:grid;grid-template-columns:28px minmax(0,1fr);height:100%;align-content:start}
      .list .k{width:20px;height:20px;border-radius:10px;background:var(--accent);color:var(--onaccent);font-size:12px;font-weight:700;line-height:20px;text-align:center;margin-top:2px}
      .list b{font-size:16px}.list span span{display:block;font-size:15px;color:var(--dim);margin-top:2px}.list button:hover b{color:var(--accent)}.list [aria-pressed=true]{border-top-color:var(--accent)}.list [aria-pressed=true] b{color:var(--accent)}
      @container (min-width:640px){.list{grid-template-columns:repeat(auto-fit,minmax(220px,1fr))}}`; }
    check(d) {
      for (const s of ['before', 'after']) { const id = new Set(d[s].nodes.map(n => n.id)); for (const l of d[s].links) need(id.has(l[0]) && id.has(l[1]), `${s}: unknown node in link ${l[0]} to ${l[1]}`); for (const n of d[s].nodes) need(n.at[0] <= d.steps && n.at[1] <= d.lanes, `${s}: ${n.id} is off the board`); }
      need(d.changes.length, 'needs at least one change');
    }
    build(app, d) {
      this.d = d; this.cutAt = (d.start || Math.round(d.steps / 2)) / d.steps; this.now = -1;
      this.sides = ['before', 'after'].map(s => el('div', { class: 'side ' + s, 'aria-hidden': 'true' }));
      this.cut = el('div', { class: 'cut', role: 'slider', tabindex: '0', 'aria-label': `Divider between ${d.before.label} and ${d.after.label}`, 'aria-valuemin': 0, 'aria-valuemax': 100, on: {
        keydown: e => { const k = { ArrowRight: .05, ArrowDown: .05, ArrowLeft: -.05, ArrowUp: -.05, PageDown: .2, PageUp: -.2 }[e.key]; const to = e.key === 'Home' ? 0 : e.key === 'End' ? 1 : k ? this.cutAt + k : null; if (to !== null) { e.preventDefault(); this.halt(); this.set(to); } },
        pointerdown: e => { this.halt(); this.cut.setPointerCapture(e.pointerId); this.drag = true; }, pointermove: e => { if (!this.drag) return; const r = this.board.getBoundingClientRect(); this.set(this.down ? (e.clientY - r.top) / r.height : (e.clientX - r.left) / r.width); }, pointerup: () => { this.drag = false; }, pointercancel: () => { this.drag = false; } } });
      this.board = el('div', { class: 'board' }, this.sides, this.cut);
      const name = s => el('div', {}, el('b', {}, d[s].label), d[s].count || '');
      this.rows = d.changes.map((c, i) => el('button', { type: 'button', 'aria-pressed': 'false', on: { click: () => this.go(i) } }, el('span', { class: 'k' }, String(i + 1)), el('span', {}, el('b', {}, c.title), el('span', {}, 'Before: ' + c.before), el('span', {}, 'After: ' + c.after))));
      app.append(el('h3', {}, d.title), d.intro ? el('p', { class: 'intro' }, d.intro) : '', el('div', { class: 'names' }, name('before'), name('after')), this.board,
        el('div', { class: 'bar' }, el('button', { type: 'button', class: 'btn', on: { click: () => { this.mark(-1); this.sweep(this.cutAt, 1); } } }, `Show all of ${d.before.label.toLowerCase()}`), el('button', { type: 'button', class: 'btn', on: { click: () => { this.mark(-1); this.sweep(this.cutAt, 0); } } }, `Show all of ${d.after.label.toLowerCase()}`)), el('div', { class: 'list' }, this.rows));
    }
    lay() {
      const W = this.board.clientWidth, d = this.d, down = this.down = W < 760, pad = 10, a = down ? 66 : (W - pad * 2) / d.steps, b = down ? (W - pad * 2) / d.lanes : 104, gA = down ? 22 : 12, gB = down ? 12 : 44;
      this.board.classList.toggle('down', down); this.board.style.height = (down ? d.steps * a : d.lanes * b) + pad * 2 + 'px'; this.cut.setAttribute('aria-orientation', down ? 'vertical' : 'horizontal');
      this.cell = { pad, a };
      this.sides.forEach((side, i) => {
        const v = i ? d.after : d.before, at = {};
        const nodes = v.nodes.map(n => {
          const s = n.span || [1, 1], A = pad + (n.at[0] - 1) * a + gA / 2, LA = s[0] * a - gA, B = pad + (n.at[1] - 1) * b + gB / 2, LB = s[1] * b - gB, r = at[n.id] = down ? { x: B, y: A, w: LB, h: LA } : { x: A, y: B, w: LA, h: LB };
          const k = d.changes.findIndex(c => c.parts.includes(n.id)), e = el('div', { class: `n ${n.kind}${k >= 0 ? ' mark' : ''}${k >= 0 && k === this.now ? ' now' : ''}` }, n.text, k >= 0 ? el('i', {}, String(k + 1)) : '');
          e.dataset.k = k; Object.assign(e.style, { left: r.x + 'px', top: r.y + 'px', width: r.w + 'px', height: r.h + 'px' }); return e;
        });
        side.replaceChildren(svg('svg', {}, v.links.map(l => { const k = link(at[l[0]], at[l[1]], 0, 2); return svg('g', { class: l[2] === 'no' ? 'no' : '' }, svg('path', { d: k.d }), svg('polygon', { points: k.head })); })), ...nodes);
      });
      this.set(this.cutAt);
    }
    set(p) {
      p = this.cutAt = Math.max(0, Math.min(1, p)); const q = (p * 100).toFixed(2), r = ((1 - p) * 100).toFixed(2);
      this.sides[0].style.clipPath = this.down ? `inset(0 0 ${r}% 0)` : `inset(0 ${r}% 0 0)`; this.sides[1].style.clipPath = this.down ? `inset(${q}% 0 0 0)` : `inset(0 0 0 ${q}%)`;
      this.cut.style.left = this.down ? '' : q + '%'; this.cut.style.top = this.down ? q + '%' : '';
      this.cut.setAttribute('aria-valuenow', Math.round(p * 100)); this.cut.setAttribute('aria-valuetext', `${Math.round(p * 100)} per cent of the board shows ${this.d.before.label.toLowerCase()}`);
    }
    mark(i) { this.now = i; this.rows.forEach((r, k) => r.setAttribute('aria-pressed', String(k === i))); this.sides.forEach(s => s.querySelectorAll('.n').forEach(n => n.classList.toggle('now', i >= 0 && +n.dataset.k === i))); }
    halt() { cancelAnimationFrame(this.raf); }
    stop() { this.halt(); }
    sweep(from, to) { this.halt(); if (still()) return this.set(to); const t0 = performance.now(), ms = 350 + 900 * Math.abs(to - from), f = t => { const p = Math.max(0, Math.min(1, (t - t0) / ms)); this.set(from + (to - from) * (p < .5 ? 2 * p * p : 1 - 2 * (1 - p) ** 2)); if (p < 1) this.raf = requestAnimationFrame(f); }; this.raf = requestAnimationFrame(f); }
    // shows a change by sweeping the divider back across its parts: first the old version, then the new one
    go(i) {
      this.mark(i);
      const ids = this.d.changes[i].parts, st = [...this.d.before.nodes, ...this.d.after.nodes].filter(n => ids.includes(n.id)), lo = Math.min(...st.map(n => n.at[0])) - 1, hi = Math.max(...st.map(n => n.at[0] + (n.span || [1])[0] - 1));
      const r = this.board.getBoundingClientRect(); if (r.top < 0 || r.top > innerHeight * .5) this.board.scrollIntoView({ block: 'nearest', behavior: still() ? 'auto' : 'smooth' });
      this.sweep(hi / this.d.steps, lo / this.d.steps);
    }
    resize() { const w = this.board.clientWidth; if (w !== this.w_) { this.w_ = w; this.lay(); } }
  });
})();
