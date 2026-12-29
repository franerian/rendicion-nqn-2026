#!/usr/bin/env python3
"""Lleva los dos mapas existentes a la paleta Comunidad (no toca los originales; escribe en scroll/img/comunidadv1/).

    python3 -I herramientas/comunidadv1/mapas.py

· corredores: el fondo petróleo pasa al azul de la marca; rutas, textos y claves quedan como están.
· accesos: las cinco fotos de las obras (el mapa de esa pantalla es vectorial: mapa_accesos.py).
"""
import pathlib, subprocess

SCROLL = pathlib.Path(__file__).resolve().parents[2] / 'scroll'
OUT = SCROLL / 'img/comunidadv1'


def leer(src, w, h, recorte=None):
    vf = f'crop={recorte[2]}:{recorte[3]}:{recorte[0]}:{recorte[1]},' if recorte else ''
    raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', str(src), '-vf', vf + f'scale={w}:{h}:flags=lanczos',
                          '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    assert len(raw) == w * h * 3
    return bytearray(raw)


def guardar(px, w, h, nombre, q=88):
    png = OUT / (nombre + '.png')
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-i', '-',
                    '-frames:v', '1', '-update', '1', str(png)], input=bytes(px), check=True)
    subprocess.run(['cwebp', '-quiet', '-q', str(q), str(png), '-o', str(OUT / (nombre + '.webp'))], check=True)
    png.unlink()
    print(nombre + '.webp', (OUT / (nombre + '.webp')).stat().st_size // 1024, 'KB')


def cambiar(px, w, pares, alcance, caja=None):
    """Corre cada color de origen hacia el destino, con más fuerza cuanto más parecido es el píxel (respeta el suavizado de bordes)."""
    cache = {}
    x0, y0, x1, y1 = caja or (0, 0, w, len(px) // 3 // w)
    for y in range(y0, y1):
        for i in range((y * w + x0) * 3, (y * w + x1) * 3, 3):
            k = (px[i], px[i + 1], px[i + 2])
            v = cache.get(k)
            if v is None:
                v = k
                for (o, d) in pares:
                    dist = max(abs(k[0] - o[0]), abs(k[1] - o[1]), abs(k[2] - o[2]))
                    if dist < alcance:
                        f = 1 - dist / alcance
                        f = min(1.0, f * 1.25)
                        v = tuple(max(0, min(255, round(k[c] + (d[c] - o[c]) * f))) for c in range(3))
                        break
                cache[k] = v
            px[i], px[i + 1], px[i + 2] = v


def moda(px, paso=37):
    """color más repetido (el fondo), para no escribirlo a mano."""
    n = {}
    for i in range(0, len(px), 3 * paso):
        k = (px[i], px[i + 1], px[i + 2])
        n[k] = n.get(k, 0) + 1
    return max(n, key=n.get)


# corredores bioceánicos
px = leer(SCROLL / 'img/comunidad/corredores-bioceanicos-cm-v1.webp', 1920, 1080)
fondo = moda(px)
cambiar(px, 1920, [(fondo, (6, 36, 100))], 80)
guardar(px, 1920, 1080, 'mapa-corredores-v1')

# nuevos accesos: cinco obras, cuadros del video (el recorte deja afuera el rótulo y los subtítulos). El mapa sale de mapa_accesos.py
for p, t in ((4, 26.6), (6, 32.8), (7, 35.4), (10, 41.9), (3, 48.6)):
    png = OUT / 'tmp.png'
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(t), '-i', str(SCROLL / 'video/comunidad/accesos-neuquen-cm-v1.mp4'),
                    '-frames:v', '1', '-vf', 'scale=1920:1080,crop=1440:630:240:172,scale=1120:490', '-update', '1', str(png)], check=True)
    subprocess.run(['cwebp', '-quiet', '-q', '82', str(png), '-o', str(OUT / f'obra-{p}-v1.webp')], check=True)
    png.unlink()
print('fondo detectado:', fondo)
