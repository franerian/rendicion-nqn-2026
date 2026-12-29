#!/bin/bash
# Guarda y sube a GitHub lo que cambiaste (sin publicar). publicar.sh ya lo hace solo; esto es para cuando no publicás.
# Uso: herramientas/subir.sh "qué cambié"
AQUI="$(cd "$(dirname "$0")" && pwd)"; RAIZ="$(cd "$AQUI/.." && pwd)"
. "$AQUI/lib/sincronizar_git.sh"
sincronizar_git "$RAIZ" "${1:-cambios sin nota}"
