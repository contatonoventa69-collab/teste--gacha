import sys, os, time, subprocess
H = os.path.dirname(os.path.abspath(__file__)); B = H + "/base"; sys.path[:0] = [H + "/extras", B, B + "/animacao"]
import pers_n, pers_nina, pers_caio, pers_lucia, pers_mina_n, pers_val, pers_kenzo, pers_trio, pers_rock, pers_vovo, pers_cav
import braco_v3 as B3; B3.install()
import lshots as L
t = time.time(); L.DEFS.clear()
body = L.FIG("mina", "sorriso", 540, 1500, 1.4, T=0.3)
s = f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920"><defs>{L.BLR}{"".join(L.DEFS)}</defs><rect width="1080" height="1920" fill="#EEE"/>{body}</svg>'
open("/tmp/claude-0/t.svg", "w").write(s); print("svg", round(time.time()-t, 2), len(s))
t = time.time(); subprocess.run(["rsvg-convert", "-o", "/tmp/claude-0/t.png", "/tmp/claude-0/t.svg"], check=True); print("rsvg", round(time.time()-t, 2))
print(sorted(L.EXPR.keys()) if hasattr(L, "EXPR") else "")
