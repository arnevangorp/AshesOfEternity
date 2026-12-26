"""The last place: a cathedral that floats in the void. All pictures are painted by code in pixels, nothing is read from a file.
Used by design_void.py (the whole place) and by the film pictures of the last boss."""
import math, numpy as np, cv2
from film_kit import *
C=lambda *h:[H(x) for x in h]
VST=C('17132e','2a2350','40366e','5b4f8e','7c70ae','a59ace','d3cbee'); VFL=C('2b2450','3f3569','564a84','6f619f','8b7cba','ab9dd4','d2c8ee'); GLD=C('5a3f52','97745f','d2ab74','f3d79c','fff4d2'); CLD=C('17132f','2a2150','43347a','6450a2','8a72c6','b29ae2')
NEB=C('120c2c','2a1658','4e2a94','7d49cc','b581f2','e8ccff'); WRM=C('6a4a72','c08a6a','ffc880','ffeab8','ffffff'); VIO=C('4a2a8c','8a50e0','c49aff','f0e0ff'); ROB=C('120f26','221c42','352c60','4e4380','6f63a4','978bc6','c6bde4'); FLW=C('3c2c70','6a4cae','a07ede','d3b6fa','f7ecff'); LEF=C('1c2244','2c3a5c','44587a'); PUR=C('1c1238','32205c','4e3288','6e4ab2'); WAT=C('3c3a8c','5c6cc8','8aa8f0','c8dcff','ffffff')
def grid(o): h,w=o.shape[:2]; return np.mgrid[0:h,0:w]
def form(o,m,cols,R=12,l=(-.6,-.8),k=1.6,base=.5,tex=.12,seed=1,d=.8):
    """round body, light comes from l"""
    h,w=m.shape; q=np.clip(cv2.distanceTransform(np.pad(m,1).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]/R,0,1); q=np.sqrt(1-(1-q)**2)*R; q=cv2.GaussianBlur(q.astype(np.float32),(0,0),1.6); gy,gx=np.gradient(q); v=base-k*np.tanh(gx*l[0]+gy*l[1])*.36+(fbm(h,w,10,seed)-.5)*tex; o[m,:3]=ramp_at(cols,v,bayer(h,w),d)[m]; o[m,3]=255
def box(o,x0,y0,x1,y1,c): x0,y0=max(0,int(x0)),max(0,int(y0)); o[y0:max(y0,int(y1)),x0:max(x0,int(x1))]=(*np.array(c).astype(int),255)
def glow(o,x,y,r,col,amt=.6,ry=None,p=1.5,steps=6):
    """adds light in hard steps"""
    h,w=o.shape[:2]; ry=ry or r; y0,y1,x0,x1=int(max(0,y-ry)),int(min(h,y+ry+1)),int(max(0,x-r)),int(min(w,x+r+1))
    if y1<=y0 or x1<=x0: return
    Y,X=np.mgrid[y0:y1,x0:x1]; v=np.clip(1-np.hypot((X-x)/r,(Y-y)/ry),0,1)**p*amt; v=np.floor(v*steps+bayer(h,w)[y0:y1,x0:x1])/steps; t=o[y0:y1,x0:x1]; q=t[...,3]>0; a=t[...,:3].astype(float); a=a+np.array(col)*v[...,None]*(1-a/300.); t[q,:3]=np.clip(a,0,255)[q].astype(np.uint8)
def arch(w,h,x0,x1,y0,y1):
    """pointed gothic arch as a mask"""
    r=(x1-x0)/2.; cx=(x0+x1)/2.; p=[(x0,y1),(x0,y0+r*1.25),(x0+r*.12,y0+r*.78),(x0+r*.42,y0+r*.36),(cx,y0),(x1-r*.42,y0+r*.36),(x1-r*.12,y0+r*.78),(x1,y0+r*1.25),(x1,y1)]; return pm(w,h,p,False)
