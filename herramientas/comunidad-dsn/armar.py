#!/usr/bin/env python3
"""PLANTILLA CONGELADA (2026-12-15): arma scroll/comunidad-dsn.html (publicada en /comunidad-dsn; era /comunidad hasta que esa ruta pasó a ser la rendición completa con este estilo,
ver herramientas/comunidad/armar_completo.py). Es la antigua «opción 3», con videos de fondo: mockup de 7 pantallas con la identidad «Comunidad»
(Manual reducido de marca) sobre la estructura y los elementos de la rendición.

Toma de scroll/informe-scroll.html el <style>, el <script> y la barra superior (mismo teclado, mismos botones
de celular), les suma herramientas/comunidad/estilo.css (que pisa variables, tipografía y barra) y pone como cuerpo
herramientas/comunidad/cuerpo.html (las versiones 1 y 2 quedaron en archivo/). Correr después de tocar cualquiera de los tres:
    python3 -I herramientas/comunidad/armar.py
Los logos salen del PDF con `node herramientas/comunidad/logos.mjs MANUAL.pdf scroll/img/comunidad TMP` (+ cwebp -lossless).
"""
import pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parents[2]
AQUI = pathlib.Path(__file__).resolve().parent
inf = (RAIZ / 'scroll' / 'informe-scroll.html').read_text(encoding='utf-8')

estilo = re.search(r'<style>(.*?)</style>', inf, re.S)
script = re.search(r'\n<script>(.*?)</script>', inf, re.S)
barra = re.search(r'(<header class="bar gut" id="?bar"?>.*?)<main', inf, re.S)
assert estilo and script and barra, 'no encontré <style>, <script> o la barra en el informe'
assert "classList.add('js')" in script.group(1)[:400], 'el primer <script> no es el principal'

propio = (AQUI / 'estilo.css').read_text(encoding='utf-8')
cuerpo = (AQUI / 'cuerpo.html').read_text(encoding='utf-8')

# las pantallas .cm usan la misma lógica de entrada que el cierre del informe (.in) y sus cifras cuentan con ellas
js = script.group(1)
for viejo, nuevo in (("CNT='.num,.zv b,.nv-d b,.nv-kpi li'", "CNT='.num,.zv b,.nv-d b,.nv-kpi li,.cm-cuenta'"),
                     ("el.closest('.gslide,.closing,.nv-pair')", "el.closest('.gslide,.closing,.nv-pair,.cm')"),
                     ("$$('.closing').forEach(", "$$('.closing,.cm').forEach(")):
    assert js.count(viejo) == 1, f'cambió el script del informe: {viejo}'
    js = js.replace(viejo, nuevo)

# la barra lleva el logo de Comunidad en lugar del isologo del gobierno
b = barra.group(1)
viejo = '<a class="bar-brand" href="#top" aria-label="Ir al inicio"><img src="img/marca/nqn-crema.png" alt="nqn"></a>'
assert b.count(viejo) == 1, 'cambió la barra del informe'
b = b.replace(viejo, '<a class="bar-brand" href="#top" aria-label="Ir al inicio"><img src="img/comunidad/logo-horizontal-negativo-v1.webp" alt="Comunidad" width="1590" height="208"></a>')

html = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Comunidad · Rendición de cuentas Neuquén</title>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#006fe8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,300;9..40,400;9..40,500;9..40,600;9..40,700;9..40,800;9..40,900&display=swap">
<link rel="preload" as="image" href="img/comunidad/logo-horizontal-negativo-v1.webp">
<style>{estilo.group(1)}{propio}</style>
</head>
<body>
{b}{cuerpo}
<script>{js}</script>
</body>
</html>
'''
dest = RAIZ / 'scroll' / 'comunidad-dsn.html'
dest.write_text(html, encoding='utf-8')
print(f'{dest.relative_to(RAIZ)}: {len(html.encode()):,} bytes')
