#!/bin/sh
# v2 — CORREGIDO. Ancla por FORMA (no precedido ni seguido de digito o punto),
# que es la misma leccion que `93-L1` aprendio para la palabra «copyright»:
# el ancla va en la FRONTERA del token, nunca en el token suelto.
cd "$(dirname "$0")/../../.." || exit 1
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
for N in 1.394 1.400 1.416 1.412; do
  E=$(echo "$N" | sed 's/\./\\./')
  printf '%s\t%s\n' "$N" "$(grep -ohE "(^|[^0-9.])${E}([^0-9]|\$)" $FILES | wc -l)"
done
