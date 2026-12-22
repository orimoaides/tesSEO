// 競合比較用：どのサイトにも同じ形で当てる測定（読み取りだけ）。
// 使い方: node measure.mjs urls.tsv out.json   （urls.tsv は「サイト名<TAB>URL」）
// 環境変数: THROTTLE=1（遅い回線と遅い端末をまねる） RUNS=3（同じページを何回開くか） PORT
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const dir = path.dirname(new URL(import.meta.url).pathname);
const rows = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').map(l => l.split('\t'));
const outFile = process.argv[3];
const THROTTLE = !!process.env.THROTTLE, RUNS = +(process.env.RUNS || 1);
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const port = +(process.env.PORT || 9401);
const proc = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${dir}/prof-${port}`,
  '--no-first-run', '--no-default-browser-check', '--hide-scrollbars', '--lang=ja', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
const lim = (p, ms, what) => Promise.race([p, new Promise((_, rj) => setTimeout(() => rj(new Error('時間切れ: ' + what)), ms))]);
async function waitUp() { for (let i = 0; i < 80; i++) { try { const r = await fetch(`http://127.0.0.1:${port}/json/version`); if (r.ok) return; } catch {} await sleep(250); } throw new Error('chrome did not start'); }
function connect(wsUrl) {
  return new Promise((resolve, reject) => {
    const ws = new WebSocket(wsUrl); let id = 0; const pend = new Map(); const subs = [];
    ws.onopen = () => resolve({
      send(method, params = {}) { const i = ++id; ws.send(JSON.stringify({ id: i, method, params })); return new Promise((res, rej) => pend.set(i, { res, rej })); },
      on(fn) { subs.push(fn); }, clear() { subs.length = 0; }, close() { ws.close(); }
    });
    ws.onerror = reject;
    ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && pend.has(d.id)) { const p = pend.get(d.id); pend.delete(d.id); d.error ? p.rej(new Error(d.error.message)) : p.res(d.result); } else if (d.method) for (const f of subs) f(d.method, d.params); };
  });
}

const preload = `
window.__cls = 0; window.__lcp = null;
try {
  new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__cls += e.value; }).observe({ type: 'layout-shift', buffered: true });
  new PerformanceObserver(l => { for (const e of l.getEntries()) window.__lcp = { t: Math.round(e.startTime), size: e.size, tag: e.element ? e.element.nodeName : null, url: e.url || null }; }).observe({ type: 'largest-contentful-paint', buffered: true });
} catch (e) {}
`;

// 開いた直後（下に送る前）に読む値
const early = () => {
  const nav = performance.getEntriesByType('navigation')[0];
  const fcp = performance.getEntriesByName('first-contentful-paint')[0];
  return { lcp: window.__lcp, cls: Math.round(window.__cls * 1000) / 1000, fcp: fcp ? Math.round(fcp.startTime) : null,
    ttfb: nav ? Math.round(nav.responseStart) : null, dcl: nav ? Math.round(nav.domContentLoadedEventEnd) : null, load: nav ? Math.round(nav.loadEventEnd) : null };
};

