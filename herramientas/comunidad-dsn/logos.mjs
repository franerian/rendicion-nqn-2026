// Extrae los logos de «Manual_Reducido-Comunidad.pdf» como PNG recortados al contenido.
// Uso:  node logos.mjs MANUAL.pdf DESTINO_DIR TMPDIR
// Páginas del manual: 2 = horizontal positivo (sobre blanco), 3 = horizontal negativo (sobre el azul #006fe8),
// 4 = variantes positivas, 5 = variantes negativas. El PDF mezcla el fondo con el logo (modos de fusión), así que NO se
// puede sacar un SVG limpio ni un fondo transparente: los PNG llevan su fondo (blanco o azul de marca) y en la presentación se
// apoyan sobre una superficie del MISMO color (positivo: también sirve `mix-blend-mode:multiply` sobre claros).
import { spawn, execFileSync } from 'node:child_process';
import fs from 'node:fs';

const [PDF, DEST, TMP] = process.argv.slice(2);
fs.mkdirSync(TMP, { recursive: true }); fs.mkdirSync(DEST, { recursive: true });
const svgs = {}; // páginas rasterizadas (base64)
const dpi = { 2: 72, 3: 72, 4: 108, 5: 108 };
for (const p of [2, 3, 4, 5]) {
  execFileSync('pdftoppm', ['-png', '-r', String(dpi[p]), '-f', p, '-l', p, '-singlefile', PDF, `${TMP}/pg${p}`], { stdio: 'ignore' });
  svgs[p] = fs.readFileSync(`${TMP}/pg${p}.png`).toString('base64');
}
// [archivo, página, escala (relativa a 72 dpi), región x0,y0,x1,y1 en pt de la página de 1920×1080]
const H = [60, 300, 1860, 780];
const REG = [
  ['logo-horizontal-positivo-v1', 2, 1, H], ['logo-horizontal-negativo-v1', 3, 1, H],
  ...[[4, 'positivo'], [5, 'negativo']].flatMap(([p, t]) => [
    [`logo-var1-${t}-v1`, p, 1.5, [40, 300, 520, 760]], [`logo-var2-${t}-v1`, p, 1.5, [520, 280, 930, 780]],
    [`logo-var3-${t}-v1`, p, 1.5, [930, 200, 1400, 830]], [`logo-var4-${t}-v1`, p, 1.5, [1420, 300, 1900, 870]]]),
];

const PORT = 20000 + (process.pid % 20000);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${PORT}`, `--user-data-dir=${TMP}/prof`, '--no-first-run', 'about:blank'], { stdio: 'ignore' });
process.on('exit', () => { try { chrome.kill('SIGKILL'); } catch (e) {} });
for (let i = 0; i < 80; i++) { try { if ((await fetch(`http://127.0.0.1:${PORT}/json/version`)).ok) break; } catch (e) {} await sleep(250); }
const page = (await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json()).find((t) => t.type === 'page');
const ws = new WebSocket(page.webSocketDebuggerUrl); await new Promise((r) => (ws.onopen = r));
let id = 0; const pend = new Map();
ws.onmessage = (e) => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m.result || m.error); pend.delete(m.id); } };
const send = (method, params = {}) => new Promise((ok) => { const i = ++id; pend.set(i, ok); ws.send(JSON.stringify({ id: i, method, params })); });
await send('Page.enable'); await send('Runtime.enable');
await send('Page.navigate', { url: 'data:text/html,<meta charset=utf-8><body>' }); await sleep(500);

for (const [nombre, p, esc, [x0, y0, x1, y1]] of REG) {
  const r = await send('Runtime.evaluate', { awaitPromise: true, returnByValue: true, expression: `(async()=>{
    const img=new Image(); img.src='data:image/png;base64,${svgs[p]}'; await img.decode();
    const c=document.createElement('canvas'); c.width=img.width; c.height=img.height;
    const g=c.getContext('2d'); g.drawImage(img,0,0);
    const k=${esc}/(${dpi[p]}/72)*(${dpi[p]}/72); // px por pt de la página rasterizada
    const rx=Math.round(${x0}*k), ry=Math.round(${y0}*k), rw=Math.round((${x1}-${x0})*k), rh=Math.round((${y1}-${y0})*k);
    const bg=g.getImageData(1,1,1,1).data; const d=g.getImageData(rx,ry,rw,rh).data; let a=rw,b=rh,e=0,f=0;
    for(let y=0;y<rh;y++)for(let x=0;x<rw;x++){const o=(y*rw+x)*4; if(Math.abs(d[o]-bg[0])+Math.abs(d[o+1]-bg[1])+Math.abs(d[o+2]-bg[2])>14){ if(x<a)a=x; if(x>e)e=x; if(y<b)b=y; if(y>f)f=y; }}
    const m=8; a=Math.max(0,a-m); b=Math.max(0,b-m); e=Math.min(rw-1,e+m); f=Math.min(rh-1,f+m);
    const o=document.createElement('canvas'); o.width=e-a+1; o.height=f-b+1;
    o.getContext('2d').drawImage(c,rx+a,ry+b,o.width,o.height,0,0,o.width,o.height);
    return {w:o.width,h:o.height,bg:[bg[0],bg[1],bg[2]],png:o.toDataURL('image/png').split(',')[1]};
  })()` });
  if (!r.result?.value) { console.log(nombre, 'ERROR', JSON.stringify(r)); continue; }
  const v = r.result.value;
  fs.writeFileSync(`${DEST}/${nombre}.png`, Buffer.from(v.png, 'base64'));
  console.log(nombre, v.w + '×' + v.h, 'fondo rgb(' + v.bg + ')');
}
process.exit(0);
