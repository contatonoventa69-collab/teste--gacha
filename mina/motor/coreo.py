"""Mina V3 — ferramentas de COREOGRAFIA de luta (sobre motor/boneco.py e motor/acoes.py).

Pesquisa aplicada (fontes no histórico do projeto):
  * ação → reação: cada golpe tem uma resposta legível (bloqueio, esquiva, impacto), nunca dois golpes ‘no vazio’;
  * combos por MOMENTO: o giro de um golpe carrega o próximo (jab → direto → gancho; corte descendente → ascendente);
  * separação/compensação: um passo antes ou depois do golpe dá peso; o corpo torce (giro) e inclina;
  * esquivas clássicas: slip, pêndulo (snap back), abaixar (duck) e contra-atacar;
  * impacto: hit-stop de 2–4 quadros, follow-through e recuperação mais longa que o golpe;
  * espada: arcos limpos (sem ‘dente’), smear só no trecho rápido, lâmina nunca de ponta para a câmera no auge,
    aparar = 4–8 quadros, cruzar lâminas com faíscas no ponto exato de contato.
"""
import math
from . import boneco as BN, esqueleto as E, acoes as AC
from .nucleo import seg, clamp

# ------------------------------------------------------------------ pés no chão (plantados de verdade)
BOLA = (38.0, 47.0)          # ponta do pé (bola) em relação ao tornozelo, com o pé chato
def _ext(pe):
    """quanto o tornozelo sobe quando o calcanhar levanta girando na bola do pé."""
    a = math.radians(max(0.0, pe))
    return BOLA[1]*math.cos(a) + BOLA[0]*math.sin(a) - BOLA[1]

def _tornozelo(p):
    L1, L2 = BN.L_PERNA
    a = math.radians(p.get("fle", 0)); b = math.radians(p.get("fle", 0) - p.get("dobra", 0))
    c = math.cos(math.radians(p.get("lev", 0)))
    return (L1*math.sin(a) + L2*math.sin(b)), (L1*math.cos(a) + L2*math.cos(b))*c

def _ik_perna(z, y):
    L1, L2 = BN.L_PERNA
    d = min(math.hypot(z, y), (L1 + L2)*.999)
    dobra = math.degrees(math.acos(max(-1, min(1, (d*d - L1*L1 - L2*L2)/(2*L1*L2)))))
    phi = math.degrees(math.atan2(z, y))
    beta = math.degrees(math.acos(max(-1, min(1, (L1*L1 + d*d - L2*L2)/(2*L1*d)))))
    return phi + beta, dobra

def assentar(pose):
    """quadril na altura certa e os DOIS pés plantados no chão (o que não está levantado num passo).
    Pé com calcanhar alto (pe > 0) gira na bola do pé: a ponta continua no chão."""
    L = sum(BN.L_PERNA)
    pose = dict(pose)
    pernas = {k: dict(pose.get(k, {})) for k in ("pd", "pe")}
    no_ar = pose.get("pulo", 0) > 0
    alt = {k: _tornozelo(v)[1] + _ext(v.get("pe", 0)) for k, v in pernas.items() if v.get("livre", 0) < .5}
    H = max(alt.values()) if alt else 200.0                                        # altura do quadril pelo pé de apoio
    av = pose.get("avanco", 0.0)                                 # quadril avança/recua sobre os pés plantados (peso)
    if not no_ar:
        for k, v in pernas.items():                              # alcance dos pés plantados limita a altura
            if v.get("solta", 0) > .05 or v.get("livre", 0) >= .5: continue
            z = _tornozelo(v)[0] - av
            H = min(H, math.sqrt(max(1.0, (L*.995)**2 - z*z)) + _ext(v.get("pe", 0)))
        for k, v in pernas.items():
            if v.get("solta", 0) > .05 or v.get("livre", 0) >= .5: continue
            z = _tornozelo(v)[0] - av
            fle, dobra = _ik_perna(z, H - _ext(v.get("pe", 0)))
            v["fle"], v["dobra"], v["lev"] = fle, dobra, 0
            pose[k] = v
    pose["dy"] = L - H - pose.get("pulo", 0.0)
    return pose

