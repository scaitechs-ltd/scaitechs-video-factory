  // <shared> written by build.py from _base.js and variety/core.py: do not edit here
  const THEMES = /*THEMES*/{};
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
