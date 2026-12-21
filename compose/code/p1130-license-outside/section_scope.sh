#!/bin/bash
# Etapa 3: el detector de Etapa 2 falla PERMISIVO (cuenta licencias de DEPENDENCIAS).
# Instrumento corregido: el nombre de licencia debe aparecer DENTRO de una seccion de licencia
# (encabezado License / Licencia / Licencias / 许可证 / 许可 / License & Attribution), o en las
# primeras 15 lineas (zona de insignias del proyecto).
printf 'slug\tzona\tlicencia_propia\n'
for p in payload/*README_md; do
  slug=$(basename "$p" README_md)
  # zona A: insignia en cabecera
  badge=$(head -15 "$p" | grep -ioE 'License[:-][ ]?(MIT|Apache[ -]?2(\.0)?|GPL[v-]?[23](\.0)?|AGPL|LGPL|BSD[ -]?[23]?|MPL[ -]?2\.0|CC[ -]?BY[A-Z0-9. -]*|CC0|Unlicense|ISC|ECL[ -]?2\.0)' | head -1)
  # zona B: seccion de licencia -> desde el encabezado hasta el siguiente encabezado del mismo nivel
  sect=$(awk '
    /^#{1,4}[[:space:]]*(License|Licence|Licensing|Licencia|Licencias|许可证|许可|开源协议|License &)/{f=1; next}
    f && /^#{1,4}[[:space:]]/{f=0}
    f{print}' "$p" | grep -ioE '\b(MIT|Apache[ -]?2(\.0)?|GPL[v-]?[23](\.0)?|AGPL|LGPL|BSD[ -]?[23]?|MPL[ -]?2\.0|CC[ -]?BY[A-Z0-9. -]*|CC0|Unlicense|ISC|ECL[ -]?2\.0)\b' | sort -u | tr '\n' ',' | sed 's/,$//')
  if [ -n "$sect" ]; then printf '%s\tSECCION\t%s\n' "$slug" "$sect"
  elif [ -n "$badge" ]; then printf '%s\tINSIGNIA\t%s\n' "$slug" "$badge"
  else printf '%s\t-\tNINGUNA\n' "$slug"; fi
done