# ------------------------------------------------------------------ PISADA: pés que andam de verdade
class Pisada:
    """Cada pé tem lugar próprio no chão (em unidades locais ao longo da direção em que o personagem olha).
    Quando a pose ou o corpo pedem o pé noutro lugar, ele LEVANTA (calcanhar descola), faz um arco com o joelho
    subindo e PISA (calcanhar primeiro). Com 'ginga', os pés ficam trocando de lugar em ritmo (gingado de luta).
    fn(t) -> (pose_crua, raiz) ; raiz = deslocamento do personagem para a frente (unidades locais).
    Simulação determinística com passo fixo a partir de t=0 (mesmo resultado em qualquer processo)."""
    def __init__(self, fn, ginga=None, limiar=14.0, dt=1/120):
        self.fn, self.ginga, self.lim, self.dt = fn, ginga or (lambda t: (0.0, 1.0)), limiar, dt
        self.hist = []           # [(t, {perna: (w, passo)})]
        self.base_min = 64.0
        self.est = None
    def _desejo(self, t, pose, raiz):
        amp, freq = self.ginga(t)
        out = {}
        for i, k in enumerate(("pd", "pe")):
            z = _tornozelo(pose.get(k, {}))[0]
            # gingado de lutador: os dois pés vão juntos (o da frente sai, o de trás acompanha) — a base nunca fecha
            z += amp*math.sin(2*math.pi*freq*t - (.9 if k == "pd" else 0.0))
            out[k] = raiz + z
        livre = any(pose.get(k, {}).get("livre", 0) > .3 for k in ("pd", "pe"))
        if not livre and out["pe"] - out["pd"] < self.base_min:      # pé de trás nunca passa o da frente
            m = (out["pe"] + out["pd"])/2; out["pe"] = m + self.base_min/2; out["pd"] = m - self.base_min/2
        return out
    def _sim_ate(self, t):
        while not self.hist or self.hist[-1][0] < t:
            tt = len(self.hist)*self.dt
            pose, raiz = self.fn(tt); des = self._desejo(tt, pose, raiz)
            if self.est is None: self.est = {k: [des[k], None] for k in des}
            ar = pose.get("pulo", 0) > 30
            for k in ("pd", "pe"):
                w, ps = self.est[k]
                if ps and tt >= ps[0] + ps[1]: self.est[k] = [ps[3], None]; w, ps = self.est[k]
                if ar or pose.get(k, {}).get("livre", 0) > .3: self.est[k] = [des[k], None]; continue
                outro = self.est["pe" if k == "pd" else "pd"][1]
                err = des[k] - w
                if ps is None and abs(err) > self.lim and (outro is None or abs(err) > 45 or tt - outro[0] > outro[1]*.55):
                    b = des[k] + math.copysign(min(8.0, abs(err)*.15), err)
                    w2 = self.est["pe" if k == "pd" else "pd"][0]
                    if not ar and not any(pose.get(q, {}).get("livre", 0) > .3 for q in ("pd", "pe")):
                        b = min(b, w2 - self.base_min*.8) if k == "pd" else max(b, w2 + self.base_min*.8)
                    dur = clamp(.11 + abs(err)/1100, .11, .24); h = 10 + min(34, abs(err)*.3)
                    self.est[k] = [w, (tt, dur, w, b, h)]
            self.hist.append((tt, {k: tuple(v) for k, v in self.est.items()}))
    def __call__(self, t):
        t = max(0.0, t)
        self._sim_ate(t)
        i = min(len(self.hist) - 1, int(t/self.dt))
        pose, raiz = self.fn(t)
        if pose.get("pulo", 0) > 30: return assentar(pose)
        pes = {}
        for k, (w, ps) in self.hist[i][1].items():
            if ps:
                t0, dur, a, b, h = ps; u = clamp((t - t0)/dur)
                z = a + (b - a)*(u*u*(3 - 2*u)); lift = h*math.sin(math.pi*u)
                pe_ = 30*math.sin(math.pi*min(1, u*2.2)) - 14*math.sin(math.pi*clamp((u - .7)/.3))     # descola / calcanhar pisa
                pes[k] = (z - raiz, lift, pe_, True)
            else:
                pes[k] = (w - raiz, 0.0, None, False)
        return assentar_pes(pose, pes)

