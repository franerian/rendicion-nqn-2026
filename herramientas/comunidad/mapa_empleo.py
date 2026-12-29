#!/usr/bin/env python3
"""Vectoriza el mapa del gráfico del usuario (fuentes/empleo-privado-sep2026-politikon.png, Politikon Chaco en base a STEySS-SIPA)
y escribe mapa-empleo.svg: una forma por provincia (colores por CSS) con su variación absoluta sep-2026 vs nov-2023. Python puro + ffmpeg."""
import pathlib, subprocess
from collections import deque
AQUI = pathlib.Path(__file__).resolve().parent
W, H = 1140, 1800
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(AQUI / 'fuentes/empleo-privado-sep2026-politikon.png'),
                      '-vf', f'crop=380:600:570:110,scale={W}:{H}:flags=bicubic', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
# tipo: 1 rojo, 2 verde, 3 gris, 4 texto (oscuro), 0 fondo/borde
tipo = bytearray(W * H)
for i in range(W * H):
    r, g, b = raw[3*i], raw[3*i+1], raw[3*i+2]
    if r > 185 and g < 58 and b < 66: tipo[i] = 1
    elif 130 < g < 194 and r < 62 and b < 100: tipo[i] = 2
    elif 165 < r < 222 and abs(r-g) < 10 and abs(g-b) < 10: tipo[i] = 3
    elif r < 186 and g < 120 and b < 120: tipo[i] = 4
# Islas Malvinas: son finas y claras en el original; se toman con un umbral más amplio para que no se pierdan
MALVINAS = (470, 1470, 600, 1545)
for y in range(MALVINAS[1], MALVINAS[3]):
    for x in range(MALVINAS[0], MALVINAS[2]):
        i = y*W + x
        r, g, b = raw[3*i], raw[3*i+1], raw[3*i+2]
        tipo[i] = 1 if (r > 150 and r - g > 60) else 0

# rótulos escritos fuera del mapa en el original (Misiones, CABA, Tierra del Fuego): se borran para que no queden como manchas
for x0, y0, x1, y1 in ((728,238,830,270), (592,668,700,700), (278,1578,368,1614)):
    for y in range(y0, y1):
        for x in range(x0, x1): tipo[y*W+x] = 0

def vec(i):
    x, y = i % W, i // W
    if x > 0: yield i - 1
    if x < W-1: yield i + 1
    if y > 0: yield i - W
    if y < H-1: yield i + W

lab = [0] * (W * H)
comps = []
for i in range(W * H):
    if tipo[i] in (1, 2, 3) and not lab[i]:
        n = len(comps) + 1
        lab[i] = n
        q, px = [i], []
        while q:
            j = q.pop(); px.append(j)
            for k in vec(j):
                if not lab[k] and tipo[k] == tipo[j]:
                    lab[k] = n; q.append(k)
        comps.append(px)
