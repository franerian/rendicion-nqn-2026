# Se carga desde publicar.sh (source). Deja cada publicación atada a un commit de GitHub, para que dos personas
# puedan publicar sin pisarse y quede registro de quién cambió qué.
# sincronizar_git RAIZ "nota"  →  commitea lo que cambió, trae lo de la otra persona (pull --rebase) y sube (push).
#   Devuelve 1 (y no se publica) si hay un conflicto con cambios de la otra persona.
#   Deja en GIT_COMMIT y GIT_AUTOR el commit y el autor que se publican.
sincronizar_git() {
  local RAIZ="$1" NOTA="$2"
  GIT_COMMIT=""; GIT_AUTOR="$(git -C "$RAIZ" config user.name 2>/dev/null)"
  [ -d "$RAIZ/.git" ] || { echo "(no es un repositorio git: sigo sin registro)"; return 0; }
  [ -n "$GIT_AUTOR" ] || { echo "ABORTADO: falta tu nombre en git. Corré: git config user.name \"Tu Nombre\" y git config user.email \"tu@correo\""; return 1; }
  git -C "$RAIZ" add -A >/dev/null 2>&1
  if ! git -C "$RAIZ" diff --cached --quiet; then
    git -C "$RAIZ" commit -q -m "publicación: ${NOTA:-cambios sin nota}" || { echo "ABORTADO: no pude hacer el commit."; return 1; }
    echo "commit: $(git -C "$RAIZ" log -1 --format='%h %s')"
  else
    echo "no hay cambios nuevos para guardar"
  fi
  if git -C "$RAIZ" remote get-url origin >/dev/null 2>&1; then
    if git -C "$RAIZ" fetch -q origin 2>/dev/null; then
      local ATRAS; ATRAS="$(git -C "$RAIZ" rev-list --count 'HEAD..@{u}' 2>/dev/null || echo 0)"
      if [ "$ATRAS" != 0 ]; then
        echo "GitHub tiene $ATRAS cambio(s) hechos por otra persona; los traigo antes de publicar:"
        git -C "$RAIZ" log --format='  %h %an: %s' 'HEAD..@{u}' | head -5
        if ! git -C "$RAIZ" pull --rebase -q; then
          git -C "$RAIZ" rebase --abort >/dev/null 2>&1
          echo "ABORTADO: tus cambios y los de la otra persona tocan lo mismo (conflicto). No se publicó nada."
          echo "  Pedile a Claude Code: «resolvé el conflicto con GitHub» (o corré git pull y resolvelo), y volvé a publicar."
          return 1
        fi
      fi
      git -C "$RAIZ" push -q origin HEAD 2>/dev/null || { echo "ABORTADO: no pude subir a GitHub (¿tenés permiso de escritura en el repo?). No se publicó nada."; return 1; }
      echo "GitHub al día"
    else
      echo "(sin conexión a GitHub: publico igual, pero acordate de subirlo después con herramientas/subir.sh)"
    fi
  fi
  GIT_COMMIT="$(git -C "$RAIZ" rev-parse --short HEAD)"
  return 0
}
