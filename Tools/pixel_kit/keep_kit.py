"""The ogre keep in the village style: masonry, battlements, towers, cells, stairs, torches, banners. Also the vines of the greatsword."""
from ruins_kit import *
import terrain as TR
BL=ramp('3f3860','5a5280','766d9c','948bb6','b6aed0','d8d2e6'); IRN=ramp('1f1a30','37304c','5d5674','8d87a2'); RD=ramp('45203c','6b2c49','8f3f58','b45c68','d98d84'); GLD=ramp('9a5f36','d99a48','ffd577')
def bricks(o,x0,y0,x1,y1,seed=0,bw=13,bh=8,base=2):
    """courses of worn stone"""
    r=rnd(seed); rect(o,x0,y0,x1,y1,BL[base]); y=y0; k=0
    while y<y1:
        x=x0-(k%2)*(bw//2)-r.randint(0,3)
        while x<x1:
            w=bw+r.randint(-3,4); a,b=max(x0,x),min(x1,x+w); t=r.rand(); e=min(y1,y+bh)
            if b>a:
                if t<.16: rect(o,a,y,b,e,BL[base-1])
                elif t>.86: rect(o,a,y,b,e,mixc(BL[base],BL[base+1],.55))
                rect(o,a,y,b,min(e,y+1),mixc(BL[base],BL[base+1],.8)); rect(o,b-1,y,b,e,BL[base-1]); 
                if r.rand()<.12 and b-a>5: q=r.randint(a+1,b-3); rect(o,q,y+3,q+3,y+4,BL[base-1]); dot(o,q+1,y+4,BL[base+1])
            x+=w
        rect(o,x0,min(y1,y+bh)-1,x1,min(y1,y+bh),BL[base-1]); y+=bh; k+=1
def wallface(rows):
    """repeating wall for the drop below a terrace, 128 wide, darker at the foot"""
    w,h=TR.SZ,rows*16; o=cv(w,h); bricks(o,0,0,w,h,5,16,8); rect(o,0,0,w,3,BL[0]); rect(o,0,3,w,5,BL[1]); r=rnd(3)
    for x in(20,84): rect(o,x,8,x+1,h,BL[1])
    for _ in range(9):
        x,y=r.randint(0,w-10),r.randint(10,h-12); 
        for k in range(r.randint(3,8)): L=r.randint(2,6); [dot(o,x+k,y+j,MOSS[0 if j else 1]) for j in range(L) if y+j<h]
    a=o[...,:3].astype(float); y=np.mgrid[0:h,0:w][0]
    for lim,f in((h*.45,.10),(h*.68,.20),(h*.88,.34)): m=y>lim; a[m]=mix(a[m],(34,30,70),f*.62)
    return a.astype(np.uint8)
def paving():
    """big worn slabs"""
    n=TR.SZ; o=cv(n,n); r=rnd(8); rect(o,0,0,n,n,BL[3]); y=0; hs=[16,12,20,16,12,20,16,16]
    for k,h in enumerate(hs):
        x=(k%2)*11; row=[]
        while x<n+(k%2)*11: w=r.randint(15,30); row.append((x,w)); x+=w
        for x,w in row:
            c=mixc(BL[3],BL[4],r.choice([0,.18,.35,.5])) if r.rand()<.7 else mixc(BL[3],BL[2],.35); X=np.arange(x,x+w)%n; b=min(w,n)
            o[y:y+h,X,:3]=c; o[y,X,:3]=mixc(c,BL[5],.45); o[y+h-1,X,:3]=BL[2]; o[y:y+h,X[-1],:3]=BL[2]
            for _ in range(3): q=r.randint(w); p=r.randint(2,h-2); o[y+p,X[q],:3]=mixc(c,BL[2],.6)
            if r.rand()<.22: q=r.randint(w); [o.__setitem__((min(n-1,y+2+j),X[(q+j//2)%w],slice(0,3)),mixc(BL[2],BL[1],.3)) for j in range(h-4)]
            if r.rand()<.20: 
                for j in range(r.randint(5,14)): q=(j+r.randint(3))%w; o[min(n-1,y+h-1-r.randint(0,3)),X[q],:3]=MOSS[r.randint(3)]
        y+=h
    return o[...,:3]
def merlons(o,x0,x1,y,w=9,gap=7,h=9,off=0):
    x=x0+off
    while x+w<=x1: rect(o,x,y-h,x+w,y,BL[3]); rect(o,x,y-h,x+w,y-h+3,BL[5]); rect(o,x,y-h+3,x+2,y,BL[4]); rect(o,x+w-2,y-h+3,x+w,y,BL[1]); x+=w+gap
def battlement(w=64,h=14,seed=1):
    """low wall with teeth along the edge of a terrace"""
    o=cv(w+4,h+16); y=h+15; bricks(o,2,y-h,w+2,y,seed,12,7); rect(o,2,y-h-4,w+2,y-h,BL[4]); rect(o,2,y-h-4,w+2,y-h-3,BL[5]); merlons(o,2,w+2,y-h-1,10,6,9,2); rect(o,2,y-1,w+2,y,BL[1]); moss(o,seed,3); return outline(o)
def stub(seed=1,h=15,w=17):
    """one block of the ring around the arena"""
    o=cv(w+9,h+14); box(o,2,h+13,w-1,6,h,seed,5,int(seed%3==0),0); moss(o,seed,2); tufts(o,seed,2); return outline(o)
def tower(w=52,h=118,seed=1,win=1,flag=False):
    o=cv(w+22,h+26); x=5; y=h+25; sw=12
    for i in range(sw): up=(i+1)//2; rect(o,x+w+i,y-h-up,x+w+i+1,y-up,BL[1]); 
    for q in range(y-h+6,y-6,8): [dot(o,x+w+i,q-(i+1)//2,BL[0]) for i in range(sw)]
    bricks(o,x,y-h,x+w,y,seed,14,8); rect(o,x,y-h,x+3,y,BL[3]); rect(o,x+w-3,y-h,x+w,y,BL[1])
    t=y-h; rect(o,x-3,t-4,x+w+3,t+8,BL[3]); rect(o,x-3,t-4,x+w+3,t-3,BL[5]); rect(o,x-3,t+7,x+w+3,t+8,BL[1]); [rect(o,x+w+3+i,t-4-(i+1)//2,x+w+4+i,t+8-(i+1)//2,BL[1]) for i in range(sw-2)]; merlons(o,x-3,x+w+3,t-4,10,6,9,1)
    if win:
        for wx in((x+w//2-4,) if win==1 else (x+w//4-3,x+3*w//4-5)): rect(o,wx-1,t+26,wx+9,t+46,BL[1]); rect(o,wx,t+29,wx+8,t+45,FIRE[1]); rect(o,wx+1,t+30,wx+7,t+45,FIRE[3]); rect(o,wx+1,t+27,wx+7,t+29,FIRE[2]); rect(o,wx+3,t+27,wx+5,t+45,BL[0]); rect(o,wx,t+36,wx+8,t+37,BL[0]); rect(o,wx-2,t+45,wx+10,t+47,BL[4])
    moss(o,seed,7); tufts(o,seed,6)
    if flag: b=flagcloth(); paste(o,b,x+w//2-b.shape[1]//2,t+14)
    return outline(o)
def skull(o,x,y,c): 
    for r_,t in enumerate(('1.....1','11...11','.11111.','.1.1.1.','.11111.','..111..','..1.1..')): [dot(o,x+i,y+r_,c) for i,ch in enumerate(t) if ch=='1']
def flagcloth(w=20,h=48):
    o=cv(w+4,h+6); rect(o,0,1,w+4,3,WOOD[2]); rect(o,0,1,w+4,2,WOOD[3]); 
    for x in range(w): b=h-abs(int((x%7)-3))*2-(x*5%4); rect(o,2+x,3,3+x,3+b,RD[2 if x%6 not in(4,5) else 1]); dot(o,2+x,3+b-1,RD[1])
    rect(o,2,3,4,h-6,RD[3]); rect(o,3,8,w+1,9,RD[3]); skull(o,2+w//2-3,16,RD[4]); return o
def flag(): 
    f=flagcloth(); o=cv(30,66); rect(o,2,4,5,66,WOOD[2]); rect(o,2,4,3,66,WOOD[3]); paste(o,f,4,6); return o
def torch(k=0):
    """stone pillar with a bowl of fire"""
    o=cv(30,56); y=55; box(o,5,y,14,6,20,3,2,0,9); rect(o,3,y-26,23,y-21,BL[3]); rect(o,3,y-26,23,y-25,BL[5]); rect(o,19,y-25,23,y-21,BL[1]); f=flame(k); paste(o,f,13-f.shape[1]//2,y-26-f.shape[0]+4); return o
def flame(k):
    w,h=17,24; o=cv(w,h); c=(FIRE[1],FIRE[2],FIRE[3],FIRE[4])
    for lv,(s,dy) in enumerate(((1,0),(.72,1),(.46,2),(.22,2))):
        for y in range(h):
            t=1-(y/h); wd=(8*s)*math.sin(min(1,(1-t)*1.25+.12)*math.pi*.62)*(1 if t<.5 else (1-(t-.5)*1.7)); cx=w/2+math.sin(y*.42+k*1.57+lv)*1.7*t*1.6; 
            if t>s*1.02 or wd<.5: continue
            rect(o,round(cx-wd),y-0,round(cx+wd),y+1,c[lv])
    return o
def walltorch(k=0): o=cv(17,34); f=flame(k)[6:]; paste(o,f,0,0); rect(o,6,17,11,20,IRN[2]); rect(o,7,20,10,31,WOOD[2]); rect(o,7,20,8,31,WOOD[3]); rect(o,5,25,12,27,IRN[1]); return o
def bars(o,x0,x1,y0,y1,arch=True,step=7):
    m=(x0+x1)/2; R=(x1-x0)/2
    for x in range(x0+2,x1-1,step):
        t=y0+(R*.55*(1-math.sqrt(max(0,1-((x-m)/R)**2))) if arch else 0); rect(o,x,t,x+2,y1,IRN[2]); rect(o,x,t,x+1,y1,IRN[3])
    for y in range(int(y0+R*.55)+4,y1-2,13): rect(o,x0,y,x1,y+2,IRN[1]); rect(o,x0,y,x1,y+1,IRN[2])
def hole(o,x0,x1,y0,y1,c):
    m=(x0+x1)/2; R=(x1-x0)/2
    for x in range(x0,x1): t=y0+R*.55*(1-math.sqrt(max(0,1-((x+.5-m)/R)**2))); rect(o,x,t,x+1,y1,c)
def cell_back():
    o=cv(56,66); bricks(o,0,0,56,66,9,14,8); rect(o,0,0,6,66,BL[3]); rect(o,50,0,56,66,BL[2]); rect(o,5,0,6,66,BL[1]); hole(o,4,52,6,66,BL[4]); hole(o,6,50,8,66,H('221b3a')); 
    for y in range(26,62,8): rect(o,8,y,48,y+1,H('2d2547')); 
    rect(o,7,58,49,66,H('3a3158')); rect(o,7,58,49,59,H('4b4170')); rect(o,30,53,46,60,THATCH[1]); rect(o,30,53,46,55,THATCH[2]); [line(o,(12+i,18),(10+i,24),H('5d5478')) for i in(0,3,6,9)]; return o
def cell_bars(open_=False):
    o=cv(56,66)
    if open_: 
        t=cv(56,66); bars(t,7,49,10,64); a=t[40:64].copy(); o[8:32]=a; z=cv(56,66); hole(z,6,50,8,66,(1,1,1)); o[z[...,3]==0]=0
    else: bars(o,7,49,9,65); rect(o,38,38,47,47,IRN[1]); rect(o,38,38,47,40,IRN[3]); rect(o,42,41,44,45,GLD[1])
    return o
def portcullis(open_=False,w=62):
    """gateway in the wall at the foot of the great stairs"""
    W=w+34; o=cv(W,96); y=95; bricks(o,2,20,W-2,y,4,14,8); rect(o,2,20,5,y,BL[3]); rect(o,W-5,20,W-2,y,BL[1]); rect(o,0,14,W,22,BL[4]); rect(o,0,14,W,16,BL[5]); merlons(o,0,W,15,11,7,10,2); a,b=17,W-17; hole(o,a-5,b+5,28,y,BL[4]); hole(o,a-3,b+3,30,y,BL[3]); hole(o,a,b,33,y,H('2b2347')); 
    for i in range(9): yy=y-i*6; rect(o,a,yy-5,b,yy-4,BL[3]); rect(o,a,yy-4,b,yy,BL[2])
    z=cv(W,96); hole(z,a,b,33,y,(1,1,1)); m=z[...,3]==0
    t=cv(W,96); bars(t,a,b,34,y,True,8)
    if open_: q=cv(W,96); q[30:52]=t[72:94]; t=q
    t[m]=0; k=t[...,3]>0; o[k]=t[k]; 
    for x in(6,W-13): rect(o,x,52,x+7,55,IRN[1])
    moss(o,4,6); return outline(o)
def stairs(w=66,n=11,step=6):
    """wide stairs with walls beside them; the player walks on it"""
    W=w+28; o=cv(W,n*step+14); 
    for i in range(n): y=8+i*step; rect(o,12,y,W-12,y+3,BL[4]); rect(o,12,y,W-12,y+1,BL[5]); rect(o,12,y+3,W-12,y+step,BL[2]); rect(o,12,y+step-1,W-12,y+step,BL[1])
    for x0 in(0,W-13): bricks(o,x0,8,x0+13,n*step+13,x0+3,12,8); rect(o,x0,2,x0+13,n*step+6,BL[4]); rect(o,x0,2,x0+2,n*step+6,BL[5]); rect(o,x0+11,2,x0+13,n*step+6,BL[2]); [rect(o,x0,y,x0+13,y+1,BL[2]) for y in range(12,n*step,11)]
    return o
def hall(w=150,h=136,seed=2):
    """inner castle behind the arena"""
    o=cv(w+8,h+14); y=h+13; x=4; bricks(o,x,y-h,x+w,y,seed,16,8,1); rect(o,x-2,y-h-3,x+w+2,y-h+4,BL[3]); rect(o,x-2,y-h-3,x+w+2,y-h-2,BL[4]); merlons(o,x-2,x+w+2,y-h-3,12,8,9,3)
    for wx in range(x+22,x+w-14,38): rect(o,wx-1,y-h+34,wx+9,y-h+56,BL[0]); rect(o,wx,y-h+37,wx+8,y-h+55,FIRE[1]); rect(o,wx+1,y-h+38,wx+7,y-h+55,FIRE[3]); rect(o,wx+3,y-h+36,wx+5,y-h+55,BL[0]); rect(o,wx-2,y-h+55,wx+10,y-h+57,BL[3])
    for px_ in range(x+3,x+w-6,38): rect(o,px_,y-h+4,px_+8,y,BL[2]); rect(o,px_,y-h+4,px_+2,y,BL[3]); rect(o,px_+6,y-h+4,px_+8,y,BL[0])
    a=o[...,:3].astype(float); m=o[...,3]>0; m&=~((o[...,0]>200)&(o[...,2]<150)); a[m]=mix(a[m],(40,34,84),.26); o[...,:3]=a; return outline(o)
def chain(o,a,b,sag,big=True):
    n=int(np.hypot(b[0]-a[0],b[1]-a[1])/3)+2
    for i in range(n+1): t=i/n; x=round(a[0]+(b[0]-a[0])*t); y=round(a[1]+(b[1]-a[1])*t+sag*4*t*(1-t)); rect(o,x,y,x+(3 if i%2 else 2),y+(2 if i%2 else 3),IRN[2 if i%2 else 1]); dot(o,x,y,IRN[3])
def chained(kind=0):
    """pillar with a heavy chain on it"""
    p=pillar(26,12,96,20+kind,0 if kind!=1 else 6) if kind<2 else column(60,9,True); o=cv(p.shape[1]+26,p.shape[0]); paste(o,p,0,0); h=o.shape[0]; w=p.shape[1]
    for y in(h//2-6,h//2): rect(o,4,y,w-10,y+3,IRN[1]); rect(o,4,y,w-10,y+1,IRN[3]); [rect(o,x,y,x+1,y+3,IRN[0]) for x in range(7,w-11,5)]
    chain(o,(w-12,h//2+2),(w+18,h-6),6); return outline(o)
def crane():
    o=cv(74,96); rect(o,8,6,14,95,WOOD[2]); rect(o,8,6,10,95,WOOD[3]); rect(o,2,10,70,16,WOOD[2]); rect(o,2,10,70,12,WOOD[4]); line(o,(12,34),(32,14),WOOD[1],4); rect(o,2,90,22,95,WOOD[1]); chain(o,(56,16),(56,38),0)
    rect(o,44,38,70,42,IRN[2]); rect(o,44,38,70,39,IRN[3]); rect(o,44,80,70,85,IRN[1]); rect(o,44,80,70,81,IRN[3]); [rect(o,x,42,x+2,80,IRN[2]) for x in range(45,70,6)]; rect(o,44,60,70,62,IRN[1]); return outline(o)
def gallows():
    """beam with hanging chains for the back wall of the torture chamber"""
    o=cv(104,66); rect(o,2,4,8,66,WOOD[2]); rect(o,2,4,4,66,WOOD[3]); rect(o,96,4,102,66,WOOD[2]); rect(o,96,4,98,66,WOOD[3]); rect(o,0,6,104,12,WOOD[2]); rect(o,0,6,104,8,WOOD[4]); line(o,(8,26),(22,12),WOOD[1],3); line(o,(96,26),(82,12),WOOD[1],3)
    for x,L in((36,26),(66,20)): chain(o,(x,12),(x,12+L),0); Y,X=np.mgrid[0:66,0:104]; d=np.hypot(X-x-1,Y-(16+L)-3); o[(d<5.4)&(d>3)]=(*IRN[2],255); o[(d<5.4)&(d>3)&(Y<16+L)]=(*IRN[3],255)
    return outline(o)
def rack():
    o=cv(72,34); rect(o,2,14,70,20,WOOD[3]); rect(o,2,14,70,15,WOOD[4]); rect(o,2,19,70,21,WOOD[1]); [ (rect(o,x,4,x+5,33,WOOD[2]),rect(o,x,4,x+2,33,WOOD[3])) for x in(6,34,60)]; [rect(o,x,16,x+4,19,IRN[2]) for x in(18,48)]; chain(o,(18,18),(8,28),2); return outline(o)
def exitgate(open_=False):
    """way out in the outer wall: beyond it is daylight"""
    o=cv(112,104); y=103; bricks(o,2,24,110,y,12,14,8); rect(o,2,24,5,y,BL[3]); rect(o,107,24,110,y,BL[1]); rect(o,0,18,112,26,BL[4]); rect(o,0,18,112,20,BL[5]); merlons(o,0,112,19,12,8,10,2); a,b=30,82; hole(o,a-6,b+6,34,y,BL[4]); 
    for i in range(9): ang=math.pi*(i+.5)/9; x_=56+31*math.cos(ang); y_=54-22*math.sin(ang); rect(o,x_-1,y_-2,x_+1,y_+4,BL[2])
    hole(o,a,b,40,y,H('2b2347'))
    if open_:
        z=cv(112,104); hole(z,a+3,b-1,42,y,(1,1,1)); m=z[...,3]>0; Y,X=np.mgrid[0:104,0:112]; n=rnd(3).rand(104,112); o[m]=(*H('6fa868'),255); o[m&(Y<76)]=(*H('a9cf78'),255); o[m&(Y<64)]=(*H('d8e88f'),255); o[m&(Y<54)]=(*H('f6f6bf'),255); o[m&(n<.10)]=(*H('4f8a62'),255); o[m&(np.abs(X-56-(Y-60)*.12)<(Y-52)*.22)&(Y>62)]=(*DIRT[3],255)
    else: t=cv(112,104); bars(t,a,b,41,y,True,7); k=t[...,3]>0; o[k]=t[k]
    for x,s in((9,0),(91,0)): f=flagcloth(12,38); paste(o,f,x-3,32)
    moss(o,4,8); return outline(o)
def water_drop(o,x0,w,y0,y1,f,seed,N=6):
    """falling water as a loop: strands of different length, foam where it lands"""
    r=rnd(seed); tone=np.repeat(r.randint(0,10,w//2+2),2)[:w]; ph=r.randint(0,12,w); bl=[(r.uniform(-3,w+3),r.normal(0,2.2),r.uniform(1.6,3.8),r.randint(N)) for _ in range(w)]
    for j in range(w):
        e=min(j,w-1-j); base=2 if tone[j]<2 else 3 if tone[j]<6 else 4; base=max(2,base-(e<2))
        for y in range(y0,y1): t=(y-y0-f*2+ph[j//2])%12; k=5 if y<y0+2 else min(5,base+1) if t<4 else max(1,base-1) if t==7 else base; dot(o,x0+j,y,WATER[k])
    for x,y,R,p in bl:
        R*=1+.25*math.sin((f+p)/N*6.283); x+=math.sin((f+p*2)/N*6.283)*1.2; Y,X=np.mgrid[0:o.shape[0],0:o.shape[1]]; m=((X-x0-x)/1.5)**2+(Y-y1-y)**2<R*R; o[m]=(*WATER[5],255); m&=Y>y1+y+R*.4; o[m]=(*WATER[4],255)
def crag(o,x0,x1,y0,y1,seed):
    """rock face of upright blocks with a lit edge, dark at the foot"""
    r=rnd(seed); x=x0
    while x<x1:
        w=min(r.randint(7,13),x1-x); w=x1-x if x1-x-w<5 else w; d=r.randint(0,5); t=y0+d if x>x0 else y0; rect(o,x,t,x+w,y1,ROCK[2]); rect(o,x,t,x+max(1,w//3),y1,ROCK[3]); rect(o,x+w-2,t,x+w,y1,ROCK[1]); rect(o,x,t,x+w-1,t+2,ROCK[4]); y=t+r.randint(9,16)
        while y<y1-3: rect(o,x,y,x+w,y+1,ROCK[1]); rect(o,x,y+1,x+w-2,y+2,ROCK[4] if r.rand()<.5 else ROCK[3]); y+=r.randint(9,17)
        x+=w
    a=o[y1-9:y1,x0:x1]; a[...,:3]=mix(a[...,:3].astype(float),(38,40,86),.34)
def sluice(f,w=92):
    """castle wall over the ravine: the river comes out of an arch and falls down between the rocks"""
    H_=80; o=cv(w,H_+50); y=H_; bricks(o,0,20,w,y,21,14,8); rect(o,0,14,w,22,BL[4]); rect(o,0,14,w,16,BL[5]); rect(o,0,22,w,23,BL[1]); merlons(o,0,w,15,11,8,10,3); a,b=w//2-19,w//2+19
    for x in(a-13,b+5): rect(o,x,23,x+8,y,BL[3]); rect(o,x,23,x+2,y,BL[4]); rect(o,x+7,23,x+8,y,BL[1])
    hole(o,a-4,b+4,34,y,BL[4]); hole(o,a-2,b+2,36,y,BL[3]); hole(o,a,b,39,y,H('1d1836'))
    for i in range(9): ang=math.pi*(i+.5)/9; rect(o,(a+b)/2+22*math.cos(ang)-1,46-9*math.sin(ang),(a+b)/2+22*math.cos(ang)+1,50-9*math.sin(ang),BL[1])
    for k in range(9): rect(o,a,y-9+k,b,y-8+k,WATER[0 if k<2 else 1 if k<5 else 2])      # the channel, still flat
    r=rnd(4); 
    for _ in range(9): x=r.randint(a+2,b-7); q=y-8+r.randint(7); s=(x+f*2-a)%(b-a-6)+a; rect(o,s,q,s+r.randint(2,6),q+1,WATER[3])
    for x in range(a+4,b-1,7): rect(o,x,40,x+2,60-(x*7%5),IRN[2]); rect(o,x,40,x+1,60-(x*7%5),IRN[3])
    crag(o,9,a+1,y,y+40,31); crag(o,b-1,w-9,y,y+40,37); water_drop(o,a,b-a,y,y+37,f,9); moss(o,4,7); 
    for x in range(2,w-4,5): (x<a-3 or x>b+1) and [dot(o,x+k,y+j,MOSS[2 if j==0 else 0]) for k in range(4) for j in range(1+(x*k)%3)]
    return o
def curtain(w=44,h=72):
    o=cv(w,h+16); y=h+15; bricks(o,0,22,w,y,17,14,8); rect(o,0,16,w,24,BL[4]); rect(o,0,16,w,18,BL[5]); rect(o,0,24,w,25,BL[1]); merlons(o,0,w,17,11,8,10,2); moss(o,17,5); return o
def bridge_deck(w=112):
    """planks over two heavy beams, with a shadow on the water"""
    o=cv(w,48); r=rnd(8); rect(o,3,36,w-3,43,(24,36,72)); o[36:43][...,3][o[36:43][...,3]>0]=150
    for x in range(0,w,7): c=r.randint(3); t=r.randint(0,2); b=33-r.randint(0,2); rect(o,x,t,x+7,b,WOOD[(3,3,2)[c]]); rect(o,x,t,x+1,b,WOOD[4 if c<2 else 3]); rect(o,x+6,t,x+7,b,WOOD[1]); dot(o,x+3,t+3,WOOD[0]); dot(o,x+3,b-4,WOOD[0]); (r.rand()<.4) and rect(o,x+2,t+8+r.randint(12),x+5,t+9+r.randint(12)+9,WOOD[2])
    rect(o,0,33,w,38,WOOD[1]); rect(o,0,33,w,34,WOOD[3]); [rect(o,x,34,x+2,38,IRN[1]) for x in range(8,w,24)]; return o
def bridge_side(w=112,front=True):
    """rail with posts; the end posts are heavier"""
    o=cv(w,40 if front else 26); y=24
    for x in(0,w//4,w//2-2,3*w//4-4,w-6): q=6 if x in(0,w-6) else 4; e=o.shape[0] if front and 0<x<w-6 else y+2; rect(o,x,3 if q==6 else 6,x+q,e,WOOD[2]); rect(o,x,3 if q==6 else 6,x+1,e,WOOD[4]); rect(o,x+q-1,6,x+q,e,WOOD[1]); q==6 and (rect(o,x-1,1,x+q+1,4,WOOD[3]),rect(o,x-1,1,x+q+1,2,WOOD[4]))
    for t in(8,16): rect(o,4,t,w-4,t+3,WOOD[3]); rect(o,4,t,w-4,t+1,WOOD[4]); rect(o,4,t+2,w-4,t+3,WOOD[1])
    return o
def woodbridge(w=78): 
    o=cv(w,34); [ (rect(o,x,8,x+7,30,WOOD[3 if (x//8)%3 else 2]),rect(o,x,8,x+1,30,WOOD[4]),rect(o,x+6,8,x+7,30,WOOD[1])) for x in range(0,w,8)]; rect(o,0,28,w,31,WOOD[1]); return o
def bridgerail(w=78): o=cv(w,20); [(rect(o,x,2,x+4,20,WOOD[2]),rect(o,x,2,x+1,20,WOOD[4])) for x in range(2,w-3,24)]; rect(o,0,5,w,9,WOOD[3]); rect(o,0,5,w,6,WOOD[4]); return outline(o)
def arena(w=640,h=330):
    """floor of the arena: rings of slabs around the middle"""
    Y,X=np.mgrid[0:h,0:w]; u=(X-w/2+.5)/(w/2); v=(Y-h/2+.5)/(h/2); d=np.sqrt(u*u+v*v); a=np.degrees(np.arctan2(v,u))%360; o=cv(w,h); r=rnd(9); edges=[0,.10,.20,.31,.42,.54,.66,.78,.90,1.0]
    for k in range(9):
        n=[1,8,14,20,24,30,36,42,48][k]; ring=(d>=edges[k])&(d<edges[k+1]); s=((a+k*7)/(360/n)).astype(int)%n; tone=r.rand(n)[s]; c=np.where(tone[...,None]>.75,np.array(mixc(BL[3],BL[4],.55)),np.where(tone[...,None]<.2,np.array(mixc(BL[3],BL[2],.45)),np.array(mixc(BL[3],BL[4],.22)))); o[ring,:3]=c[ring]; o[ring,3]=255
        e=ring&(d>edges[k+1]-.011); o[e]=(*BL[2],255); e=ring&(d<edges[k]+.010)&(d>=edges[k])&(k>0); o[e]=(*mixc(BL[4],BL[5],.3),255); f=((a+k*7)/(360/n))%1; g=ring&(f<.5/np.maximum(1,d*w/2*math.pi*2/n)*1.6)&(k>0); o[g]=(*BL[2],255)
    for _ in range(26):
        x,y=r.randint(30,w-30),r.randint(20,h-20)
        for j in range(r.randint(10,50)): p,q=x+r.randint(-14,15),y+r.randint(-5,6); (0<=p<w and 0<=q<h and o[q,p,3]) and rect(o,p,q,p+r.randint(1,4),q+1,MOSS[r.randint(3)])
    for _ in range(150):
        x,y=r.randint(w),r.randint(h); o[y,x,3] and rect(o,x,y,x+2,y+1,BL[2])
    m=(d<.985)&(d>.955); o[m]=(*mixc(BL[2],BL[1],.3),255); return o
def vines(k):
    """thorny vines that burst out of the ground: 0 sprout, 1 half, 2 and 3 full and swaying, 4 withering"""
    o=cv(26,30); G_=ramp('2c4a3a','4a7a48','78a854','b4d468'); r=rnd(4); H0=(6,15,23,23,13)[k]; sw=(0,0,-1,1,3)[k]
    for s,(bx_,am,ph,sc) in enumerate(((12,5,0,1.),(7,4,2.1,.72),(18,4,4.0,.80))):
        hh=int(H0*sc); lx=None
        for i in range(hh):
            t=i/max(1,hh); x=bx_+am*math.sin(i*.27+ph)*t+sw*t*t*2+(2 if t>.8 else 0)*(1 if s!=1 else -1); wd=max(2,round(6*(1-t*.8)*sc)); y=29-i; rect(o,x-wd/2,y,x+wd/2+1,y+1,G_[1]); dot(o,int(x-wd/2),y,G_[2]); wd>2 and dot(o,int(x+wd/2),y,G_[0])
            if i%7==3 and k: sd=1 if (i//7+s)%2 else -1; rect(o,x+sd*2,y-1,x+sd*2+1,y,G_[3]); (k in(2,3)) and [rect(o,x+sd*(2+j),y-j,x+sd*(2+j)+2,y-j+2,G_[2 if j<2 else 3]) for j in range(4)]
        if k in(2,3): y=29-hh; rect(o,x-1,y-3,x+3,y+1,H('d98ad0')); rect(o,x,y-2,x+2,y,H('ffe0f4')); dot(o,int(x),y-4,H('b05fb0'))
    rect(o,5,28,21,30,SOIL[1]); rect(o,7,27,19,29,SOIL[2]); [rect(o,x,28,x+3,30,BL[2]) for x in(3,20)]; return o
def vineicon(): o=vines(2); return o[1:30,2:24]
def crack(): 
    o=cv(60,28); r=rnd(6)
    for a in range(0,360,40):
        x,y=30.,14.
        for i in range(14): x+=math.cos(math.radians(a))*1.9+r.uniform(-.8,.8); y+=math.sin(math.radians(a))*.85+r.uniform(-.4,.4); rect(o,x,y,x+(4 if i<4 else 3 if i<9 else 2),y+(2 if i<9 else 1),H('2b2347')); i<8 and dot(o,int(x),int(y)+1,H('6fae58'))
    return o
ALL=dict(battlement=lambda:battlement(),battlement_b=lambda:battlement(64,14,5),battlement_s=lambda:battlement(32,14,3),stub_a=lambda:stub(1),stub_b=lambda:stub(2,20,16),stub_c=lambda:stub(3,11,19),tower_a=lambda:tower(52,118,1,1),tower_b=lambda:tower(44,96,2,0,True),tower_c=lambda:tower(64,140,3,2),flag=lambda:flag(),curtain=lambda:curtain(),chained_a=lambda:chained(0),chained_b=lambda:chained(2),crane=lambda:crane(),gallows=lambda:gallows(),rack=lambda:rack(),hall=lambda:hall(),hall_b=lambda:hall(110,118,6),bridge_rail_k=lambda:bridgerail())
SHEETS=dict(torch=lambda:[torch(k) for k in range(4)],walltorch=lambda:[walltorch(k) for k in range(4)],cell_bars=lambda:[cell_bars(0),cell_bars(1)],portcullis=lambda:[portcullis(0),portcullis(1)],exitgate=lambda:[exitgate(0),exitgate(1)],sluice=lambda:[sluice(k) for k in range(6)])
if __name__=='__main__':
    L=[f() for f in ALL.values()]+[x for f in SHEETS.values() for x in f()]+[cell_back(),stairs(),woodbridge(),crack()]+[vines(k) for k in range(5)]
    W=cv(900,900); W[:]=(85,127,96,255); x=y=4; hh=0
    for s in L:
        if x+s.shape[1]>896: x=4; y+=hh+5; hh=0
        paste(W,s,x,y); x+=s.shape[1]+5; hh=max(hh,s.shape[0])
    Image.fromarray(W[:y+hh+4]).resize((1800,(y+hh+4)*2),0).save('/home/claude/v/keep.png')
    A=arena(); P=np.dstack([paving(),np.full((128,128),255,np.uint8)]); F=np.dstack([wallface(4),np.full((64,128),255,np.uint8)]); W=cv(900,340); paste(W,A,0,5); paste(W,P,650,5); paste(W,P,778,5); paste(W,F,650,140); paste(W,F,778,140); Image.fromarray(W).resize((1800,680),0).save('/home/claude/v/keep2.png')
