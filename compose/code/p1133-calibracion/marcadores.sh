#!/bin/sh
# p1133 - nominacion 7 (VIRGEN): la CALIBRACION de esta casa, no su cobertura.
# Para cada uno de los 10 ultimos pases se busca el marcador del sobre en TODA la KB
# y se mide si es reconstruible por UNA forma fija (95-P3 pre-registro: espero >=1 que NO).
cd "$(dirname "$0")/../../.." || exit 1
FILES="agents/top.md agents/trending.md repos/trending.md repos/foundations.md \
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
FORMA='[Mm]arcador del sobre'
for p in 1123 1124 1125 1126 1127 1128 1129 1130 1131 1132; do
  # linea(s) de marcador que mencionan el pase, o marcador dentro de 40 lineas de su cabecera
  hit=$(grep -hoE "$FORMA[^|]{0,170}" $FILES | grep -E "p$p" | head -1)
  if [ -z "$hit" ]; then
    # segunda via: localizar la cabecera del pase y mirar su seccion
    hit=$(awk -v p="p$p" '
      $0 ~ /^## / {insec = ($0 ~ p)}
      insec && /[Mm]arcador del sobre|MARCADOR DEL SOBRE|Resultado contra el sobre/ {print; exit}' $FILES | head -1)
  fi
  if [ -z "$hit" ]; then printf 'p%-5s FORMA=NO_RECONSTRUIBLE\n' "$p"
  else printf 'p%-5s %.150s\n' "$p" "$hit"; fi
done
