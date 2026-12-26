"""Tools for the opening scene: big painted pictures in pixels. Everything is drawn by code, no picture is read.
One pixel here = 2 game pixels. Shapes are smooth curves turned into hard pixels; skies are few colours with ordered dither."""
import numpy as np, math, cv2
from PIL import Image
from scipy import ndimage as ndi
def H(s): return np.array([int(s[i:i+2],16) for i in(0,2,4)],float)
def rnd(s): return np.random.RandomState(int(s)%(2**31))
SS=4; B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.+1/32
def bayer(h,w): return np.tile(B4,(h//4+1,w//4+1))[:h,:w]
def cv(w,h): return np.zeros((h,w,4),np.uint8)
def curve(p,closed=True,n=8):
    p=[np.array(v,float) for v in p]; m=len(p); o=[]
    if m<3: return np.array(p)
    for i in range(m if closed else m-1):
        a,b,c,d=(p[(i-1)%m],p[i],p[(i+1)%m],p[(i+2)%m]) if closed else (p[max(0,i-1)],p[i],p[i+1],p[min(m-1,i+2)])
        for k in range(n): t=k/n; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    if not closed: o.append(p[-1])
    return np.array(o)
def pm(w,h,p,smooth=True,closed=True):
    """mask of a polygon, smooth = curve through the points"""
    q=curve(p) if smooth else np.array(p,float); z=np.zeros((h*SS,w*SS),np.uint8); cv2.fillPoly(z,[np.round(q*SS*16).astype(np.int32)],255,cv2.LINE_8,4); return cv2.resize(z,(w,h),interpolation=cv2.INTER_AREA)>127
def lm(w,h,p,w0,w1=None,smooth=True):
    """mask of a line that gets thinner"""
    q=curve(p,False) if smooth else np.array(p,float); w1=w0 if w1 is None else w1; z=np.zeros((h*SS,w*SS),np.uint8); L=len(q)-1
    for i in range(L): t=i/max(1,L-1); cv2.line(z,tuple(np.round(q[i]*SS).astype(int).tolist()),tuple(np.round(q[i+1]*SS).astype(int).tolist()),255,max(1,int(round((w0+(w1-w0)*t)*SS))))
    return cv2.resize(z,(w,h),interpolation=cv2.INTER_AREA)>110
def em(w,h,x,y,a,b): Y,X=np.mgrid[0:h,0:w]; return ((X+.5-x)/a)**2+((Y+.5-y)/b)**2<=1
def ink(o,m,c): o[m]=(*np.clip(c,0,255).astype(int),255)
def over(d,s,x=0,y=0):
    h,w=s.shape[:2]; x,y=int(round(x)),int(round(y)); a,b=max(0,-y),max(0,-x); h=min(h,d.shape[0]-y); w=min(w,d.shape[1]-x)
    if h<=a or w<=b: return d
    t=d[y+a:y+h,x+b:x+w]; q=s[a:h,b:w]; m=q[...,3]>0; t[m]=q[m]; return d
def lerp(a,b,t): return np.asarray(a)*(1-t)+np.asarray(b)*t
def ramp_at(cols,v,d=None,k=1.0):
    """v 0..1 -> one of the colours, borders between two colours are dithered"""
    n=len(cols)-1; q=np.clip(v,0,1)*n; 
    if d is not None: q=q+(d-.5)*k
    return np.array(cols)[np.clip(np.round(q),0,n).astype(int)]
def sky(w,h,cols,k=.9,v=None):
    o=cv(w,h); Y=np.mgrid[0:h,0:w][0]/(h-1) if v is None else v; o[...,:3]=ramp_at(cols,Y,bayer(h,w),k); o[...,3]=255; return o
def noise1(n,seed,scales=((40,1),(16,.5),(7,.25),(3,.12))):
    x=np.arange(n); o=np.zeros(n)
    for s,a in scales: r=rnd(seed+s).rand(n//s+4)*2-1; o+=a*np.interp(x/s,np.arange(len(r)),r)
    return o
def noise2(h,w,s,seed,sy=None):
    sy=sy or s; r=rnd(seed).rand(int(h//sy)+4,int(w//s)+4).astype(np.float32); b=cv2.resize(r,None,fx=s,fy=sy,interpolation=cv2.INTER_CUBIC); return b[int(sy):int(sy)+h,int(s):int(s)+w]
def fbm(h,w,s,seed,sy=None): sy=sy or s; return noise2(h,w,s,seed,sy)*.55+noise2(h,w,max(2,s//2),seed+1,max(2,sy//2))*.3+noise2(h,w,max(2,s//4),seed+2,max(2,sy//4))*.15
def halo(o,x,y,r,col,amt=1.,steps=7,ry=None,pow_=1.5,m=None):
    """light around a point, in flat dithered steps"""
    h,w=o.shape[:2]; Y,X=np.mgrid[0:h,0:w]; v=np.clip(1-np.hypot((X-x)/r,(Y-y)/(ry or r)),0,1)**pow_*amt; v=np.floor(v*steps+bayer(h,w))/steps; v=np.clip(v,0,1)[...,None]; q=o[...,3]>0
    if m is not None: q&=m
    o[q,:3]=np.clip(o[...,:3]*(1-v)+col*v,0,255)[q].astype(np.uint8)
def rim(o,c,dx=1,dy=1,amt=1.,m=None,clean=0):
    """edge that catches the light from (-dx,-dy)"""
    a=o[...,3]>0; b=np.pad(a,2); s=np.zeros_like(a)
    if dx: s|=a&~np.roll(b,dx,1)[2:-2,2:-2]
    if dy: s|=a&~np.roll(b,dy,0)[2:-2,2:-2]
    if m is not None: s&=m
    if clean: s=ndi.binary_opening(s,np.ones((clean,1)))|ndi.binary_opening(s,np.ones((1,clean)))
    o[s,:3]=np.clip(lerp(o[s,:3],c,amt),0,255).astype(np.uint8); return o
def ridge(w,h,base,amp,seed,scales=((60,1),(24,.45),(9,.2),(4,.1)),peaks=False):
    n=noise1(w,seed,scales); n=1-2*np.abs(n)/np.abs(n).max() if peaks else n/np.abs(n).max(); return base-n*amp
def hill(w,h,top,cols,seed=0,tex=.0,k=6.):
    """land below a line: light edge on top, darker below"""
    o=cv(w,h); Y=np.mgrid[0:h,0:w][0]; d=Y-np.asarray(top)[None]; v=np.clip(d/(k*(len(cols)-1)),0,1)+(fbm(h,w,8,seed)-.5)*tex; m=d>=0; o[m,:3]=ramp_at(cols,v,bayer(h,w),.8)[m]; o[m,3]=255; return o
def mountains(w,h,base,amp,cols,seed,light=-1,peaks=((40,1),(17,.55),(7,.25))):
    """rocky chain: one side of every peak is lit. cols = shadow, light, snow edge"""
    x=np.arange(w); top=np.full(w,1e9); r=rnd(seed); P=[]; X=-20
    while X<w+20: P.append((X,base-amp*(.35+.65*r.rand()),r.uniform(.8,1.5))); X+=r.randint(int(amp*.35)+4,int(amp*.8)+8)
    o=cv(w,h); Y=np.mgrid[0:h,0:w][0]
    for px,py,sl in sorted(P,key=lambda p:p[1]):
        j=noise1(w,seed+int(px)+99,((13,1),(6,.7),(3,.5)))*2.2; t=py+np.abs(x-px)*sl*.8+j*np.clip(np.abs(x-px)/8,0,1); m=Y>=t[None]; m&=(np.abs(x-px)<(h-py)/sl/.6)[None]; e=px+noise1(h,seed+int(px)+7,((9,1),(4,.6)))*4+(np.arange(h)-py)*.16*(-light); lit=(x[None]<e[:,None]) if light<0 else (x[None]>e[:,None]); dep=np.clip((Y-py)/amp,0,1)
        ink_=np.where((lit&(fbm(h,w,7,seed+3)+dep*.5<.98))[...,None],cols[1],cols[0]); o[m,:3]=ink_[m]; o[m,3]=255; s=m&(Y<t[None]+1.5)&lit; o[s,:3]=cols[2]
    return o
def cloudbank(w,h,seed,cols,n=26,size=(8,26),y0=None,flat=1.0,light=(-.5,-1)):
    """heap of round clouds. cols = dark .. light"""
    o=cv(w,h); r=rnd(seed); Y,X=np.mgrid[0:h,0:w]; B=bayer(h,w); L=[(r.uniform(-10,w+10),(y0 or h*.7)+r.normal(0,h*.12),r.uniform(*size)) for _ in range(n)]
    for x,y,s in sorted(L,key=lambda c:c[1]):
        for k in range(5): 
            a,b,q=x+r.uniform(-s,s)*1.1,y-r.uniform(0,.5)*s+abs(k-2)*s*.12,s*r.uniform(.35,.75); m=((X-a)/q)**2+((Y-b)/(q*.8))**2<1; v=.5+((X-a)*light[0]+(Y-b)*light[1])/q*.42; o[m,:3]=ramp_at(cols,v,B,.7)[m]; o[m,3]=255
        if flat: o[(Y>y+s*.42)&(np.abs(X-x)<s*2.2)&(Y<y+s*1.4)]=0
    return o
def stars(o,n,seed,cols,ymax): 
    r=rnd(seed); h,w=o.shape[:2]
    for _ in range(n):
        x,y=r.randint(w),int(r.rand()**1.4*ymax); c=cols[r.randint(len(cols))]; o[y,x,:3]=c
        if r.rand()<.10 and 1<x<w-2 and 1<y: 
            for a,b in((0,1),(0,-1),(1,0),(-1,0)): o[y+a,x+b,:3]=lerp(o[y+a,x+b,:3],c,.45)
def moon(o,x,y,r,cols,seed=3,craters=16,shade=.25):
    h,w=o.shape[:2]; Y,X=np.mgrid[0:h,0:w]; d=np.hypot(X-x,Y-y)/r; m=d<1; v=.86-shade*(((X-x)*.6+(Y-y)*.8)/r+.2)-(fbm(h,w,int(r*.7),seed)>.56)*.26-(fbm(h,w,int(r*.3)+2,seed+5)>.62)*.13; q=rnd(seed)
    for _ in range(craters): a,t,s=q.rand()*6.3,q.rand()**.5*.9,q.uniform(.03,.12); cx,cy=x+math.cos(a)*t*r,y+math.sin(a)*t*r; e=np.hypot(X-cx,Y-cy)/(s*r); v-=np.where(e<1,.13,0); v+=np.where((e>=1)&(e<1.35)&(X+Y>cx+cy),.09,0)
    o[m,:3]=ramp_at(cols,v,bayer(h,w),.5)[m]; o[m,3]=255
# ------------------------------------------------------------------ figures: points in a box, y up, 0 = ground
class Fig:
    def __init__(s,w,h,foot,scale,flip=False): s.o=cv(w,h); s.w,s.h=w,h; s.f=foot; s.k=scale; s.flip=flip
    def pts(s,p): return [(s.f[0]+x*s.k*(-1 if s.flip else 1),s.f[1]-y*s.k) for x,y in p]
    def poly(s,p,c,smooth=True,inside=None):
        m=pm(s.w,s.h,s.pts(p),smooth)
        if inside is not None: m&=inside
        ink(s.o,m,c); return m
    def line(s,p,w0,w1,c,smooth=True,inside=None):
        m=lm(s.w,s.h,s.pts(p),w0,w1,smooth)
        if inside is not None: m&=inside
        ink(s.o,m,c); return m
    def dot(s,x,y,c,a=1,b=1): X,Y=s.pts([(x,y)])[0]; X,Y=int(X),int(Y); s.o[max(0,Y):Y+b,max(0,X):X+a]=(*np.clip(c,0,255).astype(int),255)
BONE=[H('8a7f9c'),H('c9bfd0'),H('f1e9e4')]
def scythe(f,base,top,c_wood,c_blade,size=1.,side=1,wide=2.2):
    """long shaft with a great crescent. blade goes to `side`"""
    (x0,y0),(x1,y1)=base,top; f.line([(x0,y0),((x0+x1)/2+1.2*side,(y0+y1)/2),(x1,y1)],wide,wide*.8,c_wood[1]); f.line([(x0+.8,y0),((x0+x1)/2+1.2*side+.8,(y0+y1)/2),(x1+.8,y1)],max(1,wide*.4),max(1,wide*.4),c_wood[0]); s=size*side
    B=[(x1-3*s,y1+1),(x1+6*s,y1+6*size),(x1+20*s,y1+7*size),(x1+36*s,y1+1*size),(x1+48*s,y1-13*size),(x1+53*s,y1-27*size),(x1+44*s,y1-16*size),(x1+31*s,y1-6*size),(x1+17*s,y1-1.5*size),(x1+5*s,y1-3*size)]; m=f.poly(B,c_blade[1])
    f.poly([(x1-3*s,y1+1),(x1+6*s,y1+6*size),(x1+20*s,y1+7*size),(x1+36*s,y1+1*size),(x1+48*s,y1-13*size),(x1+53*s,y1-27*size),(x1+45*s,y1-13*size),(x1+33*s,y1-1*size),(x1+18*s,y1+3.2*size),(x1+5*s,y1+2*size)],c_blade[0],inside=m); f.line([(x1+5*s,y1-2.6*size),(x1+17*s,y1-1.2*size),(x1+31*s,y1-5.6*size),(x1+44*s,y1-15.6*size),(x1+53*s,y1-27*size)],1.2,1,c_blade[2],inside=m); f.poly([(x1-4*side,y1-4),(x1+3*side,y1-4),(x1+3*side,y1+4),(x1-4*side,y1+4)],c_wood[2],False)
