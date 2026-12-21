#!/bin/sh
# p1133 (pase 95) - nominacion 3: las cinco funciones que quedan.
# CANAL UNICO ADMITIDO POR EL PROXY (medido en T556/94-L9): git ls-remote + raw.githubusercontent.com.
# curl -sI contra github.com da 403 (RECHAZO DEL PROXY), nunca 200 => NO se usa para verificar vida.
# Normalizador: PARTICION POR ESPACIO EN BLANCO (declarada: da 1413 sobre Apache-2.0 canonica,
# NO 1416; el 1416 del p1132 parte por PUNTUACION. Ver p1133-constante-normalizador). Excluye linea de copyright, "all rights reserved" y el apendice "How to apply" de Apache-2.0.
norm_wc() {
  sed -e '/[Cc]opyright (c)/d' -e '/[Cc]opyright [0-9]/d' -e '/[Aa]ll rights reserved/d' \
      -e '/APPENDIX: How to apply/,$d' "$1" | tr -s '[:space:]' '\n' | grep -c .
}
for slug in "$@"; do
  url="https://github.com/$slug"
  sym=$(git ls-remote --symref "$url" HEAD 2>/dev/null)
  rc=$?
  if [ $rc -ne 0 ] || [ -z "$sym" ]; then
    printf '%-46s VIVO=NO rc=%s\n' "$slug" "$rc"; continue
  fi
  br=$(printf '%s\n' "$sym" | sed -n 's|^ref: refs/heads/\([^ \t]*\).*|\1|p' | head -1)
  # v2: v1 casaba la linea `ref: refs/heads/X\tHEAD` con /HEAD$/ e imprimia `ref:` como sha.
  head=$(printf '%s\n' "$sym" | awk '/^[0-9a-f][0-9a-f]*\t/{print $1; exit}')
  lic="NINGUNA"; words="-"; bytes="-"
  for name in LICENSE LICENSE.md LICENSE.txt COPYING LICENCE; do
    out="/tmp/lic_$(printf '%s' "$slug" | tr '/' '_').txt"
    code=$(curl -s -o "$out" -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$name")
    if [ "$code" = "200" ]; then
      lic="$name"; bytes=$(wc -c < "$out" | tr -d ' '); words=$(norm_wc "$out"); break
    fi
  done
  printf '%-46s VIVO=SI rama=%-18s head=%.12s fichero=%-11s bytes=%-7s palabras_norm=%s\n' \
    "$slug" "$br" "$head" "$lic" "$bytes" "$words"
done
