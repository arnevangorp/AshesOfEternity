"""Small map pictures in the style of the village: light from top left, violet shade, no outlines."""
from kit2 import *
R=rect
def tower(o,x0,x1,y0,y1,c,top='flat',roof=None,seed=0):
    w=x1-x0; R(o,x0,y0,x1,y1,c[2]); R(o,x0,y0,x0+max(1,w//4),y1,c[3]); R(o,x1-max(1,w//3),y0,x1,y1,c[1]); r=rnd(seed+x0)
    for _ in range(max(1,(y1-y0)*w//26)): x,y=r.randint(x0,x1),r.randint(y0,y1); dot(o,x,y,c[1]); dot(o,x+1,y,c[1]) if x+1<x1 else 0
    if top=='flat':
        R(o,x0-1,y0-2,x1+1,y0,c[3]); R(o,x1-1,y0-2,x1+1,y0,c[2])
        for x in range(x0-1,x1+1,3): R(o,x,y0-4,min(x+2,x1+1),y0-2,c[4] if x<(x0+x1)//2 else c[3])
    if top=='spire':
        h=int(w*2.1)
        for k in range(h): f=(1-k/h)*(w/2+1); m=(x0+x1-1)/2; R(o,round(m-f),y0-k-1,round(m+f)+1,y0-k,roof[1]); R(o,round(m-f),y0-k-1,round(m),y0-k,roof[2]); dot(o,round(m-f),y0-k-1,roof[3])
    if top=='dome':
        rr=w/2+1; m=(x0+x1)/2; H0=int(rr*1.0)
        for k in range(H0+1): f=rr*np.sqrt(max(0,1-(k/(H0+.6))**2)); R(o,round(m-f),y0-k-1,round(m+f),y0-k,roof[1]); R(o,round(m-f),y0-k-1,round(m+f*.35),y0-k,roof[2]); R(o,round(m-f*.7),y0-k-1,round(m-f*.2),y0-k,roof[3])
        R(o,int(m),y0-H0-4,int(m)+1,y0-H0-1,roof[3]); R(o,x0-1,y0,x1+1,y0+1,c[4])
def glowdoor(o,m,y1,w,h,g):
    for k in range(h):
        f=w/2 if k<h-w/2 else np.sqrt(max(0,(w/2)**2-(k-(h-w/2))**2)); R(o,round(m-f),y1-k-1,round(m+f),y1-k,g[1]); R(o,round(m-f)+1,y1-k-1,round(m+f)-1,y1-k,g[2])
        if k<h*.6: R(o,round(m-f)+2,y1-k-1,round(m+f)-2,y1-k,g[3])
def win(o,x,y,c,h=3): R(o,x,y,x+2,y+h,c)
def steps(o,m,y0,n,w,c):
    for k in range(n): R(o,m-w//2-k,y0+k,m+w//2+k,y0+k+1,c[4] if k%2==0 else c[2])
def hut(c=THATCH,s=0,w=17,wall=LINEN,flip=False):
    o=cv(w+4,20); y=19; R(o,3,11,w+1,y,wall[2]); R(o,3,11,5,y,wall[3]); R(o,w-2,11,w+1,y,wall[1]); R(o,3,y-2,w+1,y,STONE[1])
    for k in range(9): a=max(0,k-6)//1; R(o,1+k//3,12-k,w+3-k//3,13-k,c[2 if k%3 else 1]); R(o,1+k//3,12-k,5+k//3,13-k,c[3])
    R(o,3,3,w,4,c[4] if len(c)>4 else c[3]); m=w//2+2; R(o,m,13,m+4,y,WOOD[1]); R(o,m,13,m+1,y,WOOD[3]); R(o,5,13,8,16,FIRE[3]); dot(o,6,14,FIRE[4]); R(o,w-4,0,w-1,5,STONE[2]); R(o,w-4,0,w-3,5,STONE[3]); return o
def mill():
    o=cv(35,42); m=17
    for y in range(16,41): f=4+(y-16)*.16; c=STONE if y>31 else WOOD; R(o,round(m-f),y,round(m+f)+1,y+1,c[2]); R(o,round(m-f),y,round(m-f*.4),y+1,c[3]); R(o,round(m+f*.5),y,round(m+f)+1,y+1,c[1])
    for k in range(6): R(o,m-5+k,16-k,m+6-k,17-k,THATCH[2]); R(o,m-5+k,16-k,m-2,17-k,THATCH[3])
    R(o,m-2,34,m+2,41,WOOD[0]); win(o,m-1,25,FIRE[3])
    for a in (28,118,208,298):
        ca,sa=np.cos(np.radians(a)),np.sin(np.radians(a))
        for k in range(3,17):
            x,y=m+ca*k,18+sa*k; dot(o,int(round(x)),int(round(y)),WOOD[1])
            if k>4:
                for q in (1,2,3): dot(o,int(round(x-sa*q)),int(round(y+ca*q)),LINEN[4 if q<3 else 2] if len(LINEN)>4 else LINEN[3])
    R(o,m-1,17,m+2,20,WOOD[3]); return o
def pine(s=0,c=PINE):
    h=11+s%5; w=9; o=cv(w,h+2); m=4; R(o,m,h-1,m+1,h+2,TRUNK[1])
    for y in range(h): 
        k=y%4; f=(y/h)*4*(.62+.38*k/3)+.3; R(o,round(m-f),y,round(m+f)+1,y+1,c[1 if k==3 else 2]); 
        if f>.8: dot(o,round(m-f),y,c[3]); dot(o,round(m+f),y,c[1]); 
        if f>1.8 and k<2: dot(o,round(m-f)+1,y,c[3])
    dot(o,m,0,c[4] if len(c)>4 else c[3]); return o
def leaf(s=0,c=LEAF):
    r=rnd(s+40); w,h=12+s%4,10+s%3; o=cv(w+2,h+5); R(o,w//2,h-1,w//2+2,h+4,TRUNK[1]); R(o,w//2,h-1,w//2+1,h+4,TRUNK[2])
    for lv,(f,ox,oy) in enumerate(((1,0,0),(.86,-.6,-.8),(.62,-1.3,-1.7),(.30,-2,-2.6))):
        for _ in range(7):
            x=w/2+ox+r.uniform(-.30,.30)*w*f; y=h/2+oy+r.uniform(-.22,.22)*h*f; q=(.27*h)*f+.6; yy,xx=np.ogrid[:h+5,:w+2]; o[((xx-x)**2+((yy-y)*1.1)**2)<q*q]=(*c[lv+1 if len(c)>4 else lv],255)
    for _ in range(7):
        x,y=r.randint(2,w-1),r.randint(1,h-3)
        if o[y,x,3] : dot(o,x,y,c[-1]); 
    return o
def dead(s=0,c=None):
    c=c or ramp('4a4668','77749a','b0b4cc'); o=cv(15,17); m=7; line(o,(m,16),(m,7),c[1],2); R(o,m,6,m+1,16,c[2])
    for a,b in(((m,9),(2,4)),((m,8),(12,3)),((3,5),(3,1)),((m,7),(7,0)),((11,4),(14,5)),((4,6),(0,6)),((8,4),(10,0))): line(o,a,b,c[1]); dot(o,b[0],b[1],c[2])
    return o
def wist(s=0,big=False):
    c=ramp('43286f','6a3c9a','9660c6','c392e6','eed4fa'); r=rnd(s); w,h=(34,30) if big else (17,15); o=cv(w,h+3); m=w//2; R(o,m-(2 if big else 1),h//2,m+(2 if big else 1),h+3,TRUNK[1]); R(o,m-(2 if big else 1),h//2,m,h+3,TRUNK[2]); yy,xx=np.ogrid[:h+3,:w]
    for lv,(f,oy) in enumerate(((1,0),(.85,-1),(.6,-2),(.32,-3))):
        for _ in range(9): x=m+r.uniform(-.34,.34)*w*f-lv*.6; y=h*.38+r.uniform(-.17,.17)*h*f+oy*(2 if big else 1)*.6; q=h*.24*f+.6; o[((xx-x)**2+((yy-y)*1.2)**2)<q*q]=(*c[lv+(lv>0)*0],255)
    for x in range(1,w-1):
        col=np.where(o[:,x,3]>0)[0]; col=col[col<h*.75]
        if len(col) and r.rand()<.6:
            y0=col.max(); L=r.randint(2,4+h//5); [dot(o,x,y0+k,c[2 if k<L-1 else 3]) for k in range(L) if y0+k<h+3]
    for _ in range(w//2): x,y=r.randint(1,w-1),r.randint(1,h//2); (dot(o,x,y,c[4]) if o[y,x,3] else 0)
    return o
def ruin(c=STONE,s=0):
    o=cv(24,19)
    for x,h in((2,12),(14,14),(20,6)): R(o,x,18-h,x+4,18,c[2]); R(o,x,18-h,x+1,18,c[4]); R(o,x+3,18-h,x+4,18,c[1]); [R(o,x,y,x+4,y+1,c[1]) for y in range(18-h+3,18,4)]
    for k in range(9): y=3 if 1<k<7 else 4; R(o,5+k,y,6+k,y+3,c[3]); dot(o,5+k,y+2,c[1])
    return o
def quarry():
    o=cv(46,34); c=STONE
    for i,(x0,x1,y0) in enumerate(((2,44,6),(5,42,13),(9,38,20))): R(o,x0,y0,x1,y0+3,c[3]); R(o,x0,y0,x1,y0+1,c[4]); R(o,x0,y0+3,x1,y0+7,c[1]); [R(o,x,y0+3,x+1,y0+7,c[0]) for x in range(x0+3+i*2,x1,6)]
    R(o,12,27,35,33,c[2]); R(o,12,27,35,28,c[3])
    for x,y in((16,28),(23,29),(6,1),(12,2)): R(o,x,y-2,x+6,y+3,c[3]); R(o,x,y-2,x+6,y-1,c[4]); R(o,x+5,y-1,x+6,y+3,c[1]); 
    line(o,(34,21),(34,3),WOOD[2],2); line(o,(34,3),(22,8),WOOD[3],1); line(o,(34,3),(42,9),WOOD[1],1); line(o,(22,8),(22,17),IRON[2]); R(o,20,17,25,21,c[4]); return o
def ogrehut(s=0):
    o=cv(20,18); 
    for k in range(12): f=9*np.sqrt(1-(k/12.5)**2); R(o,round(10-f),16-k,round(10+f),17-k,THATCH[1 if k%3==0 else 2]); R(o,round(10-f),16-k,round(10-f*.4),17-k,THATCH[3])
    R(o,8,10,13,17,H('2a1c3c')); R(o,7,9,14,10,WOOD[3]); line(o,(5,3),(3,0),LINEN[3]); line(o,(14,3),(17,0),LINEN[3]); return o
def fire(big=1,c=FIRE):
    s=int(8*big); o=cv(s+4,s+7); m=s//2+2; b=s+5
    for k in range(s+3): f=(s/2)*(1-k/(s+3))**.8; R(o,round(m-f),b-k-1,round(m+f)+1,b-k,c[1]); f*=.68; k<s and R(o,round(m-f),b-k-1,round(m+f)+1,b-k,c[2]); f*=.6; k<s*.6 and R(o,round(m-f),b-k-1,round(m+f)+1,b-k,c[3])
    R(o,1,b,s+3,b+1,STONE[2]); R(o,2,b+1,s+2,b+2,STONE[1]); return o
def cave(g=FIRE,c=ROCK):
    o=cv(30,24); q=[(0,23),(2,12),(7,4),(14,0),(22,3),(27,11),(29,23)]; o[pmask(o,q)]=(*c[2],255); o[pmask(o,[(2,12),(7,4),(14,0),(12,8),(6,14)])]=(*c[4],255); o[pmask(o,[(22,3),(27,11),(29,23),(23,22),(20,9)])]=(*c[1],255); o[pmask(o,[(0,23),(2,12),(6,14),(7,23)])]=(*c[3],255); o[pmask(o,[(12,8),(14,0),(22,3),(20,9)])]=(*c[3],255)
    glowdoor(o,14.5,23,13,13,(g[0],g[0],g[1],g[2])); R(o,12,20,18,23,g[3]); return o
def swords(s=0):
    o=cv(44,26); r=rnd(s+3)
    for x,y,L,t in((6,24,13,-2),(15,18,11,2),(22,25,17,1),(31,19,12,-2),(38,25,14,2),(11,12,8,1),(27,11,9,-1)): line(o,(x,y),(x+t,y-L),STONE[4]); line(o,(x+1,y),(x+1+t,y-L+3),STONE[2]); R(o,x+t-2,y-L+2,x+t+4,y-L+3,IRON[1]); R(o,x+t,y-L-1,x+t+1,y-L+2,WOOD[2]); R(o,x-1,y,x+3,y+1,SOIL[1])
    return o
def camp():
    o=cv(50,30)
    def pal(x0,x1,y,h): 
        for x in range(x0,x1,3): d=(x//3)%2; R(o,x,y-h+d,x+2,y,WOOD[2]); R(o,x,y-h+d,x+1,y,WOOD[3]); dot(o,x,y-h+d-1,WOOD[4]); R(o,x+2,y-h+2,x+3,y,WOOD[0])
    pal(2,48,13,8)
    for x in(8,34): R(o,x,2,x+8,15,WOOD[1]); R(o,x,2,x+2,15,WOOD[3]); [R(o,x-1+k,2-k,x+9-k,3-k,CLOTH[1+(k<1)]) for k in range(3)]; R(o,x+3,5,x+5,8,FIRE[3])
    for x in(18,26): R(o,x,14,x+7,22,H('2a2140')); [R(o,q,14,q+1,22,IRON[2]) for q in range(x,x+8,2)]; R(o,x-1,13,x+8,14,IRON[3]); R(o,x-1,22,x+8,23,IRON[1])
    pal(2,19,29,8); pal(32,48,29,8); return o
def circle(c=STONE,g=None):
    o=cv(36,24)
    for x,y,h in((17,9,8),(8,11,9),(27,11,9),(2,16,9),(33,16,9),(8,22,10),(26,22,10),(17,23,7)): R(o,x-2,y-h,x+2,y,c[2]); R(o,x-2,y-h,x-1,y,c[4]); R(o,x+1,y-h+1,x+2,y,c[1]); g and dot(o,x,y-h//2,g)
    return o
def ogre():
    c=STONE; o=cv(40,42)
    R(o,4,30,36,41,c[1]); R(o,4,30,36,32,c[3]); R(o,8,15,32,31,c[2]); R(o,8,15,14,31,c[3]); R(o,26,15,32,31,c[1]); R(o,4,17,11,28,c[3]); R(o,29,17,36,28,c[1]); R(o,4,16,11,18,c[4])
    R(o,14,4,26,17,c[2]); R(o,14,4,17,17,c[3]); R(o,14,4,26,6,c[4]); R(o,23,6,26,17,c[1]); line(o,(14,6),(9,1),c[4],2); line(o,(25,6),(30,1),c[3],2); R(o,16,8,19,10,c[0]); R(o,21,8,24,10,c[0]); R(o,16,12,24,14,c[1]); dot(o,16,11,c[4]); dot(o,23,11,c[4])
    R(o,18,19,22,41,c[3]); R(o,18,19,19,41,c[4]); R(o,12,20,28,23,c[4]); R(o,12,22,28,23,c[1]); R(o,8,33,14,35,GRASS[3]); R(o,27,29,34,31,GRASS[3]); R(o,5,29,9,31,GRASS[2]); return o
def gorath():
    c=STONE; o=cv(68,58); g=ramp('7a3a3f','d9753a','f5b552','ffe9a8'); q=CLOTH
    for a in((3,13,30),(55,65,30),(14,23,19),(45,54,19)): tower(o,a[0],a[1],a[2],55,c,'flat')
    R(o,20,26,48,55,c[2]); R(o,20,26,26,55,c[3]); R(o,43,26,48,55,c[1])
    R(o,25,10,43,30,c[3]); R(o,38,10,43,30,c[2]); R(o,25,10,43,12,c[4]); line(o,(25,14),(18,6),c[4],3); line(o,(42,14),(49,6),c[3],3); dot(o,18,5,c[4]); dot(o,50,5,c[4]); R(o,28,15,32,18,FIRE[2]); R(o,36,15,40,18,FIRE[2]); R(o,29,16,31,17,FIRE[4]); R(o,37,16,39,17,FIRE[4]); R(o,28,22,40,26,c[1]); [R(o,x,22,x+2,25,c[4]) for x in(28,38)]
    [R(o,x,8-(i%2)*3,x+3,10,THATCH[4]) for i,x in enumerate(range(26,43,4))]
    glowdoor(o,34,55,13,20,g)
    for x in(7,59,17,48): R(o,x,36,x+4,47,q[2]); R(o,x,36,x+1,47,q[3]); dot(o,x+1,47,q[2]); dot(o,x+2,40,THATCH[4])
    steps(o,34,55,3,14,c); return o
AR=ramp('251a35','3b2844','573a52','85596a','bd8a84')
def volcano():
    o=cv(96,62); yy,xx=np.mgrid[0:62,0:96]; m=48; r=rnd(5)
    for y in range(6,62):
        f=8+(y-6)*.50+(y>34)*(y-34)*.18; L,Rr=round(m-f-3*np.sin(y*.42)-1.6*np.sin(y*1.1)),round(m+f+3*np.sin(y*.37+1)+1.6*np.sin(y*.9)); R(o,L,y,Rr,y+1,AR[2]); R(o,L,y,round(m-f*.45),y+1,AR[3]); R(o,round(m+f*.25),y,Rr,y+1,AR[1]); dot(o,L,y,AR[4])
    for _ in range(80): x,y=r.randint(10,86),r.randint(12,60); (o[y,x,3] and line(o,(x,y),(x+r.randint(-3,4),min(61,y+4)),AR[r.randint(0,4)]))
    R(o,40,4,56,8,FIRE[2]); R(o,42,5,54,7,FIRE[4]); R(o,39,7,57,9,FIRE[1]); al=o[...,3]>0
    for P in([(46,8),(43,18),(47,28),(38,38),(34,48)],[(52,8),(55,19),(50,30),(54,40),(49,61)],[(55,19),(62,30),(66,40)]):
        for a,b in zip(P,P[1:]): line(o,a,b,FIRE[1],4)
        for a,b in zip(P,P[1:]): line(o,a,b,FIRE[2],2)
        for a,b in zip(P,P[1:]): line(o,a,b,FIRE[4],1)
    return o
def forge():
    o=cv(34,32); c=BRICK; R(o,4,14,28,31,c[1]); R(o,4,14,9,31,c[2]); R(o,23,14,28,31,c[0]); [R(o,x,y,x+3,y+1,c[0]) for y in range(16,31,3) for x in range(5+(y%2)*2,26,6)]; R(o,2,12,30,15,AR[3]); R(o,2,12,30,13,AR[4])
    for x,h in((6,12),(21,9)): R(o,x,12-h,x+6,12,c[1]); R(o,x,12-h,x+2,12,c[2]); R(o,x-1,12-h,x+7,14-h,AR[3]); R(o,x+1,11-h if h<11 else 0,x+5,12-h+1,FIRE[2])
    glowdoor(o,16,31,11,12,(FIRE[0],FIRE[1],FIRE[2],FIRE[4])); R(o,29,24,34,27,IRON[2]); R(o,30,27,33,31,IRON[1]); return o
def spikes(c=AR,g=None,s=0):
    o=cv(18,17); 
    for x,h,w in((3,9,3),(8,16,4),(13,11,3),(16,6,2)):
        for k in range(h): f=w/2*(1-k/h)+.4; R(o,round(x-f),16-k,round(x+f),17-k,c[2]); dot(o,round(x-f),16-k,c[4]); 
        g and dot(o,x,16-h//3,g)
    return o
def castle(c,roof,g,top,orn,gd):
    o=cv(72,62)
    for a in((3,11,34),(61,69,34),(12,21,24),(51,60,24)): tower(o,a[0],a[1],a[2],58,c,top,roof)
    R(o,19,32,53,58,c[2]); R(o,19,32,26,58,c[3]); R(o,46,32,53,58,c[1]); R(o,19,31,53,33,c[4]); tower(o,28,44,24,58,c,top if top!='dome' else 'dome',roof)
    for x in(6,64,15,54,22,48): win(o,x,42,gd[2],4)
    glowdoor(o,36,58,11,18,gd); steps(o,36,58,3,12,c); orn(o); return o
def magma():
    def orn(o):
        for x in(6,15,54,64): R(o,x,48,x+3,56,FIRE[1]); R(o,x+1,48,x+2,54,FIRE[3])
        for i,x in enumerate(range(26,47,4)): h=(5,9,13,13,9,5)[i]; [R(o,x+(k>h*.5),23-k,x+3-(k>h*.7),24-k,FIRE[1+min(2,k*3//h)]) for k in range(h)]
        R(o,30,28,33,31,FIRE[3]); R(o,39,28,42,31,FIRE[3])
    return castle(AR,AR,FIRE,'flat',orn,(FIRE[0],FIRE[1],FIRE[2],FIRE[4]))
HR=ramp('2c3050','43496e','646c90','8f9ab6','c6d2dc'); TEAL=ramp('1f5f7a','2f9aa6','6fdcd0','d8fff2')
def azrael():
    def orn(o):
        yy,xx=np.mgrid[0:62,0:72]; d=np.hypot(xx-36,yy-13); o[(d<13)&(d>11)]=(*HR[4],255)
        for a in range(0,360,45): x,y=36+15*np.cos(np.radians(a)),13+13*np.sin(np.radians(a)); (0<=y) and dot(o,int(round(x)),int(round(y)),TEAL[2])
        for k in range(20): f=2+k*.5; R(o,round(36-f),4+k,round(36+f),5+k,HR[1]); R(o,round(36-f),4+k,round(36-f*.4),5+k,HR[3])
        R(o,33,11,40,19,H('171a33')); dot(o,34,14,TEAL[3]); dot(o,38,14,TEAL[3])
    return castle(HR,ramp('2c3050','39406a','545d8a','8089b0'),TEAL,'spire',orn,TEAL)
def ghostfire(): 
    o=cv(12,20); f=fire(1.0,(TEAL[0],TEAL[1],TEAL[2],TEAL[3],TEAL[3])); paste(o,f[:13],0,0); R(o,2,12,10,14,HR[3]); R(o,4,14,8,19,HR[2]); R(o,4,14,5,19,HR[4]); R(o,3,18,9,20,HR[1]); return o
def graves():
    o=cv(30,18)
    for x,y,t in((2,8,0),(12,7,1),(22,9,0),(7,17,1),(17,17,0),(25,17,1)): R(o,x,y-6,x+4,y,HR[3]); R(o,x,y-6,x+1,y,HR[4]); R(o,x+3,y-5,x+4,y,HR[1]); t and R(o,x+1,y-8,x+3,y-6,HR[3])
    return o
def ferry():
    o=cv(40,30); R(o,2,8,20,20,WOOD[1]); R(o,2,8,6,20,WOOD[2]); [R(o,1+k//2,8-k,22-k//2,9-k,WOOD[0 if k%2 else 1]) for k in range(6)]; R(o,8,12,11,16,TEAL[2]); R(o,14,12,18,20,H('241d3a')); R(o,0,20,26,23,WOOD[2]); R(o,0,20,26,21,WOOD[3]); [R(o,x,23,x+1,28,WOOD[0]) for x in(3,11,19,25)]
    o[pmask(o,[(24,25),(39,24),(36,29),(27,29)])]=(*WOOD[1],255); line(o,(24,25),(39,24),WOOD[3]); line(o,(38,24),(39,18),WOOD[2]); dot(o,38,18,TEAL[3]); R(o,30,17,33,25,CLOTH[0]); return o
def bones():
    o=cv(32,16); c=LINEN
    for i,x in enumerate((6,12,18,24)): h=(9,13,13,9)[i]; [dot(o,x+int(3*np.sin(k/h*2.6)),15-k,c[3]) for k in range(h)]; [dot(o,x+1+int(3*np.sin(k/h*2.6)),15-k,c[1]) for k in range(h)]
    R(o,2,14,30,15,c[2]); R(o,0,10,5,15,c[3]); dot(o,1,12,HR[0]); dot(o,3,12,HR[0]); return o
MB=ramp('857a9e','a99dbb','cfc4d2','efe6e2','fffaf0'); GOLD=ramp('9a5a4a','cf8c4e','efbe5e','fff0a8')
def temple(s=0):
    o=cv(28,26); [ (R(o,x,12,x+3,23,MB[3]),R(o,x+2,12,x+3,23,MB[1])) for x in(4,10,16,21)]; R(o,2,10,26,13,MB[3]); R(o,2,12,26,13,MB[1]); R(o,1,23,27,25,MB[3]); R(o,0,25,28,26,MB[1]); t=cv(28,26); tower(t,6,22,10,11,MB,'dome',GOLD); paste(o,t,0,0); R(o,7,13,10,23,H('6f5f8a')); R(o,13,13,16,23,H('6f5f8a')); R(o,19,13,21,23,H('6f5f8a')); return o
def immortal():
    def orn(o):
        m=36
        for a in range(0,181,20): x,y=m+14*np.cos(np.radians(a)),15-14*np.sin(np.radians(a)); line(o,(m,15),(int(round(x)),int(round(y))),GOLD[2]); dot(o,int(round(x)),int(round(y)),GOLD[3])
        yy,xx=np.mgrid[0:62,0:72]; d=np.hypot(xx-m,yy-15); o[d<8]=(*GOLD[2],255); o[d<6]=(*MB[3],255); o[(d<6)&(xx>m+1)]=(*MB[2],255); R(o,33,13,35,14,MB[0]); R(o,38,13,40,14,MB[0]); R(o,34,18,39,19,MB[0])
        for x in(23,46): R(o,x,38,x+4,50,GOLD[2]); R(o,x,38,x+1,50,GOLD[3])
    return castle(MB,GOLD,GOLD,'dome',orn,(GOLD[0],GOLD[1],GOLD[2],GOLD[3]))
def field(kind=0,w=36,h=18):
    o=cv(w,h); c=(ramp('a5763f','d6a548','f2cf62','fff0a0'),ramp('5e7a45','86a04c','f0b93e','fff0a0'))[kind]
    for y in range(h):
        x0=max(0,3-y//3); R(o,x0,y,w-max(0,(y-h+4)),y+1,c[(1,2,2,0)[y%4]]); 
        for x in range(x0+(y%3),w-4,3): dot(o,x,y,c[3 if y%4==1 else (2 if y%4 else 1)])
    return o
def fountain():
    o=cv(24,20); yy,xx=np.mgrid[0:20,0:24]; d=((xx-11.5)/11.5)**2+((yy-13)/6)**2; o[d<1]=(*MB[1],255); d=((xx-11.5)/11.5)**2+((yy-12)/6)**2; o[d<1]=(*MB[4],255); o[d<.72]=(*WATER[3],255); o[d<.4]=(*WATER[4],255); R(o,11,3,13,13,WATER[5]); dot(o,9,5,WATER[5]); dot(o,14,5,WATER[5]); dot(o,8,8,WATER[4]); dot(o,15,8,WATER[4]); return o
def orrery():
    o=cv(24,30); yy,xx=np.mgrid[0:30,0:24]; d=np.hypot(xx-11.5,yy-10); o[d<8]=(*GOLD[1],255); o[d<6.8]=(*GOLD[2],255); o[np.hypot(xx-9,yy-7.5)<3.2]=(*GOLD[3],255); e=((xx-11.5)/11.5)**2+((yy-10+(xx-11.5)*.35)/3)**2; o[(e<1)&(e>.68)]=(*GOLD[0],255); R(o,10,18,14,25,MB[2]); R(o,10,18,11,25,MB[4]); R(o,6,25,18,28,MB[3]); R(o,4,28,20,30,MB[1]); return o
def glasshouse():
    o=cv(32,22); 
    for k in range(13): f=15*np.sqrt(1-(k/13.4)**2); R(o,round(16-f),15-k,round(16+f),16-k,WATER[3]); R(o,round(16-f),15-k,round(16-f*.3),16-k,WATER[4])
    for x in(4,10,16,22,28): R(o,x,int(16-13*np.sqrt(max(0,1-((x-16)/15.2)**2))),x+1,16,GOLD[2])
    R(o,1,16,31,20,MB[3]); R(o,0,20,32,22,MB[1]); R(o,14,12,19,20,GOLD[1]); [dot(o,x,13,LEAF[2]) for x in range(3,29,2)]; return o
SR=ramp('2b2250','43366f','62508f','8b76b6','c3aede')
def cathedral():
    o=cv(72,66); g=ramp('6a3c9a','b36ad8','f0b6f4','fff2ff'); c=SR; rf=ramp('2b2250','3a2d66','564690','8b76b6')
    for a in((4,11,38),(61,68,38),(13,21,26),(51,59,26)): tower(o,a[0],a[1],a[2],62,c,'spire',rf)
    R(o,20,36,52,62,c[2]); R(o,20,36,26,62,c[3]); R(o,46,36,52,62,c[1])
    for k in range(30): f=9*(1-k/30)+1; R(o,round(36-f*1.1),36-k,round(36+f*1.1),37-k,c[2]); R(o,round(36-f*1.1),36-k,round(36-f*.4),37-k,c[3]); dot(o,round(36-f*1.1),36-k,c[4])
    R(o,26,36,46,62,c[2]); R(o,26,36,30,62,c[3]); yy,xx=np.mgrid[0:66,0:72]; d=np.hypot(xx-35.5,yy-36); o[d<7]=(*c[4],255); o[d<5.6]=(*g[1],255); o[(d<5.6)&((xx+yy)%3==0)]=(*g[2],255); o[d<1.6]=(*g[3],255)
    for x in(7,64,16,55): win(o,x,46,g[2],6)
    glowdoor(o,36,62,9,15,g); steps(o,36,62,3,10,c); return o
def crystals(s=0): return spikes(ramp('43286f','6a3c9a','9a62d0','c79af0','f6e2ff'),H('ffffff'),s)
def moongate():
    o=cv(26,30); yy,xx=np.mgrid[0:30,0:26]; d=np.hypot(xx-12.5,yy-13); o[d<12.5]=(*SR[3],255); o[(d<12.5)&(xx+yy>30)]=(*SR[2],255); o[(d<12.5)&(xx+yy<16)]=(*SR[4],255); o[d<9]=(*H('b36ad8'),255); o[d<7]=(*H('f0b6f4'),255); o[d<4]=(*H('fff2ff'),255); R(o,3,24,23,28,SR[3]); R(o,1,27,25,30,SR[2]); R(o,1,27,25,28,SR[4]); return o
def boat():
    o=cv(17,18); R(o,8,1,9,13,WOOD[1]); [R(o,9,2+k,9+1+k*6//9,3+k,LINEN[3]) for k in range(10)]; [R(o,8-k*4//9,3+k,8,4+k,LINEN[2]) for k in range(9)]; o[pmask(o,[(1,13),(16,13),(13,17),(4,17)])]=(*WOOD[1],255); R(o,1,13,16,14,WOOD[3]); return o
def stonemark(on='closed'):
    o=cv(9,14); c=STONE; R(o,1,3,8,13,c[2]); R(o,2,1,7,3,c[3]); R(o,1,3,3,13,c[4]); R(o,6,3,8,13,c[1]); R(o,0,12,9,14,c[1]); g={'done':(H('d98b3a'),H('ffd778')),'now':(TEAL[1],TEAL[3]),'closed':(c[1],c[1]),'boss':(H('b8324e'),H('ff7a78')),'secret':(H('a0519a'),H('f0b6f4'))}[on]
    R(o,3,4,6,10,g[0]); R(o,4,5,5,9,g[1]); return o
