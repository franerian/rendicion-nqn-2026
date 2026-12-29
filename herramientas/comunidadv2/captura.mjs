// Captura las pantallas de /comunidadv2 en Chrome sin cabeza y avisa desbordes .
// Uso: node captura.mjs <salida> <ancho> <alto> <url> [desde] [hasta]
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const [, , out, Ws, Hs, url, a = '1', b = '20'] = process.argv;
const W = +Ws, H = +Hs, PORT = 20000 + (process.pid % 20000), prof = path.join(out, '.perfil-' + process.pid);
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
let id = 0; const pend = new Map(), errores = [];
ws.onmessage = (e) => {
  const m = JSON.parse(e.data);
  if (m.id && pend.has(m.id)) { pend.get(m.id)(m.result); pend.delete(m.id); }
  else if (m.method === 'Runtime.exceptionThrown') errores.push(m.params.exceptionDetails.text);
  else if (m.method === 'Network.responseReceived' && m.params.response.status >= 400) errores.push(m.params.response.status + ' ' + m.params.response.url);
};
const send = (method, params = {}) => new Promise((ok) => { const i = ++id; pend.set(i, ok); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async (expression) => (await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true })).result.value;
await send('Page.enable'); await send('Runtime.enable'); await send('Network.enable');
await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: W < 720 });
if (process.env.REDUCIDO) await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: 'reduce' }] });
await send('Page.navigate', { url });
await sleep(3000);
await ev('document.fonts.ready.then(()=>1)');

const MEDIR = `(()=>{const s=document.querySelectorAll('main > *')[__N__-1],box=s.getBoundingClientRect(),mal=[];
 const w=document.createTreeWalker(s,NodeFilter.SHOW_TEXT);let t;
 while(t=w.nextNode()){const x=t.textContent.trim();if(!x)continue;const e=t.parentElement;if(e.closest('svg,script,style'))continue;
  const rg=document.createRange();rg.selectNodeContents(t);
  for(const r of rg.getClientRects()){if(r.left<-1||r.right>innerWidth+1)mal.push('fuera: '+x.slice(0,30));}}
 if(document.documentElement.scrollWidth>innerWidth+1)mal.push('scroll horizontal');
 return {alto:Math.round(box.height),mal:[...new Set(mal)]};})()`;

for (let n = +a; n <= +b; n++) {
  await ev(`(()=>{const s=document.querySelectorAll('main > *')[${n - 1}];window.scrollTo({top:s.offsetTop,behavior:'auto'});})()`);
    await sleep(Number(process.env.ESPERA || 2400));
  const m = await ev(MEDIR.replace('__N__', n));
  const alta = m.alto > H + 2;
  const shot = await send('Page.captureScreenshot', { format: 'jpeg', quality: 86, captureBeyondViewport: alta,
    ...(alta ? { clip: { x: 0, y: await ev('window.scrollY'), width: W, height: m.alto, scale: 1 } } : {}) });
  fs.writeFileSync(path.join(out, String(n).padStart(2, '0') + '.jpg'), Buffer.from(shot.data, 'base64'));
  if (m.mal.length || alta) console.log(`#${n}${alta ? ' (alto ' + m.alto + ')' : ''}: ${m.mal.slice(0, 6).join(' | ')}`);
}
console.log('errores:', errores.length ? [...new Set(errores)].slice(0, 8).join(' | ') : 'ninguno');
process.exit(0);
