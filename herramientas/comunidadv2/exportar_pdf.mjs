// PDF de /comunidadv2: una página por placa (2160×1080 al doble); los videos van como cuadro fijo con enlace al video publicado.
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
// la versión de 26 placas anima al entrar: se pide «reducir movimiento» para capturar cada placa ya armada (estado final)
await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: 'reduce' }] });
await send('Page.navigate', { url });
await sleep(3500);
await ev('document.fonts.ready.then(()=>1)');
// sin barra de avance y con los cuadros de frente (no girando)
await ev(`(()=>{const s=document.createElement('style');s.textContent='.avance,.num,.up{visibility:hidden!important}.giro-in{transform:none!important;transition:none!important}.giro .dorso{visibility:hidden!important}';document.head.appendChild(s)})()`);

// el extractor de texto es el mismo del informe
const cap = fs.readFileSync(new URL('../pdf/cdp-pdf-capture.mjs', import.meta.url), 'utf8');
const desde = cap.indexOf('const TEXTS = `') + 'const TEXTS = `'.length;
const WORDS = new Function('return `' + cap.slice(desde, cap.indexOf('`;', desde)) + '`')();

const slug = (s) => s.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim().split(' ').slice(0, 6).join('-');
const meta = [], titulos = [];

// deja los videos visibles quietos en un cuadro fijo y las imágenes cargadas
const quieto = (sel, t) => ev(`(async()=>{const s=${sel};
  await Promise.all([...s.querySelectorAll('img')].map(i=>{i.loading='eager';return i.decode().catch(()=>{})}));
  for(const v of s.querySelectorAll('video')){
    v.preload='auto';if(!v.src)v.src=v.getAttribute('data-src');
    if(v.readyState<2)await new Promise(r=>{v.addEventListener('loadeddata',r,{once:true});setTimeout(r,8000)});
    v.controls=false;v.pause();
    await new Promise(r=>{v.addEventListener('seeked',r,{once:true});v.currentTime=Math.min(${t},(v.duration||${t})-.2);setTimeout(r,4000)});
  }
  return s.querySelectorAll('video').length})()`);

async function foto(sel, titulo, links) {
  const n = meta.length + 1;
  await sleep(350);
  const shot = await send('Page.captureScreenshot', { format: 'png' });
  fs.writeFileSync(path.join(out, `s${String(n).padStart(2, '0')}.png`), Buffer.from(shot.data, 'base64'));
  const words = JSON.parse(await ev(WORDS));
  meta.push({ n, hash: `#${String(n).padStart(2, '0')}-${slug(titulo)}`, words, links: links || [] });
  titulos.push(titulo);
  console.log(n, titulo, words.length, 'palabras');
}

const total = await ev(`document.querySelectorAll('main > *').length`);
const NOMBRES = JSON.parse(await ev(`JSON.stringify([...document.querySelectorAll('main > *')].map((s,i)=>s.getAttribute('aria-label')||(s.querySelector('h1,h2')||{}).innerText||('Placa '+(i+1))))`));
for (let k = 0; k < total; k++) {
  const sel = `document.querySelectorAll('main > *')[${k}]`;
  await ev(`window.scrollTo({top:${sel}.offsetTop,behavior:'auto'})`);
  const aulas = await ev(`!!${sel}.querySelector('#aulas')`);
  await sleep(aulas ? 6400 : 2600);   // «aulas»: esperar a que los tráileres formen la escuela
  await quieto(sel, 2.4);
  const links = JSON.parse(await ev(`JSON.stringify([...${sel}.querySelectorAll('video')].map(v=>{const r=v.getBoundingClientRect();const f=v.closest('figure');return {kind:'video',src:v.getAttribute('src'),title:(f&&f.querySelector('figcaption')?f.querySelector('figcaption').textContent:'Video'),rect:[r.left,r.top,r.right,r.bottom]}}))`));
  const alto = await ev(`Math.round(${sel}.getBoundingClientRect().height)`);
  if (alto > H + 2) console.log('AVISO placa', k + 1, 'más alta que la ventana:', alto);
  await foto(sel, NOMBRES[k].replace(/\s+/g, ' ').trim(), links);
}
fs.writeFileSync(path.join(out, 'meta.json'), JSON.stringify(meta));
fs.writeFileSync(path.join(out, 'titulos.html'), titulos.map((t) => `<i data-name="${t.replace(/"/g, '&quot;')}"></i>`).join('\n'));
process.exit(0);
