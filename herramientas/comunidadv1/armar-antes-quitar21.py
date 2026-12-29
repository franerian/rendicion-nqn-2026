#!/usr/bin/env python3
"""Arma scroll/comunidadv1.html: las 27 láminas de «Comunidad · Rendición de cuentas (propuesta social)»
como presentación de scroll, con la paleta del manual de marca, videos de fondo y el mismo manejo con teclado.

    python3 -I herramientas/comunidadv1/armar.py  &&  herramientas/publicar.sh

Página aparte: no toca scroll/informe-scroll.html ni /comunidad. Estilo en estilo.css y motor en motor.js (van en línea).
"""
import pathlib, re, subprocess

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
SCROLL = RAIZ / 'scroll'
IMG = 'img/comunidadv1'

# ---------- piezas ----------
ICONOS = {
    'pileta': '<path d="M2 18c2 0 2-1.4 4-1.4S8 18 10 18s2-1.4 4-1.4S16 18 18 18s2-1.4 4-1.4M2 22c2 0 2-1.4 4-1.4S8 22 10 22s2-1.4 4-1.4S16 22 18 22s2-1.4 4-1.4M8 14V5a2.5 2.5 0 0 1 5 0M16 14V5a2.5 2.5 0 0 1 5 0M8 9h8"/>',
    'gota': '<path d="M12 3s6.5 7 6.5 11.5a6.5 6.5 0 0 1-13 0C5.500 10 12 3 12 3zM3 22h18"/>',
    'mayor': '<circle cx="9" cy="7" r="4"/><path d="M2 21a7 7 0 0 1 12-5M15 15l2.5 2.5L22 13"/>',
    'pelota': '<circle cx="12" cy="12" r="10"/><path d="M12 7l4.5 3.3-1.7 5.2H9.2l-1.7-5.2zM12 2v5M22 9l-5.500 1.300M18 20l-3.200-4.500M6 20l3.200-4.500M2 9l5.500 1.300"/>',
    'casa': '<path d="M3 11l9-8 9 8M5 9.500V21h14V9.500M10 21v-6h4v6"/>',
    'pesos': '<circle cx="12" cy="12" r="10"/><path d="M15.500 8.500C14.800 7.500 13.500 7 12 7c-2 0-3.500 1-3.500 2.500S10 11.600 12 12s3.500 1 3.500 2.500S14 17 12 17c-1.500 0-2.800-.6-3.500-1.600M12 5v2M12 17v2"/>',
    'edificio': '<path d="M4 21V5l9-2v18M13 9l7 2v10M2 21h20M7 8h3M7 12h3M7 16h3M16 14h1M16 17h1"/>',
    'llave': '<circle cx="7.500" cy="16.500" r="4.500"/><path d="M11 13l10-10M17 7l3 3M14 10l2 2"/>',
    'hospital': '<path d="M4 21V5h16v16M2 21h20M12 8v6M9 11h6M10 21v-4h4v4"/>',
    'obra': '<path d="M4 21V9l8-6 8 6v12M2 21h20M8 12h8M8 16h8"/>',
    'tilde': '<circle cx="12" cy="12" r="10"/><path d="M7.500 12.300l3 3 6-6.300"/>',
    'corazon': '<path d="M12 21S3 15.500 3 9.200A5 5 0 0 1 12 6a5 5 0 0 1 9 3.200C21 15.500 12 21 12 21zM7 12h3l1.500-2.500 2 5L15 12h2"/>',
    'escudo': '<path d="M12 2l8 3v6c0 5.500-3.500 9-8 11-4.500-2-8-5.500-8-11V5zM8.500 11.500l2.500 2.500 4.500-5"/>',
    'fuego': '<path d="M12 2c1 4 6 6 6 12a6 6 0 0 1-12 0c0-3 1.500-5 3-6 0 2 1 3 2 3 1.500-2.500.5-6 1-9z"/>',
    'ducto': '<path d="M2 9h6v6H2zM16 9h6v6h-6zM8 12h8"/>',
    'barco': '<path d="M3 16l2 5h14l2-5-9-3zM6 14V8h12v6M9 8V4h6v4"/>',
    'rayo': '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    'chat': '<path d="M21 12a9 9 0 0 1-13.200 8L3 21l1.200-4.500A9 9 0 1 1 21 12zM8 10h8M8 14h5"/>',
    'avion': '<path d="M3 11l18-8-8 18-2.500-7.500z"/>',
    'auto': '<path d="M5 16V9l2-4h10l2 4v7M3 16h18M5 16v3h3v-3M16 16v3h3v-3M5 10h14M8 13h1M15 13h1"/>',
    'camion': '<path d="M2 6h12v10H2zM14 10h4l4 4v2h-8z"/><circle cx="6.500" cy="18" r="2"/><circle cx="17.500" cy="18" r="2"/>',
    'candado': '<path d="M5 11h14v10H5zM8 11V7a4 4 0 0 1 8 0v4"/>',
    'doc': '<path d="M6 2h9l5 5v15H6zM14 2v6h6M9 13h8M9 17h8"/>',
    'area': '<path d="M3 8V3h5M16 3h5v5M21 16v5h-5M8 21H3v-5"/><rect x="9" y="9" width="6" height="6" rx="1"/>',
    'gente': '<circle cx="12" cy="7" r="3.500"/><path d="M6.500 20v-3a5.500 5.500 0 0 1 11 0v3M4.500 12.500a2.500 2.500 0 1 1 1-4.800M19.500 12.500a2.500 2.500 0 1 0-1-4.800M2 19v-2a3.500 3.500 0 0 1 4-3.500M22 19v-2a3.500 3.500 0 0 0-4-3.500"/>',
    'calendario': '<path d="M3 5h18v16H3zM3 10h18M8 2v5M16 2v5"/>',
    'torre': '<path d="M7 21L11 4h2l4 17M8.500 15h7M9.500 10h5M3 21h18M13 4l7 3v5"/>',
    'billete': '<path d="M2 6h20v12H2z"/><circle cx="12" cy="12" r="3"/><path d="M5.500 9.500v5M18.500 9.500v5"/>',
    'blindado': '<path d="M12 2l8 3v6c0 5.500-3.500 9-8 11-4.500-2-8-5.500-8-11V5z"/><path d="M9 11h6v5H9zM10 11V9.500a2 2 0 0 1 4 0V11"/>',
    'revision': '<path d="M18 9V7l-5-5H4v20h9M13 2v5h5M7 10h5M7 14h3"/><circle cx="16" cy="16" r="4"/><path d="M19 19l3 3"/>',
    'megafono': '<path d="M3 10v4h4l9 5V5l-9 5zM7 14l1.500 6h3L10 15M19 9l3-2M19 15l3 2M20 12h2"/>',
    'veda': '<circle cx="12" cy="12" r="10"/><path d="M5 5l14 14"/>',
    'abajo': '<path d="M12 3v18M5 14l7 7 7-7"/>',
}

def ic(n, cls='ic'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONOS[n]}</svg>'

LOGO = 'img/comunidad/logo-horizontal-negativo-alfa-v1.webp'

def logo(extra=''):
    return f'<img class="logo {extra}" src="{LOGO}" alt="Comunidad" width="1590" height="208">'

def eb(t):
    return ('<p class="eb r"><svg viewBox="0 0 66 24" aria-hidden="true"><path class="c1" d="M3 3l9 9-9 9"/><path class="c2" d="M27 3l9 9-9 9"/>'
            f'<path class="c3" d="M51 3l9 9-9 9"/></svg>{t}</p>')

def poster(video, seg=2):
    """cartel del video de fondo (cuadro a los 2 s); se genera una sola vez."""
    base = pathlib.Path(video).stem
    rel = f'{IMG}/cartel-{base}-v1.webp' if seg == 2 else f'{IMG}/cartel-{base}-s{seg}-v1.webp'
    dst = SCROLL / rel
    if not dst.exists():
        tmp = dst.with_suffix('.png')
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(seg), '-i', str(SCROLL / video), '-frames:v', '1',
                        '-vf', 'scale=1600:-2', '-update', '1', str(tmp)], check=True)
        subprocess.run(['cwebp', '-quiet', '-q', '72', str(tmp), '-o', str(dst)], check=True)
        tmp.unlink()
    return rel