def assentar_pes(pose, pes):
    """como assentar, mas com o lugar de cada pé dado (z relativo à raiz, altura do pé, ângulo, se está no passo).
    Perna com 'livre' (0..1) = chute/joelhada: segue a pose crua e não sustenta o corpo."""
    L = sum(BN.L_PERNA)
    pose = dict(pose)
    pernas = {k: dict(pose.get(k, {})) for k in ("pd", "pe")}
    cruas = {k: dict(v) for k, v in pernas.items()}
    livre = {k: clamp(v.get("livre", 0.0)) for k, v in pernas.items()}
    av = pose.get("avanco", 0.0)
    apoio = [v for k, v in pernas.items() if livre[k] < .5] or list(pernas.values())
    H = max(_tornozelo(v)[1] + _ext(v.get("pe", 0)) for v in apoio)
    Hmin = .8*min(H, L*.97)                                   # o quadril nunca desaba: o pé longe demais escorrega
    zmax = math.sqrt(max(1.0, (L*.99)**2 - Hmin**2))
    pes = {k: (av + max(-zmax, min(zmax, z - av)), lift, pe_, passo) for k, (z, lift, pe_, passo) in pes.items()}
    for k, v in pernas.items():
        if livre[k] >= .5: continue
        z, lift, pe_, passo = pes[k]
        ang = v.get("pe", 0) if pe_ is None else pe_
        zr = z - av
        H = min(H, math.sqrt(max(1.0, (L*.995)**2 - zr*zr)) + _ext(ang) + (lift if not passo else 0))
    passando = sum(math.sin(math.pi*min(1, pes[k][1]/max(1, 44))) for k in pes if pes[k][3])
    H -= 4*passando                                           # o quadril desce um pouco ao transferir o peso
    for k, v in pernas.items():
        z, lift, pe_, passo = pes[k]
        ang = v.get("pe", 0) if pe_ is None else pe_
        fle, dobra = _ik_perna(z - av, H - lift - _ext(max(0, ang) if not passo else 0))
        w = livre[k]; c = cruas[k]
        v["fle"] = fle + (c.get("fle", 0) - fle)*w; v["dobra"] = dobra + (c.get("dobra", 0) - dobra)*w; v["lev"] = c.get("lev", 0)*w
        if passo: v["pe"] = ang; v["solta"] = 1 if lift > 3 else 0
        if w > .3: v["solta"] = 1
        pose[k] = v
    pose["dy"] = L - H - pose.get("pulo", 0.0)
    return pose

# ------------------------------------------------------------------ pernas NEUTRAS (estilo aprovado)
def neutras(p, k=1.0):
    """pés perto, debaixo do corpo, joelhos quase retos. Golpes só abrem um pouco a base; chute e salto não mudam."""
    p = dict(p)
    if p.get("pulo", 0) > 30 or k <= 0: return p
    for c in ("pd", "pe"):
        v = dict(p.get(c, {}))
        if v.get("livre", 0) > .3: continue
        f = 1 - .62*k
        v["fle"] = v.get("fle", 0)*f; v["dobra"] = min(v.get("dobra", 0)*(1 - .6*k), 34 + 200*(1 - k)); v["pe"] = v.get("pe", 0)*f
        p[c] = v
    p["avanco"] = p.get("avanco", 0)*(1 - .6*k)
    return p