_n={}
def nebula(h,w,seed=3):
    if (h,w,seed) not in _n:
        v=fbm(h,w,26,seed)*.75+fbm(h,w,9,seed+5)*.35; band=np.abs(np.mgrid[0:h,0:w][0]/h-.5-.22*np.sin(np.mgrid[0:h,0:w][1]/w*5+seed)); v=v*1.35-.22-band*.25; a=np.zeros((h,w,3)); a[:]=ramp_at(NEB,v,bayer(h,w),.8); r=rnd(seed)
        for _ in range(int(h*w/170)): a[r.randint(h),r.randint(w)]=NEB[r.choice([4,5,5])] if r.rand()<.8 else H('ffffff')
        _n[(h,w,seed)]=a
    return _n[(h,w,seed)]
def bricks(h,w,cols,seed=1,bw=15,bh=8,base=2):
    r=rnd(seed); a=np.zeros((h,w,3)); y=0; j=0
    while y<h:
        x=-(j%2)*(bw//2)-r.randint(3)
        while x<w:
            q=bw+r.randint(-3,4); c=lerp(cols[base],cols[base+1],r.choice([0,0,.35,.6])) if r.rand()>.2 else lerp(cols[base],cols[base-1],.55); X0,X1=max(0,x),min(w,x+q)
            if X1>X0: a[y:y+bh,X0:X1]=c; a[y:y+1,X0:X1]=lerp(c,cols[base+2],.35); a[min(h-1,y+bh-1),X0:X1]=lerp(c,cols[base-1],.8); a[y:y+bh,X1-1]=lerp(c,cols[base-1],.8)
            x+=q
        y+=bh; j+=1
    return a
def star8(o,cx,cy,r,ry=None,c=GLD,w=1.):
    """the golden star of this place"""
    h,W=o.shape[:2]; ry=ry or r
    for i in range(8):
        a=i*math.pi/4; l=1. if i%2==0 else .55; b=.13*w; ux,uy=math.cos(a),math.sin(a)
        tip=(cx+ux*r*l,cy+uy*ry*l); L=(cx-uy*r*b,cy+ux*ry*b); R=(cx+uy*r*b,cy-ux*ry*b); ink(o,pm(W,h,[(cx,cy),L,tip],False),c[3]); ink(o,pm(W,h,[(cx,cy),R,tip],False),c[2])
def gwindow(w=30,h=74,seed=3,big=False):
    """window of coloured glass with the sky behind it"""
    o=cv(w,h); m=arch(w,h,0,w,0,h); ink(o,m,VST[4]); ink(o,arch(w,h,1,w,2,h),VST[2]); g=arch(w,h,4,w-4,6,h-3); o[g,:3]=nebula(h,w,seed)[g]; q=arch(w,h,3,w-3,5,h-3)&~g; ink(o,q,VST[1])
    Y,X=grid(o); cx=w/2-.5
    if not big: o[g&(np.abs(X-cx)<.8)&(Y>h*.24),:3]=VST[1]; o[g&(np.abs(Y-h*.45)<.8),:3]=VST[1]; o[g&(np.abs(Y-h*.72)<.8),:3]=VST[1]; e=g&(np.abs(np.abs(X-cx)+(Y-h*.30)*.8-0)<1)&(Y>h*.24); o[g&(np.abs(np.hypot(X-cx,Y-h*.27)-w*.17)<.8),:3]=GLD[2]; star8(o,cx+.5,h*.27+.5,w*.13)
    box(o,0,h-3,w,h,VST[5]); box(o,0,h-1,w,h,VST[1]); return o
def banner(w=22,h=70):
    o=cv(w+6,h+4); box(o,0,1,w+6,4,GLD[2]); box(o,0,1,w+6,2,GLD[4]); m=pm(w+6,h+4,[(3,4),(w+3,4),(w+3,h-12),(w/2+3,h+2),(3,h-12)],False); Y,X=grid(o); o[m,:3]=ramp_at(PUR,.62+np.sin(X*.55)*.17-(Y/h)*.18,bayer(h+4,w+6),.6)[m]; o[m,3]=255; e=m&~ndi.binary_erosion(m,np.ones((3,3)),iterations=1); o[e,:3]=GLD[2]; e=m&~ndi.binary_erosion(m,np.ones((3,3)),iterations=3)&~ndi.binary_dilation(e); o[e&((X+Y)%3==0),:3]=GLD[1]
    star8(o,w/2+3,h*.42,w*.40,w*.62); ink(o,lm(w+6,h+4,[(w/2+3,h*.62),(w/2+3,h*.84)],1),GLD[2]); return o
def pilaster(w=18,h=100,spire=30):
    """pillar with a pointed stone on top"""
    o=cv(w+4,h+spire); y=h+spire; Y,X=grid(o); m=(X>=2)&(X<w+2)&(Y>=spire); o[m,:3]=ramp_at(VST,.78-(X-2)/w*.42-(Y-spire)/h*.14,bayer(y,w+4),.5)[m]; o[m,3]=255; [box(o,2,q,w+2,q+1,VST[1]) for q in range(spire+16,y-10,13)]
    q=arch(w+4,y,w/2-1,w/2+5,spire+16,spire+h*.55); ink(o,q,VST[1]); box(o,0,spire-2,w+4,spire+5,VST[5]); box(o,0,spire-2,w+4,spire,VST[6]); box(o,0,spire+4,w+4,spire+5,VST[1]); box(o,0,y-9,w+4,y,VST[4]); box(o,0,y-9,w+4,y-8,VST[6]); box(o,0,y-1,w+4,y,VST[0])
    if spire: 
        box(o,w/2-4,spire-12,w/2+8,spire-2,VST[4]); box(o,w/2-4,spire-12,w/2-1,spire-2,VST[5]); box(o,w/2-5,spire-13,w/2+9,spire-11,VST[6]); m=pm(w+4,y,[(w/2-3,spire-13),(w/2+2,1),(w/2+7,spire-13)],False); ink(o,m,VST[3]); ink(o,m&(X<w/2+2),VST[6])
    return o
def candles(n=3,seed=1):
    o=cv(20,30); r=rnd(seed); xs=[(9,8,4),(4,14,3),(14,13,3),(1,19,2),(17,18,2)][:n+1]
    for x,y,w in xs: box(o,x-w//2,y,x-w//2+w,29,WRM[3]); box(o,x-w//2,y,x-w//2+1,29,WRM[4]); box(o,x-w//2+w-1,y+2,x-w//2+w,29,WRM[1]); box(o,x-1,y-5,x+1,y-1,WRM[3]); box(o,x-1,y-6,x,y-2,WRM[4])
    box(o,0,27,20,30,VST[3]); box(o,0,27,20,28,VST[5]); return o
def flowers(w=40,seed=1,box_=True):
    h=30; o=cv(w,h); r=rnd(seed); 
    if box_: Y,X=grid(o); m=(Y>=19)&(X>=1)&(X<w-1); o[m,:3]=bricks(h,w,VST,seed,11,6,3)[m]; o[m,3]=255; box(o,0,18,w,21,VST[5]); box(o,0,18,w,19,VST[6]); box(o,0,h-1,w,h,VST[0])
    top=18 if box_ else 28
    for i in range(int(w*1.6)): x=r.randint(1,w-3); y=int(top-1-abs(r.normal(0,5))*(1-abs(x-w/2)/w*.9)); box(o,x,y,x+3,y+2,LEF[r.randint(3)])
    for i in range(int(w*.75)):
        x=r.randint(1,w-4); y=int(top-3-abs(r.normal(0,6))*(1-abs(x-w/2)/w)); y=max(1,y); c=r.randint(2,4); box(o,x,y,x+3,y+3,FLW[c-1]); box(o,x,y,x+2,y+2,FLW[c+1 if c<4 else 4]); r.rand()<.3 and box(o,x+1,y+1,x+2,y+2,GLD[3])
    return o
def guardian(sc=1.):
    """hooded figure of stone that leans on a sword"""
    w,h=int(76*sc),int(112*sc); o=cv(w,h); P=lambda p:[(x*sc,y*sc) for x,y in p]; L=(-.7,-.7); f=lambda p,c,R,b=.5,s=1: form(o,pm(w,h,P(p)),c,R*sc,L,1.7,b,.12,s)
    box(o,3*sc,100*sc,73*sc,h,VST[3]); box(o,3*sc,100*sc,73*sc,102*sc,VST[6]); box(o,3*sc,h-2,73*sc,h,VST[1])
    f([(30,22),(14,44),(8,74),(6,101),(66,101),(64,72),(60,44),(46,22)],ROB,22,.46,2)
    for p in([(22,44),(15,72),(14,100)],[(54,46),(59,74),(61,100)]): ink(o,lm(w,h,P(p),2.2*sc),ROB[1]); ink(o,lm(w,h,P([(x-2,y) for x,y in p]),1.*sc),ROB[5])
    ink(o,pm(w,h,P([(28,56),(48,56),(51,101),(25,101)])),ROB[1])
    f([(16,46),(26,34),(40,42),(40,56),(30,60),(18,58)],ROB,10,.55,3); f([(60,44),(50,34),(38,42),(38,56),(48,60),(58,58)],ROB,10,.45,4)
    f([(38,2),(26,8),(22,22),(26,34),(38,40),(50,34),(54,22),(49,8)],ROB,14,.56,5); q=pm(w,h,P([(38,9),(30,16),(30,28),(38,35),(46,28),(46,16)])); ink(o,q,ROB[0]); ink(o,lm(w,h,P([(37,30),(38,33)]),2*sc),ROB[2])
    ink(o,pm(w,h,P([(34.5,60),(42.5,60),(41.5,96),(38.5,102),(35.5,96)]),False),VST[6]); ink(o,pm(w,h,P([(39,60),(42.5,60),(41.5,96),(38.5,102)]),False),VST[4]); ink(o,lm(w,h,P([(30,59.5),(47,59.5)]),3.6*sc),GLD[2]); ink(o,lm(w,h,P([(30,58.6),(47,58.6)]),1.2*sc),GLD[4]); f([(31,45),(46,45),(47,54),(38.5,58),(30,54)],ROB,5,.72,6); [ink(o,lm(w,h,P([(33,y),(44,y)]),1*sc),ROB[2]) for y in(49,52.5)]; ink(o,lm(w,h,P([(38.5,41),(38.5,46)]),4*sc),GLD[3]); rim(o,VST[6],0,1,.4); return o
def fall(w=26,h=70,k=0):
    """water out of the wall"""
    o=cv(w+12,h); n=noise2(h,w,3,7+k,18); Y,X=grid(cv(w,h)); m=(Y>=9); a=cv(w,h); a[...,:3]=ramp_at(WAT,n*.95+.12-np.abs(X-w/2)/w*.35,bayer(h,w),.5); a[...,3]=np.where(m,255,0); o[:,6:6+w]=a; box(o,0,4,w+12,11,VST[4]); box(o,0,4,w+12,6,VST[6]); box(o,0,10,w+12,11,VST[1]); r=rnd(k+5)
    for i in range(26): x=r.randint(0,w+10); y=h-1-r.randint(0,6); box(o,x,y,x+2,y+1,WAT[r.randint(3,5)])
    return o
def rock(w=30,h=26,seed=1):
    o=cv(w,h); r=rnd(seed); a=[(w/2+math.cos(t)*w*.46*r.uniform(.75,1.05),h/2+math.sin(t)*h*.46*r.uniform(.75,1.05)) for t in np.arange(0,6.2,.9)]; m=pm(w,h,a,False); form(o,m,VST,min(w,h)*.35,(-.5,-.8),1.8,.45,.25,seed); return o
def throne(sc=1.):
    """a seat of dark stone and gold: a broken ring behind the back, wings of stone, a star on top"""
    w,h=int(150*sc),int(176*sc); o=cv(w,h); P=lambda p:[(75*sc+x*sc,y*sc) for x,y in p]; L=(-.5,-.85); f=lambda p,c,R,b=.5,s=1,sm=False: form(o,pm(w,h,P(p),sm),c,R*sc,L,1.6,b,.12,s); two=lambda p,c,R,b=.5,s=1,sm=False:(f(p,c,R,b,s,sm),f([(-x,y) for x,y in p][::-1],c,R,b-.06,s+1,sm))
    Y,X=grid(o); d=np.hypot(X-75*sc,Y-62*sc)/sc; an=np.degrees(np.arctan2(Y-62*sc,X-75*sc)); 
    for a0,a1 in((-178,-142),(-136,-100),(-94,-82),(-76,-40),(-34,2),(160,182),(-2,16)): q=(np.abs(d-56)<5.5-(np.abs(an-(a0+a1)/2)/(a1-a0+.01))*2)&(an>a0)&(an<a1); form(o,q,VST,5*sc,L,1.6,.42,.2,int(a0+200)); e=q&(np.abs(d-52)<1.1); ink(o,e,GLD[3])
    two([(-34,60),(-50,40),(-66,14),(-58,46),(-70,42),(-54,70),(-64,74),(-40,96)],VST,8,.40,4); two([(-33,62),(-49,42),(-62,20),(-54,50),(-38,80)],VST,5,.55,6)
    f([(-34,150),(-38,60),(-30,34),(-14,18),(0,4),(14,18),(30,34),(38,60),(34,150)],VST,16,.44,8); m=pm(w,h,P([(-34,150),(-38,60),(-30,34),(-14,18),(0,4),(14,18),(30,34),(38,60),(34,150)]),False); e=m&~ndi.binary_erosion(m,np.ones((3,3)),iterations=max(1,int(2*sc))); ink(o,e,GLD[2]); ink(o,m&~np.roll(m,1,0),GLD[4])
    m=pm(w,h,P([(-24,132),(-27,64),(-21,44),(0,26),(21,44),(27,64),(24,132)]),False); o[m,:3]=ramp_at(PUR,.60-(X-75*sc)/(110*sc)+np.sin(X*.5/sc)*.12-(Y/h)*.2,bayer(h,w),.7)[m]; e=m&~ndi.binary_erosion(m,np.ones((3,3))); ink(o,e,GLD[1]); star8(o,75*sc,54*sc,15*sc)
    two([(-46,104),(-28,104),(-28,150),(-46,150)],VST,7,.52,10); two([(-50,98),(-26,98),(-26,107),(-50,107)],VST,4,.66,12); [box(o,(75+x)*sc,107*sc,(75+x+24)*sc,108.5*sc,GLD[2]) for x in(-50,26)]; f([(-28,122),(28,122),(28,134),(-28,134)],PUR,6,.66,14); f([(-30,134),(30,134),(30,152),(-30,152)],VST,6,.36,15)
    for i,(a,b) in enumerate(((52,150),(62,158),(72,167))): box(o,(75-a)*sc,b*sc,(75+a)*sc,(b+9)*sc,VST[3]); box(o,(75-a)*sc,b*sc,(75+a)*sc,(b+2.4)*sc,VST[6]); box(o,(75-a)*sc,(b+7.6)*sc,(75+a)*sc,(b+9)*sc,VST[1]); [box(o,x*sc,(b+3)*sc,x*sc+1,(b+7.6)*sc,VST[2]) for x in range(int(75-a+9),int(75+a),17)]; box(o,59*sc,b*sc,91*sc,(b+9)*sc,PUR[2 if i%2 else 3]); box(o,59*sc,(b+7.6)*sc,91*sc,(b+9)*sc,PUR[0]); box(o,59*sc,b*sc,60.5*sc,(b+9)*sc,GLD[2]); box(o,89.5*sc,b*sc,91*sc,(b+9)*sc,GLD[2])
    return o

def clouds(w,h,seed,cols,dens,size=46):
    """torn clouds: dens = map 0..1 where they may be. Light from above left"""
    def f(sd): 
        a=np.zeros((h,w))
        for sc,am in((size,.50),(size//2,.27),(size//4,.15),(max(3,size//9),.10)): a+=(1-np.abs(noise2(h,w,sc,sd+sc,max(3,sc*.62))*2-1))*am
        return a
    n=f(seed); n=(n-n.min())/(n.max()-n.min()); q=n+dens-1.; m=q>0; m=ndi.binary_opening(m,np.ones((2,3))); s=cv2.GaussianBlur(n.astype(np.float32),(0,0),1.3); d=s-np.roll(np.roll(s,-4,0),-2,1); v=.34+np.clip(q*1.5,0,.34)+d*3.4; e=m&~np.roll(m,2,0); v=np.where(e,v+.22,v); o=cv(w,h); o[m,:3]=ramp_at(cols,v,bayer(h,w),.6)[m]; o[m,3]=255; return o
