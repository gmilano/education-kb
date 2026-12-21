#!/usr/bin/env bash
# p1135 — G1134-1 (nominacion 2). Barrido de las CUATRO cifras con separador de millar.
# Operador declarado EN EL SOBRE: grep -noF sobre la cadena exacta, 8 ficheros VIVOS.
# "Declara particion Y predicado" = ambas palabras en la MISMA linea o la SIGUIENTE.
set -uo pipefail
KB="${1:?dir kb}"
LIVE="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
CIFRAS="1.416 1.413 5.644 2.218"
TOT=0; CON_PART=0; CON_AMBAS=0; CON_NINGUNA=0
: > /tmp/p1135-barrido.tsv
for f in $LIVE; do
  for c in $CIFRAS; do
    grep -noF "$c" "$KB/$f" 2>/dev/null | cut -d: -f1 | while read -r ln; do
      ctx=$(sed -n "${ln},$((ln+1))p" "$KB/$f")
      p=0; q=0
      printf '%s' "$ctx" | grep -qiE 'partici|particion' && p=1
      printf '%s' "$ctx" | grep -qiE 'predicado|acepta|exige' && q=1
      printf '%s\t%s\t%s\t%s\t%s\n' "$f" "$c" "$ln" "$p" "$q" >> /tmp/p1135-barrido.tsv
    done
  done
done
TOT=$(wc -l < /tmp/p1135-barrido.tsv)
CON_PART=$(awk -F'\t' '$4==1' /tmp/p1135-barrido.tsv | wc -l)
CON_PRED=$(awk -F'\t' '$5==1' /tmp/p1135-barrido.tsv | wc -l)
CON_AMBAS=$(awk -F'\t' '$4==1 && $5==1' /tmp/p1135-barrido.tsv | wc -l)
CON_NINGUNA=$(awk -F'\t' '$4==0 && $5==0' /tmp/p1135-barrido.tsv | wc -l)
echo "=== G1134-1: barrido de las CUATRO cifras con separador de millar ==="
printf 'apariciones_totales\t%s\n' "$TOT"
printf 'declaran_PARTICION\t%s\n' "$CON_PART"
printf 'declaran_PREDICADO\t%s\n' "$CON_PRED"
printf 'declaran_AMBAS\t%s\n' "$CON_AMBAS"
printf 'declaran_NINGUNA\t%s\n' "$CON_NINGUNA"
echo "--- por cifra ---"
awk -F'\t' '{t[$2]++; if($4==1&&$5==1) a[$2]++} END{for(c in t) printf "%s\t%s totales\t%s con ambas\n", c, t[c], a[c]+0}' /tmp/p1135-barrido.tsv
echo "--- por fichero ---"
awk -F'\t' '{t[$1]++; if($4==1&&$5==1) a[$1]++} END{for(c in t) printf "%s\t%s totales\t%s con ambas\n", c, t[c], a[c]+0}' /tmp/p1135-barrido.tsv
