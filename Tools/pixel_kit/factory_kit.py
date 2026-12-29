"""Pieces for the factory of the volcano: brick, bronze and violet iron, fire behind every grille. No picture is read."""
from ash_kit import *
IR=ramp('271b34','3d2d4a','594663','7a6684','a08cab','c8b8cc'); BZ=ramp('3e2230','6a3a3c','95593f','c08450','e4b273'); BR=ramp('35202f','4e2e3a','6e4042','8c5448','ac6e54'); FL=ramp('43334c','58465e','6d5a72','806c84','9a869e'); GL=[FIRE[0],FIRE[1],FIRE[2],FIRE[3],FIRE[4]]
def bricks_(o,x0,y0,x1,y1,seed=1,c=BR,dark=0.):
    x0,y0,x1,y1=map(int,(x0,y0,x1,y1)); r=rnd(seed); rect(o,x0,y0,x1,y1,c[1])
    for j,y in enumerate(range(y0,y1,6)):
        x=x0-(j%2)*6
        while x<x1: k=2 if r.rand()<.72 else 3 if r.rand()<.5 else 1; a,b=max(x0,x),min(x1,x+11); (b>a) and (rect(o,a,y,b,min(y1,y+5),c[k]),rect(o,a,y,b,y+1,c[min(4,k+1)])); x+=12
    if dark: o[y0:y1,x0:x1,:3]=mix(o[y0:y1,x0:x1,:3].astype(float),c[0],dark).astype(np.uint8)
def plates(o,x0,y0,x1,y1,seed=1,c=IR,k=(1,2),w=26,h=30):
    """wall of riveted iron plates"""
    r=rnd(seed)
    for j,y in enumerate(range(int(y0),int(y1),h)):
        x=int(x0)-(j%2)*w//2
        while x<x1:
            a,b,e=max(int(x0),x),min(int(x1),x+w),min(int(y1),y+h)
            if b>a: q=c[k[r.randint(len(k))]]; rect(o,a,y,b,e,q); rect(o,a,y,b,y+1,mixc(q,c[3],.6)); rect(o,a,e-1,b,e,c[0]); rect(o,b-1,y,b,e,c[0]); [dot(o,xx,yy,mixc(q,c[4],.5)) for xx in(a+2,b-4) for yy in(y+3,e-4)]
            x+=w
def floorplates(o,x0,y0,x1,y1,seed=1):
    r=rnd(seed)
    for j,y in enumerate(range(int(y0),int(y1),16)):
        for x in range(int(x0)-(j%2)*12,int(x1),24):
            a,b,e=max(int(x0),x),min(int(x1),x+24),min(int(y1),y+16)
            if b>a: q=FL[2] if r.rand()<.6 else FL[3] if r.rand()<.5 else mixc(FL[1],FL[2],.5); rect(o,a,y,b,e,q); rect(o,a,y,b,y+1,FL[4] if r.rand()<.5 else FL[3]); rect(o,a,e-1,b,e,FL[1]); rect(o,b-1,y,b,e,FL[1]); (r.rand()<.4) and [dot(o,a+3+i*3,y+5+(i%2)*4,FL[4]) for i in range(5)]
def girder(o,x0,y,x1,h=7,c=BZ): rect(o,x0,y,x1,y+h,c[2]); rect(o,x0,y,x1,y+2,c[4]); rect(o,x0,y+2,x1,y+3,c[3]); rect(o,x0,y+h-1,x1,y+h,c[0]); [dot(o,x,y+4,c[4]) for x in range(int(x0)+5,int(x1),11)]
def pillar_(o,x,y0,y1,w=9,c=BZ): rect(o,x,y0,x+w,y1,c[2]); rect(o,x,y0,x+2,y1,c[3]); rect(o,x+w-2,y0,x+w,y1,c[1]); [(rect(o,x-1,y,x+w+1,y+3,c[3]),rect(o,x-1,y+2,x+w+1,y+3,c[0])) for y in range(int(y0),int(y1)-2,38)]; rect(o,x-2,y1-5,x+w+2,y1,c[2]); rect(o,x-2,y1-5,x+w+2,y1-4,c[4])
def truss(o,x0,y,x1,h=12,c=BZ):
    for i,x in enumerate(range(int(x0),int(x1)-3,12)): line(o,(x,y+2 if i%2 else y+h-2),(min(x1-1,x+12),y+h-2 if i%2 else y+2),c[2],2)
    for yy in(y,y+h-2): rect(o,x0,yy,x1,yy+3,c[3]); rect(o,x0,yy,x1,yy+1,c[4]); rect(o,x0,yy+2,x1,yy+3,c[1])
