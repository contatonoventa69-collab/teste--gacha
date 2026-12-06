/* Extraído de ../personagens/personagens.html (funções de desenho dos personagens) */

/* =========================================================
   A GUARDIÃ — bíblia visual desenhada em SVG (v2)
   Imagens: #protagonista  #guardia  #cena
   ========================================================= */

const C = {
  outline: "#6B3F38",
  skin: ["#FFEADF", "#FFD6C2"], skinFlat: "#FFDFCF", skinShade: "#F2BBA0",
  boyHair:   { base: "#3B2A24", shade: "#2A1D19", hi: "#B08672", line: "#1A0F0B", grad: "url(#boyHairL)" },
  boyEye:    ["#7A3E0E", "#D98E2B", "#FFD98A"],
  teal: "#2FB7A8",
  angelHair: { base: "#ECE6F7", shade: "#CFC6EA", hi: "#FFFFFF", line: "#9A90C2", grad: "url(#angelHairL)" },
  angelEye:  ["#9A6B08", "#F0C040", "#FFF3BF"],
  demonHair: { base: "#1E1426", shade: "#0E0912", hi: "#6A3A70", line: "#000000", tip: "#8B0F2A", grad: "url(#demonHairL)" },
  demonEye:  ["#4A0010", "#FF2A3A", "#FFB08A"],
};
const f1 = n => +n.toFixed(1);
// rosto gacha: largo nas bochechas, queixo suave e pontudo
const FACE_BOY  = "M-60 -8 C-60 26 -46 48 -22 60 Q0 69 22 60 C46 48 60 26 60 -8 C60 -46 33 -60 0 -60 C-33 -60 -60 -46 -60 -8 Z";
const FACE_GIRL = "M-57 -8 C-57 26 -42 48 -18 61 Q0 70 18 61 C42 48 57 26 57 -8 C57 -46 31 -60 0 -60 C-31 -60 -57 -46 -57 -8 Z";
const SCLERA = "M-14 -14 Q2 -20 15 -12 Q19 4 13 18 Q1 24 -11 19 Q-18 4 -14 -14 Z";
// silhueta de cabelo com volume (ondulada)
function bumpy(rx, ry, cy, a0, a1, n, bulge) {
  const pt = (a, k = 1) => [f1(rx * k * Math.cos(a * Math.PI / 180)), f1(cy + ry * k * Math.sin(a * Math.PI / 180))];
  let d = `M${pt(a0).join(" ")}`;
  for (let i = 0; i < n; i++) {
    const a = a0 + (a1 - a0) * i / n, b = a0 + (a1 - a0) * (i + 1) / n;
    d += ` Q${pt((a + b) / 2, bulge).join(" ")} ${pt(b).join(" ")}`;
  }
  return d;
}

/* ---------- defs ---------- */
function defs() {
  const g = (id, stops) =>
    `<linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1">${stops.map((s, i) =>
      `<stop offset="${i / (stops.length - 1)}" stop-color="${s}"/>`).join("")}</linearGradient>`;
  return `<defs>
    ${g("skinG", C.skin)}
    ${g("boyEyeG", C.boyEye)}
    ${g("angelEyeG", C.angelEye)}
    ${g("demonEyeG", C.demonEye)}
    ${g("dressG", ["#FFFFFF", "#F1EEFA", "#DCD6F0"])}
    ${g("dressDG", ["#2A1C2E", "#1C1420", "#0A060C"])}
    ${g("demonTips", [C.demonHair.base, C.demonHair.base, C.demonHair.tip])}
    <linearGradient id="boyHairL" gradientUnits="userSpaceOnUse" x1="0" y1="-90" x2="0" y2="50"><stop offset="0" stop-color="#2A1B16"/><stop offset=".55" stop-color="#3E2B24"/><stop offset="1" stop-color="#5A3F33"/></linearGradient>
    <linearGradient id="angelHairL" gradientUnits="userSpaceOnUse" x1="0" y1="-90" x2="0" y2="140"><stop offset="0" stop-color="#D8CFF0"/><stop offset=".5" stop-color="#EEE9F8"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>
    <linearGradient id="demonHairL" gradientUnits="userSpaceOnUse" x1="0" y1="-90" x2="0" y2="140"><stop offset="0" stop-color="#0E0912"/><stop offset=".55" stop-color="#1E1426"/><stop offset="1" stop-color="#5A0A20"/></linearGradient>
    <pattern id="stripes" patternUnits="userSpaceOnUse" width="20" height="16">
      <rect width="20" height="16" fill="#FFFFFF"/><rect width="20" height="8" fill="#E8504A"/>
    </pattern>
    <clipPath id="faceBoy"><path d="${FACE_BOY}"/></clipPath><clipPath id="eyeClip"><path d="${SCLERA}"/></clipPath>
    <clipPath id="faceGirl"><path d="${FACE_GIRL}"/></clipPath>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="6" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="redGlow" x="-100%" y="-100%" width="300%" height="300%">
      <feGaussianBlur stdDeviation="3" result="b"/>
      <feFlood flood-color="#FF2A3A"/><feComposite in2="b" operator="in" result="c"/>
      <feMerge><feMergeNode in="c"/><feMergeNode in="c"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="ghostHand" x="-30%" y="-30%" width="160%" height="160%">
      <feMorphology in="SourceAlpha" operator="dilate" radius="2.6" result="d"/>
      <feComposite in="d" in2="SourceAlpha" operator="out" result="edge"/>
      <feFlood flood-color="#DDF9FF"/><feComposite in2="edge" operator="in" result="edgeC"/>
      <feGaussianBlur in="edgeC" stdDeviation="7" result="glow"/>
      <feComponentTransfer in="SourceGraphic" result="body"><feFuncA type="linear" slope="0.22"/></feComponentTransfer>
      <feMerge><feMergeNode in="glow"/><feMergeNode in="glow"/><feMergeNode in="body"/><feMergeNode in="edgeC"/></feMerge>
    </filter>
    <filter id="warp" x="-10%" y="-10%" width="120%" height="120%">
      <feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="2" seed="7" result="n">
        <animate attributeName="baseFrequency" dur="6s" values="0.010;0.016;0.010" repeatCount="indefinite"/>
      </feTurbulence>
      <feDisplacementMap in="SourceGraphic" in2="n" scale="38" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
    <radialGradient id="angelAura"><stop offset="0" stop-color="#FFF6D8" stop-opacity=".8"/><stop offset="1" stop-color="#FFF6D8" stop-opacity="0"/></radialGradient>
    <radialGradient id="demonAura"><stop offset="0" stop-color="#8B0F2A" stop-opacity=".7"/><stop offset="1" stop-color="#2A0010" stop-opacity="0"/></radialGradient>
    <radialGradient id="handAura"><stop offset="0" stop-color="#BFF3FF" stop-opacity=".35"/><stop offset="1" stop-color="#BFF3FF" stop-opacity="0"/></radialGradient>
    <linearGradient id="threadG" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#1A0F1F" stop-opacity="1"/><stop offset="1" stop-color="#1A0F1F" stop-opacity="0"/>
    </linearGradient>
  </defs>`;
}

/* ---------- geometria ---------- */
// Membro afunilado: pts = [{x,y,w}], contorno suave com pontas arredondadas
function limb(pts) {
  const n = pts.length, L = [], R = [];
  pts.forEach((p, i) => {
    const a = pts[Math.max(i - 1, 0)], b = pts[Math.min(i + 1, n - 1)];
    const dx = b.x - a.x, dy = b.y - a.y, l = Math.hypot(dx, dy) || 1;
    const nx = -dy / l, ny = dx / l;
    L.push([f1(p.x + nx * p.w / 2), f1(p.y + ny * p.w / 2)]);
    R.push([f1(p.x - nx * p.w / 2), f1(p.y - ny * p.w / 2)]);
  });
  const smooth = A => {
    let d = "";
    for (let i = 1; i < A.length - 1; i++)
      d += ` Q${A[i][0]} ${A[i][1]} ${f1((A[i][0] + A[i + 1][0]) / 2)} ${f1((A[i][1] + A[i + 1][1]) / 2)}`;
    return d + ` L${A[A.length - 1][0]} ${A[A.length - 1][1]}`;
  };
  const re = f1(pts[n - 1].w / 2), rs = f1(pts[0].w / 2), Rr = R.slice().reverse();
  return `M${L[0][0]} ${L[0][1]}${smooth(L)} A${re} ${re} 0 0 0 ${Rr[0][0]} ${Rr[0][1]}${smooth(Rr)} A${rs} ${rs} 0 0 0 ${L[0][0]} ${L[0][1]} Z`;
}
const lerp = (a, b, t) => ({ x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t, w: a.w + (b.w - a.w) * t });

