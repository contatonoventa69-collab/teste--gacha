import sys, os, subprocess, numpy as np, time
sys.path.insert(0,'/home/claude/ciclope'); sys.path.insert(0,'/home/claude/ligacao')
from multiprocessing import Pool
import ogshots as shots_b
FPS=30; NF=int(round(shots_b.DUR*FPS))
def frame(i):
    from compose_l import svg_frame, rasterize, post, overlay
    T=i/FPS
    for a,b,f in shots_b.SHOTS:
        if a<=T<b: break
    d,o,fx=f(T-a,T)
    over=fx.pop('over',[])
    return overlay(post(rasterize(svg_frame(d,o,fx)),fx,np.random.default_rng(i)).astype(np.uint8),over,fx)
if __name__=="__main__":
    if sys.argv[1]=="sheet":
        from PIL import Image, ImageDraw
        Ts=[float(x) for x in sys.argv[2].split(",")]; cols=int(sys.argv[4]); w=int(sys.argv[5]); h=int(w*16/9)
        with Pool(2) as p: ims=p.map(frame,[int(T*FPS) for T in Ts])
        S=Image.new("RGB",(cols*w,((len(Ts)+cols-1)//cols)*(h+18)),"white"); D=ImageDraw.Draw(S)
        for k,(T,a) in enumerate(zip(Ts,ims)):
            x,y=(k%cols)*w,(k//cols)*(h+18); S.paste(Image.fromarray(a).resize((w,h)),(x,y+18)); D.text((x+4,y+3),f"T={T}",fill=0)
        S.save(sys.argv[3]); sys.exit()
    part=int(sys.argv[1]); per=150; a,b=part*per,min(NF,(part+1)*per)
    tmp=f"out/part{part:02d}.tmp.mp4"
    ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",tmp],stdin=subprocess.PIPE)
    t0=time.time()
    with Pool(2) as p:
        for buf in p.imap(frame,range(a,b),chunksize=2): ff.stdin.write(buf.tobytes())
    ff.stdin.close(); ff.wait()
    if ff.returncode==0: os.replace(tmp,f"out/part{part:02d}.mp4"); print("done",part,round(time.time()-t0,1),flush=True)
