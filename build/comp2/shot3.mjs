// 画面を撮って、指定した部品に赤枠と番号を付ける（Chrome を別プロファイルで headless 起動）
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const dir = path.dirname(new URL(import.meta.url).pathname);
const specs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const port = 9379;
const proc = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${dir}/chrome-prof-shot3`,
  '--no-first-run', '--no-default-browser-check', '--hide-scrollbars', '--lang=ja', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));

async function waitUp() {
  for (let i = 0; i < 60; i++) {
    try { const r = await fetch(`http://127.0.0.1:${port}/json/version`); if (r.ok) return; } catch {}
    await sleep(250);
  }
  throw new Error('chrome did not start');
}

function connect(wsUrl) {
  return new Promise((resolve, reject) => {
    const ws = new WebSocket(wsUrl); let id = 0; const pend = new Map(); const waiters = [];
    ws.onopen = () => resolve({
      send(method, params = {}) { const i = ++id; ws.send(JSON.stringify({ id: i, method, params })); return new Promise((res, rej) => pend.set(i, { res, rej })); },
      once(ev, ms = 30000) { return new Promise(res => { const t = setTimeout(() => res(null), ms); waiters.push({ ev, res: v => { clearTimeout(t); res(v); } }); }); },
      close() { ws.close(); }
    });
    ws.onerror = reject;
    ws.onmessage = m => {
      const d = JSON.parse(m.data);
      if (d.id && pend.has(d.id)) { const p = pend.get(d.id); pend.delete(d.id); d.error ? p.rej(new Error(d.error.message)) : p.res(d.result); }
      else if (d.method) { for (let i = waiters.length - 1; i >= 0; i--) if (waiters[i].ev === d.method) { waiters[i].res(d.params); waiters.splice(i, 1); } }
    };
  });
}

const markFn = (marks) => {
  const out = []; let minY = 1e9, maxY = 0;
  const layer = document.createElement('div');
  layer.style.cssText = 'position:absolute;left:0;top:0;width:0;height:0;z-index:2147483647;pointer-events:none';
  document.body.appendChild(layer);
  for (const m of marks) {
    let el = null;
    if (m.text) {
      const re = new RegExp(m.text); const vis = e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'; };
      const hits = [...document.querySelectorAll(m.within || 'body *')].filter(e => !/^(SCRIPT|STYLE|NOSCRIPT)$/.test(e.nodeName) && re.test((e.innerText || '').trim()) && vis(e) && ![...e.children].some(c => re.test((c.innerText || '').trim()) && vis(c)));
      el = hits[m.idx || 0] || null; for (let i = 0; el && i < (m.up || 0); i++) el = el.parentElement;
    } else el = document.querySelectorAll(m.sel)[m.idx || 0];
    if (!el) { out.push({ n: m.n, missing: true }); continue; }
    let r = el.getBoundingClientRect(); const pad = m.pad ?? 6;
    if (m.union) { const rs = [...document.querySelectorAll(m.sel)].map(e => e.getBoundingClientRect()).filter(q => q.width > 0); const l = Math.min(...rs.map(q => q.left)), t = Math.min(...rs.map(q => q.top)), ri = Math.max(...rs.map(q => q.right)), b = Math.max(...rs.map(q => q.bottom)); r = { left: l, top: t, width: ri - l, height: b - t }; }
    const x = r.left + scrollX - pad, y = r.top + scrollY - pad, w = (m.w || r.width) + pad * 2, h = (m.h || r.height) + pad * 2;
    const box = document.createElement('div');
    box.style.cssText = `position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;border:${m.bw || 4}px solid #C8102E;box-sizing:border-box`;
    const tag = document.createElement('div');
    tag.textContent = m.label;
    const below = m.place === 'below', right = m.place === 'right';
    tag.style.cssText = `position:absolute;white-space:nowrap;background:#C8102E;color:#fff;font:700 ${m.fs || 14}px/1.5 "Hiragino Sans","Hiragino Kaku Gothic ProN",sans-serif;padding:2px 8px;` +
      (m.align === 'right' ? `left:${x + w}px;top:${below ? y + h + 6 : y - ((m.fs || 14) * 1.5 + 10)}px;transform:translateX(-100%)` : right ? `left:${x + w + 8}px;top:${y}px` : below ? `left:${x}px;top:${y + h + 6}px` : `left:${x}px;top:${y - ((m.fs || 14) * 1.5 + 10)}px`);
    layer.appendChild(box); layer.appendChild(tag);
    minY = Math.min(minY, y - 34); maxY = Math.max(maxY, y + h + 34);
    const tr = tag.getBoundingClientRect(); out.push({ n: m.n, x, y, w, h, tx: tr.left + scrollX, ty: tr.top + scrollY, tw: tr.width, th: tr.height });
  }
  return { out, minY, maxY, docH: document.documentElement.scrollHeight, docW: document.documentElement.scrollWidth };
};

