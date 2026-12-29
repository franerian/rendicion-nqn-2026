#!/usr/bin/env python3
"""Baja del sitio publicado las imágenes y videos que faltan en tu copia (scroll/img y scroll/video).
El repo de GitHub guarda solo código y HTML; los medios (≈ 1,3 GB) viven en Vercel. Con este script una persona nueva
arma su carpeta completa sin pedirle nada a nadie. Usa la misma regla que lib/build_deploy.py: baja solo lo que algún HTML referencia.

uso: python3 -I herramientas/bajar_medios.py [--contar] [--src scroll] [--sitio https://rendicionnqn2026.vercel.app]
  --contar   solo cuenta y dice cuánto falta, sin bajar nada
Se puede cortar y volver a correr: sigue donde quedó (los archivos a medias se bajan a un .parte y se renombran al terminar)."""
import os, re, sys, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor

AQUI = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[1:]
def opt(nombre, defecto):
    return args[args.index(nombre) + 1] if nombre in args else defecto
SRC = os.path.abspath(opt('--src', os.path.join(AQUI, '..', 'scroll')))
SITIO = opt('--sitio', 'https://rendicionnqn2026.vercel.app').rstrip('/')
SOLO_CONTAR = '--contar' in args

pat = re.compile(r'(?:img|video)/[A-Za-z0-9_./%\-]+\.(?:jpg|jpeg|png|webp|svg|gif|avif|mp4|webm)', re.I)
paginas = [f for f in os.listdir(SRC) if f.endswith('.html')]
refs = set()
for f in paginas:
    refs |= set(pat.findall(open(os.path.join(SRC, f), encoding='utf-8').read()))
refs = sorted(refs)
faltan = [r for r in refs if not os.path.isfile(os.path.join(SRC, urllib.parse.unquote(r)))]
print(f'{len(paginas)} páginas HTML · {len(refs)} medios referenciados · {len(faltan)} faltan en {SRC}')

def pedir(url, metodo='GET'):
    return urllib.request.urlopen(urllib.request.Request(url, method=metodo, headers={'User-Agent': 'rendicion-bajar-medios'}), timeout=60)

def peso(r):
    try:
        return int(pedir(f'{SITIO}/{r}', 'HEAD').headers.get('Content-Length', 0))
    except Exception:
        return 0
if faltan:
    with ThreadPoolExecutor(8) as ex:
        pesos = list(ex.map(peso, faltan))
    print(f'Falta bajar {sum(pesos) / 1e6:.0f} MB')
if SOLO_CONTAR or not faltan:
    sys.exit(0)

def bajar(r):
    destino = os.path.join(SRC, urllib.parse.unquote(r))
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    parte = destino + '.parte'
    try:
        with pedir(f'{SITIO}/{r}') as resp, open(parte, 'wb') as f:
            while True:
                bloque = resp.read(1 << 20)
                if not bloque:
                    break
                f.write(bloque)
        if os.path.getsize(parte) == 0:
            raise IOError('archivo vacío')
        os.replace(parte, destino)
        return r, None
    except Exception as e:
        if os.path.exists(parte):
            os.remove(parte)
        return r, str(e)

errores = []
with ThreadPoolExecutor(6) as ex:
    for i, (r, err) in enumerate(ex.map(bajar, faltan), 1):
        if err:
            errores.append((r, err)); print(f'  ERROR {r}: {err}')
        elif i % 10 == 0 or i == len(faltan):
            print(f'  {i}/{len(faltan)}')
if errores:
    print(f'{len(errores)} archivos no se pudieron bajar: volvé a correr el script.'); sys.exit(1)
print('Listo: tu carpeta scroll/ tiene todos los medios. Ahora podés publicar con herramientas/publicar.sh')
