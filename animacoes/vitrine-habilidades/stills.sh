#!/bin/bash
# stills.sh seg.html t1 t2 ... -> /tmp/claude-0/sheet.png (folha de contato), 3 navegadores por vez
h=$1; shift; i=0; rm -rf /tmp/claude-0/st; mkdir -p /tmp/claude-0/st
for t in "$@"; do node render.mjs $h /tmp/claude-0/st/$i 0.034 30 $t > /tmp/claude-0/st/log$i 2>&1 & i=$((i+1)); [ $((i%3)) = 0 ] && wait; done; wait
python3 -c "
from PIL import Image; import os
n=$i; ims=[Image.open(f'/tmp/claude-0/st/{k}/f0000.png').resize((270,480)) if os.path.exists(f'/tmp/claude-0/st/{k}/f0000.png') else Image.new('RGB',(270,480),'red') for k in range(n)]
W=Image.new('RGB',(270*n,480)); [W.paste(im,(270*k,0)) for k,im in enumerate(ims)]; W.save('/tmp/claude-0/sheet.png')"
grep -l "Error" /tmp/claude-0/st/log* 2>/dev/null | head -3
