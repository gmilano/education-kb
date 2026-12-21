#!/usr/bin/env bash
# p1134 / G1133-2: el 46 % de indecidibles del p1133 ¿es del CORPUS o del OPERADOR?
# Mismo corpus, misma definicion de poblacion y mismos lexicos que el p1133.
# UNICA variable cambiada: la UNIDAD de clasificacion -> LINEA (p1133) vs FRASE (p1134).
set -u
cd "$(dirname "$0")/../../.." || exit 1
TMP=/tmp/claude-0/-home-user-globant-kb/c8d73e2e-e71e-51bc-bd84-9e24cba1daa8/scratchpad/p1134frase
mkdir -p "$TMP"
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
PAT='(^|[^0-9.,])([0-7])[`* ]* (de|of) [`*]*([1-8])([^0-9.,]|$)'
PATSLASH='(^|[^0-9./,])([0-7])[`*]*/[`*]*([1-8])([^0-9./,]|$)'
INSTR='puerta|asert|test|normaliza|sobre sellad|predicc|prediccion|censo de esta|operador|canal|falso positivo|falso negativo|instrumento|slug muert|control|snapshot|grep|sed|awk|regex|ancla|particion|mina|veredicto|marcador|reproducib|clasificador|FALLIDO|rc=|exit |stderr'
CLIENTE='licenc|licence|license|MIT|Apache|BSD|GPL|repositorio|repos|plataforma|proveedor|region|norma|regula|adopci|mercado|universidad|escuela|docente|estudiante|alumno|LMS|SIS|pais|jurisdicc|ministeri|institucion|tender|cliente|estado'

clasifica(){ # stdin = unidades, una por linea
  c=0;i=0;u=0
  while IFS= read -r unit; do
    [ -z "$unit" ] && continue
    hi=0; hc=0
    printf '%s' "$unit" | grep -qiE "$INSTR" && hi=1
    printf '%s' "$unit" | grep -qiE "$CLIENTE" && hc=1
    if [ $hi -eq 1 ]; then i=$((i+1)); elif [ $hc -eq 1 ]; then c=$((c+1)); else u=$((u+1)); fi
  done
  echo "$c $i $u"
}

for MODO in LINEA FRASE; do
  TC=0;TI=0;TU=0
  for f in $FILES; do
    if [ "$MODO" = LINEA ]; then
      { grep -hE "$PAT" "$f"; grep -hE "$PATSLASH" "$f"; } 2>/dev/null > "$TMP/u.txt"
    else
      # une lineas en FRASES: parrafo -> una linea, luego corta en '. ' y ':' finales
      sed -e 's/[[:space:]]*$//' "$f" | awk 'BEGIN{ORS=""} /^$/{print "\n"; next} {print $0 " "} END{print "\n"}' \
        | sed -e 's/\. /.\n/g' -e 's/: /:\n/g' \
        | { grep -hE "$PAT"; } 2>/dev/null > "$TMP/a.txt"
      sed -e 's/[[:space:]]*$//' "$f" | awk 'BEGIN{ORS=""} /^$/{print "\n"; next} {print $0 " "} END{print "\n"}' \
        | sed -e 's/\. /.\n/g' -e 's/: /:\n/g' \
        | { grep -hE "$PATSLASH"; } 2>/dev/null > "$TMP/b.txt"
      cat "$TMP/a.txt" "$TMP/b.txt" > "$TMP/u.txt"
    fi
    set -- $(clasifica < "$TMP/u.txt")
    TC=$((TC+$1)); TI=$((TI+$2)); TU=$((TU+$3))
  done
  N=$((TC+TI+TU))
  printf '%-6s N=%-6s cliente=%-6s instrumento=%-6s INDECIDIBLE=%-6s (%s %%)\n' \
    "$MODO" "$N" "$TC" "$TI" "$TU" "$(( N>0 ? TU*100/N : 0 ))"
done
