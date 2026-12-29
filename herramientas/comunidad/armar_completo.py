#!/usr/bin/env python3
"""Arma scroll/comunidad.html = la rendición de cuentas COMPLETA (las mismas pantallas, textos, videos y teclado que
scroll/informe-scroll.html) con la identidad «Comunidad» (Manual reducido de marca): azul #006fe8 protagonista,
verde #00e379 detalle, celeste #31c4f3 fondo; tipografía DM Sans; logo Comunidad en la barra y en el cierre.

Es una «piel» sobre el informe, no una copia a mano: cada vez que cambia informe-scroll.html alcanza con correr
    python3 -I herramientas/comunidad/armar_completo.py
y después herramientas/publicar.sh. Lo que hace:
  1. toma el HTML del informe tal cual (cuerpo, CSS y JS);
  2. cambia la paleta del CSS y de los SVG en línea (tabla COLORES: oscuros → azul de la marca, crema → blanco, coral → celeste,
     verde y turquesa → verde y celeste del manual);
  3. cambia la fuente (Manrope → DM Sans);
  4. cambia los logos (barra, portada, cierre) por los de Comunidad;
  5. agrega al final del CSS herramientas/comunidad/estilo-completo.css (tarjetas con la esquina cuadrada, barra azul, viñetas verdes…).
El diseño de las 7 pantallas de la primera ronda (plantilla) quedó congelado en /comunidad-dsn (herramientas/comunidad-dsn/).
"""
import pathlib, re

RAIZ = pathlib.Path(__file__).resolve().parents[2]
AQUI = pathlib.Path(__file__).resolve().parent
inf = (RAIZ / 'scroll' / 'informe-scroll.html').read_text(encoding='utf-8')
css_extra = (AQUI / 'estilo-completo.css').read_text(encoding='utf-8')

def una_vez(s, viejo, nuevo, n=1):
    assert s.count(viejo) == n, f'cambió el informe: {viejo[:70]!r} aparece {s.count(viejo)} veces (esperaba {n})'
    return s.replace(viejo, nuevo)

# ---------- 1 · paleta ----------
# (r,g,b) del informe → (r,g,b) de Comunidad; el alfa no cambia
RGBA = {
    (3, 24, 32): (0, 62, 156), (3, 20, 28): (0, 62, 156), (4, 22, 30): (0, 62, 156),   # velos y bloques oscuros → azul profundo
    (3, 57, 77): (0, 80, 190),                                                         # navy → azul medio
    (253, 243, 224): (255, 255, 255),                                                  # crema → blanco
    (138, 184, 106): (0, 227, 121), (62, 111, 44): (0, 111, 232),                      # verde → verde del manual
    (5, 174, 181): (49, 196, 243),                                                     # turquesa → celeste
    (235, 100, 88): (49, 196, 243), (238, 102, 86): (49, 196, 243),                    # coral → celeste
}
HEX = {
    '#fdf3e0': '#ffffff', '#e9f0dd': '#e6f1ff',
    '#8ab86a': '#00e379', '#a9cf8d': '#6df0b0', '#6bc539': '#00e379',
    '#05aeb5': '#31c4f3', '#07b4b6': '#31c4f3', '#00a4af': '#16a6dd',
    '#eb6458': '#31c4f3', '#f7604d': '#31c4f3',
    '#031820': '#0057c9', '#06202a': '#006fe8', '#0b2530': '#0057c9', '#0a1f2c': '#0057c9', '#071a22': '#0057c9',
    '#052a38': '#0057c9', '#03293c': '#0057c9', '#03394d': '#006fe8',
    '#3e6f2c': '#006fe8', '#b3382d': '#006fe8', '#08777f': '#006fe8', '#4f6b76': '#4a78b8', '#a8b9ba': '#cfe3fb',
}

VELO = 0.82   # los velos y bloques oscuros del informe pasan a un azul más liviano: se les baja el alfa (el manual usa velos suaves)
OSCUROS = {(3, 24, 32), (3, 20, 28), (4, 22, 30)}

def rgba(m):
    r, g, b = (int(x) for x in (m.group(2), m.group(3), m.group(4)))
    alfa = m.group(6)
    if (r, g, b) in OSCUROS and alfa is not None:
        alfa = f'{min(1.0, float(alfa) * VELO):.2f}'.rstrip('0').rstrip('.') or '0'
    if (r, g, b) in RGBA:
        r, g, b = RGBA[(r, g, b)]
    return f'{m.group(1)}({r},{g},{b}' + (f',{alfa}' if alfa is not None else '')

html = re.sub(r'(rgba?)\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)(\s*,\s*([\d.]+))?', rgba, inf)
html = re.sub(r'#[0-9a-fA-F]{6}\b', lambda m: HEX.get(m.group(0).lower(), m.group(0)), html)

# ---------- 2 · fuente ----------
html = una_vez(html, 'https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700;800&display=swap',
               'https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,300;9..40,400;9..40,500;9..40,600;9..40,700;9..40,800;9..40,900&display=swap')
html = html.replace('font-family="Manrope,sans-serif"', 'font-family="DM Sans,sans-serif"')

# ---------- 3 · logos ----------
LOGO = 'img/comunidad/logo-horizontal-negativo-v1.webp'
html = una_vez(html, '<a class="bar-brand" href="#top" aria-label="Ir al inicio"><img src="img/marca/nqn-crema.png" alt="nqn"></a>',
               f'<a class="bar-brand" href="#top" aria-label="Ir al inicio"><img src="{LOGO}" alt="Comunidad" width="1590" height="208"></a>')
html = una_vez(html, '<div class="hero-logos"><img src="img/marca/provincia-neuquen-escudo-crema.png" alt="Provincia del Neuquén. Gobierno de la Provincia del Neuquén" width="755" height="153"></div>',
               '<div class="hero-logos"><img src="img/comunidad/logo-horizontal-negativo-alfa-v1.webp" alt="Comunidad" width="1590" height="208"></div>')
