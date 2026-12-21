#!/bin/bash
# p1131 normalizador Apache v2 — INVARIANTE AL REFLUJO.
# Hallazgo 93-L2: `wc -w` NO es invariante al reajuste de lineas, porque un fichero
# reflujado separa la comilla del token ("control" -> " control" ) y fabrica tokens.
# v2 cuenta SOLO tokens que contienen al menos una letra, tras colapsar todo lo demas.
f="$1"
a=$(grep -n -m1 'Apache License' "$f" | cut -d: -f1)
b=$(grep -n -m1 'END OF TERMS AND CONDITIONS' "$f" | cut -d: -f1)
[ -z "$a" ] || [ -z "$b" ] && { echo "NO_CANONICO"; exit; }
sed -n "${a},${b}p" "$f" | grep -viE '^[[:space:]]*(copyright|all rights reserved)' \
  | tr -c 'A-Za-z0-9' ' ' | tr -s ' ' '\n' | grep -cE '[A-Za-z]'
