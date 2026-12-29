// Captura cada capa de placas.html?p=NN como PNG transparente 1080×1350 (y la secuencia del monto que cuenta).
// Uso: node capturar.mjs <pieza 40|41|42> <carpeta-salida> [cuadros-del-conteo]
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const [, , piece, outDir, nS = '30'] = process.argv;
const N = +nS;
const HERE = path.dirname(fileURLToPath(import.meta.url));
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const PORT = 21000 + (process.pid % 15000);
const PROF = path.join(outDir, '.profile');
fs.mkdirSync(outDir, { recursive: true });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const chrome = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${PORT}`, `--user-data-dir=${PROF}`, '--no-first-run', '--hide-scrollbars', '--force-device-scale-factor=1', '--window-size=1080,1350', '--allow-file-access-from-files', 'about:blank'], { stdio: 'ignore' });
const bye = () => { try { chrome.kill('SIGKILL'); } catch (e) {} };
process.on('exit', bye);
for (let i = 0; i < 80; i++) { try { if ((await fetch(`http://127.0.0.1:${PORT}/json/version`)).ok) break; } catch (e) {} await sleep(250); }
const tabs = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json();
const ws = new WebSocket(tabs.find((t) => t.type === 'page').webSocketDebuggerUrl);
await new Promise((r) => (ws.onopen = r));
let id = 0; const pend = new Map();
ws.onmessage = (ev) => { const m = JSON.parse(ev.data); if (m.id && pend.has(m.id)) { const { ok, ko } = pend.get(m.id); pend.delete(m.id); m.error ? ko(new Error(JSON.stringify(m.error))) : ok(m.result); } };
const send = (method, params = {}) => new Promise((ok, ko) => { const i = ++id; pend.set(i, { ok, ko }); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async (expression) => (await send('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true })).result.value;
await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride', { width: 1080, height: 1350, deviceScaleFactor: 1, mobile: false });
await send('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } });
await send('Page.navigate', { url: 'file://' + path.join(HERE, 'placas.html') + '?p=' + piece });
await sleep(1200);
await ev('document.fonts.ready.then(()=>1)');
await sleep(300);
const layers = await ev('window.LAYERS');
const shot = async (file) => { const r = await send('Page.captureScreenshot', { format: 'png', fromSurface: true, captureBeyondViewport: false }); fs.writeFileSync(path.join(outDir, file), Buffer.from(r.data, 'base64')); };
const only = (idv) => ev(`document.body.classList.add('only');document.querySelectorAll('.show').forEach(e=>e.classList.remove('show'));document.getElementById('${idv}').classList.add('show');1`);
for (const l of layers) { if (l === 'amt') continue; await only(l); await shot(l + '.png'); }
// monto: N cuadros contando de 0 al valor final (curva suave), el último es el valor exacto
await only('amt');
const fin = await ev('window.AMT');
for (let i = 0; i <= N; i++) {
  const p = i / N, e = 1 - Math.pow(1 - p, 3);
  const v = i === N ? fin : Math.round((fin * e) / 100) * 100;
  await ev(`setAmt(${v});1`);
  await shot(`amt_${String(i).padStart(3, '0')}.png`);
}
console.log(JSON.stringify({ layers, meta: await ev('window.META') }));
bye(); process.exit(0);
