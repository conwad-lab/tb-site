#!/usr/bin/env node
/* What a visitor meets in a real browser (story 064): where topic links land, and the mobile menu with a keyboard.

Usage:
  JEKYLL="bundle exec jekyll" node bin/test-browser.js     # needs Playwright with Chromium; not part of pr-check
  JEKYLL_DIR: the directory to run the JEKYLL command in, as for test-home-editorial.py.

Builds the site twice: as it is, and with made-up columns that move the topics to other articles.
*/
const { execFile, execSync } = require('child_process');
const fs = require('fs'), http = require('http'), os = require('os'), path = require('path');
let chromium;
try { ({ chromium } = require('playwright')); } catch (e) {
  ({ chromium } = require(path.join(execSync('npm root -g').toString().trim(), 'playwright')));
}
const ROOT = path.resolve(__dirname, '..');
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg' };
const failures = [];
let checks = 0;
const require_ = (ok, message) => { checks++; if (!ok) failures.push(message); };

async function build(tmp, name, fixtures) {
  const src = path.join(tmp, name), out = path.join(tmp, name + '-out');
  fs.cpSync(ROOT, src, { recursive: true, filter: f => !/^(\.git|\.github|\.team|\.claude|docs|vendor|_site)$/.test(path.relative(ROOT, f)) });
  for (const [file, lang, date, topics] of fixtures)
    fs.writeFileSync(path.join(src, '_beyond', file + '.md'),
      `---\ntitle: "${file}"\nlead: "Lead"\ndate: ${date}\nlang: ${lang}\nkind: sunday-column\ntopics: [${topics}]\n---\nText.\n`);
  const [cmd, ...args] = (process.env.JEKYLL || 'jekyll').split(' ');
  await new Promise((done, fail) => execFile(cmd, [...args, 'build', '-s', src, '-d', out], { cwd: process.env.JEKYLL_DIR || tmp },
    (error, stdout, stderr) => error ? fail(new Error(stdout + stderr)) : done()));
  return out;
}

function serve(root) {
  const server = http.createServer((q, r) => {
    let file = path.join(root, decodeURI(q.url.split('?')[0]));
    if (file.endsWith('/')) file += 'index.html';
    const found = fs.existsSync(file);
    if (!found) file = path.join(root, '404.html');
    r.writeHead(found ? 200 : 404, { 'content-type': TYPES[path.extname(file)] || 'application/octet-stream' });
    r.end(fs.readFileSync(file));
  });
  return new Promise(done => server.listen(0, () => done([server, `http://localhost:${server.address().port}`])));
}

const open = async (browser, options) => {
  const page = await (await browser.newContext({ reducedMotion: 'reduce', ...options })).newPage();
  await page.route(/^https:/, r => r.abort());
  return page;
};

/* The pages scroll smoothly: look only when the scrolling has come to rest. */
const settle = page => page.evaluate(() => new Promise(done => {
  let last = scrollY, still = 0;
  const step = () => { still = scrollY === last ? still + 1 : 0; last = scrollY; still < 8 ? requestAnimationFrame(step) : done(); };
  requestAnimationFrame(step);
}));

/* PR #157: exact contact destinations, accessible labels, actual keyboard popup
   and unclipped text. Pin the 14 baseline routes; future articles are also tested. */
const CAL = 'https://cal.com/conny-wadbro-impk9g/architecture-review';
const MAIL = 'mailto:contact@transformationbeyond.se';
const LINKEDIN = 'https://www.linkedin.com/in/connywadbro/';
const ARTICLE_ROUTES = [
  '2026-48-anthropic-interviewed-58-companies', '2026-48-anthropic-intervjuade-58-bolag',
  '2026-50-vad-ska-nasta-kollega-fa-veta', '2026-50-vad-tillfor-mitt-ja',
  '2026-50-what-should-the-next-colleague-know', '2026-51-a-quote-is-a-promise',
  '2026-51-riksbanken-om-instegsjobben', '2026-51-the-riksbank-on-entry-level-jobs',
  '2026-51-vi-kunde-vinna-affaren', '2026-52-vem-hinner-ingripa',
  '2026-52-who-gets-to-change-the-decision', '2026-53-vad-har-ni-redan-beslutat-i-vantan-pa-ai',
  '2026-53-what-have-you-already-decided-while-waiting-for-ai', 'when-does-my-second-brain-become-ours',
];