// Mão estilo gacha: punho em (x,y), apontando na direção ang (graus); inner = lado do polegar
function hand(x, y, ang, r, inner) {
  const tx = f1(inner * r * .74), ty = f1(r * .45);
  return `<g transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(ang - 90)})">
    <ellipse cx="${tx}" cy="${ty}" rx="${f1(r * .38)}" ry="${f1(r * .64)}" transform="rotate(${-inner * 28} ${tx} ${ty})" fill="${C.skinFlat}" stroke="${C.outline}" stroke-width="2"/>
    <path d="M${f1(-r * .95)} ${f1(-r * .15)} C${f1(-r * 1.05)} ${f1(r * .95)} ${f1(-r * .6)} ${f1(r * 1.6)} 0 ${f1(r * 1.62)} C${f1(r * .6)} ${f1(r * 1.6)} ${f1(r * 1.05)} ${f1(r * .95)} ${f1(r * .95)} ${f1(-r * .15)} Z" fill="${C.skinFlat}" stroke="${C.outline}" stroke-width="2"/>
    <path d="M${f1(-inner * r * .5)} ${f1(r * .2)} C${f1(-inner * r * .75)} ${f1(r * .9)} ${f1(-inner * r * .5)} ${f1(r * 1.35)} ${f1(-inner * r * .1)} ${f1(r * 1.5)}" stroke="${C.skinShade}" stroke-width="${f1(r * .35)}" fill="none" stroke-linecap="round" opacity=".6"/>
    <path d="M${f1(-r * .28)} ${f1(r * 1.5)} L${f1(-r * .26)} ${f1(r * 1.12)} M${f1(r * .14)} ${f1(r * 1.56)} L${f1(r * .14)} ${f1(r * 1.18)}" stroke="${C.outline}" stroke-width="1.1" opacity=".5"/>
  </g>`;
}

// Mecha de cabelo: base (x1,y1)-(x2,y2) no couro cabeludo, ponta (tx,ty), curvatura lateral
function lock(x1, y1, x2, y2, tx, ty, bend = 0) {
  const sp = (x2 - x1) * .2;
  const c1 = [f1((x1 + tx) / 2 + bend - sp), f1((y1 + ty) / 2)];
  const c2 = [f1((x2 + tx) / 2 + bend + sp), f1((y2 + ty) / 2)];
  return {
    fill: `M${x1} ${y1} Q${c1[0]} ${c1[1]} ${tx} ${ty} Q${c2[0]} ${c2[1]} ${x2} ${y2} Z`,
    line: `M${x1} ${y1} Q${c1[0]} ${c1[1]} ${tx} ${ty} Q${c2[0]} ${c2[1]} ${x2} ${y2}`,
  };
}
// mecha lisa: preenchimento em degradê + contorno fino só nas laterais
function locks(list, H, fill) {
  return list.map(a => {
    const l = lock(...a);
    return `<path d="${l.fill}" fill="${fill || H.grad || H.base}"/><path d="${l.line}" fill="none" stroke="${H.line}" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"/>`;
  }).join("");
}
// faixa de brilho (anel) sobre o topo do cabelo
function shine(H, y = -54, w = 50) {
  const pts = [];
  for (let i = 0; i <= 12; i++) { const x = w - i * (2 * w / 12); pts.push(`L${f1(x)} ${f1(y + (i % 2 ? 4 : -6) + Math.abs(x) * .18)}`); }
  return `<path d="M${-w} ${f1(y + w * .18)} Q0 ${y - 28} ${w} ${f1(y + w * .18)} ${pts.join(" ")} Z" fill="${H.hi}" opacity=".3"/>`;
}

/* ---------- olhos (estilo gacha: altos, cílio grosso, íris em degradê, 3 brilhos) ---------- */
function eye(x, y, style, side) {
  const teen = style === "teen", sy = teen ? .84 : 1;
  const m = `translate(${x} ${y}) scale(${side} ${sy})`;
  if (style === "closed")
    return `<g transform="translate(${x} ${y + 4}) scale(${side} 1)">
      <path d="M-17 -1 Q0 12 17 -2 Q0 7 -17 -1 Z" fill="#1E1411"/>
      <path d="M15 -2 L21 -5" stroke="#1E1411" stroke-width="1.8" stroke-linecap="round"/></g>`;
  const d = style === "demon";
  const pal = { kid: "boyEyeG", teen: "boyEyeG", angel: "angelEyeG", demon: "demonEyeG" }[style];
  const s = `<path d="${SCLERA}" fill="${d ? "#2A0710" : "#fff"}"/>
    <g clip-path="url(#eyeClip)">
      <g ${d ? 'filter="url(#redGlow)"' : ""}>
        <ellipse cx="1" cy="4" rx="12.5" ry="17" fill="url(#${pal})"/>
        <ellipse cx="1" cy="-9" rx="13" ry="9" fill="#000" opacity=".3"/>
        ${d ? `<ellipse cx="1" cy="4" rx="1.8" ry="11" fill="#050002"/>` : `<ellipse cx="1" cy="5" rx="5.5" ry="8.5" fill="#1A0C06" opacity=".9"/>`}
        <path d="M-8 13 Q1 21 10 13 Q1 17 -8 13Z" fill="#fff" opacity=".45"/>
      </g>
      <ellipse cx="1" cy="4" rx="12.5" ry="17" fill="none" stroke="#000" stroke-opacity=".35" stroke-width="1.4"/>
    </g>
    <path d="${SCLERA}" fill="none" stroke="#3D2A3A" stroke-width="1.2" opacity=".6"/>
    ${d ? `<path d="M-20 -28 L23 -28 L23 -8 Q0 -15 -20 -4 Z" fill="url(#skinG)"/>` : ""}
    <g transform="translate(0 ${d ? 5 : 0})">
      <path d="M-17 -10 Q-2 -24 16 -16 L22 -14 L18 -10 Q2 -19 -15 -6 Z" fill="#1E1411"/>
      ${style === "angel" || d ? `<path d="M19 -15 L26 -15 M18 -11 L25 -8" stroke="#1E1411" stroke-width="2" stroke-linecap="round"/>` : ""}
    </g>
    <path d="M-10 -22 Q4 -27 14 -21" stroke="#B07A6A" stroke-width="1.3" fill="none" opacity=".8"/>
    <path d="M-7 21 Q2 23 10 19" stroke="#1E1411" stroke-width="1.4" fill="none" opacity=".55"/>`;
  const hl = d
    ? `<circle cx="-4" cy="-2" r="2" fill="#FFD0C0"/>`
    : `<ellipse cx="-4" cy="-4" rx="4.2" ry="6" transform="rotate(-20 -4 -4)" fill="#fff"/>
       <circle cx="6" cy="10" r="2.2" fill="#fff"/><circle cx="-6" cy="11" r="1.2" fill="#fff" opacity=".8"/>`;
  return `<g transform="${m}"><g class="blink">${s}</g></g>
          <g transform="translate(${x} ${y}) scale(1 ${sy})"><g class="blink">${hl}</g></g>`;
}

