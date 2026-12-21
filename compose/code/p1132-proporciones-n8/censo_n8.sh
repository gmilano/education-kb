#!/bin/sh
# NOMINACION 6 del p1131 (VIRGEN): cuantas proporciones publicadas por esta casa
# descansan en n <= 8. Definicion declarada EN EL SOBRE antes de medir:
# apariciones de `N de M`, `N of M` y `N/M` con M <= 8 y N <= M.
cd "$(dirname "$0")/../../.." || exit 1
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
# `de`/`of` admiten envoltura de markdown entre el numero y la preposicion
PAT='(^|[^0-9.,])([0-8])[`* ]* (de|of) [`*]*([1-8])([^0-9.,]|$)'
PATSLASH='(^|[^0-9./,])([0-8])[`*]*/[`*]*([1-8])([^0-9./,]|$)'
for f in $FILES; do
  a=$(grep -ohE "$PAT" "$f" | wc -l)
  b=$(grep -ohE "$PATSLASH" "$f" | wc -l)
  printf '%-26s de/of=%-5s slash=%-5s total=%s\n' "$f" "$a" "$b" "$((a+b))"
done
echo "---"
TA=$(grep -ohE "$PAT" $FILES | wc -l)
TB=$(grep -ohE "$PATSLASH" $FILES | wc -l)
echo "TOTAL de/of = $TA"
echo "TOTAL slash = $TB"
echo "TOTAL       = $((TA+TB))"

# --- SEGUNDO ORDEN: la definicion del sobre CONFLACIONA dos objetos distintos.
# `8/8 controles` es un CENSO EXHAUSTIVO de una poblacion de 8: es EXACTO.
# `3/8` es una TASA sobre n=8: es la anecdota que `93-L9` denuncio.
# Se separan por N == M frente a N < M.