# ------------------------------------------------------------------ MOLAS: movimento secundário (follow-through / overlap)
class Molas:
    """Cada canal escolhido da pose segue o seu alvo por uma mola amortecida (frequência f em Hz, amortecimento z).
    Resultado: atraso + passa do ponto + volta (overlap e follow-through). Canal 'cabelo' extra = quanto o cabelo
    balança (segue a rotação da cabeça com mola mais mole). Determinístico (passo fixo desde t=0)."""
    def __init__(self, fn, canais, cabelo=(2.2, .25, 1.6), dt=1/120):
        self.fn, self.can, self.cab, self.dt = fn, canais, cabelo, dt
        self.hist = []; self.est = None
    def _alvos(self, p):
        a = {c: p.get(c, 0.0) for c in self.can}
        a["_cab"] = p.get("cab_inc", 0.0) + p.get("inc", 0.0) + .3*p.get("giro", 0.0)
        return a
    def _sim(self, t):
        while not self.hist or self.hist[-1][0] < t:
            tt = len(self.hist)*self.dt; alvo = self._alvos(self.fn(tt))
            if self.est is None: self.est = {c: [v, 0.0] for c, v in alvo.items()}
            for c, v in alvo.items():
                f, z = (self.can[c] if c in self.can else self.cab[:2])
                w = 2*math.pi*f; x, vel = self.est[c]
                vel += (w*w*(v - x) - 2*z*w*vel)*self.dt; x += vel*self.dt
                self.est[c] = [x, vel]
            self.hist.append((tt, {c: (x, v) for c, (x, v) in self.est.items()}, alvo))
    def __call__(self, t, pose):
        t = max(0.0, t); self._sim(t)
        _, st, alvo = self.hist[min(len(self.hist) - 1, int(t/self.dt))]
        pose = dict(pose)
        for c in self.can: pose[c] = pose.get(c, 0.0) + (st[c][0] - alvo[c])
        pose["cabelo"] = max(-12, min(12, (st["_cab"][0] - alvo["_cab"])*self.cab[2]))
        return pose

# ------------------------------------------------------------------ IK por busca (sem dependências)
_CACHE = {}
def ik(lado, alvo, pose_corpo=None, base=None, cotovelo=None, est_max=.6, mao="punho"):
    """ângulos do braço (lev, fle, dobra, tor, est) para o punho chegar em ‘alvo’ (x, y, z no espaço do corpo,
    já com giro/inc da pose_corpo). ‘base’ = pose de partida (arcos naturais); ‘cotovelo’ = ponto sugerido."""
    pc = pose_corpo or {}
    chave = (lado, tuple(round(v, 1) for v in alvo), repr(sorted((k, v) for k, v in pc.items() if not isinstance(v, dict))),
             repr(base), repr(cotovelo), est_max)
    if chave in _CACHE: return dict(_CACHE[chave], mao=mao)
    nome = "d" if lado < 0 else "e"
    x = dict(lev=10, fle=40, dobra=90, tor=30, est=0.0)
    if base: x.update({k: v for k, v in base.items() if k in x})
    def custo(q):
        p = dict(pc); p[nome] = q
        _, (S, El, W, v, b) = BN._cadeia_braco(p, nome, lado)
        c = (W[0]-alvo[0])**2 + (W[1]-alvo[1])**2 + (W[2]-alvo[2])**2
        c += 900*q["est"]**2 + (1e6 if q["est"] > est_max or q["est"] < 0 else 0)
        c += 1e6*(q["dobra"] < -5) + 1e6*(q["dobra"] > 150)
        if cotovelo: c += .3*((El[0]-cotovelo[0])**2 + (El[1]-cotovelo[1])**2 + (El[2]-cotovelo[2])**2)
        if base: c += .02*sum((q[k]-base.get(k, q[k]))**2 for k in ("lev", "fle", "tor"))
        return c
    passo = dict(lev=20, fle=20, dobra=20, tor=20, est=.1)
    best = custo(x)
    for _ in range(60):
        melhorou = False
        for k in passo:
            for sgn in (1, -1):
                y = dict(x); y[k] += sgn*passo[k]; c = custo(y)
                if c < best: best, x, melhorou = c, y, True
        if not melhorou:
            passo = {k: v*.5 for k, v in passo.items()}
            if max(passo.values()) < .05: break
    _CACHE[chave] = x
    return dict(x, mao=mao)

