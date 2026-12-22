#!/usr/bin/env bash
# p1142 - Nominacion 1: sondear el ARBOL DE RAIZ de los 16 repos sin concesion localizada.
# Instrumento: git clone --depth 1 --filter=blob:none --no-checkout + git ls-tree (solo NOMBRES).
# No se ejecuta NADA de los arboles clonados; cada uno en su propio directorio.
set -u
BASE=/home/user/p1142-probe/trees
OUT=/home/user/p1142-probe/raiz.tsv
mkdir -p "$BASE"
sondea() {
  slug="$1"; safe=$(echo "$slug" | tr '/' '~'); d="$BASE/$safe"
  rm -rf "$d"
  if git clone --depth 1 --filter=blob:none --no-checkout -q "https://github.com/${slug}" "$d" 2>/dev/null; then
    names=$(git -C "$d" ls-tree --name-only HEAD 2>/dev/null | tr '\n' '|')
    printf '%s\tCLON-OK\t%s\n' "$slug" "$names"
  else
    printf '%s\tCLON-FALLA\t-\n' "$slug"
  fi
}
export -f sondea; export BASE
: > "$OUT"
cat /home/user/p1142-probe/slugs16.txt | xargs -P 4 -I{} bash -c 'sondea "$@"' _ {} >> "$OUT"
sort -o "$OUT" "$OUT"
wc -l < "$OUT"
