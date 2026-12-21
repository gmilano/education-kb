#!/bin/bash
# Normalizador DECLARADO del p1136 (obligacion 75).
# 1. corta el apendice "APPENDIX: How to apply" hasta EOF
# 2. elimina lineas de titular (Copyright / all rights reserved)
# 3. colapsa espacio en blanco
sed '/APPENDIX: How to apply/,$d' "$1" \
  | grep -viE '^[[:space:]]*(Copyright|.*all rights reserved)' \
  | tr -s '[:space:]' ' '
