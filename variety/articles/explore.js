/* Explorable diagram: <sc-explore>. Click a part: it opens, and the lines show what leads to it and what it affects.
   JSON: {title, intro, theme, invented, cols, parts:[{id,label,at:[col,row],what,inside:[text],
          fails:{when,path:[[from,to,'what happens there']]}}], links:[{from,to,label,via:'left|right'}]}   via = run beside the part in between */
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
  customElements.get('sc-explore') || customElements.define('sc-explore', class extends Part {
    get css() { return `
      .body{margin-top:16px;display:grid;gap:16px}
      .map{position:relative;display:grid;gap:28px 14px}
      .map>svg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible}
      .map path{fill:none;stroke:var(--line);stroke-width:2}.map polygon{fill:var(--line)}
      .map g.in path,.map g.out path{stroke:var(--accent);stroke-width:3}.map g.in path{stroke-dasharray:3 6}.map g.in polygon,.map g.out polygon{fill:var(--accent)}
      .map g.bad path{stroke:var(--warn);stroke-width:4;stroke-dasharray:1;stroke-dashoffset:0;animation:run .55s both}.map g.bad polygon{fill:var(--warn);animation:show .1s both}
      @keyframes run{from{stroke-dashoffset:1}}@keyframes show{from{opacity:0}}
      .part{position:relative;z-index:1;min-height:62px;padding:8px 5px;background:var(--panel);border:1.5px solid var(--line);border-radius:4px;font-size:13px;line-height:1.25;font-weight:600;display:flex;flex-direction:column;justify-content:center;transition:background-color .2s,border-color .2s;hyphens:auto}
      .part:hover{border-color:var(--accent)}
      .part.near{border-color:var(--accent);background:var(--tint)}
      .part.hit{border-color:var(--warn);border-width:2.5px}
      .part[aria-expanded=true]{background:var(--accent);border-color:var(--accent);color:var(--onaccent)}
      .part .fx{display:none;font-weight:400;color:var(--warn);margin-top:4px;font-size:14px}
      .open{position:relative;z-index:2;background:var(--panel);border:2px solid var(--accent);border-radius:4px;padding:14px;grid-column:1/-1}
      .open h4{font-size:18px;line-height:1.3}
      .open h4+*{margin-top:8px}
      .tabs{display:flex;flex-wrap:wrap;gap:0 20px;margin-bottom:10px}.tabs button{font-size:15px;font-weight:600;color:var(--dim);border-bottom:3px solid transparent}.tabs [aria-pressed=true]{color:var(--accent);border-color:var(--accent)}
      .open.bad .tabs [aria-pressed=true]{color:var(--warn);border-color:var(--warn)}
      .in li{padding:5px 0;border-bottom:1px solid var(--line);font-size:15px}.in li:last-child{border:0}
      .flow{margin-top:12px;font-size:15px}.flow b{color:var(--accent)}.open.bad .flow b{color:var(--warn)}.flow li{margin-top:6px}
      .hint{color:var(--dim);font-size:15px}
      @container (min-width:640px){.part{font-size:16px;padding:12px;min-height:92px}.map{gap:44px 40px}}
      @container (min-width:860px){.body{grid-template-columns:minmax(0,1.55fr) minmax(300px,1fr);gap:32px}.part{min-height:104px}.part.hit .fx{display:block}.open{align-self:start;grid-column:auto}.hint{border-top:2px solid var(--accent);padding-top:12px;align-self:start}}`; }
    check(d) {
      const id = new Set(d.parts.map(p => p.id)); need(d.parts.length > 1 && id.size === d.parts.length, 'parts need unique ids');
      for (const l of d.links) need(id.has(l.from) && id.has(l.to), `unknown part in link ${l.from} to ${l.to}`);
      for (const p of d.parts) for (const s of (p.fails ? p.fails.path : [])) need(id.has(s[0]) && id.has(s[1]), `unknown part in the path of ${p.id}`);
    }
    build(app, d) {
      this.sel = null; this.wrong = false; this.d = d;
      const parts = this.parts = [...d.parts].sort((a, b) => a.at[1] - b.at[1] || a.at[0] - b.at[0]), cols = d.cols || Math.max(...parts.map(p => p.at[0]));
      this.name = Object.fromEntries(parts.map(p => [p.id, p.label]));
      this.lines = svg('svg', { 'aria-hidden': 'true' }); this.map = el('div', { class: 'map' }, this.lines); this.map.style.gridTemplateColumns = `repeat(${cols},minmax(0,1fr))`;
      this.node = {};
      parts.forEach(p => { const b = this.node[p.id] = el('button', { class: 'part', type: 'button', 'aria-expanded': 'false', on: { click: () => this.pick(p.id), keydown: e => this.key(e, p) } }, p.label, el('span', { class: 'fx' })); b.style.gridColumn = p.at[0]; this.map.append(b); });
      this.hint = el('p', { class: 'hint' }, d.hint || 'Choose a part to open it. Arrow keys move between parts.');
      this.body = el('div', { class: 'body' }, this.map, this.hint);
      app.append(el('h3', {}, d.title), d.intro ? el('p', { class: 'intro' }, d.intro) : '', this.body);
      this.place();
    }
    key(e, p) {
      const v = { ArrowRight: [1, 0], ArrowLeft: [-1, 0], ArrowDown: [0, 1], ArrowUp: [0, -1] }[e.key];
      if (e.key === 'Escape' && this.sel) { this.pick(this.sel); return; }
      if (!v) return; e.preventDefault();
      const best = this.parts.map(q => { const x = q.at[0] - p.at[0], y = q.at[1] - p.at[1], along = x * v[0] + y * v[1]; return [along > 0 ? along + 3 * Math.abs(x * v[1] + y * v[0]) : 99, q]; }).sort((a, b) => a[0] - b[0])[0];
      if (best[0] < 99) this.node[best[1].id].focus();
    }
    pick(id) { const was = this.sel; this.sel = was === id ? null : id; this.wrong = false; this.show(); if (!this.sel) this.node[was].focus(); }
    show() {
      const p = this.parts.find(q => q.id === this.sel), { links } = this.d; this.panel && this.panel.remove(); this.panel = null; this.hint.hidden = !!p;
      const near = p ? links.filter(l => l.from === p.id || l.to === p.id) : [], path = p && this.wrong ? p.fails.path : [];
      for (const q of this.parts) {
        const n = this.node[q.id], h = path.find(s => s[1] === q.id); n.setAttribute('aria-expanded', String(q === p));
        n.classList.toggle('near', !this.wrong && q !== p && near.some(l => l.from === q.id || l.to === q.id)); n.classList.toggle('hit', !!h && q !== p); n.querySelector('.fx').textContent = h ? h[2] : '';
      }
      if (p) {
        const say = (t, l, k) => l.length ? el('li', {}, el('b', {}, t), ' ', l.map(x => x.label ? `${this.name[x[k]]} (${x.label})` : this.name[x[k]]).join(', ')) : '';
        const tab = (t, w) => el('button', { type: 'button', 'aria-pressed': String(this.wrong === w), on: { click: () => { this.wrong = w; this.show(); this.panel.querySelector('[aria-pressed=true]').focus(); } } }, t);
        this.panel = el('div', { class: 'open' + (this.wrong ? ' bad' : ''), role: 'region', 'aria-label': p.label, on: { keydown: e => { if (e.key === 'Escape') { e.stopPropagation(); this.pick(p.id); } } } },
          p.fails ? el('div', { class: 'tabs' }, tab('When it works', false), tab('When it fails', true)) : '',
          el('h4', {}, p.label),
          this.wrong ? [el('p', {}, p.fails.when), el('ol', { class: 'flow' }, path.map(s => el('li', {}, el('b', {}, this.name[s[1]] + ': '), s[2])))]
            : [el('p', {}, p.what), p.inside ? el('ul', { class: 'in' }, p.inside.map(t => el('li', {}, t))) : '',
              el('ul', { class: 'flow' }, say('Dashed lines lead here from', near.filter(l => l.to === p.id), 'from'), say('Solid lines go on to', near.filter(l => l.from === p.id), 'to'))]);
      }
      this.place();
    }
    // phone: the open part sits under its own row; wide: beside the diagram
    place() {
      const wide = this.body.clientWidth >= 810, p = this.parts.find(q => q.id === this.sel), r = p && !wide ? p.at[1] : 99;
      for (const q of this.parts) this.node[q.id].style.gridRow = q.at[1] + (q.at[1] > r ? 1 : 0);
      if (this.panel) { this.panel.style.gridRow = wide ? '' : r + 1; if (wide) { if (this.panel.parentNode !== this.body) this.body.append(this.panel); } else if (this.panel.parentNode !== this.map) this.node[p.id].after(this.panel); }
      this.draw();
    }
    draw() {
      const at = id => box(this.node[id], this.map), p = this.parts.find(q => q.id === this.sel), path = p && this.wrong ? p.fails.path : [], side = (a, b) => { const l = this.d.links.find(k => k.from === a && k.to === b) || this.d.links.find(k => k.from === b && k.to === a); return l && l.via; },
        elbow = (a, b, left) => { const s = left ? -1 : 1, e = r => left ? r.x : r.x + r.w, x = e(a) + s * parseFloat(getComputedStyle(this.map).columnGap) / 2, up = b.y < a.y, y1 = a.y + a.h * (up ? .22 : .78), y2 = b.y + b.h * (up ? .78 : .22), X = e(b) + s; return { d: `M${e(a)} ${y1}H${x}V${y2}H${X}`, head: `${X + s * 7},${y2 - 4} ${X},${y2} ${X + s * 7},${y2 + 4}` }; };
      const line = (a, b, c, i = 0) => { const v = side(a, b), k = v ? elbow(at(a), at(b), v === 'left') : link(at(a), at(b), 0, this.body.clientWidth < 590 ? 2 : 5), q = svg('path', c === 'bad' ? { d: k.d, pathLength: 1 } : { d: k.d }), h = svg('polygon', { points: k.head }); if (c === 'bad') { q.style.animationDelay = `${i * .55}s`; h.style.animationDelay = `${i * .55 + .45}s`; } return svg('g', { class: c }, q, h); };
      const rest = this.d.links.filter(l => !path.some(s => (s[0] === l.from && s[1] === l.to) || (s[1] === l.from && s[0] === l.to)));
      this.lines.replaceChildren(...rest.map(l => line(l.from, l.to, this.wrong || !p ? '' : l.to === p.id ? 'in' : l.from === p.id ? 'out' : '')).sort((a, b) => a.getAttribute('class').length - b.getAttribute('class').length), ...path.map((s, i) => line(s[0], s[1], 'bad', i)));
    }
    resize() { const w = this.body.clientWidth; if (w !== this.w_) { this.w_ = w; this.place(); } else this.draw(); }
  });
})();
