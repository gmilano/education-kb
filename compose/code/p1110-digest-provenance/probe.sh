#!/bin/bash
# P739 completo: rama REAL por defecto + escalon de 13 nombres de concesion.
probe() {
  slug="$1"
  def=$(git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null | sed -n 's#^ref: refs/heads/\([^\t]*\).*#\1#p' | head -1)
  if [ -z "$def" ]; then printf '%-46s MUERTO/404\n' "$slug"; return; fi
  for n in LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md COPYING COPYING.txt \
           LICENSE-MIT LICENSE-APACHE license.txt license LICENSE.rst NOTICE; do
    c=$(curl -s -o /tmp/pr.g -w '%{http_code}' --max-time 20 "https://raw.githubusercontent.com/$slug/$def/$n")
    if [ "$c" = 200 ]; then
      printf '%-46s rama=%-12s %-14s %7s B  sha256_12=%s  | %s\n' \
        "$slug" "$def" "$n" "$(stat -c%s /tmp/pr.g)" "$(sha256sum /tmp/pr.g|cut -c1-12)" \
        "$(head -c 60 /tmp/pr.g | tr -d '\n' | sed 's/  */ /g')"
      return
    fi
  done
  printf '%-46s rama=%-12s SIN FICHERO DE CONCESION en 13 nombres\n' "$slug" "$def"
}
for s in "$@"; do probe "$s"; done
