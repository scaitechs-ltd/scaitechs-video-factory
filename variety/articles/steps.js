/* Step player: <sc-steps>. Replays a sequence on one stage that keeps its state; play, pause, step or scrub.
   The picture is a pure function of time, so the slider can stop anywhere. With reduced motion it shows finished steps only.
   JSON: {title, intro, theme, invented, cols, places:[{id,label,at:[col,row],state,count,tone}], links:[[from,to]], clock:'text at the start',
          steps:[{title,text,seconds,clock,move:{from,to,label},set:{place id:{state,count,tone}}}]}   tone: good, warn or plain; count draws that many small blocks */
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
  customElements.get('sc-steps') || customElements.define('sc-steps', class extends Part {
    get css() { return `
      .body{margin-top:16px;display:grid;gap:18px}
      .stage{position:relative;display:grid;gap:52px 30px;background:var(--panel);border:1.5px solid var(--line);padding:16px 12px;align-content:center}
      .stage>svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}.stage path{fill:none;stroke:var(--line);stroke-width:2}.stage path.on{stroke:var(--accent);stroke-width:4}
      .place{position:relative;z-index:1;min-height:88px;padding:10px;background:var(--ground);border:2px solid var(--line);border-radius:4px;font-size:14px;line-height:1.25}
      .place b{display:block;font-size:14px}.place .st{display:block;margin-top:4px;color:var(--dim)}
      .place.warn{border-color:var(--warn)}.place.warn .st{color:var(--warn);font-weight:600}.place.good{border-color:var(--good)}.place.good .st{color:var(--good);font-weight:600}
      .place.live{border-color:var(--accent);background:var(--tint)}
      .blocks{display:flex;flex-wrap:wrap;gap:5px;margin-top:8px;min-height:19px}.blocks i{width:19px;height:19px;border-radius:3px;background:var(--accent)}
      .clock{align-self:center;font-size:17px;font-weight:700;color:var(--accent);line-height:1.25}
      .tok[hidden]{display:none}.tok{position:absolute;z-index:3;left:0;top:0;background:var(--pop);color:#16202c;font-weight:700;font-size:13px;line-height:1.2;padding:6px 10px;border-radius:14px;white-space:nowrap;pointer-events:none;transition:opacity .25s;border:1.5px solid #16202c}
      .now{min-height:172px}.now h4{font-size:19px;line-height:1.3}.now p{margin-top:6px}.now .c{color:var(--dim);font-size:15px;margin:0}
      .ctl{display:flex;gap:8px;align-items:center;flex-wrap:wrap}.ctl .btn{min-width:86px;text-align:center}
      input{width:100%;margin:14px 0 0;height:28px;accent-color:var(--accent);cursor:pointer;display:block}
      .ticks{display:flex}.ticks button{flex:1;min-width:0;text-align:center;font-size:14px;font-weight:600;color:var(--dim);border-top:4px solid var(--line);margin-right:3px;min-height:40px}.ticks button.past{border-color:var(--accent)}.ticks [aria-current]{color:var(--onaccent);background:var(--accent);border-color:var(--accent)}
      @container (min-width:640px){.stage{padding:28px;gap:60px 90px}.place{font-size:15.5px;padding:14px;min-height:122px}.place b{font-size:16px}.tok{font-size:15px}.blocks i{width:28px;height:28px}}
      @container (min-width:860px){.body{grid-template-columns:minmax(0,1.5fr) minmax(300px,1fr);gap:32px;align-items:center}.now h4{font-size:23px}.now{min-height:220px}}`; }
    check(d) {
      const id = new Set(d.places.map(p => p.id)); need(d.steps.length > 1, 'needs at least two steps');
      for (const s of d.steps) { if (s.move) need(id.has(s.move.from) && id.has(s.move.to), `unknown place in the move of "${s.title}"`); for (const k in s.set || {}) need(id.has(k), `unknown place ${k}`); }
    }
    build(app, d) {
      this.d = d; this.t = 0; this.seen = -1; this.len = d.steps.map(s => s.seconds || 5); this.on = false;
      // state after each step, worked out once
      let st = Object.fromEntries(d.places.map(p => [p.id, { state: p.state, count: p.count, tone: p.tone }])), clock = d.clock || ''; this.states = [{ st, clock }];
      for (const s of d.steps) { st = { ...st }; for (const k in s.set || {}) st[k] = { ...st[k], ...s.set[k] }; clock = s.clock || clock; this.states.push({ st, clock }); }
      this.lines = svg('svg', { 'aria-hidden': 'true' }); this.stage = el('div', { class: 'stage', 'aria-hidden': 'true' }, this.lines); this.stage.style.gridTemplateColumns = `repeat(${d.cols || 2},minmax(0,1fr))`;
      this.node = {}; for (const p of d.places) { const n = this.node[p.id] = { st: el('span', { class: 'st' }), bl: p.count == null ? null : el('div', { class: 'blocks' }) }; n.n = el('div', { class: 'place' }, el('b', {}, p.label), n.bl || '', n.st); n.n.style.gridArea = `${p.at[1]}/${p.at[0]}`; this.stage.append(n.n); }
      if (d.clock) { this.clock = el('div', { class: 'clock' }); this.clock.style.gridArea = `${d.clock_at[1]}/${d.clock_at[0]}`; this.stage.append(this.clock); }
      this.tok = el('div', { class: 'tok' }); this.stage.append(this.tok);
      this.now = el('div', { class: 'now', 'aria-live': 'polite' });
      this.play = el('button', { type: 'button', class: 'btn main', on: { click: () => this.toggle() } }, 'Play');
      this.prev = el('button', { type: 'button', class: 'btn', on: { click: () => this.nudge(-1) } }, 'Back'); this.next = el('button', { type: 'button', class: 'btn', on: { click: () => this.nudge(1) } }, 'Next');
      this.bar = el('input', { type: 'range', min: 0, max: d.steps.length * 100, step: 1, value: 0, 'aria-label': 'Position in the sequence', on: { input: () => { this.pause(); this.t = this.bar.value / 100; this.draw(); }, keydown: e => { const k = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[e.key]; if (k) { e.preventDefault(); this.nudge(k); } } } });
      this.ticks = d.steps.map((s, i) => el('button', { type: 'button', 'aria-label': `Step ${i + 1}: ${s.title}`, on: { click: () => this.go(i) } }, String(i + 1)));
      app.append(el('h3', {}, d.title), d.intro ? el('p', { class: 'intro' }, d.intro) : '', el('div', { class: 'body' }, this.stage, el('div', {}, this.now, el('div', { class: 'ctl' }, this.play, this.prev, this.next), this.bar, el('div', { class: 'ticks' }, this.ticks))));
    }
    at() { return Math.min(this.d.steps.length - 1, Math.max(0, Math.ceil(this.t - 1e-6) - 1)); }
    toggle() { if (this.on) return this.pause(); if (this.t >= this.d.steps.length) this.t = 0; this.move(this.d.steps.length); }
    pause() { this.on = false; cancelAnimationFrame(this.raf); this.play.textContent = 'Play'; }
    stop() { cancelAnimationFrame(this.raf); this.on = false; }
    nudge(k) { this.go(this.t === 0 ? 0 : this.at() + k); }
    // plays one step and stops on its finished picture
    go(i) { if (i < 0 || i >= this.d.steps.length) return; this.pause(); if (still()) { this.t = i + 1; return this.draw(); } this.t = i + .001; this.move(i + 1, true); }
    move(end, single) {
      this.on = !single; this.play.textContent = single ? 'Play' : 'Pause'; let last = performance.now();
      const f = n => { const i = Math.min(this.d.steps.length - 1, Math.floor(this.t)); this.t = Math.min(end, this.t + Math.max(0, n - last) / 1000 / (single ? 2.4 : this.len[i])); last = n; this.draw(); if (this.t < end) this.raf = requestAnimationFrame(f); else this.pause(); };
      this.raf = requestAnimationFrame(f);
    }
    draw() {
      const d = this.d, i = this.at(), p = still() ? 1 : Math.max(0, Math.min(1, this.t - i)), s = d.steps[i], zero = this.t === 0, m = zero ? null : s.move, k = Math.max(0, Math.min(1, (p - .06) / .44)), e = k < .5 ? 2 * k * k : 1 - 2 * (1 - k) ** 2, { st, clock } = this.states[zero ? 0 : (m ? k >= 1 : p > .15) ? i + 1 : i];
      for (const q of d.places) {
        const n = this.node[q.id], v = st[q.id]; n.n.className = `place ${v.tone || ''}${m && (q.id === m.from || q.id === m.to) ? ' live' : ''}`; if (n.st.textContent !== house(v.state || '')) n.st.textContent = house(v.state || '');
        if (n.bl) { while (n.bl.children.length < v.count) n.bl.append(el('i')); while (n.bl.children.length > v.count) n.bl.lastChild.remove(); }
      }
      if (this.clock) this.clock.textContent = clock;
      const at = id => box(this.node[id].n, this.stage), b = this.stage.clientLeft, sh = r => ({ ...r, x: r.x - b, y: r.y - b });
      this.lines.replaceChildren(...(d.links || []).map(l => svg('path', { d: link(sh(at(l[0])), sh(at(l[1]))).d })), ...(m ? [svg('path', { class: 'on', d: link(sh(at(m.from)), sh(at(m.to))).d })] : []));
      this.tok.hidden = !m; this.tok.style.opacity = k >= 1 ? 0 : 1;
      if (m) { this.tok.textContent = house(m.label); const w = this.tok.offsetWidth, h = this.tok.offsetHeight, c = link(sh(at(m.from)), sh(at(m.to))).at(.1 + .8 * e), x = Math.max(4, Math.min(this.stage.clientWidth - w - 4, c[0] - w / 2)); this.tok.style.transform = `translate(${x}px,${c[1] - h / 2}px)`; }
      if (this.seen !== (zero ? -2 : i)) {
        this.seen = zero ? -2 : i; this.now.replaceChildren(el('p', { class: 'c' }, zero ? `${d.steps.length} steps` : `Step ${i + 1} of ${d.steps.length}`), el('h4', {}, zero ? d.ready || 'Ready to play' : s.title), el('p', {}, zero ? d.ready_text || 'Press Play, or move through the steps one at a time.' : s.text));
        this.ticks.forEach((n, j) => { n.classList.toggle('past', !zero && j < i); if (!zero && j === i) n.setAttribute('aria-current', 'step'); else n.removeAttribute('aria-current'); });
      }
      this.prev.disabled = zero || i === 0; this.next.disabled = !zero && i === d.steps.length - 1 && this.t >= d.steps.length;
      this.bar.value = this.t * 100; this.bar.setAttribute('aria-valuetext', zero ? 'Start' : `Step ${i + 1} of ${d.steps.length}: ${s.title}`);
    }
    resize() { this.draw(); }
  });
})();
