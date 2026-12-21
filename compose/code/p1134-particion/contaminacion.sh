#!/usr/bin/env bash
# p1134: ¿cuánta de la cuenta de 164/165 es realmente una CIFRA DE PALABRAS y cuánta es homógrafo?
set -u
cd "$(dirname "$0")/../../.." || exit 1
FICHEROS="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
for c in 164 165; do
  tot=$(grep -ohowF "$c" $FICHEROS | wc -l)
  # identificador inmediatamente pegado: T164, P164, G164, p1164, #164, 164★
  ident=$(grep -ohE "[TPGp#]${c}\b|\b${c}★|\bp1${c}\b" $FICHEROS | wc -l)
  # sentido 'palabras': la misma línea menciona palabra(s)/licencia/MIT/Apache/normaliz
  pal=$(grep -hE "(^|[^0-9.])${c}([^0-9]|$)" $FICHEROS | grep -icE 'palabra|licenc|MIT|Apache|normaliz|concesi')
  printf '%s: total=%s  ident_pegado=%s  lineas_sentido_palabras=%s\n' "$c" "$tot" "$ident" "$pal"
done