def video(v, cls=''):
    assert (SCROLL / v).is_file(), v
    m = v[:-4] + '-m.mp4'
    dm = f' data-m="{m}"' if (SCROLL / m).is_file() else ''
    return (f'<video class="bg {cls}" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1" '
            f'poster="{poster(v)}" data-src="{v}"{dm}></video>')

def foto(nombre, cls='', pos=None, extra=''):
    rel = f'{IMG}/{nombre}-v2.webp' if nombre == 'foto-saludando' else f'{IMG}/{nombre}-v1.webp'   # saludando: contorno del pelo corregido
    assert (SCROLL / rel).is_file(), rel
    st = f' style="{("object-position:" + pos + ";") if pos else ""}{extra}"' if (pos or extra) else ''
    return f'<img class="bg zoom {cls}" src="{rel}" alt="" loading="lazy" decoding="async"{st}>'

SLIDES = []

def video_cm(titulo, base, seg=2, k=None):
    """pantalla de video narrado (versión Comunidad, con sonido): cartel + botón de play, sin autoplay. Igual que la presentación
    principal: clic / Enter / espacio / «siguiente» lo abren en pantalla completa (la capa de la placa k de accesos rápidos), al terminar
    pasa a la pantalla siguiente; en celular se reproduce en su lugar y a pantalla completa del navegador."""
    assert (SCROLL / f'{base}.mp4').is_file() and (SCROLL / f'{base}-sd.mp4').is_file(), base
    sl(titulo, f'<video playsinline preload="none" aria-label="{titulo}" poster="{poster(base + ".mp4", seg)}" '
               f'data-src="{base}.mp4" data-m="{base}-sd.mp4" data-k="{k}"></video>'
               f'<button class="play" type="button" aria-label="Reproducir el video"></button>', 'con-video')

def sl(titulo, cuerpo, cls=''):
    n = len(SLIDES) + 1
    SLIDES.append(f'<section class="sl {cls}" id="p{n:02d}" data-n="{n:02d}" aria-label="{titulo}">\n{cuerpo}\n</section>')

def num(t, cls=''):
    return f'<strong class="num {cls}" data-cuenta>{t}</strong>'

def card(n, txt, color='', icono=None, d=0, cls=''):
    i = ic(icono) if icono else ''
    return f'<div class="card r {cls}" style="--d:{d}">{i}{num(n, color)}<span>{txt}</span></div>'

def divisor(titulo_sr, medio, h, bajada='', lado=''):
    b = f'<p class="baj r" style="--d:2">{bajada}</p>' if bajada else ''
    sl(titulo_sr, f'''{medio}<i class="veil v-abajo"></i>
<svg class="cuna" viewBox="0 0 110 1080" preserveAspectRatio="none" aria-hidden="true"><polygon class="a" points="0,0 50,0 110,540 50,1080 0,1080"/></svg>
<i class="flecha" aria-hidden="true"></i>
<div class="in fin {lado}"><h2 class="eje r">{h}</h2>{b}</div>{logo()}''', 'divisor')

# ---------- 01 portada ----------
# (quitada el 2026-12-21 a pedido)
# sl('Portada', f'''{foto('foto-portada', 'portada')}<i class="veil v-izq"></i>
# <div class="in">
# <h1 class="tapa r">Neuquén está<br>cambiando <b>y tiene<br>que cambiar más</b></h1>
# <p class="tapa-b r" style="--d:2">Lo que ordenamos, lo que hicimos<br>y lo que viene.</p>
# </div><span class="sello">{logo('en-sello')}</span>''', 'portada')

# ---------- 02 ----------
divisor('Sigamos cambiando Neuquén', foto('foto-saludando', 'saluda', pos='50% 24%'), 'Sigamos<br>cambiando<br>Neuquén',
        'Primero ordenamos. Después, invertimos en toda la provincia.')

# ---------- 03 ----------
sl('De dónde venimos', f'''<div class="mitad izq">{video('video/fondos/vaca-muerta-1-v3.mp4')}<i class="veil v-medio"></i>
<div class="in"><div class="col">{eb('De dónde venimos')}<h2 class="tt r"><span>Neuquén crecía.</span></h2>
<p class="mega r" style="--d:2">{num('+93%', 'v')}<span>creció el producto de la provincia<br>entre 2014 y 2024</span></p></div></div></div>
<div class="mitad der"><div class="in"><div class="col"><span class="fantasma" aria-hidden="true">{eb('De dónde venimos')}</span><h2 class="tt r"><b>Su gente no.</b></h2>
<ul class="filas">
<li class="r" style="--d:2">{num('+40%')}<span>de pobreza al asumir</span></li>
<li class="r" style="--d:3">{num('700')}<span>aulas tráiler</span></li>
<li class="r" style="--d:4">{num('0', 'c')}<span>becas</span></li>
</ul></div></div>{logo()}</div>''', 'partida pareja')

# ---------- 04 ----------
# «Deuda moral» (rendición #12, a pedido el 2026-12-21) reunida con «Ordenar para que alcance»: compartían tres datos
sl('Deuda moral', f'''{video('video/fondos/rolo-final-v2.mp4', 'der aplauso')}<i class="veil v-izq"></i>
<div class="in">{eb('Contra las injusticias')}<h2 class="tt r"><span><s>Deuda moral</s></span><b>Ordenamos la casa<br>para que alcance</b></h2>
<div class="g g2 angosta moral">
{card('-87%', 'de planta política, y jerarquizamos al empleado público', 'v', d=2)}
{card('24.600', 'bajas de planes sociales: no tenían sustento, eran una estafa a los neuquinos', 'v', d=3)}
{card('Fin', 'de las jubilaciones de privilegio', 'v', d=4)}
{card('Ficha limpia', 'despido de incumplidores y menos gastos corrientes', 'v medio', d=5)}
</div><ul class="chips r" style="--d:6"><li>2º en el ranking fiscal, antes 20º</li></ul></div>{logo()}''')

# ---------- 04 a 07 «Neuquén vive»: cuatro paradas, cada una con su video (rendición #40 a #43; reemplazan a «En cada lugar de la provincia», a pedido el 2026-12-22) ----------
def vm(v):
    """video de contenido en marco 16:9 (mudo, en loop; el motor lo arranca al llegar y usa la versión -m en celular)"""
    m = v[:-4] + '-m.mp4'
    assert (SCROLL / v).is_file() and (SCROLL / m).is_file(), v
    return (f'<figure class="marco r" style="--d:2"><video class="mv" muted loop playsinline preload="none" disablepictureinpicture '
            f'aria-hidden="true" tabindex="-1" poster="{poster(v)}" data-src="{v}" data-m="{m}"></video></figure>')

def vive(parada, cab, det, v):
    # fondo animado: el mismo video (versión liviana), muy desenfocado y bajo un velo azul, para que el del marco resalte
    sl(f'Neuquén vive · {parada}', f'''{video(v[:-4] + '-m.mp4', 'amb')}<i class="veil v-vive"></i>
<div class="in vive-in"><div class="vive-cab">{eb('Neuquén vive · ' + parada)}{cab}</div>
<div class="vive-det">{det}</div>{vm(v)}</div>{logo()}''', 'vive')

def inv(monto):
    return f'<p class="mega r" style="--d:2">{num(monto, "v")}<span>de inversión</span></p>'

def pts(*items):
    return '<ul class="pts">' + ''.join(f'<li class="r" style="--d:{i + 3}">{t}</li>' for i, t in enumerate(items)) + '</ul>'

def chips_(*items, d=5):
    return f'<ul class="chips r" style="--d:{d}">' + ''.join(f'<li>{t}</li>' for t in items) + '</ul>'

vive('Superarse', f'''<h2 class="tt r"><b>7 natatorios</b></h2>{inv('$ 134.000 M')}''',
     pts('<b>1 olímpico</b> en Neuquén capital, para 1.000 espectadores', '<b>6 semiolímpicos</b>:')
     + chips_('Andacollo', 'Rincón de los Sauces', 'Zapala', 'Plaza Huincul', 'Piedra del Águila', 'San Martín de los Andes'),
     'video/nv/natatorios-v4.mp4')