/* ---------- cabeça do menino ---------- */
function boyHead({ eyes = "kid", brows = "neutral", mouth = "smile", grow = 0, blush = .5 } = {}) {
  const H = C.boyHair, g = grow;
  const bangs = [
    [-80, -16, -56, -46, -64, 44 + g, -6],
    [80, -16, 56, -46, 64, 40 + g, 6],
    [-68, -40, -38, -64, -55, 6 + g, -8],
    [64, -44, 34, -64, 53, 4 + g, 6],
    [-50, -60, -16, -72, -39, -2 + g, -10],
    [44, -62, 10, -72, 33, -4 + g, -2],
    [-26, -70, 8, -76, -12, 6 + g, -10],
    [-4, -76, 28, -72, 14, -6 + g, -6],
  ];
  const shadow = bangs.map(a => lock(...a).fill).join(" ");
  const ex = 25, ey = 14;
  const browD = { neutral: "M-9 1 Q1 -4 10 0", happy: "M-9 2 Q1 -5 10 1", sad: "M-9 -4 Q1 -3 10 2", surprised: "M-9 -1 Q1 -8 10 -1" }[brows];
  const mouthD = {
    smile: `<path d="M-7 41 Q0 47 7 41" stroke="${C.outline}" stroke-width="1.8" fill="none" stroke-linecap="round"/>`,
    open: `<path d="M-9 39 Q0 52 9 39 Z" fill="#C9374F" stroke="${C.outline}" stroke-width="2" stroke-linejoin="round"/><path d="M-4.5 45.5 Q0 49 4.5 45.5 Q0 43.5 -4.5 45.5Z" fill="#FF8FA3"/>`,
    sad: `<path d="M-5 45 Q0 42 5 45" stroke="${C.outline}" stroke-width="1.7" fill="none" stroke-linecap="round"/>`,
    neutral: `<path d="M-4 44 Q0 45.2 4 44" stroke="${C.outline}" stroke-width="1.7" fill="none" stroke-linecap="round"/>`,
    o: `<ellipse cx="0" cy="44" rx="4.5" ry="6" fill="#A8324A" stroke="${C.outline}" stroke-width="1.8"/>`,
  }[mouth];
  const back = bumpy(78, 76, -12, 160, 380, 9, 1.09) + ` L54 46 Q0 60 -54 46 Z`;
  return `
    <path d="${back}" fill="${H.grad}" stroke="${H.line}" stroke-width="2" stroke-linejoin="round"/>
    <path d="M-56 40 Q-70 -6 -60 -36 Q-40 -62 0 -64 Q40 -62 60 -36 Q70 -6 56 40 Z" fill="${H.shade}"/>
    <ellipse cx="-58" cy="12" rx="9" ry="12" fill="url(#skinG)" stroke="${C.outline}" stroke-width="1.7"/>
    <ellipse cx="58" cy="12" rx="9" ry="12" fill="url(#skinG)" stroke="${C.outline}" stroke-width="1.7"/>
    <path d="${FACE_BOY}" fill="url(#skinG)" stroke="${C.outline}" stroke-width="2"/>
    <g clip-path="url(#faceBoy)">
      <path d="${shadow}" transform="translate(2 9)" fill="${C.skinShade}"/>
      <path d="M34 -60 C70 -20 54 46 4 72 L80 72 L80 -60 Z" fill="${C.skinShade}" opacity=".35"/>
    </g>
    <g opacity="${blush}">
      <ellipse cx="-37" cy="32" rx="10" ry="5" fill="#FF8FA3"/><ellipse cx="37" cy="32" rx="10" ry="5" fill="#FF8FA3"/>
      <path d="M-42 33 l3 -4 M-37 33 l3 -4 M-32 33 l3 -4 M32 33 l3 -4 M37 33 l3 -4 M42 33 l3 -4" stroke="#F0607E" stroke-width="1.3" stroke-linecap="round"/>
    </g>
    ${eye(-ex, ey, eyes, -1)}${eye(ex, ey, eyes, 1)}
    <path d="M-1 31 Q0 33 1.5 31" stroke="#C98A7A" stroke-width="1.8" fill="none" stroke-linecap="round"/>
    ${mouthD}
    <g class="hairSway">${locks(bangs, H)}</g>
    ${shine(H, -56, 46)}
    <g fill="none" stroke="${H.line}" stroke-width="1.8" stroke-linecap="round">
      <path d="${browD}" transform="translate(-${ex} -22) scale(-1 1)"/>
      <path d="${browD}" transform="translate(${ex} -22)"/>
    </g>`;
}

/* ---------- corpo do menino ---------- */
function boy(o) {
  const { torsoH, legH, sw, hip, hs = 1, outfit: F, head, W, arm } = o;
  const L = C.outline;
  const top = -legH - torsoH, waistY = top + torsoH * .72;
  const hemY = -legH + (F.long || 10), hemW = hip / 2 + (F.flare || 4);
  const headY = top - 84 * hs;
  const out = [], upper = [];
  const G = { sw, top, hemY, hemW, waistY, legH, torsoH, headY, hs };

  // pernas: coxa → joelho → tornozelo
  const leg = s => [
    { x: s * hip * .26, y: -legH - 6, w: W.thigh },
    { x: s * hip * .25, y: -legH * .48, w: W.knee },
    { x: s * hip * .24, y: -12, w: W.ankle },
  ];
  for (const s of [-1, 1]) {
    const p = leg(s);
    out.push(`<path d="${limb(p)}" fill="url(#skinG)" stroke="${L}" stroke-width="1.8"/>`);
    if (F.socks) out.push(`<path d="${limb([lerp(p[1], p[2], 1 - F.socks), p[2]])}" fill="${F.sockColor || "#fff"}" stroke="${L}" stroke-width="1.7"/>`);
    const short = F.pants.len === "short";
    const end = short ? lerp(p[0], p[1], .9) : lerp(p[1], p[2], F.boots ? .25 : .96);
    const pts = short ? [{ ...p[0], w: p[0].w + 7 }, { ...end, w: end.w + 9 }]
                      : [{ ...p[0], w: p[0].w + 6 }, { ...p[1], w: p[1].w + 6 }, { ...end, w: end.w + 7 }];
    out.push(`<path d="${limb(pts)}" fill="${F.pants.color}" stroke="${L}" stroke-width="1.8"/>`);
    if (F.boots) out.push(`<path d="${limb([{ ...lerp(p[1], p[2], .12), w: W.knee + 7 }, { ...p[2], w: W.ankle + 8 }])}" fill="${F.boots}" stroke="${L}" stroke-width="1.8"/>`);
    if (F.pants.stripe) out.push(`<path d="M${f1(s * (hip * .26 + W.thigh / 2 + 1))} ${-legH} L${f1(s * (hip * .24 + W.ankle / 2 + 2))} -18" stroke="${F.pants.stripe}" stroke-width="3"/>`);
    // sapato em 3/4: bico arredondado virado para fora, solado, cadarço
    const ax = s * (hip * .24 + 4), w = W.ankle * 1.2;
    const xL = f1(ax - w * (s < 0 ? 1.2 : .9)), xR = f1(ax + w * (s > 0 ? 1.2 : .9));
    const sc = F.boots || F.shoes;
    out.push(`<path d="M${xL} -1 L${xL} -6 Q${xL} -19 ${f1(ax)} -20 Q${xR} -19 ${xR} -6 L${xR} -1 Z" fill="${sc}" stroke="${L}" stroke-width="1.8" stroke-linejoin="round"/>`);
    out.push(`<path d="M${f1(xL - 1)} -6 L${f1(xR + 1)} -6 L${f1(xR + 1)} -1 Q${f1(ax)} 1 ${f1(xL - 1)} -1 Z" fill="${F.sole || "#fff"}" stroke="${L}" stroke-width="1.8" stroke-linejoin="round"/>`);
    if (!F.boots) out.push(`<path d="M${f1(ax - w * .38)} -15 L${f1(ax + w * .38)} -15 M${f1(ax - w * .32)} -11 L${f1(ax + w * .32)} -11" stroke="${F.lace || "#fff"}" stroke-width="1.8" stroke-linecap="round" opacity=".9"/>`);
    out.push(`<path d="M${f1(ax + s * w * .5)} -16 Q${f1(ax + s * w * .85)} -14 ${f1(ax + s * w * .9)} -9" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round" opacity=".45"/>`);
    // dobras da calça no joelho e barra
    if (F.pants.len !== "short") {
      out.push(`<path d="M${f1(p[1].x - s * 4)} ${f1(p[1].y - 4)} q${s * 5} 4 ${s * 9} 1 M${f1(p[1].x - s * 2)} ${f1(p[1].y + 4)} q${s * 4} 3 ${s * 7} 0" stroke="#000" stroke-width="1.3" fill="none" opacity=".28"/>`);
    } else {
      const e2 = lerp(p[0], p[1], .9);
      out.push(`<path d="M${f1(e2.x - e2.w / 2 - 4)} ${f1(e2.y - 5)} L${f1(e2.x + e2.w / 2 + 4)} ${f1(e2.y - 5)}" stroke="#000" stroke-width="1.3" opacity=".25"/>`);
    }
  }
  // quadril
  out.push(`<path d="M${-hip / 2 - 3} ${-legH - 16} L${hip / 2 + 3} ${-legH - 16} L${f1(hip * .26 + W.thigh / 2 + 3)} ${-legH + 6} Q0 ${-legH + 14} ${f1(-hip * .26 - W.thigh / 2 - 3)} ${-legH + 6} Z" fill="${F.pants.color}" stroke="${L}" stroke-width="1.8" stroke-linejoin="round"/>`);
  out.push(`<path d="M0 ${-legH - 12} L0 ${-legH + 8}" stroke="#000" stroke-width="1.4" opacity=".25"/>`);

  if (F.hood) upper.push(`<path d="M${-sw * .4} ${top + 6} Q0 ${top - 26} ${sw * .4} ${top + 6} Q0 ${top + 16} ${-sw * .4} ${top + 6}Z" fill="${F.hood}" stroke="${L}" stroke-width="1.8"/>`);
  if (F.backpack) upper.push(`<rect x="${-sw / 2 - 8}" y="${top + 12}" width="${sw + 16}" height="${f1(torsoH * .72)}" rx="12" fill="${F.backpack}" stroke="${L}" stroke-width="1.8"/>`);
  upper.push(`<path d="${limb([{ x: 0, y: top - 24 * hs, w: 12.5 * hs }, { x: 0, y: top + 4, w: 14.5 * hs }])}" fill="url(#skinG)" stroke="${L}" stroke-width="1.7"/><path d="M${-6 * hs} ${top - 14 * hs} Q0 ${top - 8 * hs} ${6 * hs} ${top - 14 * hs}" stroke="${C.skinShade}" stroke-width="${5 * hs}" fill="none" stroke-linecap="round"/>`);

  // braços: ombro → cotovelo → punho
  const wrists = {};
  for (const s of [-1, 1]) {
    const S = { x: s * (sw / 2 - 7), y: top + 13, w: W.arm };
    const E = { x: s * (sw / 2 + 2), y: S.y + arm[0], w: W.elbow };
    const R = { x: s * (sw / 2 + 5), y: E.y + arm[1], w: W.wrist };
    wrists[s] = R;
    upper.push(`<path d="${limb([S, E, R])}" fill="url(#skinG)" stroke="${L}" stroke-width="1.8"/>`);
    if (F.sleeve === "short") {
      upper.push(`<path d="${limb([{ ...S, w: S.w + 8 }, { ...lerp(S, E, .55), w: W.arm + 9 }])}" fill="${F.sleeveFill || F.top}" stroke="${L}" stroke-width="1.8"/>`);
      upper.push(`<path d="${limb([{ ...lerp(S, E, .46), w: W.arm + 9 }, { ...lerp(S, E, .55), w: W.arm + 9 }])}" fill="${F.sleeveHem || "#fff"}" stroke="${L}" stroke-width="1.8"/>`);
    } else {
      const c = lerp(E, R, .84), c2 = lerp(E, R, .72);
      upper.push(`<path d="${limb([{ ...S, w: S.w + 7 }, { ...E, w: E.w + 7 }, { ...c, w: c.w + 8 }])}" fill="${F.sleeveFill || F.top}" stroke="${L}" stroke-width="1.8"/>`);
      upper.push(`<path d="${limb([{ ...c2, w: c2.w + 8 }, { ...c, w: c.w + 8 }])}" fill="${F.cuff || F.top}" stroke="${L}" stroke-width="2"/>`);
      upper.push(`<path d="M${f1(E.x - s * 5)} ${f1(E.y - 5)} q${s * 4} 4 ${s * 9} 2 M${f1(E.x - s * 3)} ${f1(E.y + 3)} q${s * 3} 3 ${s * 7} 1" stroke="#000" stroke-width="1.3" fill="none" opacity=".3"/>`);
    }
    if (s > 0) { // pulseira teal — assinatura de continuidade
      const b1 = F.sleeve === "short" ? lerp(E, R, .78) : lerp(E, R, .88), b2 = lerp(E, R, F.sleeve === "short" ? .86 : .95);
      upper.push(`<path d="${limb([{ ...b1, w: b1.w + 2 }, { ...b2, w: b2.w + 2 }])}" fill="${C.teal}" stroke="${L}" stroke-width="1.5"/>`);
    }
    if (!(F.holds && F.holds[s])) {
      const ang = Math.atan2(R.y - E.y, R.x - E.x) * 180 / Math.PI;
      upper.push(hand(R.x, R.y, ang, f1(W.wrist * .78), -s));
    }
  }

  // tronco: ombros caídos, cintura, barra
  const nw = 9 * hs, a = sw / 2, ap = f1(top + torsoH * .4);
  const torso = `M${-nw} ${top} Q0 ${top + 9} ${nw} ${top}
    L${a - 11} ${top + 3} Q${a + 2} ${top + 5} ${a} ${top + 18}
    L${a - 6} ${ap} Q${a - 9} ${f1(waistY)} ${hemW} ${hemY} Q0 ${hemY + 4} ${-hemW} ${hemY}
    Q${-(a - 9)} ${f1(waistY)} ${-(a - 6)} ${ap} L${-a} ${top + 18}
    Q${-(a + 2)} ${top + 5} ${-(a - 11)} ${top + 3} Z`;
  upper.push(`<path d="${torso}" fill="${F.topFill || F.top}" stroke="${L}" stroke-width="2" stroke-linejoin="round"/>`);
  upper.push(`<path d="M${a - 8} ${top + 18} L${a - 12} ${ap} Q${a - 14} ${f1(waistY)} ${hemW - 8} ${hemY - 2} L${hemW - 2} ${hemY - 2} Q${a - 9} ${f1(waistY)} ${a - 6} ${ap} Z" fill="#000" opacity=".13"/>`);
  if (F.detail) upper.push(F.detail(G));
  upper.push(`<g transform="translate(0 ${f1(headY)}) scale(${hs})"><g class="headSway">${boyHead(head)}</g></g>`);
  if (F.front) upper.push(F.front({ ...G, wristR: wrists[1], wristL: wrists[-1] }));
  return out.join("\n") + `<g class="breathe">${upper.join("\n")}</g>`;
}

