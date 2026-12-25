# film finish: halation, soft shoulder, vignette, grain. python -I grade.py in.png out [width]
import sys,numpy as np
GR=float(sys.argv[3]) if len(sys.argv)>3 else .020
BL=float(sys.argv[4]) if len(sys.argv)>4 else 0  # how far very bright spots bleed
from PIL import Image,ImageFilter
i=Image.open(sys.argv[1]).convert("RGB"); w,h=i.size; a=np.asarray(i,np.float32)/255
b=np.asarray(i.filter(ImageFilter.GaussianBlur(w/70)),np.float32)/255; a=1-(1-a)*(1-b*.20)
if BL: q=Image.fromarray((np.clip((a-.72)/.28,0,1)*255).astype(np.uint8)); a=1-(1-a)*np.prod([1-np.clip(np.asarray(q.filter(ImageFilter.GaussianBlur(w/k)),np.float32)/255*BL,0,1) for k in (160,48,14)],0)
y,x=np.mgrid[0:h,0:w]; r=np.hypot((x/w-.5)*1.05,(y/h-.5)*.95); a*=(1-.55*np.clip(r-.22,0,1)**1.4*1.6)[...,None]
g=np.random.default_rng(sum(map(ord,sys.argv[1]))).normal(0,1,(h,w)).astype(np.float32); g=g+.5*(np.roll(g,1,0)+np.roll(g,1,1)); g/=g.std(); L=a.mean(2); a+=(g*GR*(.35+1.2*np.sqrt(np.clip(L,0,1))*(1-L)))[...,None]
o=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)); o.save(sys.argv[2],quality=93) if sys.argv[2].endswith("jpg") else o.save(sys.argv[2])