# ------------------------------------------------------------------ tempo: hit-stop e câmera lenta
class Tempo:
    """tempo real -> tempo da animação. congelas=[(t_anim, quadros)] (hit-stop); lentos=[(t_anim0, t_anim1, fator)]."""
    def __init__(self, congelas=(), lentos=(), fim=30.0):
        dt = 1/600; a = 0.0; r = 0.0; tab = [(0.0, 0.0)]; pend = sorted(congelas); hold = 0.0
        while r < fim:
            if hold > 0: hold -= dt
            else:
                v = 1.0
                for t0, t1, fa in lentos:
                    if t0 <= a < t1: v = min(v, fa)
                na = a + v*dt
                if pend and a <= pend[0][0] < na + 1e-9:
                    na = pend[0][0]; hold = pend[0][1]/30; pend.pop(0)
                a = na
            r += dt; tab.append((r, a))
        self.tab = tab; self.dt = dt
    def __call__(self, t):
        i = min(len(self.tab)-2, max(0, int(t/self.dt)))
        (r0, a0), (r1, a1) = self.tab[i], self.tab[i+1]
        return a0 + (a1-a0)*clamp((t-r0)/(r1-r0 or 1))
    def real(self, ta):
        """primeiro instante real em que a animação chega em ta (para posicionar som e câmera)."""
        for r, a in self.tab:
            if a >= ta - 1e-6: return r
        return self.tab[-1][0]

# ------------------------------------------------------------------ rastros (smear) e contato
def rastro(pts, w0=26, cor="#FFFFFF", op=.55):
    """fita que afina do ponto atual para trás (pts[0] = agora)."""
    if len(pts) < 2: return ""
    esq, dir_ = [], []
    for i, p in enumerate(pts):
        a = pts[max(0, i-1)]; b = pts[min(len(pts)-1, i+1)]
        tx, ty = b[0]-a[0], b[1]-a[1]; l = math.hypot(tx, ty) or 1; nx, ny = -ty/l, tx/l
        w = w0*(1 - i/(len(pts)-1))**1.2/2
        esq.append((p[0]+nx*w, p[1]+ny*w)); dir_.append((p[0]-nx*w, p[1]-ny*w))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in esq + dir_[::-1]) + "Z"
    return f'<path d="{d}" fill="{cor}" opacity="{op}"/>'

def faixa(lam_a, lam_b, cor="#DDEBFF", op=.5):
    """smear de espada: área varrida entre duas posições da lâmina (lista de (guarda, ponta) do mais novo ao mais velho)."""
    if len(lam_a) < 2: return ""
    o = ""
    n = len(lam_a)
    for i in range(n-1):
        (g0, p0), (g1, p1) = lam_a[i], lam_a[i+1]
        a = op*(1 - i/(n-1))**1.5
        o += (f'<path d="M{g0[0]:.1f} {g0[1]:.1f} L{p0[0]:.1f} {p0[1]:.1f} L{p1[0]:.1f} {p1[1]:.1f} L{g1[0]:.1f} {g1[1]:.1f}Z" '
              f'fill="{cor}" opacity="{a:.3f}"/>')
    return o

def cruza(a0, a1, b0, b1):
    """ponto de cruzamento de dois segmentos (ou None)."""
    d = (a1[0]-a0[0])*(b1[1]-b0[1]) - (a1[1]-a0[1])*(b1[0]-b0[0])
    if abs(d) < 1e-6: return None
    u = ((b0[0]-a0[0])*(b1[1]-b0[1]) - (b0[1]-a0[1])*(b1[0]-b0[0]))/d
    v = ((b0[0]-a0[0])*(a1[1]-a0[1]) - (b0[1]-a0[1])*(a1[0]-a0[0]))/d
    if 0 <= u <= 1 and 0 <= v <= 1: return (a0[0]+u*(a1[0]-a0[0]), a0[1]+u*(a1[1]-a0[1]))
    return None
