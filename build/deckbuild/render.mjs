// デッキのファイルを1枚のページに並べ、各スライドを撮って、はみ出しを数え、PDF を書き出す
// 使い方: node render.mjs [--pdf out.pdf] [--only id,id]
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const here = path.dirname(new URL(import.meta.url).pathname);
const deck = path.resolve(here, '../deck/project');
const out = path.join(here, 'out');
fs.mkdirSync(out, { recursive: true });
const args = process.argv.slice(2);
const pdfPath = args.includes('--pdf') ? args[args.indexOf('--pdf') + 1] : null;
const only = args.includes('--only') ? args[args.indexOf('--only') + 1].split(',') : null;

const BLOBS = {
  '12a22cde24e822ba24c25f0265938a22': 'c_date_iot.jpg',
  '10134d34cffbb69113fdbee606d5fd2f': 'c_date_sakura.jpg',
  'c3e7c72fc94c98f83c9e4ddadd87fa96': 'c_date_liskul.jpg',
  'f318811f31e57dfb2bcbb5dad2670f26': 'c_rel_iot.jpg',
  'eca211e0c08afc066a4230955539c062': 'c_rel_soracom.jpg',
  '715bbbb9d5795120a1a4c7c547e5817d': 'c_rel_kddi.jpg',
  '34cf0a193be20a0438fc677f7667b4c2': 'c_tag_iot.jpg',
  '488bb3e954e1343e173e514323544f5d': 'c_tag_soracom.jpg',
  '2f939c793b48076d277b57e2fb6ebb10': 'c_tag_sakura.jpg',
  'ed4ae15d291ec8cd58cb05f6fa25c47e': 'c_hero_iot.jpg',
  '45d2eb22e4192a667bf7527e05f0e74d': 'c_hero_kddi.jpg',
  '73b58eac6a7f80869410f16ef63fed91': 'c_hero_liskul.jpg',
  'f4d43c19718fbb0fbe1249e5f3eb6770': 'ex_image.jpg',
  '06f4b2df2ba3614ba76fbba19fe85b1f': 'ex_alt.jpg',
  '5d947b00fcfa8bed5251c602dc872096': 'ex_title.jpg',
  'b57be76a149eb8a77acb6553896878c3': 'b_date.jpg',
  '29872f081cf96ed5ae8478ab6d01cc99': 'b_related.jpg',
  '5821e2278ad6c4d118999eeece5a4d7e': 'b_bread.jpg',
  'e85966e404a962a741eddee2fa766ffc': 'b_newsend.jpg',
  '36495ad30dc708414b7c69a30a50e5e7': 'b_validator.jpg',
  '7812d8bf437e2d817393a825afc44bf6': 'b_mobile.jpg',
  'b23eced635ddda28dd8ca377f0789d23': 'b_meta.jpg',
  '8569045726d2433e9f6eedd6b266066e': 'b_cat.jpg',
  '03452600322d2f5f3d657c7531950fe1': 'b_pager.jpg',
  '2fa958aa4f2b4a0a665c6b168b7fe795': 'b_home.jpg',
  'b13684485cb7705f24f86ed2edd87cad': 'b_blog.jpg',
  'aec043cacaebf97631176b4dc2b591f4': 'b_heavy.jpg',
  'da70b828d356d0c9eaf90ec573975337': 'b_noalt.jpg',
  'a7bca56aa6f76c1e7869d438586100ad': 's_art_head.jpg',
  '37bee22c3d56bdffd318933b9dcc97db': 's_art_bottom.jpg',
  '42120d8eae02b9141147bd73bd9af754': 's_news_top.jpg',
  '18d26867aafa471111078ba836b6cc1b': 's_news_bottom.jpg',
  '97b63ed3ba6566a4db04c48617bedcd2': 's_validator.jpg',
  'bd8086a08e7ae3b1a9e6ba50c7dfc716': 's_mobile.jpg',
  'd8217668302779668c1cd659e71048ee': 's_meta.jpg',
  'ad8aeccf65c6356f39004b51770da9a9': 's_pager.jpg',
  '9e5604670359ef4a89ed43291d9945bf': 's_home.jpg',
  'ca26d0d88e252cde42c8d6f7a5c6030a': 's_blog.jpg',
};
const index = JSON.parse(fs.readFileSync(path.join(deck, 'deck.json'), 'utf8'));
const ids = index.order.filter(id => fs.existsSync(path.join(deck, 'slides', id + '.html')) && (!only || only.includes(id)));
const fonts = Object.values(index.faces).map(f => `<link rel="stylesheet" href="${f.href}">`).join('\n');
const base = `
* { margin: 0 }
body { font: 32px/1.2 sans-serif }
body > section { width: 1920px !important; height: 1080px !important; overflow: hidden !important; box-sizing: border-box !important; position: relative; isolation: isolate; break-after: page; }
section[hidden], aside, noscript { display: none !important }
h1 { font-size: 96px; font-weight: 600 }
h2 { font-size: 64px; font-weight: 600 }
h3 { font-size: 44px; font-weight: 600 }
p, li, h1, h2, h3, td, th { overflow-wrap: break-word; text-wrap: pretty }
@page { size: 1920px 1080px; margin: 0 }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
`;
let slides = ids.map(id => fs.readFileSync(path.join(deck, 'slides', id + '.html'), 'utf8')).join('\n');
slides = slides.replace(/\/_blob\/([0-9a-f]+)/g, (m, id) => 'file://' + path.join(here, 'img', BLOBS[id] || 'missing.jpg'));
const html = `<!doctype html><html lang="ja"><head><meta charset="utf-8">${fonts}<style>${base}</style><link rel="stylesheet" href="file://${path.join(deck, 'deck.css')}"></head><body>${slides}</body></html>`;
const page = path.join(here, 'page.html');
fs.writeFileSync(page, html);

