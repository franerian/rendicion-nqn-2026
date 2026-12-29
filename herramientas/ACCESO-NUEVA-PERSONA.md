# Cómo sumarse a publicar la rendición (guía para una persona nueva)

Con esto podés cambiar y publicar **todo** lo que está en https://rendicionnqn2026.vercel.app: la raíz (`/`), `/comunidadv1`, `/comunidadv2` y las demás páginas, igual que lo hace Fran.

## Qué tenés que tener
- Una Mac con **Google Chrome** en `/Applications`, **node**, **python3** y **git**.
- La **CLI de Vercel**: `npm i -g vercel`.
- Aceptadas las dos invitaciones que te llegan por correo: la del **equipo de Vercel** (`franerians-projects`) y la del **repo de GitHub** (`franerian/rendicion-nqn-2026`).
- Opcional pero recomendado: **Claude Code**, abierto dentro de la carpeta del proyecto. Lee `CLAUDE.md` y ya sabe las reglas del informe.

## Una sola vez (≈ 30 min, casi todo es esperar la descarga)
```bash
git clone https://github.com/franerian/rendicion-nqn-2026.git "Informe Gestión B"
cd "Informe Gestión B"
git config user.name  "Tu Nombre"        # así queda registrado quién hizo cada cambio
git config user.email "tu@correo.com"
vercel login                              # con la cuenta que aceptó la invitación
vercel whoami                             # debe mostrar tu usuario
python3 -I herramientas/bajar_medios.py   # baja las imágenes y videos (≈ 1,3 GB) desde el sitio publicado
herramientas/publicar.sh --sin-deploy     # prueba: arma y revisa, no publica
```

## Cada vez que cambies algo
1. `git pull` (trae lo último de la otra persona).
2. Hacé el cambio (ver «Dónde se edita» abajo).
3. `herramientas/publicar.sh --nota "qué cambié"` → tiene que terminar en **TODO OK** (el único «MAL» esperado es `vercel.json`/`.gitignore`).

`publicar.sh` hace solo lo importante: guarda tu cambio en GitHub (commit + push), trae lo que haya subido la otra persona, publica y verifica el sitio. Si las dos personas tocaron lo mismo, **frena antes de publicar** y te dice qué hacer. Nunca hace falta pisar nada a mano.

## Dónde se edita
| Página | Qué se edita | Después |
|---|---|---|
| `/` (raíz) | `scroll/informe-scroll.html` directo (mapa de secciones: `herramientas/MAPA-HTML.md`) | `publicar.sh` |
| `/comunidadv1` | `herramientas/comunidadv1/armar.py`, `estilo.css`, `motor.js` | `python3 -I herramientas/comunidadv1/armar.py` y `publicar.sh` |
| `/comunidadv2` | `herramientas/comunidadv2/armar26.py` (**nunca** `armar.py`: es el viejo de 16 placas) | `python3 -I herramientas/comunidadv2/armar26.py` y `publicar.sh` |
| `/comunidad`, `/impulsa`, `/varvarco`, `/opciones-*` | su carpeta en `herramientas/` o su HTML en `scroll/` | `publicar.sh` |

Los HTML de `comunidadv1`, `comunidadv2` y `comunidad` **se generan**: si los editás a mano, el próximo armado los pisa.
Imágenes y videos nuevos: con nombre nuevo (`-v2`, `-v3`…), porque el CDN guarda el archivo viejo 24 horas. Van en `scroll/img` o `scroll/video` (no entran a GitHub; viajan con la publicación).

## Cómo se ve quién hizo qué
- **GitHub** → pestaña *Commits*, o `git log --format='%h %an %ad %s' --date=short`. Cada publicación es un commit «publicación: …» con tu nombre.
- **Vercel** → el proyecto `rendicionnqn2026` → *Deployments*: cada publicación muestra quién la hizo y los datos `commit`, `autor` y `nota`.

## Volver atrás si algo salió mal
En Vercel → *Deployments* → elegí la publicación anterior que estaba bien → *⋯* → **Promote to Production** (tarda unos segundos). Después arreglá el cambio con calma y volvé a publicar.

## Reglas que no se rompen
- Siempre dejar andando `rendicionnqn2026.vercel.app`: publicar solo si termina en **TODO OK**.
- No guardar claves, tokens ni contraseñas en el repo.
- Las reglas de texto y diseño del informe (montos «U$S 450 M», escala tipográfica, videos mudos y en loop, probar en celular) están en `CLAUDE.md`.
- No regenerar PDF ni ZIP si nadie lo pidió (`herramientas/exportar.sh`).
