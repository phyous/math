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
      await page.waitForSelector(k === 'studies' || k === 'release' ? '#' + k : '.reader.current#' + k);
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
    assert.equal(await firstKey(), studies.at(-1).id);
    await page.selectOption('#order', 'subject');
    await page.selectOption('#order', 'book');
    assert.equal(await firstKey(), studies[0].id);
    for (const topic of [...new Set(studies.map((d) => d.topic)), '']) {
      await page.click('[data-topic="' + topic + '"]');
      assert.equal(await count(), studies.filter((d) => !topic || d.topic === topic).length, topic);
    }
    for (const relation of [...new Set(studies.map((d) => d.relation)), '']) {
      await page.selectOption('#relation', relation);
      assert.equal(
        await count(),
        studies.filter((d) => !relation || d.relation === relation).length,
        relation,
      );
    }
    const featured = Number(await see('#highlight-tab small'));
    assert.ok(featured > 0 && featured < studies.length);
    await page.click('#highlight-tab');
    assert.equal(await page.locator('.card:visible').first().getAttribute('data-key'), 'kerr');
    assert.equal(await count(), featured);
    assert.equal(new URL(page.url()).hash, '#highlights');
    await page.click('.card[data-key=antennas] .primary');
    await page.waitForSelector('#antennas.current');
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
    await go('echo');
    assert.equal(await see('#ec-count'), '1');
    await page.click('#ec-pair');
    assert.equal(await see('#ec-count'), '1,024');
    await slide('ec-angle', 1);
    assert.equal(await see('#ec-count'), '512');
    await go('billiards');
    await page.click('#bl-zero');
    assert.match(await see('#bl-score'), /Same/);
    await page.click('#bl-best');
    assert.match(await see('#bl-score'), /12\.73/);
    await page.click('#sg-single');
    assert.match(await see('#sg-total'), /11 of 22/);
    await page.click('#sg-mix');
    assert.match(await see('#sg-total'), /22 of 22/);
    await slide('sg-pick', 22);
    await go('cadence');
    await slide('cd-count', 32);
    assert.match(await see('#cd-win'), /^Uneven/);
    await slide('cd-count', 33);
    assert.match(await see('#cd-win'), /^Even/);
    await go('antennas');
    for (let j = 0; j < 4; j++) {
      await page.selectOption('#ar-layout', { index: j });
      for (let i = 1; i <= 18; i++) {
        await slide('ar', i);
        assert.equal(await see('#ar-count'), '72 of 72');
      }
    }
    await go('photon');
    await slide('ph-rate', 100);
    assert.equal(await see('#ph-p'), '50.00%');
    await go('cell');
    await slide('cell-ratio', 1);
    await slide('cell-angle', 90);
    await page.waitForFunction(() =>
      document.getElementById('cell-all').textContent.includes('418 units'),
    );
    await go('geodesic');
    await slide('ge', 1);
    assert.equal(await see('#ge-result'), '+0.347');
    for (const [i, d] of studies.entries()) {
      if (i && i % 50 === 0) await sample(1366);
      await go(d.id);
      const options = await page.locator('.reader.current .choices select:not(#ar-layout)').all();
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
    for (const k of ['kerr', 'roman']) {
      await page.goto(base + '#' + k);
      await page.reload({ waitUntil: 'domcontentloaded' });
      await page.waitForSelector('#' + k + '.current');
      assert.equal(await page.locator('#home').isVisible(), false);
    }
    console.log(
      engine,
      studies.length +
        ' deep links, 72 antenna outage scenarios, highlights, controls, search and six screen widths checked',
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
