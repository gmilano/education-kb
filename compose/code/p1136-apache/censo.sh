#!/bin/bash
# Censo de reescritura Apache-2.0 del p1136. Operador A (celda de tabla) sobre 194 slugs.
D="$(cd "$(dirname "$0")" && pwd)"
slug="$1"; safe="${slug//\//__}"
for br in main master; do
  for f in LICENSE LICENSE.txt LICENSE-2.0.txt COPYING LICENSE.md; do
    code=$(curl -sS --max-time 15 -o "$D/bajados/$safe" -w '%{http_code}' \
      "https://raw.githubusercontent.com/$slug/$br/$f" 2>/dev/null)
    if [ "$code" = "200" ] && [ -s "$D/bajados/$safe" ]; then
      b=$(wc -c < "$D/bajados/$safe")
      rawsha=$(sha256sum "$D/bajados/$safe" | cut -c1-12)
      "$D/normaliza2.sh" "$D/bajados/$safe" > "$D/bajados/$safe.norm"
      w=$(wc -w < "$D/bajados/$safe.norm")
      nsha=$(sha256sum "$D/bajados/$safe.norm" | cut -c1-12)
      g2=$(grep -c "Grant of Copyright License" "$D/bajados/$safe"); g3=$(grep -c "Grant of Patent License" "$D/bajados/$safe")
      g4=$(grep -c "4. Redistribution" "$D/bajados/$safe"); ge=$(grep -c "END OF TERMS AND CONDITIONS" "$D/bajados/$safe")
      printf '%s\t%s/%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$slug" "$br" "$f" "$b" "$rawsha" "$w" "$nsha" "$g2" "$g3" "$g4" "$ge"
      exit 0
    fi
  done
done
printf '%s\tNO-OBTENIDO\t0\t-\t0\t-\t0\t0\t0\t0\n' "$slug"
