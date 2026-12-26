"""More buildings and things for the bigger village of level 1: roofs in other colours, an inn, a chapel, market stalls, hives, graves, animals."""
from kit2 import *; import kit2 as K2
SLATE=ramp('3d3763','564f82','7470a4','979ac2','c4c8e2'); ROSE=ramp('5c2f50','87445a','ae5f62','cd8374','eebb98'); MOSS=ramp('3a4a52','4d6a5c','6d8a66','96ab70','cfd092')
def roofed(col,fn,*a,**k):
    old=K2.THATCH; K2.THATCH=col
    try: return fn(*a,**k)
    finally: K2.THATCH=old
def board(o,x,y,icon):
    """a sign that hangs out from the wall"""
    rect(o,x,y,x+17,y+2,IRON[1]); [rect(o,xx,y+2,xx+1,y+5,IRON[2]) for xx in(x+3,x+13)]; rect(o,x+1,y+5,x+16,y+17,WOOD[1]); rect(o,x+2,y+6,x+15,y+16,WOOD[3]); rect(o,x+2,y+6,x+15,y+7,WOOD[4])
    for j,r in enumerate(icon):
        for i,c in enumerate(r):
            if c!='.': dot(o,x+4+i,y+8+j,dict(k=OUT,y=FIRE[3],w=LINEN[3],r=FIRE[1],b=WATER[3],g=IRON[3])[c])
MUG=['yyyyy...','wwwwwww.','wyyyw.w.','wyyywww.','wyyyw...','wwwww...']; LOAF=['.........','..yyyyy..','.yyryryy.','.yyyyyyy.','.rrrrrrr.']; HAMMER=['.ggggg...','.gggggg..','...k.....','...k.....','...k.....','...k.....']
def inn():
    o=house_front(128,14,.5,(.13,.5,.87),(.70,.92,14,34,'wood'),.2,wh=73,rh=46,moss=.05); m=13; yt=23; ye=yt+46; yb=ye+73-6; mid=ye+27
    rect(o,m,mid,m+128,mid+5,WOOD[2]); rect(o,m,mid,m+128,mid+1,WOOD[4]); rect(o,m,mid+4,m+128,mid+5,WOOD[0])
    for x in(m+34,m+90): rect(o,x,ye+1,x+4,mid,WOOD[2]); rect(o,x,ye+1,x+1,mid,WOOD[3])
    for x in(m+12,m+101): window(o,x+2,mid+9,16,14,True,True)
    board(o,m+81,mid+7,MUG); return o
def wanderer(lit=False):
    """the big house of the old wanderer: two floors, shut for a very long time. lit = somebody lives there again"""
    old=K2.FIRE; K2.FIRE=old if lit else ramp('2a2340','352c4e','40365c','4b4068','6a5c88')
    try:
        o=roofed(SLATE,house_front,116,44,.5,(.14,.86),(.08,.28,12,32,'wood'),.8,wh=73,rh=48,moss=.14,box=lit,shut=True,lamp=lit); m=13; yt=23; ye=yt+48; yb=ye+73-6; mid=ye+27
        rect(o,m,mid,m+116,mid+5,WOOD[2]); rect(o,m,mid,m+116,mid+1,WOOD[4]); rect(o,m,mid+4,m+116,mid+5,WOOD[0])
        for x in(m+34,m+78): rect(o,x,ye+1,x+4,mid,WOOD[2]); rect(o,x,ye+1,x+1,mid,WOOD[3])
        window(o,m+50,ye+4,15,13,False,False,not lit)
        for x in(m+10,m+90): window(o,x+2,mid+9,16,14,True,lit,not lit)
    finally: K2.FIRE=old
    q=rnd(8)          # ivy climbs up the left corner
    for _ in range(150 if not lit else 90):
        y=q.randint(ye-14,yb-3); x=m-3+int(abs(q.normal(0,1))*(3+(y-ye+14)*.10)); k=q.randint(1,4); rect(o,x,y,x+3,y+2,LEAF[k]); dot(o,x,y,LEAF[min(4,k+1)])
    c=m+58; rect(o,c-1,mid+8,c+2,mid+9,THATCH[3]) if lit else None
    return o
