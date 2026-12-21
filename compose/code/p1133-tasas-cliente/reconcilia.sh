#!/bin/sh
# Por que la poblacion que el p1132 llamo `590` sale `1090` bajo mi operador.
# Se miden las CUATRO celdas del par (definicion, operador) en vez de elegir una.
cd "$(dirname "$0")/../../.." || exit 1
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
P_NE='(^|[^0-9.,])([0-8])[`* ]* (de|of) [`*]*([1-8])([^0-9.,]|$)'      # N<=M (p1132)
S_NE='(^|[^0-9./,])([0-8])[`*]*/[`*]*([1-8])([^0-9./,]|$)'
P_LT='(^|[^0-9.,])([0-7])[`* ]* (de|of) [`*]*([1-8])([^0-9.,]|$)'      # N<M  (p1133)
S_LT='(^|[^0-9./,])([0-7])[`*]*/[`*]*([1-8])([^0-9./,]|$)'
m() { grep -ohE "$1" $FILES | wc -l; }          # OCURRENCIAS  (operador del p1132)
l() { grep -lhE "$1" $FILES >/dev/null; grep -hE "$1" $FILES | wc -l; }   # LINEAS
echo "operador=OCURRENCIAS (grep -o)   N<=M de/of=$(m "$P_NE")  slash=$(m "$S_NE")  total=$(( $(m "$P_NE") + $(m "$S_NE") ))"
echo "operador=OCURRENCIAS (grep -o)   N<M  de/of=$(m "$P_LT")  slash=$(m "$S_LT")  total=$(( $(m "$P_LT") + $(m "$S_LT") ))"
echo "operador=LINEAS      (grep)      N<M  de/of=$(l "$P_LT")  slash=$(l "$S_LT")  suma_con_doble_conteo=$(( $(l "$P_LT") + $(l "$S_LT") ))"
echo -n "operador=LINEAS UNICAS (una linea = un caso, N<M) = "
{ grep -hE "$P_LT" $FILES; grep -hE "$S_LT" $FILES; } | sort -u | wc -l
