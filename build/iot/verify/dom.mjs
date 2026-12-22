// 各ページをブラウザで開き、描画後のDOMと通信内容を記録する（検証用。前回の解析とは別方式）
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const dir = path.dirname(new URL(import.meta.url).pathname);
const urls = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n');
const mode = process.argv[3] || 'desktop'; // desktop | mobile
const outFile = process.argv[4] || `${dir}/dom_${mode}.json`;
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const port = process.env.PORT ? +process.env.PORT : (mode === 'mobile' ? 9389 : 9388);
const proc = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${dir}/chrome-prof-${process.env.PROF || mode}`,
  '--no-first-run', '--no-default-browser-check', '--hide-scrollbars', '--lang=ja', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));

async function waitUp() {
  for (let i = 0; i < 80; i++) {
    try { const r = await fetch(`http://127.0.0.1:${port}/json/version`); if (r.ok) return; } catch {}
    await sleep(250);
  }
  throw new Error('chrome did not start');
}
function connect(wsUrl) {
  return new Promise((resolve, reject) => {
    const ws = new WebSocket(wsUrl); let id = 0; const pend = new Map(); const subs = [];
    ws.onopen = () => resolve({
      send(method, params = {}) { const i = ++id; ws.send(JSON.stringify({ id: i, method, params })); return new Promise((res, rej) => pend.set(i, { res, rej })); },
      on(fn) { subs.push(fn); }, clear() { subs.length = 0; }, close() { ws.close(); }
    });
    ws.onerror = reject;
    ws.onmessage = m => {
      const d = JSON.parse(m.data);
      if (d.id && pend.has(d.id)) { const p = pend.get(d.id); pend.delete(d.id); d.error ? p.rej(new Error(d.error.message)) : p.res(d.result); }
      else if (d.method) for (const f of subs) f(d.method, d.params);
    };
  });
}

// ページ内で実行する観測（読み込み前に仕込む）
const preload = `
window.__cls = 0; window.__shifts = []; window.__lcp = null;
try {
  new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) { window.__cls += e.value; window.__shifts.push({ v: e.value, t: Math.round(e.startTime), src: (e.sources||[]).slice(0,3).map(s => s.node ? (s.node.nodeName + (s.node.className ? '.' + String(s.node.className).split(' ')[0] : '')) : '?') }); } }).observe({ type: 'layout-shift', buffered: true });
  new PerformanceObserver(l => { for (const e of l.getEntries()) window.__lcp = { t: Math.round(e.startTime), size: e.size, tag: e.element ? e.element.nodeName : null, cls: e.element ? String(e.element.className) : null, url: e.url || null }; }).observe({ type: 'largest-contentful-paint', buffered: true });
} catch (e) {}
`;