def sign_on(o,x,y,icon): board(o,x,y,icon); return o
def chapel():
    """small stone chapel with a bell and a lily above the door"""
    old=K2.plaster; K2.plaster=lambda o,x0,y0,x1,y1,seed=1,dark=0: (stones(o,x0,y0,x1,y1,seed,6),rect(o,x0,y0,x1,y0+4,STONE[1]))
    try: b=roofed(SLATE,house_gable,72,21,False,False,False,40,58)
    finally: K2.plaster=old
    h,w=b.shape[:2]; o=cv(w,h+30); paste(o,b,0,30); c=w//2
    # gable in stone with a round window
    yt=45; ye=yt+58; mk=cv(w,h+30); stones(mk,17,yt,w-17,ye,5,6)
    for y in range(yt+18,ye-2):
        hw=int(36*(y-yt)/58)-9
        if hw>0: o[y,c-hw:c+hw]=mk[y,c-hw:c+hw]
    for y in range(-9,10):
        for x in range(-9,10):
            d=math.hypot(x,y)
            if d<9.2: dot(o,c+x,ye-21+y,WOOD[1] if d>7.4 else STONE[0] if x==0 or y==0 else [LILAC[3],LILAC[2],WATER[4],FIRE[3]][(x>0)+2*(y>0)] if d<6.6 else STONE[4])
    # bell tower on the ridge
    rect(o,c-11,16,c+11,40,STONE[2]); stones(o,c-11,16,c+11,40,8,5); rect(o,c-6,19,c+6,36,OUT)
    for y,hw in enumerate((1,2,2,3,3,3,4,5)): rect(o,c-hw,22+y,c+hw,23+y,THATCH[3 if y<6 else 4]); dot(o,c+hw-1,22+y,THATCH[1])
    rect(o,c-1,30,c+1,32,WOOD[1])
    for y in range(17): hw=1+int(y*.9); [dot(o,c+x,y,SLATE[4 if x<-hw+2 else 3 if x<0 else 2 if x<hw-1 else 1] if y%5 else SLATE[1]) for x in range(-hw,hw+1)]
    rect(o,c-13,15,c+14,17,SLATE[1]); return outline(o)