/* ---------- guarda-roupa: uma roupa por cena ---------- */
const OUTFITS = {
  p1: { // 7 anos — Parte 1 (rua)
    top: "url(#stripes)", sleeveFill: "url(#stripes)", sleeve: "short",
    pants: { color: "#4A6FA5", len: "short" }, socks: .32, shoes: "#D9483B", sole: "#fff",
    sleeveHem: "#E8504A",
    detail: ({ top, hemY, hemW }) => `<path d="M-11 ${top} Q0 ${top + 11} 11 ${top}" fill="none" stroke="#E8504A" stroke-width="6"/><path d="M-11 ${top} Q0 ${top + 11} 11 ${top}" fill="none" stroke="${C.outline}" stroke-width="1.8"/>
      <path d="M${-hemW + 3} ${hemY - 5} Q0 ${hemY - 1} ${hemW - 3} ${hemY - 5}" stroke="#000" stroke-width="1.2" fill="none" opacity=".25" stroke-dasharray="3 3"/>`,
  },
  p2: { // 9 anos — Parte 2 (chuva)
    top: "#F6C445", sleeve: "long", cuff: "#E2AE2E", long: 26, flare: 12, hood: "#E9B336", backpack: "#E8823A",
    pants: { color: "#3E5C8A", len: "long" }, boots: "#3E8E5A", sole: "#2C6A43", holds: { 1: true },
    detail: ({ sw, top, hemY }) => `
      <path d="M-14 ${top - 2} L-2 ${top + 14} L-18 ${top + 12} Z M14 ${top - 2} L2 ${top + 14} L18 ${top + 12} Z" fill="#E2AE2E" stroke="${C.outline}" stroke-width="1.8" stroke-linejoin="round"/>
      <path d="M0 ${top + 12} L0 ${hemY + 2}" stroke="#D9A21F" stroke-width="3"/>
      <path d="M${-sw * .46} ${hemY - 4} Q0 ${hemY + 1} ${sw * .46} ${hemY - 4}" stroke="#000" stroke-width="1.2" fill="none" opacity=".25" stroke-dasharray="3 3"/>
      ${[0, 1, 2].map(i => `<circle cx="6" cy="${top + 22 + i * 22}" r="3.2" fill="#fff" stroke="${C.outline}" stroke-width="1.5"/>`).join("")}
      <path d="M${-sw * .42} ${top + 8} L${-sw * .3} ${top + 58} M${sw * .42} ${top + 8} L${sw * .3} ${top + 58}" stroke="#C96A26" stroke-width="6" stroke-linecap="round"/>
      <rect x="${-sw * .4}" y="${hemY - 30}" width="${f1(sw * .24)}" height="14" rx="3" fill="#E9B336" stroke="${C.outline}" stroke-width="1.6"/>`,
    front: ({ wristR, headY, hs }) => {
      const hx = wristR.x, hy = wristR.y + 4, cx = hx + 62, ct = headY - 112 * hs;
      return `<path d="M${hx} ${hy + 6} L${cx} ${ct - 6}" stroke="#2E2E3A" stroke-width="4"/>
        <path d="M${cx - 110} ${ct} Q${cx} ${ct - 98} ${cx + 110} ${ct}
                 Q${cx + 83} ${ct + 10} ${cx + 56} ${ct} Q${cx + 28} ${ct + 10} ${cx} ${ct}
                 Q${cx - 28} ${ct + 10} ${cx - 56} ${ct} Q${cx - 83} ${ct + 10} ${cx - 110} ${ct} Z"
              fill="#4A90D9" stroke="${C.outline}" stroke-width="2" stroke-linejoin="round"/>
        <path d="M${cx} ${ct - 48} Q${cx - 32} ${ct - 30} ${cx - 56} ${ct} M${cx} ${ct - 48} Q${cx + 30} ${ct - 30} ${cx + 56} ${ct}" stroke="#2F6DB0" stroke-width="2" fill="none"/>
        <path d="M${cx - 76} ${ct - 22} Q${cx - 40} ${ct - 52} ${cx - 4} ${ct - 52}" stroke="#BFE0FF" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>
        <path d="M${cx} ${ct - 48} l0 -10" stroke="#2E2E3A" stroke-width="4" stroke-linecap="round"/>
        <circle cx="${f1(hx + 1)}" cy="${f1(hy + 4)}" r="7.4" fill="${C.skinFlat}" stroke="${C.outline}" stroke-width="1.7"/>
        <path d="M${f1(hx - 5)} ${f1(hy + 2)} L${f1(hx + 6)} ${f1(hy + 2)}" stroke="${C.outline}" stroke-width="1.2" opacity=".5"/>`;
    },
  },
  p3a: { // 11 anos — Parte 3 (escola)
    top: "#FFFFFF", sleeve: "long", cuff: "#E6E6EE", topFill: "#2C3E6B", holds: { "-1": true },
    pants: { color: "#6B6F7A", len: "long" }, shoes: "#2A2A30", sole: "#55555F",
    detail: ({ sw, top, hemY }) => `
      <path d="M-13 ${top + 1} L0 ${top + 32} L13 ${top + 1} Z" fill="#fff" stroke="${C.outline}" stroke-width="2"/>
      <path d="M-12 ${top - 3} L-2 ${top + 10} L-16 ${top + 9} Z M12 ${top - 3} L2 ${top + 10} L16 ${top + 9} Z" fill="#fff" stroke="${C.outline}" stroke-width="1.8" stroke-linejoin="round"/>
      <path d="M-4 ${top + 6} L4 ${top + 6} L6 ${top + 32} L0 ${top + 40} L-6 ${top + 32} Z" fill="#C0392B" stroke="${C.outline}" stroke-width="1.6"/>
      <path d="M${-sw * .36} ${hemY - 8} L${sw * .36} ${hemY - 8}" stroke="#20305A" stroke-width="5"/>
      <path d="M${-sw * .3} ${top + 36} l8 0 0 8 -8 0z" fill="#E8C66A"/>`,
    front: ({ wristL }) => `<g transform="translate(${f1(wristL.x + 4)} ${f1(wristL.y - 30)}) rotate(-6)">
        <rect x="-16" y="0" width="34" height="46" rx="3" fill="#3C7DC4" stroke="${C.outline}" stroke-width="1.7"/>
        <rect x="-12" y="-8" width="32" height="44" rx="3" fill="#E8C66A" stroke="${C.outline}" stroke-width="1.7"/>
        <rect x="-8" y="-14" width="30" height="42" rx="3" fill="#D9483B" stroke="${C.outline}" stroke-width="1.7"/></g>
        <circle cx="${f1(wristL.x)}" cy="${f1(wristL.y + 2)}" r="7.4" fill="${C.skinFlat}" stroke="${C.outline}" stroke-width="1.7"/>`,
  },
  p3b: { // 11 anos — Parte 3 (parque)
    top: "#4CAF6A", sleeve: "long", cuff: "#3A8F55", hood: "#3E9A5B", flare: 6,
    pants: { color: "#3D5A80", len: "long" }, shoes: "#FFFFFF", sole: "#4CAF6A",
    detail: ({ sw, top, hemY }) => `
      <path d="M${-sw * .28} ${hemY - 28} Q0 ${hemY - 38} ${sw * .28} ${hemY - 28} L${sw * .24} ${hemY - 6} L${-sw * .24} ${hemY - 6} Z" fill="#3E9A5B" stroke="${C.outline}" stroke-width="2"/>
      <path d="M${-sw * .38} ${top + 3} Q0 ${top + 26} ${sw * .38} ${top + 3} Q0 ${top + 13} ${-sw * .38} ${top + 3} Z" fill="#3E9A5B" stroke="${C.outline}" stroke-width="2"/>
      <path d="M-6 ${top + 12} L-7 ${top + 36} M6 ${top + 12} L7 ${top + 36}" stroke="#fff" stroke-width="2" stroke-linecap="round"/>
      <path d="M${-sw * .38} ${hemY - 4} Q0 ${hemY} ${sw * .38} ${hemY - 4}" stroke="#3A8F55" stroke-width="6" fill="none"/>`,
    front: ({ sw }) => `<g transform="translate(${-sw / 2 - 44} -22)">
        <circle r="22" fill="#fff"/><path d="M-22 0 Q0 -12 22 0 Q0 12 -22 0Z" fill="#E8504A"/>
        <circle r="22" fill="none" stroke="${C.outline}" stroke-width="2"/>
        <path d="M-12 -14 Q-6 -18 0 -18" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none"/></g>`,
  },
  p4: { // 16 anos — Partes 4 e 5 (quarto)
    top: "#3A3D46", sleeve: "long", cuff: "#2A2C33", hood: "#2F3139", flare: 6,
    pants: { color: "#1E1F24", len: "long", stripe: "#4A4C55" }, shoes: "#F2F2F2", sole: "#D0D0D0",
    detail: ({ sw, top, hemY }) => `
      <path d="M${-sw * .3} ${hemY - 32} Q0 ${hemY - 40} ${sw * .3} ${hemY - 32} L${sw * .26} ${hemY - 8} L${-sw * .26} ${hemY - 8} Z" fill="#2F3139" stroke="${C.outline}" stroke-width="2"/>
      <path d="M${-sw * .36} ${top + 3} Q0 ${top + 28} ${sw * .36} ${top + 3} Q0 ${top + 14} ${-sw * .36} ${top + 3} Z" fill="#2F3139" stroke="${C.outline}" stroke-width="2"/>
      <path d="M-7 ${top + 14} L-8 ${top + 46} M7 ${top + 14} L8 ${top + 46}" stroke="${C.teal}" stroke-width="3" stroke-linecap="round"/>
      <circle cx="-8" cy="${top + 48}" r="3" fill="${C.teal}"/><circle cx="8" cy="${top + 48}" r="3" fill="${C.teal}"/>
      <path d="M${-sw * .4} ${hemY - 5} Q0 ${hemY - 1} ${sw * .4} ${hemY - 5}" stroke="#2A2C33" stroke-width="7" fill="none"/>`,
  },
};