vive('Disfrutar', f'''<h2 class="tt r"><span>10 paseos</span><b>costeros</b></h2><p class="fig r" style="--d:1">34 km</p>{inv('$ 131.800 M')}''',
     chips_('Villa Traful', 'Las Coloradas', 'Aluminé', 'Centenario', 'Andacollo', 'Plottier', 'Moquehue', 'Senillosa', 'Neuquén Capital', 'El Chocón', d=3),
     'video/nv/paseos-v2.mp4')

vive('Expresarse', f'''<h2 class="tt r"><span>25 Centros</span><b>Deportivos Comunitarios</b></h2>{inv('$ 138.000 M')}''',
     pts('<b>12</b> en ejecución y <b>13</b> a ejecutar', '<b>34.500 m²</b> en todas las regiones')
     + f'''<div class="gym r" style="--d:5"><p>{num('116', 'c')}<span>gimnasios en total,<br>divididos en</span></p></div>'''
     + chips_('CDC', 'Gimnasios de mediano y alto rendimiento', 'SUM', 'Gimnasios escolares', d=6),
     'video/nv/cdc-v7.mp4')

vive('Encontrarse', f'''<h2 class="tt r"><span>3 centros</span><b>de convenciones</b></h2>{inv('$ 42.000 M')}''',
     chips_('Chos Malal', 'Villa Pehuenia', 'San Martín de los Andes', d=3)
     + pts('<b>8.000 m²</b> de infraestructura destinada a eventos, turismo de reuniones, congresos y capacitación')
     + '<p class="cita r" style="--d:5"><b>Una inversión estratégica</b> para romper con la estacionalidad turística, dinamizar las economías regionales y generar actividad durante todo el año, potenciando la conectividad aérea con el desarrollo de nuevos aeropuertos</p>',
     'video/nv/convenciones-v2.mp4')

# ---------- 06 ----------
divisor('Neuquén de la gente', foto('foto-eje3', pos='50% 30%'), 'Neuquén<br>de la gente', 'Para llegar a cada neuquino.', 'dcha')

# ---------- 07 ----------
sl('Becas', f'''{video('video/fondos/educacion-8-v3.mp4')}<i class="veil v-izq"></i>
<div class="in">{eb('Becas')}<h2 class="tt r"><span>Estudiar cambia</span><b>el destino<br>de una familia</b></h2>
<div class="g g1 angosta">
{card('22.019', 'becas por año', 'v', d=2, cls='linea')}
{card('8 de 10', 'becados universitarios son la primera generación de su familia', d=3, cls='linea')}
{card('75%', 'de los becados son mujeres', 'c', d=4, cls='linea')}
</div></div>{logo()}''')

# ---------- 08 ----------
sl('Escuelas', f'''{video('video/fondos/trailer-v1.mp4')}<i class="veil v-izq"></i>
<div class="in abajo">{eb('Aulas de verdad')}<h2 class="tt grande r"><span>700 aulas tráiler</span><b class="v">ninguna en 2028</b></h2>
<div class="g g3 pie">
{card('100.000 m²', 'de escuelas nuevas:<br>20 estadios Ruca Che', 'v', d=2)}
{card('65.000 m²', 'de escuelas técnicas', d=3)}
{card('$ 16.000 M', 'en el Plan Pehuén: robótica, computadoras y pizarrones', 'c', d=4)}
</div></div>{logo()}''')

# ---------- 09 ----------
sl('Trabajo', f'''{video('video/fondos/trabajo-2-v3.mp4')}<i class="veil v-izq"></i>
<div class="in abajo">{eb('Trabajo')}<h2 class="tt grande r"><span>El empleo,</span><b>la mejor política social</b></h2>
<div class="g g3 pie">
{card('+14.722', 'puestos de trabajo', 'v', d=2)}
{card('2,3%', 'de desocupación,<br>desde 6,4%', d=3)}
{card('+10,3%', 'de empleo privado desde 2023', 'c', d=4)}
</div></div>{logo()}''')

# ---------- 10 ----------
sl('Vivienda', f'''{video('video/habita/viviendas-v3.mp4', 'der')}<i class="veil v-izq"></i>
<div class="in">{eb('Tu casa')}<h2 class="tt r"><span>La casa propia</span><b>vuelve a ser posible</b></h2>
<div class="g g2 angosta">
{card('32.449', 'soluciones habitacionales', 'v', 'casa', 2)}
{card('U$S 450 M', 'invertidos en vivienda', '', 'pesos', 3)}
{card('7.387', 'soluciones en ejecución', 'c', 'edificio', 4)}
{card('+2%', 'sobre la inflación: créditos no bancarios para construir o ampliar', '', 'llave', 5)}
</div></div>{logo()}''')

# ---------- 11 ----------
chips = ''.join(f'<li>{t}</li>' for t in ('Alta complejidad', 'Cardiología infantil', 'Trasplantes', 'Oncología'))
sl('Salud', f'''{video('video/salud/hospital-v3.mp4', 'der')}<i class="veil v-izq"></i>
<div class="in">{eb('Salud')}<h2 class="tt r"><span>Alta complejidad</span><b>sin salir de Neuquén</b></h2>
<div class="g g2 angosta">
{card('42.000 m²', 'del nuevo Hospital Norpatagónico', 'v', 'hospital', 2)}
{card('+46.000 m²', 'de obras de salud en ejecución', '', 'obra', 3)}
{card('14.215 m²', 'de salud ya inaugurados', 'c', 'tilde', 4)}
{card('100%', 'financiado por Neuquén, con recursos propios', '', 'corazon', 5)}
</div><ul class="chips r" style="--d:6">{chips}</ul></div>{logo()}''')

# ---------- 12 ----------
divisor('Nació un nuevo provincialismo', foto('foto-caballos', 'saluda', pos='50% 30%'), 'Nació un nuevo<br>provincialismo',
        'Muchos partidos, un mismo proyecto neuquino.')

# ---------- 13 barril ----------
def barril_svg(pregunta=False):
    """Mismo barril (silueta, colores y orden), dibujado con volumen: franjas a escala y curvas como el cuerpo, tapa hundida con tapón."""
    cuerpo = 'M38 34C90 10 240 10 292 34c26 130 26 322 0 452-52 24-202 24-254 0C12 356 12 164 38 34z'

    def xr(y):   # borde derecho del cuerpo a la altura y
        lo, hi = 0.0, 1.0
        for _ in range(30):
            t = (lo + hi) / 2
            yy = (1 - t)**3 * 34 + 3 * (1 - t)**2 * t * 164 + 3 * (1 - t) * t * t * 356 + t**3 * 486
            lo, hi = (t, hi) if yy < y else (lo, t)
        return (1 - lo)**3 * 292 + 3 * (1 - lo)**2 * lo * 318 + 3 * (1 - lo) * lo * lo * 318 + lo**3 * 292

    def arco(y):
        return f'M{330 - xr(y):.1f} {y:.1f}Q165 {y + 36:.1f} {xr(y):.1f} {y:.1f}'

    pct = [13, 10, 17, 29, 31]
    cortes = [34 + 452 * sum(pct[:i + 1]) / 100 for i in range(4)]
    capas = ''.join(f'<path class="s{i + 2}" d="{arco(y)}L330 {y:.1f}V520H0V{y:.1f}Z"/>' for i, y in enumerate(cortes))
    filos = ''.join(f'<path class="corte" d="{arco(y)}"/>' for y in cortes[:2])
    nervios = ''.join(f'<path class="nervio-s" d="{arco(y + 5)}"/><path class="nervio-l" d="{arco(y)}"/>' for y in cortes[2:])   # los dos nervios del tambor caen en los cortes
    bordes = [51] + [y + 18 for y in cortes] + [504]
    cifras = ''.join(f'<text x="165" y="{(a + b) / 2 + t * .35:.0f}" style="font-size:{t}px"{" class=o" if n in (10, 17) else ""}>{n}%</text>'
                     for n, a, b, t in zip(pct, bordes, bordes[1:], (40, 32, 40, 46, 46)))
    aria = 'Barril de petróleo con un signo de pregunta' if pregunta else 'Reparto de cada barril exportado: 13% Provincia, 10% coparticipables, 17% Tesoro Nacional, 29% inversores, 31% costo de producción'
    return f'''<svg class="barril r" style="--d:3" viewBox="0 0 330 520" role="img" aria-label="{aria}">
<defs><clipPath id="bc"><path d="{cuerpo}"/></clipPath>
<linearGradient id="bvol" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#00102e" stop-opacity=".46"/><stop offset=".1" stop-color="#00102e" stop-opacity=".08"/><stop offset=".23" stop-color="#fff" stop-opacity=".26"/><stop offset=".4" stop-color="#fff" stop-opacity=".03"/><stop offset=".66" stop-color="#00102e" stop-opacity="0"/><stop offset=".87" stop-color="#00102e" stop-opacity=".22"/><stop offset="1" stop-color="#00102e" stop-opacity=".5"/></linearGradient></defs>
<g clip-path="url(#bc)"><rect class="s1" width="330" height="520"/>{capas}{filos}{nervios}
<rect width="330" height="520" fill="url(#bvol)"/>
<path class="aro-s" d="M38 486c52 24 202 24 254 0"/><path class="aro-l" d="M36 476c54 24 204 24 258 0"/>
<path class="aro-s" d="M38 36c0 30 254 30 254 0"/></g>
<path class="filo" d="{cuerpo}"/>
<ellipse cx="165" cy="34" rx="127" ry="18" fill="#5af59c"/><ellipse cx="165" cy="35.5" rx="114" ry="13.5" fill="#0a8f43"/>
<path d="M51 35.5c8 18 220 18 228 0 -20 11-208 11-228 0z" fill="#17c862"/>
<ellipse cx="216" cy="35" rx="18" ry="5.4" fill="#05602c"/><ellipse cx="216" cy="31.5" rx="18" ry="5.4" fill="#8ef7bb"/><ellipse cx="216" cy="31.5" rx="9" ry="2.6" fill="#0a8f43"/>
<ellipse class="filo" cx="165" cy="34" rx="127" ry="18"/>
{'<text class="q" x="165" y="318" style="font-size:250px">?</text>' if pregunta else f'<g class="tx">{cifras}</g>'}</svg>'''


