#!/bin/bash
# Exporta el PDF (una página por pantalla, con texto buscable, marcadores y enlaces a los videos) y/o el ZIP offline
# a partir de lo que está PUBLICADO (la carpeta armada por publicar.sh, con doctype, idéntica al sitio vivo).
# Uso: herramientas/exportar.sh VERSION [pdf|zip|todo]
#   VERSION  número del informe, p. ej. 122  → Rendicion-de-cuentas-2026-presentacion-v122.pdf y Presentacion-completa_122.zip (en la raíz del proyecto)
#   PAGINA=impulsa herramientas/exportar.sh 215 todo   → lo mismo pero de la presentación aparte /impulsa (7 pantallas): Neuquen-Impulsa-presentacion-v215.pdf y Presentacion-Impulsa_215.zip
#   PAGINA=comunidad herramientas/exportar.sh 269 todo → la rendición completa con el estilo Comunidad (/comunidad, 51 pantallas): Rendicion-de-cuentas-2026-Comunidad-v269.pdf y Presentacion-Comunidad_269.zip
#   PAGINA=varvarco herramientas/exportar.sh 233 todo  → lo mismo de /varvarco: Varvarco-presentacion-v233.pdf y Presentacion-Varvarco_233.zip (2160×1080)
#   PRUEBA="37" herramientas/exportar.sh 0 pdf   → captura y arma solo esas pantallas, en la carpeta de trabajo (no copia nada a la raíz)
# No publica ni toca scroll/ ni el sitio. Tarda ≈ 8 min el PDF (no publicar mientras captura: publicar.sh rehace la carpeta que lee) y ≈ 1 min el ZIP.
# El ZIP necesita internet (baja la fuente Manrope). Después de armar el PDF: mirar las hojas de contacto (se dejan en la carpeta de trabajo).
AQUI="$(cd "$(dirname "$0")" && pwd)"
RAIZ="$(cd "$AQUI/.." && pwd)"
TMP="${RENDICION_TMP:-${TMPDIR:-/tmp}/rendicion-nqn}"
STAGING="${RENDICION_STAGING:-$TMP/deploy}"
SITIO=https://rendicionnqn2026.vercel.app
TOTAL="$(sed -n 's/^TOTAL=\([0-9]*\).*/\1/p' "$AQUI/medir.sh")"
VER="$1"; QUE="${2:-todo}"
[ -z "$VER" ] && { sed -n '2,9p' "$0"; exit 2; }
# PAGINA=impulsa: la presentación aparte scroll/impulsa.html (publicada en /impulsa); un arranque + una pantalla por herramienta + cierre
PAG="${PAGINA:-}"
if [ "$PAG" = comunidad ]; then
  HTML="$PAG.html"; URLVIVA="$SITIO/$PAG"; WORK="$TMP/export/$PAG-v$VER"
  TOTAL=$((TOTAL + 1))   # el informe más la parada del mapa de empleo (#20)
  PDF_NOMBRE="Rendicion-de-cuentas-2026-Comunidad-v$VER.pdf"; ZIP_NOMBRE="Presentacion-Comunidad_$VER.zip"
  RW=2160; RH=1080
  export PDF_TITLE="Comunidad · Rendición de cuentas Neuquén" TITLE_SHIFT=1
elif [ "$PAG" = varvarco ]; then
  HTML="$PAG.html"; URLVIVA="$SITIO/$PAG"; WORK="$TMP/export/$PAG-v$VER"
  TOTAL=$(grep -c '<section class="vv ' "$AQUI/varvarco/cuerpo.html")
  PDF_NOMBRE="Varvarco-presentacion-v$VER.pdf"; ZIP_NOMBRE="Presentacion-Varvarco_$VER.zip"
  RW=2160; RH=1080
  export PDF_TITLE="Varvarco · Obras en la Región Alto Neuquén"
