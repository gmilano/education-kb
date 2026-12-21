#!/bin/bash
# p1131 — puerta Apache-2.0 sobre poblacion NUEVA (muestreo sistematico, n=15).
# Normalizador de la casa (62-L6 de `technology`, reusado): el texto OPERATIVO va desde
# 'Apache License' hasta 'END OF TERMS AND CONDITIONS'; se EXCLUYE el APPENDIX
# ('How to apply the Apache License to your work') y toda linea de copyright del titular.
# rc se captura SIN tuberia (la etapa 1 de este pase lo hizo mal y midio el rc de `head`).
norm() {
  local f="$1"
  local a b
  a=$(grep -n -m1 'Apache License' "$f" | cut -d: -f1)
  b=$(grep -n -m1 'END OF TERMS AND CONDITIONS' "$f" | cut -d: -f1)
  if [ -z "$a" ] || [ -z "$b" ]; then echo "NO_CANONICO"; return; fi
  sed -n "${a},${b}p" "$f" | grep -viE '^[[:space:]]*(copyright|all rights reserved)' | wc -w
}
printf "%-48s %-6s %-7s %-9s %-8s %s\n" SLUG RC RAMA FICHERO BYTES PALABRAS_NORM
while read -r slug; do
  [ -z "$slug" ] && continue
  git ls-remote --symref "https://github.com/$slug" HEAD >ls.out 2>ls.err; rc=$?
  if [ $rc -ne 0 ]; then printf "%-48s %-6s %s\n" "$slug" "$rc" "NO_RESUELVE"; continue; fi
  br=$(awk '/^ref:/{sub("refs/heads/","",$2); print $2; exit}' ls.out)
  got=""
  for cand in LICENSE LICENSE.txt LICENSE.md COPYING; do
    code=$(curl -s -o "lic_${slug//\//_}" -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$cand")
    if [ "$code" = "200" ]; then got="$cand"; break; fi
  done
  if [ -z "$got" ]; then printf "%-48s %-6s %-7s %s\n" "$slug" "$rc" "$br" "SIN_FICHERO_LICENCIA"; continue; fi
  f="lic_${slug//\//_}"
  printf "%-48s %-6s %-7s %-9s %-8s %s\n" "$slug" "$rc" "$br" "$got" "$(stat -c%s "$f")" "$(norm "$f")"
done < muestra.txt
