"""/comunidadv2 · el diseño del artifact «Rolo · Un mismo rumbo» (verde, violeta y turquesa; la rendición ordenada por cartera)
puesto sobre los medios del sitio. Fuente del artifact: fuente-artifact.html (copia del 2026-12-22).
La última foto (cierre) es la misma de /comunidadv1 #11 (foto-saludando-v1.webp): Rolo saludando, con el resto de la gente desenfocada.
Uso: python3 -I herramientas/comunidadv2/armar.py → scroll/comunidadv2.html"""
import pathlib, re
AQUI = pathlib.Path(__file__).resolve().parent
SCROLL = AQUI.parent.parent / 'scroll'
h = (AQUI / 'fuente-artifact.html').read_text(encoding='utf-8')

def c(a, b, n=1):
    global h
    assert h.count(a) == n, (a, h.count(a))
    h = h.replace(a, b)

c('<title>Rolo · Un mismo rumbo</title>', '<title>Sigamos cambiando Neuquén · Rendición de cuentas</title>')
h = re.sub(r'<meta name="claude:search"[^>]*>\n', '', h)
h = re.sub(r'src="fotos/([a-z]+)\.jpg"', r'src="img/comunidadv2/\1-v1.webp"', h)
h = h.replace('img/comunidadv2/cierre-v1.webp', 'img/comunidadv2/cierre-v2.webp')
h = h.replace('<img class="bg" src="img/comunidadv2/rutas-v1.webp"', '<img class="bg" style="object-position:50% 72%" src="img/comunidadv2/rutas-v2.webp"')
assert 'rutas-v2.webp' in h   # foto de la pavimentadora (WhatsApp 22/12 12:39)
h = h.replace('src="img/comunidadv2/vivienda-v1.webp" alt="Una familia corta la cinta de su casa nueva" style="object-position:56% 50%"',
              'src="img/comunidadv2/vivienda-v2.webp" alt="Dos mujeres se abrazan mientras caminan con el cartel «Acá nace un hogar»" style="object-position:24% 50%"')   # WhatsApp 22/12 12:36
assert 'vivienda-v2.webp' in h
assert h.count('+1.050 km') == 2   # índice y placa de Rutas
h = h.replace('+1.050 km', '+1.200 km')   # a pedido el 2026-12-22: son 1.200 km nuevos (el desglose y «los 1.050 km que existían» no se tocan)
# número de placa (#NN): contador fijo + dirección que lo sigue + entrada por número, como en /comunidadv1
css_num = '.num{position:fixed;left:12px;bottom:12px;z-index:5;background:#fff;color:var(--viol);box-shadow:0 0 0 1.5px var(--viol);font-weight:700;font-size:14px;letter-spacing:.04em;padding:9px 16px;border-radius:99px;pointer-events:none;font-variant-numeric:tabular-nums}\n'
assert h.count('</style>') == 1
h = h.replace('</style>', css_num + '</style>')
js_a = "const ver=()=>up.classList.toggle('on',act()>1);addEventListener('scroll',ver,{passive:true});ver();"
assert h.count(js_a) == 1
js_num = """
// número de placa: «07 / 16» y la dirección #07 (se puede entrar por número)
const nm=document.createElement('div');nm.className='num';nm.setAttribute('aria-hidden','true');document.body.appendChild(nm);
const hn=parseInt(location.hash.slice(1),10);   // se lee antes de que el contador reescriba la dirección\nconst dd=i=>String(i+1).padStart(2,'0');let ult=-1;
const marca=()=>{const k=act();if(k===ult||(hn>1&&ult<0&&k<hn-1&&!window.saltó))return;ult=k;nm.textContent=dd(k)+' / '+dd(pl.length-1);history.replaceState(null,'',k?'#'+dd(k):location.pathname)};
addEventListener('scroll',marca,{passive:true});marca();
if(hn>1&&pl[hn-1])addEventListener('load',()=>{window.saltó=1;pl[hn-1].scrollIntoView();marca();setTimeout(()=>pl[hn-1].scrollIntoView(),500)},{once:true});"""
h = h.replace(js_a, js_a + js_num)
   # contorno del pelo corregido (v2 de la foto)
h = re.sub(r'src="videos/([a-z]+)\.mp4"', r'src="video/comunidadv2/\1-v1.mp4"', h)
h = re.sub(r'poster="videos/([a-z]+)\.jpg"', r'poster="img/comunidadv2/cartel-\1-v1.webp"', h)
assert 'fotos/' not in h and 'videos/' not in h
h = re.sub(r'(U\$S|\$) ([0-9][0-9.]*) M\b', '\\1\u00a0\\2\u00a0M', h)   # montos: «U$S 450 M», «$ 16.000 M» con espacios duros
h = '<!doctype html>\n<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n' + h
refs = sorted(set(re.findall(r'(?:img|video)/comunidadv2/[A-Za-z0-9_.\-]+', h)))
for r in refs:
    assert (SCROLL / r).is_file(), r
(SCROLL / 'comunidadv2.html').write_text(h, encoding='utf-8')
print(f'scroll/comunidadv2.html: {len(h) // 1024} KB, {len(refs)} medios')
