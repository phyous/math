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
  const sources = new Set(all('#relation [data-source]').map((o) => o.value));
  const reset = $('#reset'),
    summary = $('#summary');
  const normalize = (t) =>
    t
      .normalize('NFKD')
      .replace(/[\u0300-\u036f]/g, '')
      .toLowerCase()
      .replace(/[\u2010-\u2015-]/g, ' ')
      .replace(/(?<=\d),(?=\d)/g, '');
  // Only one explanation can be open. A tap or click pins it while readers
  // move between the label and the text. Keep the explanation on screen.
  let rating = null, pinned = false, dismissTimer;
  function hideScore() {
    clearTimeout(dismissTimer);
    if (rating) rating.setAttribute('aria-expanded', 'false');
    rating = null;
    pinned = false;
  }
  function placeScore() {
    if (!rating) return;
    const rect = rating.getBoundingClientRect();
    const tip = rating.nextElementSibling;
    const width = document.documentElement.clientWidth;
    const height = window.innerHeight;
    if (!rect.width || rect.bottom < 0 || rect.top > height) return hideScore();
    const left = rect.left + (rect.width - tip.offsetWidth) / 2;
    const roomAbove = rect.top - 20;
    const roomBelow = height - rect.bottom - 20;
    const below = roomBelow >= tip.scrollHeight || roomBelow >= roomAbove;
    const space = below ? roomBelow : roomAbove;
    tip.style.maxHeight = Math.min(height - 24, Math.max(120, space)) + 'px';
    const top = below ? rect.bottom + 8 : rect.top - tip.offsetHeight - 8;
    tip.style.left = Math.max(12, Math.min(width - tip.offsetWidth - 12, left)) + 'px';
    tip.style.top = Math.max(12, Math.min(top, height - tip.offsetHeight - 12)) + 'px';
  }
  function showScore(button) {
    clearTimeout(dismissTimer);
    if (rating === button) return;
    hideScore();
    rating = button;
    button.nextElementSibling.scrollTop = 0;
    button.setAttribute('aria-expanded', 'true');
    placeScore();
  }
  for (const button of all('.rating')) {
    const group = button.parentElement;
    group.addEventListener('pointerenter', (e) => {
      if (e.pointerType === 'mouse' && !pinned) showScore(button);
    });
    group.addEventListener('pointerleave', () => {
      if (button === rating && !pinned && !button.matches(':focus-visible')) {
        dismissTimer = setTimeout(hideScore, 180);
      }
    });
    button.addEventListener('focus', () => showScore(button));
    button.addEventListener('blur', () => {
      if (rating === button) hideScore();
    });
    button.addEventListener('click', () => {
      if (rating === button && pinned) return hideScore();
      showScore(button);
      pinned = true;
    });
  }
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') hideScore();
  });
  document.addEventListener('pointerdown', (e) => {
    if (rating && !rating.parentElement.contains(e.target)) hideScore();
  });
  window.addEventListener('scroll', placeScore, { passive: true });
  window.addEventListener('resize', placeScore);
  window.addEventListener('hashchange', hideScore);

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
    hideScore();
    let visible = cards.map(({ el }) => el);
    if (order.value === 'curated') {
      visible.sort((a, b) => Number(a.dataset.featured) - Number(b.dataset.featured));
    }
    if (['research', 'practice', 'advance', 'reach'].includes(order.value)) {
      visible.sort((a, b) => Number(b.dataset[order.value]) - Number(a.dataset[order.value]));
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
    hideScore();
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
        (filter.value && (sources.has(filter.value) ? el.dataset.series : el.dataset.link) !== filter.value) ||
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
    const shelfKey = sources.has(filter.value) ? filter.value : 'studies';
    const target = topic === 'highlights' ? 'highlights' : impact || shelfKey;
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
  filter.addEventListener('change', () => {
    apply();
    markShelf();
  });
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
      const fromSource = sources.has(key);
      const returning = prior && anchor && (['studies', 'highlights', 'significant', 'minor', ''].includes(key) ||
        (fromSource && filter.value === key));
      if (fromSource && !returning) {
        clear(key);
      } else if (['significant','minor'].includes(key) && !returning) {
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
      } else if ((topic === 'highlights' || impact || sources.has(filter.value)) && key === 'studies' && !returning) {
        clear();
      }
      if (returning && !anchor.closest('.card').hidden) {
        markShelf();
        anchor.focus({ preventScroll: true });
        anchor.scrollIntoView({ block: 'center' });
      } else if (fromSource || ['highlights','significant','minor'].includes(key)) {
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
