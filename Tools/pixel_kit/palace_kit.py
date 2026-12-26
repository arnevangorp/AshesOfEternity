"""Pieces for level 4, place 2: inside the palace of the King. Beds, shelves, weapons, winches, the inner gate, the throne, the gate to the sea.
No picture is read (the two stone ogres come from the fort). Everything is lit warm from one side, like the walls of castle.py."""
from castle import *; from fort_kit import *
import fort_kit as FK
W0,W1,W2,W3,W4,W5=WAL; T0,T1,T2,T3,T4,T5=TOP; WD=[H(c) for c in('3a2338','5a3644','83503f','ad7248','d8a062')]; GO=[H(c) for c in('7a4628','b87a34','e8ac4a','ffd577','fff3bc')]; CL=[H(c) for c in('8a7c9c','b8aabe','e2d6da','fbf2ee')]; LIT=[H(c) for c in('8a4a2e','d98a3c','ffc864','fff0b0')]; IR=[H(c) for c in('17132a','2c2740','4a4462','7a7492','a8a4bc')]; RR=[H(c) for c in('3a1a34','5e2342','8a3450','b04a5a','d0726e')]
VOID=H('120e1e')
def frame(o,x0,y0,x1,y1,c=WD): rect(o,x0,y0,x1,y1,c[2]); rect(o,x0,y0,x1,y0+1,c[4]); rect(o,x0,y0,x0+1,y1,c[3]); rect(o,x1-1,y0,x1,y1,c[1]); rect(o,x0,y1-1,x1,y1,c[0])
def bunk(seed=1,messy=False):
    """two beds above each other, seen from the foot end"""
    o=cv(50,58); r=rnd(seed); y=57
    for yy in(8,32):                       # upper and lower bed: pillow, blanket, edge
        rect(o,5,yy,45,yy+16,CL[1]); rect(o,5,yy,45,yy+2,CL[2]); rect(o,8,yy+2,24,yy+8,CL[3]); rect(o,8,yy+7,24,yy+8,CL[1]); c=[RR[2],W4,H('6a7a6a')][seed%3]; d=[RR[3],W5,H('8a9a80')][seed%3]
        a=24 if not messy or yy>8 else 30; rect(o,a,yy+1,45,yy+16,c); rect(o,a,yy+1,a+2,yy+16,d); [rect(o,x,yy+3,x+1,yy+15,mixc(c,W0,.4)) for x in range(a+6,45,7)]
        frame(o,3,yy+15,47,yy+21); rect(o,3,yy+21,47,yy+23,VOID) if yy==8 else None
    rect(o,6,31,44,33,W0)
    for x in(1,44): logpost(o,x,2,y,5); rect(o,x,2,x+5,4,WD[4]); rect(o,x+4,4,x+5,y,WD[0])
    for k in(18,24,30,36,42): rect(o,36,k,43,k+1,WD[3])
    return outline(o)
def pilaster(h=60,w=14):
    o=cv(w+4,h); rect(o,2,0,w+2,h,W3); rect(o,2,0,4,h,W5); rect(o,4,0,6,h,W4); rect(o,w,0,w+2,h,W1); [rect(o,2,y,w+2,y+1,W1) or rect(o,2,y+1,w,y+2,W4) for y in range(12,h-8,11)]; rect(o,0,0,w+4,6,T3); rect(o,0,0,w+4,2,T4); rect(o,0,5,w+4,6,W1); rect(o,0,h-8,w+4,h,W4); rect(o,0,h-8,w+4,h-6,T3); rect(o,0,h-1,w+4,h,W0); return o
