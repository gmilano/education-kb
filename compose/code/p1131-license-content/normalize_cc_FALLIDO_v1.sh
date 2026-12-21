#!/bin/bash
# Normalizador p1131 para concesiones CC: excluye (a) el preambulo consultivo
# "Creative Commons Corporation ... is not a law firm" y (b) la seccion final
# "Creative Commons Notice". Deja SOLO el texto operativo de la licencia publica.
f="$1"
a=$(grep -n -m1 'Public License$' "$f" | cut -d: -f1)
b=$(grep -n -m1 'Creative Commons Notice' "$f" | cut -d: -f1)
[ -z "$a" ] && { echo "SIN_MARCADOR_INICIO"; exit 2; }
[ -z "$b" ] && b=$(grep -c '' "$f")
sed -n "${a},$((b-1))p" "$f" | wc -w
