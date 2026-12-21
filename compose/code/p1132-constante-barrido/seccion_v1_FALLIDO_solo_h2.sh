#!/bin/sh
# Para cada aparicion anclada de `1.394`, camina HACIA ARRIBA hasta su `^## ` y
# dice bajo que seccion vive. Si toda aparicion vive bajo un `## Pase NN` fechado,
# entonces NINGUNA es «hecho vigente» y la correccion correcta es una ERRATA,
# no una sobreescritura.
cd "$(dirname "$0")/../../.." || exit 1
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
for f in $FILES; do
  grep -nE '(^|[^0-9.])1\.394([^0-9]|$)' "$f" | cut -d: -f1 | while read -r ln; do
    sec=$(head -n "$ln" "$f" | grep -nE '^## ' | tail -1 | cut -d: -f2- | cut -c1-70)
    [ -z "$sec" ] && sec='<<SIN SECCION — FRONTMATTER/CABECERA>>'
    printf '%s:%s\t%s\n' "$f" "$ln" "$sec"
  done
done
