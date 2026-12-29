#!/usr/bin/env python3
"""Arma scroll/impulsa.html (la presentación «Neuquén Impulsa», publicada en /impulsa).

Toma el <style> y el <script> enteros de scroll/informe-scroll.html (mismas animaciones, mismo
teclado, mismo contador, mismos bloques), les suma herramientas/impulsa/estilo.css y pone como
cuerpo herramientas/impulsa/cuerpo.html. Correr después de tocar cualquiera de los tres:
    python3 -I herramientas/impulsa/armar.py
"""
import pathlib, re

RAIZ = pathlib.Path(__file__).resolve().parents[2]
AQUI = pathlib.Path(__file__).resolve().parent
inf = (RAIZ / 'scroll' / 'informe-scroll.html').read_text(encoding='utf-8')

estilo = re.search(r'<style>(.*?)</style>', inf, re.S)
script = re.search(r'\n<script>(.*?)</script>', inf, re.S)
assert estilo and script, 'no encontré <style> o <script> en el informe'
# en el informe el script empieza por la cabecera de fuentes: verificamos que sea el principal
assert "classList.add('js')" in script.group(1)[:400], 'el primer <script> no es el principal'

propio = (AQUI / 'estilo.css').read_text(encoding='utf-8')
cuerpo = (AQUI / 'cuerpo.html').read_text(encoding='utf-8')

html = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Neuquén Impulsa</title>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="Neuquén Impulsa: 5 nuevas herramientas para el desarrollo productivo. Gobierno de la Provincia del Neuquén.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700;800&display=swap">
<link rel="preload" as="image" href="img/impulsa/ciudad-v2.webp">
<style>{estilo.group(1)}{propio}</style>
</head>
<body>
{cuerpo}
<script>{script.group(1)}</script>
</body>
</html>
'''
dest = RAIZ / 'scroll' / 'impulsa.html'
dest.write_text(html, encoding='utf-8')
print(f'{dest.relative_to(RAIZ)}: {len(html.encode()):,} bytes')