const AGES = {
  7:  { torsoH: 64,  legH: 70,  sw: 68, hip: 54, hs: 1.0, arm: [34, 30], W: { thigh: 21, knee: 16, ankle: 12, arm: 15, elbow: 12, wrist: 10.5 } },
  9:  { torsoH: 72,  legH: 86,  sw: 72, hip: 56, hs: 1.0, arm: [38, 34], W: { thigh: 22, knee: 17, ankle: 12.5, arm: 15.5, elbow: 12.5, wrist: 11 } },
  11: { torsoH: 82,  legH: 104, sw: 78, hip: 58, hs: .97, arm: [44, 40], W: { thigh: 23, knee: 18, ankle: 13, arm: 16, elbow: 13, wrist: 11.5 } },
  16: { torsoH: 106, legH: 142, sw: 94, hip: 64, hs: .9, arm: [58, 54], W: { thigh: 27, knee: 20, ankle: 14.5, arm: 18.5, elbow: 15, wrist: 12.5 } },
};

/* ---------- asas negras (só na forma real) ---------- */
function wing(side) {
  const fill = ["#0D0810", "#1A1220", "#2A1C2E"], line = "#000";
  const P = t => [2 * (1 - t) * t * 70 + t * t * 236, 2 * (1 - t) * t * -175 + t * t * -150];
  const feather = (len, w) => `M0 ${f1(-w * .5)} Q${f1(len * .55)} ${f1(-w * .65)} ${f1(len * .86)} ${f1(-w * .2)} L${f1(len * 1.08)} 0 L${f1(len * .84)} ${f1(w * .22)} L${f1(len * .92)} ${f1(w * .42)} Q${f1(len * .5)} ${f1(w * .65)} 0 ${f1(w * .5)} Z`;
  let s = "";
  const n = 10;
  for (let i = n - 1; i >= 0; i--) {
    const t = i / (n - 1), [x, y] = P(t), len = 80 + t * 200, a = 96 - t * 38;
    s += `<path d="${feather(len, 26)}" transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(a)})" fill="${fill[0]}" stroke="${line}" stroke-width="1.7" stroke-linejoin="round"/>
          <path d="M10 0 L${f1(len * .85)} 0" transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(a)})" stroke="#8B0F2A" stroke-width="1.6" opacity=".75"/>`;
  }
  for (let i = n - 1; i >= 0; i--) {
    const t = i / (n - 1), [x, y] = P(t * .97);
    s += `<path d="${feather(46 + t * 90, 30)}" transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(94 - t * 32)})" fill="${fill[1]}" stroke="${line}" stroke-width="2" stroke-linejoin="round"/>`;
  }
  for (let i = 0; i <= 8; i++) { const [x, y] = P(i / 8); s += `<circle cx="${f1(x)}" cy="${f1(y + 14)}" r="13" fill="${fill[2]}" stroke="${line}" stroke-width="2"/>`; }
  const d = "M0 0 Q70 -175 236 -150";
  s += `<path d="${d}" stroke="${line}" stroke-width="36" fill="none" stroke-linecap="round"/>
        <path d="${d}" stroke="${fill[2]}" stroke-width="31" fill="none" stroke-linecap="round"/>
        <path d="M20 -50 Q80 -150 200 -150" stroke="#8B0F2A" stroke-width="4" fill="none" stroke-linecap="round" opacity=".6"/>`;
  return `<g transform="scale(${side} 1)"><g class="flap">${s}</g></g>`;
}