grandes = {n+1 for n, px in enumerate(comps) if len(px) > 60 or (len(px) > 6 and MALVINAS[0] <= px[0] % W < MALVINAS[2] and MALVINAS[1] <= px[0] // W < MALVINAS[3])}
for n, px in enumerate(comps):
    if n+1 not in grandes:
        for j in px: lab[j] = 0
# rellenar los huecos de los rótulos (píxeles de texto) desde la provincia que los rodea, y cerrar 2 px el antialias
q = deque(i for i in range(W*H) if lab[i])
while q:
    j = q.popleft()
    for k in vec(j):
        if not lab[k] and tipo[k] == 4:
            lab[k] = lab[j]; q.append(k)
for _ in range(1):
    nuevos = []
    for i in range(W*H):
        if not lab[i] and tipo[i] != 4:
            for k in vec(i):
                if lab[k]: nuevos.append((i, lab[k])); break
    for i, n in nuevos: lab[i] = n

# nombre: (semilla, rótulo, posición del rótulo)
P = {
 'jujuy': ((278,110), '−3.464'), 'salta': ((325,210), '−9.303'), 'formosa': ((545,190), '−2.834'), 'misiones': ((780,305), '−13.051'),
 'catamarca': ((235,300), '−4.597'), 'tucuman': ((322,300), '−51'), 'santiago': ((400,335), '−6.223'), 'chaco': ((525,295), '−9.085'),
 'corrientes': ((630,390), '−4.565'), 'larioja': ((230,410), '−5.213'), 'sanjuan': ((170,495), '−826'), 'santafe': ((505,445), '−18.718'),
 'cordoba': ((385,520), '−20.438'), 'entrerios': ((560,550), '−5.371'), 'sanluis': ((295,610), '−5.135'), 'mendoza': ((200,665), '−9.222'),
 'buenosaires': ((490,730), '−112.366'), 'lapampa': ((310,780), '−2.458'), 'neuquen': ((175,850), '+14.722'), 'rionegro': ((250,945), '+3.333'),
 'chubut': ((205,1100), '−8.982'), 'santacruz': ((180,1310), '−10.614'), 'tdf': ((290,1645), '−7.985'), 'malvinas': ((525,1505), ''),
}
POS = {'jujuy':(280,127),'salta':(330,234),'formosa':(545,213),'misiones':(778,255),'catamarca':(232,338),'tucuman':(320,327),'santiago':(399,362),
 'chaco':(527,322),'corrientes':(630,415),'larioja':(232,438),'sanjuan':(172,520),'santafe':(506,473),'cordoba':(384,558),'entrerios':(562,577),
 'sanluis':(297,638),'mendoza':(199,705),'buenosaires':(490,768),'lapampa':(309,810),'neuquen':(112,930),'rionegro':(262,976),
 'chubut':(203,1137),'santacruz':(180,1345),'tdf':(372,1612)}
quien = {}
for nom, ((sx, sy), _) in P.items():
    mejor = None
    for r in range(0, 60):
        for dy in range(-r, r+1):
            for dx in range(-r, r+1):
                if max(abs(dx), abs(dy)) != r: continue
                x, y = sx+dx, sy+dy
                if 0 <= x < W and 0 <= y < H and lab[y*W+x]: mejor = lab[y*W+x]; break
            if mejor: break
        if mejor: break
    assert mejor, nom
    assert mejor not in quien, f'{nom} comparte forma con {quien.get(mejor)}'
    quien[mejor] = nom
# islas sueltas: a la provincia de la semilla más cercana
for n, px in enumerate(comps):
    if n+1 in grandes and n+1 not in quien:
        cx = sum(j % W for j in px)/len(px); cy = sum(j // W for j in px)/len(px)
        quien[n+1] = min(P, key=lambda k: (P[k][0][0]-cx)**2 + (P[k][0][1]-cy)**2)

def lazos(mask):
    aristas = {}
    for i in mask:
        x, y = i % W, i // W
        for (vx, vy, a, b) in ((0,-1,(x,y),(x+1,y)), (1,0,(x+1,y),(x+1,y+1)), (0,1,(x+1,y+1),(x,y+1)), (-1,0,(x,y+1),(x,y))):
            nx, ny = x+vx, y+vy
            if not (0 <= nx < W and 0 <= ny < H) or (ny*W+nx) not in mask:
                aristas.setdefault(a, []).append(b)
    while aristas:
        ini = next(iter(aristas)); p = ini; l = [p]
        while True:
            sal = aristas[p]; s = sal.pop()
            if not sal: del aristas[p]
            p = s
            if p == ini: break
            l.append(p)
        yield l

def rdp(pts, eps):
    if len(pts) < 3: return pts
    keep = [False]*len(pts); keep[0] = keep[-1] = True
    st = [(0, len(pts)-1)]
    while st:
        a, b = st.pop()
        (x1,y1), (x2,y2) = pts[a], pts[b]
        dx, dy = x2-x1, y2-y1; L = (dx*dx+dy*dy)**.5 or 1
        d, m = max(((abs(dy*(pts[i][0]-x1) - dx*(pts[i][1]-y1))/L, i) for i in range(a+1, b)), default=(0, 0))
        if d > eps: keep[m] = True; st += [(a, m), (m, b)]
    return [p for p, k in zip(pts, keep) if k]

por = {}
for i in range(W*H):
    if lab[i] in quien: por.setdefault(quien[lab[i]], set()).add(i)
formas, textos = [], []
for nom, mask in por.items():
    d = ''
    for l in lazos(mask):
        if len(l) < (8 if nom == 'malvinas' else 16): continue
        # suavizado leve y simplificación
        n = len(l)
        s = [((l[i-2][0]+l[i-1][0]+l[i][0]+l[(i+1)%n][0]+l[(i+2)%n][0])/5, (l[i-2][1]+l[i-1][1]+l[i][1]+l[(i+1)%n][1]+l[(i+2)%n][1])/5) for i in range(n)]
        m = n//2
        s = rdp(s[:m+1], 1.4)[:-1] + rdp(s[m:] + [s[0]], 1.4)[:-1]
        d += 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in s) + 'Z'
    formas.append(f'<path class="pv {nom}" d="{d}"/>')
formas.sort(key=lambda f: ('neuquen' in f) + ('rionegro' in f))
for nom, (x, y) in POS.items():
    cls = 'pt ' + nom + (' fuera' if nom in ('misiones', 'tdf') else '')
    textos.append(f'<text class="{cls}" x="{x}" y="{y}">{P[nom][1]}</text>')
textos.append('<text class="pt caba fuera" x="606" y="686">CABA −43.560</text>')
svg = ('<svg class="empm-map" viewBox="40 55 820 1625" role="img" aria-label="Mapa de la Argentina con la variación del empleo privado formal por provincia: '
       'Neuquén suma 14.722 puestos y Río Negro 3.333; el resto de las provincias pierde o se mantiene">' + ''.join(formas) + ''.join(textos) + '</svg>\n')
(AQUI / 'mapa-empleo.svg').write_text(svg, encoding='utf-8')
print(len(svg), 'bytes;', len(por), 'provincias')