const probe = () => {
  const q = (s, r = document) => r.querySelector(s), qa = (s, r = document) => [...r.querySelectorAll(s)];
  const meta = n => { const e = q(`meta[name="${n}"],meta[property="${n}"]`); return e ? e.getAttribute('content') : null; };
  const txt = e => e ? e.textContent.replace(/\s+/g, ' ').trim() : null;
  const vis = e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'; };
  const R = {};
  R.url = location.href; R.title = document.title; R.lang = document.documentElement.lang;
  R.charset = document.characterSet; R.viewport = meta('viewport');
  R.desc = meta('description'); R.robots = meta('robots');
  R.canonical = q('link[rel="canonical"]') ? q('link[rel="canonical"]').href : null;
  R.og = {}; for (const k of ['og:title', 'og:description', 'og:type', 'og:image', 'og:url', 'og:site_name', 'article:published_time', 'article:modified_time', 'twitter:card', 'twitter:title', 'twitter:description', 'author', 'article:author']) R.og[k] = meta(k);
  R.hreflang = qa('link[rel="alternate"][hreflang]').length;
  R.icons = qa('link[rel~="icon"],link[rel="apple-touch-icon"]').map(e => ({ rel: e.rel, href: e.getAttribute('href'), sizes: e.getAttribute('sizes') }));
  // 構造化データ（描画後）
  R.jsonld = qa('script[type="application/ld+json"]').map(e => e.textContent.slice(0, 300));
  R.microdata = qa('[itemscope],[itemtype],[itemprop]').length; R.rdfa = qa('[typeof],[property]:not(meta),[vocab]').length;
  // 見出し
  R.h = {}; for (let i = 1; i <= 6; i++) R.h['h' + i] = qa('h' + i).map(txt);
  R.h1vis = qa('h1').filter(vis).length;
  // 意味づけ要素
  R.sem = { article: qa('article').length, time: qa('time').map(e => ({ dt: e.getAttribute('datetime'), t: txt(e) })), nav: qa('nav').length, main: qa('main').length, address: qa('address').length, relAuthor: qa('a[rel~="author"]').length };
  // パンくず
  const bc = q('.c-blogCommonBread') || q('[class*="readcrumb"],[class*="Bread"],[aria-label*="パンくず"]');
  R.bread = bc ? { tag: bc.nodeName, cls: bc.className, isNav: !!bc.closest('nav'), ariaLabel: bc.getAttribute('aria-label') || (bc.closest('[aria-label]') ? bc.closest('[aria-label]').getAttribute('aria-label') : null), items: [...bc.querySelectorAll('li,a,span')].filter(e => e.children.length === 0 || e.nodeName === 'A').map(e => ({ tag: e.nodeName, t: txt(e), href: e.getAttribute('href') })).filter(x => x.t), html: bc.outerHTML.replace(/\s+/g, ' ').slice(0, 900) } : null;
  // 記事ページの部品
  const main = q('.c-blogSingle-main');
  R.isArticle = !!main;
  if (main) {
    const top = q('.c-blogCommon-item--top', main);
    R.top = top ? { html: top.outerHTML.replace(/\s+/g, ' ').slice(0, 1500), links: qa('a', top).length, text: txt(top) } : null;
    R.h1 = txt(q('h1', main));
    const hero = q('.c-blogSingle-mv img', main);
    const im = e => ({ src: e.getAttribute('src'), cur: e.currentSrc, alt: e.getAttribute('alt'), hasAlt: e.hasAttribute('alt'), w: e.getAttribute('width'), h: e.getAttribute('height'), loading: e.getAttribute('loading'), decoding: e.getAttribute('decoding'), fetchpriority: e.getAttribute('fetchpriority'), srcset: e.getAttribute('srcset'), sizes: e.getAttribute('sizes'), inPicture: !!e.closest('picture'), nw: e.naturalWidth, nh: e.naturalHeight, cw: Math.round(e.getBoundingClientRect().width), ch: Math.round(e.getBoundingClientRect().height), aspectCss: getComputedStyle(e).aspectRatio, parentCls: e.parentElement.className, inLink: !!e.closest('a'), linkText: e.closest('a') ? txt(e.closest('a')) : null });
    R.hero = hero ? im(hero) : null;
    R.summary = !!q('.c-blogSingle-summary', main);
    R.toc = qa('.c-blogSingle-index--list a', main).length;
    R.tocAny = qa('[class*="index"] a[href^="#"]', main).length;
    R.sections = qa('section[id^="sec-"]', main).length;
    R.mainImgs = qa('img', main).map(im);
    R.figImgs = qa('.c-blogSingle-image__item img', main).map(im);
    R.figcaption = qa('figure,figcaption', main).length;
    // 本文のリンク（お問い合わせ欄・ソリューション欄は別に数える）
    const contact = q('.c-blogSingle-contact', main);
    const inContact = a => contact && contact.contains(a);
    const links = qa('a[href]', main).filter(a => !a.getAttribute('href').startsWith('#'));
    const norm = a => { try { return new URL(a.getAttribute('href'), location.href); } catch { return null; } };
    const cl = links.map(a => { const u = norm(a); return { href: u ? u.href : a.getAttribute('href'), host: u ? u.host : null, path: u ? u.pathname : null, text: txt(a), rel: a.getAttribute('rel'), target: a.getAttribute('target'), contact: !!inContact(a), ref: !!a.closest('.c-blogSingle-link'), sol: !!a.closest('[class*="solution"]') }; });
    R.links = cl;
    R.solution = { v2: qa('.c-blogSingle-solution', main).length, v2items: qa('.c-blogSingle-solution__list > li', main).length, any: qa('[class*="solution"],[class*="Solution"]').length, clsList: [...new Set(qa('[class*="olution"]').map(e => e.className))].slice(0, 12) };
    R.contactBox = !!contact;
    // 著者
    R.authorEls = [...new Set(qa('[class*="uthor"],[class*="writer"],[class*="Writer"],[class*="profile"],[class*="Profile"],[class*="supervis"],[class*="editor"]').map(e => e.className))];
    R.authorText = /この記事を書いた人|執筆者|著者|監修|ライター/.test(document.body.innerText) ? (document.body.innerText.match(/.{0,20}(この記事を書いた人|執筆者|著者|監修者?|ライター).{0,30}/g) || []).slice(0, 5) : [];
    // 前後・関連
    R.pager = qa('.c-blogSingle-pagination a').map(a => ({ href: a.getAttribute('href'), t: txt(a), cls: a.className }));
    R.related = qa('.c-blogCommonArticle-list a').map(a => a.getAttribute('href'));
    R.newArticles = qa('.c-blogCommonNewArticles a').map(a => a.getAttribute('href'));
    R.words = (main.innerText || '').replace(/\s+/g, '').length;
    R.tables = qa('table', main).length; R.tablesTh = qa('table th', main).length;
    R.lists = qa('ul,ol', main).length;
  }
  // ページ全体の画像
  R.imgAll = qa('img').length;
  R.imgNoAltAttr = qa('img:not([alt])').length;
  R.imgEmptyAlt = qa('img[alt=""]').length;
  R.imgLazy = qa('img[loading="lazy"]').length;
  R.imgSrcset = qa('img[srcset],picture source').length;
  R.imgWH = qa('img[width][height]').length;
  R.iframes = qa('iframe').map(e => ({ src: e.src.slice(0, 80), title: e.title, loading: e.getAttribute('loading') }));
  // リンク全体
  const A = qa('a');
  R.aTotal = A.length; R.aNoHref = A.filter(a => !a.hasAttribute('href')).length; R.aJs = A.filter(a => /^javascript:/i.test(a.getAttribute('href') || '')).length;
  R.aEmptyText = A.filter(a => a.hasAttribute('href') && !txt(a) && !qa('img[alt]:not([alt=""])', a).length && !a.getAttribute('aria-label') && !a.title).map(a => a.getAttribute('href')).slice(0, 15);
  R.aNofollowInternal = A.filter(a => /nofollow/.test(a.rel) && a.host === location.host).length;
  R.internal = [...new Set(A.filter(a => a.host === location.host).map(a => a.pathname))];
  // クリックできるがリンクでないもの（カテゴリ・タグ）
  R.catTag = qa('[class*="category"],[class*="Category"],[class*="tag"],[class*="Tag"]').filter(e => e.children.length === 0 && txt(e)).slice(0, 12).map(e => ({ tag: e.nodeName, cls: e.className, t: txt(e), inA: !!e.closest('a'), cursor: getComputedStyle(e).cursor }));
  // 計測
  R.cls = Math.round(window.__cls * 1000) / 1000; R.shifts = window.__shifts.slice(0, 8); R.lcp = window.__lcp;
  const nav = performance.getEntriesByType('navigation')[0];
  R.nav = nav ? { enc: nav.encodedBodySize, dec: nav.decodedBodySize, xfer: nav.transferSize, ttfb: Math.round(nav.responseStart), dcl: Math.round(nav.domContentLoadedEventEnd), load: Math.round(nav.loadEventEnd), proto: nav.nextHopProtocol } : null;
  R.res = performance.getEntriesByType('resource').map(e => ({ u: e.name, type: e.initiatorType, enc: e.encodedBodySize, dec: e.decodedBodySize, xfer: e.transferSize, rb: e.renderBlockingStatus }));
  R.docH = document.documentElement.scrollHeight; R.vw = innerWidth;
  R.hscroll = document.documentElement.scrollWidth > innerWidth + 1;
  // 小さい文字・タップ領域（スマホ用の目安）
  R.bodyFont = getComputedStyle(document.body).fontSize;
  const p0 = q('.c-blogSingle-section__textBox p, .c-blogSingle-section__textBox'); R.pFont = p0 ? getComputedStyle(p0).fontSize : null;

  // ---- どのサイトにも同じ形で当てる観測（競合比較用）----
  const G = {};
  const flat = (o, out) => { if (Array.isArray(o)) o.forEach(x => flat(x, out)); else if (o && typeof o === 'object') { if (o['@graph']) flat(o['@graph'], out); if (o['@type']) out.push(o); } };
  const lds = []; for (const e of qa('script[type="application/ld+json"]')) { try { flat(JSON.parse(e.textContent), lds); } catch (err) { G.ldParseError = true; } }
  const tys = o => [].concat(o['@type'] || []);
  G.ldTypes = [...new Set(lds.flatMap(tys))];
  const art = lds.find(o => tys(o).some(t => /Article|BlogPosting|NewsArticle|TechArticle/.test(t)));
  G.ldArticle = art ? { type: tys(art).join(','), headline: !!art.headline, datePublished: art.datePublished || null, dateModified: art.dateModified || null, author: art.author ? JSON.stringify(art.author).slice(0, 160) : null, image: !!art.image, publisher: !!art.publisher } : null;
  const bcl = lds.find(o => tys(o).includes('BreadcrumbList'));
  G.ldBreadcrumb = bcl ? (bcl.itemListElement || []).length : 0;
  G.microBreadcrumb = qa('[itemtype*="BreadcrumbList"]').length;
  G.h1 = qa('h1').map(txt); G.title = document.title; G.ogTitle = meta('og:title');
  G.desc = meta('description'); G.descLen = G.desc ? G.desc.length : 0; G.descSent = G.desc ? (G.desc.match(/[。．！？!?]/g) || []).length : 0;
  const root = q('article') || q('main') || q('[role="main"]') || document.body;
  G.rootTag = root.nodeName + (root.className ? '.' + String(root.className).split(' ')[0] : '');
  const bodyText = document.body.innerText || '';
  G.dateLabels = [...new Set((bodyText.match(/(公開日|更新日|最終更新日?|投稿日|掲載日|作成日|公開：|更新：|公開:|更新:|Published|Updated)/g) || []))];
  G.dateLabelCtx = (bodyText.match(/.{0,12}(公開日|更新日|最終更新|投稿日|掲載日)[^\n]{0,24}/g) || []).slice(0, 4);
  G.timeEls = qa('time').length; G.timeDatetime = qa('time[datetime]').length;
  G.dateTexts = (bodyText.slice(0, 3000).match(/20\d{2}[年.\/-]\s?\d{1,2}[月.\/-]\s?\d{1,2}日?/g) || []).slice(0, 4);
  G.authorWords = [...new Set((bodyText.match(/(この記事を書いた人|執筆者?|著者|ライター|監修者?|編集部|寄稿|Written by|プロフィール)/g) || []))];
  G.authorCtx = (bodyText.match(/[^\n]{0,10}(この記事を書いた人|執筆者?[：:]|著者[：:]?|監修者?[：:]?|ライター[：:]?)[^\n]{0,30}/g) || []).slice(0, 3);
  G.relAuthor = qa('a[rel~="author"]').length;
  G.authorLinks = qa('a[href*="/author"],a[href*="/writer"],a[href*="/authors"],a[href*="/member"],a[href*="/profile"],a[href*="/people"]').length;
  const bcEl = qa('[class*="breadcrumb" i],[id*="breadcrumb" i],[aria-label*="パンくず"],[aria-label*="breadcrumb" i],[class*="pankuzu" i],[class*="topicpath" i],[class*="topic-path" i],[class*="Bread"]').filter(vis)[0];
  G.bread = bcEl ? { tag: bcEl.nodeName, links: qa('a[href]', bcEl).length, text: txt(bcEl).slice(0, 160), inNav: !!bcEl.closest('nav') || bcEl.nodeName === 'NAV' } : null;
  const rimgs = qa('img', root).filter(e => { const r = e.getBoundingClientRect(); return r.width >= 100 && r.height >= 60; });
  G.imgs = { n: rimgs.length, altMissing: rimgs.filter(e => !e.hasAttribute('alt')).length, altEmpty: rimgs.filter(e => e.getAttribute('alt') === '').length, wh: rimgs.filter(e => e.getAttribute('width') && e.getAttribute('height')).length, srcset: rimgs.filter(e => e.getAttribute('srcset') || (e.closest('picture') && q('source', e.closest('picture')))).length, lazy: rimgs.filter(e => e.getAttribute('loading') === 'lazy').length };
  let lcpEl = null; try { const es = performance.getEntriesByType('largest-contentful-paint'); } catch (e) {}
  const l = window.__lcp; G.lcp = l;
  if (l && l.url) { const e = qa('img').find(i => i.currentSrc === l.url || i.src === l.url); if (e) G.lcpImg = { w: e.getAttribute('width'), h: e.getAttribute('height'), srcset: !!(e.getAttribute('srcset') || (e.closest('picture') && q('source', e.closest('picture')))), loading: e.getAttribute('loading'), fetchpriority: e.getAttribute('fetchpriority'), nw: e.naturalWidth, cw: Math.round(e.getBoundingClientRect().width), dpr: devicePixelRatio }; }
  G.pagerLinks = [...new Set(qa('a[href]').map(a => a.getAttribute('href')).filter(h => /\/page\/\d+|[?&](page|paged|p|pg)=\d+|\/p\/\d+\/?$|\/\d+\/?$/.test(h) && /page|[?&]p=|\/p\//.test(h)))].slice(0, 6);
  G.relNext = qa('link[rel="next"],link[rel="prev"],a[rel="next"],a[rel="prev"]').length;
  G.catTagLinks = [...new Set(qa('a[href]', root).map(a => a.getAttribute('href')).filter(h => /categor|\/tag|tags\/|topics\/|keyword|\/theme|\/genre/i.test(h)))].slice(0, 8);
  G.relatedHeads = qa('h2,h3,h4,p,div,span').filter(e => e.children.length === 0 && /^(関連記事|関連する記事|あわせて読みたい|合わせて読みたい|おすすめ記事|関連コラム|関連リンク|関連情報|人気記事|こちらの記事も)/.test(txt(e) || '')).map(txt).slice(0, 5);
  G.toc = qa('a[href^="#"]', root).filter(a => a.getAttribute('href').length > 1).length;
  G.words = (root.innerText || '').replace(/\s+/g, '').length;
  G.headings = { h2: qa('h2', root).length, h3: qa('h3', root).length };
  G.canonical = R.canonical; G.robots = R.robots; G.cls = Math.round(window.__cls * 1000) / 1000;
  R.G = G;
  return R;
};

await waitUp();
const res = await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: 'PUT' });
const tab = await res.json();
const c = await connect(tab.webSocketDebuggerUrl);
await c.send('Page.enable'); await c.send('Runtime.enable'); await c.send('Network.enable');
await c.send('Network.setCacheDisabled', { cacheDisabled: true });
if (mode === 'mobile') {
  await c.send('Emulation.setDeviceMetricsOverride', { width: 390, height: 844, deviceScaleFactor: 3, mobile: true });
  await c.send('Emulation.setUserAgentOverride', { userAgent: 'Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36' });
  await c.send('Emulation.setTouchEmulationEnabled', { enabled: true });
} else {
  await c.send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 900, deviceScaleFactor: 1, mobile: false });
}
if (process.env.THROTTLE) {
  await c.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 1.6 * 1024 * 1024 / 8 * 0.9, uploadThroughput: 750 * 1024 / 8 * 0.9 });
  await c.send('Emulation.setCPUThrottlingRate', { rate: 4 });
}
await c.send('Page.addScriptToEvaluateOnNewDocument', { source: preload });