/* ---------- guardiã (anja / forma real) ---------- */
const GTOP = -300;
const guardianArmPts = s => [{ x: s * 32, y: GTOP + 14, w: 17 }, { x: s * 41, y: GTOP + 78, w: 14 }, { x: s * 43, y: GTOP + 136, w: 11.5 }];
function restHand(x, y) { // mão pousada sobre a cabeça
  return `<g transform="translate(${f1(x)} ${f1(y)}) rotate(-12)">
    <path d="M-16 -2 Q-10 -14 6 -13 Q22 -12 28 -2 Q24 6 10 5 Q-6 8 -16 -2 Z" fill="${C.skinFlat}" stroke="${C.outline}" stroke-width="2"/>
    <path d="M8 -12 Q18 -10 24 -4 M0 -13 Q12 -12 18 -6" stroke="${C.outline}" stroke-width="1.2" fill="none" opacity=".5"/></g>`;
}
function guardianArm(demon, pts, s, rest = false, noHand = false) {
  const dress = demon ? "url(#dressDG)" : "url(#dressG)", dl = demon ? "#000" : "#9C93C4", trim = demon ? "#8B0F2A" : "#E8C66A";
  const [S, E, R] = pts;
  const sl = lerp(S, E, .5);
  const ang = Math.atan2(R.y - E.y, R.x - E.x) * 180 / Math.PI;
  return `<path d="${limb(pts)}" fill="url(#skinG)" stroke="${C.outline}" stroke-width="1.7"/>
    <path d="${limb([{ ...S, w: 24 }, { ...sl, w: 26 }])}" fill="${dress}" stroke="${dl}" stroke-width="1.7"/>
    <path d="${limb([{ ...lerp(S, sl, .82), w: 25 }, { ...sl, w: 26 }])}" fill="none" stroke="${trim}" stroke-width="1.8"/>
    ${noHand ? "" : rest ? restHand(R.x, R.y) : hand(R.x, R.y, ang, 7.6, -s)}`;
}

function guardian({ demon = false, reach = false, smileWide = 0, anim = "float" } = {}) {
  const H = demon ? C.demonHair : C.angelHair;
  const top = GTOP, headY = top - 82;
  const L = C.outline;
  const dress = demon ? "url(#dressDG)" : "url(#dressG)", trim = demon ? "#8B0F2A" : "#E8C66A", dl = demon ? "#000" : "#9C93C4";
  const o = [];
  o.push(`<ellipse cx="0" cy="${headY + 60}" rx="220" ry="250" fill="url(#${demon ? "demonAura" : "angelAura"})"/>`);
  // cabelo longo de trás com pontas suaves
  const tips = [];
  for (let i = 0; i <= 8; i++) tips.push([80 - i * 20, i % 2 ? 226 : 252]);
  let back = `M-70 0 C-80 -64 -36 -88 0 -86 C36 -88 80 -64 70 0 C82 80 92 160 80 236`;
  for (let i = 0; i < tips.length - 1; i++) {
    const [x] = tips[i], nx = tips[i + 1];
    back += ` Q${(x + nx[0]) / 2} ${i % 2 ? 244 : 236} ${nx[0]} ${nx[1]}`;
  }
  back += ` C-92 160 -82 80 -70 0 Z`;
  o.push(`<g transform="translate(0 ${headY})"><g class="longHair">
    <path d="${back}" fill="${H.grad}" stroke="${H.line}" stroke-width="2" stroke-linejoin="round"/>
    <path d="M-54 60 C-60 120 -58 180 -52 230 M54 60 C60 120 58 180 52 230 M-30 110 C-34 170 -30 210 -26 236 M30 110 C34 170 30 210 26 236 M0 120 C2 170 0 210 2 240" stroke="${H.shade}" stroke-width="1.8" fill="none"/>
  </g></g>`);
  // saia
  o.push(`<path d="M-25 -232 L25 -232 Q62 -120 98 -4 Q0 10 -98 -4 Q-62 -120 -25 -232 Z" fill="${dress}" stroke="${dl}" stroke-width="2" stroke-linejoin="round"/>`);
  o.push(`<path d="M-12 -220 Q-30 -110 -46 -2 M12 -220 Q28 -110 44 0 M0 -222 Q-2 -110 -2 4" stroke="${demon ? "#2A1C2E" : "#D3CCE8"}" stroke-width="1.8" fill="none"/>`);
  o.push(`<path d="M-98 -4 Q0 10 98 -4" stroke="${trim}" stroke-width="5" fill="none"/>`);
  o.push(`<path d="M-30 0 Q-30 -10 -18 -10 Q-8 -10 -6 2 Z M30 0 Q30 -10 18 -10 Q8 -10 6 2 Z" fill="${demon ? "#2A1C2E" : "#F1EEFA"}" stroke="${dl}" stroke-width="2"/>`);
  // braços
  if (reach) o.push(guardianArm(demon, guardianArmPts(-1), -1));
  // pescoço + corpete (ombros estreitos, cintura marcada)
  o.push(`<path d="${limb([{ x: 0, y: top - 24, w: 12 }, { x: 0, y: top + 4, w: 13.5 }])}" fill="url(#skinG)" stroke="${L}" stroke-width="1.7"/><path d="M-6 ${top - 14} Q0 ${top - 8} 6 ${top - 14}" stroke="${C.skinShade}" stroke-width="5" fill="none" stroke-linecap="round"/>`);
  o.push(`<path d="M-9 ${top} Q0 ${top + 9} 9 ${top} L27 ${top + 3} Q37 ${top + 5} 37 ${top + 16} L33 ${top + 46} Q30 ${top + 62} 25 -228 L-25 -228 Q-30 ${top + 62} -33 ${top + 46} L-37 ${top + 16} Q-37 ${top + 5} -27 ${top + 3} Z" fill="${dress}" stroke="${dl}" stroke-width="2" stroke-linejoin="round"/>`);
  o.push(`<path d="M-9 ${top} Q0 ${top + 12} 9 ${top}" fill="none" stroke="${trim}" stroke-width="4"/>`);
  o.push(`<path d="M-27 -230 Q0 -222 27 -230" stroke="${trim}" stroke-width="7" fill="none"/>`);
  o.push(`<path d="M0 -232 l7 5 -7 5 -7 -5z" fill="${trim}" stroke="${dl}" stroke-width="1.4"/>`);
  if (!reach) { // mãos juntas na frente da cintura
    for (const s of [-1, 1]) o.push(guardianArm(demon, [{ x: s * 32, y: top + 14, w: 17 }, { x: s * 46, y: top + 72, w: 14 }, { x: s * 9, y: -214, w: 11.5 }], s, false, true));
    o.push(`<g transform="translate(0 -210)">
      <ellipse cx="-5" cy="0" rx="10" ry="8.5" fill="${C.skinFlat}" stroke="${L}" stroke-width="2"/>
      <ellipse cx="5" cy="-2" rx="10" ry="8.5" fill="${C.skinFlat}" stroke="${L}" stroke-width="2"/>
      <path d="M1 -6 L9 -6 M2 -1 L10 -1 M3 4 L10 4" stroke="${L}" stroke-width="1.1" opacity=".5"/></g>`);
  }
  o.push(`<g transform="translate(0 ${headY})"><g class="headSway" style="--d:-1s">${girlHead(demon, smileWide)}</g></g>`);
  return `<g class="${anim}">${o.join("\n")}</g>`;
}

