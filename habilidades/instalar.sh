#!/usr/bin/env bash
# Instala as 22 habilidades do projeto (idempotente: o que já está instalado é pulado).
#   bash habilidades/instalar.sh            # tudo
#   bash habilidades/instalar.sh --leve     # só repositórios e skills (sem apt, npm, pip, binários)
# Os repositórios ficam em habilidades/repos/ (fixados no commit estudado) e NÃO vão para o git.
# Cada skill vira um atalho em .claude/skills/<nome> com o nome em português (campo "name:" do SKILL.md da cópia local).
set -uo pipefail
H="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
P="$(cd "$H/.." && pwd)"
LEVE=0; [ "${1:-}" = "--leve" ] && LEVE=1
mkdir -p "$H/repos" "$H/bin" "$P/.claude/skills"
ok() { printf '  [ok]    %s\n' "$1"; }
falha() { printf '  [falha] %s\n' "$1"; }

# ---------------------------------------------------------------- 1. repositórios (dono/repo  commit)
REPOS="
elvarofficial/teardown a91262ac1109051e014662d42ecb0b7bc1f113b1
PavelDoGreat/WebGL-Fluid-Simulation a2d292931f19d9b3b9f564e23e6c32729d2121c3
sparkjsdev/spark 99c8cfa7de41e0defa189397acca2e46071a9ddb
annnguyentt/anatomy-reveal-skill dd01e1c04559d79002da07862e26f8a5c2a07644
img2threejs/img2threejs 6717911d843785cbd9c7f5dadc2f1730c4fc4830
motion-canvas/motion-canvas 7b91435c301d530351dcf5ebb91dd139c002e405
ManimCommunity/manim 637c86fd63af247eee6adde55fb9280a8e2ac422
Leonxlnx/cinetic ba59853731b5c1a8053fcdc979120f62921ce040
alchaincyf/huashu-art-motion ca7faa69ef7fd4e811a097ed4363d04810767157
JuneYaooo/rea-video f3069512874086cb3f98d94c87a9e64300a61396
DanielSWolf/rhubarb-lip-sync 9b9573cd21b253c9ba58739bbd1aa0b50b991bff
xinntao/Real-ESRGAN a4abfb2979a7bbff3f69f58f58ae324608821e27
Alchemist0823/three.quarks 9d0445c5949c7da570f412ad7007efecd0357886
LottieFiles/motion-design-skill d77a9fc8cb371cab1ba5420df5bfd232cd14c9bb
greensock/gsap-skills aed9cfd3277740755f6bfc1155c7aa645403b760
Tejashmakwana/motionmaxxing 8c8ec0f2a6f6c9a0da15cd24f7b1298ab298368c
Vincentwei1021/mg-styles-15 d3b1e16f0a450c3d265ff8d583aabbeff8cc3908
alexgreensh/anidoodle 4c782c89199ed27ab6394b9b1a744eb61e9fc159
alchaincyf/huashu-motion eae3d7ff7195b03eba2c386e9c5f163696abc28e
openfilm/openfilm 8c509d6441ac461ea37a049705600dd2296e7309
code-frames/codeframes-anime-scenes 7e59cefd1a16e7b5cf2521367f014e96ebb88dc1
code-frames/codeframes-film-director 0cefae1222831e03d997325f34a8fb7ec4e85a09
"
echo "1. Repositórios"
echo "$REPOS" | while read -r r sha; do
  [ -z "$r" ] && continue
  d="$H/repos/$(basename "$r")"
  if [ -d "$d/.git" ] && [ "$(git -C "$d" rev-parse HEAD 2>/dev/null)" = "$sha" ]; then ok "$r"; continue; fi
  rm -rf "$d"; mkdir -p "$d"
  if git -C "$d" init -q && git -C "$d" remote add origin "https://github.com/$r.git" \
     && git -C "$d" fetch -q --depth 1 origin "$sha" && git -C "$d" checkout -q FETCH_HEAD; then ok "$r"
  else falha "$r"; fi
done