def stall(col,goods,seed=1):
    o=cv(64,58); [beam(o,x,12,56,3) for x in(3,58)]; rect(o,2,34,62,50,WOOD[1]); [rect(o,x,37,x+7,50,WOOD[2 if (x//8)%2 else 3]) for x in range(2,61,8)]; rect(o,0,32,64,36,WOOD[3]); rect(o,0,32,64,33,WOOD[4]); rect(o,2,50,62,51,WOOD[0]); rect(o,6,14,58,32,H('4a3456')); goods(o,rnd(seed))
    for y in range(17):
        a=max(0,5-y//2)
        for x in range(a,64-a): s=((x-2)//8)%2; L=19+(2 if (x-2)%8 in(3,4) else 1 if (x-2)%8 in(1,2,5,6) else 0); c=(LINEN if s else col)[3 if y<4 else 2 if y<12 else 1]; dot(o,x,y,c)
    for x in range(64): s=((x-2)//8)%2; n=[1,3,4,4,4,4,3,1][(x-2)%8]; rect(o,x,17,x+1,17+n,(LINEN if s else col)[2]); dot(o,x,16+n,(LINEN if s else col)[1])
    return outline(o)
def g_glass(o,q):
    for i,x in enumerate(range(5,58,9)): c=[WATER[3],FIRE[1],THATCH[3],LILAC[2],LEAF[3],WATER[4]][i%6]; rect(o,x,25,x+6,32,c); rect(o,x+2,21,x+4,25,c); rect(o,x+1,26,x+2,30,LINEN[3]); rect(o,x+5,26,x+6,32,shade(c,.7)); rect(o,x+2,20,x+4,21,WOOD[2])
def g_food(o,q):
    for x in range(4,60,14): rect(o,x,27,x+12,33,WOOD[2]); rect(o,x,27,x+12,28,WOOD[4]); c=[FIRE[1],LEAF[3],THATCH[3],FIRE[2]][x//14%4]; [rect(o,x+1+i*3,24+(i%2),x+4+i*3,27,c) for i in range(4)]; [dot(o,x+1+i*3,24+(i%2),shade(c,1.2)) for i in range(4)]
def g_moth(o,q):
    for i,x in enumerate((8,24,40)): rect(o,x,20,x+12,32,H('2c2348')); [rect(o,xx,20,xx+1,32,IRON[3]) for xx in range(x,x+13,4)]; rect(o,x-1,19,x+13,20,IRON[3]); rect(o,x-1,31,x+13,33,IRON[1]); [rect(o,x+a,y,x+a+2,y+2,FIRE[4]) for a,y in((2,24+i),(6,27-i),(9,23+i))]
def anvil(): o=cv(40,30); rect(o,9,17,25,29,WOOD[2]); rect(o,9,17,12,29,WOOD[3]); rect(o,9,22,25,24,IRON[1]); rect(o,4,8,32,14,IRON[2]); rect(o,4,8,32,10,IRON[3]); rect(o,31,9,37,11,IRON[2]); rect(o,12,14,23,17,IRON[1]); rect(o,14,5,24,8,FIRE[2]); rect(o,14,5,24,6,FIRE[4]); return outline(o)
def cookpot():
    o=cv(46,44); beam(o,2,6,43,3); beam(o,41,6,43,3); rail(o,2,6,43,6); rect(o,22,8,24,15,IRON[2])
    for x in range(8,38,5): rect(o,x,38,x+5,43,WOOD[1 if x%2 else 2])
    for x,h in((12,6),(16,10),(20,7),(24,11),(28,8),(32,5)): rect(o,x,40-h,x+4,40,FIRE[1]); rect(o,x+1,41-h//2-2,x+3,40,FIRE[3])
    for y in range(18):
        hw=int(13*math.sqrt(max(0,1-((y-6)/13)**2))); rect(o,23-hw,16+y,23+hw,17+y,IRON[1]); rect(o,23-hw+1,16+y,23-hw+4,17+y,IRON[2])
    rect(o,9,15,37,19,IRON[2]); rect(o,9,15,37,16,IRON[3]); rect(o,12,15,34,18,H('9a6a4a')); [rect(o,x,15,x+3,17,c) for x,c in((14,FIRE[2]),(21,LEAF[3]),(28,FIRE[1]))]; return outline(o)
def hive():
    o=cv(24,34); rect(o,3,27,21,29,WOOD[3]); [rect(o,x,29,x+2,34,WOOD[1]) for x in(4,18)]
    for y in range(24): hw=int(10*math.sin(min(1,(y+4)/20)*math.pi/2)); k0=3 if y%5<3 else 1; [dot(o,12+x,3+y,THATCH[4 if x<-hw+3 and k0==3 else k0 if x<hw*.4 else max(0,k0-1)]) for x in range(-hw,hw)]
    rect(o,9,20,15,25,OUT); [rect(o,x,y,x+2,y+1,FIRE[3]) for x,y in((1,8),(20,4),(22,16),(3,20))]; return outline(o)
def grave(k=0):
    o=cv(26,32); rect(o,2,26,24,32,SOIL[1]); rect(o,3,26,23,28,SOIL[2])
    if k==0: [rect(o,5+max(0,3-y),2+y,21-max(0,3-y),3+y,STONE[3]) for y in range(25)]; rect(o,5,5,7,27,STONE[4]); rect(o,18,5,21,27,STONE[2]); [rect(o,9,y,17,y+1,STONE[1]) for y in(9,13,17)]
    elif k==1: rect(o,11,2,15,27,WOOD[3]); rect(o,5,8,21,12,WOOD[3]); rect(o,5,8,21,9,WOOD[4]); rect(o,14,2,15,27,WOOD[1])
    else: [rect(o,6+y//6,6+y,20+y//6,7+y,STONE[2]) for y in range(21)]; rect(o,7,6,20,8,STONE[4]); rect(o,6,20,12,27,LEAF[2]); rect(o,6,20,9,22,LEAF[3])
    return outline(o)
def open_grave():
    o=cv(44,26); rect(o,2,4,30,24,SOIL[2]); rect(o,5,6,27,22,SOIL[0]); rect(o,7,9,25,22,OUT)
    for y in range(14): hw=2+y*.7; rect(o,36-hw,10+y,36+hw,11+y,SOIL[2 if y<5 else 1]); dot(o,36-hw,10+y,SOIL[3])
    return outline(o)
def lamp(): o=cv(16,56); beam(o,6,12,56,4); rect(o,3,2,13,4,IRON[1]); rect(o,4,4,12,13,FIRE[2]); rect(o,5,5,11,12,FIRE[3]); rect(o,7,7,9,11,FIRE[4]); rect(o,3,13,13,15,IRON[1]); [rect(o,x,4,x+1,13,IRON[1]) for x in(3,12)]; rect(o,6,0,10,2,IRON[2]); return outline(o)
def chicken(k=0,peck=False,step=0):
    o=cv(15,14); C=[LINEN,THATCH[1:],WOOD[1:]][k]; rect(o,2,5,10,10,C[2]); rect(o,1,3,4,8,C[3]); rect(o,3,5,9,7,C[3]); rect(o,4,8,9,10,C[1]); y=5 if peck else 1; rect(o,9,y,12,y+5,C[3]); rect(o,8,4,11,8,C[2]); rect(o,9,y-1,12,y,FIRE[1]); dot(o,12,y+2,FIRE[3]); dot(o,13,y+2,FIRE[2]); dot(o,11,y+1,OUT); a,b=((4,7),(3,8),(5,6))[step]; rect(o,a,10,a+1,13,FIRE[2]); rect(o,b,10,b+1,13-(step==2),FIRE[2]); return outline(o)
def chicken_sheet(k): return np.concatenate([(lambda c:np.pad(c,((0,0),(0,c.shape[1]%2),(0,0))))(f) for f in(chicken(k),chicken(k,False,1),chicken(k,False,2),chicken(k,True))],1)
def goat(eat=False):
    o=cv(32,30); rect(o,5,12,24,21,LINEN[2]); rect(o,5,12,24,15,LINEN[3]); rect(o,6,19,23,21,LINEN[1]); rect(o,3,11,6,14,LINEN[3]); [rect(o,x,21,x+2,29,LINEN[1]) for x in(6,10,18,22)]; d=11 if eat else 0
    if eat: rect(o,21,12,26,21,LINEN[2])
    else: rect(o,21,8,26,16,LINEN[2])
    rect(o,22,6+d,30,12+d,LINEN[2]); rect(o,22,6+d,29,8+d,LINEN[3]); rect(o,20,3+d,23,4+d,IRON[3]); rect(o,22,3+d,25,6+d,IRON[2]); dot(o,27,8+d,OUT); rect(o,26,12+d,28,15+d,LINEN[1]); return outline(o)
def ring():
    """round stone bench around the old tree"""
    o=cv(92,34)
    for y in range(24):
        for x in range(92):
            d=math.hypot((x-45.5)/45,(y-12)/12)
            if d<=1:
                c=STONE[4 if d>.94 and y<12 else 3] if d>.72 else SOIL[2] if d>.66 else GRASS[1 if (x*3+y*5)%7 else 2]; dot(o,x,y+3,c)
                if d>.72 and int(math.degrees(math.atan2(y-12,x-45.5)))%24==0: dot(o,x,y+3,STONE[1])
    for x in range(92):
        e=1-((x-45.5)/45)**2
        if e>0: yb=int(15+12*math.sqrt(e)); rect(o,x,yb,x+1,yb+6,STONE[2 if x<60 else 1]); dot(o,x,yb+3,STONE[0]) if x%9==0 else None; dot(o,x,yb+5,STONE[0])
    return outline(o)
def great_tree():
    t=leaf(116,23,122); r=ring(); o=cv(126,136); paste(o,r,17,102); paste(o,t,2,2); return outline(o)
def patio(): from_=__import__('rooms'); o=cv(66,30); t=from_.table(38); paste(o,from_.stool(),0,12); paste(o,t,14,2); paste(o,from_.stool(),52,12); return o
# ---------------------------------------------------------------- inside the new buildings
def counter(w=74):
    o=cv(w,32); rect(o,0,6,w,30,WOOD[2]); [rect(o,x,12,x+1,30,WOOD[1]) for x in range(5,w,9)]; rect(o,0,4,w,10,WOOD[3]); rect(o,0,4,w,5,WOOD[4]); rect(o,0,10,w,12,WOOD[0]); rect(o,0,28,w,30,WOOD[1])
    for x in(10,18,50): rect(o,x,0,x+5,6,THATCH[3]); rect(o,x,0,x+5,1,LINEN[3]); rect(o,x+5,2,x+7,5,THATCH[2])
    return outline(o)
def cask(): 
    o=cv(30,28)
    for y in range(24):
        for x in range(28):
            d=math.hypot((x-13.5)/14,(y-11.5)/12)
            if d<=1: dot(o,x+1,y,WOOD[1] if d>.86 else IRON[2] if .7<d<.78 else WOOD[3 if (x//4)%2 else 2])
    rect(o,14,14,17,20,IRON[2]); rect(o,3,23,8,28,WOOD[1]); rect(o,22,23,27,28,WOOD[1]); return outline(o)
def pew(w=58): o=cv(w,24); rect(o,0,0,w,12,WOOD[3]); rect(o,0,0,w,2,WOOD[4]); rect(o,0,10,w,12,WOOD[1]); rect(o,0,12,w,18,WOOD[2]); rect(o,0,12,w,13,WOOD[4]); [rect(o,x,18,x+4,24,WOOD[1]) for x in(2,w-6)]; [rect(o,x,3,x+1,10,WOOD[2]) for x in range(8,w,9)]; return outline(o)
def altar():
    o=cv(66,58); rect(o,6,30,60,56,STONE[2]); stones(o,6,38,60,56,4,6); rect(o,2,28,64,35,STONE[3]); rect(o,2,28,64,29,STONE[4]); rect(o,2,34,64,35,STONE[0]); rect(o,22,28,44,46,CLOTH[2]); rect(o,22,28,24,46,CLOTH[3]); [rect(o,x,46,x+2,48,CLOTH[1]) for x in range(22,44,4)]
    rect(o,30,16,36,28,WATER[3]); rect(o,30,16,32,28,WATER[4]); line(o,(33,17),(33,8),LEAF[2],2); [rect(o,33+a,b,36+a,b+3,LINEN[3]) for a,b in((-6,3),(-3,0),(0,-1+1),(3,0),(5,3))]; rect(o,31,3,36,7,LILAC[3]); rect(o,33,5,35,8,FIRE[3])
    for x,h in((8,12),(15,8),(48,8),(55,12)): rect(o,x,28-h,x+4,28,LINEN[3]); rect(o,x+3,28-h,x+4,28,LINEN[1]); rect(o,x+1,24-h,x+3,28-h,FIRE[3]); dot(o,x+1,25-h,FIRE[4])
    return outline(o)
def oven():
    o=cv(56,62); 
    for y in range(46): hw=int(27*math.sqrt(max(0,1-((44-y)/46)**2))); stones(o,28-hw,y,28+hw,y+1,y//5+3,1) if hw else None
    stones(o,1,24,55,60,9,6); rect(o,14,30,42,52,FLOOR[0]); [rect(o,14+i,30-int(5*math.sin(i/27*math.pi)),15+i,31,FLOOR[0]) for i in range(28)]; rect(o,16,44,40,52,FIRE[1]); rect(o,19,46,37,52,FIRE[2]); rect(o,23,48,33,52,FIRE[3])
    for x in(17,27): rect(o,x,39,x+9,44,THATCH[2]); rect(o,x+1,38,x+8,41,THATCH[3])
    rect(o,8,52,48,56,STONE[4]); rect(o,8,55,48,56,STONE[1]); return outline(o)
def forge():
    o=cv(66,58); stones(o,18,0,48,26,5,5); [rect(o,18-y//3,20+y,48+y//3,21+y,IRON[1 if y%4 else 2]) for y in range(12)]; stones(o,2,36,64,56,7,6); rect(o,2,34,64,38,STONE[3]); rect(o,2,34,64,35,STONE[4]); rect(o,14,31,52,36,OUT); rect(o,16,31,50,35,FIRE[1]); rect(o,20,30,46,34,FIRE[2]); rect(o,26,30,40,33,FIRE[3]); [rect(o,x,32,x+3,34,OUT) for x in(19,29,41,47)]; rect(o,44,28,62,30,IRON[2]); rect(o,44,28,50,30,FIRE[3]); return outline(o)
def desk():
    o=cv(58,34); rect(o,2,18,56,32,WOOD[2]); [rect(o,x,20,x+16,31,WOOD[1]) for x in(4,38)]; rect(o,20,20,38,32,OUT); rect(o,0,8,58,19,WOOD[3]); rect(o,0,8,58,9,WOOD[4]); rect(o,0,17,58,19,WOOD[0])
    for x,y,w,h in((5,10,14,6),(20,9,12,7),(36,2,10,10)): rect(o,x,y,x+w,y+h,LINEN[2]); rect(o,x,y,x+w,y+1,LINEN[3]); [rect(o,x+2,yy,x+w-3,yy+1,LINEN[0]) for yy in range(y+2,y+h-1,2)]
    rect(o,50,6,54,11,IRON[1]); line(o,(52,6),(55,0),LINEN[3]); return outline(o)
def sacks():
    o=cv(44,30)
    for cx,yb,c in((11,24,THATCH),(31,24,THATCH),(21,29,LINEN)):
        for y in range(18): hw=int(10*math.sin(min(1,(y+5)/18)*math.pi/2)); [dot(o,cx+x,yb-17+y,c[3 if x<-hw*.3 else 2 if x<hw*.6 else 1]) for x in range(-hw,hw+1)]
        rect(o,cx-4,yb-20,cx+4,yb-16,c[2]); rect(o,cx-4,yb-17,cx+4,yb-16,CLOTH[1])
    return outline(o)
def letters():
    o=cv(46,24); q=rnd(4)
    for i in range(46): t=i/45; x=23+(q.rand()-.5)*40*(1-t*.55); y=21-t*17; rect(o,x-4,y-2,x+4,y+3,LINEN[3 if i%3 else 2]); rect(o,x-4,y+2,x+4,y+3,LINEN[1]); dot(o,x,y,FIRE[1] if i%4==0 else LINEN[1])
    return outline(o)
def yarn():
    o=cv(30,22); rect(o,2,10,28,21,THATCH[2]); [rect(o,x,10,x+2,21,THATCH[1]) for x in range(3,28,4)]; rect(o,1,9,29,11,THATCH[3])
    for cx,cy,c in((8,7,FIRE[1]),(16,5,LILAC[2]),(23,7,WATER[3])):
        for y in range(-5,6):
            for x in range(-5,6):
                if x*x+y*y<=22 and cy+y<10: dot(o,cx+x,cy+y,shade(c,1.15 if x+y<-3 else .8 if (x+2*y)%4==0 else 1))
    return outline(o)
def honey():
    o=cv(44,50); rect(o,0,0,44,50,WOOD[1]); rect(o,0,0,44,3,WOOD[4]); rect(o,0,0,3,50,WOOD[3])
    for y in(4,19,34): rect(o,3,y,41,y+13,WOOD[0]); rect(o,3,y+12,41,y+15,WOOD[3]); [(rect(o,x,y+4,x+7,y+12,THATCH[3]),rect(o,x,y+4,x+2,y+12,THATCH[4]),rect(o,x+1,y+2,x+6,y+4,LINEN[2])) for x in(5,14,23,32)]
    return outline(o)
def scarf_floor(t,X0,Y0,W,Hh):
    """the endless scarf: it goes once around the room"""
    p=[(X0+30,Y0+Hh-14),(X0+16,Y0+Hh-40),(X0+60,Y0+Hh-24),(X0+84,Y0+Hh-10)]+[(X0+W-60,Y0+Hh-14),(X0+W-16,Y0+Hh-34),(X0+W-40,Y0+40),(X0+W-24,Y0+22)]; m=np.zeros(t.shape[:2],np.uint8); cv2.polylines(m,[np.array(p,np.int32)],False,1,9)
    ys,xs=np.where(m>0); C=ramp('8a3f58','b2586a','d07a80'); [t.__setitem__((y,x,slice(0,3)),C[0 if (x//3+y//3)%4==0 else 1 if (x+y)%5 else 2]) for y,x in zip(ys,xs)]
INSIDE=dict(counter=counter,cask=cask,pew=pew,altar=altar,oven=oven,forge=forge,desk=desk,sacks=sacks,letters=letters,yarn=yarn,honey=honey)
HOUSES2=dict(house_nonna=lambda:roofed(ROSE,house_gable,64,31,True,True),house_slate=lambda:roofed(SLATE,house_front,94,32,.36,(.78,),None,.7),house_bake=lambda:sign_on(roofed(ROSE,house_front,100,33,.5,(.17,.83),None,.84,shut=True,lamp=False),72,71,LOAF),house_moss=lambda:roofed(MOSS,house_front,80,34,.68,(.24,),(.1,.36,12,32,'wood'),.3),
 house_smithy=lambda:sign_on(house_front(98,35,.28,(.74,),None,.86,awning=False,shut=False),49,74,HAMMER),house_rose=lambda:roofed(ROSE,house_front,76,36,.3,(.74,),None,.6),house_barn=lambda:roofed(SLATE,house_gable,70,37,False,False,False),house_market=lambda:roofed(SLATE,house_front,86,38,.7,(.24,),None,.2),house_south=lambda:roofed(MOSS,house_gable,62,39,True,False),house_hive=lambda:house_front(90,40,.6,(.2,),(.6,.86,8,30,'cloth'),.3),inn=inn,chapel=chapel,house_wanderer=wanderer)
THINGS=dict(house_wanderer_lit=lambda:wanderer(True),stall_glass=lambda:stall(WATER[1:],g_glass),stall_food=lambda:stall(FIRE,g_food),stall_moth=lambda:stall(CLOTH,g_moth),anvil=anvil,cookpot=cookpot,hive=hive,grave_1=lambda:grave(0),grave_2=lambda:grave(1),grave_3=lambda:grave(2),open_grave=open_grave,lamp=lamp,great_tree=great_tree,patio=patio)
if __name__=='__main__':
    s=np.zeros((760,900,4),np.uint8); s[:]=(*GRASS[2],255); x=y=4; mh=0
    for f in list(HOUSES2.values())+list(THINGS.values())+list(INSIDE.values())+[goat,lambda:goat(True),lambda:chicken_sheet(0)]:
        o=f()
        if x+o.shape[1]>896: x=4; y+=mh+4; mh=0
        paste(s,o,x,y); x+=o.shape[1]+4; mh=max(mh,o.shape[0])
    Image.fromarray(s[:y+mh+4]).resize((1800,(y+mh+4)*2),0).save('/tmp/wd/town.png'); print(y+mh)
