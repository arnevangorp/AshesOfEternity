"""Pieces for the ogre camp, the wooden fortress and the bridges of level 2, in the village style. No picture is read."""
from ruins_kit import *
import film_kit as F
import keep_kit as KK
RED=ramp('5a2440','8a3048','b84a50','dc7a62','f2ab84'); BONE=ramp('8a7a8c','c4b4b0','eee2cc','fffaf0'); VRO=ramp('2e2450','463878','6452a0','8a76c4','b4a4e0'); IRN=KK.IRN; GLD=ramp('6e4238','a8683a','dca04c','ffd577','fff2b4')
def clump(h,w,seed,s=2): r=rnd(seed); return np.repeat(np.repeat(r.rand(h//s+1,w//s+1),s,0),s,1)[:h,:w]
def tone(o,m,v,cols,seed=1,n=.10,s=2):
    """fill a mask with a few flat colours, v 0..1 dark to light, borders a bit rough"""
    k=len(cols); i=np.clip(np.round(np.clip(v+(clump(*m.shape,seed,s)-.5)*n,0,1)*(k-1)),0,k-1).astype(int); o[m,:3]=np.array(cols,np.uint8)[i][m]; o[m,3]=255
def grid(o): return np.mgrid[0:o.shape[0],0:o.shape[1]]
def planks(o,x0,y0,x1,y1,w=6,seed=1,c=(2,3,3,4)):
    r=rnd(seed); x=x0
    while x<x1: e=min(x1,x+w); k=c[r.randint(len(c))]; rect(o,x,y0,e,y1,WOOD[k]); rect(o,x,y0,x+1,y1,WOOD[min(4,k+1)]); rect(o,e-1,y0,e,y1,WOOD[max(0,k-2)]); (r.rand()<.6 and y1-y0>6) and dot(o,x+w//2,y0+r.randint(2,y1-y0-2),WOOD[k-1]); x+=w
def logpost(o,x,y0,y1,w=5): rect(o,x,y0,x+w,y1,WOOD[2]); rect(o,x,y0,x+max(1,w//3),y1,WOOD[3]); rect(o,x+w-1,y0,x+w,y1,WOOD[1]); rect(o,x,y0,x+w,y0+1,WOOD[4])
def horn(o,x,y,s,L=16,c=BONE):
    """curved tusk, s = side"""
    p=[(x,y),(x+s*L*.45,y-L*.12),(x+s*L*.72,y-L*.5),(x+s*L*.55,y-L)]; m=F.lm(o.shape[1],o.shape[0],p,max(3,L*.30),1.2); o[m]=(*c[2],255); e=m&~np.roll(m,1,0); o[e]=(*c[3],255); e=m&~np.roll(m,-1,0); o[e]=(*c[1],255)
def hut(w=76,h=56,seed=1,horns=0,cloth=None,big=False):
    """round ogre hut: thatch in rings, stone foot, dark door"""
    W,H_=w+26,h+34; o=cv(W,H_); Y,X=grid(o); cx,by=W/2,H_-5; u=(X+.5-cx)/(w/2); v=(by-Y)/h; m=(np.abs(u)**2.3+np.clip(v,0,9)**2.1<1)&(v>=0); r=rnd(seed)
    for i in range(11): x=int(cx-w/2+i*w/10); rect(o,x-4,by-5+(i%2),x+5,by+3,ROCK[2]); rect(o,x-4,by-5+(i%2),x+4,by-3+(i%2),ROCK[3])
    z=np.clip(1-u*u-v*v*.8,0,1)**.5; L=.34-u*.30+v*.34+z*.14; n=7; sag=(1-np.clip(u*u,0,1))*.05; t=(v+sag)*n; k=np.floor(t); f=t-k; strands=clump(H_,W,seed+3,1); st=np.repeat(rnd(seed+5).rand(n+3,W)[:, :],1,0); s=st[np.clip(k,0,n+2).astype(int),X]
    tone(o,m,L+(f-.45)*.20+(s-.5)*.22,THATCH,seed,.10,1); e=m&(f<.17+(s-.5)*.12); o[e,:3]=np.array(THATCH[0]); e=m&(f>=.17)&(f<.26)&(L<.55); o[e,:3]=np.array(THATCH[1]); e=m&(f>.86)&(L>.5); o[e,:3]=np.array(THATCH[4])
    # smoke hole with bound poles
    ty=int(by-h); 
    for a,b in((-4,-9),(0,-12),(4,-8)): line(o,(cx+a*.4,ty+4),(cx+a,ty+b),WOOD[2],2); dot(o,int(cx+a),ty+b,WOOD[4])
    rect(o,cx-5,ty+1,cx+5,ty+4,WOOD[1]); rect(o,cx-5,ty+1,cx+5,ty+2,WOOD[3])
    dw,dh=(18,26) if not big else (24,32); d=F.pm(W,H_,[(cx-dw/2,by+1),(cx-dw/2,by-dh*.6),(cx-dw*.28,by-dh),(cx+dw*.28,by-dh),(cx+dw/2,by-dh*.6),(cx+dw/2,by+1)],False); fr=ndi.binary_dilation(d,np.ones((5,5)))&(Y<by+2); o[fr]=(*WOOD[2],255); e=fr&~np.roll(fr,1,0); o[e]=(*WOOD[4],255); o[fr&(X>cx+dw/2)]=(*WOOD[1],255); o[d]=(*H('241b38'),255); o[d&(X<cx-dw/2+4)]=(*H('3a2a4c'),255); o[d&(Y>by-5)&(X>cx-4)]=(*H('5a3a48'),255)
    if horns: horn(o,cx-6,ty+9,-1,14); horn(o,cx+6,ty+9,1,14)
    if cloth is not None: awn=awning(cloth,34,24); paste(o,awn,W-awn.shape[1],H_-awn.shape[0]-1)
    return outline(o)
def awning(c=RED,w=40,h=30):
    """sagging cloth on poles"""
    o=cv(w+8,h+8); y=h+7
    for x in(3,w+2): logpost(o,x,9 if x>4 else 5,y,3)
    Y,X=grid(o); a=(X-3)/w; top=5+a*4+np.sin(a*math.pi)*4.4; m=(X>=2)&(X<=w+5)&(Y>=top)&(Y<top+8+np.sin(a*math.pi)*2); tone(o,m,.75-(Y-top)/14.+np.sin(X*.55)*.12,c,3,.08); e=m&~np.roll(m,1,0); o[e]=(*c[-1],255); 
    for x in range(4,w+4,5): t=int(np.max(np.where(m[:,x])[0])) if m[:,x].any() else 0; rect(o,x,t,x+3,t+2,c[1])
    return outline(o)
def stilts(top,w=100,leg=22):
    """platform on legs with a ladder, something stands on it"""
    th,tw=top.shape[:2]; W=max(w,tw)+10; o=cv(W,th+leg+22); y=th-2; x0,x1=(W-w)//2,(W+w)//2
    for x in range(x0+4,x1-3,(w-12)//4): logpost(o,x,y+8,y+18+leg-(3 if x in(x0+4,) else 0),5)
    line(o,(x0+8,y+18),(x0+28,y+12+leg),WOOD[1],2); line(o,(x1-9,y+18),(x1-30,y+12+leg),WOOD[1],2)
    planks(o,x0,y-8,x1,y+8,7,3); rect(o,x0,y+8,x1,y+12,WOOD[1]); rect(o,x0,y+8,x1,y+9,WOOD[2]); 
    for x in range(x0,x1-2,14): logpost(o,x,y-15,y-6,3) if not(W/2-14<x<W/2+12) else None
    rect(o,x0,y-13,W//2-14,y-11,WOOD[3]); rect(o,W//2+12,y-13,x1,y-11,WOOD[3]); paste(o,top,(W-tw)//2,0)
    lx=W//2+4
    for i in range(7): yy=y+9+i*5; rect(o,lx-8+i,yy,lx+9+i,yy+3,WOOD[3]); rect(o,lx-8+i,yy,lx+9+i,yy+1,WOOD[4]); rect(o,lx-8+i,yy+3,lx+9+i,yy+4,WOOD[0])
    line(o,(lx-9,y+7),(lx-2,y+18+leg),WOOD[2],2); line(o,(lx+9,y+7),(lx+16,y+18+leg),WOOD[1],2); return outline(o)
def rockhall(w=212,h=124,seed=4):
    """the hall of the chief: a hill of stone with a burning door"""
    W,H_=w+30,h+26; o=cv(W,H_); Y,X=grid(o); cx,by=W/2-6,H_-4; r=rnd(seed); u=(X+.5-cx)/(w/2); v=(by-Y)/h; m=(np.abs(u)**2.2+np.clip(v,0,9)**2.0<1+.02*np.sin(X*.5))&(v>=0)
    n=170; px=r.uniform(-1.05,1.05,n); pv=r.uniform(-.05,1.05,n); from_=np.stack([px*w/2+cx,by-pv*h],1); from scipy.spatial import cKDTree
    d,i=cKDTree(from_*[1,1.35]).query(np.stack([X.ravel(),Y.ravel()*1.35],1),k=2); g=(d[:,1]-d[:,0]).reshape(H_,W); i=i[:,0].reshape(H_,W); L=.36-px[i]*.34+pv[i]*.36+(r.rand(n)[i]-.5)*.26; tone(o,m,L,ROCK,seed,.05); e=m&(g<1.6); o[e,:3]=np.where((L>.55)[...,None],np.array(ROCK[2]),np.array(ROCK[0]))[e]; up=m&(g>=1.6)&np.roll(g<1.6,1,0)&(L>.4); o[up,:3]=np.array(ROCK[4])
    q=m&(v>.55)&(clump(H_,W,9,3)>.78)&(L>.45); o[q,:3]=np.array(H('7b9d69')); q=m&(v>.62)&(clump(H_,W,12,3)>.86); o[q,:3]=np.array(H('a9b878'))
    for x,y,a,b in((cx+w*.36,by-6,30,34),(cx+w*.48,by-2,22,22),(cx-w*.47,by-2,20,20),(cx-w*.38,by,14,14)): s=rock(a+16,b+8,int(x)); paste(o,s,int(x-s.shape[1]/2),int(y-s.shape[0]+4))
    s=KK.box; box(o,int(cx)-9,int(by-h+10),16,6,26,3,3)     # chimney stone
    # door
    dw,dh=46,58; D=lambda k:F.pm(W,H_,[(cx-dw/2-k,by+1),(cx-dw/2-k,by-dh*.55),(cx-dw*.32-k*.7,by-dh*.88-k*.7),(cx,by-dh-k),(cx+dw*.32+k*.7,by-dh*.88-k*.7),(cx+dw/2+k,by-dh*.55),(cx+dw/2+k,by+1)])&(Y<=by); a=D(12); tone(o,a,.62-u*.7+v*.1,RED[:4],4,.12); 
    for k in range(9): an=math.pi*(k+.5)/9; line(o,(cx+math.cos(an)*(dw/2+1),by-dh*.52-math.sin(an)*(dh*.46+1)),(cx+math.cos(an)*(dw/2+11),by-dh*.52-math.sin(an)*(dh*.46+11)),RED[0],1)
    e=a&~ndi.binary_erosion(a,np.ones((3,3))); o[e]=(*RED[0],255); e=a&~np.roll(a,1,0); o[e]=(*RED[4],255); b=D(3); o[b]=(*RED[0],255); c=D(0); g=np.hypot((X-cx)/26.,(by-12-Y)/46.); tone(o,c,1.02-g*.75,[H('b8483c'),FIRE[1],FIRE[2],FIRE[3],FIRE[4]],6,.12)
    for p in([(-11,-34),(0,-24),(11,-34)],[(-11,-34),(11,-34)],[(0,-24),(0,-16)]): [line(o,(cx+p[k][0],by+p[k][1]),(cx+p[k+1][0],by+p[k+1][1]),H('5a2440'),2) for k in range(len(p)-1)]
    return outline(o)
def watchpost(h=74):
    """lookout with a red cloth roof"""
    w=48; o=cv(w+8,h+30); y=h+29; x0=6
    for x in(x0,x0+w-10): logpost(o,x+(2 if x==x0 else -2),40,y,5)
    line(o,(x0+4,y-6),(x0+w-10,54),WOOD[1],2); line(o,(x0+w-8,y-6),(x0+4,54),WOOD[1],2); planks(o,x0-3,40,x0+w-1,50,6,5); rect(o,x0-3,50,x0+w-1,53,WOOD[0])
    for x in range(x0-2,x0+w-3,10): logpost(o,x,30,41,3)
    rect(o,x0-2,31,x0+w-2,33,WOOD[3])
    for x in(x0,x0+w-7): logpost(o,x,16,32,3)
    m=F.pm(w+8,h+30,[(x0-5,20),(x0+w/2-3,3),(x0+w+2,20),(x0+w-1,23),(x0+w/2-3,18),(x0-2,23)],False); Y,X=grid(o); tone(o,m,.8-(X-x0)/w*.5-(Y-3)/50.,RED,2,.1); e=m&~np.roll(m,1,0); o[e]=(*RED[4],255)
    for i in range(9): rect(o,x0+w/2-9,56+i*5,x0+w/2+2,58+i*5,WOOD[3]) if 56+i*5<y-2 else None
    line(o,(x0+w/2-10,53),(x0+w/2-10,y),WOOD[2],1); line(o,(x0+w/2+2,53),(x0+w/2+2,y),WOOD[1],1); return outline(o)
def spikes(n=9,seed=1,h=30,wide=6,rise=0):
    """row of sharpened logs. rise = pixels it climbs from left to right"""
    r=rnd(seed); W=n*wide+4; o=cv(W,h+14+abs(rise)); 
    for i in range(n):
        x=2+i*wide; y=o.shape[0]-1-(rise*i/max(1,n-1) if rise>0 else abs(rise)*(1-i/max(1,n-1)) if rise<0 else 0); H2=h+r.randint(-4,5); k=r.randint(2); t=y-H2
        rect(o,x,t+4,x+wide,y,WOOD[2+k*0]); rect(o,x,t+4,x+2,y,WOOD[3]); rect(o,x+wide-1,t+4,x+wide,y,WOOD[0]); 
        for j in range(5): rect(o,x+wide/2-.5-j*.55,t+j,x+wide/2+.5+j*.55,t+j+1,WOOD[4]); dot(o,int(x+wide/2),int(t+j),THATCH[4])
        (r.rand()<.5) and rect(o,x+2,t+10+r.randint(8),x+4,t+12+r.randint(8),WOOD[1])
    for q in(.38,.72): 
        for i in range(n*wide): y=o.shape[0]-1-(rise*i/(n*wide) if rise>0 else abs(rise)*(1-i/(n*wide)) if rise<0 else 0); rect(o,2+i,y-h*q,3+i,y-h*q+2,WOOD[1] if i%wide else WOOD[0])
    return outline(o)
def horngate():
    """gate of the camp: tree trunks, a beam and two great tusks, day behind it"""
    w,h=96,100; o=cv(w,h); y=h-1; Y,X=grid(o); m=(X>22)&(X<74)&(Y>50)&(Y<y); tone(o,m,(Y-50)/60.*-.5+.9,[H('6fa868'),H('a9cf78'),H('d8e88f'),H('f6f6bf')],3,.2); d=m&(np.abs(X-48)<(Y-46)*.22); o[d]=(*DIRT[4],255)
    for x in(10,70): logpost(o,x,34,y,16); [rect(o,x,yy,x+16,yy+3,WOOD[1]) for yy in(48,72,90)]; [rect(o,x,yy,x+16,yy+1,LINEN[2]) for yy in(49,73)]
    rect(o,4,36,92,48,WOOD[2]); rect(o,4,36,92,39,WOOD[4]); rect(o,4,46,92,48,WOOD[0]); [rect(o,x,36,x+3,48,WOOD[1]) for x in range(12,90,13)]
    horn(o,44,34,-1,32); horn(o,52,34,1,32); m=F.pm(w,h,[(38,36),(39,28),(48,24),(57,28),(58,36),(53,45),(43,45)]); tone(o,m,.9-(Y-24)/40.,BONE,3,.1); [rect(o,x,32,x+4,36,H('3a2a4c')) for x in(41,51)]; rect(o,47,37,49,40,H('3a2a4c')); return outline(o)
def shutgate(open_):
    """the gate of the camp: 0 = barred with timber, 1 = open"""
    o=horngate()
    if open_: return o
    planks(o,26,50,70,99,7,3,(1,2,2,2)); rect(o,26,50,70,52,WOOD[0])
    for y in(58,84): rect(o,24,y,72,y+7,WOOD[3]); rect(o,24,y,72,y+2,WOOD[4]); rect(o,24,y+6,72,y+7,WOOD[0]); [dot(o,x,y+3,IRN[3]) for x in range(28,71,7)]
    rect(o,42,64,54,82,IRN[1]); rect(o,43,65,53,81,IRN[2]); rect(o,43,65,53,67,IRN[3]); rect(o,46,70,50,74,H('1b1628')); rect(o,47,74,49,78,H('1b1628')); return o
def keypost(full):
    """post beside the door of the hall. The key of the gate hangs on it, carved from a tusk"""
    o=cv(30,46); logpost(o,12,4,45,6); rect(o,8,6,26,10,WOOD[2]); rect(o,8,6,26,8,WOOD[4]); rect(o,8,9,26,10,WOOD[0]); rect(o,9,43,21,46,ROCK[2]); rect(o,9,43,21,44,ROCK[4]); rect(o,22,10,23,14,IRN[2])
    if full:
        Y,X=grid(o); d=np.hypot(X-22.5,Y-18); m=(d<4.6)&(d>1.8); o[m]=(*GLD[3],255); o[m&(X<22)]=(*GLD[4],255); rect(o,21,22,24,36,GLD[3]); rect(o,21,22,22,36,GLD[4]); rect(o,24,30,28,32,GLD[2]); rect(o,24,33,27,36,GLD[2])
    return outline(o)
def cookfire(f=None):
    """wide ring of stones with a high fire"""
    o=cv(56,50); r=rnd(2); 
    for back in(1,0):
        for k in range(16):
            a=2*math.pi*k/16; 
            if (math.sin(a)<0)!=bool(back): continue
            x,y=28+math.cos(a)*23,38+math.sin(a)*8; rect(o,x-4,y-4,x+4,y+4,ROCK[2]); rect(o,x-4,y-4,x+3,y-2,ROCK[4]); rect(o,x+2,y-2,x+4,y+4,ROCK[1])
        if back: rect(o,10,34,46,42,H('4a2a40')); [line(o,a,b,WOOD[1],4) for a,b in(((16,41),(38,34)),((18,34),(41,41)))]; [line(o,a,b,WOOD[3],1) for a,b in(((16,39),(38,32)),)]; [paste(o,KK.flame(k if f is None else (k+f)%4),x,y) for k,x,y in((1,12,16),(2,26,15),(0,19,9))]
    return o
def flagpole(h=50):
    o=cv(28,h+18); logpost(o,12,4,h+17,4); rect(o,4,7,24,10,WOOD[2]); rect(o,4,7,24,8,WOOD[4]); f=KK.flagcloth(14,30); paste(o,f[3:],5,10); horn(o,11,7,-1,8); horn(o,17,7,1,8); return outline(o)
def garden(w=78,h=40):
    o=cv(w,h); r=rnd(4)
    for y in range(2,h-6,10): rect(o,2,y,w-2,y+7,SOIL[1]); rect(o,2,y,w-2,y+2,SOIL[2]); rect(o,2,y+6,w-2,y+7,SOIL[0]); [paste(o,(cabbage() if (y//10)%2 else carrot()),x+r.randint(-1,2),y-4) for x in range(5,w-12,12)]
    return o
def steps(w=34,n=6,step=5,skew=0,c=None):
    """stairs cut in the ground, skew = sideways per step (down to the right when positive)"""
    c=c or [DIRT[0],DIRT[2],DIRT[3],DIRT[4]]; W=w+abs(skew)*n+6; o=cv(W,n*step+6); 
    for i in range(n): x=3+(skew*i if skew>=0 else -skew*(n-1-i)); y=2+i*step; rect(o,x-1,y,x+w+1,y+step+1,c[0]); rect(o,x,y,x+w,y+step-2,c[2]); rect(o,x,y,x+w,y+1,c[3]); rect(o,x,y+step-2,x+w,y+step,c[1]); [rect(o,x+k,y+1,x+k+1,y+step-2,c[1]) for k in range(7+i*3%6,w-3,13)]
    return o
def arcbridge(w=130,rise=9,stone=False,deck=30):
    """bridge from the side, a little arched, with rails. returns deck and front rail as one picture"""
    o=cv(w+12,deck+rise+34); r=rnd(5); C=STONE if stone else WOOD; X0=6
    f=lambda t:-rise*4*t*(1-t); base=rise+14
    for x in range(w):                        # rail behind
        y=base+f(x/w); 
        if not stone: rect(o,X0+x,y-9,X0+x+1,y-7,C[4]); rect(o,X0+x,y-7,X0+x+1,y-6,C[1]); (x%26<4) and rect(o,X0+x,y-12,X0+x+1,y+1,C[2 if x%26 else 3])
        else: rect(o,X0+x,y-6,X0+x+1,y,C[3]); rect(o,X0+x,y-7,X0+x+1,y-5,C[4]); (x%15==0) and rect(o,X0+x,y-5,X0+x+1,y,C[1])
    for x in range(w):
        y=base+f(x/w); k=(x//7); c=(3,2,3,3,2)[k%5]; e=x%7
        if stone: c=(3,3,2,3)[(x//11)%4]; e=x%11; e=3 if e not in(0,10) else e
        rect(o,X0+x,y,X0+x+1,y+deck,C[c]); 
        if e==0: rect(o,X0+x,y,X0+x+1,y+deck,C[4])
        if e in(6,10): rect(o,X0+x,y,X0+x+1,y+deck,C[1])
        rect(o,X0+x,y+deck,X0+x+1,y+deck+(14 if stone else 5),C[1] if not stone else C[2 if (x//9)%2 else 1])
    if stone:
        for yy in(9,18): [rect(o,X0+x,base+f(x/w)+yy+(x//11)%2*4,X0+x+1,base+f(x/w)+yy+1+(x//11)%2*4,C[1]) for x in range(w)]
        Y,X=grid(o); a=((X-X0-w/2)/(w*.27))**2+((Y-(base+deck+19))/20.)**2<1; ring=((X-X0-w/2)/(w*.27+6))**2+((Y-(base+deck+19))/26.)**2<1; ring&=(Y>base+deck-6)&(o[...,3]>0); o[ring]=(*C[3],255); q=ring&((X//7)%2==0); o[q]=(*C[2],255); o[a]=0
    for x in range(w):                        # rail in front
        y=base+f(x/w)+deck-3; 
        if not stone: (x%26<4) and rect(o,X0+x,y-11,X0+x+1,y+6,C[2 if x%26 else 3]); rect(o,X0+x,y-9,X0+x+1,y-7,C[4]); rect(o,X0+x,y-7,X0+x+1,y-6,C[1])
        else: rect(o,X0+x,y-5,X0+x+1,y+4,C[2]); rect(o,X0+x,y-7,X0+x+1,y-4,C[4]); (x%15==0) and rect(o,X0+x,y-4,X0+x+1,y+4,C[1])
    for x in(X0-4,X0+w-4): (box(o,x-1,base+deck+2,9,4,20,x,3),box(o,x-1,base+2,9,4,18,x+1,3)) if stone else (logpost(o,x,base-14,base+4,7),logpost(o,x,base+deck-14,base+deck+8,7))
    if stone: moss(o,5,12)
    return o
def cascade(w=50,hs=(30,34),seed=1,f=0,side=16):
    """waterfall in steps between rocks"""
    W=w+side*2; o=cv(W,sum(hs)+18*len(hs)+8); y=2
    for i,h in enumerate(hs): KK.crag(o,0,side+2,y,y+h+10,seed+i); KK.crag(o,W-side-2,W,y,y+h+10,seed+i+7); rect(o,side,y-2,W-side,y+3,WATER[3]); rect(o,side,y-2,W-side,y-1,WATER[4]); KK.water_drop(o,side,w,y+2,y+h+6,f,seed+i); y+=h+18
    return o
def menhir(h=46,seed=1,c=None):
    """standing stone with a sign that glows"""
    c=c or H('8fe0f0'); o=cv(34,h+12); box(o,4,h+9,20,6,h,seed,3); box(o,1,h+11,26,6,6,seed+1,2); rect(o,11,h-h*.52,16,h-h*.52+18,H('3a3a70')); rect(o,12,h-h*.52+1,15,h-h*.52+17,c); rect(o,13,h-h*.52+3,14,h-h*.52+15,H('f4ffff')); moss(o,seed,3); return outline(o)
def dock(w=62):
    o=cv(w,44); [logpost(o,x,14,43,5) for x in(2,w//2-2,w-8)]; planks(o,0,8,w,26,6,4); rect(o,0,26,w,30,WOOD[1]); rect(o,0,26,w,27,WOOD[3]); c=crate(14); paste(o,c,8,0); paste(o,c,24,2); return outline(o)
def boat(w=74):
    """flat river boat with an oar, from the side"""
    o=cv(w+6,40); y=30; m=F.pm(w+6,40,[(3,16),(10,26),(20,32),(w-16,32),(w-4,26),(w+3,14),(w-6,18),(12,19)],False); Y,X=grid(o); tone(o,m,.75-(Y-14)/26.,WOOD,2,.08)
    for k in(22,26): e=m&(Y==k); o[e]=(*WOOD[1],255)
    e=m&~np.roll(m,1,0); o[e]=(*WOOD[4],255); n=F.pm(w+6,40,[(12,19),(w-6,18),(w-14,22),(18,23)],False); o[n]=(*WOOD[0],255); [rect(o,x,18,x+5,22,WOOD[3]) for x in(26,46)]; line(o,(w-20,4),(w-38,24),WOOD[3],2); rect(o,w-23,1,w-16,8,WOOD[2]); rect(o,w-23,1,w-16,3,WOOD[4]); rect(o,14,12,24,20,LINEN[1]); rect(o,14,12,24,14,LINEN[3]); return o
def throne():
    """chair of the chief: one trunk, two tusks, furs"""
    o=cv(64,72); y=70; rect(o,12,18,52,60,WOOD[2]); rect(o,12,18,16,60,WOOD[3]); rect(o,48,18,52,60,WOOD[1]); [rect(o,x,20,x+1,60,WOOD[1]) for x in(22,31,40)]; rect(o,10,14,54,20,WOOD[3]); rect(o,10,14,54,16,WOOD[4]); horn(o,14,16,-1,16); horn(o,50,16,1,16)
    rect(o,14,40,50,56,LINEN[1]); [rect(o,14+k*4,54,17+k*4,58+(k%3),LINEN[1]) for k in range(9)]; rect(o,14,40,50,43,LINEN[3]); rect(o,8,44,16,y,WOOD[2]); rect(o,8,44,16,47,WOOD[4]); rect(o,48,44,56,y,WOOD[1]); rect(o,48,44,56,47,WOOD[4]); rect(o,16,58,48,y,WOOD[1]); rect(o,16,58,48,60,WOOD[3]); m=F.pm(64,72,[(26,24),(32,20),(38,24),(36,33),(28,33)]); tone(o,m,.8-(grid(o)[0]-20)/30.,BONE,3,.1); rect(o,28,26,31,29,H('3a2a4c')); rect(o,34,26,37,29,H('3a2a4c')); return outline(o)
def weaponrack():
    o=cv(58,50); logpost(o,4,8,49,5); logpost(o,49,8,49,5); rect(o,2,16,56,20,WOOD[3]); rect(o,2,16,56,17,WOOD[4]); rect(o,2,36,56,39,WOOD[2])
    for x,h,k in((14,34,0),(24,38,1),(35,36,2),(44,32,0)): rect(o,x,46-h,x+2,46,WOOD[3]); (rect(o,x-4,46-h,x+6,54-h,IRN[2]),rect(o,x-4,46-h,x+6,48-h,IRN[3])) if k!=1 else (horn(o,x+1,48-h,1,9))
    return outline(o)
def longtable():
    o=cv(84,38); [rect(o,x,20,x+5,37,WOOD[1]) for x in(6,38,72)]; rect(o,0,6,84,22,WOOD[3]); rect(o,0,6,84,8,WOOD[4]); [rect(o,0,y,84,y+1,WOOD[2]) for y in(12,17)]; rect(o,0,22,84,26,WOOD[1])
    for x,c in((12,THATCH),(34,RED),(60,LINEN)): rect(o,x,8,x+10,14,c[1]); rect(o,x,8,x+10,10,c[3])
    m=F.pm(84,38,[(44,14),(50,8),(56,12),(54,17),(46,18)]); tone(o,m,.6,[H('6a3428'),H('9a5036'),H('c87a48')],2,.2); return outline(o)
def furs(w=70,h=34,c=None):
    c=c or [H('4c3e58'),H('6c5a74'),H('8e7a92'),H('b4a2b4')]; o=cv(w,h); Y,X=grid(o); r=rnd(w); u=((X-w/2)/(w/2-2)); v=((Y-h/2)/(h/2-2)); m=(np.abs(u)**2.4+np.abs(v)**2.4+.12*np.sin(X*.9)*np.cos(Y*.8)<1); tone(o,m,.55-u*.2-v*.3+(clump(h,w,3,2)-.5)*.5,c,4,.2,1); return o
def hall_room():
    """inside of the hall of the chief: a round room under the stones. 320 x 180 big pixels. returns picture, left, top, right, bottom of the floor"""
    from scipy.spatial import cKDTree
    w,h=320,180; o=cv(w,h); o[:]=(*H('171226'),255); Y,X=grid(o); L,T_,R_,B=34,54,286,164; cx=160
    wallm=((np.abs((X-cx)/(R_-cx+16))**4+np.clip((B+8-Y)/(B-2.),0,9)**3.2)<1)&(Y<B+6); r=rnd(8); n=420; p=np.stack([r.uniform(0,w,n),r.uniform(0,h,n)],1); d,i=cKDTree(p*[1,1.4]).query(np.stack([X.ravel(),Y.ravel()*1.4],1),k=2); g=(d[:,1]-d[:,0]).reshape(h,w); i=i[:,0].reshape(h,w); LL=.42-(p[i,0]-cx)/w*.35+(r.rand(n)[i]-.5)*.3-(Y<16)*.15
    tone(o,wallm,LL,ROCK[:4],3,.05); e=wallm&(g<1.4); o[e,:3]=np.array(ROCK[0]); e=wallm&(g>=1.4)&np.roll(g<1.4,1,0)&(LL>.4); o[e,:3]=np.array(ROCK[3])
    fl=((np.abs((X-cx)/(R_-cx))**5+np.abs((Y-(T_+B)/2)/((B-T_)/2))**7)<1); n=260; p=np.stack([r.uniform(0,w,n),r.uniform(0,h,n)],1); d,i=cKDTree(p*[1,1.5]).query(np.stack([X.ravel(),Y.ravel()*1.5],1),k=2); g=(d[:,1]-d[:,0]).reshape(h,w); i=i[:,0].reshape(h,w); far=np.hypot((X-cx)/130.,(Y-104)/70.); v=.72-far*.42+(r.rand(n)[i]-.5)*.2
    FL=[H('3a2a48'),H('58405a'),H('7a5a66'),H('a07a74'),H('c29a86')]; tone(o,fl,v,FL,5,.05); e=fl&(g<1.2); o[e,:3]=np.array(FL[0]); e=fl&(g>=1.2)&np.roll(g<1.2,1,0)&(v>.5); o[e,:3]=np.array(FL[4])
    for k in range(9): m=fl&np.roll(~fl,k,0)&(Y<T_+30); o[m,:3]=mix(o[m,:3].astype(float),(26,18,46),.5-k*.05).astype(np.uint8)
    for x in(66,116,204,254): logpost(o,x-4,8,T_+8,8); rect(o,x-7,8,x+7,12,WOOD[3]); rect(o,x-7,8,x+7,9,WOOD[4])
    rect(o,58,6,262,11,WOOD[1]); rect(o,58,6,262,7,WOOD[3])
    for x in(91,229): f=KK.flagcloth(20,38); paste(o,f,x-f.shape[1]//2,14)
    dx=cx; rect(o,dx-16,B-3,dx+16,B+8,THATCH[3]); rect(o,dx-16,B+5,dx+16,B+8,THATCH[4])
    for k in range(22): q=14+k//2; o[B-5-k,dx-q:dx+q,:3]=mix(o[B-5-k,dx-q:dx+q,:3].astype(float),FIRE[4],.30*(1-k/22)).astype(np.uint8)
    dd=np.hypot(X-cx,(Y-108)*1.35)
    for r_,a in((112,.07),(80,.10),(52,.13)): m=(wallm|fl)&(dd<r_); o[m,:3]=mix(o[m,:3].astype(float),FIRE[2],a).astype(np.uint8)
    # a small lily, scratched into the wall behind the chair, hard to see
    for a_,l in((-.6,6),(.6,6),(0,8)): line(o,(136,46),(136+math.sin(a_)*l,46-math.cos(a_)*l),ROCK[4],1)
    line(o,(136,46),(136,52),ROCK[4],1); return o,L,T_,R_,B
def goldkey():
    o=cv(18,30); Y,X=grid(o); d=np.hypot(X-8.5,Y-8); m=(d<7)&(d>3.4); o[m]=(*GLD[3],255); o[m&(X+Y<16)]=(*GLD[4],255); o[m&(X+Y>20)]=(*GLD[2],255); rect(o,7,14,11,28,GLD[3]); rect(o,7,14,8,28,GLD[4]); rect(o,11,20,15,22,GLD[2]); rect(o,11,24,16,27,GLD[2]); [dot(o,a,b,H('f4f0ff')) for a,b in((8,5),(9,5),(8,4))]; return outline(o)
CAMP=dict(hut_a=lambda:hut(78,56,1,1),hut_b=lambda:hut(70,52,2),hut_c=lambda:hut(74,54,3,0,RED),hut_d=lambda:hut(74,54,4,1,LINEN),hut_e=lambda:hut(80,58,5,0,LINEN),stilt_a=lambda:stilts(hut(62,48,6),106,20),stilt_b=lambda:stilts(hut(70,52,7),110,24),rockhall=lambda:rockhall(),watchpost=lambda:watchpost(),horngate=lambda:horngate(),spikes_a=lambda:spikes(9,1),spikes_b=lambda:spikes(9,2),spikes_u=lambda:spikes(8,3,30,6,14),spikes_d=lambda:spikes(8,4,30,6,-14),spikes_s=lambda:spikes(4,5),awning_r=lambda:awning(RED),awning_w=lambda:awning(LINEN),cookfire=lambda:cookfire(),flagpole=lambda:flagpole(),garden=lambda:garden(),bridge_w=lambda:arcbridge(136,9),bridge_small=lambda:arcbridge(64,4,False,22),steps_a=lambda:steps(34,6),steps_r=lambda:steps(32,6,5,4),steps_l=lambda:steps(32,6,5,-4),cascade_a=lambda:cascade(40,(30,40),3),dock=lambda:dock(),menhir=lambda:menhir(),boat=lambda:boat(),throne=lambda:throne(),weaponrack=lambda:weaponrack(),longtable=lambda:longtable(),furs_a=lambda:furs(),furs_b=lambda:furs(54,26,[H('6a4438'),H('8e5e48'),H('b4805e'),H('d8ac84')]))
def sheet(D,out,W0=900,z=2,bg=(85,127,96,255)):
    L=[f() for f in D.values()]; W=cv(W0,2400); W[:]=bg; x=y=4; hh=0
    for s in L:
        if x+s.shape[1]>W0-4: x=4; y+=hh+6; hh=0
        paste(W,s,x,y); x+=s.shape[1]+6; hh=max(hh,s.shape[0])
    Image.fromarray(W[:y+hh+4,:,:3]).resize((W0*z,(y+hh+4)*z),0).save(out)
if __name__=='__main__': sheet(CAMP,'/home/claude/v/camp.png')
