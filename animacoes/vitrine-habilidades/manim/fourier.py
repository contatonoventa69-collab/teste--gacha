# @AnimadorExplicativo (Manim): 60 círculos girando desenham um gato — uma Série de Fourier ao vivo.
from manim import *
import numpy as np
config.pixel_width, config.pixel_height, config.frame_rate = 1080, 1920, 30
config.frame_height = 16; config.frame_width = 9; config.background_color = "#0d1020"

def cat_path(n=1024):
    # contorno de um gato sentado, desenhado à mão como pontos de controle e suavizado (Catmull-Rom fechado)
    P = np.array([[0,-2.3],[1.3,-2.2],[2.0,-1.5],[2.2,-0.4],[1.9,0.6],[1.5,1.1],[1.9,2.6],[0.9,1.7],[0,1.85],[-0.9,1.7],
                  [-1.9,2.6],[-1.5,1.1],[-1.9,0.6],[-2.2,-0.4],[-2.0,-1.5],[-1.3,-2.2],[-0.6,-2.35],[-0.9,-3.1],[-1.8,-3.4],[-0.4,-3.5],[0.2,-2.6]])
    m = len(P); out = []
    for i in range(m):
        p0, p1, p2, p3 = P[(i-1)%m], P[i], P[(i+1)%m], P[(i+2)%m]
        for t in np.linspace(0, 1, n//m, endpoint=False):
            t2, t3 = t*t, t*t*t
            out.append(0.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t2+(-p0+3*p1-3*p2+p3)*t3))
    z = np.array([complex(x, y) for x, y in out]); return z

class Fourier(Scene):
    def construct(self):
        z = cat_path(); N = len(z); K = 60
        c = np.fft.fft(z) / N; freqs = np.fft.fftfreq(N, 1/N)
        order = np.argsort(-np.abs(c))[:K]; order = sorted(order, key=lambda k: -abs(c[k]))
        order = [k for k in order if freqs[k] == 0] + [k for k in order if freqs[k] != 0]
        center = np.array([0, 0.2, 0]); S = 1.55
        T = ValueTracker(0)
        def tips(tt):
            pts = [center.copy()]; p = complex(0, 0)
            for k in order:
                p += c[k] * np.exp(2j*np.pi*freqs[k]*tt); pts.append(center + S*np.array([p.real, p.imag, 0]))
            return pts
        def epicycles():
            tt = T.get_value(); pts = tips(tt); g = VGroup()
            for i, k in enumerate(order[1:], 1):
                r = S*abs(c[k]); 
                if r < 0.01: continue
                op = max(0.12, 0.6 - i*0.008)
                g.add(Circle(radius=r, stroke_width=1.6, stroke_color=BLUE_B, stroke_opacity=op).move_to(pts[i]))
                g.add(Line(pts[i], pts[i+1], stroke_width=2.2, stroke_color=WHITE, stroke_opacity=min(1, op+0.3)))
            g.add(Dot(pts[-1], radius=0.07, color=YELLOW))
            return g
        trail = VMobject(stroke_color=YELLOW, stroke_width=6)
        trail.set_points_as_corners([tips(0)[-1], tips(0)[-1]])
        def grow(m):
            tt = T.get_value(); n = max(2, int(tt*400)); ts = np.linspace(0, tt, n)
            m.set_points_smoothly([tips(x)[-1] for x in ts]) if n > 3 else None
        trail.add_updater(grow)
        circ = always_redraw(epicycles)
        title = Text("Série de Fourier", font="DejaVu Sans", weight=BOLD, font_size=64).to_edge(UP, buff=1.0)
        sub = Text(f"{K} círculos girando,\ncada um na sua frequência", font="DejaVu Sans", font_size=34, line_spacing=0.8, color=BLUE_B).next_to(title, DOWN, buff=0.3)
        formula = Text("f(t) = Σ cₙ·e^(i·n·t)", font="DejaVu Sans Mono", font_size=40, color=YELLOW).to_edge(DOWN, buff=1.4)
        self.add(title, sub)
        self.play(Create(circ), run_time=0.5)
        self.add(trail)
        self.play(T.animate.set_value(1), run_time=3.7, rate_func=linear)
        trail.clear_updaters()
        fill = trail.copy().set_fill(YELLOW, opacity=0.25).set_stroke(width=0)
        self.play(FadeOut(circ), FadeIn(fill), Write(formula), trail.animate.set_stroke(color=GOLD), run_time=0.6)
        self.wait(0.2)