/* A rectangle existing is not enough: each rendered text range must fit the
   anchor, the horizontal viewport, and its clipping ancestors. */
const bookingTextFits = a => {
  const bounds = a.getBoundingClientRect(), within = (r, b, x, y) =>
    (!x || (r.left >= b.left - 1 && r.right <= b.right + 1)) &&
    (!y || (r.top >= b.top - 1 && r.bottom <= b.bottom + 1));
  const walker = document.createTreeWalker(a, NodeFilter.SHOW_TEXT);
  let node, count = 0;
  while ((node = walker.nextNode())) {
    if (!node.textContent.trim() || node.parentElement.closest('[aria-hidden="true"]')) continue;
    const range = document.createRange(); range.selectNodeContents(node);
    const rects = [...range.getClientRects()];
    if (!rects.length) return false;
    for (const rect of rects) {
      if (!rect.width || !rect.height) continue;
      count++;
      if (!within(rect, bounds, true, true) || rect.left < -1 || rect.right > innerWidth + 1) return false;
      // Range geometry and CSS visibility alone miss clip-path (and overlays).
      // Hit-test inside the actual text parent, not an ancestor that might cover it.
      const y = rect.top + rect.height / 2;
      for (const fraction of [0.1, 0.5, 0.9]) {
        const x = rect.left + rect.width * fraction, hit = document.elementFromPoint(x, y);
        if (!hit || !node.parentElement.contains(hit)) return false;
      }
      for (let e = node.parentElement; e && e !== document.documentElement; e = e.parentElement) {
        const style = getComputedStyle(e);
        if (style.display === 'none' || style.visibility !== 'visible' || Number(style.opacity) === 0) return false;
        // Any CSS clip-path, legacy clip, or mask on booking text/ancestors
        // needs a separate visual review; midpoint probes cannot establish
        // readability through an arbitrarily thin or shaped clipping region.
        if ((style.clipPath && style.clipPath !== 'none') || (style.clip && style.clip !== 'auto') || (style.maskImage && style.maskImage !== 'none')) return false;
        if (!within(rect, e.getBoundingClientRect(), /^(hidden|clip|auto|scroll)$/.test(style.overflowX), /^(hidden|clip|auto|scroll)$/.test(style.overflowY))) return false;
      }
    }
  }
  return count > 0 && document.documentElement.scrollWidth <= innerWidth;
};

/* Plan 065, M4: a total of three is not enough. Each home booking surface (the
   first red band, the offer's link, the closing band) has exactly one link of its own. */
const surfaceFaults = () => {
  const end = document.getElementById('kontakt'), practice = document.getElementById('praktiken');
  const links = [...document.querySelectorAll('[data-booking]')], closing = links.filter(a => end && end.contains(a));
  const surfaces = {
    'first band': links.filter(a => !closing.includes(a) && a.matches('a.band')),
    'offer': links.filter(a => !closing.includes(a) && a.matches('.offer-contact a')),
    'closing band': closing,
  };
  const faults = Object.entries(surfaces).filter(([, found]) => found.length !== 1).map(([name, found]) => `${name}: ${found.length} booking links`);
  const [band] = surfaces['first band'], [last] = closing;
  if (band && !(practice && band.compareDocumentPosition(practice) & Node.DOCUMENT_POSITION_FOLLOWING)) faults.push('first band: not before #praktiken');
  if (last && !(last.id === 'book-cta' && last.matches('a.band'))) faults.push('closing band: its booking link is not the #book-cta band');
  const placed = new Set(Object.values(surfaces).flat());
  if (links.length !== 3 || placed.size !== 3) faults.push(`${links.length} booking links, ${placed.size} on a surface`);
  return faults;
};

/* Plan 065, M5: the articles' sender links end in #conny-wadbro. The home page
   holds that id once, on the founder line. */
