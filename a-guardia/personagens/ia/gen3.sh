#!/bin/bash
S="2d anime gacha style, flat cel shading, clean lineart, full body, front view, plain pastel background"
declare -a N=(p1_7anos p3_11anos_parque anja mao)
declare -a P=(
"$S, little 7 year old boy, short messy dark brown boyish haircut, amber eyes, red and white horizontal striped t-shirt, blue denim shorts, red sneakers, big happy smile"
"$S, 11 year old boy, short dark brown hair, amber eyes, bright green hoodie with front pocket, blue jeans, white sneakers, surprised open mouth"
"$S, kind young angel woman, long straight silver lavender hair, golden eyes, golden halo above head, modest long white dress with short puff sleeves and gold trim, hands clasped at waist, warm smile, no wings"
"2d anime style close-up of a single glowing transparent female hand reaching forward, only the hand and wrist, slender fingers, glowing cyan outline, thin black thread tied on the ring finger, dark night background"
)
for i in "${!N[@]}"; do
  q=$(python3 -c 'import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))' "${P[$i]}")
  for try in 1 2 3; do
    code=$(curl -sS -m 240 -o "${N[$i]}.jpg" -w "%{http_code}" "https://image.pollinations.ai/prompt/$q?width=576&height=1024&model=flux&seed=$((33+try))&nologo=true")
    echo "${N[$i]} try$try $code"; [ "$code" = "200" ] && break; sleep 50
  done
  sleep 48
done
