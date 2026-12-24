#!/bin/bash
# Census one slug over the channels that actually work in this network.
SCR="$1"; shift
mkdir -p "$SCR/clones"
for s in "$@"; do
  name=$(echo "$s" | tr '/' '_')
  sha=$(timeout 60 git ls-remote "https://github.com/$s" HEAD 2>/dev/null | awk '{print $1}' | head -1)
  if [ -z "$sha" ]; then echo -e "$s\tNO-REFS\t-\t-\t-"; continue; fi
  d="$SCR/clones/$name"
  rm -rf "$d"
  timeout 300 git clone --depth 1 --filter=blob:none --no-checkout "https://github.com/$s" "$d" >/dev/null 2>&1 || { echo -e "$s\tCLONE-FAIL\t${sha:0:8}\t-\t-"; continue; }
  lic=$(git -C "$d" ls-tree --long HEAD | grep -iE $'\t(LICEN[CS]E|COPYING|LICENSE\.(txt|md))' | head -1)
  if [ -z "$lic" ]; then echo -e "$s\tNO-ROOT-FILE\t${sha:0:8}\t-\t-"; continue; fi
  blob=$(echo "$lic" | awk '{print $3}'); size=$(echo "$lic" | awk '{print $4}'); path=$(echo "$lic" | cut -f2)
  timeout 120 git -C "$d" fetch --filter=blob:none origin "$sha" >/dev/null 2>&1
  git -C "$d" cat-file -e "$blob" 2>/dev/null || timeout 120 git -C "$d" fetch origin "$sha" --depth 1 >/dev/null 2>&1
  if git -C "$d" cat-file blob "$blob" > "$SCR/clones/$name.lic" 2>/dev/null; then
    v=$(python3 -I "$SCR/tools/pase111_concesion_bytes.py" "$SCR/clones/$name.lic")
    echo -e "$s\t${sha:0:8}\t$path\t$size\t$v"
  else
    echo -e "$s\tBLOB-UNREACHABLE\t${sha:0:8}\t$path\t$size"
  fi
done
