#!/bin/sh
# p1133 (pase 95) - nominacion 2 / G1132-5: de las tasas LIMPIAS sobre n<=8 que esta KB publica,
# cuales sostienen una afirmacion DIRIGIDA A CLIENTE y cuales son control de INSTRUMENTO.
# Definicion fijada en compose/predicciones_p1133.md ANTES de medir (95-P1).
# Poblacion = `N de M` / `N of M` / `N/M` con M<=8 y N<M  (N==M es censo exhaustivo, NO tasa: excluido).
cd "$(dirname "$0")/../../.." || exit 1
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
PAT='(^|[^0-9.,])([0-7])[`* ]* (de|of) [`*]*([1-8])([^0-9.,]|$)'
PATSLASH='(^|[^0-9./,])([0-7])[`*]*/[`*]*([1-8])([^0-9./,]|$)'
# INSTRUMENTO: la linea habla de la maquina de esta casa.
INSTR='puerta|asert|test|normaliza|sobre sellad|predicc|prediccion|censo de esta|operador|canal|falso positivo|falso negativo|instrumento|slug muert|control|snapshot|grep|sed|awk|regex|ancla|particion|mina|veredicto|marcador|reproducib|clasificador|FALLIDO|rc=|exit |stderr'
# CLIENTE: la linea habla del MUNDO.
CLIENTE='licenc|licence|license|MIT|Apache|BSD|GPL|repositorio|repos|plataforma|proveedor|region|norma|regula|adopci|mercado|universidad|escuela|docente|estudiante|alumno|LMS|SIS|pais|jurisdicc|ministeri|institucion|tender|cliente|estado'
cls() {
  n_cli=0; n_ins=0; n_ind=0
  while IFS= read -r line; do
    i=0; c=0
    printf '%s' "$line" | grep -qiE "$INSTR" && i=1
    printf '%s' "$line" | grep -qiE "$CLIENTE" && c=1
    if [ $i -eq 1 ]; then n_ins=$((n_ins+1))
    elif [ $c -eq 1 ]; then n_cli=$((n_cli+1))
    else n_ind=$((n_ind+1)); fi
  done
  echo "$n_cli $n_ins $n_ind"
}
TOT_C=0; TOT_I=0; TOT_U=0
for f in $FILES; do
  grep -hE "$PAT" "$f" > /tmp/l1.txt 2>/dev/null
  grep -hE "$PATSLASH" "$f" >> /tmp/l1.txt 2>/dev/null
  set -- $(cls < /tmp/l1.txt)
  tot=$(( $1 + $2 + $3 ))
  printf '%-24s n=%-5s cliente=%-5s instrumento=%-5s indecidible=%s\n' "$f" "$tot" "$1" "$2" "$3"
  TOT_C=$((TOT_C+$1)); TOT_I=$((TOT_I+$2)); TOT_U=$((TOT_U+$3))
done
N=$((TOT_C+TOT_I+TOT_U))
echo "---"
echo "POBLACION LIMPIA (N<M, M<=8) = $N"
echo "CLIENTE      = $TOT_C  ($(( TOT_C * 100 / N )) %)"
echo "INSTRUMENTO  = $TOT_I  ($(( TOT_I * 100 / N )) %)"
echo "INDECIDIBLE  = $TOT_U  ($(( TOT_U * 100 / N )) %)"
