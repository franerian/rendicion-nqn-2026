#!/usr/bin/env python3
"""Arma scroll/varvarco.html (publicada en /varvarco, para validar datos e imágenes antes de
integrarla a la rendición).

Toma de scroll/informe-scroll.html el <style>, el <script> y la barra superior (mismo teclado,
mismos botones de celular), les suma herramientas/varvarco/estilo.css y pone como cuerpo
herramientas/varvarco/cuerpo.html. Correr después de tocar cualquiera de los tres:
    python3 -I herramientas/varvarco/armar.py
"""
import pathlib, re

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

# las pantallas .vv usan la misma lógica que el cierre del informe: entran con .in y sus cifras cuentan con ellas
js = script.group(1)
for viejo, nuevo in (("CNT='.num,.zv b,.nv-d b,.nv-kpi li'", "CNT='.num,.zv b,.nv-d b,.nv-kpi li,.vv-cuenta'"),
                     ("el.closest('.gslide,.closing,.nv-pair')", "el.closest('.gslide,.closing,.nv-pair,.vv')"),
                     ("$$('.closing').forEach(", "$$('.closing,.vv').forEach("),
                     ("$$('.ph-box').forEach(", "$$('.ph-box,.vv-fade').forEach(")):
    assert js.count(viejo) == 1, f'cambió el script del informe: {viejo}'
    js = js.replace(viejo, nuevo)

html = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Varvarco · Rendición de cuentas Neuquén</title>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700;800&display=swap">
<link rel="preload" as="image" href="img/varvarco/nevado-v1.webp">
<style>{estilo.group(1)}{propio}</style>
</head>
<body>
{barra.group(1)}{cuerpo}
<script>{js}</script>
</body>
</html>
'''
dest = RAIZ / 'scroll' / 'varvarco.html'
dest.write_text(html, encoding='utf-8')
print(f'{dest.relative_to(RAIZ)}: {len(html.encode()):,} bytes')