barril = barril_svg()
filas = ''.join(f'<li class="r {c}" style="--d:{i + 2}">{num(p)}<span>{t}</span></li>' for i, (p, t, c) in enumerate([
    ('13%', 'Provincia del Neuquén:<br>becas, rutas, escuelas y hospitales', 'prov'),
    ('10%', 'Impuestos coparticipables al resto de las provincias', ''),
    ('17%', 'Tesoro Nacional', ''), ('29%', 'Inversores', ''), ('31%', 'Costo de producción', '')]))
# «¿Cómo se distribuye cada barril…?» (rendición #22, a pedido el 2026-12-21): el barril sin datos, antes de la respuesta
sl('¿Cómo se distribuye cada barril?', f'''{video('video/fondos/vaca-muerta-1-v3.mp4')}<i class="veil v-full"></i>
<div class="in con-barril"><div>{eb('El barril')}<h2 class="tt r"><span>¿Cómo se distribuye cada barril</span><b>de petróleo neuquino exportado?</b></h2></div>{barril_svg(True)}</div>{logo()}''')

sl('Cada barril exportado', f'''{video('video/fondos/rutas-edit-2.mp4')}<i class="veil v-full fuerte"></i>
<div class="in con-barril"><div>{eb('Cada barril exportado')}<h2 class="tt r"><span>Lo que es de Neuquén</span><b>vuelve a su gente</b></h2>
<ul class="filas barril-l">{filas}</ul></div>{barril}</div>{logo()}''')

# ---------- cuadro de ingresos y deuda (mismo cuadro que #24 de la rendición; cifras tal cual, en U$S M) ----------
def fila(rotulo, celdas, cls='', rigi=0):
    # celdas: dic-23, 2025 … 2030; rigi = desde qué columna se resalta (2028 = 4)
    tds = ''.join(f'<td{" class=rg" if rigi and i >= rigi else ""}>{c}</td>' for i, c in enumerate(celdas))
    return f'<tr class="{cls}"><th scope="row">{rotulo}</th>{tds}</tr>'

def pila(*v):
    return ''.join(f'<span>{x}</span>' for x in v)

def signo(v):
    return f'<b class="{"mal" if v.startswith("−") else "bien"}">{v}</b>'

DETALLE = pila('Impuestos nacionales', 'Impuestos provinciales', '<b>Regalías</b>', 'Otros ingresos')
globo = ('<div class="globo"><p>Deuda vigente al 2030*<small>Incluye compromisos de deuda<br>asumidos a dicha fecha</small></p>'
         '<strong>1.288</strong></div>')
filas = ''.join([
    fila('Stock de deuda pública<small>% amortizado de la deuda púb. heredada</small>',
         [pila('1.263'), pila('806', '36%'), pila('606', '52%'), pila('423', '66%'), pila('251', '80%'), pila('131', '90%'), pila('81', '94%')], 'pl-stock'),
    fila('Deuda flotante heredada<br>Contratos renegociados<small>Más de 140 obras renegociadas</small>',
         [pila('187', '350'), '', '', '', '', '', globo], 'pl-flot'),
    fila('Deuda pública, flotante y contratos', ['1.800', '', '', '', '', '', ''], 'pl-total'),
    fila('Financiamiento / Ingresos del ejercicio', ['83%', '16%', '22%', '22%', '23%', '20%', '17%'], 'pl-fin'),
    fila('Ingresos anuales · sin RIGI', ['', '4.653', '5.300', '5.822', '6.555', '7.074', '7.463'], 'pl-ing'),
    fila(DETALLE, ['', pila('760', '1.355', '<b>1.782</b>', '756'), pila('859', '1.686', '<b>2.083</b>', '672'),
                   pila('922', '1.845', '<b>2.364</b>', '691'), pila('989', '2.076', '<b>2.774</b>', '715'),
                   pila('1.027', '2.213', '<b>3.112</b>', '722'), pila('1.056', '2.312', '<b>3.371</b>', '724')], 'pl-det'),
    fila('Déficit de infraestructura con el ciudadano',
         [signo(v) for v in ['−4.000', '−3.000', '−2.360', '−800', '150', '1.250', '2.450']], 'pl-def'),
    fila('Ingresos anuales · con RIGI', ['', '4.653', '5.300', '5.826', '6.831', '7.808', '8.870'], 'pl-ing'),
    fila(DETALLE, ['', pila('760', '1.355', '<b>1.782</b>', '756'), pila('859', '1.686', '<b>2.083</b>', '672'),
                   pila('922', '1.845', '<b>2.364</b>', '691'), pila('993', '2.122', '<b>2.954</b>', '762'),
                   pila('1.036', '2.320', '<b>3.540</b>', '913'), pila('1.074', '2.518', '<b>4.196</b>', '1.082')], 'pl-det', rigi=4),
    fila('Financiamiento total / Ingresos del ejercicio', ['83%', '16%', '22%', '22%', '22%', '18%', '15%'], 'pl-rot', rigi=4),
    fila('Déficit con el ciudadano', [signo(v) for v in ['−4.000', '−3.000', '−2.360', '−800', '429', '2.264', '4.871']], 'pl-rot pl-final', rigi=4),
    fila('Incremento ingresos anuales por año RIGI', ['', '', '', '4', '275', '735', '1.408'], 'pl-rot', rigi=4),
    fila('Incremento inversiones acumuladas por RIGI', ['', '', '', '4', '279', '1.014', '2.421'], 'pl-rot', rigi=4),
])
anios = ''.join(f'<th scope="col">{a}</th>' for a in ['dic-23', '2025', '2026', '2027', '2028', '2029', '2030'])
sl('Cuadro de ingresos y deuda', f'''<div class="in hoja">{eb('Ingresos y deuda · proyección al 2030')}<h2 class="sr">Cuadro de ingresos y deuda con proyección al 2030</h2>
<div class="planilla r"><table><colgroup><col class="c0">{'<col>' * 7}</colgroup>
<thead><tr><th scope="col">Cifras en U$S M</th>{anios}</tr></thead>
<tbody>{filas}</tbody></table></div></div>{logo()}''', 'plana hoja-sl')