function girlHead(demon, smileWide) {
  const H = demon ? C.demonHair : C.angelHair;
  const L = C.outline;
  const face = FACE_GIRL;
  // franja repartida ao meio — mesma geometria na anja e na forma real
  const bangs = [
    [-66, -36, -42, -62, -58, 26, -8], [66, -36, 42, -62, 58, 26, 8],
    [-48, -62, -18, -76, -42, 8, -10], [48, -62, 18, -76, 42, 8, 10],
    [-26, -74, 2, -80, -18, -2, -10], [26, -74, -2, -80, 18, -2, 10],
  ];
  const side = [[-68, -24, -50, -40, -60, 132, -10], [68, -24, 50, -40, 60, 132, 10]];
  const shadow = bangs.map(a => lock(...a).fill).join(" ");
  const mouth = demon
    ? `<path d="M${-14 - smileWide} 30 Q0 ${48 + smileWide * .4} ${14 + smileWide} 30 Q0 ${38 + smileWide * .2} ${-14 - smileWide} 30 Z" fill="#3A0008" stroke="#000" stroke-width="2"/>
       <path d="M${-8 - smileWide * .4} 32 l3 7 3 -6.5 Z M${8 + smileWide * .4} 32 l-3 7 -3 -6.5 Z" fill="#fff"/>`
    : `<path d="M-9 34 Q0 41 9 34" stroke="${L}" stroke-width="1.8" fill="none" stroke-linecap="round"/>
       <path d="M-4 37.5 Q0 39.5 4 37.5" stroke="#E07A8A" stroke-width="2" fill="none" stroke-linecap="round"/>`;
  return `
    ${demon ? `<path d="M-40 -66 Q-58 -102 -44 -126 Q-46 -98 -26 -76 Z M40 -66 Q58 -102 44 -126 Q46 -98 26 -76 Z" fill="#1A0A12" stroke="#000" stroke-width="1.7" stroke-linejoin="round"/>` : ""}
    <ellipse cx="-55" cy="12" rx="8" ry="11" fill="url(#skinG)" stroke="${L}" stroke-width="1.7"/>
    <ellipse cx="55" cy="12" rx="8" ry="11" fill="url(#skinG)" stroke="${L}" stroke-width="1.7"/>
    <path d="${face}" fill="url(#skinG)" stroke="${L}" stroke-width="2"/>
    <g clip-path="url(#faceGirl)"><path d="${shadow}" transform="translate(2 9)" fill="${C.skinShade}"/></g>
    ${demon ? `<path d="M-38 30 Q-24 36 -12 30 M12 30 Q24 36 38 30" stroke="#5A0A2A" stroke-width="1.8" fill="none" opacity=".8"/>`
            : `<ellipse cx="-35" cy="33" rx="10" ry="5" fill="#FFA3B5" opacity=".55"/><ellipse cx="35" cy="33" rx="10" ry="5" fill="#FFA3B5" opacity=".55"/>`}
    <g ${demon ? 'class="eyeGlow"' : ""}>${eye(-24, 14, demon ? "demon" : "angel", -1)}${eye(24, 14, demon ? "demon" : "angel", 1)}</g>
    <path d="M-1 31 Q0 33 1.5 31" stroke="#C98A7A" stroke-width="1.8" fill="none" stroke-linecap="round"/>
    <g transform="translate(0 8)">${mouth}</g>
    <g class="hairSway">${locks(side, H)}</g>
    <g class="hairSway">${locks(bangs, H)}</g>
    ${shine(H, -58, 48)}
    <g fill="none" stroke="${demon ? "#2A0A12" : "#8C82B5"}" stroke-width="2.8" stroke-linecap="round">
      <path d="${demon ? "M-34 -10 Q-24 -14 -13 -7" : "M-34 -14 Q-24 -20 -12 -18"}"/><path d="${demon ? "M34 -10 Q24 -14 13 -7" : "M34 -14 Q24 -20 12 -18"}"/>
    </g>
    ${demon
      ? `<g transform="translate(0 -106) rotate(-8)" fill="none" stroke-width="5" stroke-linecap="round" filter="url(#redGlow)">
           <path d="M-44 0 A44 10 0 0 1 -6 -10" stroke="#5A0010"/><path d="M6 -10 A44 10 0 0 1 40 -4" stroke="#5A0010"/>
           <path d="M44 2 A44 10 0 0 1 -30 8" stroke="#5A0010"/></g>`
      : `<g class="halo"><ellipse cx="0" cy="-106" rx="44" ry="10" fill="none" stroke="#FFE08A" stroke-width="5" filter="url(#glow)"/></g>`}
    <g transform="translate(-50 -34) rotate(-30)">
      <path d="M0 0 Q8 -18 0 -36 Q-8 -18 0 0Z" fill="${demon ? "#0D0810" : "#fff"}" stroke="${demon ? "#8B0F2A" : "#A79FCB"}" stroke-width="1.8"/>
      <path d="M0 0 L0 -32" stroke="${demon ? "#8B0F2A" : "#C9B6E6"}" stroke-width="1.2"/></g>`;
}

/* ---------- mão da guardiã ---------- */
function ghostHand() {
  const finger = (len, w) => `M${-w / 2} 6 L${-w * .4} ${-len + w * .42} Q${-w * .4} ${-len} 0 ${-len} Q${w * .4} ${-len} ${w * .4} ${-len + w * .42} L${w / 2} 6 Z`;
  const fingers = [[-26, -106, -11, 112, 18], [-8, -110, -3, 128, 19], [10, -108, 5, 118, 18], [26, -100, 14, 92, 15]];
  const F = fingers.map(([x, y, a, len, w]) => `<path transform="translate(${x} ${y}) rotate(${a})" d="${finger(len, w)}"/>`).join("");
  const thumb = `<path transform="translate(-30 -44) rotate(-52)" d="${finger(74, 21)}"/>`;
  const palm = `<path d="M-30 34 C-42 -20 -44 -92 -36 -122 L36 -124 C44 -92 42 -24 30 34 Z"/>`;
  const arm = `<path d="M-30 30 L-36 120 L36 120 L30 30 Z"/>`;
  const nails = fingers.map(([x, y, a, len, w]) =>
    `<rect transform="translate(${x} ${y}) rotate(${a})" x="${-w / 2 + 4}" y="${-len + 3}" width="${w - 8}" height="${f1(w * .9)}" rx="${(w - 8) / 2}" fill="#fff" opacity=".35"/>`).join("");
  return `
    <defs>
      <linearGradient id="armFadeG" x1="0" y1="0" x2="0" y2="1"><stop offset=".64" stop-color="#fff"/><stop offset=".84" stop-color="#000"/></linearGradient>
      <mask id="armFade" maskUnits="userSpaceOnUse" x="-200" y="-300" width="400" height="480"><rect x="-200" y="-300" width="400" height="480" fill="url(#armFadeG)"/></mask>
    </defs>
    <g mask="url(#armFade)"><g filter="url(#ghostHand)" fill="#E9FBFF">${arm}${palm}${F}${thumb}</g></g>
    ${nails}
    <g stroke="#CFF6FF" stroke-width="1.2" opacity=".4" fill="none">
      <path d="M-30 -146 q4 -2 8 0 M-10 -160 q4 -2 8 0 M10 -156 q4 -2 8 0 M29 -140 q4 -2 7 0"/><path d="M-24 -56 Q0 -36 24 -66"/>
    </g>
    <ellipse cx="13" cy="-136" rx="11" ry="3" transform="rotate(5 13 -136)" fill="none" stroke="#1A0F1F" stroke-width="1.6"/>
    <path d="M22 -136 C60 -150 96 -110 86 -50 S120 70 210 120" stroke="#1A0F1F" stroke-width="3.5" fill="none" opacity=".3" filter="url(#glow)"/>
    <path class="thread" d="M22 -136 C60 -150 96 -110 86 -50 S120 70 210 120" stroke="url(#threadG)" stroke-width="1.4" fill="none"/>`;
}

/* ---------- layout ---------- */
function label(x, y, title, sub) {
  return `<g transform="translate(${x} ${y})" text-anchor="middle" font-family="Trebuchet MS, Segoe UI, sans-serif">
    <rect x="-150" y="-30" width="300" height="74" rx="18" fill="#000" opacity=".35"/>
    <text y="0" font-size="30" font-weight="700" fill="#FFF4EC">${title}</text>
    <text y="30" font-size="21" fill="#E8D9FF">${sub}</text></g>`;
}
const floorShadow = (x, y, w) => `<ellipse cx="${x}" cy="${y}" rx="${w}" ry="${f1(w * .16)}" fill="#000" opacity=".3"/>`;
const sparkles = (n, x0, y0, w, h, color) => Array.from({ length: n }, (_, i) =>
  `<circle class="twinkle" style="--d:${f1(-(i * .37) % 2.4)}s" cx="${x0 + (i * 97) % w}" cy="${y0 + (i * 151) % h}" r="${2 + (i % 3)}" fill="${color}" opacity="${f1(.35 + (i % 5) * .12)}"/>`).join("");

/* =========================================================
   IMAGEM 1 — Protagonista
   ========================================================= */
