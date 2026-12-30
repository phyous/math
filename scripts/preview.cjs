const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ headless: true });
  const p = await b.newPage({ viewport: { width: 1200, height: 630 }, reducedMotion: 'reduce' });
  await p.goto(process.env.PREVIEW || 'http://127.0.0.1:8000/', { waitUntil: 'networkidle' });
  await p.addStyleTag({
    content: `header,#studies,#release,.feature figcaption,.feature button,.links,.status,footer{display:none!important}
 .wrap{width:90%;height:630px;grid-template-columns:50% 50%}
 .intro{padding:0}.intro .kicker{font-size:14px}.feature{padding:0}.feature .visual{width:556px;max-width:556px}
 .intro h1{font-size:131px;margin:.36em 0 .25em -.035em;line-height:.93}
 .intro p{font-size:25px;line-height:1.44;max-width:491px;color:#cfe1df}
 .intro .mark-byline{display:flex;align-items:center;gap:13px;font-family:Newsreader;font-size:26px;margin-top:37px;letter-spacing:-.02em}
 .hero{height:630px}.feature:before{mask-image:radial-gradient(ellipse,black 25%,transparent 77%)}`,
  });
  await p.evaluate(async () => {
    document.querySelector('.intro p').textContent =
      'From black hole orbits to planet shadows. Read the papers and explore the evidence.';
    document
      .querySelector('.intro')
      .insertAdjacentHTML(
        'beforeend',
        '<div class="mark-byline">' + document.querySelector('header .brand').innerHTML + '</div>',
      );
    await document.fonts.ready;
  });
  await p.waitForTimeout(250);
  await p.screenshot({ path: 'docs/assets/preview.png' });
  await b.close();
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