# ---------- 14 ----------
def lado(icono, n, t, color, d):
    return f'<div class="card icono r" style="--d:{d}">{ic(icono)}<p>{num(n, color)}<span>{t}</span></p></div>'

sl('Antes se pedía, ahora se exige', f'''{video('video/fondos/vaca-muerta-3-v3.mp4')}<i class="veil v-full"></i>
<div class="in">{eb('Firmes con lo que es nuestro')}<h2 class="tt grande r"><span>Antes se pedía.</span><b class="v">Ahora se exige.</b></h2>
<div class="antes-ahora">
<div class="col">
<div class="card r" style="--d:2"><em>Antes</em><span>La provincia pedía adelantos de regalías a las operadoras para cubrir sus gastos.</span></div>
{ic('abajo', 'ic baja')}
<div class="card ahora r" style="--d:3"><em>Ahora</em><span>Las operadoras aportan a becas, rutas, empleo local y al Instituto Vaca Muerta.</span></div>
</div>
<div class="col">
{lado('escudo', 'Cero coima', 'reglas claras para todos', 'v medio', 4)}
{lado('obra', '17', 'empresas por licitación, antes eran 2 o 3', '', 5)}
{lado('doc', 'U$S 350 M', 'en contratos renegociados', 'c medio', 6)}
</div></div></div>{logo()}''')

# ---------- video de GNL (a pedido el 2026-12-22 iba después de «Energía al mundo»; el 2026-12-29 pasa a ir después del cuadro, antes de los mapas de obras) ----------
video_cm('¿Qué significa para Neuquén llevar su energía al mundo?', 'video/comunidad/gnl-energia-al-mundo-cm-v1', 4, 4)

# ---------- mapa de proyectos · rehecho en vectores con la estética v1 (2026-12-30; antes era la lámina de la principal) ----------
import sys
sys.path.insert(0, str(AQUI))
import proyectos
_cf, _rios, _rutas, _pts, _tags, _lug, _reg = proyectos.capas()
mapa_py = (f'<svg class="plano-svg vm-svg pr-svg" viewBox="{proyectos.VB}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Mapa de los proyectos de energía entre Neuquén y Río Negro: '
           'oleoducto VMOS (Vaca Muerta Oil Gas) de Añelo a Punta Colorada; SESA, etapa 1 con conexión al Gasoducto San Martín y etapa 2 con un ducto dedicado (San Matías Pipeline, Fuerte Argentino); y Argentina LNG, en el Golfo San Matías. Con Duplicar Norte, Tratayen y Puerto Argentino">'
           '<defs><linearGradient id="prd" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".1" stop-color="#fff"/></linearGradient>'
           f'<mask id="prm" maskUnits="userSpaceOnUse" x="520" y="20" width="1700" height="1150"><rect x="520" y="20" width="1700" height="1150" fill="url(#prd)"/></mask></defs>'
           f'<g mask="url(#prm)">{_cf}{_rios}</g>{_reg}{_rutas}{_pts}{_lug}{_tags}</svg>')
sl('Proyectos: oleoducto VMOS, SESA y Argentina LNG', f'''<div class="pr-izq"><div class="pr-tit">{eb('Energía · Proyectos')}<h2 class="tt r"><span>Proyectos</span><b>de energía</b></h2></div>
<div class="pr-gs">
<div class="pr-gr r" style="--d:2"><em>Oleoducto VMOS</em><b>Vaca Muerta Oil Gas</b><span>De Añelo (Neuquén) a Punta Colorada (Río Negro)</span></div>
<div class="pr-gr c r" style="--d:3"><em>Gas · SESA</em><b>Dos etapas</b><span><i>Etapa 1:</i> conexión al Gasoducto San Martín. <i>Etapa 2:</i> ducto dedicado San Matías Pipeline, Fuerte Argentino</span></div>
<div class="pr-gr p r" style="--d:4"><em>GNL</em><b>Argentina LNG</b><span>Golfo San Matías</span></div></div></div>
<div class="lienzo">{mapa_py}</div>{logo()}''', 'plana accesos proyectos')

# ---------- 15 plan vial ----------
def tramo(titulo, a, b, c, d):
    t = a + b + c
    return f'''<div class="card r tramo" style="--d:{d}"><em>{titulo}</em>
<i class="barra"><i class="v" style="--w:{a / t * 100:.1f}%"></i><i class="c" style="--w:{b / t * 100:.1f}%"></i></i>
<ul><li>{num(str(a), 'v')}<span>terminados</span></li><li>{num(str(b), 'c')}<span>en obra</span></li><li>{num(str(c))}<span>a licitar o ejecutar</span></li></ul></div>'''

sl('Plan vial', f'''{video('video/fondos/rutas-edit-1.mp4')}<i class="veil v-full"></i>
<div class="in">{eb('Infraestructura · Rutas')}<h2 class="tt r"><span>Duplicamos la red</span><b>de rutas pavimentadas</b></h2>
<p class="gran r" style="--d:2">{num('+1.200 km', 'v')}<span>de rutas nuevas, sobre los 1.050 km que existían</span></p>
<div class="g g2 tramos dos">
{tramo('Pavimentación · 1.200 km', 90, 576, 534, 4)}
{tramo('Repavimentación · 650 km', 141, 250, 259, 5)}
</div></div>{logo()}''')   # a pedido el 2026-12-22: queda como la placa de Rutas de /comunidadv2

# ---------- 17 corredores ----------
sl('Corredores bioceánicos', f'''<div class="in solo-mapa"><figure class="mapa-full r"><img src="{IMG}/mapa-corredores-v1.webp" alt="Corredores bioceánicos: Pichachén – RP6, Pino Hachado – RN22, Camino de la Fe y Chos Malal – Confluencia por RP7, con los pasos a Chile" loading="lazy" decoding="async"></figure></div>{logo()}''', 'plana mapa-osc')

# ---------- plan vial 2026 (lámina de la principal retocada el 2026-12-29: sin logos de Gobierno; 1.200 km, 576 en ejecución red provincial de 2.100 km) ----------
import planvial
_pf, _pr, _pp, _pl, _pt = planvial.capas()
mapa_pv = (f'<svg class="plano-svg vm-svg pv-svg" viewBox="{planvial.VB}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Mapa del plan vial de Neuquén 2026: red provincial de 2.100 km de rutas pavimentadas, '
           'con los corredores bioceánicos Pichachén – RP6 y Pino Hachado – RN22, el Camino de la Fe y los pasos internacionales a Chile">'
           f'{_pf}{_pr}{_pp}{_pl}{_pt}</svg>')
def pv_gr(c, n, t, d):
    return f'<li class="e-{c}"><i></i><b>{n} <small>km</small></b><span>{t}</span></li>'
sl('Plan vial Neuquén 2026', f'''<div class="pv-izq"><div class="pv-tit">{eb('Infraestructura')}<h2 class="tt r"><span>Plan vial</span><b>Neuquén <i>2026</i></b></h2>
<p class="r" style="--d:1">Rutas pavimentadas que conectan toda la provincia y la acercan al Pacífico</p></div>
<div class="pv-red r" style="--d:2"><em>Red provincial</em>{num('2.100 km', 'v')}<span>de rutas pavimentadas</span></div></div>
<div class="lienzo">{mapa_pv}</div>
<div class="pv-der"><div class="pv-bl r" style="--d:2"><em>Pavimentación</em>{num('1.200 km')}<ul>{pv_gr('t', 90, 'finalizadas', 0)}{pv_gr('g', 576, 'en ejecución', 0)}{pv_gr('r', 534, 'a licitar / a ejecutar', 0)}</ul></div>
<div class="pv-bl dis r" style="--d:3"><em>Repavimentación</em>{num('650 km')}<ul>{pv_gr('t', 141, 'finalizadas', 0)}{pv_gr('g', 250, 'en ejecución', 0)}{pv_gr('r', 259, 'a licitar / a ejecutar', 0)}</ul></div>
<p class="pv-paso r" style="--d:4"><svg viewBox="0 0 40 16" aria-hidden="true"><path d="M3 8H37M3 8l8 -7M3 8l8 7M37 8l-8 -7M37 8l-8 7"/></svg>Paso internacional</p></div>{logo()}''', 'plana accesos planvial')   # rehecho en vectores el 2026-12-30 (antes: lámina de la principal tal cual)

