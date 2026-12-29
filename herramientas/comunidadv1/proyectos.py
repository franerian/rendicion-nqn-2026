"""Mapa de «Proyectos» (oleoducto VMOS, SESA y Argentina LNG) para /comunidadv1, en vectores.
Geometría trazada de la lámina de la principal (1920×1080 px, img/proyectos/oleoducto-sesa-argentina-lng-v3.webp); datos en proyectos-datos.json."""
import json, pathlib
D = json.load(open(pathlib.Path(__file__).with_name('proyectos-datos.json')))
R = D['rutas']
pl = lambda pts: 'M' + 'L'.join(f'{x} {y}' for x, y in pts)
VB = '520 20 1400 1150'

# (clave, clase de color, orden de dibujo)
LINEAS = [('dn', 'r', 0), ('vmos', 'r', 1), ('petroleo', 'r', 2), ('sesa2', 'c', 3), ('lng_a', 'p', 4), ('lng_b', 'p', 4), ('sesa1', 'w', 5)]
# (texto, clase, x, y, ancho, alto, punto de partida)
TAGS = [('Duplicar Norte', 'r', 600, 99, 270, 44, (902, 121)), ('VMOS', 'r', 700, 176, 136, 44, (864, 207)),
        ('SESA Etapa 2', 'c', 600, 262, 236, 44, (869, 282)), ('Argentina LNG', 'p', 560, 326, 244, 44, (831, 348))]
PUNTOS = [('r', 1523, 982), ('p', 1511, 918), ('p', 1505, 955), ('c', 1494, 872), ('w', 1497, 838)]

def capas():
    tierra = pl(D['neu'] + [(512, 832), (400, 832), (400, 0), (770, 0)]) + 'Z'
    mar = pl([(1494, 1180)] + D['costa'][1:-1] + [(2000, 800), (2000, 1180)]) + 'Z'
    ctx_fill = f'<path class="pr-tierra" d="{tierra}"/><path class="pr-mar" d="{mar}"/><path class="pr-lim" d="{pl(D["neu"])}"/>'
    rios = '<g class="vm-ctx pr-rios">' + ''.join(f'<path d="{pl(v)}"/>' for v in D['rios'].values()) + '</g>'
    rutas = ''.join(f'<g class="vm-ruta pr-{c}" style="--i:{i}"><path class="halo" pathLength="1" d="{pl(R[k])}"/><path class="lin" pathLength="1" d="{pl(R[k])}"/></g>' for k, c, i in LINEAS)
    ramal = f'<path class="pr-ramal" d="{pl(R["sesa1_ramal"])}"/>'
    puntos = ''.join(f'<circle class="pr-dot {c}" cx="{x}" cy="{y}" r="15"/>' for c, x, y in PUNTOS)
    puntos += ''.join(f'<circle class="pr-dot {c}" cx="{x}" cy="{y}" r="15"/>' for t, c, tx, ty, w, h, (x, y) in TAGS)
    tags = ''.join(f'<g class="vm-tag pr-{c}" style="--i:{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9"/><text x="{x + w / 2}" y="{y + h / 2 + 10}" text-anchor="middle">{t}</text></g>'
                   for i, (t, c, x, y, w, h, _) in enumerate(TAGS))
    tags += '<g class="vm-tag pr-w" style="--i:5"><rect x="1500" y="630" width="232" height="46" rx="9"/><text x="1616" y="662" text-anchor="middle">SESA Etapa 1</text></g>'
    lugares = ''.join(f'<g class="vm-pueblo"><text x="{x}" y="{y}" text-anchor="{a}">{t}</text></g>' for t, x, y, a in
                      [('Añelo', 900, 234, 'start'), ('Tratayen', 800, 252, 'end'), ('Puerto Argentino', 1608, 912, 'start'),
                       ('Punta', 1558, 992, 'start'), ('Colorada', 1558, 1024, 'start')])
    reg = ('<text class="pr-reg" x="600" y="530">NEUQUÉN</text><text class="pr-reg" x="790" y="874">RÍO NEGRO</text>'
           '<text class="pr-reg m" x="1736" y="982">OCÉANO</text><text class="pr-reg m" x="1736" y="1012">ATLÁNTICO</text>')
    return ctx_fill, rios, rutas + ramal, puntos, tags, lugares, reg
