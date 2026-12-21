#!/bin/bash
# p1131 — puerta de slug: TODA fila publicada pasa por git ls-remote (rc SIN tuberia).
# Incluye un control inventado: si el control saliera vivo, la puerta no discrimina.
for slug in "$@"; do
  git ls-remote --heads "https://github.com/$slug" >o 2>e; rc=$?
  printf "%-56s rc=%-4s refs=%-5s %s\n" "$slug" "$rc" "$(grep -c . o)" "$([ $rc -eq 0 ] && echo VIVO || echo MUERTO)"
done