# ---------- mapa de Vaca Muerta · 477 km de obras viales (a pedido el 2026-12-28; viene de #31 de la principal) ----------
import sys
sys.path.insert(0, str(AQUI))
import vmuerta
_ctx, _rutas, _tags, _pueblos = vmuerta.capas('v1')
mapa_vm = (f'<svg class="plano-svg vm-svg" viewBox="540 -100 1290 887" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Mapa de las obras viales de Vaca Muerta: '
           'RP 7, 116 km; RP 8, 95 km; RP 6, 78 km; RP 5, 74 km; circunvalación de Añelo, 51 km; RP 51, 40 km; bypass de Añelo, 23 km. En total, 477 km entre Rincón de los Sauces, Añelo y San Patricio del Chañar">'
           f'<defs><linearGradient id="vmd" x1="0" x2="1"><stop offset=".12" stop-color="#fff" stop-opacity="0"/><stop offset=".42" stop-color="#fff"/></linearGradient>'
           f'<mask id="vmm" maskUnits="userSpaceOnUse" x="540" y="-100" width="1290" height="887"><rect x="540" y="-100" width="1290" height="887" fill="url(#vmd)"/></mask></defs>'
           f'<g mask="url(#vmm)">{_ctx}</g>'
           '<text class="vm-reg" x="1545" y="12">MENDOZA</text><text class="vm-reg" x="1795" y="560" text-anchor="end">RÍO NEGRO</text>'
           f'{_rutas}{_pueblos}{_tags}'
           '<g class="vm-esc"><rect x="900" y="742" width="212" height="9" rx="2"/><rect x="900" y="742" width="106" height="9" rx="2" class="m"/>'
           '<text x="900" y="732">0</text><text x="1006" y="732" text-anchor="middle">25</text><text x="1112" y="732" text-anchor="end">50 km</text>'
           '<path class="nrt" d="M1150 718l11 34-11-8-11 8z"/><text x="1150" y="777" text-anchor="middle">N</text></g></svg>')
sl('Agilizamos el tránsito de Vaca Muerta', f'''<div class="lienzo"><div class="titular-mapa">{eb('Infraestructura · Vaca Muerta')}<h2 class="tt r"><span>Agilizamos el tránsito</span><b>de Vaca Muerta</b></h2>
<p class="r" style="--d:2">Entre Rincón de los Sauces, Añelo y San Patricio del Chañar</p></div>
{mapa_vm}</div>
<div class="vm-panel r" style="--d:2"><p class="vm-hero">{num('477 km', 'v')}<span>de obras viales, para producir y viajar mejor</span></p>
<div class="vm-gr p"><b>403 km</b><span>en las rutas provinciales 5, 6, 7, 8 y 51</span></div>
<div class="vm-gr a"><b>74 km</b><span>de circunvalación y bypass para Añelo</span></div></div>{logo()}''', 'plana accesos vmuerta')

# ---------- 16 nuevos accesos ----------
def grupo(nombre, color, items):
    li = ''.join(f'<li data-p="{n}"><i class="{color}">{n}</i><p><b>{t}</b>{f"<span>{x}</span>" if x else ""}</p></li>' for n, t, x in items)
    return f'<h3 class="{color}">{nombre}</h3><ol>{li}</ol>'

accesos = (grupo('Doble calzada', 'k1', [(1, 'RN 22', 'Ex Bajada de Capex · 3,5 km'), (2, 'RP 67', 'Tramo RN 22–RP 51 · 19 km'), (3, 'Autovía RN 22', 'De Casimiro Gómez a Río Negro · 6,5 km')])
           + grupo('Puentes', 'k2', [(4, 'RP 67 y RN 22', ''), (5, 'Rotonda Fasinpat (ex Zanon), RP 7', ''), (6, 'Casimiro Gómez', ''), (7, 'Los Paraísos', '')])
           + grupo('Accesos ordenados', 'k3', [(8, 'Rotonda Estación Puma', ''), (9, 'Acceso B° 11 de Octubre', ''), (10, 'Cañadón de las Cabras', '')])
           + grupo('Nueva conexión', 'k4', [(11, 'RP 67 – RP 7', ''), (12, 'Balsa Las Perlas y Autovía Norte', '')]))
obras = ''
for i, (p, color, t) in enumerate([(4, 'k2', 'Puente RP 67 y RN 22'), (6, 'k2', 'Puente Casimiro Gómez'), (7, 'k2', 'Puente Los Paraísos'),
                                   (10, 'k3', 'Cañadón de las Cabras'), (3, 'k1', 'Autovía RN 22')]):
    assert (SCROLL / f'{IMG}/obra-{p}-v1.webp').is_file()
    obras += (f'<div class="una{" on" if i == 0 else ""}" data-p="{p}"><img src="{IMG}/obra-{p}-v1.webp" alt="{t}" loading="lazy" decoding="async">'
              f'<p><i class="{color}">{p}</i>{t}</p></div>')
plano = (AQUI / 'mapa-accesos.svg').read_text(encoding='utf-8')
sl('Nuevos accesos', f'''<div class="lienzo"><div class="titular-mapa">{eb('Plan vial · Nuevos accesos')}<h2 class="tt r"><span>Ya están en marcha</span><b>los nuevos accesos</b></h2>
<p class="r" style="--d:2">Estamos cambiando la forma de llegar a Neuquén</p></div>
{plano}
<figure class="obra r" style="--d:3">{obras}</figure><p class="ilustra">Imágenes ilustrativas de los proyectos</p></div>
<div class="leyenda r" style="--d:2">{accesos}</div>{logo()}''', 'plana accesos')

# ---------- video de nuevos accesos (a pedido el 2026-12-22, antes del mapa) ----------
video_cm('Nuevos accesos a Neuquén capital', 'video/comunidad/accesos-neuquen-cm-v1', 2, 5)

# ---------- 18 ----------
rutas = [('RP 7', 116), ('RP 8', 95), ('RP 6', 78), ('RP 5', 74), ('Circunvalación de Añelo', 51), ('RP 51', 40), ('Bypass de Añelo', 23)]
# (quitada el 2026-12-21 a pedido)
# barras = ''.join(f'<li style="--w:{k / 116 * 100:.1f}%;--i:{i}"><span>{n}</span><i></i><b>{k} km</b></li>' for i, (n, k) in enumerate(rutas))
# pasos = ''.join(f'<li class="r" style="--d:{d}"><p><em>{n}</em>{num(k)}</p><span>{t}</span></li>' for d, (n, k, t) in enumerate([
#     ('Pichachén', '91 km', 'de Andacollo al límite con Chile'),
#     ('Mamuil Malal', '12 km', '4.º paso pavimentado, fin de obra previsto en el verano 2027'),
#     ('Hua Hum', '40 km', 'proyecto de pavimentación 2027')], 4))
# sl('Rutas para producir', f'''{video('video/fondos/rutas-edit-3.mp4')}<i class="veil v-full fuerte"></i>
# <div class="in">{eb('Corredores')}<h2 class="tt r"><span>Rutas para producir</span><b>y para salir al Pacífico</b></h2>
# <div class="rutas">
# <div class="card r" style="--d:2"><p class="tot">{num('477 km', 'v')}<span>de obras viales en Vaca Muerta</span></p><ul class="barras">{barras}</ul></div>
# <div><p class="pasos-t r" style="--d:3"><strong>3 → 5</strong><span>pasos pavimentados a Chile</span></p><ul class="pasos">{pasos}</ul></div>
# </div></div>{logo()}''')

# ---------- 19 ----------
def pases(*fotos):   # fotos de fondo que se funden una con otra, con un zoom leve (motor.js)
    for n, pos in fotos:
        assert (SCROLL / f'{IMG}/{n}-v1.webp').is_file()
    return '<div class="pases">' + ''.join(f'<img src="{IMG}/{n}-v1.webp" style="--pos:{pos}" alt="" loading="lazy" decoding="async">' for n, pos in fotos) + '</div>'

