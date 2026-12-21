#!/bin/bash
sed -n '/^[[:space:]]*TERMS AND CONDITIONS/,/END OF TERMS AND CONDITIONS/p' "$1" \
 | tr -s '[:space:]' ' ' | sed 's/^ *//; s/ *$//'
