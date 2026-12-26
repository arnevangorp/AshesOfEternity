"""Ground tiles in the village style: grass, stone path, soil, water, forest floor.
Every terrain is an atlas of 16 blocks (which corners of a tile are filled) of 8 x 8 tiles of a repeating pattern, so shapes are round and borders fit."""
from kit2 import *
from scipy.spatial import cKDTree
T=16; PH=8; SZ=T*PH; yy,xx=np.mgrid[0:SZ,0:SZ]
def pn(s,seed):
    m=SZ//s; a=rnd(seed).rand(m,m).astype(np.float32); a=np.pad(a,2,mode='wrap'); b=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); return b[2*s:2*s+SZ,2*s:2*s+SZ]
def grass():
    im=np.zeros((SZ,SZ,3),np.uint8); im[:]=GRASS[2]; n=pn(32,5)*.62+pn(16,6)*.38+(pn(4,7)-.5)*.10; im[n<.42]=H('4b7360'); im[n>.60]=H('638c64'); im[n>.74]=H('719868'); r=rnd(31)
    def px(y,x,c): im[y%SZ,x%SZ]=c
    for _ in range(620):
        x,y=r.randint(SZ),r.randint(SZ); c=im[y,x].astype(int); f=1.13 if r.rand()<.6 else .87
        for k in range(r.randint(1,4)): px(y-k,x+(k==2),np.clip(c*f,0,255))
    for _ in range(44):
        x,y=r.randint(SZ),r.randint(SZ); t=tuft(r.randint(9))
        for a in range(1,8): px(y+6,x+a,(im[(y+6)%SZ,(x+a)%SZ]*.86).astype(np.uint8))
        for j in range(t.shape[0]):
            for i in range(t.shape[1]):
                if t[j,i,3]: px(y+j,x+i,t[j,i,:3])
    return im
def path():
    r=rnd(6); sx,sy=16,10.67; p=[]
    for j in range(12):
        for i in range(8): p.append(((i+.5)*sx+r.uniform(-.4,.4)*sx+(j%2)*sx/2,(j+.5)*sy+r.uniform(-.38,.38)*sy))
    p=np.array(p)%SZ; n=len(p); q=np.concatenate([p+[a*SZ,b*SZ] for a in(-1,0,1) for b in(-1,0,1)]); k=np.array([1.0,1.5]); d,i=cKDTree(q*k).query(np.stack([xx.ravel(),yy.ravel()],1)*k,k=2); d=(d[:,1]-d[:,0]).reshape(SZ,SZ); i=(i[:,0]%n).reshape(SZ,SZ); tone=r.rand(n)[i]
    P=np.zeros((SZ,SZ,3),np.uint8); P[:]=DIRT[3]; P[tone>.78]=H('e2c1ab'); P[tone<.22]=H('cba598'); P[(tone>.45)&(tone<.55)]=H('d2a7a6'); st=pn(32,9)*.7+pn(16,10)*.3>.36; cr=d<1.5; hi=st&~cr&np.roll(cr,1,0)&~np.roll(cr,-1,0); lo=st&~cr&np.roll(cr,-1,0); P[hi]=H('eed4bc'); P[lo]=H('c39c94'); P[cr&st]=DIRT[1]; P[cr&st&(pn(8,3)>.60)]=GRASS[1]
    a=r.rand(SZ,SZ); P[~st&(a<.03)]=DIRT[2]; P[~st&(a>.98)]=DIRT[4]; P[st&~cr&(a<.012)]=DIRT[2]; return P
def soil():
    P=np.zeros((SZ,SZ,3),np.uint8); k=yy%16; P[:]=SOIL[1]; P[k<9]=SOIL[2]; P[k==0]=SOIL[3]; P[(k==1)&(pn(4,8)>.5)]=SOIL[3]; P[k==9]=SOIL[0]; a=rnd(5).rand(SZ,SZ); P[a<.05]=SOIL[0]; P[a>.96]=SOIL[3]; return P
