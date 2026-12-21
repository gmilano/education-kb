#!/bin/sh
# Normalizador CORREGIDO por `93-L1` / `P823` paso 5: el ancla es la FORMA de la
# linea del titular, nunca la palabra «copyright» suelta (que en Apache-2.0
# encabeza la concesion de §2). Constantes de esta casa: MIT = 165, Apache = 1.416.
for f in "$@"; do
  w=$(sed -n '/Apache License/,/END OF TERMS AND CONDITIONS/p' "$f" | grep -c . >/dev/null 2>&1; \
      if grep -q 'END OF TERMS AND CONDITIONS' "$f"; then \
        sed -n '/Apache License/,/END OF TERMS AND CONDITIONS/p' "$f"; else cat "$f"; fi \
      | grep -viE '^[[:space:]]*copyright[[:space:]]*(\[|\(c\)|©|[0-9]{4})' \
      | tr -c 'A-Za-z0-9' ' ' | tr -s ' ' '\n' | grep -cE '[A-Za-z]')
  printf '%-46s bytes=%-7s palabras_norm=%-6s incipit=%s\n' "$(basename "$f")" \
    "$(stat -c%s "$f")" "$w" "$(head -c 90 "$f" | tr '\n' ' ' | cut -c1-60)"
done
