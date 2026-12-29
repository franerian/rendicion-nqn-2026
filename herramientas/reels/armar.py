#!/usr/bin/env python3
"""Arma el MP4 1080×1350 de ~10 s de una placa de «Neuquén vive» (40 Superarse, 41 Disfrutar, 42 Expresarse).
Uso: python3 -I armar.py 40|41|42 [salida.mp4]
Pasos: capturar.mjs saca las capas (PNG transparentes) → ffmpeg las anima sobre una cadena de tomas del video de la obra."""
import subprocess, sys, os, shutil, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'scroll', 'video', 'nv')
piece = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, f'neuquen-vive-{piece}.mp4')
W, H, FPS, DUR, XF = 1080, 1350, 30, 10.0, 0.8
CFG = {
  '40': dict(src='natatorios-v4.mp4', shots=[15.2, 21.4, 29.4], top=520),
  '41': dict(src='paseos-v2.mp4', shots=[20.5, 50.5, 90.5], top=470),
  '42': dict(src='cdc-v7.mp4', shots=[3.1, 8.0, 13.0], top=440),
}[piece]
tmp = os.path.join(os.environ.get('TMPDIR', '/tmp'), f'nv-placa-{piece}')
shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
info = subprocess.run(['node', os.path.join(HERE, 'capturar.mjs'), piece, tmp, '30'], check=True, capture_output=True, text=True).stdout.strip().splitlines()[-1]
layers = json.loads(info)['layers']
d = (DUR + 2 * XF) / 3
VH = CFG['top'] + 110
# línea de tiempo (s): entrada de cada capa
T = {'panel': .10, 'logo': .55, 'kick': .85, 'title': 1.15, 'b1': 2.1, 'b2': 2.8, 'gym': 3.5, 'amt': 3.9, 'inv': 5.3}
SLIDE = {'panel': 130, 'logo': 18, 'kick': 24, 'title': 40, 'b1': 28, 'b2': 28, 'gym': 28, 'amt': 28, 'inv': 18}
DURIN = {'panel': .9, 'logo': .6, 'kick': .6, 'title': .8, 'b1': .7, 'b2': .7, 'gym': .7, 'amt': .5, 'inv': .5}
cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=0x03394D:s={W}x{H}:r={FPS}:d={DUR}']
for s in CFG['shots']:
    cmd += ['-ss', f'{s}', '-t', f'{d + 0.1:.3f}', '-i', os.path.join(SRC, CFG['src'])]
fc = []
s0 = max(W / 1280, VH / 720)
for i in range(3):
    # zoom lento (1 → 1,07) y recorte al marco del video
    fc.append(f"[{i+1}:v]setpts=PTS-STARTPTS,fps={FPS},scale=w='trunc({1280*s0:.2f}*(1+0.07*t/{d:.3f})/2)*2':h=-2:eval=frame:flags=bicubic,crop={W}:{VH},setsar=1,format=yuv420p[s{i}]")
fc.append(f"[s0][s1]xfade=transition=fade:duration={XF}:offset={d-XF:.3f}[x1]")
fc.append(f"[x1][s2]xfade=transition=fade:duration={XF}:offset={2*d-2*XF:.3f}[vid]")
fc.append("[0:v][vid]overlay=0:0:format=auto[bg0]")
idx = 4
prev = 'bg0'
for name in layers:
    t0, sl, du = T[name], SLIDE[name], DURIN[name]
    if name == 'amt':
        cmd += ['-framerate', str(FPS), '-i', os.path.join(tmp, 'amt_%03d.png')]
        fc.append(f"[{idx}:v]format=rgba,setpts=PTS+{t0}/TB,fade=t=in:st={t0}:d=0.3:alpha=1[L{idx}]")
    else:
        cmd += ['-loop', '1', '-framerate', str(FPS), '-t', str(DUR), '-i', os.path.join(tmp, f'{name}.png')]
        fc.append(f"[{idx}:v]format=rgba,fade=t=in:st={t0}:d={min(du,.5)}:alpha=1[L{idx}]")
    fc.append(f"[{prev}][L{idx}]overlay=x=0:y='{sl}*pow(1-min(1,max(0,(t-{t0})/{du})),3)':format=auto[o{idx}]")
    prev = f'o{idx}'; idx += 1
fc.append(f"[{prev}]format=yuv420p[final]")
cmd += ['-filter_complex', ';'.join(fc), '-map', '[final]', '-t', str(DUR), '-r', str(FPS), '-an',
        '-c:v', 'libx264', '-preset', 'slow', '-crf', '15', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out]
subprocess.run(cmd, check=True)
print('listo', out, os.path.getsize(out))
