#!/bin/bash
S="2d anime gacha style, flat cel shading, clean lineart, full body, front view, plain pastel background"
B="boy, dark brown hair with soft side bangs, amber eyes, thin teal wristband"
declare -a N=(p1_7anos p2_9anos p3_11anos_escola p3_11anos_parque p4_16anos anja forma_real mao)
declare -a P=(
"$S, cute 7 year old $B, red and white striped t-shirt, blue denim shorts, red sneakers, happy smile"
"$S, cute 9 year old $B, yellow raincoat, orange backpack, green rain boots, holding blue umbrella, gentle smile"
"$S, 11 year old $B, school uniform, white shirt, navy blue vest, red tie, grey pants, holding books"
"$S, 11 year old $B, green hoodie, blue jeans, white sneakers, surprised face, red ball"
"$S, 16 year old teen $B, dark grey hoodie with teal strings, black joggers, sad lonely expression"
"$S, beautiful kind young woman, long straight silver lavender hair, golden eyes, golden halo, white long dress with gold trim, gentle smile, no wings"
"$S, same young woman as demon, long black hair with red tips, glowing red slit eyes, small black horns, creepy smile with fangs, black long dress, dark red aura, no wings, horror"
"2d anime style, elegant transparent ghostly female hand, glowing cyan outline, thin dark thread tied on ring finger, dark background, ethereal"
)
for i in "${!N[@]}"; do
  q=$(python3 -c 'import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))' "${P[$i]}")
  for try in 1 2 3; do
    code=$(curl -sS -m 240 -o "${N[$i]}.jpg" -w "%{http_code}" "https://image.pollinations.ai/prompt/$q?width=576&height=1024&model=flux&seed=21&nologo=true")
    echo "${N[$i]} try$try $code"
    [ "$code" = "200" ] && break
    sleep 50
  done
  sleep 48
done
echo DONE
