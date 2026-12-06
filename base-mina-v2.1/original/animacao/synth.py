import numpy as np, scipy.signal as ss, wave
SR=48000; DUR=73.0; N=int(SR*DUR)
rng=np.random.default_rng(7)
L=np.zeros(N); R=np.zeros(N)
def t_(d): return np.arange(int(d*SR))/SR
def add(sig,at,gain=1.0,pan=0.0):
    i=int(at*SR); j=min(N,i+len(sig))
    if i>=N or j<=0: return
    s=sig[:j-i]*gain; l=np.sqrt(0.5*(1-pan)); r=np.sqrt(0.5*(1+pan))
    L[i:j]+=s*l; R[i:j]+=s*r
def env(n,a=0.01,r=0.2,sus=None):
    e=np.ones(n); A=max(1,int(a*SR)); Rn=max(1,int(r*SR))
    e[:A]=np.linspace(0,1,A); e[-Rn:]*=np.linspace(1,0,Rn); return e
def bp(x,lo,hi,o=2): b,a=ss.butter(o,[lo/(SR/2),hi/(SR/2)],"band"); return ss.lfilter(b,a,x)
def lp(x,f,o=2): b,a=ss.butter(o,f/(SR/2),"low"); return ss.lfilter(b,a,x)
def hp(x,f,o=2): b,a=ss.butter(o,f/(SR/2),"high"); return ss.lfilter(b,a,x)
def noise(d): return rng.normal(0,1,int(d*SR))
def tone(f,d,ph=0): t=t_(d); return np.sin(2*np.pi*f*t+ph)
def pad(freqs,d,detune=0.003,lfo=0.15):
    t=t_(d); s=np.zeros(len(t))
    for f in freqs:
        for k in (-1,0,1): s+=np.sin(2*np.pi*f*(1+k*detune)*t+rng.uniform(0,6))
    s*=0.6+0.4*np.sin(2*np.pi*lfo*t); s=lp(s,1800); return s/np.max(np.abs(s)+1e-9)
def pluck(f,d=1.2):
    t=t_(d); s=(np.sin(2*np.pi*f*t)+0.4*np.sin(2*np.pi*2*f*t)+0.2*np.sin(2*np.pi*3.01*f*t))*np.exp(-t*4); return s
def bell(f,d=2.0):
    t=t_(d); s=sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*(2+m)) for m,a in ((1,1),(2.76,0.5),(5.4,0.25),(8.9,0.12))); return s
def whoosh(d,f0=400,f1=2500,rev=False):
    n=noise(d); t=t_(d); out=np.zeros(len(n)); seg=2048
    for i in range(0,len(n),seg):
        u=i/len(n); f=f0+(f1-f0)*u; c=bp(n[i:i+seg+256],max(60,f*0.6),min(20000,f*1.4))[:len(n[i:i+seg])]; out[i:i+len(c)]=c
    out*=np.sin(np.pi*np.linspace(0,1,len(out)))**2
    return out[::-1] if rev else out
def thump(f=55,d=0.6): t=t_(d); return np.sin(2*np.pi*f*t*(1-0.3*t))*np.exp(-t*7)
def click(d=0.02,f=3000): return bp(noise(d),f*0.6,f*1.4)*env(int(d*SR),0.001,d*0.8)
def step(): return lp(noise(0.06),900)*env(int(0.06*SR),0.002,0.05)
def glitch(d):
    n=int(d*SR); s=np.zeros(n); i=0
    while i<n:
        L_=int(rng.uniform(0.005,0.04)*SR); kind=rng.integers(0,3)
        m=min(L_,n-i)
        if kind==0: s[i:i+m]=np.sign(np.sin(2*np.pi*rng.uniform(100,3000)*np.arange(m)/SR))
        elif kind==1: s[i:i+m]=rng.normal(0,1,m)
        i+=L_
    return lp(s,9000)*0.7
def meow(d=0.45):
    t=t_(d); f=520+260*np.sin(np.pi*t/d)-180*t/d
    ph=2*np.cumsum(np.pi*f/SR); s=np.sin(ph)+0.5*np.sin(2*ph)+0.3*np.sin(3*ph)
    return bp(s,300,3000)*np.sin(np.pi*t/d)**0.7
def caress(d=0.6,up=False):
    # carinho: roçar suave de dedos no cabelo/nuca (ruído filtrado que desliza de grave p/ agudo)
    n=noise(d); lo=bp(n,450,1400); hi=bp(n,1600,4200)
    k=np.linspace(0,1,len(n)); k=k[::-1] if up else k
    x=lo*(1-k)*0.9+hi*k*0.6
    x*=np.sin(np.pi*np.linspace(0,1,len(n)))**2
    x+=lp(noise(d),300)*0.25*np.sin(np.pi*np.linspace(0,1,len(n)))**2
    return x/np.max(np.abs(x))
def bike_bell(): return bell(2100,1.2)*0.8+bell(2630,1.2)*0.5
# ---------------- AMBIÊNCIAS
