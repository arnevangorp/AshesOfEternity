"""Pixel kit of the village style (Hyper Light Drifter mood): fixed palettes, no outlines, light from the upper left, violet shade.
Every pixel is drawn here by code. No concept picture is read. One pixel here = 2 game pixels, like the ogres."""
import numpy as np, math, cv2
from PIL import Image
from scipy import ndimage as ndi
def H(s): return tuple(int(s[i:i+2],16) for i in(0,2,4))
def ramp(*h): return [H(x) for x in h]
OUT=H('3b2a55')
GRASS=ramp('2f4d50','40665a','557f60','7b9d69','b3bf7d'); LEAF=ramp('294550','365f5c','508063','8aa866','cfd085'); PINE=ramp('1d2d4a','234358','2e5e66','468072','7fae8c')
TRUNK=ramp('402a4c','603a52','8b545d','ba7d6c'); WOOD=ramp('482d4e','6d4254','985e5c','c6886b','ebba8d'); THATCH=ramp('6f3f52','9f5e54','cd8b59','eab56c','f8dda0'); WALL=ramp('826279','b48c89','dcb7a1','f2dac0')
STONE=ramp('463e63','625b84','867fa6','afa8c6','dcd6e8'); ROCK=ramp('3a3060','574880','7a66a3','a28ec4','d2c2e4'); DIRT=ramp('7f5e74','a07882','c09690','d8b3a2','ebcfb7'); SOIL=ramp('4b3150','6a4456','8c5c60','ab7a70')
WATER=ramp('23426c','2a5f8a','3885a8','62b3c4','a4dfdc','eefcf8'); CLOTH=ramp('472c62','713b82','a0519a','d280ba'); LINEN=ramp('76678a','a596b0','d2c4d0','f3e9ea'); FIRE=ramp('99345a','e05a50','fb9a50','ffd878','fff8d4'); LILAC=ramp('5b3a78','9058b0','c486d6','eebfec'); FLOOR=ramp('17203c','1c2c4b','25405b')
def cv(w,h): return np.zeros((h,w,4),np.uint8)
def dot(o,x,y,c):
    x,y=int(x),int(y)
    if 0<=y<o.shape[0] and 0<=x<o.shape[1]: o[y,x]=(*c,255)
