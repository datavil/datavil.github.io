// Halftone background + palette: Lilac Hatch (light) / Night Halftone (dark), with a nav toggle.
// stops: paper, light, mid, strong, ink
(() => {
  const T = [
    ['Lilac Hatch', 'hatch', 7, 45, '#f8f2fc #dcc7ee #a885d5 #6943a8 #24133f'],
    ['Night Halftone', 'dot', 5, 30, '#0b0d1a #1e2a5a #3a6be1 #8fd4fe #e6f7ff'],
  ].map(([name, shape, cell, angle, s]) => ({ name, shape, cell, angle, c: s.split(' ') }));

  const hero = document.querySelector('.hero');
  const canvas = document.createElement('canvas');
  canvas.setAttribute('aria-hidden', 'true');
  canvas.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;pointer-events:none';
  hero.prepend(canvas);

  const style = document.createElement('style');
  style.textContent = `
    .btn-primary, .btn-primary:hover, .pill-new, .library-card:hover .card-arrow { color: var(--bg) }
    .hero-desc { color: var(--ink) }
    .card-icon { --ink: #1a1a1a; --bg: #fff; --logo-python: #0161bd; --logo-accent: #ef6505 }
    .brand-mark { color: var(--logo-ink) }
    .theme-toggle { display: grid; place-items: center; width: 34px; height: 34px; border-radius: 50%; cursor: pointer;
      background: transparent; color: var(--ink); border: 1px solid var(--ink-faint); transition: border-color .2s, transform .3s }
    .theme-toggle:hover { border-color: var(--ink); transform: rotate(20deg) }
    .theme-toggle svg { width: 16px; height: 16px }`;
  document.head.append(style);

  // Smooth blob field: a diagonal ribbon plus two soft clouds, kept light behind the headline.
  const blobs = [
    [.02, .02, .22, .13, -.5, .75], [.40, .93, .34, .10, -.35, 1],
    [.60, .70, .12, .26, .6, .8], [.90, .20, .13, .34, .65, .9], [1, .95, .2, .18, 0, .5],
  ];
  const field = (u, v) => {
    u += .035 * Math.sin(v * 9 + u * 4); v += .035 * Math.sin(u * 11);
    let s = 0;
    for (const [x, y, rx, ry, a, w] of blobs) {
      const dx = u - x, dy = v - y, p = dx * Math.cos(a) + dy * Math.sin(a), q = dy * Math.cos(a) - dx * Math.sin(a);
      s += w * Math.exp(-((p / rx) ** 2 + (q / ry) ** 2));
    }
    return Math.min(1, s);
  };

  const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  const ramp = (c, t) => {
    const x = Math.min(.999, t) * 4, i = x | 0, a = rgb(c[i]), b = rgb(c[i + 1]);
    return `rgb(${a.map((n, k) => Math.round(n + (b[k] - n) * (x - i)))})`;
  };
  const bayer = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];

  function mark(g, shape, c, t, ix, iy) {
    const r = c * Math.sqrt(t);
    g.beginPath();
    if (shape === 'dot') g.arc(0, 0, r * .68, 0, 7);
    else if (shape === 'square') g.rect(-r / 2, -r / 2, r, r);
    else if (shape === 'line') g.rect(-c / 2 - .5, -c * t / 2, c + 1, c * t);
    else if (shape === 'hatch') g.rect(-c / 2 - .5, -c * t / 2, c + 1, c * t);
    else if (shape === 'plus') { const w = Math.max(1, r * .3); g.rect(-r * .6, -w / 2, r * 1.2, w); g.rect(-w / 2, -r * .6, w, r * 1.2); }
    else if (shape === 'ring') { g.arc(0, 0, r * .55, 0, 7); g.lineWidth = Math.max(.6, r * .28); g.stroke(); return; }
    else if (shape === 'diamond') { const d = r * .8; g.moveTo(0, -d); g.lineTo(d, 0); g.lineTo(0, d); g.lineTo(-d, 0); }
    else if (shape === 'triangle') { const d = r * .85; g.moveTo(0, -d); g.lineTo(d, d * .7); g.lineTo(-d, d * .7); }
    else { const s = c / 4; for (let k = 0; k < 16; k++) if (t * 16 > bayer[k]) g.rect((k % 4) * s - c / 2, (k >> 2) * s - c / 2, s, s); }
    g.fill();
  }

  let current;
  function draw() {
    const W = hero.clientWidth, H = hero.clientHeight, d = devicePixelRatio || 1;
    canvas.width = W * d; canvas.height = H * d;
    const g = canvas.getContext('2d');
    const { shape, cell, angle, c } = current;
    const a = angle * Math.PI / 180, cos = Math.cos(a), sin = Math.sin(a), R = Math.hypot(W, H) / 2;
    g.scale(d, d); g.translate(W / 2, H / 2); g.rotate(a);
    for (let y = -R, iy = 0; y < R; y += cell, iy++) for (let x = -R, ix = 0; x < R; x += cell, ix++) {
      const sx = x * cos - y * sin + W / 2, sy = x * sin + y * cos + H / 2;
      if (sx < -cell || sy < -cell || sx > W + cell || sy > H + cell) continue;
      // fade into the paper colour at the bottom edge
      const t = field(sx / W, sy / H) * Math.min(1, (H - sy) / 90 + .15);
      if (t < .04) continue;
      g.save(); g.translate(x, y);
      g.fillStyle = g.strokeStyle = ramp(c, t);
      mark(g, shape, cell, t, ix, iy);
      g.restore();
    }
  }

  function apply(i) {
    current = T[i];
    const [paper, light, mid, strong, ink] = current.c;
    const dark = i === 1, s = document.documentElement.style;
    const mix = (a, b, p) => `color-mix(in srgb, ${a} ${p}%, ${b})`;
    const vars = {
      '--bg': paper, '--ink': ink, '--ink-soft': mix(ink, paper, 70), '--ink-faint': mix(ink, paper, 30),
      '--rule': mix(ink, paper, 18), '--bg-card': dark ? '#141830' : mix('#fff', paper, 70),
      '--accent': strong,
      '--s0': paper, '--s1': light, '--s2': mid, '--s3': strong, '--s4': ink,
      // brand colours stay fixed; dark themes use the dark-logo variant
      '--logo-ink': dark ? '#f7f5f0' : '#1a1a1a', '--logo-python': dark ? '#047df1' : '#0161bd', '--logo-accent': dark ? '#ff772f' : '#ef6505',
    };
    for (const k in vars) s.setProperty(k, vars[k]);
    s.colorScheme = dark ? 'dark' : 'light';
    const meta = document.querySelector('meta[name=theme-color]');
    if (meta) meta.content = paper;
    draw();
  }
  new ResizeObserver(() => current && draw()).observe(hero);
  // light → Lilac Hatch, dark → Night Halftone. Follows the system setting
  // until the visitor uses the toggle; their choice is then remembered.
  const mq = matchMedia('(prefers-color-scheme: dark)');
  const KEY = 'datavil-theme';
  const saved = () => { try { return localStorage.getItem(KEY); } catch { return null; } };
  const isDark = () => (saved() || (mq.matches ? 'dark' : 'light')) === 'dark';

  const SUN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';
  const MOON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.5 14.5A8.5 8.5 0 1 1 9.5 3.5a7 7 0 0 0 11 11z"/></svg>';
  const btn = document.createElement('button');
  btn.type = 'button';
  btn.className = 'theme-toggle';
  const links = document.querySelector('.nav-links');
  if (links) links.insertBefore(btn, links.querySelector('.btn'));

  function sync() {
    const dark = isDark();
    apply(dark ? 1 : 0);
    btn.innerHTML = dark ? SUN : MOON;
    btn.setAttribute('aria-label', dark ? 'Switch to light theme' : 'Switch to dark theme');
    btn.title = btn.getAttribute('aria-label');
  }
  btn.addEventListener('click', () => {
    try { localStorage.setItem(KEY, isDark() ? 'light' : 'dark'); } catch {}
    sync();
  });
  mq.addEventListener('change', () => { if (!saved()) sync(); });
  sync();
})();
