// A teaching illustration adapted from the Kerr study. The amount of precession
// is exaggerated. This is a Kepler ellipse with advancing apsides, drawn to no physical scale.
(() => {
  const canvas = document.getElementById('orbit'),
    ctx = canvas.getContext('2d');
  const layer = document.createElement('canvas'),
    g = layer.getContext('2d');
  const run = document.getElementById('motion'),
    reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const TAU = Math.PI * 2,
    W = 554,
    H = W,
    cx = W / 2,
    cy = H / 2,
    ecc = 0.536,
    radius = 158,
    direction = 2.26;
  let small = false,
    paused = reduce.matches,
    visible = false,
    t = 4.48,
    prev,
    frame = 0,
    seed = 329;
  const rand = () => (seed = (Math.imul(1664525, seed) + 1013904223) >>> 0) / 4294967296;
  const pos = (phase) => {
    const lap = Math.floor(phase),
      mean = TAU * (phase - lap);
    let E = mean;
    for (let k = 0; k < 7; k++) E -= (E - ecc * Math.sin(E) - mean) / (1 - ecc * Math.cos(E));
    let angle = Math.atan2(Math.sqrt(1 - ecc * ecc) * Math.sin(E), Math.cos(E) - ecc);
    if (angle < 0) angle += TAU;
    const a = (angle + TAU * lap) * (13 / 12) + direction;
    const r = radius * (1 - ecc * Math.cos(E));
    return [cx + r * Math.cos(a), cy - r * Math.sin(a)];
  };
  function disc(c, x, y, r, color) {
    c.beginPath();
    c.arc(x, y, r, 0, TAU);
    c.fillStyle = color;
    c.fill();
  }
  function glow(c, x, y, r, colors) {
    const grad = c.createRadialGradient(x, y, 0, x, y, r);
    colors.forEach(([stop, col]) => grad.addColorStop(stop, col));
    disc(c, x, y, r, grad);
  }
  function stroke(c, color, width) {
    c.strokeStyle = color;
    c.lineWidth = width;
    c.stroke();
  }
  function path(c, start, end, segments, color, width) {
    c.beginPath();
    for (let j = 0; j <= segments; j++) {
      const xy = pos(start + ((end - start) * j) / segments);
      if (j) c.lineTo(...xy);
      else c.moveTo(...xy);
    }
    stroke(c, color, width);
  }
  function shadow() {
    // Thin orbit-scale lines surround an illustrative black hole silhouette.
    g.save();
    g.translate(cx, cy);
    g.rotate(-0.28);
    glow(g, 0, 0, 107, [
      [0, '#ffca8e66'],
      [0.37, '#e8864940'],
      [0.65, '#f4955020'],
      [1, '#d99d6300'],
    ]);
    g.save();
    g.scale(1, 0.27);
    glow(g, 0, 0, 94, [
      [0, '#fcdeae'],
      [0.54, '#ffc17c9e'],
      [0.8, '#ee924c23'],
      [1, '#ffcd8c00'],
    ]);
    for (let j = 0; j < 170; j++) {
      const a = rand() * TAU;
      g.beginPath();
      g.arc(0, 0, 35 + rand() * 41, a, a + rand() * 1.8);
      stroke(g, 'rgba(255,210,153,' + rand() * 0.42 + ')', 0.25 + rand() * 0.8);
    }
    g.restore();
    glow(g, 0, 0, 55, [
      [0, '#070a0d'],
      [0.63, '#040608'],
      [0.66, '#ffedca'],
      [0.72, '#f9af6bcc'],
      [1, '#e88c4600'],
    ]);
    for (let j = 0; j < 240; j++) {
      let a = rand() * TAU;
      g.beginPath();
      g.arc(0, 0, 36 + rand() ** 2 * 16, a, a + rand() * 1.1);
      stroke(g, 'rgba(255,206,140,' + rand() * 0.2 + ')', 0.22 + rand() * 0.42);
    }
    g.beginPath();
    g.arc(0, 0, 36, 0, TAU);
    stroke(g, '#ffefce', 1.5);
    disc(g, 0, 0, 35, '#04070b');
    glow(g, 0, 0, 35, [
      [0, '#00030800'],
      [0.82, '#1f110900'],
      [1, '#e78d5640'],
    ]);
    g.restore();
  }
  function drawLayer() {
    seed = 329;
    g.clearRect(0, 0, W, H);
    for (let k = 0; k < 710; k++) {
      let x = rand() * W,
        y = rand() * H;
      const alpha = Math.min(1, (W - x) / 90, x / 90, y / 60, (H - y) / 60) * (0.08 + rand() ** 3 * 0.65);
      disc(g, x, y, 0.17 + 0.92 * rand() ** 4, 'rgba(208,232,246,' + alpha + ')');
    }
    g.save();
    g.translate(cx, cy);
    for (let j = 0; j < 120; j++) {
      const r = j % 10 === 0 ? 14 : j % 5 === 0 ? 9 : 4;
      g.rotate(TAU / 120);
      g.beginPath();
      g.moveTo(0, 254);
      g.lineTo(0, 254 + r);
      stroke(g, j % 10 === 0 ? '#9fc0c295' : '#87a8b062', 0.9);
    }
    for (const r of [74, 158, 250]) {
      g.setLineDash(r === 250 ? [] : [2, 5]);
      g.beginPath();
      g.arc(0, 0, r, 0, TAU);
      stroke(g, '#bad1d739', 0.85);
    }
    g.restore();
    g.save();
    const lineWeight = small ? 1.45 : 1;

    path(g, 0, 12, 4800, '#e1ab7216', 5);
    path(g, 0, 12, 4800, '#f8c182a8', 1.18 * lineWeight);
    g.restore();
    shadow();
  }
  function draw() {
    ctx.clearRect(0, 0, W, H);
    ctx.drawImage(layer, 0, 0, W, H);
    ctx.lineCap = 'round';
    const duration = 1;
    const width = small ? 4.6 : 2.65;
    for (let j = 0; j < 36; j++) {
      const alpha = 0.1 + (j + 1) / 40;
      path(
        ctx,
        t - duration + (duration * j) / 36,
        t - duration + (duration * (j + 1)) / 36,
        9,
        'rgba(255,229,185,' + alpha + ')',
        width,
      );
    }
    path(ctx, t - Math.min(0.2, duration), t, 80, '#ffe5bd39', width * 2.1);
    const [x, y] = pos(t);
    glow(ctx, x, y, small ? 34 : 28, [
      [0, '#ffecbe'],
      [0.25, '#ffcb8c77'],
      [0.5, '#fba04822'],
      [1, '#ffb15700'],
    ]);
    disc(ctx, x, y, small ? 8 : 5.5, '#fffce5');
    ctx.beginPath();
    ctx.arc(x, y, small ? 13 : 9, 0, TAU);
    stroke(ctx, '#fff2c5aa', small ? 2 : 1);
  }
  function tick(now) {
    if (prev !== undefined) t = (t + Math.min(now - prev, 80) / 11800) % 12;
    prev = now;
    draw();
    frame = requestAnimationFrame(tick);
  }
  function update() {
    cancelAnimationFrame(frame);
    prev = undefined;
    run.title = paused ? 'Play orbit' : 'Pause orbit';
    run.setAttribute('aria-label', run.title);
    run.classList.toggle('stopped', paused);
    if (!paused && visible && !document.hidden) frame = requestAnimationFrame(tick);
  }
  function fit() {
    const w = canvas.getBoundingClientRect().width;
    if (w < 1) return;
    small = w < 400;
    const size = Math.ceil(Math.min(w * Math.min(devicePixelRatio || 1, 2), 1400));
    for (const c of [canvas, layer]) {
      c.width = c.height = size;
      c.getContext('2d').setTransform(size / W, 0, 0, size / H, 0, 0);
    }
    drawLayer();
    draw();
  }
  run.addEventListener('click', () => {
    paused = !paused;
    update();
  });
  reduce.addEventListener('change', () => {
    paused = reduce.matches;
    update();
  });
  document.addEventListener('visibilitychange', update);
  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    update();
  }).observe(canvas);
  new ResizeObserver(fit).observe(canvas);
  fit();
  update();
})();