const anchorFaults = () => {
  const marked = [...document.querySelectorAll('[id="conny-wadbro"]')], lines = [...document.querySelectorAll('.sk-founder .founder-line')];
  if (marked.length !== 1) return [`${marked.length} elements with id conny-wadbro`];
  return lines.length === 1 && lines[0] === marked[0] ? [] : [`id conny-wadbro is on <${marked[0].localName}>, with ${lines.length} founder lines`];
};

async function commercialPaths(browser, base, root, width) {
  const viewport = { width, height: width === 1440 ? 900 : 844 };
  const context = await browser.newContext({ viewport, reducedMotion: 'reduce' });
  let calRequests = 0;
  // Popup's initial navigation needs a context route (page routes do not see it).
  // Stub the exact known destination locally: no actual booking or external call.
  await context.route('**/*', route => {
    const url = route.request().url();
    if (url === CAL) { calRequests++; return route.fulfill({ status: 200, contentType: 'text/plain', body: 'Offline booking-link test only' }); }
    return url.startsWith(base + '/') ? route.continue() : route.abort();
  });
  const plainContext = await browser.newContext({ viewport, javaScriptEnabled: false, reducedMotion: 'reduce' });
  await plainContext.route('**/*', route => route.request().url().startsWith(base + '/') ? route.continue() : route.abort());
  const page = await context.newPage(), plain = await plainContext.newPage();
  const booking = async (link, note, label) => {
    const href = await link.getAttribute('href');
    require_(href === CAL && await link.getAttribute('target') === '_blank' && (await link.getAttribute('rel') || '').split(/\s+/).includes('noopener'), `${label}: exact Cal destination and safe new context`);
    const notes = link.locator('.booking-note');
    require_(await notes.count() === 1 && await notes.isVisible() && (await notes.textContent()).trim() === `(${note})`, `${label}: visible localized note once`);
    require_(await link.and(page.getByRole('link', { name: new RegExp(note) })).count() === 1, `${label}: localized note included in accessible link name`);
    await link.scrollIntoViewIfNeeded();
    require_(await link.evaluate(bookingTextFits), `${label}: booking text fits link, viewport and clipping ancestors`);
    if (href !== CAL || await link.getAttribute('target') !== '_blank') return; // failure above; don't navigate a wrong URL
    await link.focus();
    // focus() alone also reaches tabindex=-1. Verify the actual sequential
    // order from the preceding Tab stop, then activate with the keyboard.
    await page.keyboard.press('Shift+Tab');
    const left = await link.evaluate(a => document.activeElement !== a);
    await page.keyboard.press('Tab');
    const reached = await link.evaluate(a => document.activeElement === a);
    require_(left && reached, `${label}: reachable through sequential Tab focus`);
    if (!left || !reached) return;
    const before = calRequests;
    const popupPromise = context.waitForEvent('page', { timeout: 5000 }).catch(() => null);
    await page.keyboard.press('Enter');
    const popup = await popupPromise;
    require_(!!popup, `${label}: Enter opens a new browsing context`);
    if (popup) {
      try {
        await popup.waitForURL(CAL, { timeout: 5000 });
        require_(popup.url() === CAL && calRequests === before + 1 && await popup.evaluate(() => window.opener === null), `${label}: keyboard popup reaches exact offline-stubbed Cal URL with noopener`);
      } catch (error) { require_(false, `${label}: popup destination not reached: ${error.message}`); }
      finally { await popup.close(); }
    }
  };
  try {
    for (const [url, note, subject] of [['/', 'Opens in a new tab', 'Introductory%20call'], ['/sv/', 'Öppnas i ny flik', 'Inledande%20samtal']]) {
      await page.goto(base + url);
      const label = `${url} ${width}px`;
      require_(await page.evaluate(() => {
        const h = document.querySelector('.sk-founder h2'), name = document.querySelector('.sk-founder .founder-line');
        return h.nextElementSibling === name && h.getBoundingClientRect().bottom <= name.getBoundingClientRect().top + 1;
      }), `${label}: founder heading must precede name in DOM and viewport`);
      require_(await page.locator('.sk-founder .founder-line a').getAttribute('href') === LINKEDIN, `${label}: exact founder LinkedIn destination`);
      const links = page.locator('[data-booking]');
      require_(await links.count() === 3, `${label}: exactly three home booking paths`);
      for (const [doc, mode] of [[page, ''], [plain, ' without JS']]) {
        if (doc === plain) await plain.goto(base + url);
        const surfaces = await doc.evaluate(surfaceFaults), anchors = await doc.evaluate(anchorFaults);
        require_(!surfaces.length, `${label}${mode}: one booking link on each of the three surfaces; ${surfaces.join('; ')}`);
        require_(!anchors.length, `${label}${mode}: one #conny-wadbro anchor, on the founder line; ${anchors.join('; ')}`);
      }
      require_(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${label}: no page horizontal overflow`);
      for (let i = 0; i < await links.count(); i++) await booking(links.nth(i), note, `${label} path ${i + 1}`);
      await plain.goto(base + url);
      const fallback = plain.locator('[data-booking]');
      require_(await fallback.count() === 3 && await fallback.evaluateAll((as, expected) => as.every(a => a.getAttribute('href') === expected && !a.target && !a.querySelector('.booking-note') && !a.textContent.includes('Opens in a new tab') && !a.textContent.includes('Öppnas i ny flik')), `${MAIL}?subject=${subject}`), `${label}: all three no-JS paths retain exact localized mailto and no misleading new-tab note`);
      require_(await plain.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${label}: no no-JS horizontal overflow`);
      for (const item of await fallback.all()) {
        await item.scrollIntoViewIfNeeded();
        require_(await item.evaluate(bookingTextFits), `${label}: no-JS home mailto text fits and remains visible`);
      }
    }
    const routes = fs.readdirSync(path.join(root, 'beyond')).filter(name => name !== 'en' && fs.existsSync(path.join(root, 'beyond', name, 'index.html'))).sort();
    require_(ARTICLE_ROUTES.length === 14 && ARTICLE_ROUTES.every(name => routes.includes(name)), `${width}px: 14 known article routes present; missing ${ARTICLE_ROUTES.filter(name => !routes.includes(name)).join(', ')}`);
    for (const name of routes) {
      await page.goto(`${base}/beyond/${name}/`);
      const lang = await page.locator('html').getAttribute('lang'), en = lang === 'en';
      const note = en ? 'Opens in a new tab' : 'Öppnas i ny flik', home = en ? '/#conny-wadbro' : '/sv/#conny-wadbro', label = `${name} ${width}px`;
      require_(await page.locator('.meta a').getAttribute('href') === home && await page.locator('.sender-name strong a').getAttribute('href') === home && await page.locator('.sender-name a').last().getAttribute('href') === LINKEDIN && await page.locator('.letter-sender a[href^="mailto:"]').getAttribute('href') === MAIL, `${label}: exact byline, sender identity and mail destinations`);
      require_(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${label}: no page horizontal overflow`);
      const link = page.locator('.sender-booking');
      require_(await link.count() === 1, `${label}: exactly one sender booking path`);
      if (await link.count() === 1) await booking(link, note, label);
      await plain.goto(`${base}/beyond/${name}/`);
      const staticLink = plain.locator('.sender-booking');
      require_(await staticLink.count() === 1 && await staticLink.getAttribute('href') === CAL && await staticLink.getAttribute('target') === '_blank' && (await staticLink.getAttribute('rel') || '').split(/\s+/).includes('noopener') && await staticLink.and(plain.getByRole('link', { name: new RegExp(note) })).count() === 1 && await plain.locator('.letter-sender a[href^="mailto:"]').getAttribute('href') === MAIL, `${label}: without JS static booking, accessible new-context note and email retain exact destinations`);
      require_(await plain.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${label}: no no-JS horizontal overflow`);
      if (await staticLink.count() === 1) {
        await staticLink.scrollIntoViewIfNeeded();
        require_(await staticLink.evaluate(bookingTextFits), `${label}: no-JS sender booking text fits and remains visible`);
      }
    }
  } finally { await context.close(); await plainContext.close(); }
}

