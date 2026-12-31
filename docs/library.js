(() => {
  const $ = (s) => document.querySelector(s);
  const all = (s) => Array.from(document.querySelectorAll(s));
  const readers = all('.reader');
  const home = $('#home');
  const title = document.title;
  const levels = all('[data-impact]');
  let impact = '';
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
    paths: 'lattice paths',
    rossby: 'Rossby ocean atmospheric waves',
    geodesic: 'random walks hyperbolic geometry geodesics',
    crystal: 'hyperkagome transport density conductivity',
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
    if (order.value === 'curated') {
      visible.sort((a, b) => Number(a.dataset.featured) - Number(b.dataset.featured));
    }
    if (order.value === 'recent') {
      visible.sort((a,b) => Number(b.dataset.recent) - Number(a.dataset.recent));
    }
    if (order.value === 'subject') {
      visible.sort((a, b) =>
        a
          .querySelector('.subject').textContent.localeCompare(b.querySelector('.subject').textContent),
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
        (impact && el.dataset.level !== impact) ||
        (filter.value && el.dataset.link !== filter.value) ||
        !words.every((word) => text.includes(word))
      );
      if (!el.hidden) n++;
    }
    for (const t of tabs) t.setAttribute('aria-pressed', String(t.dataset.topic === topic));
    for (const level of levels) level.setAttribute('aria-pressed', String(level.dataset.impact === impact));
    const active = Boolean(impact || topic || words.length || filter.value);
    summary.classList.toggle('active', active);
    summary.classList.toggle('sr', !active);
    summary.textContent = n + ' of ' + cards.length + ' studies';
    reset.hidden = !active;
    $('.empty').hidden = n > 0;
  }
  function markShelf() {
    const target = topic === 'highlights' ? 'highlights' : impact || 'studies';
    if (location.hash !== '#' + target) history.replaceState(history.state, '', '#' + target);
  }
  for (const level of levels)
    level.addEventListener('click', () => {
      impact = level.dataset.impact;
      if (topic === 'highlights' && impact === 'minor') topic = '';
      markShelf();
      apply();
    });
  for (const t of tabs)
    t.addEventListener('click', () => {
      topic = t.dataset.topic;
      if (topic === 'highlights') impact = '';
      markShelf();
      apply();
    });
  input.addEventListener('input', apply);
  filter.addEventListener('change', apply);
  function clear(relation = '') {
    topic = '';
    impact = '';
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
    const moved = $('#moved');
    const gone = JSON.parse(moved.dataset.removed).includes(key);
    moved.hidden = !gone;
    if (gone) {
      moved.querySelector('a').href = moved.dataset.edition + '/studies/' + key;
      window.scrollTo(0, 0);
    }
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
      const returning = prior && anchor && (['studies', 'highlights', 'significant', 'minor', ''].includes(key));
      if (['significant','minor'].includes(key) && !returning) {
        impact = key;
        topic = '';
        filter.value = '';
        input.value = '';
        apply();
      } else if (key === 'highlights' && topic !== 'highlights') {
        impact = '';
        filter.value = '';
        input.value = '';
        topic = 'highlights';
        apply();
      } else if ((topic === 'highlights' || impact) && key === 'studies' && !returning) {
        clear();
      }
      if (returning && !anchor.closest('.card').hidden) {
        markShelf();
        anchor.focus({ preventScroll: true });
        anchor.scrollIntoView({ block: 'center' });
      } else if (['highlights','significant','minor'].includes(key)) {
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