const probe = async () => {
  const q = (s, r = document) => r.querySelector(s), qa = (s, r = document) => [...r.querySelectorAll(s)];
  const meta = n => { const e = q(`meta[name="${n}"],meta[property="${n}"]`); return e ? e.getAttribute('content') : null; };
  const txt = e => e ? (e.textContent || '').replace(/\s+/g, ' ').trim() : null;
  const vis = e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'; };
  const G = {};
  G.url = location.href; G.title = document.title; G.lang = document.documentElement.lang; G.viewport = meta('viewport');
  G.desc = meta('description'); G.robots = meta('robots');
  G.canonical = q('link[rel="canonical"]') ? q('link[rel="canonical"]').href : null;
  G.og = {}; for (const k of ['og:title', 'og:description', 'og:type', 'og:image', 'og:site_name', 'article:published_time', 'article:modified_time', 'twitter:card']) G.og[k] = meta(k);
  G.feed = qa('link[rel="alternate"][type*="rss"],link[rel="alternate"][type*="atom"]').length;
  // 見出し
  const h1s = qa('h1'); G.h1 = h1s.map(e => ({ t: txt(e), vis: vis(e), img: !!q('img', e), imgAlt: q('img', e) ? q('img', e).getAttribute('alt') : null }));
  // 構造化データ
  const flat = (o, out) => { if (Array.isArray(o)) o.forEach(x => flat(x, out)); else if (o && typeof o === 'object') { if (o['@graph']) flat(o['@graph'], out); if (o['@type']) out.push(o); } };
  const lds = []; G.ldBlocks = 0; G.ldParseError = 0;
  for (const e of qa('script[type="application/ld+json"]')) { G.ldBlocks++; try { flat(JSON.parse(e.textContent), lds); } catch (err) { G.ldParseError++; } }
  const tys = o => [].concat(o['@type'] || []);
  G.ldTypes = [...new Set(lds.flatMap(tys))];
  const art = lds.find(o => tys(o).some(t => /Article|BlogPosting|NewsArticle|TechArticle/.test(t)));
  const aut = a => [].concat(a || []).map(x => typeof x === 'string' ? { type: 'text', name: true, url: false } : { type: [].concat(x['@type'] || '?').join(','), name: !!x.name, url: !!x.url });
  G.ldArticle = art ? { type: tys(art).join(','), headline: art.headline || null, datePublished: art.datePublished || null, dateModified: art.dateModified || null, author: aut(art.author), image: !!art.image, publisher: !!art.publisher, mainEntityOfPage: !!art.mainEntityOfPage } : null;
  const bcl = lds.find(o => tys(o).includes('BreadcrumbList'));
  G.ldBreadcrumb = bcl ? [].concat(bcl.itemListElement || []).length : 0;
  G.microBreadcrumb = qa('[itemtype*="BreadcrumbList"]').length;
  G.microArticle = qa('[itemtype*="Article"],[itemtype*="BlogPosting"]').length;
  // 本文の範囲：h1 を含む article か main。なければ body
  const h1v = h1s.find(vis) || h1s[0];
  let root = h1v ? (h1v.closest('article') || h1v.closest('main') || h1v.closest('[role="main"]')) : null;
  if (!root) root = q('main') || q('[role="main"]') || q('article') || document.body;
  G.rootHow = 'h1 を含む article／main';
  const OVER = { 'iot.softbank.jp': '.c-blogSingle-main' };
  if (OVER[location.host] && q(OVER[location.host])) { root = q(OVER[location.host]); G.rootHow = 'サイトごとの指定'; }
  else if (root === document.body || root.nodeName === 'MAIN') {
    // 長い段落の8割以上を含む、いちばん小さい入れ物を本文とみなす
    const ps = qa('p,li,td').filter(e => !e.closest('header,nav,footer,aside') && (txt(e) || '').length >= 60 && !q('p,li,td', e));
    const total = ps.reduce((a, e) => a + txt(e).length, 0);
    if (ps.length >= 3) {
      const cnt = new Map();
      for (const e of ps) { const L = txt(e).length; for (let a = e.parentElement; a && a !== document.documentElement; a = a.parentElement) cnt.set(a, (cnt.get(a) || 0) + L); }
      let best = null;
      for (const [el, v] of cnt) if (v >= total * 0.8 && (!best || best.contains(el))) best = el;
      if (best && best !== document.body) { root = best; G.rootHow = '長い段落の8割を含む入れ物'; }
    }
    if (root === document.body && h1v) {
      const all = (document.body.innerText || '').replace(/\s+/g, '').length;
      for (let a = h1v.parentElement; a && a !== document.body; a = a.parentElement) if ((a.innerText || '').replace(/\s+/g, '').length >= all * 0.6) { root = a; G.rootHow = 'h1 から上にたどり、文字の6割を含む入れ物'; break; }
    }
  }
  G.rootTag = root.nodeName + (root.className ? '.' + String(root.className).split(' ')[0] : '');
  G.rootIsBody = root === document.body;
  // 本文の範囲の中でも、関連記事・パンくず・共有ボタンなどの部品は数えない（どのサイトにも同じ決まり）
  const EXSEL = 'nav,aside,footer,[class*="related" i],[class*="recommend" i],[class*="ranking" i],[class*="breadcrumb" i],[class*="share" i],[class*="sns" i],[class*="sidebar" i],[class*="widget" i],[class*="experiencefragment" i],[class*="pagination" i],[class*="pager" i],[class*="comment" i],[class*="popular" i],[class*="newarticle" i],[class*="latest" i]';
  const exAll = qa(EXSEL, root); const exTop = exAll.filter(x => !exAll.some(y => y !== x && y.contains(x)));
  const inEx = e => exTop.some(x => x.contains(e));
  const len = e => (e.innerText || '').replace(/\s+/g, '').length;
  const qr = sel => qa(sel, root).filter(e => !inEx(e));
  G.wordsAll = len(root);
  G.words = G.wordsAll - exTop.reduce((a, x) => a + len(x), 0);
  G.excluded = exTop.map(x => x.nodeName + (x.className ? '.' + String(x.className).split(' ')[0] : '') + ':' + len(x)).slice(0, 12);
  G.headings = { h2: qr('h2').length, h3: qr('h3').length, h4: qr('h4').length };
  G.tables = qr('table').length; G.lists = qr('ul,ol').length; G.iframes = qr('iframe').length; G.video = qr('video').length;
  const rimgs = qr('img').filter(e => { const r = e.getBoundingClientRect(); return r.width >= 100 && r.height >= 60; });
  G.imgs = { n: rimgs.length, altMissing: rimgs.filter(e => !e.hasAttribute('alt')).length, altEmpty: rimgs.filter(e => e.getAttribute('alt') === '').length,
    wh: rimgs.filter(e => e.getAttribute('width') && e.getAttribute('height')).length,
    srcset: rimgs.filter(e => e.getAttribute('srcset') || (e.closest('picture') && q('source', e.closest('picture')))).length,
    lazy: rimgs.filter(e => e.getAttribute('loading') === 'lazy').length };
  // 本文のリンク
  const la = qr('a[href]').filter(a => !/^(#|javascript:|mailto:|tel:)/i.test(a.getAttribute('href')));
  const base = h => h.split('.').slice(-2).join('.');
  G.links = { total: la.length, internal: la.filter(a => a.host === location.host).length, sameCompany: la.filter(a => a.host !== location.host && base(a.host) === base(location.host)).length, external: la.filter(a => base(a.host) !== base(location.host)).length };
  G.toc = qr('a[href^="#"]').filter(a => a.getAttribute('href').length > 1).length;
  // 日付・著者・パンくず・関連記事・カテゴリ（画面）
  const body = document.body.innerText || '';
  G.dateLabels = [...new Set((body.match(/(公開日|更新日|最終更新日?|投稿日|掲載日|作成日|公開：|更新：|公開:|更新:)/g) || []))];
  G.dateCtx = (body.match(/[^\n]{0,10}(公開日|更新日|最終更新|投稿日|掲載日)[^\n]{0,24}/g) || []).slice(0, 3);
  G.timeEls = qa('time').length; G.timeDatetime = qa('time[datetime]').length;
  G.dateTexts = (body.slice(0, 4000).match(/20\d{2}[年.\/-]\s?\d{1,2}[月.\/-]\s?\d{1,2}日?/g) || []).slice(0, 3);
  G.authorWords = [...new Set((body.match(/(この記事を書いた人|執筆者?|著者|ライター|監修者?|編集部|寄稿|プロフィール)/g) || []))];
  G.authorLinks = qa('a[href*="/author"],a[href*="/writer"],a[href*="/authors"],a[href*="/member"],a[href*="/profile"],a[href*="/people"]').length;
  const bcEl = qa('[class*="breadcrumb" i],[id*="breadcrumb" i],[aria-label*="パンくず"],[aria-label*="breadcrumb" i],[class*="pankuzu" i],[class*="topicpath" i],[class*="topic-path" i],[class*="Bread"]').filter(vis)[0];
  G.bread = bcEl ? { links: qa('a[href]', bcEl).length, text: txt(bcEl).slice(0, 120), inNav: !!bcEl.closest('nav') || bcEl.nodeName === 'NAV' } : null;
  G.relatedHeads = qa('h2,h3,h4,p,div,span,dt').filter(e => e.children.length === 0 && /^(関連記事|関連する記事|あわせて読みたい|合わせて読みたい|おすすめ記事|関連コラム|関連リンク|関連情報|人気記事|こちらの記事も|関連するコラム|関連ページ)/.test(txt(e) || '')).map(txt).slice(0, 4);
  G.catTagLinks = [...new Set(qa('a[href]').map(a => a.getAttribute('href')).filter(h => /categor|\/tag|tags\/|topics\/|keyword|\/theme|\/genre/i.test(h)))].length;
  G.cta = [...new Set(la.map(a => txt(a) || '').filter(t => /(資料請求|資料ダウンロード|資料をダウンロード|ダウンロード|お問い合わせ|問い合わせ|無料相談|お見積|申し込|無料で|デモ|ホワイトペーパー|ebook|お役立ち資料)/i.test(t)).map(t => t.slice(0, 30)))].slice(0, 6);
  G.faqHeads = qr('h2,h3').filter(e => /(よくある質問|FAQ|Q&A|Ｑ＆Ａ)/i.test(txt(e) || '')).length;
  G.summaryHeads = qr('h2,h3').filter(e => /^(まとめ|おわりに|最後に|さいごに)/.test(txt(e) || '')).length;
  // 先頭の画像：本文の範囲で、いちばん上にある大きい画像
  const vw = innerWidth;
  const cand = qr('img').filter(e => { const r = e.getBoundingClientRect(); return r.width >= vw * 0.5 && r.height >= 80 && !e.closest('nav,footer'); })
    .map(e => ({ e, top: e.getBoundingClientRect().top + scrollY })).sort((a, b) => a.top - b.top);
  const hero = cand[0] ? cand[0].e : null;
  const im = e => { const r = e.getBoundingClientRect(); const pic = e.closest('picture'); return { src: e.currentSrc || e.src, alt: e.getAttribute('alt'), hasAlt: e.hasAttribute('alt'), w: e.getAttribute('width'), h: e.getAttribute('height'), srcset: !!e.getAttribute('srcset'), sizes: e.getAttribute('sizes'), picture: !!(pic && q('source', pic)), loading: e.getAttribute('loading'), fetchpriority: e.getAttribute('fetchpriority'), decoding: e.getAttribute('decoding'), realW: e.naturalWidth, realH: e.naturalHeight, shownW: Math.round(r.width), shownH: Math.round(r.height), top: Math.round(r.top + scrollY) }; };
  G.hero = hero ? im(hero) : null;
  if (G.hero && G.hero.src && !/^data:/.test(G.hero.src)) { try { const t = new Image(); t.src = G.hero.src; await Promise.race([t.decode(), new Promise((_, rj) => setTimeout(() => rj(new Error('timeout')), 6000))]); G.hero.fileW = t.naturalWidth; G.hero.fileH = t.naturalHeight; } catch (e) { G.hero.fileW = null; } }
  G.h1Chain = []; for (let a = h1v; a && a !== document.documentElement && G.h1Chain.length < 9; a = a.parentElement) G.h1Chain.push(a.nodeName + (a.className ? '.' + String(a.className).split(' ')[0] : '') + ':' + (a.innerText || '').replace(/\s+/g, '').length); G.dpr = devicePixelRatio; G.vw = vw;
  G.docH = document.documentElement.scrollHeight; G.hscroll = document.documentElement.scrollWidth > innerWidth + 1;
  const p0 = qr('p').find(e => (txt(e) || '').length > 40 && vis(e)); G.pFont = p0 ? getComputedStyle(p0).fontSize : null; G.pLine = p0 ? getComputedStyle(p0).lineHeight : null;
  G.domNodes = qa('*').length;
  return G;
};

await waitUp();
const res = await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: 'PUT' });
const tab = await res.json();
const c = await connect(tab.webSocketDebuggerUrl);
await c.send('Page.enable'); await c.send('Runtime.enable'); await c.send('Network.enable');
await c.send('Network.setCacheDisabled', { cacheDisabled: true });
await c.send('Emulation.setDeviceMetricsOverride', { width: 375, height: 812, deviceScaleFactor: 2, mobile: true });
await c.send('Emulation.setUserAgentOverride', { userAgent: 'Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36' });
await c.send('Emulation.setTouchEmulationEnabled', { enabled: true });
if (THROTTLE) {
  await c.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 1.6 * 1024 * 1024 / 8 * 0.9, uploadThroughput: 750 * 1024 / 8 * 0.9 });
  await c.send('Emulation.setCPUThrottlingRate', { rate: 4 });
}
await c.send('Page.addScriptToEvaluateOnNewDocument', { source: preload });

