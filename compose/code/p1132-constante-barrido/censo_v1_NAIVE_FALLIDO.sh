#!/bin/sh
# v1 — EL INSTRUMENTO QUE LA NOMINACION 1 DEL p1131 NOMBRO LITERALMENTE: `grep -c`.
# SE CONSERVA PORQUE FALLA, y el modo de fallo es el hallazgo del pase.
# Defecto: `1\.400` NO lleva ancla, asi que casa con la COLA de `11.400`
# (cifra de mercado en M USD) y cuenta como constante lo que es dinero.
cd "$(dirname "$0")/../../.." || exit 1
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
for N in 1.394 1.400 1.416; do
  printf '%s\t%s\n' "$N" "$(grep -ohE "$(echo "$N" | sed 's/\./\\./')" $FILES | wc -l)"
done
