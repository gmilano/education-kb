#!/usr/bin/env bash
# Censo de RAMAS por slug. Operador: git ls-remote --heads <url>, exit code capturado
# DIRECTAMENTE (sin tuberia intermedia: ese fue el defecto que este pase cometio y publica).
probe() {
  slug="$1"
  out=$(timeout 25 git ls-remote --heads "https://github.com/$slug" 2>/dev/null); rc=$?
  n=$(printf '%s\n' "$out" | grep -c 'refs/heads/')
  m=$(printf '%s\n' "$out" | grep -cE 'refs/heads/main$')
  s=$(printf '%s\n' "$out" | grep -cE 'refs/heads/master$')
  printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$rc" "$n" "$m" "$s"
}
export -f probe
cat "$1" | xargs -P 6 -I{} bash -c 'probe "$@"' _ {}
