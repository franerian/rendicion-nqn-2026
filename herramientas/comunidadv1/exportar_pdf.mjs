// PDF de /comunidadv1: una página por pantalla (2160×1080 al doble) + las 5 placas de consulta (teclas 1 a 5).
// Deja las capturas y meta.json en el formato de herramientas/pdf/build_pdf.py, que arma el PDF.
// Uso: node exportar_pdf.mjs <carpeta> <url>
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const [, , out, url] = process.argv;
const W = 2160, H = 1080, PORT = 20000 + (process.pid % 20000), prof = path.join(out, '.perfil');
fs.mkdirSync(out, { recursive: true });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', [
  '--headless=new', `--remote-debugging-port=${PORT}`, `--user-data-dir=${prof}`, '--no-first-run', '--hide-scrollbars',
  '--mute-audio', '--autoplay-policy=no-user-gesture-required', `--window-size=${W},${H}`, 'about:blank'], { stdio: 'ignore' });
process.on('exit', () => chrome.kill('SIGKILL'));
for (let i = 0; i < 80; i++) { try { if ((await fetch(`http://127.0.0.1:${PORT}/json/version`)).ok) break; } catch { /* aún no */ } await sleep(250); }
const page = (await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json()).find((t) => t.type === 'page');
const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise((r) => { ws.onopen = r; });
let id = 0; const pend = new Map();
ws.onmessage = (e) => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m.result); pend.delete(m.id); } };
const send = (method, params = {}) => new Promise((ok) => { const i = ++id; pend.set(i, ok); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async (expression) => (await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true })).result.value;
await send('Page.enable'); await send('Runtime.enable');
await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 2, mobile: false });
await send('Page.navigate', { url });
await sleep(3500);
await ev('document.fonts.ready.then(()=>1)');
// sin barra de avance y con los cuadros de frente (no girando)
await ev(`(()=>{const s=document.createElement('style');s.textContent='.avance{visibility:hidden!important}.giro-in{transform:none!important;transition:none!important}.giro .dorso{visibility:hidden!important}';document.head.appendChild(s)})()`);

// el extractor de texto es el mismo del informe
const cap = fs.readFileSync(new URL('../pdf/cdp-pdf-capture.mjs', import.meta.url), 'utf8');
const desde = cap.indexOf('const TEXTS = `') + 'const TEXTS = `'.length;
const WORDS = new Function('return `' + cap.slice(desde, cap.indexOf('`;', desde)) + '`')();

const slug = (s) => s.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim().split(' ').slice(0, 6).join('-');
const meta = [], titulos = [];
const SOLO = process.env.SOLO ? process.env.SOLO.split(' ').map(Number) : null; let SOLO_N = 0;   // SOLO="14 22": rehace solo esas capturas (sPP.png) sin tocar meta.json

// deja los videos visibles quietos en un cuadro fijo y las imágenes cargadas
const quieto = (sel, t) => ev(`(async()=>{const s=${sel};
  const imgs=[...s.querySelectorAll('img')];imgs.forEach(i=>{i.loading='eager'});
  for(let k=0;k<60&&!imgs.every(i=>i.complete&&i.naturalWidth>0);k++)await new Promise(r=>setTimeout(r,250));
  await Promise.all(imgs.map(i=>Promise.race([i.decode().catch(()=>{}),new Promise(r=>setTimeout(r,3000))])));
  for(const v of s.querySelectorAll('video')){
    if(!v.src)v.src=v.getAttribute('data-src');
    if(v.readyState<2)await new Promise(r=>{v.addEventListener('loadeddata',r,{once:true});setTimeout(r,8000)});
    v.controls=false;v.pause();
    await new Promise(r=>{v.addEventListener('seeked',r,{once:true});v.currentTime=Math.min(${t},(v.duration||${t})-.2);setTimeout(r,4000)});
  }
  return s.querySelectorAll('video').length})()`);

async function foto(sel, titulo, links) {
  const n = SOLO ? SOLO_N : meta.length + 1;
  await sleep(350);
  const shot = await send('Page.captureScreenshot', { format: 'png' });
  fs.writeFileSync(path.join(out, `s${String(n).padStart(2, '0')}.png`), Buffer.from(shot.data, 'base64'));
  const words = JSON.parse(await ev(WORDS));
  if (!SOLO) meta.push({ n, hash: `#${String(n).padStart(2, '0')}-${slug(titulo)}`, words, links: links || [] });
  if (!SOLO) titulos.push(titulo);
  console.log(n, titulo, words.length, 'palabras');
}

const total = await ev(`document.querySelectorAll('.sl').length`);
for (let k = 0; k < total; k++) {
  if (SOLO && !SOLO.includes(k + 1)) continue;
  SOLO_N = k + 1;
  const sel = `document.querySelectorAll('.sl')[${k}]`;
  await ev(`window.scrollTo({top:${sel}.offsetTop,behavior:'auto'})`);
  await sleep(SOLO ? 6000 : 2600);
  await quieto(sel, 2.4);
  if (SOLO) await sleep(2500);
  await foto(sel, await ev(`${sel}.getAttribute('aria-label')`));
}
if (SOLO) process.exit(0);
const CONSULTA = { 1: 'De Vaca Muerta al campo', 2: 'Fondos Soberanos Provinciales', 3: 'Cuadro del RIGI 2027 a 2030', 4: 'Video · Energía al mundo', 5: 'Video · Nuevos accesos' };
for (const k of Object.keys(CONSULTA)) {
  await ev(`window.dispatchEvent(new KeyboardEvent('keydown',{key:'${k}',bubbles:true}))`);
  await sleep(2400);
  const sel = `document.querySelector('.placa.ver')`;
  await quieto(sel, 12);
  const links = JSON.parse(await ev(`JSON.stringify([...${sel}.querySelectorAll('video')].map(v=>{const r=v.getBoundingClientRect();return {kind:'video',src:v.getAttribute('data-src'),title:'${CONSULTA[k]}',rect:[r.left,r.top,r.right,r.bottom]}}))`));
  await foto(sel, CONSULTA[k], links);
  await ev(`window.dispatchEvent(new KeyboardEvent('keydown',{key:'${k}',bubbles:true}))`);
  await sleep(500);
}
fs.writeFileSync(path.join(out, 'meta.json'), JSON.stringify(meta));
fs.writeFileSync(path.join(out, 'titulos.html'), titulos.map((t) => `<i data-name="${t.replace(/"/g, '&quot;')}"></i>`).join('\n'));
process.exit(0);