def litwindow(h=30,w=16):
    o=cv(w+8,h+8); KK.hole(o,0,w+8,0,h+6,T2); KK.hole(o,1,w+7,1,h+6,W4); KK.hole(o,4,w+4,4,h+4,LIT[1]); z=cv(w+8,h+8); KK.hole(z,4,w+4,4,h+4,(1,1,1)); m=z[...,3]>0; Y,X=grid(o); v=1.05-np.hypot((X-w/2-4)/w,(Y-h*.6)/h)*1.2; tone(o,m,v,[LIT[0],LIT[1],LIT[2],LIT[3]],5,.1); o[m&((X==w//2+4)|(Y%9==4)|((X+Y)%9==0)&(Y<h*.45))]=(*LIT[0],255); rect(o,0,h+4,w+8,h+8,T3); rect(o,0,h+4,w+8,h+5,T4); rect(o,0,h+7,w+8,h+8,W1); return o
def smalldoor(h=48,w=34):
    """arched door of a side room, shut for good"""
    o=cv(w+14,h+8); y=h+8; KK.hole(o,0,w+14,0,y,T3); KK.hole(o,1,w+13,2,y,T2); KK.hole(o,4,w+10,4,y,GO[1]); KK.hole(o,5,w+9,5,y,W1); z=cv(w+14,h+8); KK.hole(z,7,w+7,8,y,(1,1,1)); d=cv(w+14,h+8); planks(d,7,0,w+7,y,6,4,(1,2,2)); [(rect(d,7,q,w+7,q+4,IR[1]),rect(d,7,q,w+7,q+1,IR[3]),[dot(d,x,q+2,IR[4]) for x in range(10,w+6,6)]) for q in(20,y-14)]; rect(d,w//2+6,0,w//2+8,y,WD[0]); rect(d,w//2+10,y-24,w//2+13,y-21,GO[3]); k=z[...,3]>0; o[k]=d[k]; [rect(o,x,q,x+4,q+1,W1) for q in range(16,y,9) for x in(1,w+9)]; return o
def shelfgoods(seed=1,w=54):
    r=rnd(seed); o=cv(w,56); rect(o,0,2,w,55,WD[0]); [logpost(o,x,0,55,4) for x in(0,w-4)]
    for y in(16,34,52):
        x=5
        while x<w-9:
            k=r.randint(4); q=r.randint(8,13); hh=r.randint(7,12); hh=min(hh,w-x) 
            if x+q>w-4: break
            if k<2: rect(o,x,y-hh,x+q,y,WD[2]); rect(o,x,y-hh,x+q,y-hh+2,WD[3]); rect(o,x+q-1,y-hh,x+q,y,WD[1]); rect(o,x+2,y-hh+5,x+q-2,y-hh+6,WD[1])
            elif k==2: m=em_(o,x+q/2,y-hh/2,q/2,hh/2); tone(o,m,.75-(X_(o)-x)/q*.5,[H('6a5648'),H('94785c'),H('c4a47c')],seed,.1)
            else: rect(o,x+2,y-hh,x+q-3,y,[RR[2],H('5a7a6a'),W5][r.randint(3)]); rect(o,x+2,y-hh,x+3,y,CL[2]); rect(o,x+3,y-hh-2,x+q-4,y-hh,WD[3])
            x+=q+r.randint(1,4)
        rect(o,2,y,w-2,y+3,WD[3]); rect(o,2,y,w-2,y+1,WD[4]); rect(o,2,y+3,w-2,y+4,VOID)
    return outline(o)
def em_(o,x,y,a,b): return ((X_(o)+.5-x)/a)**2+((Y_(o)+.5-y)/b)**2<=1
def cratepile(seed=1):
    o=cv(56,46); r=rnd(seed)
    def cr(x,y,w,h): frame(o,x,y,x+w,y+h); rect(o,x+1,y+1,x+w-1,y+5,WD[3]); rect(o,x+2,y+6,x+w-2,y+7,WD[0]); line(o,(x+3,y+9),(x+w-4,y+h-3),WD[1],1); rect(o,x+1,y+5,x+w-1,y+6,WD[4])
    a=[(2,24,20,20),(23,22,22,22),(8,6,20,20)] if seed%2 else [(4,22,24,22),(30,26,18,18),(26,8,20,19)]
    for q in a: cr(*q)
    return outline(o)
def sack(seed=1): o=cv(24,26); m=em_(o,12,17,10,8)|(em_(o,12,8,5,5)); tone(o,m,.85-(X_(o)-6)/20-(Y_(o)-8)/60,[H('5c4844'),H('88705c'),H('b89c78'),H('dcc49c')],seed,.12); rect(o,8,8,16,10,WD[1]); return outline(o)
def spears(seed=1):
    o=cv(46,60); frame(o,0,46,46,56); 
    for i,x in enumerate(range(4,42,8)): rect(o,x,14,x+2,50,WD[3]); rect(o,x+1,14,x+2,50,WD[1]); m=F.pm(46,60,[(x-3,14),(x+1,1),(x+5,14),(x+1,18)],False); o[m]=(*IR[3],255); o[m&(X_(o)<=x)]=(*IR[4],255)
    rect(o,0,26,46,29,WD[2]); rect(o,0,26,46,27,WD[4]); return outline(o)
def armorrow():
    """three suits of the guard on their stands"""
    o=cv(76,56)
    for i in range(3):
        x=4+i*24; rect(o,x+8,36,x+11,54,WD[2]); rect(o,x+2,52,x+17,55,WD[1]); m=F.pm(76,56,[(x,18),(x+5,14),(x+14,14),(x+19,18),(x+17,26),(x+15,40),(x+4,40),(x+2,26)],False); tone(o,m,.85-(X_(o)-x)/24-(Y_(o)-14)/70,IR[1:],i,.1); rect(o,x+4,30,x+15,32,WD[2]); m=em_(o,x+9.5,8,6,7); tone(o,m,.95-(X_(o)-x-3)/14,IR[1:],i,.1); rect(o,x+5,8,x+14,10,IR[0]); dot(o,x+9,24,GO[3]); rect(o,x+9,14,x+10,38,IR[1])
    return outline(o)
def smithtable(seed=1):
    o=cv(56,38); rect(o,4,20,9,37,WD[1]); rect(o,47,20,52,37,WD[1]); rect(o,1,10,55,22,WD[3]); rect(o,1,10,55,11,WD[4]); rect(o,1,22,55,26,WD[1]); [rect(o,1,y,55,y+1,WD[2]) for y in(14,18)]
    if seed==1: line(o,(10,18),(28,12),IR[3],3); line(o,(10,18),(28,12),IR[4],1); rect(o,34,11,44,17,IR[2]); rect(o,34,11,44,12,IR[4]); rect(o,38,16,40,22,WD[2])
    else: rect(o,8,6,13,16,CL[2]); rect(o,9,3,12,6,LIT[2]); m=em_(o,30,14,9,4); o[m]=(*CL[1],255); o[em_(o,30,13,7,3)]=(*H('8a5a44'),255); rect(o,42,8,48,16,GO[1]); rect(o,42,8,43,16,GO[3])
    return outline(o)
def feasttable():
    """the table that is laid every evening for a king who does not come"""
    w=168; o=cv(w,62); r=rnd(4); rect(o,12,44,18,61,WD[1]); rect(o,w-18,44,w-12,61,WD[1]); rect(o,w//2-3,44,w//2+3,61,WD[0]); rect(o,2,18,w-2,44,WD[3]); planks(o,2,18,w-2,44,28,3,(2,3,3)); rect(o,2,18,w-2,19,WD[4]); rect(o,2,44,w-2,50,WD[1]); rect(o,2,44,w-2,45,WD[4]); rect(o,w//2-26,18,w//2+26,48,RR[2]); [rect(o,x,18,x+1,48,GO[2]) for x in(w//2-24,w//2+23)]; rect(o,w//2-26,47,w//2+26,48,GO[1])
    for x in range(12,w-14,19):
        for y in(24,38): m=em_(o,x+3,y,6,3.4); o[m]=(*CL[1],255); o[em_(o,x+3,y-.6,4.4,2.2)]=(*CL[3],255)
        rect(o,x+11,21,x+14,27,GO[2]); rect(o,x+11,21,x+12,27,GO[4])
    for x in(36,66,99,130): rect(o,x,12,x+4,24,CL[2]); rect(o,x+3,12,x+4,24,CL[0]); rect(o,x+1,6,x+3,12,LIT[2]); rect(o,x+1,8,x+2,11,LIT[3]); rect(o,x-2,23,x+6,26,GO[1])
    m=em_(o,w/2,30,13,6); o[m]=(*GO[1],255); m=em_(o,w/2,27,10,6); tone(o,m,.8-(X_(o)-w/2)/26,[H('6a3428'),H('a25a34'),H('d08a4a')],2,.2); return outline(o)
def bench(w=62): o=cv(w,20); rect(o,5,9,10,19,WD[1]); rect(o,w-10,9,w-5,19,WD[1]); rect(o,0,3,w,10,WD[3]); rect(o,0,3,w,4,WD[4]); rect(o,0,9,w,11,WD[0]); return outline(o)
def chandelier():
    o=cv(74,76); [rect(o,36,y,38,y+3,IR[3 if y//4%2 else 2]) for y in range(0,34,4)]; [line(o,(37,32),(x,56),IR[2],1) for x in(8,37,66)]; m=em_(o,37,58,32,9)&~em_(o,37,56,27,6); o[m]=(*GO[1],255); o[m&(Y_(o)>62)]=(*GO[2],255); o[em_(o,37,58,32,9)&~em_(o,37,57,32,9)]=(*GO[0],255)
    for x,y in((6,56),(18,63),(32,66),(46,65),(58,61),(67,55),(24,50),(48,50)): rect(o,x,y-9,x+3,y,CL[2]); rect(o,x,y-14,x+3,y-9,LIT[2]); rect(o,x+1,y-15,x+2,y-10,LIT[3])
    return o
def winch(k=0):
    """wheel with a chain that goes up into the wall. k=0 tight, 1..3 running, 4 loose"""
    o=cv(54,78); y=77; Y,X=grid(o); [rect(o,40,q-(k%2)*3,43,q-(k%2)*3+4,IR[3 if (q//5)%2 else 2]) for q in range(0,42 if k<4 else 12,5)]; rect(o,37,0,46,5,IR[1]); rect(o,37,0,46,1,IR[3])
    for x in(6,42): frame(o,x,36,x+7,y); rect(o,x-3,y-6,x+10,y,WD[1]); rect(o,x-3,y-6,x+10,y-5,WD[3])
    rect(o,12,46,44,58,WD[1]); rect(o,12,46,44,48,WD[3]); [rect(o,x,46,x+2,58,IR[2 if (x//3)%2 else 3]) for x in range(16,40,3)] if k<4 else [rect(o,x,54+(x%5),x+2,72,IR[2]) for x in(18,24,31)]
    a0=k*.4; cx,cy=27,52; m=(np.hypot(X-cx,Y-cy)<19)&(np.hypot(X-cx,Y-cy)>15); o[m]=(*WD[3],255); o[m&(np.hypot(X-cx+1,Y-cy+1)>18)]=(*WD[4],255); o[m&(np.hypot(X-cx,Y-cy)<16)]=(*WD[1],255)
    for i in range(6): a=a0+i*math.pi/3; line(o,(cx,cy),(int(cx+math.cos(a)*22),int(cy+math.sin(a)*22)),WD[2],2); dot(o,int(cx+math.cos(a)*22),int(cy+math.sin(a)*22),WD[4])
    o[np.hypot(X-cx,Y-cy)<4]=(*IR[3],255); o[np.hypot(X-cx,Y-cy)<2]=(*GO[3],255); return outline(o)
def bigskull(o,cx,cy,s=1.):
    """beast skull over the gate"""
    q=lambda p:[(cx+a*s,cy+b*s) for a,b in p]; h,w=o.shape[:2]; m=F.pm(w,h,q([(-13,-10),(0,-13),(13,-10),(15,0),(9,9),(7,20),(0,23),(-7,20),(-9,9),(-15,0)])); tone(o,m,.86-(X_(o)-cx)/(48*s)-(Y_(o)-cy)/(60*s),TUS,4,.10)
    for k in(-1,1): tusk(o,cx+k*13*s,cy-4*s,k,int(26*s),int(9*s)); e=F.pm(w,h,q([(k*4,-1),(k*11,-4),(k*11,3),(k*6,5)])); o[e]=(*VOID,255); o[F.pm(w,h,q([(k*1,9),(k*3.4,14),(k*1.2,15)]),False)]=(*VOID,255)
def greatgate(open_=False):
    """inner gate of the palace"""
    w=150; o=cv(w,132); y=131; Y,X=grid(o); rect(o,6,30,w-6,y,W3); 
    for j,q in enumerate(range(30,y,9)):
        rect(o,6,q,w-6,q+1,W1); [rect(o,x,q,x+1,q+9,W1) for x in range(12+(j%2)*8,w-6,17)]; rect(o,6,q+1,w-6,q+2,W4)
    for x in(2,w-22): rect(o,x,22,x+20,y,W4); rect(o,x,22,x+3,y,T3); rect(o,x+17,22,x+20,y,W2); [rect(o,x,q,x+20,q+1,W2) for q in range(32,y,11)]; rect(o,x-2,18,x+22,26,T3); rect(o,x-2,18,x+22,20,T5); rect(o,x-2,25,x+22,26,W1); rect(o,x-2,y-9,x+22,y,T2); rect(o,x-2,y-9,x+22,y-7,T4)
    rect(o,18,24,w-18,34,T3); rect(o,18,24,w-18,26,T5); rect(o,18,33,w-18,34,W1); KK.hole(o,31,w-31,44,y,T4); KK.hole(o,33,w-33,46,y,T3); KK.hole(o,37,w-37,50,y,GO[1]); KK.hole(o,39,w-39,52,y,W0); z=cv(w,132); KK.hole(z,41,w-41,54,y,(1,1,1)); k=z[...,3]>0; d=cv(w,132)
    if open_: o[k]=0
    else:
        planks(d,41,40,w-41,y,9,6,(1,2,2,3)); [(rect(d,41,q,w-41,q+6,IR[1]),rect(d,41,q,w-41,q+1,IR[3]),[(rect(d,x,q+2,x+2,q+4,IR[4])) for x in range(45,w-42,8)]) for q in(66,90,114)]; rect(d,w//2-1,40,w//2+1,y,VOID); [(rect(d,w//2+s*9-3,96,w//2+s*9+3,103,GO[1]),rect(d,w//2+s*9-1,98,w//2+s*9+1,101,WD[0])) for s in(-1,1)]; o[k]=d[k]
    for x,s_ in((12,1),(w-12,-1)): tusk(o,x,20,s_,20,11)
    bigskull(o,w/2,34,.95); return outline(o)
def bigthrone():
    """the seat of the King: three steps, a back as high as a house, tusks, gold"""
    w=176; o=cv(w,160); y=159; Y,X=grid(o); cx=w/2
    for i,(a,b) in enumerate(((0,12),(12,24),(24,36))): rect(o,1+a,y-b,w-1-a,y-b+13,FLO[2 if i%2 else 1]); rect(o,1+a,y-b,w-1-a,y-b+4,FLO[5]); rect(o,1+a,y-b+4,w-1-a,y-b+5,FLO[3]); [rect(o,x,y-b+5,x+1,y-b+12,FLO[1]) for x in range(int(12+a),int(w-a),19)]
    m=F.pm(w,160,[(cx-42,y-36),(cx-45,y-104),(cx-36,y-128),(cx,y-142),(cx+36,y-128),(cx+45,y-104),(cx+42,y-36)],False); tone(o,m,.70-(X-cx)/130.-(Y-y+100)/300.,TOP,5,.1); e=m&~ndi.binary_erosion(m,np.ones((3,3)),iterations=3); o[e]=(*GO[1],255); e2=e&~np.roll(m,1,0); o[e2]=(*GO[4],255); e=m&~np.roll(m,1,1); o[e]=(*GO[3],255)
    m=F.pm(w,160,[(cx-30,y-36),(cx-31,y-102),(cx-24,y-118),(cx,y-127),(cx+24,y-118),(cx+31,y-102),(cx+30,y-36)],False); tone(o,m,.62-(X-cx)/100.+np.sin(X*.55)*.10,RR,6,.06); e=m&~ndi.binary_erosion(m,np.ones((3,3))); o[e]=(*RR[0],255); ogresign(o,cx,y-98,2.5,GO[3])
    for s_ in(-1,1): x=cx+s_*53; rect(o,x-13,y-74,x+13,y-34,T2); rect(o,x-13,y-74,x+13,y-69,T5); rect(o,x-13,y-69,x-9,y-34,T3); rect(o,x+9,y-69,x+13,y-34,T1); rect(o,x-13,y-42,x+13,y-40,GO[2]); bigskull(o,x,y-56,.42); tusk(o,cx+s_*40,y-122,s_,36,12); tusk(o,cx+s_*56,y-74,-s_,20,9)
    rect(o,cx-30,y-54,cx+30,y-36,RR[2]); rect(o,cx-30,y-54,cx+30,y-50,RR[4]); rect(o,cx-15,y-36,cx+15,y,RR[2]); [rect(o,cx-15,y-b+4,cx+15,y-b+6,RR[0]) for b in(12,24,36)]; [rect(o,x,y-36,x+2,y,GO[2]) for x in(cx-15,cx+13)]; return outline(o)
def wallbanner(w=30,h=86):
    o=cv(w+8,h+6); x0=4; rect(o,0,1,w+8,5,WD[1]); rect(o,0,1,w+8,2,WD[4]); [rect(o,x,0,x+3,6,GO[2]) for x in(0,w+5)]
    for x in range(w):
        b=int(h-8-abs(x-w/2+.5)*.0-(8-abs((x%10)-5)*1.6)); f=math.sin(x*.5+.4)
        for y in range(b): k=2 if f>-.4 else 1; k=3 if f>.75 else k; dot(o,x0+x,5+y,RR[k] if y>3 else RR[0])
        dot(o,x0+x,5+b,GO[1])
    for x in(2,w-3): [dot(o,x0+x,y,GO[2]) for y in range(6,h-14)]
    ogresign(o,x0+w/2-.5,h*.40,w/18,GO[3]); return o
def seagate(open_=False):
    """the way out behind the throne: once it is open you see the water and the first light"""
    w=112; o=cv(w,140); y=139; Y,X=grid(o); rect(o,4,30,w-4,y,W3); [rect(o,4,q,w-4,q+1,W1) for q in range(30,y,9)]; 
    for x in(0,w-20): rect(o,x,18,x+20,y,T2); rect(o,x,18,x+3,y,T4); rect(o,x+16,18,x+20,y,T1); [rect(o,x,q,x+20,q+1,T1) for q in range(32,y,12)]; rect(o,x-1,14,x+21,22,GO[1]); rect(o,x-1,14,x+21,16,GO[4]); rect(o,x-1,y-10,x+21,y,T3); rect(o,x-1,y-10,x+21,y-8,T5)
    rect(o,18,20,w-18,32,T3); rect(o,18,20,w-18,22,T5); rect(o,18,30,w-18,32,GO[1]); KK.hole(o,19,w-19,38,y,T4); KK.hole(o,22,w-22,41,y,GO[2]); KK.hole(o,24,w-24,43,y,W0); z=cv(w,140); KK.hole(z,26,w-26,46,y,(1,1,1)); k=z[...,3]>0
    if open_:
        d=cv(w,140); d[...,3]=255; hz=98; v=np.clip((Y-46)/(hz-46),0,1); d[...,:3]=F.ramp_at([H('4a3a7a'),H('8a5a94'),H('d47c86'),H('ffb27a'),H('ffe2a0')],v,F.bayer(140,w),.9); q=Y>=hz; d[q,:3]=F.ramp_at([H('ffcf90'),H('b87c9a'),H('5a5a9a'),H('3a4480')],np.clip((Y-hz)/30.,0,1),F.bayer(140,w),.9)[q]; s_=np.hypot(X-w*.5,(Y-hz))<11; d[s_&(Y<hz),:3]=H('fff6cc'); m=(Y>hz)&(np.abs(X-w*.5)<4+(Y-hz)*.5)&((X*3+Y*7)%11<4); d[m,:3]=H('ffe9b0'); m=F.pm(w,140,[(64,hz),(72,hz-9),(76,hz-13),(80,hz-8),(88,hz)],False); d[m,:3]=H('5a3a6a'); m=Y>=128; d[m,:3]=T4; d[(Y==128),:3]=T5; o[k]=d[k]
    else: d=cv(w,140); planks(d,26,40,w-26,y,8,9,(1,2,2)); [(rect(d,26,q,w-26,q+6,GO[0]),rect(d,26,q,w-26,q+1,GO[2]),[rect(d,x,q+2,x+2,q+4,GO[3]) for x in range(29,w-27,8)]) for q in(64,92,120)]; rect(d,w//2-1,40,w//2+1,y,VOID); o[k]=d[k]
    ogresign(o,w/2,27,1.0,GO[3]); [tusk(o,x,17,s_,17,9) for x,s_ in((10,1),(w-10,-1))]; return outline(o)
def widebars(k=0,w=116,h=62):
    """iron bars over the whole width of the great stairs; k 0..4 sinks into the floor"""
    o=cv(w,h+8); z=cv(w,h+8); [ (rect(z,x,8,x+4,h+4,IR[2]),rect(z,x,8,x+1,h+4,IR[4]),rect(z,x+3,8,x+4,h+4,IR[1]),[dot(z,x+1+a,7-b,IR[4]) for a in(0,1) for b in range(5)]) for x in range(3,w-4,10)]; [(rect(z,0,q,w,q+4,IR[2]),rect(z,0,q,w,q+1,IR[4]),rect(z,0,q+3,w,q+4,IR[0])) for q in(18,42)]; d=int(k/4*(h-3)); 
    if d: o[d:h+4]=z[:h+4-d]; 
    else: o=z
    o[h+4:]=0; rect(o,0,h+3,w,h+6,IR[0]); rect(o,0,h+3,w,h+4,IR[2]); return o
def greatstairs(iw=112,h=168):
    o=cv(iw+2,h); n=18; hs=h/n
    for i in range(n): a,b=int(i*hs),int((i+1)*hs); f=(n-i)/n; c=lambda k:mixc(TOP[k],W1,.10+.30*(1-f)); rect(o,0,a,iw+2,b,c(3)); rect(o,0,a,iw+2,a+2,c(5)); rect(o,0,b-3,iw+2,b,c(1)); rect(o,0,b-1,iw+2,b,c(0)); [rect(o,x,a+2,x+1,b-3,c(2)) for x in range((i%2)*9+6,iw,19)]; cx=iw//2+1; rect(o,cx-17,a,cx+17,b,RR[2]); rect(o,cx-17,a,cx+17,a+2,RR[3]); rect(o,cx-17,b-3,cx+17,b,RR[0]); [rect(o,x,a,x+2,b-3,GO[2]) for x in(cx-17,cx+15)]
    return o
def stairpost(h=52):
    """end of the stair wall with a tusk on it"""
    o=cv(34,h+44); y=h+43; rect(o,5,y-h,29,y,T2); rect(o,5,y-h,8,y,T4); rect(o,25,y-h,29,y,T1); [rect(o,5,q,29,q+1,T1) for q in range(y-h+12,y,11)]; rect(o,2,y-h-4,32,y-h+4,T3); rect(o,2,y-h-4,32,y-h-2,T5); rect(o,2,y-h+3,32,y-h+4,W1); rect(o,2,y-9,32,y,T3); rect(o,2,y-9,32,y-7,T5); rect(o,13,y-h+16,21,y-h+26,GO[1]); tusk(o,17,y-h-3,1,38,14); return outline(o)
def cheek(h=168): o=cv(16,h); rect(o,0,0,16,h,T3); rect(o,0,0,3,h,T5); rect(o,13,0,16,h,W2); [rect(o,0,q,16,q+1,T1) or rect(o,1,q+1,13,q+2,T4) for q in range(9,h,12)]; return o
def ringfloor(w=300,h=190):
    """round floor of the throne hall with the sign of the King"""
    o=cv(w,h); Y,X=grid(o); d=np.hypot((X-w/2+.5)/(w/2),(Y-h/2+.5)/(h/2)); a=np.arctan2((Y-h/2)/h,(X-w/2)/w); m=d<1; tone(o,m,.60+(clump(h,w,5,6)-.5)*.16,FLO,5,.12); q=(d>.62)&(d<.95); tone(o,q,.44+(clump(h,w,7,8)-.5)*.14,FLO,8,.1); q2=q&((np.abs((a*180/np.pi)%15)<1.2)); o[q2]=(*FLO[0],255); q=d<.58; tone(o,q,.20+np.where((d*22)%2<.24,-.08,0),FLO,6,.05)
    t=cv(w,w); t[...,3]=255; ogresign(t,w/2,w/2-4,w/30,(1,2,3)); z=cv2.resize((t[...,0]==1).astype(np.uint8)*255,(w,h),interpolation=cv2.INTER_AREA)>120; e=(np.abs(d-.985)<.012)|(np.abs(d-.95)<.007)|(np.abs(d-.60)<.013); o[e]=(*GO[2],255); z&=d<.56; o[z]=(*GO[2],255); e=z&~np.roll(z,1,0); o[e]=(*GO[4],255); e=z&~np.roll(z,-1,0); o[e]=(*GO[0],255)
    for i in range(4):
        p=i*math.pi/2; ux,uy=math.cos(p),math.sin(p); m=F.pm(w,h,[(w/2+(ux*r_-uy*s_)*w/2,h/2+(uy*r_+ux*s_)*h/2) for r_,s_ in((.64,0),(.76,.05),(.94,0),(.76,-.05))],False); o[m]=(*GO[2],255)
    return o
def barricaded(): return bench()
PAL=dict(bunk_a=lambda:bunk(0),bunk_b=lambda:bunk(1),bunk_c=lambda:bunk(2,True),pilaster=lambda:pilaster(),pilaster_l=lambda:pilaster(118,18),litwindow=lambda:litwindow(),bigwindow=lambda:litwindow(52,26),smalldoor=lambda:smalldoor(),shelf_a=lambda:shelfgoods(1),shelf_b=lambda:shelfgoods(5),shelf_c=lambda:shelfgoods(9,64),cratepile_a=lambda:cratepile(1),cratepile_b=lambda:cratepile(2),sack_a=lambda:sack(1),sack_b=lambda:sack(5),spears=lambda:spears(),armorrow=armorrow,smithtable=lambda:smithtable(1),eattable=lambda:smithtable(2),feasttable=feasttable,bench_long=lambda:bench(),chandelier=chandelier,winch=lambda:winch(0),winch_1=lambda:winch(1),winch_4=lambda:winch(4),greatgate_0=lambda:greatgate(0),greatgate_1=lambda:greatgate(1),bigthrone=bigthrone,wallbanner=lambda:wallbanner(),wallbanner_s=lambda:wallbanner(22,50),seagate_0=lambda:seagate(0),seagate_1=lambda:seagate(1),widebars=lambda:widebars(0),stairpost=lambda:stairpost(),greatstairs=greatstairs,cheek=cheek,ringfloor=ringfloor)
if __name__=='__main__': sheet(PAL,'/tmp/wd/pk.png',760,2,(74,64,110,255))