html = una_vez(html, '''    <span class="sr">Cierre · Gobierno de la Provincia del Neuquén</span>
    <img src="img/marca/provincia-neuquen-escudo-crema.png" alt="Provincia del Neuquén. Gobierno de la Provincia del Neuquén" width="755" height="153" loading="lazy">''',
               '''    <span class="sr">Cierre · Sigamos cambiando Neuquén · Comunidad</span>
    <img class="ec-titular" src="img/comunidad/sigamos-titular-degrade-v1.svg" alt="Sigamos cambiando Neuquén" loading="lazy">
    <img class="ec-logo" src="img/comunidad/logo-horizontal-positivo-v1.webp" alt="Comunidad" width="1590" height="208" loading="lazy">''')

# ---------- 3b · sin «del Gobierno de la Provincia del Neuquén» (pedido del 15-dic): portada y anteúltima pantalla quedan en «Rendición de cuentas» ----------
SUB = '<span class="c">del Gobierno de la Provincia del Neuquén</span>'
html = una_vez(html, SUB, '', 2)
html = una_vez(html, '<span class="sr">Rendición de cuentas del Gobierno de la Provincia del Neuquén</span>', '<span class="sr">Rendición de cuentas</span>')

# ---------- 3c · medios propios de /comunidad (16-dic); el informe principal no cambia ----------
# videos sin el logo de Neuquén del final: GNL funde a negro (60,8 s; la voz pisaba el logo) y «nuevos accesos» sin pack de cierre (66,7 s)
for viejo, nuevo, n in (
    ('video/gnl-energia-al-mundo-v4.mp4', 'video/comunidad/gnl-energia-al-mundo-cm-v1.mp4', 1),
    ('video/gnl-energia-al-mundo-v4-sd.mp4', 'video/comunidad/gnl-energia-al-mundo-cm-v1-sd.mp4', 1),
    ('video/accesos-neuquen-v2.mp4', 'video/comunidad/accesos-neuquen-cm-v1.mp4', None),
    ('video/accesos-neuquen-v2-sd.mp4', 'video/comunidad/accesos-neuquen-cm-v1-sd.mp4', None),
    # láminas del 16-dic (PNG 1920 × 1080 de Descargas, «Plan vial · 3 Proyectos / 2 Corredores / 1 Red provincial»)
    ('img/proyectos/oleoducto-sesa-argentina-lng-v3.webp', 'img/comunidad/proyectos-energia-cm-v1.webp', None),
    ('img/plan-vial/08-corredores-bioceanicos-v3.webp', 'img/comunidad/corredores-bioceanicos-cm-v1.webp', None),
    ('img/plan-vial/09-plan-vial-2100-km-v7.webp', 'img/comunidad/plan-vial-2100-cm-v1.webp', None),
):
    veces = html.count(viejo)
    assert veces >= 1 and (n is None or veces == n), f'cambió el informe: {viejo!r} aparece {veces} veces'
    html = html.replace(viejo, nuevo)

# ---------- 3d · «Neuquén vive» sin su logo (pedido del 16-dic): queda el título «7 formas…» ----------
html = una_vez(html, '          <img class="nv-logo" src="img/marca/neuquen-vive.png" alt="Neuquén vive" width="1200" height="416" loading="lazy" decoding="async">\n', '')

# ---------- 3e · #19, segunda parada: el mapa del empleo privado formal (16-dic; gráfico de Politikon Chaco del usuario, redibujado por mapa_empleo.py) ----------
mapa = (AQUI / 'mapa-empleo.svg').read_text(encoding='utf-8')
barras = ''.join(f'<li class="{c}" style="--v:{v}"><span>{n}</span><i></i><b>{t}</b></li>' for n, v, t, c in (
    ('Neuquén', 1.0, '+10,3%', 'nq'), ('Río Negro', .29, '+3,0%', 'rn'), ('Tucumán', 0, '0,0%', 'cero'), ('Total país', .44, '−4,5%', 'neg')))
parada = f'''
      <article class="step" data-img="0"><div class="card light huge cons-card bare empm">
        <h3 class="sr">Empleo privado formal en el país</h3>
        <div class="empm-txt">
          <p class="say big">Neuquén, la provincia que más empleo privado generó</p>
          <p class="empm-sub">Variaciones del empleo privado formal</p>
          <p class="empm-vs">Septiembre 2026 <span>vs.</span> <b>noviembre 2023</b></p>
          <div class="empm-kpi">
            <div><p class="num m">+10,3%</p><p class="lbl">crecimiento en Neuquén</p></div>
            <div><p class="num m">+14.722</p><p class="lbl">nuevos empleos registrados</p></div>
          </div>
          <ul class="empm-bars">{barras}</ul>
        </div>
        {mapa}      </div></article>'''
ancla = html.index('<p class="num s">186</p>')
fin = html.index('</article>', ancla) + len('</article>')
html = html[:fin] + parada + html[fin:]

# ---------- 4 · cabecera y estilo propio ----------
html = una_vez(html, '<title>Rendición de cuentas Neuquén</title>', '<title>Comunidad · Rendición de cuentas Neuquén</title>\n<meta name="robots" content="noindex">\n<meta name="theme-color" content="#006fe8">')
html = una_vez(html, '</style>', css_extra + '\n</style>')

assert html.lstrip().startswith('<meta')
html = '<!doctype html>\n<html lang="es">\n' + html
dest = RAIZ / 'scroll' / 'comunidad.html'
dest.write_text(html, encoding='utf-8')
print(f'{dest.relative_to(RAIZ)}: {len(html.encode()):,} bytes')