elif [ -n "$PAG" ]; then
  HTML="$PAG.html"; URLVIVA="$SITIO/$PAG"; WORK="$TMP/export/$PAG-v$VER"
  TOTAL=$(( $(grep -c '<article class="step"' "$AQUI/impulsa/cuerpo.html") + 2 ))
  PDF_NOMBRE="Neuquen-Impulsa-presentacion-v$VER.pdf"; ZIP_NOMBRE="Presentacion-Impulsa_$VER.zip"
  RW=2688; RH=1008   # ventana de proyección de /impulsa (8:3)
else
  HTML="index.html"; URLVIVA="$SITIO/"; WORK="$TMP/export/v$VER"
  PDF_NOMBRE="Rendicion-de-cuentas-2026-presentacion-v$VER.pdf"; ZIP_NOMBRE="Presentacion-completa_$VER.zip"
  RW=2160; RH=1080  # ventana de proyección del informe (2:1)
fi
SHOTS="$WORK/shots"
mkdir -p "$SHOTS"

[ -f "$STAGING/$HTML" ] || { echo "No hay carpeta armada en $STAGING ($HTML): corré antes herramientas/publicar.sh (o --sin-deploy)."; exit 1; }
if ! curl -s --max-time 20 "$URLVIVA?x=$$" | cmp -s - "$STAGING/$HTML"; then
  echo "AVISO: la carpeta armada NO es idéntica al sitio vivo. Corré herramientas/publicar.sh --solo-vivo (o publicar) antes de exportar."
  [ -z "$PRUEBA" ] && exit 1
fi