proys = ''.join(f'<div class="card r" style="--d:{d}">{ic(i)}<h3>{t}</h3><span>{x}</span></div>' for d, (i, t, x) in enumerate([
    ('ducto', 'Oleoducto VMOS', 'De Añelo a Punta Colorada, en la costa de Río Negro'),
    ('barco', 'Argentina LNG', 'Gas natural licuado para exportar desde el Golfo San Matías'),
    ('fuego', 'Gas al Golfo San Matías', 'Primero por el Gasoducto San Martín y después por un ducto propio')], 4))
sl('Energía al mundo', f'''{pases(('foto-gnl-1', '50% 92%'), ('foto-gnl-2', '50% 34%'))}<i class="veil v-barcos"></i>
<div class="in">{eb('Energía al mundo')}<h2 class="tt r"><span>La energía neuquina</span><b>sale a los mercados del mundo</b></h2>
<ul class="cifras r" style="--d:2"><li>{num('73%', 'v')}<span>del petróleo del país sale de Neuquén</span></li><li>{num('73%')}<span>del gas del país sale de Neuquén</span></li><li>{num('U$S 4.304 M', 'c')}<span>exportados en el primer semestre de 2026</span></li></ul>
<div class="g g3 proys">{proys}</div></div>{logo()}''')

# ---------- 20 ----------
divisor('Cerca de cada neuquino', foto('foto-cerca', pos='63% 28%'), 'Cerca de<br>cada neuquino')

# ---------- 21 ----------
sl('Pobreza', f'''{foto('foto-pobreza', pos='70% 55%')}<i class="veil v-izq"></i>
<div class="in">{eb('Llegar al que más necesita')}<h2 class="tt r"><span>La pobreza en los hogares,</span><b>a la mitad</b></h2>
<div class="g g1 angosta">
{card('-50%', 'hogares pobres', 'v', d=2, cls='linea')}
{card('-71%', 'hogares indigentes', d=3, cls='linea')}
{card('30.000 → 5.400', 'programas sociales: auditados y con pase al empleo formal', 'c medio', d=4, cls='linea larga')}
</div></div>{logo()}''')

# ---------- 22 ----------
sl('Lo cotidiano', f'''{foto('foto-cotidiano', 'vertical', pos='50% 22%')}<i class="veil v-izq"></i>
<div class="in abajo">{eb('Lo cotidiano')}<h2 class="tt grande r"><b>Cambios que se notan</b><span>todos los días</span></h2>
<div class="g g1 angosta">
{card('-30%', 'en la tarifa de la luz', 'v', 'rayo', 2, 'fila')}
{card('Turnos', 'por WhatsApp, sin colas en los hospitales', '', 'chat', 3, 'fila')}
{card('Vuelos', 'Neuquén–Chos Malal, de nuevo después de 20 años', 'c', 'avion', 4, 'fila')}
</div></div>{logo()}''')

# ---------- 23 ----------
sl('Seguridad', f'''{video('video/fondos/inversion-seguridad.mp4', 'der')}<i class="veil v-izq"></i>
<div class="in">{eb('Seguridad')}<h2 class="tt r"><span>Un Neuquén más seguro</span><b>para vivir tranquilos</b></h2>
<div class="g g2 angosta">
{card('240', 'móviles policiales blindados', 'v', 'auto', 2)}
{card('500', 'nuevos móviles en proceso de compra', '', 'camion', 3)}
{card('+600', 'plazas carcelarias en 45 obras', 'c', 'candado', 4)}
{card('$ 11.410 M', 'en armas menos letales: Taser y Byrna', '', 'escudo', 5)}
</div></div>{logo()}''')

# ---------- 24 ----------
sl('Gas, luz y agua', f'''<div class="in panel">{eb('Servicios básicos')}<h2 class="tt r"><span>Más hogares neuquinos</span><b>con gas, luz y agua</b></h2>
<div class="g g2">
{card('+24.500', 'hogares con refuerzo de gas en la cordillera y Zapala', 'v', 'fuego', 2)}
{card('+15.000', 'conexiones de gas en Rincón de los Sauces', '', 'ducto', 3)}
{card('245 km', 'de líneas de alta tensión', 'c', 'rayo', 4)}
{card('$ 200.000 M', 'en agua potable y saneamiento', '', 'gota', 5)}
</div></div>
<div class="pila"><div>{video('video/fondos/hero-mil-razones.mp4')}</div><div>{video('video/fondos/trabajo-3-v3.mp4')}</div></div>{logo()}''', 'plana con-pila')

# ---------- 25 ----------
hitos = ''.join(f'<li class="r" style="--d:{d}"><em>{a}</em><p><b>{b}</b><span>{c}</span></p></li>' for d, (a, b, c) in enumerate([
    ('Cada año', '160 aulas nuevas', 'para los chicos de las familias que eligen Neuquén'),
    ('En obra', '426 km de rutas', 'en pavimentación para unir todo Neuquén'),
    ('Septiembre 2027', 'Gasoducto de 160 km', 'que lleva el gas a Rincón de los Sauces'),
    ('2027', 'Paso Mamuil Malal', 'terminado: una nueva puerta de Neuquén a Chile')], 3))
sl('Lo que viene', f'''<div class="mitad izq foto">{foto('foto-viene', pos='66% 40%')}<i class="veil v-suave"></i></div>
<div class="mitad der"><div class="in">{eb('Lo que viene')}<h2 class="tt r"><span>Neuquén</span><b>no para de crecer</b></h2>
<p class="mega r" style="--d:2">{num('35.000', 'v')}<span>nuevos neuquinos proyectados para 2027.<br>Por eso seguimos.</span></p>
<ul class="hitos">{hitos}</ul></div>{logo()}</div>''', 'partida viene')

# ---------- 26 ----------
sl('El desafío', f'''{video('video/fondos/educacion-5-v3.mp4', 'der')}<i class="veil v-izq"></i>
<div class="in">{eb('El desafío')}<h2 class="tt enorme r"><span>Es un <b class="v en-linea">desafío</b></span><b class="v">generacional.</b></h2>
<p class="tapa-b r" style="--d:2">Lo construimos entre todos,<br>para nuestros hijos y nietos.</p></div>{logo()}''')

# ---------- 27 ----------
sl('Sigamos cambiando Neuquén', '''<div class="in centro">
<img class="titular r" src="img/comunidad/sigamos-titular-degrade-v1.svg" alt="Sigamos cambiando Neuquén">
<img class="marca r" style="--d:2" src="img/comunidad/logo-horizontal-positivo-v1.webp" alt="Comunidad" width="1590" height="208"></div>''', 'cierre')

# ---------- accesos rápidos del que presenta: teclas 1 a 5 (la misma tecla, Esc o un clic cierran) ----------
PLACAS = []

def placa(k, titulo, cuerpo, cls=''):
    PLACAS.append(f'<section class="placa {cls}" data-k="{k}" aria-label="{titulo}">\n{cuerpo}\n</section>')

def dato(icono, cifra, unidad, txt, color='', d=0):
    return (f'<div class="card r" style="--d:{d}">{ic(icono)}<p class="cant"><strong class="num {color}">{cifra}</strong> {unidad}</p>'
            f'<span>{txt}</span></div>')

# 1 · De Vaca Muerta al campo (mismos textos que la placa de la rendición; el mapa sale de mapa_riego.py)
def pin(x, y, rotulo, ancho):
    return (f'<g transform="translate({x} {y})"><rect x="6" y="-22" width="{ancho}" height="66" rx="33" fill="#fff"/>'
            f'<text x="56" y="23" font-size="38" font-weight="750" fill="#0a1c42">{rotulo}</text>'
            '<path d="M0 48C-10 26 -40 8 -40 -24a40 40 0 0 1 80 0C40 8 10 26 0 48z" fill="#4ac1e0" stroke="#0a1c42" stroke-width="5"/>'
            '<circle cy="-24" r="15" fill="#0a1c42"/></g>')