/* Follow every topic link on every text page, and the link from the letter archive on to the articles page. */
async function topics(browser, base, root, label, width) {
  const page = await open(browser, { viewport: { width, height: 844 } });
  const texts = [];
  for (const name of fs.readdirSync(path.join(root, 'beyond'))) {
    if (name === 'en' || !fs.existsSync(path.join(root, 'beyond', name, 'index.html'))) continue;
    await page.goto(`${base}/beyond/${name}/`);
    texts.push(await page.evaluate(() => ({
      url: location.pathname, lang: document.documentElement.lang, date: document.querySelector('.meta time').dateTime,
      column: !!document.querySelector('nav a[aria-current][href$="/artiklar/"], nav a[aria-current][href="/insights/"]'),
      links: [...document.querySelectorAll('.letter-topics a')].map(a => a.getAttribute('href')),
    })));
  }
  const landing = async (href, from) => {
    const [target, id] = href.split('#');
    const lang = /^\/(insights|beyond\/en)\//.test(target) ? 'en' : 'sv';
    const about = texts.filter(t => t.lang === lang && t.links.some(l => l.endsWith('#' + id)));
    await settle(page);
    const at = await page.evaluate(() => {
      const mark = document.getElementById(decodeURIComponent(location.hash.slice(1)));
      const article = mark && mark.closest('article, li');
      const heading = article && article.querySelector('h2 a, h3 a');
      const box = heading && heading.getBoundingClientRect();
      return {
        article: heading && heading.getAttribute('href'), seen: box && box.top >= 0 && box.bottom <= innerHeight,
        rows: [...document.querySelectorAll('.num li')].filter(e => e.offsetHeight).map(e => e.querySelector('h3 a').getAttribute('href')),
        next: [...document.querySelectorAll('.tt a')].filter(e => e.offsetHeight).map(e => e.getAttribute('href')).find(h => !h.startsWith('#')),
      };
    });
    if (/insights|artiklar/.test(target)) {
      const right = about.filter(t => t.column).sort((a, b) => b.date.localeCompare(a.date))[0];
      require_(at.article === right.url, `${label}: ${from} -> ${href} lands at ${at.article}, expected ${right.url}`);
      require_(at.seen, `${label}: ${from} -> ${href}: the article's heading is not in view`);
    } else {
      const right = about.filter(t => !t.column).map(t => t.url).sort();
      require_(at.rows.length && String(at.rows.sort()) === String(right), `${label}: ${from} -> ${href} lists ${at.rows}, expected ${right}`);
      if (at.next) {
        await page.click(`.tt a[href="${at.next}"]`);
        await page.waitForURL('**' + at.next);
        await landing(at.next, href);
      }
      require_(!!at.next === about.some(t => t.column), `${label}: ${href}: link to the articles page: ${at.next}`);
    }
  };
  for (const text of texts) for (const href of text.links) {
    await page.goto(base + text.url);
    await page.click(`.letter-topics a[href="${href}"]`);
    await page.waitForURL('**' + href);
    await landing(href, `${text.url} at ${width}`);
  }
  await page.context().close();
}