const out = [];
const bucket = t => ({ Image: 'img', Script: 'js', Stylesheet: 'css', Font: 'font', Document: 'doc', Media: 'media', XHR: 'xhr', Fetch: 'xhr' }[t] || 'other');
for (const [site, url, kind] of rows) {
  for (let run = 1; run <= RUNS; run++) {
    const net = {}; let mainReq = null, loaded = false;
    c.clear();
    c.on((m, p) => {
      if (m === 'Network.requestWillBeSent') { if (!mainReq && p.type === 'Document') mainReq = p.requestId; net[p.requestId] = { url: p.request.url, type: p.type, redir: (net[p.requestId]?.redir || []).concat(p.redirectResponse ? [{ s: p.redirectResponse.status, from: p.redirectResponse.url }] : []) }; }
      if (m === 'Network.responseReceived' && net[p.requestId]) { const h = {}; for (const [k, v] of Object.entries(p.response.headers)) h[k.toLowerCase()] = v; Object.assign(net[p.requestId], { status: p.response.status, mime: p.response.mimeType, ce: h['content-encoding'] || null, cc: h['cache-control'] || null, lm: h['last-modified'] || null, xrobots: h['x-robots-tag'] || null, hsts: !!h['strict-transport-security'], proto: p.response.protocol, server: h['server'] || null, gen: h['x-powered-by'] || null }); }
      if (m === 'Network.loadingFinished' && net[p.requestId]) net[p.requestId].bytes = p.encodedDataLength;
      if (m === 'Page.loadEventFired') loaded = true;
    });
    const sum = () => { const s = { n: 0, bytes: 0 }; const host = new URL(url).host.split('.').slice(-2).join('.'); s.third = 0; for (const r of Object.values(net)) { if (!/^https?:/.test(r.url)) continue; s.n++; s.bytes += r.bytes || 0; const b = bucket(r.type); s[b] = (s[b] || 0) + (r.bytes || 0); s[b + 'N'] = (s[b + 'N'] || 0) + 1; try { if (new URL(r.url).host.split('.').slice(-2).join('.') !== host) s.third++; } catch {} } return s; };
    let r = { site, reqUrl: url, kind: kind || 'article', run };
    try {
      await lim(c.send('Page.stopLoading'), 8000, '前のページを止める').catch(() => {});
      await lim(c.send('Page.navigate', { url: 'about:blank' }), 15000, '空のページ').catch(() => {});
      await sleep(500); loaded = false;
      await lim(c.send('Page.navigate', { url }), 30000, 'ページを開く');
      for (let i = 0; i < (THROTTLE ? 180 : 140) && !loaded; i++) await sleep(250);
      await sleep(THROTTLE ? 3000 : 2500);
      const ev0 = await lim(c.send('Runtime.evaluate', { expression: `(${early.toString()})()`, returnByValue: true }), 20000, '時刻の読み取り');
      r.timing = ev0.result.value; r.loaded = loaded; r.netEarly = sum();
      if (!THROTTLE) {
        await lim(c.send('Runtime.evaluate', { expression: `(async()=>{const H=Math.min(document.documentElement.scrollHeight,60000);for(let y=0;y<H;y+=700){scrollTo(0,y);await new Promise(r=>setTimeout(r,50));}scrollTo(0,0);})()`, awaitPromise: true }), 30000, '下まで送る');
        await sleep(1200);
        const ev = await lim(c.send('Runtime.evaluate', { expression: `(${probe.toString()})()`, returnByValue: true, awaitPromise: true }), 40000, '読み取り');
        r.G = ev.result.value || null; if (!r.G) r.error = JSON.stringify(ev.exceptionDetails || ev.result).slice(0, 400);
        r.netAll = sum();
        if (process.env.DEBUG_JS) { const d = await c.send('Runtime.evaluate', { expression: process.env.DEBUG_JS, returnByValue: true }); r.debug = d.result.value; }
        if (r.G && r.G.hero) { const hit = Object.values(net).find(x => x.url === r.G.hero.src); r.heroBytes = hit ? hit.bytes : null; r.heroMime = hit ? hit.mime : null; }
      }
      if (r.timing && r.timing.lcp && r.timing.lcp.url) { const hit = Object.values(net).find(x => x.url === r.timing.lcp.url); r.lcpBytes = hit ? hit.bytes : null; }
      const m = mainReq ? net[mainReq] : null;
      r.doc = m ? { status: m.status, finalUrl: m.url, redir: m.redir, ce: m.ce, cc: m.cc, lm: m.lm, xrobots: m.xrobots, hsts: m.hsts, proto: m.proto, server: m.server, gen: m.gen, bytes: m.bytes } : null;
    } catch (e) { r.error = String(e).slice(0, 300); }
    out.push(r);
    process.stderr.write(`${out.length} ${site} run${run} ${url} st=${r.doc?.status} lcp=${r.timing?.lcp?.t} words=${r.G?.words} ld=${r.G?.ldTypes?.join('/')} ${r.error || ''}\n`);
    fs.writeFileSync(outFile, JSON.stringify(out));
  }
}
c.close(); proc.kill();
process.exit(0);