await waitUp();
const results = [];
for (const s of specs) {
  const t = await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: 'PUT' })).json();
  const c = await connect(t.webSocketDebuggerUrl);
  await c.send('Page.enable'); await c.send('Runtime.enable');
  const W = s.width || 1280, H = s.height || 1100, dsf = s.dsf || 2;
  await c.send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: dsf, mobile: !!s.mobile });
  if (s.mobile) await c.send('Emulation.setUserAgentOverride', { userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1' });
  const loaded = c.once('Page.loadEventFired', s.loadTimeout || 45000);
  await c.send('Page.navigate', { url: s.url });
  await loaded; await sleep(s.wait || 2500);
  const ev = async (expr) => (await c.send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true })).result.value;
  if (s.pre) await ev(s.pre);
  if (s.scrollText) { await ev(`(()=>{const re=new RegExp(${JSON.stringify(s.scrollText)});const e=[...document.querySelectorAll('h1,h2,h3,h4,p,div,span,dt,a')].find(e=>e.children.length===0&&re.test((e.textContent||'').trim()));if(e)e.scrollIntoView({block:'center'});})()`); await sleep(1800); }
  if (s.scrollSel) { await ev(`document.querySelectorAll(${JSON.stringify(s.scrollSel)})[${s.scrollIdx || 0}]?.scrollIntoView({block:'center'})`); await sleep(1500); }
  if (s.waitText) { for (let i = 0; i < (s.waitTextSec || 90); i++) { if (await ev(`document.body.innerText.includes(${JSON.stringify(s.waitText)})`)) break; await sleep(1000); } await sleep(2000); }
  let info = { out: [], minY: 0, maxY: H };
  if (s.marks) info = await ev(`(${markFn.toString()})(${JSON.stringify(s.marks)})`);
  const probe = s.probe ? await ev(s.probe) : undefined;
  let clip;
  if (s.clip) clip = s.clip;
  else if (s.clipSel) clip = await ev(`(()=>{const r=document.querySelector(${JSON.stringify(s.clipSel)}).getBoundingClientRect();return {x:0,y:r.top+scrollY-${s.clipPad ?? 20},width:${W},height:r.height+${(s.clipPad ?? 20) * 2}}})()`);
  else clip = { x: 0, y: Math.max(0, info.minY - (s.padTop ?? 20)), width: W, height: 0 };
  if (!clip.height) clip.height = Math.min(s.maxH || 900, info.maxY - clip.y + (s.padBottom ?? 20));
  if (s.clipH) clip.height = s.clipH;
  await ev(`window.scrollTo(0, ${Math.max(0, clip.y - (s.headerOffset ?? 0))})`); await sleep(900);
  const shot = await c.send('Page.captureScreenshot', { format: 'png', clip: { ...clip, scale: 1 }, captureBeyondViewport: true });
  const file = path.join(process.argv[3] || path.join(dir, 'big'), s.name + '.png');
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, Buffer.from(shot.data, 'base64'));
  results.push({ name: s.name, clip, marks: info.out, probe, bytes: fs.statSync(file).size });
  c.close();
  await fetch(`http://127.0.0.1:${port}/json/close/${t.id}`).catch(() => {});
}
console.log(JSON.stringify(results, null, 1));
proc.kill();
