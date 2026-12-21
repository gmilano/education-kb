#!/bin/bash
# Etapa 4: puerta corregida en LAS DOS direcciones de fallo medidas hoy.
#  - Etapa 2 fallaba PERMISIVO: contaba licencias de DEPENDENCIAS (Agente-editor-inet).
#  - Etapa 3 fallaba RESTRICTIVO: encabezado en MAYUSCULAS (#### LICENSE) y con EMOJI (## 📄 Licencia).
# Correccion: casado de encabezado SIN distinguir mayusculas y tolerando prefijo no alfabetico.
printf 'slug\tzona\tlicencia_propia\n'
for p in payload/*README_md; do
  slug=$(basename "$p" README_md)
  badge=$(head -15 "$p" | grep -ioE 'License[:-][ ]?(MIT|Apache[ -]?2(\.0)?|GPL[v-]?[23](\.0)?|AGPL|LGPL|BSD[ -]?[23]?|MPL[ -]?2\.0|CC[ -]?BY[A-Z0-9. -]*|CC0|Unlicense|ISC|ECL[ -]?2\.0)' | head -1)
  sect=$(awk 'BEGIN{IGNORECASE=1}
    /^#{1,6}[^A-Za-z]*(license|licence|licensing|licencia|licencias|许可证|许可|开源协议)/{f=1; next}
    f && /^#{1,6}[[:space:]]*/{if (++n>0 && /^#{1,6}/) {f=0}}
    f{print}' "$p" 2>/dev/null | grep -ioE '\b(MIT|Apache[ -]?2(\.0)?|GPL[v-]?[23](\.0)?|AGPL|LGPL|BSD[ -]?[23]?|MPL[ -]?2\.0|CC[ -]?BY[ -]?[0-9.]*|CC0|Unlicense|ISC|ECL[ -]?2\.0)\b' | sort -u | tr '\n' ',' | sed 's/,$//')
  if [ -n "$sect" ]; then printf '%s\tSECCION\t%s\n' "$slug" "$sect"
  elif [ -n "$badge" ]; then printf '%s\tINSIGNIA\t%s\n' "$slug" "$badge"
  else printf '%s\t-\tNINGUNA\n' "$slug"; fi
done
