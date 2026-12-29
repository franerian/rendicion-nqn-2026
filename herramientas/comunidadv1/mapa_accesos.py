#!/usr/bin/python3 -E
"""Mapa «Nuevos accesos» en vectores, con la paleta Comunidad.

    /usr/bin/python3 -E herramientas/comunidadv1/mapa_accesos.py     (usa Pillow del Python del sistema)

Geometría: las capas de la filmina (manchas urbanas, parques, agua, autopistas, rutas) tal como las lee
Sendas/mapas/fondo-osm/, en las coordenadas del tablero de Penpot «Nuevos accesos» (1920 × 960). Del tablero
v5 se agregan a mano la doble línea de la RP 67 y el tramo finalizado de la RP 7.
Escribe mapa-accesos.svg (acá; armar.py lo mete en la página) y la trama de calles en scroll/img/comunidadv1/.
"""
import json, pathlib, re, sys, zlib

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
OSM = RAIZ / 'Sendas/mapas/fondo-osm'
sys.path.insert(0, str(OSM))
import pdfpaths                       # lector de trazados del propio proyecto
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
PDF = (RAIZ / 'Plan_Vial_Diario_17.11 (1).pdf').read_bytes()
PAGINA = json.load(open(OSM / 'rp7amp/pagepaths.json'))
K = 4896 / 2036.7482986               # píxeles de la trama de calles por punto del PDF


def tablero(x, y):
    return 40 + (x - 65.966) * 0.92, 40 + (1063.516 - y) * 0.92


def d(subs):
    """trazado PDF → atributo d en coordenadas del tablero."""
    out = []
    for sub in subs:
        for seg in sub:
            if seg[0] == 'Z':
                out.append('Z')
                continue
            pts = ' '.join(f'{a:.1f} {b:.1f}' for a, b in (tablero(*p) for p in seg[1:]))
            out.append(seg[0] + pts)
    return ''.join(out)


def forma(n):
    m = re.search(rb'[\r\n]%d 0 obj\s*<<(.*?)>>\s*stream\r?\n' % n, PDF, re.S)
    cab = m.group(1)
    largo = int(re.search(rb'/Length (\d+)', cab).group(1))
    t = PDF[m.end():m.end() + largo]
    t = zlib.decompress(t) if b'Flate' in cab else t
    return pdfpaths.parse(t.decode('latin1'))


def es_rectangulo(sub):
    pts = [s[-1] for s in sub if s[0] != 'Z']
    return len(pts) <= 5 and len({round(x, 1) for x, _ in pts}) <= 2 and len({round(y, 1) for _, y in pts}) <= 2


# ---------- trama de calles: gris → blanco con transparencia, recortada al cuadro ----------
VX0, VY0, VX1, VY1 = 40, 40, 1172, 735


def a_trama(xc, yc):
    xpt = 65.966 + (xc - 40) / 0.92
    ypt = 1063.516 - (yc - 40) / 0.92
    return (xpt + 177.3951263) * K, (1182.14 - ypt) * K + 900


x0, y0 = a_trama(VX0, VY0)
x1, y1 = a_trama(VX1, VY1)
calles = Image.open(OSM / 'rp7amp/street-ext.png').convert('L').crop((round(x0), round(y0), round(x1), round(y1)))
calles = calles.resize((1760, round(1760 * calles.height / calles.width)), Image.LANCZOS)
rgba = Image.new('RGBA', calles.size, (170, 205, 255, 0))
rgba.putalpha(calles)
TRAMA = 'img/comunidadv1/mapa-accesos-calles-v1.webp'
rgba.save(RAIZ / 'scroll' / TRAMA, quality=78, method=6)

# ---------- capas ----------
urbano = ''.join(d(p['subs']) for n in (18, 19, 30, 41, 43, 44, 45) for p in forma(n))
parques = ''.join(d(p['subs']) for n in (47, 48, 20, 21, 22, 23, 24, 25, 26, 27) for p in forma(n))
agua = ''.join(d([s]) for i, p in enumerate(PAGINA) if i not in (71, 73, 97) and p['op'] in ('f', 'f*') and p['fill']
               and abs(p['fill'][0] - 0.424) < 0.01 for s in p['subs'] if not es_rectangulo(s))
autopistas = ''.join(d(PAGINA[i]['subs']) for i in (56, 57, 58, 59, 60))
ruta = lambda *ii: ''.join(d(PAGINA[i]['subs']) for i in ii)

ROJO, VIOLETA, VERDE, CELESTE, AMARILLO, NOCHE = '#ff5f57', '#a873ff', '#17e068', '#1fb8d8', '#ffd23f', '#06245c'
FONDO = '#072a6b'   # el fondo de la pantalla (estilo.css, .accesos)
rojo = ruta(64, 65, 67)
violeta = ruta(62)
perlas = 'M678 431L663 441L646 451L640 459L641 470L646 488L645 496L637 503L597 525L593 532L598 540L625 565L789 729'   # 11→12: balsa Las Perlas (del tablero)
rp7 = 'M828 137L822 121L808 93L794 66L790 52L789 30'
tramo46 = 'M678 431L702 429L760 425L772 424L784 418L800 417L814 416L827 420'


