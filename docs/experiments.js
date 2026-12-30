// The other charts carry their own data alongside the figure in index.html.
(() => {
  const get = (id) => document.getElementById(id);
  function control(id, render) {
    const s = get(id);
    function refresh() {
      const result = render(Number(s.value));
      get(id + '-label').textContent = result;
      s.setAttribute('aria-valuetext', result);
    }
    s.addEventListener('input', refresh);
    refresh();
    return refresh;
  }
  // Angular momentum flux. Evaluate the paper's coefficient before multiplying by the flux prefactor.
  control('ke', (e) => {
    const x = e * e;
    const polynomial = (a) => a.reduceRight((y, a) => y * x + a, 0);
    const P = polynomial([
      -45115 / 48,
      -162765 / 32,
      -887113 / 256,
      -83933 / 192,
      569857 / 4096,
      134193 / 4096,
      -15 / 1024,
    ]);
    const Q = polynomial([45115 / 48, 34535 / 16, 82303 / 128, 37851 / 512, 18573 / 2048]);
    get('ke-result').textContent = (P + (1 - x) ** 1.5 * Q).toLocaleString('en-US', {
      minimumFractionDigits: 3,
      maximumFractionDigits: 3,
    });
    get('ke-orbit').setAttribute('ry', 80 * Math.sqrt(1 - x));
    get('ke-hole').setAttribute('cx', 170 - e * 80);
    return e.toFixed(2);
  });
  const layouts = JSON.parse(get('ar-line').dataset.layouts);
  const failed = control('ar', (i) => {
    const layout = layouts[get('ar-layout').selectedIndex];
    const live = layout.filter((_, j) => j !== i);
    const gaps = new Set(live.flatMap((a) => live.filter((b) => b > a).map((b) => b - a)));
    let markup = '<path d="M8 28H354" stroke="#92aaa4"/>';
    layout.forEach((v, j) => {
      const x = 9 + v * 4.77;
      markup +=
        j === i
          ? '<path stroke="#ba5113" stroke-width="2.2" transform="translate(' +
            x +
            ' 16)" d="M-4 -4 4 4M4 -4 -4 4"/>'
          : '<circle fill="#086754" cx="' + x + '" cy="28" r="2.1"/>';
    });
    for (let n = 0; n <= 72; n += 18)
      markup +=
        '<text x="' +
        (9 + n * 4.77) +
        '" y="49" font-size="12" fill="#3a5759" text-anchor="middle">' +
        n +
        '</text>';
    get('ar-line').innerHTML = markup;
    get('ar-grid').innerHTML = Array.from(
      { length: 72 },
      (_, j) =>
        '<rect x="' +
        (4 + ((19 * j) % 342)) +
        '" y="' +
        (4 + 19 * Math.floor(j / 18)) +
        '" width="15" height="15" rx="2" fill="' +
        (gaps.has(j + 1) ? '#057562' : '#bc4818') +
        '"><title>Distance ' +
        (j + 1) +
        '</title></rect>',
    ).join('');
    get('ar-count').textContent = gaps.size + ' of 72';
    return String(layout[i]);
  });
  get('ar-layout').addEventListener('change', failed);
  control('ge', (n) => {
    get('ge-result').textContent = '+' + ((n * Math.LN2) / 2).toFixed(3);
    const base = 89,
      later = base + n * 23;
    let html = '';
    for (const [label, x, y] of [
      ['Original', base, 35],
      ['Larger', later, 90],
    ]) {
      html +=
        '<path d="M18 ' +
        y +
        'h304" stroke="#b0c7c2" stroke-width="2"/><rect x="' +
        (x - 17) +
        '" y="' +
        (y - 8) +
        '" width="34" height="16" rx="3" fill="#0c7864"/><text x="' +
        x +
        '" y="' +
        (y - 15) +
        '" text-anchor="middle">' +
        label +
        '</text>';
    }
    get('ge-plot').innerHTML =
      '<g fill="#365753" font-size="13">' +
      html +
      '<text x="172" y="132" text-anchor="middle">Time moves to the right →</text></g>';
    return 2 ** n + ' × volume';
  });
})();