def pane(o,x,y,w=16,h=14,lit=1,seed=1):
    rect(o,x-2,y-2,x+w+2,y+h+2,BZ[1]); rect(o,x-2,y-2,x+w+2,y-1,BZ[3]); r=rnd(seed); 
    for i in range(2):
        for j in range(2): a,b=x+i*w//2,y+j*h//2; q=(GL[3] if r.rand()<.6 else GL[2]) if lit else IR[1]; rect(o,a,b,a+w//2-1,b+h//2-1,q); rect(o,a,b,a+w//2-1,b+1,GL[4] if lit else IR[3])
def pipe(o,p,w=9,c=IR,hot=()):
    """round pipe along straight pieces, with collars; hot = places where it glows"""
    for (x0,y0),(x1,y1) in zip(p,p[1:]):
        if y0==y1:
            a,b=min(x0,x1)-w/2,max(x0,x1)+w/2
            for i in range(w): k=(4,5,4,3,3,2,2,1,1,0,0,0)[int(i*9/w)]; rect(o,a,y0-w/2+i,b,y0-w/2+i+1,c[min(k,len(c)-1)])
        else:
            a,b=min(y0,y1)-w/2,max(y0,y1)+w/2
            for i in range(w): k=(3,4,5,4,3,2,2,1,1,0)[int(i*9/w)]; rect(o,x0-w/2+i,a,x0-w/2+i+1,b,c[min(k,len(c)-1)])
    for i,(x,y) in enumerate(p[1:-1],1):                             # elbows
        rect(o,x-w/2-1,y-w/2-1,x+w/2+1,y+w/2+1,c[2]); rect(o,x-w/2-1,y-w/2-1,x+w/2+1,y-w/2,c[5]); rect(o,x-w/2-1,y-w/2-1,x-w/2,y+w/2+1,c[4]); rect(o,x-w/2-1,y+w/2,x+w/2+1,y+w/2+1,c[0]); rect(o,x-2,y-2,x+1,y+1,c[3])
    for (x0,y0),(x1,y1) in zip(p,p[1:]):
        L=abs(x1-x0)+abs(y1-y0)
        for t in ([.5] if L<90 else [.33,.67]):
            x,y=x0+(x1-x0)*t,y0+(y1-y0)*t
            if L<34: continue
            if y0==y1: rect(o,x-2,y-w/2-1,x+3,y+w/2+1,c[3]); rect(o,x-2,y-w/2-1,x+3,y-w/2+1,c[5]); rect(o,x+2,y-w/2-1,x+3,y+w/2+1,c[0])
            else: rect(o,x-w/2-1,y-2,x+w/2+1,y+3,c[3]); rect(o,x-w/2-1,y-2,x-w/2+1,y+3,c[5]); rect(o,x-w/2-1,y+2,x+w/2+1,y+3,c[0])
    for x,y in hot: rect(o,x-w/2,y-3,x+w/2,y+3,GL[2]); rect(o,x-w/2,y-1,x+w/2,y+1,GL[3]); rect(o,x-w/2,y+2,x+w/2,y+3,GL[1])
