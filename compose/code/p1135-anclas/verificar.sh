#!/usr/bin/env bash
# p1135 — verifica slug VIVO (git ls-remote) y licencia SERVIDA (raw) para cada candidato.
# Dos canales independientes. NO usa /repos/{owner}/{repo} (403 acotado, 96-L4).
set -uo pipefail
printf 'slug\tls_remote\tlicense_http\tlicense_bytes\tprimera_linea\n'
for slug in "$@"; do
  if git ls-remote --heads "https://github.com/$slug" >/dev/null 2>&1; then vivo=VIVO; else vivo=MUERTO; fi
  code=000; bytes=0; l1=""
  for br in main master; do
    for nm in LICENSE LICENSE.md LICENSE.txt LICENCE COPYING; do
      c=$(curl -s -o /tmp/p1135.lic -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$nm")
      if [ "$c" = "200" ]; then code=200; bytes=$(wc -c </tmp/p1135.lic); l1=$(head -1 /tmp/p1135.lic | tr -d '\r' | cut -c1-60); break 2; fi
      code=$c
    done
  done
  printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$vivo" "$code" "$bytes" "$l1"
done