async function menu(browser, base, url) {
  const state = page => page.evaluate(() => {
    const e = document.activeElement, box = e.getBoundingClientRect();
    const top = document.elementFromPoint(box.left + Math.min(box.width / 2, 40), box.top + box.height / 2);
    return {
      open: document.querySelector('.menu-btn').getAttribute('aria-expanded') === 'true',
      shown: document.getElementById('site-menu').classList.contains('open'),
      at: e.closest('.menu') ? 'menu' : e.matches('.menu-btn') ? 'button' : e.matches('.name') ? 'name' : e.closest('main') ? 'main' : e.tagName,
      seen: !!top && (e.contains(top) || top.contains(e)), text: e.textContent.trim(),
    };
  });
  const page = await open(browser, { viewport: { width: 390, height: 844 } });
  const start = async () => { await page.goto(base + url); await page.focus('.menu-btn'); await page.keyboard.press('Enter'); return state(page); };
  const press = async key => { await page.keyboard.press(key); await settle(page); return state(page); };
  const expect = (s, at, isOpen, what) => {
    require_(s.at === at && s.open === isOpen && s.shown === isOpen, `${url}: ${what}: focus at ${s.at} "${s.text}", menu ${s.open ? 'open' : 'closed'}`);
    require_(s.seen, `${url}: ${what}: the focused "${s.text}" is covered`);
  };

  // forwards: open through all of the menu, closed once focus has moved on, and focus stays where Tab put it
  expect(await start(), 'button', true, 'opened with Enter');
  const count = await page.locator('.menu a').count();
  for (let i = 1; i <= count; i++) expect(await press('Tab'), 'menu', true, `Tab ${i} of ${count}`);
  const first = await page.evaluate(() => document.querySelector('main a').textContent.trim());
  let s = await press('Tab');
  expect(s, 'main', false, 'Tab out of the menu');
  require_(s.text === first, `${url}: Tab out of the menu went to "${s.text}", expected "${first}"`);

  // backwards into the closed menu's button, and within the open menu
  expect(await press('Shift+Tab'), 'button', false, 'Shift+Tab back from the page');
  await start();
  await press('Tab'); await press('Tab');
  expect(await press('Shift+Tab'), 'menu', true, 'Shift+Tab within the menu');
  expect(await press('Shift+Tab'), 'button', true, 'Shift+Tab to the button');
  expect(await press('Shift+Tab'), 'name', false, 'Shift+Tab out of the menu');

  // Escape, clicks
  await start(); await press('Tab');
  expect(await press('Escape'), 'button', false, 'Escape');
  await start();
  await page.mouse.click(300, 800);
  require_(!(await state(page)).open, `${url}: a click outside leaves the menu open`);
  await page.click('.menu-btn');
  require_((await state(page)).open, `${url}: a click on the button does not open the menu`);
  await page.click('.menu nav a:last-child');
  await page.waitForURL(/\/beyond\/(en\/)?$/);
  await page.context().close();

  // desktop: the button is out of the way and every menu link can be reached and seen
  const wide = await open(browser, { viewport: { width: 1280, height: 800 } });
  await wide.goto(base + url);
  await wide.keyboard.press('Tab');
  for (let i = 1; i <= count; i++) {
    await wide.keyboard.press('Tab');
    s = await state(wide);
    require_(s.at === 'menu' && s.seen && !s.open, `${url}: desktop, Tab ${i}: focus at ${s.at} "${s.text}"`);
  }
  await wide.keyboard.press('Tab');
  require_((await state(wide)).at === 'main', `${url}: desktop: Tab does not leave the menu`);
  await wide.context().close();

  // without JavaScript: no button, the links are there and work
  const plain = await open(browser, { viewport: { width: 390, height: 844 }, javaScriptEnabled: false });
  await plain.goto(base + url);
  require_(!(await plain.isVisible('.menu-btn')), `${url}: without JavaScript a dead button shows`);
  for (const link of await plain.locator('.menu a').all()) require_(await link.isVisible(), `${url}: without JavaScript a menu link is hidden`);
  await plain.click('.menu nav a:last-child');
  await plain.waitForURL(/\/beyond\/(en\/)?$/);
  await plain.context().close();
}

