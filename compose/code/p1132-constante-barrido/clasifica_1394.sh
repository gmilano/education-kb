#!/bin/sh
# Clasifica cada aparicion anclada de `1.394` en VIGENTE (fila de tabla o ficha
# que afirma el recuento como hecho de hoy) frente a HISTORICA (narrativa de un
# pase fechado). La correccion solo toca las VIGENTES: sobrescribir la narrativa
# del p1130 borraria la prueba de que el defecto `93-L1` existio.
cd "$(dirname "$0")/../../.." || exit 1
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
for f in $FILES; do
  grep -nE '(^|[^0-9.])1\.394([^0-9]|$)' "$f" | while IFS=: read -r ln rest; do
    case "$rest" in
      \|*) k=TABLA ;;
      *) k=PROSA ;;
    esac
    printf '%s\t%s\t%s\n' "$f" "$ln" "$k"
  done
done
