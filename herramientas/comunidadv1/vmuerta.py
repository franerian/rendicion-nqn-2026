"""Mapa «Vaca Muerta · Agilizamos el tránsito» (477 km de obras viales) en vectores.

Lo comparten /comunidadv1 y /comunidadv2. Las coordenadas son las píxeles de la lámina de la principal
(`img/proyectos/vaca-muerta-agilizamos-transito-v4.webp`, 1920 × 957): las rutas se vectorizaron de la lámina
(esqueleto del trazo coral, RP 7/5/6/8/51) y de la geometría de Sendas/mapas/vaca-muerta-suri (bypass y
circunvalación de Añelo). Las cifras son las de la filmina oficial (no se corrigen).
"""
import json, math, pathlib

AQUI = pathlib.Path(__file__).resolve().parent
D = json.load(open(AQUI / 'vmuerta-datos.json'))
RUTAS, CTX = D['rutas'], D['ctx']

# nombre, km, grupo, clave de ruta; orden = el de la filmina
OBRAS = [('RP 7', 116, 'p', 'rp7'), ('RP 8', 95, 'p', 'rp8'), ('RP 6', 78, 'p', 'rp6'), ('RP 5', 74, 'p', 'rp5'),
         ('Circunvalación de Añelo', 51, 'a', 'circunvalacion'), ('RP 51', 40, 'p', 'rp51'), ('Bypass de Añelo', 23, 'a', 'bypass')]
assert sum(k for _, k, _, _ in OBRAS) == 477 and sum(k for _, k, g, _ in OBRAS if g == 'p') == 403

PUEBLOS = [('Rincón de los Sauces', 1415, 135, 'e', -22, 8), ('Añelo', 1463, 580, 'e', -22, 8), ('San Patricio del Chañar', 1637, 725, 'e', -22, 8)]
# rótulos pegados a su ruta: clave → (x, y, ancho, texto, punto de la ruta al que apunta)
TAGS = {'rp7': (975, 288, 224, 'RP 7 · 116 km', (1222, 300)), 'rp5': (1342, 296, 214, 'RP 5 · 74 km', (1319, 300)),
        'rp6': (1480, 92, 214, 'RP 6 · 78 km', (1521, 224)), 'rp8': (1336, 372, 214, 'RP 8 · 95 km', (1590, 400)),
        'circunvalacion': (1230, 436, 340, 'Circunv. Añelo · 51 km', (1555, 497)), 'bypass': (1230, 498, 340, 'Bypass Añelo · 23 km', (1507, 592)),
        'rp51': (1130, 652, 230, 'RP 51 · 40 km', (1384, 623))}


def suave(p, cerrar=False):
    """polilínea → trazo con curvas (Catmull-Rom → Bézier)."""
    if len(p) < 3:
        return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in p)
    d = f'M{p[0][0]:.1f} {p[0][1]:.1f}'
    for i in range(len(p) - 1):
        p0, p1, p2, p3 = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, len(p) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f'C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d


def cerca(p, q):
    """punto de la polilínea p más cercano a q."""
    mejor, bd = p[0], 1e18
    for (ax, ay), (bx, by) in zip(p, p[1:]):
        dx, dy = bx - ax, by - ay
        L = dx * dx + dy * dy
        t = 0 if not L else max(0, min(1, ((q[0] - ax) * dx + (q[1] - ay) * dy) / L))
        x, y = ax + t * dx, ay + t * dy
        d = (x - q[0]) ** 2 + (y - q[1]) ** 2
        if d < bd:
            bd, mejor = d, (x, y)
    return mejor


def capas(estilo='v1'):
    """(contexto, rutas, rótulos, pueblos) como cadenas SVG, con las clases de cada presentación.
    v1: .vm-ctx .vm-ruta .vm-tag .vm-pueblo (animadas por pantalla); v2: .vm-ctx .rt.vmh/.vmq .lbl (las anima el .aw del mapa)."""
    v2 = estilo == 'v2'
    ctx = '<g class="vm-ctx">' + ''.join(f'<path d="{suave(l)}"/>' for l in CTX if len(l) > 1) + '</g>'
    rutas = ''
    for i, (n, km, g, k) in enumerate(OBRAS):
        d = suave(RUTAS[k])
        if v2:
            rutas += (f'<path class="rt vmh" pathLength="1" style="--i:{i}" d="{d}"/><path class="rt vmq {g}" pathLength="1" style="--i:{i}" d="{d}"/>')
        else:
            rutas += (f'<g class="vm-ruta {g}" style="--i:{i}" data-ruta="{k}"><path class="halo" pathLength="1" d="{d}"/>'
                      f'<path class="lin" pathLength="1" d="{d}"/></g>')
    tags = ''
    for i, (n, km, g, k) in enumerate(OBRAS):
        x, y, w, t, anc = TAGS[k]
        ax, ay = cerca(RUTAS[k], anc)
        cx = min(max(ax, x + 14), x + w - 14)
        tags += (f'<g class="{"lbl " if v2 else ""}vm-tag {g}" style="--i:{i}"><path class="ld" d="M{cx:.1f} {y + 25}L{ax:.1f} {ay:.1f}"/>'
                 f'<circle class="pt" cx="{ax:.1f}" cy="{ay:.1f}" r="7"/><rect x="{x}" y="{y}" width="{w}" height="50" rx="9"/>'
                 f'<text x="{x + w / 2}" y="{y + 35}" text-anchor="middle">{t}</text></g>')
    pu = ''
    for n, x, y, lado, dx, dy in PUEBLOS:
        pu += (f'<g class="{"lbl " if v2 else ""}vm-pueblo"><circle cx="{x}" cy="{y}" r="9"/><text x="{x + dx}" y="{y + dy}" text-anchor="end">{n}</text></g>')
    return ctx, rutas, tags, pu