# ---------------------------------------------------------------- 2. skills de terceiros → .claude/skills/<nome em português>
#   nome            caminho da skill dentro de repos/
SKILLS="
desmonte                 teardown
raio-x                   anatomy-reveal-skill
foto-para-3d             img2threejs
cinetico                 cinetic/skills/cinetic
cinetico-estudio         cinetic/skills/cinetic-studio
arte-viva                huashu-art-motion
desmonta-video           rea-video/skills/rea-video
principios-de-movimento  motion-design-skill/skills/motion-design
gsap-base                gsap-skills/skills/gsap-core
gsap-linha-do-tempo      gsap-skills/skills/gsap-timeline
gsap-plugins             gsap-skills/skills/gsap-plugins
gsap-rolagem             gsap-skills/skills/gsap-scrolltrigger
gsap-react               gsap-skills/skills/gsap-react
gsap-frameworks          gsap-skills/skills/gsap-frameworks
gsap-desempenho          gsap-skills/skills/gsap-performance
gsap-utilitarios         gsap-skills/skills/gsap-utils
polimento                motionmaxxing
rabisco                  anidoodle/skills/anidoodle
filme-de-lancamento      huashu-motion/skills/huashu-motion
montador                 openfilm/skills/openfilm
cenario-anime            codeframes-anime-scenes
diretor-de-filme         codeframes-film-director
"
echo "2. Skills (atalhos com nome em português)"
echo "$SKILLS" | while read -r nome cam; do
  [ -z "$nome" ] && continue
  alvo="$H/repos/$cam"
  if [ ! -f "$alvo/SKILL.md" ]; then falha "$nome (sem $cam/SKILL.md)"; continue; fi
  sed -i "0,/^name:.*/s//name: $nome/" "$alvo/SKILL.md"          # renomeia só a cópia local
  ln -sfn "../../habilidades/repos/$cam" "$P/.claude/skills/$nome"
  ok "/$nome  ←  $cam"
done
[ "$LEVE" = 1 ] && { echo "Modo leve: dependências puladas."; exit 0; }

# ---------------------------------------------------------------- 3. dependências
echo "3. Dependências"
if command -v apt-get >/dev/null; then
  (apt-get install -y -q mesa-vulkan-drivers libvulkan1 libcairo2-dev libpango1.0-dev pkg-config >/dev/null 2>&1 \
   || (apt-get update -q >/dev/null 2>&1 && apt-get install -y -q mesa-vulkan-drivers libvulkan1 libcairo2-dev libpango1.0-dev pkg-config >/dev/null 2>&1)) \
   && ok "apt: Vulkan por CPU (Real-ESRGAN), cairo/pango (Manim)" || falha "apt"
fi
# Rhubarb Lip Sync (binário Linux)
RH="$H/bin/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb"
if [ ! -x "$RH" ]; then
  curl -sSL -o /tmp/rhub.zip https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.14.0/Rhubarb-Lip-Sync-1.14.0-Linux.zip \
   && unzip -q -o /tmp/rhub.zip -d "$H/bin/" && rm -f /tmp/rhub.zip
fi
[ -x "$RH" ] && ok "rhubarb" || falha "rhubarb"
# Real-ESRGAN (ncnn-vulkan, roda sem GPU via Vulkan por CPU)
ES="$H/bin/realesrgan/realesrgan-ncnn-vulkan"
if [ ! -x "$ES" ]; then
  curl -sSL -o /tmp/esr.zip https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesrgan-ncnn-vulkan-20220424-ubuntu.zip \
   && mkdir -p "$H/bin/realesrgan" && unzip -q -o /tmp/esr.zip -d "$H/bin/realesrgan" && chmod +x "$ES" && rm -f /tmp/esr.zip
fi
[ -x "$ES" ] && ok "realesrgan-ncnn-vulkan" || falha "realesrgan"
# Python: Manim + rea-video num ambiente isolado
[ -x "$H/venv/bin/python" ] || python3 -m venv "$H/venv"
"$H/venv/bin/pip" install -q manim >/dev/null 2>&1 && ok "manim" || falha "manim"
"$H/venv/bin/pip" install -q -e "$H/repos/rea-video" >/dev/null 2>&1 && ok "rea-video" || falha "rea-video"
# Node: bibliotecas web (three, three.quarks, Spark, Motion Canvas) e o teardown
(cd "$H/web" && npm install --silent >/dev/null 2>&1) && ok "web: three, three.quarks, spark, motion-canvas" || falha "web"
(cd "$H/repos/teardown" && npm install --silent >/dev/null 2>&1) && ok "teardown (npm)" || falha "teardown (npm)"
echo "Pronto."
