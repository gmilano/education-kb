#!/bin/bash
# p1131 STAGE 2 — exit code captured WITHOUT a pipe (stage 1 captured head's status: permissive)
probe() {
  local url="$1"
  git ls-remote --heads "$url" >/tmp/ls.out 2>/tmp/ls.err
  echo "rc=$? refs=$(grep -c . /tmp/ls.out) err=$(head -1 /tmp/ls.err | cut -c1-60)"
}
echo -n "real slug   : "; probe https://github.com/programadores-obreros/Agente-editor-inet
echo -n "control slug: "; probe https://github.com/programadores-obreros/repo-inventado-control-p1131
