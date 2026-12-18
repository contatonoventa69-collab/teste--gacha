#!/bin/bash
# fila.sh s03_particulas s04_... : renderiza em sequência (espera outros renders terminarem)
cd "$(dirname "$0")"
for n in "$@"; do
  while pgrep -f "render.mjs seg/s.*frames/s" >/dev/null; do sleep 10; done
  id=${n%%_*}; node render.mjs seg/$n.html frames/$id 5 30 > /tmp/claude-0/$id.log 2>&1 && ./enc.sh $id >> /tmp/claude-0/$id.log 2>&1; tail -1 /tmp/claude-0/$id.log
done
