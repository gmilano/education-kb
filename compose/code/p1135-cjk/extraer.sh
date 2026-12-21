#!/usr/bin/env bash
# p1135 — extrae las filas >=100* de cada pierna y marca si la KB ya las contiene.
# "La KB ya lo contiene" = grep -oF '<slug>' sobre los 8 ficheros vivos => >=1 aparicion.
set -uo pipefail
D="${1:?dir json}"; KB="${2:?dir kb}"
LIVE="$KB/agents/top.md $KB/agents/trending.md $KB/repos/foundations.md $KB/repos/trending.md $KB/verticals/solutions.md $KB/intel/market.md $KB/intel/trends.md $KB/compose/patterns.md"
printf 'pierna\tslug\tstars\tlicencia\tya_en_kb\tdescripcion\n'
for tag in ja ko zh en_form en_idio es pt; do
  [ -f "$D/$tag.json" ] || continue
  jq -r --arg t "$tag" '.items[]? | select(.stargazers_count >= 100)
      | [$t, .full_name, (.stargazers_count|tostring),
         (.license.spdx_id // "NOASSERTION"),
         ((.description // "") | gsub("[\t\n]"; " ") | .[0:110])] | @tsv' "$D/$tag.json" |
  while IFS=$'\t' read -r t slug stars lic desc; do
    n=$(grep -ohF "$slug" $LIVE 2>/dev/null | wc -l)
    printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$t" "$slug" "$stars" "$lic" "$n" "$desc"
  done
done
