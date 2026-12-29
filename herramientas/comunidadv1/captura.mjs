// Captura las pantallas de /comunidadv1 en Chrome sin cabeza y avisa desbordes y choques con el logo.
// Uso: node captura.mjs <salida> <ancho> <alto> <url> [desde] [hasta]
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const [, , out, Ws, Hs, url, a = '1', b = '26'] = process.argv;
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

const TECLA = process.env.TECLA;
const MEDIR = `(()=>{const s=${TECLA ? `document.querySelector('.placa.ver')` : `document.querySelectorAll('.sl')[__N__-1]`},box=s.getBoundingClientRect(),mal=[];
 const logo=s.querySelector('.logo'),lr=logo&&logo.getBoundingClientRect();
 const w=document.createTreeWalker(s,NodeFilter.SHOW_TEXT);let t;
 while(t=w.nextNode()){const x=t.textContent.trim();if(!x)continue;const e=t.parentElement;if(e.closest('svg,.dorso'))continue;
  const rg=document.createRange();rg.selectNodeContents(t);
  for(const r of rg.getClientRects()){
   if(r.left<box.left-1||r.right>box.right+1||r.top<box.top-1||r.bottom>box.bottom+1)mal.push('fuera: '+x.slice(0,30));
   if(lr&&r.left<lr.right&&r.right>lr.left&&r.top<lr.bottom&&r.bottom>lr.top)mal.push('pisa el logo: '+x.slice(0,30));}
  const c=e.closest('.card,.cara,.mitad,.leyenda,li');
  if(c){const cr=c.getBoundingClientRect();for(const r of rg.getClientRects())if(r.right>cr.right+2||r.left<cr.left-2||r.bottom>cr.bottom+2){mal.push('sale de su caja: '+x.slice(0,30));break;}}}
 if(lr)for(const c of s.querySelectorAll('.card,.giro,.mapa,.barril')){const r=c.getBoundingClientRect();if(r.left<lr.right&&r.right>lr.left&&r.top<lr.bottom&&r.bottom>lr.top)mal.push('tarjeta bajo el logo: '+c.textContent.trim().slice(0,30));}
 return {alto:Math.round(box.height),mal:[...new Set(mal)]};})()`;

for (let n = +a; n <= +b; n++) {
  await ev(`(()=>{const s=document.querySelectorAll('.sl')[${n - 1}];window.scrollTo({top:s.offsetTop,behavior:'auto'});})()`);
  if (TECLA) await ev(`window.dispatchEvent(new KeyboardEvent('keydown',{key:'${TECLA}',bubbles:true}))`);
  await sleep(Number(process.env.ESPERA || 2400));
  const m = await ev(MEDIR.replace('__N__', n));
  const alta = m.alto > H + 2;
  const shot = await send('Page.captureScreenshot', { format: 'jpeg', quality: 86, captureBeyondViewport: alta,
    ...(alta ? { clip: { x: 0, y: await ev('window.scrollY'), width: W, height: m.alto, scale: 1 } } : {}) });
  fs.writeFileSync(path.join(out, (TECLA ? 'tecla' + TECLA : String(n).padStart(2, '0')) + '.jpg'), Buffer.from(shot.data, 'base64'));
  if (m.mal.length || alta) console.log(`#${n}${alta ? ' (alto ' + m.alto + ')' : ''}: ${m.mal.slice(0, 6).join(' | ')}`);
}
console.log('errores:', errores.length ? [...new Set(errores)].slice(0, 8).join(' | ') : 'ninguno');
process.exit(0);
