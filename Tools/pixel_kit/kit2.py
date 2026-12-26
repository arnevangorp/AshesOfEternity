"""Houses, trees and small things in more detail. Everything faces the player."""
from kit import *
import kit as K1
IRON=ramp('2a2636','4a465e','74708a','a8a6b8'); BRICK=ramp('6a4248','8a564e','a87060')
def shade(c,f): return tuple(int(max(0,min(255,v*f))) for v in c)
# ---------------------------------------------------------------- thatch in bundles
def thatch_tex(w,h,seed,rh=6,moss=.0):
    """h rows of overlapping straw bundles, light from the upper left"""
    q=rnd(seed); o=np.zeros((h,w,3),np.uint8); o[:]=THATCH[1]
    for r_ in range(h//rh,-1,-1):
        y0=r_*rh; x=-q.randint(0,5)
        while x<w:
            bw=q.randint(4,8); t=q.choice([-1,0,0,0,0,1]); drop=q.randint(0,3)
            for xx in range(bw):
                for yy in range(rh+drop+1):
                    X,Y=x+xx,y0+yy
                    if not(0<=X<w and 0<=Y<h): continue
                    k=3 if yy<2 else 3 if xx<bw*.55 else 2
                    if xx==bw-1: k=1
                    if yy>=rh+drop-1: k=1 if xx%2 else 2
                    if yy==1 and xx in(1,2): k=4
                    if (xx*3+yy+r_)%7==0 and yy>1: k-=1
                    o[Y,X]=THATCH[max(0,min(4,k+t if yy<rh+drop-1 else k))]
            x+=bw
    if moss:
        n=q.rand(h//5+2,w//7+2)
        for y in range(h):
            for x in range(w):
                if n[y//5,(x+y//5*3)%w//7]<moss and (x*7+y*3)%5: o[y,x]=LEAF[2 if (x+y*2)%5 else 3]
    return o
def stones(o,x0,y0,x1,y1,seed=1,bh=5):
    """irregular fieldstone"""
    q=rnd(seed); rect(o,x0,y0,x1,y1,STONE[0]); y=y0
    while y<y1:
        h=min(bh+q.randint(-1,2),y1-y); x=x0-q.randint(0,4)
        while x<x1:
            w=q.randint(5,11); k=q.choice([1,2,2,3]); a,b=max(x0,x),min(x1,x+w-1)
            if b>a: rect(o,a,y,b,y+h-1,STONE[k]); rect(o,a,y,b,y+1,STONE[min(4,k+1)]); rect(o,b-1,y+1,b,y+h-1,STONE[k-1]); 
            x+=w
        y+=h
def plaster(o,x0,y0,x1,y1,seed=1,dark=0):
    q=rnd(seed); rect(o,x0,y0,x1,y1,WALL[3-dark]); 
    for _ in range((x1-x0)*(y1-y0)//46): x,y=q.randint(x0,max(x0+1,x1-4)),q.randint(y0,y1-1); rect(o,x,y,min(x1,x+q.randint(2,5)),y+1,WALL[2-dark])
    rect(o,x0,y0,x1,y0+4,WALL[1]); rect(o,x0,y0+4,x1,y0+6,WALL[2-dark])       # shadow of the eave
    if x1-x0>14 and q.rand()<.75:                                                    # plaster has fallen off: bricks
        a=q.randint(x0+1,x1-11); b=q.randint(y0+10,max(y0+11,y1-9))
        for j in range(3):
            w=[7,10,6][j]; rect(o,a+[1,0,2][j],b+j*3,min(x1-1,a+[1,0,2][j]+w),b+j*3+3,BRICK[0]); [rect(o,xx,b+j*3,min(x1-1,xx+3),b+j*3+2,BRICK[1+(xx+j)%2]) for xx in range(a+[1,0,2][j]+(j%2),min(x1-2,a+[1,0,2][j]+w-1),4)]
def post(o,x0,y0,x1,y1): rect(o,x0,y0,x1,y1,WOOD[2]); rect(o,x0,y0,x0+1,y1,WOOD[3]); rect(o,x1-1,y0,x1,y1,WOOD[1]); [dot(o,x0+1+(y//5)%max(1,x1-x0-2),y,WOOD[1]) for y in range(int(y0)+3,int(y1),5)]
def window(o,x,y,w=15,h=14,shut=True,box=False,broken=False):
    rect(o,x-2,y-2,x+w+2,y+h+2,WOOD[1]); rect(o,x-2,y-2,x+w+2,y-1,WOOD[3]); rect(o,x,y,x+w,y+h,FIRE[2])
    for yy in range(h):
        for xx in range(w): d=math.hypot((xx-w*.45)/w,(yy-h*.6)/h); dot(o,x+xx,y+yy,FIRE[4] if d<.16 else FIRE[3] if d<.42 else FIRE[2])
    rect(o,x+w//2,y,x+w//2+1,y+h,WOOD[1]); rect(o,x,y+h//2,x+w,y+h//2+1,WOOD[1]); rect(o,x,y,x+w,y+1,WOOD[0])
    if broken: line(o,(x-1,y+3),(x+w,y+8),WOOD[2],3); line(o,(x-1,y+2),(x+w,y+7),WOOD[3])
    if shut:
        for s,xx in((0,x-9),(1,x+w+3)):
            rect(o,xx,y-1,xx+6,y+h+1,CLOTH[1]); rect(o,xx,y-1,xx+1,y+h+1,CLOTH[2]); [rect(o,xx+1,yy,xx+6,yy+1,CLOTH[0]) for yy in range(y+2,y+h,3)]; dot(o,xx+(5 if s==0 else 0),y+2,IRON[3])
    rect(o,x-3,y+h+2,x+w+3,y+h+4,WOOD[3]); rect(o,x-3,y+h+4,x+w+3,y+h+5,WOOD[0])
    if box:
        rect(o,x-2,y+h+3,x+w+2,y+h+7,WOOD[2]); rect(o,x-2,y+h+6,x+w+2,y+h+7,WOOD[0])
        for i,xx in enumerate(range(x-1,x+w+1,2)): dot(o,xx,y+h+1,LEAF[3]); dot(o,xx+1,y+h+2,LEAF[2]); dot(o,xx,y+h-(i%2),[LILAC[3],LILAC[2],FIRE[1]][i%3])
def door(o,x,y1,w=17,h=31):
    y=y1-h; rect(o,x-3,y-3,x+w+3,y1,WOOD[1]); rect(o,x-3,y-3,x+w+3,y-2,WOOD[4]); rect(o,x-3,y-2,x+w+3,y-1,WOOD[3]); rect(o,x-3,y-2,x-2,y1,WOOD[3])
    for xx in range(w): k=2 if xx%4 else 0; k=3 if xx%4==1 else k; rect(o,x+xx,y,x+xx+1,y1,WOOD[k])
    rect(o,x,y,x+w,y+2,WOOD[0])
    for yy in(y+6,y1-8): rect(o,x,yy,x+w-4,yy+2,IRON[1]); rect(o,x,yy,x+w-4,yy+1,IRON[2]); dot(o,x+2,yy,IRON[3]); dot(o,x+8,yy,IRON[3])
    rect(o,x+w-5,y+15,x+w-3,y+18,THATCH[4]); rect(o,x+w-5,y+17,x+w-3,y+18,THATCH[2])
    rect(o,x-4,y1,x+w+4,y1+3,STONE[3]); rect(o,x-4,y1,x+w+4,y1+1,STONE[4]); rect(o,x-6,y1+3,x+w+6,y1+7,STONE[2]); rect(o,x-6,y1+3,x+w+6,y1+4,STONE[3]); rect(o,x-6,y1+6,x+w+6,y1+7,STONE[0])
def lantern(o,x,y): rect(o,x,y-3,x+4,y-2,IRON[1]); dot(o,x+1,y-1,IRON[1]); rect(o,x,y,x+4,y+5,FIRE[3]); dot(o,x+1,y+2,FIRE[4]); rect(o,x,y+5,x+4,y+6,IRON[1]); rect(o,x,y,x+4,y+1,IRON[1])
def chimney(o,x,y,h=26,w=14):
    stones(o,x,y,x+w,y+h,x,4); rect(o,x+w-3,y,x+w,y+h,STONE[1]); rect(o,x-2,y-4,x+w+2,y,STONE[3]); rect(o,x-2,y-4,x+w+2,y-3,STONE[4]); rect(o,x-2,y-1,x+w+2,y,STONE[0]); rect(o,x+2,y-4,x+w-2,y-3,STONE[0])
def roof_side(o,x0,x1,y0,y1,seed,inset=9,moss=.05,patch=None):
    """roof with the long side to the viewer: a trapezium, wider below"""
    tex=thatch_tex(x1-x0+40,y1-y0+12,seed,6,moss); q=rnd(seed+9)
    for y in range(y0,y1):
        t=(y-y0)/(y1-y0); a=int(x0+inset*(1-t)); b=int(x1-inset*(1-t))
        for x in range(a,b): c=tuple(tex[y-y0,x-x0+10]); e=min(x-a,b-1-x); c=shade(c,1.1) if x-a<2 else shade(c,.74) if b-x<4 else shade(c,.9) if b-x<10 else c; dot(o,x,y,c)
    for x in range(x0,x1): L=q.randint(1,5); [dot(o,x,y1+k,THATCH[1 if k==L-1 or x%3==0 else 2]) for k in range(L)]      # straw hangs over
    for x in range(x0+inset-2,x1-inset+2):                                                                                   # ridge with bindings
        for k in range(7): dot(o,x,y0-4+k,THATCH[[3,4,4,3,2,2,1][k] if x%11 not in(0,1) else [2,1,2,1,1,1,0][k]])
    if patch:
        a,b,c,d,kind=patch; C_=CLOTH if kind=='cloth' else None
        for y in range(c,d):
            for x in range(a+(y//4%2),b-(y//5%2)):
                if kind=='cloth': k=2 if (x-a)%9>1 else 1; k=3 if (y-c)<2 else k; k=0 if y>=d-1 else k; dot(o,x,y,CLOTH[k])
                else: k=3 if (y-c)%6==0 else 1 if (y-c)%6==5 else 2; dot(o,x,y,WOOD[k])
        [dot(o,xx,yy,LINEN[3]) for xx,yy in((a+1,c+1),(b-3,c+1),(a+1,d-3),(b-3,d-3))] if kind=='cloth' else [dot(o,xx,yy,IRON[3]) for yy in range(c+2,d,6) for xx in(a+2,b-3)]
def house_front(w=86,seed=1,doorx=.62,wins=(.2,),patch=None,chim=.3,box=True,wh=37,rh=42,awning=False,moss=.06,shut=True,broken=False,lamp=True):
    """long side to the viewer"""
    m=12; o=cv(w+m*2+(28 if awning else 0),rh+wh+34); x0,x1=m,m+w; yt=22; ye=yt+rh; yb=ye+wh-6
    if chim is not None and chim<0: pass
    plaster(o,x0,ye-6,x1,yb-5,seed); stones(o,x0,yb-8,x1,yb,seed+3,4)
    dx=int(x0+w*doorx)-8
    for a in(x0,x1-4): post(o,a,ye-6,a+4,yb)
    post(o,x0,ye-6,x1,ye-1)
    for a in(dx-7,dx+21): post(o,a,ye-3,a+4,yb-6)
    for f in wins:
        a=int(x0+w*f)-7; window(o,a,ye+3,15,14,shut,box,broken)
    if (dx-7)-(x0+4)>44: line(o,(x0+5,yb-9),(x0+13,ye+2),WOOD[2],3); line(o,(x0+4,yb-9),(x0+12,ye+2),WOOD[3])
    door(o,dx,yb); 
    if lamp: lantern(o,dx+23,ye+7)
    if chim is not None: chimney(o,int(x0+w*chim),6,26)
    roof_side(o,x0-8,x1+8,yt,ye,seed,8,moss,(x0+int(patch[0]*w),x0+int(patch[1]*w),yt+patch[2],yt+patch[3],patch[4]) if patch else None)
    if chim is not None: c=int(x0+w*chim); chimney(o,c,6,20)
    if awning:
        for y in range(16):
            for x in range(30): dot(o,x1+2+x,ye+2+y+x//5,LINEN[3 if y<4 else 1 if x%8==0 else 2])
        for x in range(0,30,5): rect(o,x1+2+x,ye+18+x//5,x1+5+x,ye+20+x//5,LINEN[1])
        beam(o,x1+27,ye+12,yb+1,3); beam(o,x1+3,ye+18,yb,3,False); cr=crate(15); paste(o,cr,x1+9,yb-17)
    return outline(o)
def house_gable(w=66,seed=1,chim=True,patch=False,win=True,wh=36,rh=50,wood=True):
    """gable to the viewer: two steep roof halves"""
    m=16; o=cv(w+m*2,rh+wh+26); cx=m+w//2; yt=14; ye=yt+rh; yb=ye+wh-6; x0,x1=m,m+w
    if chim: chimney(o,cx+13,2,30,13)
    plaster(o,x0,ye-4,x1,yb-5,seed); stones(o,x0,yb-8,x1,yb,seed+3,4)
    for y in range(yt+4,ye+1):                                                                     # gable boards
        t=(y-yt)/rh; a=int(cx-(w/2)*t); b=int(cx+(w/2)*t)
        for x in range(a,b): k=2 if (x-x0)%6 else 0; k=3 if (x-x0)%6==1 else k; k=max(0,k-1) if y<yt+16 else k; dot(o,x,y,WOOD[k])
    post(o,x0,ye-5,x1,ye); post(o,x0,ye-3,x0+4,yb); post(o,x1-4,ye-3,x1,yb)
    rect(o,cx-8,ye-25,cx+8,ye-11,WOOD[1]); rect(o,cx-6,ye-23,cx+6,ye-13,FIRE[2]); rect(o,cx-4,ye-21,cx+3,ye-15,FIRE[3]); rect(o,cx,ye-23,cx+1,ye-13,WOOD[1]); rect(o,cx-6,ye-18,cx+6,ye-17,WOOD[1]); rect(o,cx-9,ye-11,cx+9,ye-9,WOOD[3])
    dx=cx-8 if not win else cx+3; door(o,dx,yb)
    if win: window(o,x0+12,ye+7,14,13,False,True)
    else: lantern(o,dx+23,ye+7)
    tex=thatch_tex(160,150,seed,6,.05)
    for side in(-1,1):                                                                              # roof halves: bands along the slope
        L=math.hypot(w/2+13,rh+11); d=((w/2+13)/L*side,(rh+11)/L); n=(d[1]*side*-1,abs(d[0]))
        for t in np.arange(0,L,.5):
            for v in np.arange(-13,1,.5):
                x=cx+d[0]*t+(-side)*0+n[0]*v*-1*(-1); y=yt-3+d[1]*t+v*abs(d[0])*1.0; x=cx+d[0]*t+side*(-v)*d[1]*.0; y=yt-3+d[1]*t+v
                c=tuple(tex[int(t)%150,int(v+13)*2%160]); c=shade(c,1.08) if v<-11 else shade(c,.62) if v>-2 else c; c=shade(c,.86) if side>0 else c; dot(o,round(x),round(y),c)
        ex,ey=cx+d[0]*L,yt-3+d[1]*L
        for k in range(6): rect(o,ex-2+(k if side<0 else -k)*.4,ey-13+k*2,ex+2+(k if side<0 else -k)*.4,ey-11+k*2,THATCH[2 if k%2 else 3])
    rect(o,cx-4,yt-18,cx+5,yt-12,THATCH[3]); rect(o,cx-4,yt-18,cx+5,yt-17,THATCH[4]); rect(o,cx-4,yt-13,cx+5,yt-12,THATCH[1])
    if patch:
        for y in range(16):
            for x in range(18): X=cx-34+x-y*0; Y=yt+22+y-int(x*1.35)+8; dot(o,X,Y,CLOTH[1 if x%8==0 or y==15 else 3 if y<2 else 2])
    return outline(o)
def woodpile(n=6):
    o=cv(34,20)
    for r_ in range(3):
        for i in range(n-r_):
            x,y=3+i*5+r_*2,15-r_*5
            for yy in range(-3,3):
                for xx in range(-3,3):
                    e=math.hypot(xx+.5,yy+.5)
                    if e<3: dot(o,x+xx,y+yy,THATCH[4] if e<1 else THATCH[3] if e<2 else WOOD[2])
    return outline(o)
def laundry(w=62):
    o=cv(w,44); beam(o,1,0,43,3); beam(o,w-4,0,43,3); [dot(o,x,4+int(4*math.sin((x-3)/(w-6)*math.pi)),LINEN[1]) for x in range(3,w-3)]
    for x0,ww,hh,c in((9,11,15,LINEN),(24,8,11,CLOTH),(36,13,13,LINEN)):
        for x in range(ww):
            y0=5+int(4*math.sin((x0+x-3)/(w-6)*math.pi))
            for y in range(hh-(x%4==0)): dot(o,x0+x,y0+y,c[1 if x%5==4 else 3 if y<2 else 2])
    return outline(o)
def sign():
    o=cv(26,32); beam(o,11,4,32,4); rect(o,1,5,24,14,WOOD[3]); rect(o,1,5,24,6,WOOD[4]); rect(o,1,13,24,14,WOOD[1]); dot(o,24,9,WOOD[3]); [rect(o,x,8,x+3,9,WOOD[1]) for x in(4,9,14)]; [rect(o,x,11,x+4,12,WOOD[1]) for x in(5,12)]; return outline(o)
# ---------------------------------------------------------------- nature with real leaves
def leaf(h=104,seed=1,w=None):
    q=rnd(seed); w=w or int(h*.9); o=cv(w,h); c=w//2; ch=int(h*.68)
    for y in range(int(h*.45),h):
        t=(y-h*.45)/(h*.55); hw=4+(1-t)*.6+max(0,t-.8)*22
        for x in range(int(-hw),int(hw)+1): k=3 if x<-hw*.45 else 2 if x<hw*.2 else 1; k=0 if (x*2+y//3)%7==0 else k; dot(o,c+x+int(2*math.sin(y*.09+seed)),y,TRUNK[k])
    for s_ in(-1,1): line(o,(c,int(h*.68)),(c+s_*int(w*.27),int(h*.45)),TRUNK[1],4); line(o,(c-1,int(h*.68)),(c+s_*int(w*.27)-1,int(h*.45)),TRUNK[2],2)
    bl=[]
    for i in range(int(17+h/10)): a=q.rand()*6.28; r=q.rand()**.55; bl.append((c+math.cos(a)*r*(w*.34),ch*.5+math.sin(a)*r*(ch*.36),q.uniform(.12,.19)*w))
    bl.sort(key=lambda b:b[1])
    def stamp(x,y,k):       # one small leaf spray
        for a,b,d in((0,0,0),(1,0,0),(2,0,0),(1,-1,1),(0,1,-1),(3,1,-1),(2,1,0)): 
            X,Y=int(x)+a,int(y)+b
            if 0<=X<w and 0<=Y<h and o[Y,X,3]: dot(o,X,Y,LEAF[max(0,min(4,k+d))])
    for bx,by,R in bl:
        for y in range(int(by-R),int(by+R)+1):
            for x in range(int(bx-R),int(bx+R)+1):
                a=math.atan2(y-by,x-bx); d=math.hypot((x-bx)/R,(y-by)/(R*.86))+.13*math.sin(a*8+bx)+.05*math.sin(a*17)
                if d<=1: l=-(x-bx)/R*.4-(y-by)/R*.9; dot(o,x,y,LEAF[2 if l>.15 else 1 if l>-.55 else 0])
        for _ in range(int(R*R/5.5)):
            a=q.rand()*6.28; r=math.sqrt(q.rand())*.92; x,y=bx+math.cos(a)*r*R,by+math.sin(a)*r*R*.84; l=-math.cos(a)*r*.4-math.sin(a)*r*.9
            stamp(x-1,y,4 if l>.62 else 3 if l>.22 else 2 if l>-.25 else 1 if l>-.6 else 0)
    return outline(o,H('1f2a30'))
def pine(h=92,seed=1):
    q=rnd(seed); w=int(h*.64); o=cv(w,h); c=w//2; tr=int(h*.12); bot=h-tr
    for x in range(-4,4): [dot(o,c+x,y,TRUNK[0 if (x+y//4)%4==0 else 2 if x<-1 else 1]) for y in range(h-tr-8,h)]
    T_=max(6,h//11)
    for t in range(T_-1,-1,-1):
        y1=int(bot*(t+1)/T_)+3; hw=(w/2-2)*((t+1)/T_)**.9; y0=max(0,int(y1-bot/T_*1.75)); n=max(3,int(hw*2/4.2))
        for i in range(n):                                   # hanging branches, outer ones first
            u=(i/(n-1)*2-1); bx=c+u*hw+q.uniform(-1,1); by=y1-abs(u)**1.6*hw*.12+q.uniform(-2,1.5); sx=c+u*hw*.18; L=max(3,int(by-y0))
            for s in range(L*2):
                f=s/(L*2); x=sx+(bx-sx)*f**.8; y=y0+(by-y0)*f; ww=1.1+2.4*f
                for a in range(int(-ww),int(ww)+1):
                    k=1 if f<.35 else 2 if u<.35 else 1; k=3 if f>.72 and a<=0 and u<.45 else k; k=4 if f>.86 and a<0 and u<-.1 else k; k=0 if f<.16 or (a>=int(ww) and f<.9) else k
                    dot(o,x+a,y,PINE[k])
    return outline(o,H('141a2b'))
def reeds(seed=0):
    q=rnd(seed); o=cv(16,20)
    for i in range(6): x=2+i*2.3; h=q.randint(9,18); [dot(o,x+(1 if y>h*.7 and i>2 else 0),19-y,GRASS[3 if y>h*.5 else 1]) for y in range(h)]; rect(o,x,19-h,x+2,23-h,TRUNK[2]) if i%2 else None
    return outline(o,H('26303a'))
def pebble(seed=0): q=rnd(seed); w,h=q.randint(4,9),q.randint(3,6); o=cv(w,h); rect(o,1,0,w-1,h,ROCK[2]); rect(o,0,1,w,h-1,ROCK[2]); rect(o,1,0,w-2,1,ROCK[4]); rect(o,0,1,2,2,ROCK[3]); rect(o,1,h-1,w-1,h,ROCK[0]); return o