def stack(w=22,h=110,seed=1,smoke=True):
    """chimney with glowing rings"""
    W=w+56; o=cv(W,h+56); x=8; y=h+55; 
    if smoke:
        r=rnd(seed); Y,X=grid(o); 
        for i in (5,4,3,2,1,0): cx,cy,R=x+w/2+2+i*i*1.0+r.randint(-1,2),50-i*7.4,6.5+(2.2 if i in(2,3) else 1 if i<5 else -1); m=((X-cx)/(R*1.3))**2+((Y-cy)/R)**2<1; tone(o,m,.98-(Y-cy+R)/(R*2)*.75-(X-cx)/R*.14,ramp('5e4056','7c586c','9c7a8c','bc9eaa'),seed+i,.16)
    for i in range(w): k=(2,3,4,3,3,2,2,2,1,1)[int(i*10/w)]; rect(o,x+i,y-h,x+i+1,y,BR[k])
    for j,yy in enumerate(range(y-h+16,y,8)): rect(o,x,yy,x+w,yy+1,BR[1])
    for yy in(y-h,y-h+24): rect(o,x-2,yy,x+w+2,yy+7,BZ[2]); rect(o,x-2,yy,x+w+2,yy+2,BZ[4]); rect(o,x-2,yy+6,x+w+2,yy+7,BZ[0]); rect(o,x+1,yy+2,x+w-1,yy+5,GL[2]); rect(o,x+3,yy+3,x+w-5,yy+4,GL[3])
    rect(o,x-3,y-7,x+w+3,y,BZ[1]); rect(o,x-3,y-7,x+w+3,y-5,BZ[3]); return o
