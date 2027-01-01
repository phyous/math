// Regression checks for the static collection. Requires Playwright with Chromium and WebKit.
const pw = require('playwright');
const assert = require('node:assert/strict');
const base = process.env.PREVIEW || 'http://127.0.0.1:8000/';
const studies = require('../catalog.json');
const { mkdirSync } = require('node:fs');
const shots = process.env.SCREENSHOTS;
if (shots) mkdirSync(shots, { recursive: true });

async function run(engine) {
  const browser = await pw[engine].launch();
  const errors = [];
  try {
    const context = await browser.newContext({
      viewport: { width: 1366, height: 880 },
      reducedMotion: 'reduce',
    });
    context.setDefaultTimeout(12000);
    context.on('page', (tab) => {
      tab.on('pageerror', (e) => errors.push(e.message));
      tab.on('response', (r) => {
        if (r.status() >= 400) errors.push(r.status() + ' ' + r.url());
      });
    });
    let page = await context.newPage();
    // Isolate layouts and avoid hitting rapid navigation limits in long catalogues.
    async function sample(width) {
      await page.close();
      page = await context.newPage();
      await page.setViewportSize({ width, height: 900 });
      await page.goto(base, { waitUntil: 'load' });
      await page.evaluate(() => document.fonts.ready);
    }
    const see = (s) => page.locator(s).textContent();
    const count = () => page.locator('.card:visible').count();
    const go = async (k) => {
      await page.evaluate((k) => {
        location.hash = k;
      }, k);
      await page.waitForSelector(['studies', 'release'].includes(k) ? '#' + k : '.reader.current#' + k);
    };
    const slide = (id, val) =>
      page.locator('#' + id).evaluate((s, v) => {
        s.value = v;
        s.dispatchEvent(new Event('input', { bubbles: true }));
      }, String(val));
    async function dimensions(k) {
      const failures = await page.evaluate(() => {
        const inside = (el) => {
          const r = el.getBoundingClientRect();
          return (
            r.width > 0 &&
            (r.right > innerWidth + 1 ||
              r.left < -1 ||
              (['H1', 'H2', 'H3'].includes(el.tagName) && el.scrollWidth > el.clientWidth + 5))
          );
        };
        return [
          document.documentElement.scrollWidth - innerWidth,
          ...[
            ...document.querySelectorAll(
              'h1,h2,h3,button,select,input,.reader p,.reader figure,.art,.intro .links,.brand,canvas',
            ),
          ]
            .filter(inside)
            .map((e) => [e.id || e.tagName, e.className, e.clientWidth, e.scrollWidth]),
        ];
      });
      if (failures.length > 1 || failures[0] > 0) errors.push([k, failures]);
    }
    await page.goto(base, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    assert.equal(await count(), studies.length);
    assert.equal(await page.locator('#motion').getAttribute('aria-label'), 'Play orbit');
    await page.click('#motion');
    assert.equal(await page.locator('#motion').getAttribute('aria-label'), 'Pause orbit');
    const canvas = () =>
      page
        .locator('#orbit')
        .evaluate((c) => c.toDataURL().slice(-100000).length + '|' + c.toDataURL().length);
    const a = await canvas();
    await page.waitForTimeout(340);
    assert.notEqual(a, await canvas());
    await page.click('#motion');
    await page.click('.intro a[href="#studies"]');
    const firstKey = () => page.locator('.card').first().getAttribute('data-key');
    assert.equal(await firstKey(), studies[0].id);
    await page.selectOption('#order', 'subject');
    await page.selectOption('#order', 'book');
    assert.equal(await firstKey(), studies[0].id);
    for (const topic of [...new Set(studies.map((d) => d.topic)), '']) {
      await page.click('[data-topic="' + topic + '"]');
      assert.equal(await count(), studies.filter((d) => !topic || d.topic === topic).length, topic);
    }
    for (const [source, prefix] of Object.entries({
      openai: 'https://github.com/openai/math/',
      pebbling: 'https://github.com/Appozai/Graph-Pebbling/',
    })) {
      const subset = studies.filter((d) => d.releaseRole && d.sourceLink.startsWith(prefix));
      if (!subset.length) continue;
      await page.evaluate((k) => { location.hash = k; }, source);
      await page.waitForFunction((k) => document.querySelector('#relation').value === k, source);
      const filtered = () => page.locator('.card:visible').evaluateAll((v) => v.map((c) => c.dataset.key));
      assert.deepEqual(await filtered(), subset.map((d) => d.id));
      await page.locator('.card:visible .primary').first().click();
      await page.waitForSelector('.reader.current#' + subset[0].id);
      assert.equal(await page.locator('.reader.current [href="#' + source + '"]').count(), 1);
      await page.click('.reader.current .return');
      await page.waitForSelector('#studies:visible');
      assert.deepEqual(await filtered(), subset.map((d) => d.id));
      await page.click('#reset');
      assert.equal(await count(), studies.length);
      await page.selectOption('#relation', source);
      assert.equal(await count(), subset.length);
      await page.selectOption('#relation', '');
    }
    for (const relation of [...new Set(studies.map((d) => d.relation)), '']) {
      await page.selectOption('#relation', relation);
      assert.equal(
        await count(),
        studies.filter((d) => !relation || d.relation === relation).length,
        relation,
      );
    }
    assert.deepEqual(
      await page.locator('.card .impact').allTextContents(),
      studies.map((d) => d.impact === 'minor' ? 'Minor' : 'Significant'),
    );
    assert.equal(studies.some((d,i) => d.impact === 'significant' && i > 0 && studies[i-1].impact === 'minor'),false);
    assert.equal(
      await page.locator('.card .tag b').evaluateAll((els) =>
        els.every((el) => el.offsetHeight <= 1.5 * parseFloat(getComputedStyle(el).fontSize))),
      true,
    );
    assert.deepEqual(
      await page.locator('.card .score').allTextContents(),
      studies.map((d) => d.impactRating + '/20'),
    );
    assert.deepEqual(
      await page.locator('.reader .score-reason').allTextContents(),
      studies.map((d) => d.impactReason),
    );
    const axes = ['research', 'practice', 'advance', 'reach'];
    for (const section of ['.card', '.reader']) {
      assert.deepEqual(
        await page.locator(section + ' .score-axis').allTextContents(),
        studies.flatMap((d) => axes.map((axis) =>
          axis[0].toUpperCase() + axis.slice(1) + ' ' + d.impactProfile[axis] + '/4')),
      );
    }
    const premise = {
      conditional: 'This result relies on a premise we have not established. Its Advance score is capped at 2/4.',
      proposal: 'A necessary step remains open. The proposal is capped at 2/4 for Advance.',
      split: 'Only the result that survives without the extra hypothesis contributes to the score.',
      equivalence: 'The score covers the reduction. It gives no credit for resolving the open statements.',
    };
    assert.deepEqual(
      await page.locator('.reader .scope-summary p').allTextContents(),
      studies.map((d) => [d.scopeNote, premise[d.claimKind]].filter(Boolean).join(' ')),
    );
    assert.deepEqual(
      await page.locator('.reader .scope-summary strong').allTextContents(),
      await page.locator('.card .scope-line').allTextContents(),
    );
    const firstScore = page.locator('.card .rating').first();
    await firstScore.hover();
    assert.equal(await see('.score-tip:visible .score-reason'), studies[0].impactReason);
    await page.locator('.score-tip:visible').hover();
    assert.equal(await firstScore.getAttribute('aria-expanded'), 'true');
    await page.keyboard.press('Escape');
    assert.equal(await page.locator('.score-tip:visible').count(), 0);
    await page.mouse.move(5, 5);
    await firstScore.focus();
    assert.equal(await firstScore.getAttribute('aria-expanded'), 'true');
    // On macOS WebKit, Option-Tab includes links in sequential navigation.
    await page.keyboard.press(engine === 'webkit' ? 'Alt+Tab' : 'Tab');
    assert.equal(await page.locator('.score-tip:visible').count(), 0);
    assert.equal(await page.locator('.primary:focus').count(), 1);
    for (const level of ['minor', 'significant']) {
      await page.click('[data-impact="'+level+'"]');
      assert.equal(new URL(page.url()).hash,'#'+level);
      const subset=studies.filter((d)=>d.impact===level);
      assert.equal(await count(),subset.length);
      const first = subset[0];
      await page.click('[data-topic="'+first.topic+'"]');
      await page.selectOption('#relation',first.relation);
      const wanted=subset.filter((d)=>d.topic===first.topic && d.relation===first.relation);
      assert.equal(await count(),wanted.length);
      await page.locator('.card:visible .primary').first().click();
      await page.waitForSelector('#'+first.id+':visible');
      assert.equal((await see('.reader.current .impact')).toLowerCase(),level);
      await page.click('.reader.current .rating');
      assert.equal(await see('.score-tip:visible .score-reason'), first.impactReason);
      await page.click('.reader.current .rating');
      assert.equal(await page.locator('.score-tip:visible').count(), 0);
      await page.click('.reader.current .return');
      await page.waitForSelector('#home:visible');
      assert.equal(await count(),wanted.length);
      await page.click('#reset');
      assert.equal(await count(),studies.length);
      await page.goto(base+'#'+level);
      await page.waitForSelector('[data-impact="'+level+'"][aria-pressed="true"]');
      assert.equal(await count(),subset.length);
      await page.click('[data-impact=""]');
    }
    for (const axis of axes) {
      await page.selectOption('#order', axis);
      const sorted = [...studies].sort((a, b) => b.impactProfile[axis] - a.impactProfile[axis]);
      assert.deepEqual(
        await page.locator('.card').evaluateAll((els) => els.map((el) => el.dataset.key)),
        sorted.map((d) => d.id),
      );
    }
    await page.selectOption('#order', 'recent');
    assert.equal(await firstKey(), [...studies].sort((a,b)=>(b.sequence||0)-(a.sequence||0))[0].id);
    await page.selectOption('#order','book');
    await page.locator('.grading summary').click();
    assert.ok(await page.locator('.grading p').first().isVisible());
    await page.locator('.grading summary').click();
    const featured = Number(await see('#highlight-tab small'));
    assert.ok(featured > 0 && featured < studies.length);
    await page.click('#highlight-tab');
    assert.equal(await page.locator('.card:visible').first().getAttribute('data-key'), 'corner');
    assert.equal(await count(), featured);
    assert.equal(new URL(page.url()).hash, '#highlights');
    await page.click('.card[data-key=altitude] .primary');
    await page.waitForSelector('#altitude.current');
    await page.goBack();
    await page.waitForSelector('#studies');
    assert.equal(await count(), featured);
    await page.click('#reset');
    assert.equal(new URL(page.url()).hash, '#studies');
    await page.goto(base + '#highlights');
    await page.reload({ waitUntil: 'load' });
    await page.waitForSelector('#highlight-tab[aria-pressed=true]');
    await page.evaluate(() => document.fonts.ready);
    assert.ok(await page.locator('#index-title').evaluate((el) => el.getBoundingClientRect().top >= -1));
    assert.equal(await page.locator('#order').inputValue(), 'curated');
    assert.equal(await count(), featured);
    await page.click('[data-topic=""]');
    assert.equal(new URL(page.url()).hash, '#studies');
    assert.equal(await count(), studies.length);
    await page.fill('#search', 'Kerr');
    assert.equal(await count(), 1);
    await page.click('.card:visible .primary');
    await page.waitForSelector('.reader.current#kerr');
    assert.equal(await see('#ke-result'), '-1,446.490');
    await slide('ke', 0);
    assert.equal(await see('#ke-result'), '0.000');
    await page.goBack();
    await page.waitForSelector('#studies');
    assert.equal(await count(), 1);
    await page.fill('#search', 'something unlisted');
    assert.equal(await count(), 0);
    await page.click('#reset');
    assert.equal(await count(), studies.length);
    await go('release');
    await page.click('[data-rel="input"]');
    assert.equal(await count(), studies.filter((d) => d.relation === 'input').length);
    await page.click('#reset');
    // A study from the earlier edition points to its archived files.
    await page.evaluate(() => (location.hash = 'antennas'));
    await page.waitForSelector('#moved:visible');
    assert.match(await page.locator('#moved a').first().getAttribute('href'), /studies\/antennas$/);
    assert.equal(await page.locator('#home').isVisible(), true);
    await go('release');
    assert.equal(await page.locator('#moved').isVisible(), false);
    assert.equal(await page.locator('#changes, .credits, a[href="#changes"]').count(), 0);
    await go('geodesic');
    await slide('ge', 1);
    assert.equal(await see('#ge-result'), '+0.347');
    for (const [i, d] of studies.entries()) {
      if (i && i % 50 === 0) await sample(1366);
      await go(d.id);
      const options = await page.locator('.reader.current .choices select').all();
      for (const select of options) {
        const n = await select.locator('option').count();
        for (let i = n - 1; i >= 0; i--) {
          await select.selectOption({ index: i });
          assert.equal(
            await select.evaluate((s) => s.nextElementSibling.children[s.selectedIndex].hidden),
            false,
            d.id,
          );
        }
      }
    }
    for (const width of [320, 390, 690, 768, 1024, 1440]) {
      await sample(width);
      await go('studies');
      await page.evaluate(() => scrollTo(0, 0));
      await dimensions(width + ' home');
      if (shots && width === 390) await page.screenshot({ path: shots + '/' + engine + '-home.png' });
      for (const [i, d] of studies.entries()) {
        if (i && i % 50 === 0) await sample(width);
        await go(d.id);
        if (d.theorem) {
          const trace = page.locator('.reader.current .origin');
          await trace.evaluate((el) => {
            el.open = true;
          });
          assert.match(await trace.innerText(), /Source statement/);
        }
        if (d.replay) assert.equal(await see('.reader.current .read-copy section:first-child p'), d.finding);
        await dimensions(width + ' ' + d.id);
        assert.equal(await page.locator('.reader:visible').count(), 1);
        assert.equal(
          await page.locator('.reader.current .read-intro .button').getAttribute('href'),
          'papers/' + d.id + '.pdf',
        );
        if (shots && width === 390) {
          await page
            .locator('.reader.current figure')
            .first()
            .screenshot({ path: shots + '/' + engine + '-' + d.id + '.png' });
        }
      }
    }
    const phone = await browser.newPage({
      viewport: {width: 320, height: 600}, isMobile: true, hasTouch: true, reducedMotion: 'reduce',
    });
    await phone.goto(base + '#minor');
    const badge = phone.locator('.card:visible .rating').first();
    await badge.tap();
    const tip = phone.locator('.score-tip:visible');
    const box = await tip.boundingBox();
    assert.ok(box.x >= 0 && box.y >= 0 && box.x + box.width <= 320 && box.y + box.height <= 600);
    assert.equal(await tip.locator('.score-reason').textContent(), studies.find((d) => d.impact === 'minor').impactReason);
    assert.equal(new URL(phone.url()).hash, '#minor');
    await badge.tap();
    assert.equal(await tip.count(), 0);
    await badge.tap();
    await phone.touchscreen.tap(4, 40);
    assert.equal(await tip.count(), 0);
    await phone.close();
    for (const k of ['kerr', 'queue']) {
      await page.goto(base + '#' + k);
      await page.reload({ waitUntil: 'domcontentloaded' });
      await page.waitForSelector('#' + k + '.current');
      assert.equal(await page.locator('#home').isVisible(), false);
    }
    console.log(
      engine,
      studies.length +
        ' deep links, the earlier edition notice, highlights, controls, search and six screen widths checked',
    );
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
  }
}
(async () => {
  for (const e of process.argv.length > 2 ? process.argv.slice(2) : ['chromium', 'webkit']) await run(e);
})().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