(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'tb-browser-'));
  let browser;
  const servers = [];
  try {
    const [real, made] = await Promise.all([build(tmp, 'real', []), build(tmp, 'made', [
      ['fixture-future-en', 'en', '2099-01-04', 'ai'], ['fixture-future-sv', 'sv', '2099-01-04', 'ai, governance'],
      ['fixture-older-en', 'en', '2026-11-01', 'governance, ai'],
    ])]);
    browser = await chromium.launch();
    const run = async (root, label, urls) => {
      const [server, base] = await serve(root);
      servers.push(server);
      await Promise.all([...[1280, 390].map(width => topics(browser, base, root, label, width)), ...urls.map(url => menu(browser, base, url)), ...(label === 'as published' ? [1440,390,320].map(width => commercialPaths(browser, base, root, width)) : [])]);
    };
    await Promise.all([run(made, 'made-up columns', []), run(real, 'as published', ['/404.html', '/beyond/2026-51-vi-kunde-vinna-affaren/', '/beyond/2026-52-who-gets-to-change-the-decision/'])]);
  } finally {
    if (browser) await browser.close();
    servers.forEach(s => s.close());
    fs.rmSync(tmp, { recursive: true, force: true });
  }
  if (failures.length) { console.log([...new Set(failures)].join('\n')); process.exit(1); }
  console.log(`ok (${checks} checks)`);
})().catch(e => { console.error(e); process.exit(1); });
