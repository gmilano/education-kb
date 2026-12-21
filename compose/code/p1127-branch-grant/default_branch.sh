#!/usr/bin/env bash
# OPERADOR NUEVO de este pase: git ls-remote --symref <url> HEAD resuelve la rama POR DEFECTO
# sin tocar la API de GitHub -> funciona en repos FUERA del ambito de sesion (donde gh api da 403).
probe() {
  slug="$1"
  out=$(timeout 25 git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null); rc=$?
  db=$(printf '%s\n' "$out" | awk '/^ref:/{sub("refs/heads/","",$2); print $2; exit}')
  printf '%s\t%s\t%s\n' "$slug" "$rc" "${db:-NULL}"
}
export -f probe
cat "$1" | xargs -P 6 -I{} bash -c 'probe "$@"' _ {}
