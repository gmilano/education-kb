#!/bin/bash
# Recuento mecanico final: DECLARA = (README con licencia propia por v5) OR (manifiesto con campo license)
awk -F'\t' 'NR>1 && $3!="NINGUNA"{gsub(/_/,"/",$1); print $1}' gate_v5.tsv | sed 's|/|§|' | sed 's|§|/|' > /tmp/pp_readme.txt
awk -F'\t' '$6=="DECLARA-MANIFIESTO"{print $2}' outside.tsv | sort -u > /tmp/pp_manif.txt
: > /tmp/pp_all.txt
while IFS=$'\t' read -r grp slug br sha; do
  key=$(printf '%s' "$slug" | tr '/.' '__')
  r=$(grep -c "^${key}\$" <(awk -F'\t' 'NR>1 && $3!="NINGUNA"{print $1}' gate_v5.tsv))
  m=$(grep -cx "$slug" /tmp/pp_manif.txt)
  if [ "$r" -gt 0 ] || [ "$m" -gt 0 ]; then v=DECLARA; else v=NO; fi
  printf '%s\t%s\tREADME=%s\tMANIF=%s\t%s\n' "$grp" "$slug" "$r" "$m" "$v" >> /tmp/pp_all.txt
done < symref.tsv
cp /tmp/pp_all.txt tally.tsv
echo "--- GRUPO A ---"; awk -F'\t' '$1=="A"{printf "%-40s %-10s %-8s %s\n",$2,$3,$4,$5}' tally.tsv
echo "--- RECUENTOS ---"
printf 'Grupo A declara: %s de %s\n' "$(awk -F'\t' '$1=="A" && $5=="DECLARA"' tally.tsv | wc -l)" "$(awk -F'\t' '$1=="A"' tally.tsv | wc -l)"
printf 'Grupo B declara: %s de %s\n' "$(awk -F'\t' '$1=="B" && $5=="DECLARA"' tally.tsv | wc -l)" "$(awk -F'\t' '$1=="B"' tally.tsv | wc -l)"
printf 'TOTAL declara:   %s de %s\n' "$(awk -F'\t' '$5=="DECLARA"' tally.tsv | wc -l)" "$(wc -l < tally.tsv)"