def trazo(dd, color, ancho, extra=''):
    return f'<path d="{dd}" fill="none" stroke="{color}" stroke-width="{ancho}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'


def cartel(x, y, texto, ancho, claro=False, cls=''):
    f, t = ('#fff', NOCHE) if claro else (NOCHE, '#fff')
    return (f'<g class="cartel {cls}" transform="translate({x} {y})"><rect x="{-ancho / 2}" y="-16" width="{ancho}" height="32" rx="8" fill="{f}" stroke="#9fc2f5" stroke-width="1.5"/>'
            f'<text y="6" fill="{t}" text-anchor="middle">{texto}</text></g>')


PINES = [(1, 104, 613, ROJO), (2, 619, 250, ROJO), (3, 1028, 425, ROJO), (4, 678, 430, CELESTE), (5, 935, 353, CELESTE),
         (6, 827, 420, CELESTE), (7, 902, 450, CELESTE), (8, 828, 137, AMARILLO), (9, 894, 267, AMARILLO),
         (10, 973, 437, AMARILLO), (11, 695, 118, VIOLETA), (12, 625, 565, VIOLETA)]
pines = ''.join(
    f'<g class="pin" data-p="{n}" transform="translate({x} {y})"><g><circle class="onda" r="19" fill="none" stroke="{c}" stroke-width="4"/>'
    f'<circle r="19" fill="{c}" stroke="#fff" stroke-width="3.5"/>'
    f'<text y="7" text-anchor="middle" fill="{NOCHE if c == AMARILLO else "#fff"}">{n}</text></g></g>' for n, x, y, c in PINES)

svg = f'''<svg class="plano-svg" viewBox="70 18 1014 717" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Mapa de los nuevos accesos a Neuquén Capital con los doce puntos de obra: doble calzada, puentes, accesos ordenados y nuevas conexiones">
<path d="{urbano}" fill="#8fbcff" fill-opacity=".09" fill-rule="evenodd"/>
<image href="{TRAMA}" x="{VX0}" y="{VY0}" width="{VX1 - VX0}" height="{VY1 - VY0}" preserveAspectRatio="none" opacity=".4"/>
<path d="{parques}" fill="{VERDE}" fill-opacity=".2"/>
<path d="{agua}" fill="#1c93d6" fill-opacity=".85" fill-rule="evenodd"/>
{trazo(autopistas, "#051c4a", 9)}{trazo(autopistas, "#7ba3e3", 3.6)}
<defs><linearGradient id="borde-n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{FONDO}"/><stop offset="1" stop-color="{FONDO}" stop-opacity="0"/></linearGradient>
<linearGradient id="borde-s" href="#borde-n" x1="0" y1="1" x2="0" y2="0"/></defs>
<rect x="-200" y="-300" width="1600" height="339" fill="{FONDO}"/><rect x="-200" y="736" width="1600" height="300" fill="{FONDO}"/>
<rect x="-200" y="38" width="1600" height="46" fill="url(#borde-n)"/><rect x="-200" y="672" width="1600" height="65" fill="url(#borde-s)"/>
{trazo(violeta + perlas + rojo + rp7 + tramo46, "#fff", 13, ' class="borde"')}
{trazo(rp7, VERDE, 8.5)}{trazo(violeta + perlas, VIOLETA, 8.5)}{trazo(rojo + tramo46, ROJO, 9)}
{trazo(ruta(64) + tramo46, "#fff", 2)}
<path d="M602.6 71L583 103L621 103Z" fill="{ROJO}"/><path d="M789 24L773 56L806 56Z" fill="{VERDE}"/>
<g class="rotulos">
<text class="ciudad" x="708" y="72" text-anchor="middle">Centenario</text>
<text class="ciudad" x="413" y="595" text-anchor="middle">Plottier</text>
<text class="ciudad grande" x="918" y="650" text-anchor="middle">Neuquén</text>
<text class="rio" transform="translate(975 250) rotate(77)">Río Neuquén</text>
<text class="rio" x="560" y="682">Río Limay</text>
{cartel(573, 310, "RP 67", 80)}{cartel(862, 194, "RP 7", 68)}{cartel(430, 447, "AUTOVÍA RN 22", 176, True)}{cartel(199, 630, "RN 22", 82, True)}
<g class="cartel" transform="translate(896 66)"><rect x="-76" y="-14" width="152" height="28" rx="7" fill="{VERDE}"/><text y="5.5" fill="{NOCHE}" text-anchor="middle">RP 7 · Finalizada</text></g>
</g>
{pines}
</svg>'''
(AQUI / 'mapa-accesos.svg').write_text(svg, encoding='utf-8')
print(f'mapa-accesos.svg {len(svg) // 1024} KB · calles {(RAIZ / "scroll" / TRAMA).stat().st_size // 1024} KB')