def rect(o,x0,y0,x1,y1,c): x0,y0=max(0,int(x0)),max(0,int(y0)); o[y0:max(y0,int(y1)),x0:max(x0,int(x1))]=(*c,255)
def pmask(o,p): z=np.zeros(o.shape[:2],np.uint8); cv2.fillPoly(z,[np.array(p,np.int32)],1); return z>0
def line(o,a,b,c,w=1):
    n=int(max(abs(b[0]-a[0]),abs(b[1]-a[1])))+1
    for i in range(n+1): t=i/n; x,y=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t; rect(o,round(x)-(w-1)//2,round(y)-(w-1)//2,round(x)-(w-1)//2+w,round(y)-(w-1)//2+w,c)
def mix(a,b,f): return np.clip(a*(1-f)+np.array(b)*f,0,255)
def outline(o,c=None,soft=None):
    """no line around things: the rim itself catches light above and falls into violet shade below"""
    a=np.pad(o,((1,1),(1,1),(0,0))); m=a[...,3]>0; f=a[...,:3].astype(float)
    if min(o.shape[:2])>8:
        up=m&~np.roll(m,1,0); lf=m&~np.roll(m,1,1); dn=m&~np.roll(m,-1,0); rt=m&~np.roll(m,-1,1); f[lf]=mix(f[lf],(255,236,222),.12); f[up]=mix(f[up],(255,240,224),.24); f[rt&~up]=mix(f[rt&~up],(58,40,96),.26); f[dn]=mix(f[dn],(54,38,92),.42)
    a[...,:3]=f.astype(np.uint8); return a
def rnd(s): return np.random.RandomState(s)
def paste(d,s,x,y,flip=False):
    if flip: s=s[:,::-1]
    h,w=s.shape[:2]; x,y=int(x),int(y); a,b=max(0,-y),max(0,-x); h=min(h,d.shape[0]-y); w=min(w,d.shape[1]-x)
    if h<=a or w<=b: return
    t=d[y+a:y+h,x+b:x+w]; q=s[a:h,b:w]; m=q[...,3]>0; t[m]=q[m][:,:t.shape[2]]
# ------------------------------------------------------------------ wood things
def beam(o,x,y0,y1,w=4,cap=True):
    for i in range(w): rect(o,x+i,y0,x+i+1,y1,WOOD[3 if i==0 else 2 if i<w-1 else 1])
    if cap: rect(o,x,y0,x+w,y0+1,WOOD[4])
def rail(o,x0,y0,x1,y1,w=3):
    n=abs(x1-x0)
    for i in range(n+1):
        x=min(x0,x1)+i; y=round(y0+(y1-y0)*(i/n if x1>x0 else 1-i/n)); rect(o,x,y,x+1,y+1,WOOD[4 if i%9<6 else 3]); rect(o,x,y+1,x+1,y+w-1,WOOD[2]); rect(o,x,y+w-1,x+1,y+w,WOOD[1])
def fence(n=3,slope=0,seed=1):
    st=19; w=n*st+6; H_=20+abs(slope)*n; o=cv(w,H_); q=rnd(seed); base=H_-1-(abs(slope)*n if slope<0 else 0) if False else 0; ys=[(slope*i if slope>0 else -slope*(n-i)) for i in range(n+1)]
    for i in range(n): rail(o,i*st+3,ys[i]+5+q.randint(0,2),(i+1)*st+3,ys[i+1]+5+q.randint(0,2)); rail(o,i*st+3,ys[i]+11,(i+1)*st+3,ys[i+1]+11+q.randint(0,2))
    for i in range(n+1): beam(o,i*st+1,ys[i]+q.randint(0,3),ys[i]+19)
    return outline(o)
def stake(o,x,y0,y1,w=6):
    for i in range(w): t=abs(i-w/2+.5); rect(o,x+i,y0+int(t*1.9),x+i+1,y1,WOOD[3 if i<2 else 2 if i<w-2 else 1]); rect(o,x+i,y0+int(t*1.9),x+i+1,y0+int(t*1.9)+3,WOOD[4 if i<w-1 else 3])
def palisade(n=7,seed=1,h=40):
    q=rnd(seed); o=cv(n*7+2,h)
    for i in range(n): stake(o,1+i*7,q.randint(0,7),h-1-q.randint(0,2))
    for y in(15,28): rect(o,0,y,n*7+2,y+3,WOOD[2]); rect(o,0,y,n*7+2,y+1,WOOD[3]); rect(o,0,y+2,n*7+2,y+3,WOOD[0])
    return outline(o)
def barricade(seed=1):
    q=rnd(seed); o=cv(52,34)
    for i in range(6):
        x=4+i*8; d=q.choice([-3,3,4,-4])
        for w in range(5): line(o,(x+w,3+q.randint(0,2)*0+abs(w-2)*2),(x+w-d,32),WOOD[[3,3,2,2,1][w]])
        rect(o,x+1,3,x+4,6,WOOD[4])
    rail(o,0,16,50,18,4); return outline(o)
def crate(s=16):
    o=cv(s,s); rect(o,0,0,s,s,WOOD[2]); rect(o,0,0,s,4,WOOD[4]); rect(o,1,1,s-1,3,WOOD[3]); rect(o,0,4,s,5,WOOD[1])
    for x in(0,s-3): rect(o,x,4,x+3,s,WOOD[3]); rect(o,x+2,5,x+3,s,WOOD[1])
    rect(o,0,s-3,s,s,WOOD[1]); line(o,(3,s-4),(s-4,6),WOOD[3],2); return outline(o)
def barrel():
    o=cv(14,18)
    for x in range(14): t=abs(x-6.5)/7; y0=int(3-3*math.sqrt(1-t*t)); rect(o,x,y0+1,x+1,17-int(t*t*3),WOOD[3 if x<4 else 2 if x<10 else 1])
    for y in(6,12): rect(o,0,y,14,y+2,STONE[2]); rect(o,0,y,5,y+1,STONE[3])
    for x in range(2,12): dot(o,x,1,WOOD[1]); dot(o,x,2,WOOD[0] if 3<x<11 else WOOD[1])
    return outline(o)
def loglogs(rows=3,n=4,L=46):
    o=cv(L+rows*4+22,rows*9+16); 
    for r_ in range(rows):
        k=n-r_
        for i in range(k):
            x=6+r_*5+i*0; 
    def log(x,y):
        for t in range(L):
            yy=y-int(t*.28)
            for d in range(9): rect(o,x+t,yy+d,x+t+1,yy+d+1,WOOD[[4,3,3,2,2,2,1,1,0][d]] if (t*7+d*3)%23 else WOOD[1])
        for yy in range(-5,5):
            for xx in range(-4,4):
                e=(xx/4.)**2+(yy/5.)**2
                if e<=1.05: dot(o,x+xx,y+4+yy,THATCH[4] if e<.18 else THATCH[3] if e<.45 else THATCH[2] if e<.72 else WOOD[1])
    base=o.shape[0]-11
    for r_ in range(rows):
        for i in range(n-r_-1,-1,-1): log(6+r_*4+i*5,base-r_*8-(n-r_-1-i)*0-i*1)
    return outline(o)
def campfire(f=0):
    o=cv(36,34)
    for x,h in((10,8),(18,8),(25,8)): line(o,(x-3,27),(x+5,22),WOOD[2],3)
    q=[(18,2),(14,10),(9,15),(8,21),(12,26),(24,26),(28,20),(26,14),(22,11),(21,6)]
    for k,sc in enumerate((1,.78,.55,.3)): m=pmask(o,[(18+(x-18)*sc,26+(y-26)*sc) for x,y in q]); o[m]=(*FIRE[k+1],255)
    for i in range(9):
        a=math.pi*(i/8); x,y=18-15*math.cos(a),25+6*math.sin(a); rect(o,x-3,y-2,x+3,y+3,STONE[2]); rect(o,x-3,y-2,x+2,y-1,STONE[4]); rect(o,x-3,y+2,x+3,y+3,STONE[1])
    return outline(o)
def hay(s=1.0):
    w,h=int(40*s),int(32*s); o=cv(w,h); q=rnd(4)
    for y in range(h):
        t=y/h; hw=w/2*min(1,(t**.55)*1.0)
        for x in range(int(w/2-hw),int(w/2+hw)):
            u=(x-w/2)/max(1,hw); k=3 if u<-.25 else 2 if u<.35 else 1; k+=1 if (x*3+int(y*.6)*5+q.randint(3))%7==0 else 0; k-=1 if (x+int(y*1.3))%9==0 else 0; dot(o,x,y,THATCH[max(0,min(4,k))])
    for x in range(1,w-1,3): dot(o,x,h-1,THATCH[1])
    return outline(o)
def cart():
    o=cv(76,46); 
    line(o,(0,40),(22,33),WOOD[2],3); line(o,(50,40),(74,44),WOOD[2],3)
    for y in range(3): rail(o,14,12+y*7,46,20+y*7,6)
    for y in range(2): rail(o,46,20+y*7+4,66,14+y*7+4,6)
    rail(o,14,11,34,5,4); rail(o,34,5,66,13,4); beam(o,13,8,30,4); beam(o,45,16,38,4); beam(o,64,10,30,4)
    for yy in range(-11,12):
        for xx in range(-10,11):
            e=math.hypot(xx/10.,yy/11.)
            if e<=1: 
                c=WOOD[3] if e>.82 else WOOD[1] if e>.7 else None
                if c is None and (abs(xx)<1.2 or abs(yy)<1.2 or abs(abs(xx)-abs(yy))<1): c=WOOD[3]
                if e<.22: c=STONE[3]
                if c: dot(o,36+xx,33+yy,c)
    return outline(o)
def bench():
    o=cv(46,24); rect(o,0,4,46,9,WOOD[3]); rect(o,0,4,46,5,WOOD[4]); rect(o,0,8,46,10,WOOD[1]); rect(o,0,6,46,7,WOOD[2])
    for x in(4,38): beam(o,x,10,24,4,False)
    rail(o,6,16,40,16); return outline(o)
def stump():
    o=cv(18,14); rect(o,1,5,17,13,TRUNK[2]); rect(o,1,5,5,13,TRUNK[3]); rect(o,13,5,17,13,TRUNK[1])
    for x in range(18): t=(x-8.5)/9; h=int(4.4*math.sqrt(max(0,1-t*t))); rect(o,x,5-h,x+1,5+h,THATCH[3 if abs(t)<.75 else 2])
    rect(o,6,4,12,5,THATCH[2]); rect(o,8,3,10,4,THATCH[1]); return outline(o)
# ------------------------------------------------------------------ houses: three faces, each with its own pattern in face coordinates
U=(1.0,.20); V=(.90,-.40)
def face(o,p0,eu,ev,fn):
    """fills the parallelogram p0 + a*eu + b*ev (a, b in pixels) with fn(a, b, x, y) -> colour or None"""
    (ux,uy),(vx,vy)=eu,ev; det=ux*vy-uy*vx; h,w=o.shape[:2]
    for y in range(h):
        for x in range(w):
            dx,dy=x-p0[0],y-p0[1]; a=(dx*vy-dy*vx)/det; b=(ux*dy-uy*dx)/det; c=fn(a,b,x,y)
            if c is not None: o[y,x]=(*c,255)
def house(L=64,D=40,WH=30,RISE=30,seed=1,patch=None,chimney=False,door='gable',cloth=None,win=1):
    q=rnd(seed); jit=q.randint(0,3,400); m=12; W=int(L*U[0]+D*V[0])+m*2+8+(18 if cloth else 0); top=RISE+WH+int(D*.4)+14; Hh=top+int(L*.2)+8; o=cv(W,Hh)
    A=(m,Hh-int(L*.2)-6); B=(A[0]+L*U[0],A[1]+L*U[1]); C_=(B[0]+D*V[0],B[1]+D*V[1])          # ground corners: left, front, right
    def plaster(shade,Ln,openings):
        def f(a,b,x,y):
            if not(0<=a<=Ln and 0<=b<=WH): return None
            if b<6:
                r_=int(b)//3; return STONE[(1 if (int(a)+r_*4)%8==0 or int(b)%3==0 else 3 if (int(a)//8+r_)%3 else 2)-(shade>0 and (int(a)+r_*4)%8!=0)]
            for (a0,a1,b0,b1,kind) in openings:
                if a0-2<=a<=a1+2 and b0-(0 if kind=='door' else 2)<=b<=b1+2:
                    if a0<=a<=a1 and b0<=b<=b1:
                        if kind=='door': return WOOD[0] if int(a-a0)%4==3 else WOOD[2 if a-a0<(a1-a0)*.6 else 1] if not(b0+9<b<b0+12 and a1-3<a<a1-1) else THATCH[4]
                        return WOOD[1] if abs(a-(a0+a1)/2)<.6 or abs(b-(b0+b1)/2)<.6 else FIRE[3 if (a-a0)+(b1-b)<9 else 2]
                    return WOOD[3 if b>b1 else 2]
            if a<3 or a>Ln-3 or b>WH-3 or abs(a-Ln*.5)<1.3 and not openings: return WOOD[2 if a<2 or b>WH-2 else 1]
            k=3-shade-(1 if b>WH-8 else 0); 
            if (int(a)*13+int(b)*7+jit[(int(a)//5+int(b)//4*9)%400]*5)%37==0: k-=1
            return WALL[max(0,k)]
        return f
    wl=[(L*.30-5,L*.30+6,12,23,'win')] if win else []
    if door=='long': wl.append((L*.66-6,L*.66+6,6,26,'door'))
    gl=[(D*.5-6,D*.5+6,6,27,'door')] if door=='gable' else [(D*.5-5,D*.5+5,13,23,'win')] if win>1 else []
    face(o,A,U,(0,-1),plaster(0,L,wl)); face(o,B,V,(0,-1),plaster(1,D,gl))
    # gable triangle
    def tri(a,b,x,y):
        if not(0<=a<=D and WH<=b<=WH+RISE*(1-abs(a-D/2)/(D/2))): return None
        return WOOD[1] if int(a)%6==0 or b<WH+2 else WOOD[2] if abs(a-D/2)>2 else WOOD[3]
    face(o,B,V,(0,-1),tri)
    # roof: front slope, from eave to ridge
    ov=6; e0=(A[0]-ov*U[0],A[1]-ov*U[1]-WH); rv=(V[0]*D/2,V[1]*D/2-RISE); n=math.hypot(*rv); rv1=(rv[0]/n,rv[1]/n); RL=L+ov*2; RB=n+9; e0=(e0[0]-rv1[0]*9,e0[1]-rv1[1]*9)
    def thatch(a,b,x,y):
        row=int(b)//6; col=int(a+row*3)//5; j=jit[(row*31+col)%400]; low=int(b)%6
        if not(0<=a<=RL and (-1-j if row==0 else 0)<=b<=RB): return None
        if row==0 and b<0 and j==0: return None
        k=3 if low>=3 else 2; k+=1 if j==2 and low>=2 else 0
        if int(a+row*3)%5==0: k-=1
        if low<=(1 if j else 0): k=1
        if b>RB-5: k=4 if low%2 else 3
        if a<2 or a>RL-2: k=max(1,k-1)
        if patch:
            a0,a1,b0,b1=patch
            if a0+jit[int(b)%50]*.8<=a<=a1-jit[int(b+9)%50]*.8 and b0<=b<=b1: return CLOTH[1 if int(b)%6==0 or a>a1-3 else 3 if int(b)%6>3 and (int(a)//6)%2 else 2]
        return THATCH[min(4,k)]
    face(o,e0,U,rv1,thatch)
    # the roof edge that hangs over the gable: front bar and back bar
    ap=(B[0]+V[0]*D/2+ov*U[0],B[1]+V[1]*D/2-WH-RISE+ov*U[1]); f0=(B[0]+ov*U[0]-rv1[0]*9,B[1]+ov*U[1]-WH-rv1[1]*9); b0=(C_[0]+ov*U[0]+4,C_[1]+ov*U[1]-WH+7)
    for i in range(5): line(o,(ap[0]-i*.2,ap[1]+i),(b0[0]-i*.4,b0[1]+i),THATCH[[4,3,3,2,1][i]])
    for i in range(3): line(o,(f0[0]+i,f0[1]+1),(ap[0]+i,ap[1]+1),THATCH[[2,1,1][i]])
    if chimney:
        x=int(e0[0]+U[0]*RL*.45+rv[0]); y=int(e0[1]+U[1]*RL*.45+rv[1])-4
        for r_ in range(5):
            for c in range(3): k=3 if c==0 else 2 if c==1 else 1; rect(o,x+c*4+(r_%2),y-8+r_*4,x+c*4+4,y-5+r_*4,STONE[k]); rect(o,x,y-5+r_*4,x+13,y-4+r_*4,STONE[0])
        rect(o,x-2,y-11,x+15,y-7,STONE[4]); rect(o,x-2,y-8,x+15,y-7,STONE[1]); rect(o,x+2,y-10,x+11,y-9,STONE[0])
    if cloth:
        p=lambda a,b_,z:(B[0]+V[0]*a+U[0]*b_,B[1]+V[1]*a+U[1]*b_-z)
        for i,(a,b_) in enumerate(((6,20),(D-4,20))): x,y=p(a,b_,0); beam(o,int(x),int(y)-19,min(Hh-2,int(y)+1),3)
        def sheet_(a,b_,x,y):
            if not(4<=a<=D-2 and 0<=b_<=24+(int(a)%7<3)*2): return None
            return LINEN[1 if int(a)%9==0 else 3 if b_<8 else 2]
        c0=p(0,0,WH-6); face(o,c0,V,(1.0,.62),sheet_)
    return outline(o)
def well():
    o=cv(56,66)
    for y in range(22):
        for x in range(56):
            t=(x-27.5)/20; e=math.sqrt(max(0,1-t*t)) if abs(t)<=1 else -1
            if e>=0 and True:
                yb=36+y-2+int(e*7)
                if y<20: r_=y//5; k=3 if x<18 else 2 if x<36 else 1; k=0 if y%5==0 or (x+r_*5)%10==0 else k; dot(o,x,yb,STONE[k+(1 if y%5==1 and k else 0)])
    for x in range(56):
        t=(x-27.5)/20
        if abs(t)<=1:
            e=math.sqrt(1-t*t); rect(o,x,35-e*7,x+1,35+e*7+1,STONE[4 if x<28 else 3])
            t2=(x-27.5)/15
            if abs(t2)<=1: e=math.sqrt(1-t2*t2); rect(o,x,36-e*5,x+1,36+e*5,STONE[0]); rect(o,x,36+e*1,x+1,36+e*5,WATER[0])
    beam(o,10,14,42,4); beam(o,42,14,42,4)
    for y in range(18):
        a=6+int(y*.0); x0=8-y//3; x1=48+y//3
        for x in range(x0,x1): r_=y//5; k=3 if y%5>1 else 2; k=1 if y%5==0 or (x+r_*3)%6==0 else k; k=4 if y<2 else k; dot(o,x,1+y,THATCH[k])
    line(o,(27,19),(27,34),LINEN[1]); return outline(o)
def mill():
    """tower only; the sails are a picture of their own so they can turn"""
    o=cv(150,176); cx=75
    for y in range(74,170):
        t=(y-74)/96; hw=22+t*17
        for x in range(int(cx-hw),int(cx+hw)+1):
            u=(x-cx)/hw
            if y>122: r_=(y-122)//6; k=3 if u<-.35 else 2 if u<.4 else 1; k=0 if (y-122)%6==0 or (x+r_*5)%11==0 else k; c=STONE[k+(1 if (y-122)%6==1 and k>1 else 0)]
            else: k=3 if u<-.45 else 2 if u<.35 else 1; k=0 if int((u+1)*9*3)%5==0 and int((u+1)*hw)%6==0 else k; k=max(0,k-1) if (int((u+1)*hw))%6==0 else k; k=0 if y in(88,104) else k; c=WOOD[k]
            dot(o,x,y,c)
    for y in range(119,124): rect(o,cx-32,y,cx+33,y+1,WOOD[3 if y<121 else 1])
    for y in range(30):                                                          # cap
        hw=int(26*math.sin(min(1,(y+3)/30)*math.pi/2))
        for x in range(cx-hw,cx+hw+1): r_=y//5; k=3 if x<cx-4 else 2; k=1 if y%5==0 or (x+r_*3)%6==0 else k; dot(o,x,48+y,THATCH[k])
    rect(o,cx-7,144,cx+8,170,WOOD[1]); rect(o,cx-7,140,cx+8,170,WOOD[2]); [rect(o,cx-7+i,141,cx-6+i,170,WOOD[0]) for i in(4,9)]; rect(o,cx-10,135,cx+11,139,WOOD[4]); rect(o,cx+3,157,cx+5,159,THATCH[4])
    rect(o,cx-4,100,cx+5,112,WOOD[0]); rect(o,cx-3,101,cx+4,111,FIRE[3]); rect(o,cx,101,cx+1,111,WOOD[1]); rect(o,cx-3,105,cx+4,106,WOOD[1])
    rect(o,cx-4,60,cx+5,68,WOOD[1]); rect(o,cx-3,60,cx+3,65,WOOD[4]); return outline(o)
def mill_sails(ang=0):
    s=cv(150,150); c0=(75,75)
    for k in range(4):
        a=math.radians(ang+k*90); d=(math.cos(a),math.sin(a)); n=(-d[1],d[0])
        for t in np.arange(14,72,.5):
            for w in np.arange(-1,19,.5):
                x,y=c0[0]+d[0]*t+n[0]*w,c0[1]+d[1]*t+n[1]*w; f=w<1.5 or w>17 or t<16 or t>70; g=int(t)%14<1 or 8.5<w<9.5; dot(s,round(x),round(y),WOOD[3] if f else LINEN[1] if g else LINEN[3 if w<9 else 2])
        line(s,c0,(c0[0]+d[0]*16,c0[1]+d[1]*16),WOOD[2],3)
    rect(s,71,71,80,79,WOOD[1]); rect(s,72,71,78,76,WOOD[4]); return outline(s)
def bridge(L=130):
    o=cv(L,72)
    for x in range(L):
        k=3 if x%9<7 else 1; k=4 if x%9==1 else k; k=2 if x%9==6 else k; rect(o,x,16,x+1,46,WOOD[k])
        if (x*7)%31==0: dot(o,x,22+(x*3)%18,WOOD[1])
    rect(o,0,16,L,17,WOOD[1])
    b=o.copy(); f=cv(L,72); rect(f,0,46,L,50,WOOD[3]); rect(f,0,46,L,47,WOOD[4]); rect(f,0,50,L,54,WOOD[1])
    for x in range(1,L,32): beam(b,x,0,20,5)
    rail(b,0,6,L-1,6,4)
    for x in range(1,L,32): beam(b,x,0,18,5)
    for x in range(1,L,32): beam(f,x,32,68 if x in(1,97) else 54,5)
    rail(f,0,38,L-1,38,4)
    for x in range(1,L,32): beam(f,x,32,46,5)
    for x0,x1 in((8,24),(L-9,L-26)): line(f,(x0,66),(x1,54),WOOD[1],3)
    return outline(b),outline(f)
def tent():
    o=cv(120,92); rect(o,16,44,104,84,WOOD[0])
    for x in range(16,104,7): rect(o,x,44,x+1,84,OUT); rect(o,x+1,44,x+3,84,WOOD[1])
    rect(o,14,72,106,86,SOIL[1]); rect(o,34,62,70,66,WOOD[3]); rect(o,34,66,70,68,WOOD[1]); beam(o,37,68,80,3,False); beam(o,64,68,80,3,False)
    for y in range(44):
        a=y/44
        for x in range(120):
            xl=60-a*56-2; xr=62+a*56
            if xl<=x<=xr and y>=0:
                yy=y+4+int(4*math.sin((x-xl)/max(1,xr-xl)*math.pi*2)*(a)); fold=(int((x-60)/(8+a*4))%2); side=x<60; k=2 if side else 3 if fold else 2; k-=1 if (int(x*1.0)%13==0) else 0; k=1 if y>40 else k
                dot(o,x,yy,CLOTH[max(0,k)])
    for x in(8,60,108): beam(o,x,12 if x==60 else 44,89,4)
    beam(o,58,0,12,4); line(o,(44,3),(76,3),WOOD[3],3)
    return outline(o)
def banner():
    o=cv(26,52); beam(o,21,0,52,4); rail(o,0,5,22,5)
    for y in range(8,34):
        for x in range(2,18):
            if y>28 and abs(x-9.5)<(y-28)*1.4: continue
            dot(o,x,y,CLOTH[1 if x>14 else 2])
    for x,y0,y1 in((9,12,25),(6,12,18),(12,12,18)): rect(o,x,y0,x+2,y1,THATCH[4])
    rect(o,6,17,14,19,THATCH[4]); return outline(o)
def gate(op=False):
    w=230; o=cv(w,92)
    for i in range(0,w//7): stake(o,1+i*7,22+(i*5)%7,90)
    for y in(38,66): rect(o,0,y,w,y+4,WOOD[2]); rect(o,0,y,w,y+1,WOOD[4]); rect(o,0,y+3,w,y+4,WOOD[0])
    for x0 in(66,140):
        for i in range(3): stake(o,x0+i*8,0+(i!=1)*5,91,8)
        for y in(24,50,74): rect(o,x0-1,y,x0+25,y+4,WOOD[1]); rect(o,x0-1,y,x0+25,y+1,WOOD[3])
        rect(o,x0+7,40,x0+17,44,STONE[2])
        for k,(a,b,c,d) in enumerate(((7,26,17,41),(8,30,16,41),(10,33,14,41))): m=pmask(o,[(x0+(a+c)/2,b),(x0+a,(b+d)/2+3),(x0+a+1,d),(x0+c-1,d),(x0+c,(b+d)/2+3)]); o[m]=(*FIRE[k+1],255)
    rect(o,90,26,140,91,WOOD[0])
    if op: rect(o,96,32,134,91,FLOOR[0]); rect(o,96,70,134,91,FLOOR[2]); rect(o,104,80,126,91,DIRT[0])
    else:
        for x in range(92,138): k=2 if (x-92)%6<4 else 1; k=3 if (x-92)%6==0 else k; rect(o,x,30,x+1,91,WOOD[k])
        for y in(38,76): rect(o,92,y,138,y+4,STONE[1]); rect(o,92,y,138,y+1,STONE[3])
        rect(o,114,30,116,91,OUT); rect(o,109,58,112,64,STONE[4]); rect(o,118,58,121,64,STONE[4])
    rect(o,88,24,142,30,WOOD[3]); rect(o,88,24,142,25,WOOD[4]); rect(o,88,29,142,30,WOOD[0])
    for x0 in(34,176):
        for y in range(34,68):
            for x in range(20):
                if y>61 and abs(x-9.5)<(y-61)*1.6: continue
                dot(o,x0+x,y,CLOTH[1 if x>15 else 2])
        for x,y0,y1 in((9,40,56),(5,40,47),(13,40,47)): rect(o,x0+x,y0,x0+x+2,y1,THATCH[4])
        rect(o,x0+5,46,x0+15,48,THATCH[4])
    return outline(o)
# ------------------------------------------------------------------ nature
def pine(h=92,seed=1):
    q=rnd(seed); w=int(h*.62); o=cv(w,h); c=w//2; tr=int(h*.13); beam_=TRUNK
    for x in range(-3,3): rect(o,c+x,h-tr-6,c+x+1,h,TRUNK[2 if x<-1 else 1 if x<2 else 0])
    top,bot=0,h-tr; tiers=max(4,h//15)
    for t in range(tiers):
        y0=int(top+(bot-top)*t/tiers*.92); y1=int(top+(bot-top)*(t+1)/tiers)+4; hw1=(w/2-1)*((t+1)/tiers)**.85; hw0=hw1*.28
        for y in range(y0,min(h,y1+3)):
            f=(y-y0)/max(1,y1-y0); hw=hw0+(hw1-hw0)*min(1,f)
            for x in range(int(-hw),int(hw)+1):
                u=x/max(1,hw1); jag=((x+100*t)%6 in(0,1))*2+((x+t*3)%11==0)*2
                if y>y1-2+abs(u)*3-jag: continue
                k=2 if u<-.1 else 1; k=3 if u<-.35 and f>.35 and (x+y)%3 else k; k=0 if f<.16 and t>0 else k; k=4 if u<-.5 and f>.7 and (x*2+y)%5==0 else k; k=max(0,k-1) if u>.55 else k; dot(o,c+x,y,PINE[k])
    return outline(o,H('141a2b'))
def leaf(h=104,seed=1,w=None):
    q=rnd(seed); w=w or int(h*.86); o=cv(w,h); c=w//2; ch=int(h*.66)
    for y in range(int(h*.45),h):
        t=(y-h*.45)/(h*.55); hw=3.4+(1-t)*.6+max(0,t-.82)*18
        for x in range(int(-hw),int(hw)+1): dot(o,c+x+int(2*math.sin(y*.09+seed)),y,TRUNK[3 if x<-hw*.4 else 2 if x<hw*.3 else 1] if (x+y//7)%5 else TRUNK[1])
    for s_ in(-1,1): line(o,(c,int(h*.66)),(c+s_*int(w*.26),int(h*.44)),TRUNK[2],3)
    n=int(15+h/12); bl=[]
    for i in range(n):
        a=q.rand()*6.28; r=q.rand()**.6; bl.append((c+math.cos(a)*r*(w*.33),ch*.5+math.sin(a)*r*(ch*.34),q.uniform(.13,.2)*w))
    bl.sort(key=lambda b:b[1]-b[2]*.2)
    for bx,by,R in bl:
        for y in range(int(by-R),int(by+R)+1):
            for x in range(int(bx-R),int(bx+R)+1):
                d=math.hypot((x-bx)/R,(y-by)/(R*.86)); b=.14*math.sin(math.atan2(y-by,x-bx)*7+bx)
                if d+b>1: continue
                l=-(x-bx)/R*.45-(y-by)/R*.85; k=3 if l>.45 else 2 if l>-.1 else 1; k=0 if l<-.68 else k
                cx_,cy_=int(x)//4,int(y+(int(x)//4%2)*2)//4; h_=(cx_*73+cy_*151+seed*7)%11
                if h_<3 and (int(x)%4<3 and int(y+(cx_%2)*2)%4<2): k=min(4,k+1)
                elif h_>8 and int(y+(cx_%2)*2)%4>1: k=max(0,k-1)
                if d+b>.88 and l<.1: k=max(0,k-1)
                dot(o,x,y,LEAF[k])
    return outline(o,H('1f2a30'))
def rock(w=46,h=36,seed=1,moss=True):
    q=rnd(seed); o=cv(w,h); pts=[(w*.04,h*.98),(w*.02,h*.6),(w*.16,h*.24),(w*.34,h*.05),(w*.64,h*.02),(w*.86,h*.2),(w*.98,h*.58),(w*.95,h*.98)]; pts=[(x+q.uniform(-.04,.04)*w,min(h-1,max(0,y+q.uniform(-.05,.05)*h))) for x,y in pts]; m=pmask(o,pts)
    n=max(4,w*h//230); sx,sy=q.rand(n)*w,q.rand(n)*h; yy,xx=np.mgrid[0:h,0:w]; d=np.stack([np.hypot((xx-a)*1.35,(yy-b)*.8) for a,b in zip(sx,sy)]); i=d.argmin(0); e=np.sort(d,0); crack=(e[1]-e[0])<1.1; topline=np.where(m.any(0),m.argmax(0),h)
    lv=np.array([ (3 if a<w*.4 else 2 if a<w*.72 else 1)-(1 if b>h*.62 else 0)+(q.rand()<.25) for a,b in zip(sx,sy)])[i]; lv=np.clip(lv,1,3); up=(yy-topline[None])<max(3,h*.13); lv=np.where(up,np.minimum(4,lv+1),lv); lv=np.where(crack,np.maximum(0,lv-2),lv); a=np.array(ROCK,np.uint8)[lv]; o[m]=np.dstack([a,np.full((h,w),255,np.uint8)])[m]
    if moss:
        for x in range(w):
            if m[:,x].any() and q.rand()<.55 and (x//7+seed)%3==0: rect(o,x,topline[x],x+1,topline[x]+q.randint(2,5),LEAF[2+(q.rand()<.4)])
    return outline(o)
def bush_lilac(seed=1):
    q=rnd(seed); o=cv(40,38)
    for bx,by,R in((10,29,8),(20,26,10),(30,29,8),(15,31,7),(26,31,7)):
        for y in range(int(by-R),38):
            for x in range(int(bx-R),int(bx+R)+1):
                if math.hypot((x-bx)/R,(y-by)/(R*.8))<=1 or (y>by and abs(x-bx)<R-1 and y<36): l=(by-y)/R; k=2 if l>.35 else 1 if l>-.3 else 0; k=min(3,k+1) if (x//2+y//2*3)%5==0 and k else k; dot(o,x,y,LEAF[k])
    for i in range(7):
        x=5+i*5+q.uniform(-1,1); hh=q.randint(12,20); y0=30-6*math.sin((i+.5)/7*math.pi)
        for y in range(hh):
            hw=.8+(y/hh)*2.4
            for xx in range(int(round(-hw)),int(round(hw))+1): dot(o,x+xx,y0-hh+y,LILAC[3 if xx<0 and y%4<2 else 2 if xx<1 else 1])
    return outline(o,H('2c2440'))
def bush(seed=1,w=34,h=24):
    q=rnd(seed); o=cv(w,h); bl=[(w*.25,h*.62,h*.4),(w*.72,h*.64,h*.38),(w*.48,h*.45,h*.46)]
    for bx,by,R in bl:
        for y in range(h):
            for x in range(w):
                if math.hypot((x-bx)/R,(y-by)/R)<=1+.1*math.sin(x*1.7+y): l=-(x-bx)/R*.4-(y-by)/R*.9; k=3 if l>.5 else 2 if l>-.1 else 1; k=min(4,k+1) if (x//3+y//2*5+seed)%7==0 else k; dot(o,x,y,LEAF[k])
    return outline(o,H('1f2a30'))
def tuft(seed=0,c=GRASS):
    q=rnd(seed); o=cv(9,7)
    for x,h in((1,3),(3,5),(4,6),(6,4),(8,3)): [dot(o,x+(1 if y>3 and x<4 else 0),6-y,c[4 if y>=h-1 else 3]) for y in range(h)]
    return o
def flowers(seed=0,c=LINEN[3]):
    q=rnd(seed); o=cv(22,14)
    for _ in range(8): x,y=q.randint(2,20),q.randint(2,11); [dot(o,x+a,y+b,c) for a,b in((0,-1),(1,0),(0,1),(-1,0))]; dot(o,x,y,THATCH[3]); dot(o,x,y+2,GRASS[1])
    return o
def cabbage():
    o=cv(15,12)
    for y in range(12):
        for x in range(15):
            d=math.hypot((x-7)/7.4,(y-6)/5.8)
            if d<=1: k=3 if d<.35 else 2 if (x+y)%4 else 1; k=1 if d>.82 else k; k=3 if y<4 and d<.85 and x%3 else k; dot(o,x,y,[H('2f4a40'),H('4a6e4a'),H('6f945a'),H('a2bd78')][k])
    return outline(o,H('2a2c30'))
def carrot():
    o=cv(9,16); [line(o,(4,8),(x,0),H('5f8a4c')) for x in(1,4,7)]; rect(o,2,8,7,12,FIRE[2]); rect(o,2,8,4,12,FIRE[3]); rect(o,3,12,6,14,FIRE[1]); return outline(o,H('3a2430'))
def scarecrow():
    o=cv(36,54); beam(o,16,20,54,4); rail(o,2,18,33,18)
    for y in range(17,36): rect(o,8-(y<23)*4,y,28+(y<23)*4,y+1,LINEN[2 if y%5 else 1])
    for x in range(8,28,4): rect(o,x,36,x+2,39,LINEN[1])
    rect(o,13,7,23,17,THATCH[3]); rect(o,13,7,16,17,THATCH[4]); rect(o,15,11,17,13,OUT); rect(o,20,11,22,13,OUT); rect(o,8,5,28,8,THATCH[1]); rect(o,12,0,24,6,THATCH[2]); return outline(o)
def sheep():
    o=cv(26,19)
    for y in range(13):
        for x in range(20):
            if math.hypot((x-9.5)/10,(y-6)/6.6)<=1+.08*math.sin(x*1.9+y): dot(o,x,y,LINEN[3 if y<6 and (x+y)%5 else 2 if y<10 else 1])
    rect(o,18,3,25,10,WALL[2]); rect(o,18,3,24,5,WALL[3]); dot(o,22,6,OUT); [rect(o,x,12,x+2,18,TRUNK[1]) for x in(4,7,13,16)]; return outline(o)
def shed():
    o=cv(104,78); rect(o,14,34,92,62,WOOD[0]); [rect(o,x,34,x+1,62,WOOD[1]) for x in range(14,92,6)]; rect(o,14,58,92,70,SOIL[2])
    for y in range(30):
        x0,x1=10-y//4,94+y//4
        for x in range(x0,x1): r_=y//6; k=3 if y%6>2 else 2; k=1 if y%6==0 or (x+r_*3)%5==0 else k; k=4 if y<3 else k; dot(o,x,y+4,THATCH[k])
    for x in(8,50,92): beam(o,x,32,75,4)
    rail(o,8,58,50,58); return outline(o)
def ruin(kind=0):
    def blk(o,x,y,w,h): rect(o,x,y,x+w,y+h,STONE[3]); rect(o,x,y,x+w,y+2,STONE[4]); rect(o,x+w-3,y+2,x+w,y+h,STONE[2]); rect(o,x,y+h-1,x+w,y+h,STONE[1]); dot(o,x+w//3,y+h//2,STONE[1]); dot(o,x+w//3+1,y+h//2+1,STONE[1])
    if kind==0:
        o=cv(74,64)
        for y in range(24,60,12): blk(o,4,y,14,12); blk(o,48,y,14,12)
        for i,(x,y) in enumerate(((2,14),(10,5),(22,0),(34,0),(46,5),(52,14))): blk(o,x,y,14,12)
        for x,y in((62,52),(20,56)): blk(o,x,y,11,8)
        for x in range(4,18,3): rect(o,x,24,x+2,27,LEAF[2])
    elif kind==1: o=cv(20,38); blk(o,2,2,16,14); blk(o,2,16,16,12); blk(o,0,28,20,10); [rect(o,x,2,x+2,5,LEAF[3]) for x in(3,8,12)]
    else: o=cv(40,24); blk(o,0,8,18,16); blk(o,20,12,18,12); blk(o,8,0,16,9)
    return outline(o)
def cave():
    r=rock(120,96,9); o=np.pad(r,((0,4),(0,0),(0,0))); h,w=o.shape[:2]; m=pmask(o,[(34,h-5),(34,58),(42,42),(56,34),(72,36),(84,46),(90,62),(90,h-5)]); o[m]=(*OUT,255); m2=pmask(o,[(40,h-5),(40,60),(48,47),(58,41),(70,42),(80,51),(84,64),(84,h-5)]); o[m2]=(*FLOOR[0],255); rect(o,40,h-20,85,h-4,SOIL[0]); rect(o,46,h-13,80,h-4,SOIL[1]); return o
def chest():
    o=cv(24,19); rect(o,0,2,24,19,WOOD[2]); rect(o,0,2,24,8,WOOD[3]); rect(o,1,0,23,3,WOOD[4]); rect(o,0,8,24,9,OUT)
    for x in(2,19): rect(o,x,0,x+3,19,THATCH[3])
    rect(o,10,6,14,12,THATCH[4]); rect(o,11,9,13,11,OUT); return outline(o)
def falls(w=60,h=34,seed=1):
    q=rnd(seed); o=cv(w,h)
    for x in range(w):
        k=q.choice([3,4,4,5,3]); a=q.randint(0,4)
        for y in range(h-6): dot(o,x,y,WATER[k if (y+a*3)%11 else 4])
        for y in range(h-8+q.randint(0,3),h): dot(o,x,y,WATER[5 if (x+y)%3 else 4])
    return o
