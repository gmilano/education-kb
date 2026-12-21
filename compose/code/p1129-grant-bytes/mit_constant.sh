#!/usr/bin/env bash
# p1129: is the MIT operative grant a WORD CONSTANT? Normaliser: drop copyright + all-rights-reserved lines.
set -u
: > mit_words.tsv
while IFS=$'\t' read -r slug br path; do
  curl -s -o m.tmp "https://raw.githubusercontent.com/${slug}/${br}/${path}" || continue
  head -1 m.tmp | grep -qiE 'mit license|permission is hereby granted' || { head -3 m.tmp | grep -qiE 'mit license' || { rm -f m.tmp; continue; }; }
  w=$(grep -viE '^[[:space:]]*copyright|all rights reserved' m.tmp | wc -w)
  c=$(grep -viE '^[[:space:]]*copyright|all rights reserved' m.tmp | wc -c)
  printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$(stat -c%s m.tmp)" "$w" "$c" "$(sha256sum m.tmp|cut -c1-12)" >> mit_words.tsv
  rm -f m.tmp
done < mit_targets.tsv
