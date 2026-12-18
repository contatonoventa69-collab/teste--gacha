#!/bin/bash
# par.sh a b c ... : renderiza a lista em sequência, sem esperar outros renders
cd "$(dirname "$0")"
for n in "$@"; do id=${n%%_*}; node render.mjs seg/$n.html frames/$id 5 30 > /tmp/claude-0/$id.log 2>&1 && ./enc.sh $id >> /tmp/claude-0/$id.log 2>&1; done
