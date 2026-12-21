#!/bin/bash
# Etapa 1: rama por defecto REAL por git ls-remote --symref (nunca supuesta)
while read -r grp slug; do
  [ -z "$slug" ] && continue
  out=$(git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null)
  br=$(printf '%s\n' "$out" | awk '/^ref:/{sub("refs/heads/","",$2); print $2; exit}')
  sha=$(printf '%s\n' "$out" | awk '$2=="HEAD" && $1 ~ /^[0-9a-f]{40}$/{print substr($1,1,12); exit}')
  if [ -z "$sha" ]; then
    printf '%s\t%s\tNO-RESUELVE\t-\n' "$grp" "$slug"
  else
    printf '%s\t%s\t%s\t%s\n' "$grp" "$slug" "${br:-HEAD-DESPEGADO}" "$sha"
  fi
done < slugs.txt