def woods():
    P=np.zeros((SZ,SZ,3),np.uint8); P[:]=FLOOR[0]; k=pn(4,12); P[k>.6]=FLOOR[1]; P[k>.8]=FLOOR[2]; return P
def water():
    P=np.zeros((SZ,SZ,3),np.uint8); k=pn(32,14)*.6+pn(16,15)*.4; P[:]=WATER[1]; P[k>.60]=WATER[2]; P[k<.44]=WATER[0]; r=rnd(6)
    for _ in range(26):
        x,y=r.randint(SZ),r.randint(SZ); L=r.randint(5,14)
        for t in range(L): P[(y+int(t*.5))%SZ,(x+int(t*.8))%SZ]=WATER[3 if t in(0,L-1) or L<10 else 4]
    return P
def case(c):
    y,x=(np.mgrid[0:T,0:T]+.5)/T; a,b,d,e=[(c>>i)&1 for i in range(4)]; f=a*(1-x)*(1-y)+b*x*(1-y)+d*(1-x)*y+e*x*y; return f,(d-a)*(1-x)+(e-b)*x      # depth inside, and whether it gets deeper downward
def atlas(tex,rough,seed,style):
    n=(pn(8,seed)-.5)*rough+(pn(4,seed+1)-.5)*rough*.7; A=np.zeros((SZ*4,SZ*4,4),np.uint8); fine=pn(4,seed+7)
    for c in range(1,16):
        f,fy=case(c); by,bx=c//4*SZ,c%4*SZ
        for v in range(PH):
            for u in range(PH):
                s=np.s_[v*T:v*T+T,u*T:u*T+T]; q=f+(n[s] if c<15 else 0); t=np.dstack([tex[s],np.where(q>.5,255,0).astype(np.uint8)]); style(t,q if c<15 else np.ones_like(q),fy,fine[s]); A[by+v*T:by+v*T+T,bx+u*T:bx+u*T+T]=t
    return np.repeat(np.repeat(A,2,0),2,1)
def put(t,m,c): t[m]=(*c,255)
def s_path(t,q,fy,n): put(t,(q>.5)&(q<.56),DIRT[1]); put(t,(q>.56)&(q<.61)&(fy>.2),DIRT[2]); put(t,(q>.5)&(q<.56)&(fy>.2),DIRT[0]); put(t,(q>.44)&(q<=.5),GRASS[1]); put(t,(q>.44)&(q<=.5)&(fy<-.2),GRASS[0]); put(t,(q>.40)&(q<=.44)&(fy<-.2)&(n>.4),GRASS[1])
def s_soil(t,q,fy,n): put(t,(q>.5)&(q<.57),SOIL[0]); put(t,(q>.44)&(q<=.5),GRASS[0])
def s_woods(t,q,fy,n): put(t,(q>.42)&(q<=.5),GRASS[0]); put(t,(q>.36)&(q<=.42)&(n>.5),H('37594f'))
def s_water(t,q,fy,n): e=.66+(n-.5)*.10; put(t,(q>.5)&(q<e),ROCK[1]); put(t,(q>.55)&(q<e)&(n>.5),ROCK[2]); put(t,(q>.57)&(q<e)&(n>.7),ROCK[3]); put(t,(q>.5)&(q<.54),ROCK[0]); put(t,(q>=e)&(q<e+.055),WATER[5]); put(t,(q>=e+.055)&(q<e+.13)&(n>.42),WATER[3]); put(t,(q>.44)&(q<=.5),GRASS[0])
def build(out):
    x2=lambda a:np.repeat(np.repeat(a,2,0),2,1); g=grass(); Image.fromarray(x2(np.dstack([g,np.full((SZ,SZ),255,np.uint8)]))).save(out+'/terrain_grass.png')
    for n,t,a in(('path',path(),(.20,11,s_path)),('soil',soil(),(.10,31,s_soil)),('woods',woods(),(.24,21,s_woods)),('water',water(),(.16,51,s_water))): Image.fromarray(atlas(t,*a)).save(f'{out}/terrain_{n}.png')