const out = [];
for (const url of urls) {
  const net = {}; let mainReq = null, loaded = false; const consoleErr = [];
  c.clear();
  c.on((m, p) => {
    if (m === 'Network.requestWillBeSent') { if (!mainReq && p.type === 'Document') mainReq = p.requestId; net[p.requestId] = { url: p.request.url, type: p.type, redirects: (net[p.requestId]?.redirects || []).concat(p.redirectResponse ? [{ s: p.redirectResponse.status, from: p.redirectResponse.url }] : []) }; }
    if (m === 'Network.responseReceived' && net[p.requestId]) { const h = {}; for (const [k, v] of Object.entries(p.response.headers)) h[k.toLowerCase()] = v; Object.assign(net[p.requestId], { status: p.response.status, mime: p.response.mimeType, ce: h['content-encoding'] || null, cc: h['cache-control'] || null, expires: h['expires'] || null, etag: !!h['etag'], lm: h['last-modified'] || null, cl: h['content-length'] || null, xrobots: h['x-robots-tag'] || null, hsts: h['strict-transport-security'] || null, vary: h['vary'] || null, proto: p.response.protocol }); }
    if (m === 'Network.loadingFinished' && net[p.requestId]) net[p.requestId].encLen = p.encodedDataLength;
    if (m === 'Network.loadingFailed' && net[p.requestId]) net[p.requestId].failed = p.errorText;
    if (m === 'Page.loadEventFired') loaded = true;
    if (m === 'Runtime.exceptionThrown') consoleErr.push(String(p.exceptionDetails?.exception?.description || p.exceptionDetails?.text).slice(0, 200));
  });
  await c.send('Page.navigate', { url });
  for (let i = 0; i < (process.env.THROTTLE ? 360 : 120) && !loaded; i++) await sleep(250);
  await sleep(2500);
  // 下まで送って遅延読み込み分も出す
  await c.send('Runtime.evaluate', { expression: `(async()=>{const H=document.documentElement.scrollHeight;for(let y=0;y<H;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,60));}scrollTo(0,0);})()`, awaitPromise: true });
  await sleep(1200);
  let r;
  try {
    const ev = await c.send('Runtime.evaluate', { expression: `(${probe.toString()})()`, returnByValue: true });
    r = ev.result.value || { error: JSON.stringify(ev.exceptionDetails || ev.result).slice(0, 500) };
  } catch (e) { r = { error: String(e) }; }
  r.reqUrl = url; r.loaded = loaded; r.jsErrors = consoleErr;
  r.mainNet = mainReq ? net[mainReq] : null;
  r.net = Object.values(net);
  out.push(r);
  process.stderr.write(`${out.length}/${urls.length} ${url} ld=${r.jsonld?.length} h1=${r.h?.h1?.length} cls=${r.cls}\n`);
}
fs.writeFileSync(outFile, JSON.stringify(out));
c.close(); proc.kill();
process.exit(0);