def tank(w=54,h=96,seed=1):
    o=cv(w+12,h+30); x=6; y=h+29; Y,X=grid(o); m=(X>=x)&(X<x+w)&(Y>=30)&(Y<y); d=((X-x-w/2)/(w/2.))**2+((Y-30)/16.)**2<1; d&=Y<=30; v=.80-np.abs((X-x)/w-.28)*1.05; tone(o,m,v,IR,seed,.05); tone(o,d,v+.08-(30-Y)/70.,IR,seed+1,.05)
    for yy in(30,30+(h-30)//2,y-6): rect(o,x-2,yy,x+w+2,yy+5,IR[2]); rect(o,x-2,yy,x+w+2,yy+1,IR[5]); rect(o,x-2,yy+4,x+w+2,yy+5,IR[0]); [dot(o,xx,yy+2,IR[4]) for xx in range(x+2,x+w,7)]
    rect(o,x+w//2-4,46,x+w//2+4,y-16,IR[0]); rect(o,x+w//2-3,47,x+w//2+3,y-17,GL[2]); rect(o,x+w//2-1,47,x+w//2+1,y-17,GL[3]); rect(o,x+w//2-3,5,x+w//2+3,16,IR[3]); rect(o,x+w//2-3,5,x+w//2-2,16,IR[5]); return outline(o)
def mouth(o,cx,y,w=58,h=58,k=0):
    """mouth of a furnace in a frame of brick"""
    bricks_(o,cx-w/2-12,y-h-14,cx+w/2+12,y,int(cx)); rect(o,cx-w/2-15,y-h-19,cx+w/2+15,y-h-12,BZ[2]); rect(o,cx-w/2-15,y-h-19,cx+w/2+15,y-h-17,BZ[4]); rect(o,cx-w/2-15,y-h-13,cx+w/2+15,y-h-12,BZ[0]); Y,X=grid(o); f=lambda q:(np.abs(X-cx)<w/2+q)&(Y<y)&(Y>y-h-q)&(((X-cx)/(w/2+q))**2+(np.clip(y-h*.45-Y,0,999)/(h*.55+q))**2<1); a=f(5); o[a]=(*BZ[1],255); a=f(3)&(X<cx+w*.4); o[a]=(*BZ[3],255); m=f(0); z=np.hypot((X-cx)/(w*.62),(y-6-Y)/(h*1.0)); tone(o,m,1.16-z+np.sin(X*.7+Y*.2+k)*.05,GL,k+3,.14); [rect(o,x,y-9,x+3,y,BZ[0]) for x in range(int(cx-w/2)+4,int(cx+w/2)-2,9)]
def smelter(w=118,h=78,stacks=2,seed=1):
    """furnace house outside: brick, a fire you can see from the sea, chimneys"""
    o=cv(w+30,h+190); y=h+189; x=10
    for i in range(stacks): s=stack(20,96,seed+i); paste(o,s,int(x+14+i*(w-56)),y-h-s.shape[0]+20)
    bricks_(o,x,y-h,x+w,y,seed); rect(o,x+w-9,y-h,x+w,y,BR[1]); [rect(o,x+w-9,yy,x+w,yy+1,BR[0]) for yy in range(y-h,y,6)]; rect(o,x-5,y-h-9,x+w+5,y-h+2,IR[3]); rect(o,x-5,y-h-9,x+w+5,y-h-6,IR[5]); rect(o,x-5,y-h,x+w+5,y-h+2,IR[0]); [dot(o,xx,y-h-3,IR[1]) for xx in range(x,x+w,10)]; mouth(o,x+w/2-2,y,54,54,seed); return outline(o)
def lamppost():
    o=cv(20,56); rect(o,8,16,12,55,BZ[1]); rect(o,8,16,9,55,BZ[3]); rect(o,5,52,15,56,BZ[2]); rect(o,5,4,15,17,BZ[1]); rect(o,6,6,14,15,GL[3]); rect(o,8,7,12,13,GL[4]); rect(o,4,2,16,5,BZ[3]); rect(o,4,2,16,3,BZ[4]); rect(o,8,0,12,2,BZ[2]); return outline(o)
def gear(R=26,f=0,c=BZ):
    o=cv(R*2+8,R*2+8); Y,X=grid(o); cx=cy=R+4; d=np.hypot(X+.5-cx,Y+.5-cy); a=np.arctan2(Y+.5-cy,X+.5-cx)+f*math.pi/40; teeth=(np.cos(a*10)>.1); m=(d<R-4)|((d<R)&teeth); hole_=(d<R-9)&(d>9)&~(np.abs(np.sin(a*2.5))<.28*(12/np.maximum(d,6))); m&=~hole_; tone(o,m,.62-(X-cx)/R*.24-(Y-cy)/R*.3,c,3,.08); e=(d<9)&(d>4); o[e]=(*c[4],255); o[d<4]=(*c[0],255); return outline(o)
def boiler(w=96,h=66):
    """lying boiler with a window on the fire"""
    o=cv(w+14,h+16); x=6; y=h+15; Y,X=grid(o); m=(X>=x)&(X<x+w)&(Y>=8)&(Y<y-12); v=.88-np.abs((Y-8)/(h-6)-.22)*1.1; tone(o,m,v,IR,2,.05)
    for xx in range(x,x+w,16): rect(o,xx,6,xx+4,y-11,IR[2]); rect(o,xx,6,xx+1,y-11,IR[4]); rect(o,xx+3,6,xx+4,y-11,IR[0])
    rect(o,x+w//2-20,24,x+w//2+20,48,BZ[1]); rect(o,x+w//2-20,24,x+w//2+20,26,BZ[4]); rect(o,x+w//2-17,28,x+w//2+17,45,GL[1]); rect(o,x+w//2-14,31,x+w//2+14,45,GL[2]); rect(o,x+w//2-9,36,x+w//2+9,45,GL[3]); [rect(o,xx,28,xx+2,45,BZ[0]) for xx in range(x+w//2-12,x+w//2+15,8)]; [rect(o,xx,y-13,xx+9,y,IR[1]) for xx in(x+6,x+w-16)]; return outline(o)
def conveyor(w=150,k=0,rise=0):
    """belt with pieces of glowing iron. rise = pixels it climbs to the right"""
    o=cv(w+4,36+abs(rise)); f=lambda x:(rise if rise>0 else 0)-rise*x/w
    for x in range(w): y=16+f(x); rect(o,2+x,y,3+x,y+3,IR[4] if (x+k)%9<5 else IR[3]); rect(o,2+x,y+3,3+x,y+9,IR[2]); rect(o,2+x,y+9,3+x,y+10,IR[0])
    for x in range(6,w-2,14): y=int(16+f(x)); rect(o,2+x-2,y+4,2+x+3,y+8,BZ[3]); rect(o,2+x-2,y+4,2+x+1,y+5,BZ[4])
    for x in range(12,w-6,48): y=int(25+f(x)); rect(o,x,y,x+4,o.shape[0],BZ[1]); rect(o,x,y,x+1,o.shape[0],BZ[3])
    for x in range(8,w-12,20): y=int(16+f(x+5)); rect(o,2+x,y-7,2+x+11,y,GL[2]); rect(o,2+x,y-7,2+x+11,y-5,GL[4]); rect(o,2+x,y-5,2+x+4,y-2,GL[3]); rect(o,2+x,y-1,2+x+11,y,GL[1])
    return outline(o)
def ladle(drop=52,L=70,k=0,pour=True):
    """bucket of molten iron on chains, it pours"""
    o=cv(76,L+60+drop); cx=38; [KK.chain(o,(cx+s*2,0),(cx+s*24,L),0,False) if 0 else line(o,(cx,0),(cx+s*24,L),IR[3],2) for s in(-1,1)]; rect(o,cx-4,0,cx+5,9,BZ[3]); Y,X=grid(o); m=F.pm(76,L+60+drop,[(cx-28,L),(cx+28,L),(cx+20,L+30),(cx+10,L+37),(cx-10,L+37),(cx-20,L+30)]); tone(o,m,.72-(X-cx)/56.*.7,IR,3,.06); rect(o,cx-30,L-3,cx+30,L+4,BZ[3]); rect(o,cx-30,L-3,cx+30,L-1,BZ[4]); rect(o,cx-24,L-7,cx+24,L-2,GL[3]); rect(o,cx-18,L-9,cx+18,L-6,GL[4]); rect(o,cx-24,L+16,cx+24,L+20,BZ[2]); 
    if pour: paste(o,lavafall(12,drop+20,k),cx-12,L+32)
    else: rect(o,cx-24,L-7,cx+24,L-2,IR[1]); rect(o,cx-18,L-9,cx+18,L-6,IR[2])
    return o
def mold(): o=cv(66,24); rect(o,2,6,64,23,BR[2]); rect(o,2,6,64,9,BR[4]); rect(o,6,8,60,15,GL[2]); rect(o,9,9,56,13,GL[3]); rect(o,18,9,40,12,GL[4]); return outline(o)
def rooftower(w=170,h=84):
    """the high part of the factory: brick, tall windows, iron on top"""
    o=cv(w+20,h+34); x=10; y=h+33; bricks_(o,x,y-h,x+w,y,11); rect(o,x+w-10,y-h,x+w,y,BR[1]); [rect(o,x+w-10,yy,x+w,yy+1,BR[0]) for yy in range(y-h,y,6)]
    for xx in(x-3,x+w//3-4,x+2*w//3-4,x+w-5): pillar_(o,xx,y-h,y,8)
    for i in range(3):
        cx=x+w*(2*i+1)//6; rect(o,cx-15,y-h+18,cx+16,y-12,BZ[1]); rect(o,cx-15,y-h+18,cx+16,y-h+20,BZ[4]); r=rnd(i+3)
        for a in range(4):
            for b in range(6): q=GL[3] if r.rand()<.55 else GL[2] if r.rand()<.7 else GL[1]; rect(o,cx-13+a*7,y-h+22+b*8,cx-13+a*7+6,y-h+22+b*8+7,q); rect(o,cx-13+a*7,y-h+22+b*8,cx-13+a*7+6,y-h+23+b*8,GL[4])
    rect(o,x-7,y-h-10,x+w+7,y-h+2,IR[3]); rect(o,x-7,y-h-10,x+w+7,y-h-7,IR[5]); rect(o,x-7,y-h,x+w+7,y-h+2,IR[0]); [dot(o,xx,y-h-4,IR[1]) for xx in range(x-2,x+w+4,10)]; truss(o,x+8,y-h-24,x+w-8,14); return outline(o)
def crane2(h=118):
    o=cv(150,h+30); y=h+29; bricks_(o,8,y-20,56,y,3); rect(o,5,y-24,59,y-18,IR[3]); rect(o,5,y-24,59,y-22,IR[5])
    for x in(16,42): rect(o,x,34,x+5,y-22,BZ[2]); rect(o,x,34,x+2,y-22,BZ[4])
    for yy in range(38,y-30,16): line(o,(18,yy),(44,yy+14),BZ[1],2); line(o,(44,yy),(18,yy+14),BZ[2],2)
    for i in range(0,96,1): yy=int(34-i*.28); rect(o,26+i,yy,27+i,yy+3,BZ[4]); rect(o,26+i,yy+12-int(i*.08),27+i,yy+14-int(i*.08),BZ[2]); (i%12<2) and rect(o,26+i,yy,27+i,yy+13-int(i*.08),BZ[3])
    line(o,(121,14),(121,72),IR[4],1); line(o,(121,14),(121,72),IR[2],1); c=crate(26); paste(o,c,108,72); return outline(o)
def lever(on=0):
    o=cv(26,34); rect(o,3,20,23,33,IR[2]); rect(o,3,20,23,22,IR[5]); rect(o,3,31,23,33,IR[0]); line(o,(13,22),(20 if on else 6,7),BZ[3],3); rect(o,(18 if on else 3),3,(24 if on else 9),9,H('8fe6ea') if on else GL[1]); rect(o,8,25,18,29,H('8fe6ea') if on else GL[1]); return outline(o)
def irondoor(w=44,h=64,lit=True,shut=False):
    o=cv(w+12,h+10); y=h+9; rect(o,2,4,w+10,y,BZ[1]); rect(o,2,4,w+10,7,BZ[4]); rect(o,2,4,4,y,BZ[3]); rect(o,8,10,w+4,y,H('2a1826')); Y,X=grid(o); m=(X>=9)&(X<w+3)&(Y>=11)&(Y<y)
    if lit: tone(o,m,.4+(Y-10)/h*.7-np.abs(X-w/2-6)/w*.5,[H('5a2a3a'),GL[1],GL[2],GL[3],GL[4]],3,.12)
    if shut: rect(o,9,11,w+3,y,IR[2]); [rect(o,9,yy,w+3,yy+2,IR[0]) for yy in range(18,y,12)]; [rect(o,9,yy+2,w+3,yy+3,IR[4]) for yy in range(18,y,12)]; rect(o,w//2+1,30,w//2+11,40,BZ[3]); rect(o,w//2+4,33,w//2+8,37,GL[2])
    return outline(o)
def railing(L=60):
    o=cv(L,22); 
    for x in range(0,L,14): rect(o,x,2,x+3,22,BZ[2]); rect(o,x,2,x+1,22,BZ[4])
    for y in(3,11): rect(o,0,y,L,y+3,BZ[3]); rect(o,0,y,L,y+1,BZ[4]); rect(o,0,y+2,L,y+3,BZ[1])
    return o
def ladderstairs(w=52,h=150):
    """iron stairs between the floors, seen from the front"""
    o=cv(w+16,h+8); n=h//7
    for i in range(n): y=2+i*h/n; rect(o,8,y,8+w,y+h/n,FL[2 if i%2 else 3]); rect(o,8,y,8+w,y+2,IR[5]); rect(o,8,y+h/n-2,8+w,y+h/n,FL[0])
    for x in(3,8+w): rect(o,x,0,x+5,h+6,BZ[2]); rect(o,x,0,x+2,h+6,BZ[4]); rect(o,x+4,0,x+5,h+6,BZ[0]); [rect(o,x-1,y,x+6,y+4,BZ[3]) for y in range(0,h,28)]
    return o
def ecrystal(seed=1,h=40): return recolor(CK.goldcrystal(h,seed,3),[H('8a2e34'),GL[1],GL[2],GL[3],GL[4]])
def hooks(): o=cv(30,56); [ (line(o,(x,0),(x,34+k*8),IR[3],1),rect(o,x-3,34+k*8,x+3,38+k*8,BZ[3]),rect(o,x+1,38+k*8,x+3,44+k*8,BZ[3]),rect(o,x-3,43+k*8,x+2,45+k*8,BZ[3])) for k,x in enumerate((7,21))]; return outline(o)
def bridge_iron(L,dp,seed=1):
    """iron bridge from left to right: riveted plates between two bronze beams, a low rail, feet of brick on the banks. Same measures as plan.bridge_h"""
    W_=L+4; o=cv(W_,dp+44); y0=16; x0=2; b=y0+dp; n=max(2,round(L/26)); xs=[int(round(x0+3+(L-10)*i/n)) for i in range(n+1)]
    floorplates(o,x0,y0,x0+L,b,seed); rect(o,x0,y0,x0+L,y0+3,FL[0]); rect(o,x0,y0-3,x0+L,y0+1,BZ[2]); rect(o,x0,y0-3,x0+L,y0-2,BZ[4]); rect(o,x0,b-4,x0+L,b-3,FL[4]); rect(o,x0,b-3,x0+L,b,FL[1])
    for x in xs: rect(o,x,y0-13,x+3,y0-2,BZ[2]); rect(o,x,y0-13,x+1,y0-2,BZ[4])
    rect(o,x0+2,y0-13,x0+L-2,y0-10,BZ[3]); rect(o,x0+2,y0-13,x0+L-2,y0-12,BZ[4]); rect(o,x0+2,y0-10,x0+L-2,y0-9,BZ[0])
    girder(o,x0,b,x0+L,8); truss(o,x0+12,b+8,x0+L-12,9); rect(o,x0+12,b+8,x0+L-12,b+9,IR[0])
    for x in(x0,x0+L-13): bricks_(o,x,b+8,x+13,b+22,seed+x); rect(o,x-1,b+6,x+14,b+9,BZ[3]); rect(o,x-1,b+6,x+14,b+7,BZ[4]); rect(o,x,b+21,x+13,b+22,BR[0])
    f=cv(W_,30)
    for x in xs: rect(f,x,15,x+3,28,BZ[2]); rect(f,x,15,x+1,28,BZ[4])
    rect(f,x0+2,15,x0+L-2,18,BZ[3]); rect(f,x0+2,15,x0+L-2,16,BZ[4]); rect(f,x0+2,18,x0+L-2,19,BZ[0]); return o,f
_wood=PLN.bridge_h; PLN.bridge_h=lambda L,dp,stone=False,seed=1: bridge_iron(L,dp) if stone=='iron' else _wood(L,dp,stone,seed)
FAC=dict(rooftower=rooftower,smelter=lambda:smelter(118,78,2,1),smelter_b=lambda:smelter(140,86,2,4),stack_a=lambda:stack(24,120,1),stack_b=lambda:stack(22,96,5),stack_c=lambda:stack(20,80,9),tank=tank,tank_b=lambda:tank(40,70,4),lamppost=lamppost,gear=gear,gear_b=lambda:gear(16,3),boiler=boiler,conveyor=lambda:conveyor(150),conveyor_b=lambda:conveyor(120,3,40),ladle=ladle,mold=mold,crane2=crane2,lever=lever,lever_on=lambda:lever(1),irondoor=irondoor,irondoor_shut=lambda:irondoor(44,64,False,True),railing=railing,istairs=ladderstairs,ecry_a=lambda:ecrystal(1,40),ecry_b=lambda:ecrystal(4,28),hooks=hooks,cratepile=lambda:__import__('palace_kit').cratepile(2))
if __name__=='__main__': sheet(FAC,'/home/claude/v/fac.png',950,2,(80,62,86,255))
