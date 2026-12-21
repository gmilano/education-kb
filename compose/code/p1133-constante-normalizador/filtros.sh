#!/bin/sh
# Aisla UNA sola variable: el FILTRO de la linea de copyright. Mismo recorte, misma particion.
# F1 = filtro del p1132 (exige marcador tras `copyright`).  F2 = filtro laxo (cualquier linea que empiece por copyright).
for f in "$@"; do
  base=$(awk '/Apache License/{on=1} on{print} /END OF TERMS AND CONDITIONS/{exit}' "$f")
  f1=$(printf '%s\n' "$base" | grep -viE '^[[:space:]]*copyright[[:space:]]*(\[|\(c\)|©|[0-9]{4})' | tr -c 'A-Za-z0-9' ' ' | tr -s ' ' '\n' | grep -cE '[A-Za-z]')
  f2=$(printf '%s\n' "$base" | grep -viE '^[[:space:]]*copyright' | tr -c 'A-Za-z0-9' ' ' | tr -s ' ' '\n' | grep -cE '[A-Za-z]')
  printf '%-18s F1_p1132=%-6s F2_laxo=%-6s delta=%s\n' "$(basename $f)" "$f1" "$f2" "$((f1-f2))"
  printf '   lineas que SOLO borra F2: '; printf '%s\n' "$base" | grep -iE '^[[:space:]]*copyright' | grep -viE '^[[:space:]]*copyright[[:space:]]*(\[|\(c\)|©|[0-9]{4})' | sed 's/^[[:space:]]*//' | head -3
  echo
done