pdf() {
  local PORT=$((8700 + RANDOM % 200))
  ( exec python3 -I "$AQUI/lib/rangeserver.py" $PORT "$STAGING" >/dev/null 2>&1 ) &   # con Range: sin eso Chrome no puede saltar al último cuadro del video
  local SRV=$!
  trap 'kill $SRV 2>/dev/null' RETURN
  for i in $(seq 1 40); do curl -s -o /dev/null --max-time 1 "http://127.0.0.1:$PORT/" && break; sleep 0.25; done
  export DSF=2 HIDE='.hint'
  [ "$PAG" = impulsa ] && export HIDE='.hint,.bar,.pager'   # impulsa: la barra superior queda vacía (sin marca), no va en el PDF
  local BASE="http://127.0.0.1:$PORT/${PAG:+$HTML}" CAP="$AQUI/pdf/cdp-pdf-capture.mjs"
  date '+inicio %H:%M:%S'
  if [ -n "$PRUEBA" ]; then
    for n in $PRUEBA; do node "$CAP" "$SHOTS" $RW $RH $n $n "$BASE"; done
  elif [ "$PAG" = comunidad ]; then
    # igual que el informe, con una parada más antes de «Más conectividad» (queda en #35)
    SEEK0='.hero video' node "$CAP" "$SHOTS" $RW $RH 1 1 "$BASE"
    node "$CAP" "$SHOTS" $RW $RH 2 34 "$BASE"
    SEEK0='.hab.tl .hab-vid video' node "$CAP" "$SHOTS" $RW $RH 35 35 "$BASE"
    node "$CAP" "$SHOTS" $RW $RH 36 $TOTAL "$BASE"
  elif [ -n "$PAG" ]; then
    echo "== #01 a #$TOTAL de $HTML (las pantallas que son solo un video, con el video frenado en su último cuadro)"
    # #01 («Había 1000 razones»): con el video de fondo en su primer cuadro
    SEEK0='.vv-razones video' node "$CAP" "$SHOTS" $RW $RH 1 1 "$BASE"
    node "$CAP" "$SHOTS" $RW $RH 2 2 "$BASE"
    local P=3 C
    for C in $(python3 -I - "$AQUI/varvarco/cuerpo.html" <<'PY'
import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
print(' '.join(str(i+1) for i,m in enumerate(re.finditer(r'<section class="vv ([^"]*)"',t)) if 'vv-clip' in m.group(1).split()))
PY
    ); do
      [ $C -gt $P ] && node "$CAP" "$SHOTS" $RW $RH $P $((C-1)) "$BASE"
      SEEKEND='.vv-clip video' node "$CAP" "$SHOTS" $RW $RH $C $C "$BASE"
      P=$((C+1))
    done
    [ $P -le $TOTAL ] && node "$CAP" "$SHOTS" $RW $RH $P $TOTAL "$BASE"
  else
    echo "== #01 con el primer cuadro del video"
    SEEK0='.hero video' node "$CAP" "$SHOTS" $RW $RH 1 1 "$BASE"
    echo "== #02 a #$TOTAL (la parada del mapa de «Más conectividad», #34, con el video frenado en su primer cuadro = el mapa)"
    node "$CAP" "$SHOTS" $RW $RH 2 33 "$BASE"
    SEEK0='.hab.tl .hab-vid video' node "$CAP" "$SHOTS" $RW $RH 34 34 "$BASE"
    node "$CAP" "$SHOTS" $RW $RH 35 $TOTAL "$BASE"
  fi
  date '+fin %H:%M:%S'
  [ -z "$PRUEBA" ] && python3 -I "$AQUI/pdf/check_meta.py" "$SHOTS" "$TOTAL" "$RW"
  local OUT="$WORK/final.pdf" ONLY=""
  [ -n "$PRUEBA" ] && ONLY="$(echo $PRUEBA | tr ' ' ',')"
  ONLY="$ONLY" CSS_W=$RW CSS_H=$RH IMG_W=$((RW * 2)) Q=82 python3 -I "$AQUI/pdf/build_pdf.py" "$SHOTS" "$OUT" "$STAGING/$HTML" > "$WORK/build.log" 2>&1
  head -1 "$WORK/build.log"; sed -n '2,60p' "$WORK/build.log"
  pdfinfo "$OUT" | grep -E 'Pages|Page size|File size'
  pdftotext -layout "$OUT" "$WORK/all.txt"
  for pal in 'Avanzar' 'millon' 'U\$D'; do printf '  %-10s %s\n' "$pal" "$(grep -c -i -- "$pal" "$WORK/all.txt")"; done
  shasum -a 256 "$OUT" | cut -c1-16
  if [ -z "$PRUEBA" ]; then
    "$AQUI/pdf/hojas.sh" "$SHOTS" "$WORK" "$TOTAL" > /dev/null
    cp "$OUT" "$RAIZ/$PDF_NOMBRE"
    echo "PDF: $RAIZ/$PDF_NOMBRE   (hojas de contacto: $WORK/sheet-*.jpg)"
  else
    echo "PRUEBA: PDF en $OUT"
  fi
}

zip_() {
  rm -rf "$WORK/zip"; mkdir -p "$WORK/zip"
  PAGINA="${PAG:+$HTML}" python3 -I "$AQUI/armar_demo.py" "$WORK/zip" --completo > "$WORK/zip.log" 2>&1 || { tail -5 "$WORK/zip.log"; exit 1; }
  tail -1 "$WORK/zip.log"
  local ZIPSRC="$WORK/zip/Presentacion-completa.zip"; [ -n "$PAG" ] && ZIPSRC="$WORK/zip/Presentacion-$PAG.zip"
  unzip -tq "$ZIPSRC" | tail -1
  echo "enlaces externos en el HTML del ZIP (solo debe verse xmlns):"
  unzip -p "$ZIPSRC" '*index.html' | grep -o 'https\?://[^"'"'"' )]*' | grep -v 'w3.org' | sort -u | head
  cp "$ZIPSRC" "$RAIZ/$ZIP_NOMBRE"
  echo "ZIP: $RAIZ/$ZIP_NOMBRE"
}

case "$QUE" in
  pdf) pdf ;;
  zip) zip_ ;;
  todo) zip_; pdf ;;
  *) echo "uso: exportar.sh VERSION [pdf|zip|todo]"; exit 2 ;;
esac