function imgProtagonista() {
  const k = 1.42;
  const put = (x, y, svg, d) => `${floorShadow(x, y, 66 * k)}<g transform="translate(${x} ${y}) scale(${k})" style="--d:${d}s;--bd:${f1(d * 1.3)}s">${svg}</g>`;
  return `${defs()}
  <defs><linearGradient id="bgV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A2F55"/><stop offset=".5" stop-color="#2A2540"/><stop offset="1" stop-color="#181624"/></linearGradient></defs>
  <rect width="1080" height="1920" fill="url(#bgV)"/>
  <g stroke="#fff" opacity=".05">${Array.from({ length: 28 }, (_, i) => `<path d="M0 ${i * 70} H1080"/>`).join("")}${Array.from({ length: 16 }, (_, i) => `<path d="M${i * 70} 0 V1920"/>`).join("")}</g>
  <text x="540" y="92" text-anchor="middle" font-family="Trebuchet MS, sans-serif" font-size="46" font-weight="700" fill="#FFF4EC" letter-spacing="4">A GUARDIÃ</text>
  <text x="540" y="138" text-anchor="middle" font-family="Trebuchet MS, sans-serif" font-size="26" fill="#C9B6E6" letter-spacing="3">PROTAGONISTA · FOLHA DE PERSONAGEM</text>

  ${put(190, 880, boy({ ...AGES[7], outfit: OUTFITS.p1, head: { eyes: "kid", brows: "happy", mouth: "open" } }), 0)}
  ${put(540, 880, boy({ ...AGES[9], outfit: OUTFITS.p2, head: { eyes: "kid", brows: "neutral", mouth: "smile", grow: 2 } }), -.8)}
  ${put(890, 880, boy({ ...AGES[11], outfit: OUTFITS.p3a, head: { eyes: "kid", brows: "neutral", mouth: "neutral", grow: 4 } }), -1.6)}
  ${label(190, 950, "7 anos", "Parte 1 · rua")}
  ${label(540, 950, "9 anos", "Parte 2 · chuva")}
  ${label(890, 950, "11 anos", "Parte 3 · escola")}

  ${put(300, 1690, boy({ ...AGES[11], outfit: OUTFITS.p3b, head: { eyes: "kid", brows: "surprised", mouth: "o", grow: 4 } }), -2.2)}
  ${put(760, 1690, boy({ ...AGES[16], outfit: OUTFITS.p4, head: { eyes: "teen", brows: "sad", mouth: "sad", grow: 9, blush: .25 } }), -2.9)}
  ${label(300, 1760, "11 anos", "Parte 3 · parque")}
  ${label(760, 1760, "16 anos", "Partes 4–5 · quarto")}

  <g font-family="Trebuchet MS, sans-serif" font-size="20" fill="#E8D9FF">
    <circle cx="352" cy="1866" r="12" fill="${C.teal}"/><text x="374" y="1873">pulseira teal = assinatura</text>
  </g>`;
}

/* =========================================================
   IMAGEM 2 — A Guardiã
   ========================================================= */
function imgGuardia() {
  return `${defs()}
  <defs><linearGradient id="bg2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14121F"/><stop offset=".55" stop-color="#231B33"/><stop offset="1" stop-color="#0B0910"/></linearGradient></defs>
  <rect width="1080" height="1920" fill="url(#bg2)"/>
  <text x="540" y="92" text-anchor="middle" font-family="Trebuchet MS, sans-serif" font-size="46" font-weight="700" fill="#FFF4EC" letter-spacing="4">A GUARDIÃ</text>
  <text x="540" y="138" text-anchor="middle" font-family="Trebuchet MS, sans-serif" font-size="26" fill="#C9B6E6" letter-spacing="3">A MÃO · A ANJA · A VERDADE</text>
  <g filter="url(#warp)" opacity=".5"><g stroke="#7FD8F0" stroke-width="1.2" opacity=".35">
    ${Array.from({ length: 16 }, (_, i) => `<path d="M140 ${240 + i * 46} H940"/>`).join("")}
    ${Array.from({ length: 18 }, (_, i) => `<path d="M${140 + i * 47} 240 V960"/>`).join("")}
  </g></g>
  <ellipse cx="540" cy="560" rx="380" ry="380" fill="url(#handAura)"/>
  <g fill="none" stroke="#CFF6FF" opacity=".18"><ellipse cx="520" cy="540" rx="260" ry="240" stroke-width="2"/><ellipse cx="520" cy="540" rx="320" ry="300" stroke-width="1.4"/></g>
  <g transform="translate(500 840) rotate(-12) scale(2.4)"><g class="handFloat">${ghostHand()}</g></g>
  ${sparkles(22, 180, 250, 700, 700, "#DDF9FF")}
  ${label(540, 1035, "A mão", "translúcida · contorno brilhante · fio escuro")}

  <g transform="translate(290 1800) scale(1.12)">${guardian({ demon: false })}</g>
  <g transform="translate(790 1800) scale(1.12)">${guardian({ demon: true, smileWide: 8 })}</g>
  <path d="M540 1240 L540 1820" stroke="#fff" stroke-width="2" stroke-dasharray="6 10" opacity=".25"/>
  ${label(290, 1855, "A anja", "o que o menino vê")}
  ${label(790, 1855, "A forma real", "só o espectador vê")}`;
}

/* =========================================================
   IMAGEM 3 — Cena-chave (Parte 5)
   ========================================================= */
function imgCena() {
  const B = AGES[16];
  const boyX = 640, boyBase = 1610, kB = 2.05;
  const angX = 365, angBase = 1520, kA = 2.05;
  const boyHeadY = (-B.legH - B.torsoH) - 84 * B.hs;
  const headTop = { x: boyX - 10, y: boyBase + (boyHeadY - 84 * B.hs) * kB };
  const toA = p => ({ x: (p.x - angX) / kA, y: (p.y - angBase) / kA });
  const hT = toA({ x: headTop.x - 18, y: headTop.y + 2 });
  const reachPts = [{ x: 32, y: GTOP + 14, w: 17 }, { x: 62, y: GTOP + 62, w: 14 }, { x: f1(hT.x - 6), y: f1(hT.y + 2), w: 11.5 }];
  return `${defs()}
  <defs>
    <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#151A33"/><stop offset="1" stop-color="#232A4A"/></linearGradient>
    <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#262A40"/><stop offset="1" stop-color="#14151F"/></linearGradient>
    <linearGradient id="beam" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#AFC6FF" stop-opacity=".35"/><stop offset="1" stop-color="#AFC6FF" stop-opacity="0"/></linearGradient>
    <radialGradient id="warm" cx=".35" cy=".45" r=".6"><stop offset="0" stop-color="#FFE9B0" stop-opacity=".4"/><stop offset="1" stop-color="#FFE9B0" stop-opacity="0"/></radialGradient>
    <radialGradient id="vignette" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient>
  </defs>
  <rect width="1080" height="1920" fill="url(#wall)"/>
  <g transform="translate(800 330)">
    <rect x="-150" y="-170" width="300" height="400" rx="6" fill="#0E1330" stroke="#3A426A" stroke-width="14"/>
    <circle cx="50" cy="-70" r="48" fill="#F2F4FF"/><circle cx="72" cy="-84" r="46" fill="#0E1330"/>
    <path d="M0 -170 V230 M-150 30 H150" stroke="#3A426A" stroke-width="10"/>
    <path d="M-170 -190 Q-150 40 -190 260 L-140 260 Q-120 40 -140 -190 Z" fill="#3C3566"/>
    <path d="M170 -190 Q150 40 190 260 L140 260 Q120 40 140 -190 Z" fill="#3C3566"/>
  </g>
  <rect x="90" y="300" width="170" height="230" rx="4" fill="#2E3560" stroke="#47507F" stroke-width="5" transform="rotate(-3 175 415)"/>
  <rect x="300" y="250" width="130" height="170" rx="4" fill="#3A2F55" stroke="#4F4475" stroke-width="5" transform="rotate(4 365 335)"/>
  <rect width="1080" height="1920" fill="url(#warm)"/>

  <!-- SOMBRA NA PAREDE: a forma real (chifres) -->
  <g transform="translate(190 1450) skewX(-8) scale(2.25)" opacity=".72" fill="#05030A">
    <ellipse cx="0" cy="-385" rx="74" ry="74"/>
    <path d="M-40 -448 Q-60 -486 -44 -512 Q-46 -482 -26 -458 Z M40 -448 Q60 -486 44 -512 Q46 -482 26 -458 Z"/>
    <path d="M-16 -320 L16 -320 L18 -290 L-18 -290 Z"/>
    <path d="M-70 -350 C-90 -200 -100 -100 -100 -4 L100 -4 C100 -100 90 -200 70 -350 Z"/>
  </g>

  <rect y="1450" width="1080" height="470" fill="url(#floor)"/>
  <g transform="translate(0 1330)">
    <rect x="-40" y="40" width="420" height="140" rx="16" fill="#2B3B5C" stroke="#1A2238" stroke-width="6"/>
    <path d="M-40 60 Q170 10 380 60 L380 120 Q170 90 -40 130 Z" fill="${C.teal}" opacity=".55"/>
    <rect x="-40" y="-120" width="40" height="300" rx="8" fill="#1E2740"/>
    <ellipse cx="80" cy="40" rx="70" ry="26" fill="#DDE4F5"/>
  </g>
  <path d="M650 160 L950 160 L760 1920 L120 1920 Z" fill="url(#beam)"/>

  <g transform="translate(${angX} ${angBase}) scale(${kA})">${guardian({ demon: false, reach: true, anim: "breathe" })}</g>
  ${floorShadow(boyX, boyBase, 120)}
  <g transform="translate(${boyX} ${boyBase}) scale(${kB})" style="--d:-1.2s">${boy({ ...B, outfit: OUTFITS.p4, head: { eyes: "closed", brows: "happy", mouth: "smile", grow: 9, blush: .7 } })}</g>
  <g transform="translate(${angX} ${angBase}) scale(${kA})">${guardianArm(false, reachPts, 1, true)}</g>

  ${sparkles(40, 120, 520, 860, 900, "#FFF3C4")}
  <rect width="1080" height="1920" fill="url(#vignette)"/>`;
}

