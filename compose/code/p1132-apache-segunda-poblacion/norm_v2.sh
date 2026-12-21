#!/bin/sh
# v2 CORREGIDO. v1 recortaba con `sed -n '/Apache License/,/END OF TERMS.../p'`.
# Defecto: el APENDICE «How to apply the Apache License to your work» contiene
# otra vez la cadena `Apache License`, asi que `sed` ABRE UN SEGUNDO RANGO que
# nunca cierra e imprime el apendice entero. +167 palabras.
# Es la MISMA familia que `93-L1`: un ancla que casa mas de lo que pretende.
# v2 usa `awk` con bandera que se apaga PARA SIEMPRE en el primer cierre.
for f in "$@"; do
  w=$(awk '/Apache License/{on=1} on{print} /END OF TERMS AND CONDITIONS/{exit}' "$f" \
      | grep -viE '^[[:space:]]*copyright[[:space:]]*(\[|\(c\)|©|[0-9]{4})' \
      | tr -c 'A-Za-z0-9' ' ' | tr -s ' ' '\n' | grep -cE '[A-Za-z]')
  printf '%-40s bytes=%-7s v2=%s\n' "$(basename $f)" "$(stat -c%s $f)" "$w"
done
