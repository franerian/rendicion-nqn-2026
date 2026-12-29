"""Mapa del «Plan vial Neuquén 2026» para /comunidadv1, en vectores.
Geometría trazada a mano sobre la lámina de la principal (1920×1080 px, img/plan-vial/09-plan-vial-2100-km-v7.webp) y
coloreada por estado de obra; datos en planvial-datos.json (clase, discontinua, puntos)."""
import json, pathlib, math
D = json.load(open(pathlib.Path(__file__).with_name('planvial-datos.json')))
VB = '412 140 1156 925'

def suave(pts, cerrado=False, t=.5):
    """Catmull-Rom → Bézier."""
    p = [tuple(q) for q in pts]
    if len(p) == 2: return f'M{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}'
    if cerrado: P = [p[-1]] + p + [p[0], p[1]]
    else: P = [p[0]] + p + [p[-1]]
    d = f'M{p[0][0]} {p[0][1]}'
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) * t / 3 * 1, p1[1] + (p2[1] - p0[1]) * t / 3 * 1)
        c2 = (p2[0] - (p3[0] - p1[0]) * t / 3 * 1, p2[1] - (p3[1] - p1[1]) * t / 3 * 1)
        d += f'C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]} {p2[1]}'
    return d + ('Z' if cerrado else '')

PASOS = [('Minas Ñuble', [261], 891, (921, 262)), ('Pichachén', [396], 858, (910, 395)), ('Pino Hachado', [598], 890, (952, 607)),
         ('Icalma', [643], 868, (895, 643)), ('Mamuil Malal', [746, 762], 844, (873, 771)), ('Carirriñe', [811], 815, (841, 812)),
         ('Hua Hum', [865], 817, (846, 866)), ('Cardenal Samoré', [956, 973], 786, (813, 973))]

def flecha(cx, cy):
    return (f'<path class="pv-fl" d="M{cx - 17} {cy}H{cx + 17}M{cx - 17} {cy}l9 -8M{cx - 17} {cy}l9 8M{cx + 17} {cy}l-9 -8M{cx + 17} {cy}l-9 8"/>')

def puerto(x, y, lineas):
    ic = (f'<g class="pv-pto" transform="translate({x} {y})"><path d="M2 28h42l-8 12H10z"/><path d="M11 15h22v13H11z"/><path d="M17 5h10v10H17z"/>'
          '<path class="l" d="M0 47q5.5 -5 11 0t11 0t11 0t11 0"/></g>')
    tx = ''.join(f'<text x="{x}" y="{y + 76 + i * 26}">{t}</text>' for i, t in enumerate(lineas))
    return ic + f'<g class="pv-txt s">{tx}</g>'

def capas():
    cls = {'r': 'r', 'g': 'g', 't': 't', 'y': 'y', 'c': 'c'}
    fondo = f'<path class="pr-tierra" d="{suave(D["frontera"], True, .45)}"/><path class="pr-lim" d="{suave(D["frontera"], True, .45)}"/>'
    corr = ''; resto = ''
    for k, disc, pts in D['L']:
        d = suave(pts)
        yy = sum(q[1] for q in pts) / len(pts)
        delay = int((yy - 150) / 900 * 1500)
        if k in 'cy':
            corr += f'<path class="pv-{k} pv-draw" pathLength="1" style="--d:{delay}" d="{d}"/>'
        else:
            resto += f'<path class="pv-{k}{" dis" if disc else ""}" style="--d:{delay}" d="{d}"/>'
    rutas = f'<g class="pv-l">{corr}{resto}</g>'
    # etiquetas de pasos
    pasos = ''
    for nombre, ys, xr, (ax, ay) in PASOS:
        pasos += flecha(ax, ay)
        txt = nombre.upper().split(' ')
        if len(ys) == 2:
            a, b = {'Mamuil Malal': ('MAMUIL', 'MALAL'), 'Cardenal Samoré': ('CARDENAL', 'SAMORÉ')}[nombre]
            pasos += f'<g class="pv-txt"><text x="{xr}" y="{ys[0] + 1}" text-anchor="end">{a}</text><text x="{xr}" y="{ys[0] + 29}" text-anchor="end">{b}</text></g>'
        else:
            pasos += f'<g class="pv-txt"><text x="{xr}" y="{ys[0] + 8}" text-anchor="end">{nombre.upper()}</text></g>'
    # corredores y camino de la fe
    lab = ('<g class="pv-lab lc"><path class="ld" d="M758 449L880 404"/><circle cx="745" cy="453" r="11"/><circle class="in" cx="745" cy="453" r="4.5"/>'
           '<g class="pv-txt k"><text x="717" y="441" text-anchor="end">CORREDOR BIOCEÁNICO</text><text x="717" y="470" text-anchor="end">PICHACHÉN – RP6</text></g></g>'
           '<g class="pv-lab ly"><path class="ld" d="M758 537L897 598"/><circle cx="745" cy="533" r="11"/><circle class="in" cx="745" cy="533" r="4.5"/>'
           '<g class="pv-txt k"><text x="717" y="521" text-anchor="end">CORREDOR BIOCEÁNICO</text><text x="717" y="550" text-anchor="end">PINO HACHADO – RN22</text></g></g>'
           '<g class="pv-lab lr"><path class="ld" d="M1092 218L968 268"/><circle cx="1104" cy="214" r="11"/><circle class="in" cx="1104" cy="214" r="4.5"/>'
           '<g class="pv-txt k"><text x="1126" y="223">CAMINO DE LA FE</text></g></g>')
    ptos = puerto(1325, 318, ['Hacia puerto', 'Bs. As. / Rosario']) + puerto(1352, 549, ['Hacia puerto', 'Bahía Blanca /', 'San Antonio Oeste'])
    return fondo, rutas, pasos, lab, ptos
