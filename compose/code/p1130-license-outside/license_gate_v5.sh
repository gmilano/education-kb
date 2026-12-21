#!/bin/bash
# Etapa 5 (definitiva de este pase): portable, sin extensiones de gawk.
#  - v2 fallo PERMISIVO (licencias de dependencias)
#  - v3 fallo RESTRICTIVO (encabezado en MAYUSCULAS y con EMOJI)
#  - v4 fallo en SILENCIO: uso IGNORECASE, que mawk ignora sin error y con exit 0
# v5: minusculiza con tolower() (POSIX), tolera prefijo no alfabetico, cierra la seccion
# en el siguiente encabezado, y EXCLUYE filas de tabla (las dependencias viven en tablas).
printf 'slug\tzona\tlicencia_propia\n'
for p in payload/*README_md; do
  slug=$(basename "$p" README_md)
  badge=$(head -15 "$p" | grep -ioE 'License[:-][ ]?(MIT|Apache[ -]?2(\.0)?|GPL[v-]?[23](\.0)?|AGPL|LGPL|BSD[ -]?[23]?|MPL[ -]?2\.0|CC[ -]?BY[A-Z0-9. -]*|CC0|Unlicense|ISC|ECL[ -]?2\.0)' | head -1)
  sect=$(awk '
    { low = tolower($0) }
    low ~ /^#{1,6}[^a-z]*(license|licence|licensing|licencia|licencias|许可证|许可|开源协议)/ { f=1; next }
    f && low ~ /^#{1,6}[[:space:]]*[^#]/ { f=0 }
    f && $0 !~ /^[[:space:]]*\|/ { print }' "$p" \
    | grep -ioE '\b(MIT|Apache[ -]?2(\.0)?|GPL[v-]?[23](\.0)?|AGPL|LGPL|BSD[ -]?[23]?|MPL[ -]?2\.0|CC[ -]?BY[ -]?[0-9.]*|CC0|Unlicense|ISC|ECL[ -]?2\.0)\b' | sort -u | tr '\n' ',' | sed 's/,$//')
  if [ -n "$sect" ]; then printf '%s\tSECCION\t%s\n' "$slug" "$sect"
  elif [ -n "$badge" ]; then printf '%s\tINSIGNIA\t%s\n' "$slug" "$badge"
  else printf '%s\t-\tNINGUNA\n' "$slug"; fi
done
