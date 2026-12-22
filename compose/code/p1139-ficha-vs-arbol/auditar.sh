#!/usr/bin/env bash
# p1139 / pase 101 - G1138-7: la ficha de esta KB contra el ARBOL del repositorio.
# Operador: clon parcial (--depth 1 --filter=blob:none --no-checkout) + ls-tree de la RAIZ
# + cat-file SOLO del fichero de concesion (una unica descarga de blob por repositorio).
# Unica red: git. No ejecuta nada de terceros.
set -u
WORK="${1:?uso: auditar.sh <dir-trabajo> <muestra.json> <salida.tsv>}"
MUESTRA="${2:?}"
OUT="${3:?}"
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$WORK"
: > "$OUT"
CANDS='LICENSE LICENCE LICENSE.txt LICENCE.txt LICENSE.md LICENCE.md COPYING COPYING.txt UNLICENSE LICENSE-MIT LICENSE.MIT MIT-LICENSE LICENSE.rst COPYRIGHT LICENSE.APACHE2 LICENSE-APACHE'
python3 -I -c "
import json,sys
for r in json.load(open('$MUESTRA')): print(r['slug'], r['claim'], sep='\t')
" | while IFS=$'\t' read -r SLUG CLAIM; do
  D="$WORK/$(echo "$SLUG" | tr '/' '_')"
  rm -rf "$D"
  if ! git clone --depth 1 --filter=blob:none --no-checkout \
        "https://github.com/$SLUG" "$D" >/dev/null 2>&1; then
    printf '%s\t%s\t%s\t%s\t%s\n' "$SLUG" "$CLAIM" "CLON-FALLA" "-" "MUERTO-O-INACCESIBLE" >> "$OUT"
    continue
  fi
  ROOT="$(git -C "$D" ls-tree HEAD --name-only 2>/dev/null)"
  FOUND=""
  for c in $CANDS; do
    if printf '%s\n' "$ROOT" | grep -qxF "$c"; then FOUND="$c"; break; fi
  done
  if [ -z "$FOUND" ]; then
    # segunda vuelta: cualquier entrada de raiz que EMPIECE por LICEN/COPYING
    FOUND="$(printf '%s\n' "$ROOT" | grep -iE '^(licen|copying|unlicense)' | head -1)"
  fi
  if [ -z "$FOUND" ]; then
    printf '%s\t%s\t%s\t%s\t%s\n' "$SLUG" "$CLAIM" "SIN-FICHERO" "-" "raiz sin fichero de concesion" >> "$OUT"
    continue
  fi
  if ! git -C "$D" cat-file -p "HEAD:$FOUND" > "$D.licencia.txt" 2>/dev/null; then
    printf '%s\t%s\t%s\t%s\t%s\n' "$SLUG" "$CLAIM" "BLOB-NO-OBTENIDO" "$FOUND" "cat-file fallo" >> "$OUT"
    continue
  fi
  FAM="$(python3 -I "$HERE/clasificar.py" "$D.licencia.txt")"
  BYTES="$(stat -c%s "$D.licencia.txt")"
  printf '%s\t%s\t%s\t%s\t%s\n' "$SLUG" "$CLAIM" "$FAM" "$FOUND" "${BYTES}B" >> "$OUT"
done
echo "FIN: $(wc -l < "$OUT") filas"
