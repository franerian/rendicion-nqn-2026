#!/usr/bin/env python3
"""Solo el fondo de video de las placas de «Neuquén vive»: 1080×1350 a sangre, 10 s, sin texto ni color encima.
Las fuentes son de 1280×720: el cuadro vertical sale de recortar el centro (≈ 800 px de ancho útil) y ampliar ≈ 1,9×."""
import subprocess, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'scroll', 'video', 'nv')
W, H, FPS, DUR = 1080, 1350, 30, 10.0
# transición por pieza: (efecto, duración). Los CDC son tomas muy distintas entre sí: el fundido normal las superpone y se rompe, por eso pasan por negro.
TR = {'41-disfrutar': ('fadeblack', 0.6), '40-superarse': ('fadeblack', 0.6), '42-expresarse': ('fadeblack', 0.6)}
ORIG = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'Insumos', 'Videos Neuquen Vive', 'PASEOS COSTEROS')
P = {'40-superarse': ('natatorios-v2.mp4', [9.0, 38.4, 29.5]),
     # Disfrutar: tomas originales de 1920×1080 (Insumos/Videos Neuquen Vive/PASEOS COSTEROS), no el mp4 de la página de 1280×720: ampliar a 1350 de alto es ×1,25 y no ×1,9
     '41-disfrutar': ([os.path.join(ORIG, 'IA ALUMINE/Alumine 9.mp4'), os.path.join(ORIG, 'IA TRAFULL/Trafull 3.mp4'), os.path.join(ORIG, 'IA ALUMINE/Alumine 5.mp4')], [1.0, 1.0, 1.0]),
     '42-expresarse': ('cdc-v7.mp4', [3.1, 8.0, 13.0])}
os.makedirs(os.path.join(HERE, 'salida'), exist_ok=True)
SOLO = sys.argv[1:]
for name, (src, shots) in P.items():
    if SOLO and name[:2] not in SOLO: continue
    out = os.path.join(HERE, 'salida', f'neuquen-vive-{name}-fondo.mp4')
    tr, XF = TR.get(name, ('fade', 0.8))
    d = (DUR + 2 * XF) / 3
    cmd = ['ffmpeg', '-v', 'error', '-y']
    for i, s in enumerate(shots):
        f = src[i] if isinstance(src, list) else os.path.join(SRC, src)
        cmd += ['-ss', f'{s}', '-t', f'{d+0.1:.3f}', '-i', f]
    s0 = H / (1080 if isinstance(src, list) else 720)
    fc = [f"[{i}:v]setpts=PTS-STARTPTS,fps={FPS},scale=w='trunc({(1920 if isinstance(src, list) else 1280)*s0:.2f}*(1+0.07*t/{d:.3f})/2)*2':h=-2:eval=frame:flags=lanczos,crop={W}:{H},unsharp=5:5:0.5:5:5:0,setsar=1,format=yuv420p[s{i}]" for i in range(3)]
    fc += [f"[s0][s1]xfade=transition={tr}:duration={XF}:offset={d-XF:.3f}[x1]", f"[x1][s2]xfade=transition={tr}:duration={XF}:offset={2*d-2*XF:.3f}[v]"]
    cmd += ['-filter_complex', ';'.join(fc), '-map', '[v]', '-t', str(DUR), '-r', str(FPS), '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '21' if name.startswith('41') else '15', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out]
    subprocess.run(cmd, check=True)
    print(out, os.path.getsize(out))
