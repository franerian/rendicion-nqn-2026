"""Mapa de «Corredores bioceánicos» para /comunidadv2, en vectores con la estética de v2.
Geometría sacada de la lámina de v1 (img/comunidadv1/mapa-corredores-v1.webp, 1920×1080): ejes de color por columna/fila y contorno
de la provincia de plan vial alineado con ella; datos en corredores-datos.json."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'comunidadv1'))
import planvial   # suave(), flecha(), puerto()
D = json.load(open(pathlib.Path(__file__).with_name('corredores-datos.json')))
VB = '350 40 1090 1020'

# (líneas, x final del texto, y de la primera línea, centro de la flecha)
PASOS = [(['MINAS ÑUBLE'], 630, 188, (662, 178)), (['PICHACHÉN'], 600, 341, (649, 322)), (['PINO HACHADO'], 628, 555, (692, 553)),
         (['ICALMA'], 608, 603, (635, 594)), (['MAMUIL', 'MALAL'], 578, 710, (607, 733)), (['CARIRRIÑE'], 548, 786, (575, 777)),
         (['HUA HUM'], 548, 845, (577, 836)), (['CARDENAL', 'SAMORÉ'], 522, 944, (545, 957))]

def capas():
    fr = planvial.suave(D['frontera'], True, .45)
    fondo = f'<path class="co-tierra" d="{fr}"/><path class="co-lim" d="{fr}"/>'
    orden = [('t', 'Pichachén – RP6', 0), ('g', 'Chos Malal – Confluencia por RP7', 1), ('r', 'Camino de la Fe', 2), ('y', 'Pino Hachado – RN22', 3)]
    rutas = ''.join(f'<path class="co-{k}" pathLength="1" style="--i:{i}" d="{planvial.suave(D[k])}"/>' for k, _, i in orden)
    rutas = f'<g class="co-l">{rutas}</g>'
    pasos = ''
    for lineas, xe, y0, (ax, ay) in PASOS:
        pasos += planvial.flecha(ax, ay).replace('pv-fl', 'co-fl')
        pasos += '<g class="co-txt">' + ''.join(f'<text x="{xe}" y="{y0 + 28 * j}" text-anchor="end">{t}</text>' for j, t in enumerate(lineas)) + '</g>'
    ptos = (planvial.puerto(1085, 196, ['Hacia puerto', 'Bs. As. / Rosario']) + planvial.puerto(1196, 520, ['Hacia puerto', 'Bahía Blanca /', 'San Antonio Oeste']))
    ptos = ptos.replace('pv-pto', 'co-pto').replace('pv-txt s', 'co-txt s')
    return fondo, rutas, pasos, ptos
