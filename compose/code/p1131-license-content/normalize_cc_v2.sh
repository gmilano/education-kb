#!/bin/bash
# p1131 normalizador CC v2 — v1 FALLÓ: 'Public License$' casó una linea a mitad de frase (349).
# Ancla correcta: la linea de TITULO de la licencia publica, no una aparicion cualquiera.
f="$1"
a=$(grep -n -m1 '^Creative Commons Attribution-ShareAlike 4\.0 International Public License$' "$f" | cut -d: -f1)
b=$(grep -n -m1 '^Creative Commons Notice' "$f" | cut -d: -f1)
[ -z "$a" ] && { echo "SIN_MARCADOR_INICIO"; exit 2; }
[ -z "$b" ] && b=$(( $(grep -c '' "$f") + 1 ))
sed -n "${a},$((b-1))p" "$f" > /tmp/cc_norm_body.txt
echo "lineas=$(grep -c '' /tmp/cc_norm_body.txt) palabras=$(wc -w < /tmp/cc_norm_body.txt)"
