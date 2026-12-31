(() => {
  const $ = (s) => document.querySelector(s);
  const all = (s) => Array.from(document.querySelectorAll(s));
  const readers = all('.reader');
  const home = $('#home');
  const title = document.title;
  const filter = $('#relation'),
    input = $('#search'),
    tabs = all('[data-topic]');
  const reset = $('#reset'),
    summary = $('#summary');
  const normalize = (t) =>
    t
      .normalize('NFKD')
      .replace(/[\u0300-\u036f]/g, '')
      .toLowerCase()
      .replace(/[\u2010-\u2015-]/g, ' ')
      .replace(/(?<=\d),(?=\d)/g, '');
  const extra = {
    kerr: 'Kerr B9 precession relativity gravity black holes spin eccentricity gravitational waves',
    antennas: 'antenna arrays sensors receivers',
    sky: 'universe microwave background cosmology topology',
    cell: 'supercells lattices solids',
    flight: 'random walks hyperbolic geometry',
    paths: 'lattice paths',
    roman: 'telescope stars moving objects asteroids galaxies roman WFI 1400',
    rossby: 'Rossby ocean atmospheric waves',
    geodesic: 'random walks hyperbolic geometry geodesics',
    pulses: 'qubits quantum control pulses',
    crystal: 'hyperkagome transport density conductivity',
    billiards: 'billiard exits trap',
    echo: 'sensors eigenvalue Maass pattern',
    photon: 'photons harmonics thermal light',
    ring: 'primes circular walks',
    cadence: 'transits planets telescope cadence NASA exoplanets',
  };
  const cards = all('.card').map((el) => {
    const k = el.dataset.key,
      r = document.getElementById(k);
    const content = ['.read-intro', '.read-copy', '.evidence']
      .map((s) => r.querySelector(s).textContent)
      .join(' ');
    return {
      el,
      text: normalize([el.textContent, el.dataset.field, r.dataset.tag, content, extra[k] || k].join(' ')),
    };
  });
  let topic = '',
    reading = null,
    anchor = null;
  const order = $('#order'),
    shelf = $('.cards'),
    curated = $('#order [value="curated"]');
  let savedOrder = order.value;
  function arrange() {
    let visible = cards.map(({ el }) => el);
    if (order.value === 'recent') visible.reverse();
    if (order.value === 'curated') {
      visible.sort((a, b) => Number(a.dataset.featured) - Number(b.dataset.featured));
    }
    if (order.value === 'subject') {
      visible.sort((a, b) =>
        a
          .querySelector('.tag')
          .lastChild.textContent.localeCompare(b.querySelector('.tag').lastChild.textContent),
      );
    }
    shelf.append(...visible);
  }
  order.addEventListener('change', arrange);
  arrange();
  function apply() {
    if (topic === 'highlights' && curated.hidden) {
      savedOrder = order.value;
      curated.hidden = false;
      order.value = 'curated';
      arrange();
    } else if (topic !== 'highlights' && !curated.hidden) {
      order.value = savedOrder;
      curated.hidden = true;
      arrange();
    }
    $('#index-title').textContent = topic === 'highlights' ? 'Highlights' : 'The studies';
    const words = normalize(input.value.trim()).split(/\s+/).filter(Boolean);
    let n = 0;
    for (const { el, text } of cards) {
      el.hidden = !!(
        (topic === 'highlights' ? el.dataset.featured === '0' : topic && el.dataset.field !== topic) ||
        (filter.value && el.dataset.link !== filter.value) ||
        !words.every((word) => text.includes(word))
      );
      if (!el.hidden) n++;
    }
    for (const t of tabs) t.setAttribute('aria-pressed', String(t.dataset.topic === topic));
    const active = Boolean(topic || words.length || filter.value);
    summary.classList.toggle('active', active);
    summary.classList.toggle('sr', !active);
    summary.textContent = n + ' of ' + cards.length + ' studies';
    reset.hidden = !active;
    $('.empty').hidden = n > 0;
  }
  function markShelf() {
    if (topic === 'highlights' || location.hash === '#highlights') {
      const target = topic === 'highlights' ? '#highlights' : '#studies';
      history.replaceState(history.state, '', target);
    }
  }
  for (const t of tabs)
    t.addEventListener('click', () => {
      topic = t.dataset.topic;
      markShelf();
      apply();
    });
  input.addEventListener('input', apply);
  filter.addEventListener('change', apply);
  function clear(relation = '') {
    topic = '';
    filter.value = relation;
    input.value = '';
    apply();
  }
  reset.addEventListener('click', () => {
    clear();
    markShelf();
    input.focus({ preventScroll: true });
  });
  for (const link of all('[data-rel]'))
    link.addEventListener('click', () => {
      clear(link.dataset.rel);
      location.hash = 'studies';
      $('#studies').scrollIntoView();
      filter.focus({ preventScroll: true });
    });
  for (const card of all('.card a[href^="#"]'))
    card.addEventListener('click', (ev) => {
      if (!ev.ctrlKey && !ev.metaKey) anchor = card.closest('.card').querySelector('a.primary');
    });
  function route() {
    const key = location.hash.substring(1);
    const current = readers.find((r) => r.id === key);
    const prior = reading;
    document.body.classList.toggle('reading', Boolean(current));
    home.hidden = !!current;
    readers.forEach((r) => {
      r.classList.toggle('current', r === current);
      r.hidden = r !== current;
    });
    reading = current;
    document.title = current ? current.querySelector('h1').textContent + ' · Math in the Wild' : title;
    if (current) {
      current.focus({ preventScroll: true });
      window.scrollTo(0, 0);
      requestAnimationFrame(() => {
        if (reading === current) window.scrollTo(0, 0);
      });
      $('.skip').href = '#' + key;
    } else {
      $('.skip').href = '#studies';
      const returning = prior && anchor && (['studies', 'highlights', ''].includes(key));
      if (key === 'highlights' && topic !== 'highlights') {
        filter.value = '';
        input.value = '';
        topic = 'highlights';
        apply();
      } else if (topic === 'highlights' && key === 'studies' && !returning) {
        clear();
      }
      if (returning && !anchor.closest('.card').hidden) {
        markShelf();
        anchor.focus({ preventScroll: true });
        anchor.scrollIntoView({ block: 'center' });
      } else if (key === 'highlights') {
        $('#studies').scrollIntoView();
      } else if (['release', 'studies', 'top'].includes(key)) {
        document.getElementById(key).scrollIntoView();
      } else if (prior) {
        window.scrollTo(0, 0);
      }
      anchor = null;
    }
  }
  for (const b of all('.copy')) {
    b.addEventListener('click', async () => {
      const url = location.origin + location.pathname + '#' + b.closest('article').id;
      try {
        await navigator.clipboard.writeText(url);
        b.querySelector('span').textContent = 'Copied';
        setTimeout(() => (b.querySelector('span').textContent = 'Copy link'), 1800);
      } catch {
        window.prompt('Copy the study link', url);
      }
    });
  }
  $('.skip').addEventListener('click', (e) => {
    if (reading) {
      e.preventDefault();
      reading.focus({ preventScroll: true });
      reading.scrollIntoView();
    }
  });
  window.addEventListener('hashchange', route);
  window.addEventListener('pageshow', apply);
  apply();
  route();
})();