placa(1, 'De Vaca Muerta al campo', f'''<div class="in riego">
<h2 class="tt grande r"><span>De Vaca Muerta</span><b>al campo</b></h2>
<p class="bajada r" style="--d:1">La transición planificada <b>hacia la Neuquén del futuro</b></p>
<div class="paso r" style="--d:2"><p class="card"><span><b>Acelerar el crecimiento</b> de Vaca Muerta para multiplicar los ingresos</span></p>
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 18L18 6M8 6h10v10"/></svg>
<p class="card"><span>y reinvertirlos en una <b>economía más diversificada</b> y un interior más fuerte.</span></p></div>
<h3 class="rot r" style="--d:3">Ampliación y modernización de sistemas de riego</h3>
<div class="g g3">
{dato('area', '54.000', 'ha', 'con potencial de riego, Corredor del Viento', 'v', 4)}
{dato('gente', '7.700', 'habitantes', 'beneficiados: Picún Leufú y Piedra del Águila', '', 5)}
{dato('calendario', '12', 'meses', 'de plazo para el proyecto ejecutivo', 'c', 6)}
</div></div>
<svg class="mapa-riego r" style="--d:3" viewBox="0 0 960 1600" role="img" aria-label="Mapa del Neuquén con Picún Leufú y Piedra del Águila">
<image href="{IMG}/mapa-riego-v1.webp" width="960" height="1600"/>{pin(640, 1005, 'Picún Leufú', 290)}{pin(455, 1170, 'Piedra del Águila', 386)}</svg>{logo()}''')

# 2 · Fondos soberanos provinciales
def garantia(icono, t, d):
    return f'<div class="card r" style="--d:{d}">{ic(icono)}<span>{t}</span></div>'

def sirve(n, t, items, d, nota=''):
    li = ''.join(f'<li>{x}</li>' for x in items)
    nt = f'<em>{nota}</em>' if nota else ''
    return f'<div class="card r" style="--d:{d}"><strong class="num {"v" if n == 1 else "c"}">{n}</strong><div><h4>{t}</h4><ul>{li}</ul>{nt}</div></div>'

placa(2, 'Fondos soberanos provinciales', f'''<div class="in fondos">
<h2 class="tt r"><span>Fondos soberanos</span><b>provinciales</b></h2>
<div class="origen"><p class="lema r" style="--d:1">Ahorro para hoy.<br>Respaldo para el futuro.</p>
<div class="card r" style="--d:2"><h3>¿De dónde salen los recursos?</h3><p>{ic('torre')}<span>Regalías del gas<br>y el petróleo</span><i>+</i>{ic('billete')}<span>Excedentes<br>presupuestarios</span></p></div></div>
<div class="administra"><p class="r" style="--d:3">Se administra mediante<strong>un fideicomiso</strong>u otro instrumento legal que garantice</p>
{garantia('blindado', 'Patrimonio protegido', 4)}{garantia('revision', 'Transparencia', 5)}{garantia('megafono', 'Publicidad', 6)}{garantia('veda', 'No se puede vender ni embargar', 7)}</div>
<h3 class="rot r" style="--d:8">¿Para qué sirven?</h3>
<div class="g g2">
{sirve(1, 'Impulsar el desarrollo', ['Financiar obras e inversiones estratégicas', 'Generar crecimiento de largo plazo'], 8)}
{sirve(2, 'Dar estabilidad', ['Afrontar caídas de ingresos', 'Responder ante emergencias o desastres naturales'], 9, 'Con declaración previa')}
</div></div>{logo()}''')

# 3 · Cuadro RIGI 2027–2030 (cifras tal cual la placa de la rendición)
def renglon(rotulo, celdas, cls=''):
    return f'<tr class="{cls}"><th scope="row">{rotulo}</th>' + ''.join(f'<td>{c}</td>' for c in celdas) + '</tr>'

renglones = ''.join([
    renglon('Recaudación adicional p/ Nación', ['-', '401', '954', '1.844', '3.199']),
    renglon('Derechos de exportación (2 primeros años recauda)', ['3', '131', '', '', '134']),
    renglon('Ingresos adicionales país', ['3', '532', '954', '1.844', '3.333'], 'rg-cel'),
    renglon('Costo oportunidad país <small>(IG y Der. Expor. desde 2029)</small>', ['-', '128', '590', '1.140', '1.859'], 'rg-luz'),
    renglon('Generación de divisas', ['34', '1.502', '3.564', '6.871', '11.971']),
    renglon('Deja de recibir Nqn <small>(Copa Nacional) costo de oportunidad</small>', ['-', '1,0', '2,4', '4,6', '8,1']),
    renglon('Recaudación adicional p/ Nqn de Nación', ['-', '4', '9', '18', '32'], 'rg-ver'),
    renglon('Ing. adic. fiscales pciales. y otros ingresos propios de Nqn', ['4', '272', '726', '1.388', '2.390'], 'rg-ver'),
    renglon('Ing. adic. Provincia <small>(regalías, imp. Nac. y Prov. y otros recursos)</small>', ['4', '276', '735', '1.407', '2.421'], 'rg-ver'),
    renglon('Ingreso adicional a municipios <small>(coparticipación provincial)</small>', ['-1', '-34', '-81', '-157', '-273'], 'rg-corte'),
    renglon('Ing. adic. fiscales de Neuquén neto de copa pcial.', ['3', '241', '654', '1.250', '2.148'], 'rg-cel'),
    renglon('Ingreso adicional GyP <small>(por las cuatro áreas)</small>', ['-', '36', '43', '49', '129'], 'rg-roj'),
    renglon('Ing. neto Pcia. Nqn <small>(ing. adic. − copa prov. + GyP; no consolida en presupuesto)</small>', ['3', '278', '697', '1.299', '2.277'], 'rg-luz'),
    renglon('Ing. totales Pcia. Nqn <small>(ing. adic. + GyP; no consolida en presupuesto; sin detraer copa pcial.)</small>', ['4', '312', '778', '1.456', '2.550']),
])
placa(3, 'Cuadro RIGI 2027 a 2030', f'''<div class="in hoja">{eb('Cuadro RIGI · 2027 a 2030')}<h2 class="sr">Ingresos adicionales por RIGI</h2>
<div class="planilla rigi r"><table><colgroup><col class="c0">{'<col>' * 5}</colgroup>
<thead><tr><th scope="col">Detalle</th>{''.join(f'<th scope="col">{a}</th>' for a in ['2027', '2028', '2029', '2030', 'Total'])}</tr></thead>
<tbody>{renglones}</tbody></table></div></div>{logo()}''', 'hoja-sl')

# 4 y 5 · videos (las versiones de Comunidad, sin el logo de Neuquén; con sonido y controles)
for k, titulo, base in [(4, '¿Qué significa para Neuquén llevar su energía al mundo?', 'video/comunidad/gnl-energia-al-mundo-cm-v1'),
                        (5, 'Nuevos accesos a Neuquén capital', 'video/comunidad/accesos-neuquen-cm-v1')]:
    assert (SCROLL / f'{base}.mp4').is_file() and (SCROLL / f'{base}-sd.mp4').is_file(), base
    placa(k, titulo, f'<video controls playsinline preload="none" aria-label="{titulo}" poster="{poster(base + ".mp4")}" '
                     f'data-src="{base}.mp4" data-m="{base}-sd.mp4"></video>', 'con-video')

# ---------- página ----------
css = (AQUI / 'estilo.css').read_text(encoding='utf-8')
js = (AQUI / 'motor.js').read_text(encoding='utf-8')
html = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Comunidad · Rendición de cuentas</title>
<meta name="description" content="Neuquén está cambiando y tiene que cambiar más. Lo que ordenamos, lo que hicimos y lo que viene.">
<meta name="theme-color" content="#06245c">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,300..900&display=swap">
<style>
{css}</style>
</head>
<body>
<main>
{chr(10).join(SLIDES)}
</main>
<i class="avance" aria-hidden="true"></i>
<div class="consulta" id="consulta" role="dialog" aria-modal="true" aria-label="Acceso rápido" hidden>
{chr(10).join(PLACAS)}
</div>
<script>
{js}</script>
</body>
</html>
'''
# montos: el signo, la cifra y la «M» van unidos con espacio duro
html = re.sub(r'(U\$S|\$) ([0-9][0-9.]*) M\b', '\\1\u00a0\\2\u00a0M', html)
(SCROLL / 'comunidadv1.html').write_text(html, encoding='utf-8')
print(f'scroll/comunidadv1.html: {len(SLIDES)} pantallas, {len(html) // 1024} KB')
