#!/bin/sh
# v2 — CORREGIDO. v1 anclaba en `^## ` y esta KB empalma actualizaciones fechadas
# a nivel `#### Actualizacion del pase NN`, asi que v1 atribuia esas lineas al
# `## Opportunities by region` que las engloba y las declaraba «sin fechar».
# Falla PERMISIVO: inventa apariciones vigentes que no existen.
cd "$(dirname "$0")/../../.." || exit 1
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
for f in $FILES; do
  grep -nE '(^|[^0-9.])1\.394([^0-9]|$)' "$f" | cut -d: -f1 | while read -r ln; do
    sec=$(head -n "$ln" "$f" | grep -nE '^#{2,4} ' | tail -1 | cut -d: -f2- | cut -c1-60)
    printf '%s:%s\t%s\n' "$f" "$ln" "$sec"
  done
done
