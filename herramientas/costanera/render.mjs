// Motion graphics sobre el video de la costanera de Chos Malal.
// Uso:  node render.mjs VIDEO.mp4 SALIDA.mp4 TMPDIR            → video completo
//       node render.mjs VIDEO.mp4 HOJA.jpg  TMPDIR 2,6,9,...  → solo cuadros de muestra
//       CIERRE=pack.mp4 node render.mjs ...                    → suma el pack de cierre al final (fundido de 0,4 s)
import { spawn, execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const [VIDEO, SALIDA, TMP, MUESTRAS] = process.argv.slice(2);
const AQUI = path.dirname(fileURLToPath(import.meta.url));
const FUENTES = '/Users/fran/Proyectos/1 Buda/NQN Gestión/NQN MANUAL2026/BRANDKIT 2026 FINAL/TIPOGRAFIAS/Manrope';
fs.mkdirSync(`${TMP}/cuadros`, { recursive: true });

const face = (w, f) => `@font-face{font-family:'ManropeNQN';font-weight:${w};src:url(data:font/otf;base64,${fs.readFileSync(`${FUENTES}/${f}`).toString('base64')})}`;
const html = fs.readFileSync(`${AQUI}/placas.html`, 'utf8').replace('/*FUENTES*/', face(500, 'Manrope-Medium.otf') + face(700, 'Manrope-Bold.otf') + face(800, 'Manrope-ExtraBold.otf'));
fs.writeFileSync(`${TMP}/overlay.html`, html);

const PORT = 20000 + (process.pid % 20000);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${PORT}`, `--user-data-dir=${TMP}/prof`, '--no-first-run', '--hide-scrollbars', 'about:blank'], { stdio: 'ignore' });
process.on('exit', () => { try { chrome.kill('SIGKILL'); } catch (e) {} });
for (let i = 0; i < 80; i++) { try { if ((await fetch(`http://127.0.0.1:${PORT}/json/version`)).ok) break; } catch (e) {} await sleep(250); }
const page = (await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json()).find((t) => t.type === 'page');
const ws = new WebSocket(page.webSocketDebuggerUrl); await new Promise((r) => (ws.onopen = r));
let id = 0; const pend = new Map();
ws.onmessage = (ev) => { const m = JSON.parse(ev.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m.result || m.error); pend.delete(m.id); } };
const send = (method, params = {}) => new Promise((ok) => { const i = ++id; pend.set(i, ok); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async (expression) => (await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true })).result.value;

await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
await send('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } });
await send('Page.navigate', { url: pathToFileURL(`${TMP}/overlay.html`).href }); await sleep(1500);
console.log('fuentes:', await ev(`Promise.all([500,700,800].map(w=>document.fonts.load(w+" 80px ManropeNQN"))).then(()=>[...document.fonts].map(f=>f.weight+' '+f.status).join(', '))`));

const cuadro = async (t, destino) => {
  await ev(`new Promise(r=>{render(${t});requestAnimationFrame(()=>requestAnimationFrame(r))})`);
  const s = await send('Page.captureScreenshot', { format: 'png', optimizeForSpeed: true });
  fs.writeFileSync(destino, Buffer.from(s.data, 'base64'));
};
const ff = (args) => execFileSync('ffmpeg', ['-v', 'error', '-y', ...args], { stdio: 'inherit' });

if (MUESTRAS) {
  const ts = MUESTRAS.split(',').map(Number), jpgs = [];
  for (const [i, t] of ts.entries()) {
    await cuadro(t, `${TMP}/cuadros/m${i}.png`);
    ff(['-ss', String(t), '-i', VIDEO, '-i', `${TMP}/cuadros/m${i}.png`, '-filter_complex', 'overlay,scale=960:-1', '-frames:v', '1', `${TMP}/cuadros/m${i}.jpg`]);
    jpgs.push(`${TMP}/cuadros/m${i}.jpg`);
  }
  const layout = jpgs.map((_, i) => `${i % 2 ? 'w0' : '0'}_${Array(Math.floor(i / 2)).fill('h0').join('+') || '0'}`).join('|');
  ff([...jpgs.flatMap((j) => ['-i', j]), '-filter_complex', `xstack=inputs=${jpgs.length}:layout=${layout}:fill=black`, SALIDA]);
} else {
  const info = JSON.parse(execFileSync('ffprobe', ['-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=nb_frames,r_frame_rate', '-of', 'json', VIDEO])).streams[0];
  const [num, den] = info.r_frame_rate.split('/').map(Number), N = +info.nb_frames;
  for (let i = 0; i < N; i++) await cuadro((i * den) / num, `${TMP}/cuadros/${String(i).padStart(4, '0')}.png`);
  console.log('cuadros:', N);
  const CIERRE = process.env.CIERRE;
  const dur = (f) => +execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]);
  let filtro = '[1:v]scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[o];[0:v][o]overlay=eof_action=repeat,format=yuv420p';
  let audio = ['-map', '0:a?', '-c:a', 'copy'];
  if (CIERRE) {
    const D = (N * den) / num, F = 0.4, total = D + dur(CIERRE) - F;
    filtro += `,setsar=1,fps=${info.r_frame_rate},settb=AVTB[m];[2:v]scale=1920:1080,setsar=1,fps=${info.r_frame_rate},format=yuv420p,settb=AVTB[c];`
      + `[m][c]xfade=transition=fade:duration=${F}:offset=${(D - F).toFixed(3)}[v];`
      + `[0:a]afade=t=out:st=${(D - 1.2).toFixed(3)}:d=1.2,apad=whole_dur=${total.toFixed(3)}[a]`;
    audio = ['-map', '[a]', '-c:a', 'aac', '-b:a', '192k'];
  } else filtro += '[v]';
  ff(['-i', VIDEO, '-framerate', info.r_frame_rate, '-i', `${TMP}/cuadros/%04d.png`, ...(CIERRE ? ['-i', CIERRE] : []),
    '-filter_complex', filtro, '-map', '[v]', ...audio,
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-movflags', '+faststart', SALIDA]);
}
process.exit(0);