const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const port = 9391;
const proc = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${here}/chrome-prof`,
  '--no-first-run', '--no-default-browser-check', '--hide-scrollbars', '--lang=ja', '--window-size=1920,1080', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
for (let i = 0; i < 80; i++) { try { const r = await fetch(`http://127.0.0.1:${port}/json/version`); if (r.ok) break; } catch {} await sleep(250); }
const tabs = await (await fetch(`http://127.0.0.1:${port}/json`)).json();
const ws = new WebSocket(tabs.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise(r => ws.onopen = r);
let n = 0; const pend = new Map();
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m.result || m.error); pend.delete(m.id); } };
const send = (method, params = {}) => new Promise(res => { const id = ++n; pend.set(id, res); ws.send(JSON.stringify({ id, method, params })); });

await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
await send('Page.navigate', { url: 'file://' + page });
await sleep(1500);
await send('Runtime.evaluate', { expression: 'document.fonts.ready.then(()=>1)', awaitPromise: true });
await sleep(1200);

// はみ出しの検査：本文は下の帯（y 920）より上、すべての箱はスライドの中、文字は箱の中
const check = await send('Runtime.evaluate', { returnByValue: true, expression: `(() => {
  const res = [];
  for (const s of document.querySelectorAll('body > section')) {
    const sr = s.getBoundingClientRect(); const bad = [];
    const hasFoot = !!s.querySelector(':scope > .foot');
    for (const el of s.querySelectorAll('*')) {
      const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
      const cls = (el.className || '').toString(); const tag = el.tagName.toLowerCase() + (cls ? '.' + cls.split(' ')[0] : '');
      const top = r.top - sr.top, bottom = r.bottom - sr.top, left = r.left - sr.left, right = r.right - sr.left;
      const pinned = getComputedStyle(el).position === 'absolute' || el.closest('.stack');
      if (bottom > 1080.5 || right > 1920.5 || left < -0.5 || top < -0.5) bad.push(tag + ' はスライドの外 (' + Math.round(right) + ',' + Math.round(bottom) + ')');
      else if (!pinned && hasFoot && bottom > 920.5) bad.push(tag + ' が下の帯に入る (下端 ' + Math.round(bottom) + ')');
      else if (!pinned && (right > 1792.5 || left < 127.5)) bad.push(tag + ' が左右の余白に入る (' + Math.round(left) + '–' + Math.round(right) + ')');
      if (el.scrollWidth > el.clientWidth + 1 && ['P','H1','H2','H3'].includes(el.tagName)) bad.push(tag + ' の文字が横にあふれる');
    }
    const fs = [...s.querySelectorAll('p,h1,h2,h3,li')].map(e => parseFloat(getComputedStyle(e).fontSize));
    if (fs.some(v => v < 24)) bad.push('24px 未満の文字がある');
    res.push({ id: s.id, bad: [...new Set(bad)].slice(0, 8) });
  }
  return res;
})()` });
const report = check.result.value;
let total = 0;
for (const r of report) { if (r.bad.length) { total += r.bad.length; console.log('✗ ' + r.id + '\n   ' + r.bad.join('\n   ')); } }
console.log(`検査: ${report.length} 枚中 ${report.filter(r => !r.bad.length).length} 枚が問題なし（指摘 ${total} 件）`);

for (let i = 0; i < ids.length; i++) {
  const shot = await send('Page.captureScreenshot', { format: 'jpeg', quality: 88, captureBeyondViewport: true, clip: { x: 0, y: i * 1080, width: 1920, height: 1080, scale: 0.5 } });
  fs.writeFileSync(path.join(out, String(i + 1).padStart(2, '0') + '_' + ids[i] + '.jpg'), Buffer.from(shot.data, 'base64'));
}
if (pdfPath) {
  console.log('PDF を書き出し中…');
  const t0 = Date.now();
  const pdf = await send('Page.printToPDF', { printBackground: true, preferCSSPageSize: true, transferMode: 'ReturnAsStream', paperWidth: 20, paperHeight: 11.25, marginTop: 0, marginBottom: 0, marginLeft: 0, marginRight: 0 });
  const chunks = [];
  for (;;) { const r = await send('IO.read', { handle: pdf.stream, size: 1 << 20 }); chunks.push(Buffer.from(r.data, r.base64Encoded ? 'base64' : 'utf8')); if (r.eof) break; }
  await send('IO.close', { handle: pdf.stream });
  fs.writeFileSync(pdfPath, Buffer.concat(chunks));
  console.log('書き出しにかかった時間: ' + Math.round((Date.now() - t0) / 1000) + '秒');
  console.log('PDF: ' + pdfPath + ' (' + Math.round(fs.statSync(pdfPath).size / 1024) + 'KB)');
}
ws.close(); proc.kill();
