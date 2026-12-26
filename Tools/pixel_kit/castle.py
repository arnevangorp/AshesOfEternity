"""The inside of a castle on the tile grid: rooms cut out of thick walls. Floors, walls seen from the front with their stones, wall
tops with merlons, and darkness around it. Everything is measured in reference pixels and drawn here; walls also give the collision."""
import os; os.environ.setdefault('PLACE','120x62x2.16')
from plan import *; import keep_kit as KK
NIGHT=np.array(H('14101f'),float); WAL=[H(c) for c in('2a2346','3a3260','4b4275','5e548c','776ca4','958bbd')]; TOP=[H(c) for c in('4a4170','675d92','867bb0','a59bca','c2bade','ded8ee')]; FLO=[H(c) for c in('544a72','6b5f86','83749a','9886a8','ae9ab4','c6b3c2')]; RUG=[H(c) for c in('4a1d38','6c2845','8a3450','a5485a')]; GOL=[H(c) for c in('8a5230','cf8f3c','ffcf6a')]
R2=lambda p:[(x*SN,y*SN) for x,y in p]
def shift(m,k):
    """mask moved k rows down (up when negative)"""
    o=np.zeros_like(m)
    if k>0: o[k:]=m[:-k]
    elif k<0: o[:k]=m[-k:]
    else: o[:]=m
    return o
class Castle(Plan):
    def __init__(s,seed=1): super().__init__(seed); s.rooms=[]; s.rugs=[]; s.lamps=[]; s.F=np.zeros((Hh,W),bool); s.face=np.zeros((Hh,W),bool); s.fd=np.zeros((Hh,W),np.int32); s.L=[]; s.Vw=s.Vp=s.Vk=np.zeros((TH+1,TW+1),bool); s.pathf=s.zones=s.wet=s.solidm=np.zeros((Hh,W),bool)
    def free(s,X,Y,w,road=True,water=False,h=0): a,b=int(max(0,X-w/2)),int(min(W,X+w/2)); y=int(min(Hh-1,Y-2)); return s.F[max(0,y-3):y+1,a:b].all()
    def room(s,p,h=48): s.rooms.append((F.pm(W,Hh,R2(p),False),int(round(h*SN))))
    def box(s,x0,y0,x1,y1,h=48,c=0): s.room([(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c)] if c else [(x0,y0),(x1,y0),(x1,y1),(x0,y1)],h)
    def way(s,x0,y0,x1,y1): s.box(x0,y0,x1,y1,0)
    def rug(s,p,w=30,*more): s.rugs.append([(p,w),*more])
    def lamp(s,x,y,r=60,a=.8,c=(255,176,96)): s.lamps.append((x*SN,y*SN,r,a,c))
    def build(s,thick=13,seed=4):
        """masks: floor, wall face (fd = pixels above the floor), wall top, and the outer wall that sinks into the dark"""
        for m,h in s.rooms: s.F|=m
        for m,h in s.rooms:
            for k in range(1,h+1): q=shift(m,-k)&~s.F&(s.fd==0); s.fd[q]=k
        s.face=s.fd>0; full_=s.F|s.face; t=ndi.binary_dilation(full_,np.ones((3,3)),iterations=thick); t=ndi.binary_closing(np.pad(t,30),np.ones((3,3)),iterations=14)[30:-30,30:-30]|t; s.T=t&~full_
        s.od=np.zeros((Hh,W),np.int32)
        for k in range(1,50): q=shift(t,k)&~t&(s.od==0); s.od[q]=k
        s.solidm=~s.F; return s
    # ---- painting
    def bricksof(s,m,C,seed,bw=15,bh=8):
        """courses of stone over the whole picture, painted through a mask"""
        if (seed,bw) not in s.__dict__.setdefault('_b',{}):
            r=rnd(seed); v=np.zeros((144,120),np.int8); e=np.zeros((144,120),np.int8); y=0; k=0
            while y<144:
                x=(k%2)*(bw//2); xs=[]
                while x<120+(k%2)*(bw//2): w=bw+r.randint(-3,4); w=w if 120+(k%2)*(bw//2)-x-w>6 else 120+(k%2)*(bw//2)-x; xs.append((x,w)); x+=w
                for x,w in xs: X=np.arange(x,x+w)%120; t=r.rand(); v[y:y+bh,X]=-1 if t<.2 else 1 if t>.85 else 0; e[y,X]=1; e[y:y+bh,X[-1]]=2; e[y+bh-1,X]=2
                y+=bh; k+=1
            s._b[(seed,bw)]=(np.tile(v,(Hh//144+1,W//120+1))[:Hh,:W],np.tile(e,(Hh//144+1,W//120+1))[:Hh,:W])
        v,e=s._b[(seed,bw)]; C=np.array(C,float); a=np.zeros((Hh,W,3)); a[:]=C[2]; a[v<0]=C[1]*.5+C[2]*.5; a[v>0]=C[2]*.6+C[3]*.4; a[e==1]=C[2]*.45+C[3]*.55; a[e==2]=C[1]; s.o[m,:3]=np.clip(a[m],0,255); s.o[m,3]=255
    def blend(s,m,c,f): f=np.broadcast_to(np.asarray(f,float),(Hh,W)) if np.ndim(f) else np.full((Hh,W),float(f)); s.o[m,:3]=np.clip(s.o[m,:3]*(1-f[m][:,None])+np.array(c,float)*f[m][:,None],0,255).astype(np.uint8)
    def paint(s):
        o=s.o; o[...,:3]=NIGHT; B=F.bayer(Hh,W); Y,X=np.mgrid[0:Hh,0:W]
        # outer wall
        m=s.od>0; s.bricksof(m,WAL,5); f=np.clip(s.od/40.,0,1); f=np.floor(f*6+B)/6; s.blend(m,NIGHT,np.clip(.35+f,0,1))
        # floor
        pav=np.tile(KK.paving(),(Hh//128+1,W//128+1,1))[:Hh,:W].astype(float); l=pav@[.3,.59,.11]; lv=np.array([np.array(c)@[.3,.59,.11] for c in FLO]); fl=np.stack([np.interp(l*.93-6,lv,[c[i] for c in FLO]) for i in range(3)],-1); o[s.F,:3]=fl[s.F]
        [s._rug(q) for q in s.rugs]
        # faces
        s.bricksof(s.face,WAL,7); d=s.fd; m=s.face; up=np.zeros((Hh,W),np.int32)
        for k in range(1,14): q=shift(~m,k)&m&(up==0); up[q]=k
        s.blend(m&(d>0),NIGHT,np.where(up>0,np.floor((1-up/14.)*4+B)/4*.55,0)); q=m&(d<=5); o[q,:3]=WAL[3]; q=m&(d==6); o[q,:3]=WAL[4]; q=m&(d<=5)&(X%19==0); o[q,:3]=WAL[1]; q=m&(d==1); o[q,:3]=WAL[1]
        # shadow of the walls on the floor
        for k in range(1,10): q=s.F&shift(m,k); s.blend(q&(B<1.02-k/9.),(28,20,58),.16 if k>2 else .30)
        side=s.F&(np.roll(s.T,4,1)|np.roll(s.T,2,1)); s.blend(side,(28,20,58),.28)
        s._tops(); s._lamps()
    def _rug(s,parts):
        m=np.zeros((Hh,W),np.uint8)
        for p,w in parts:
            q=np.array(R2(p)).round().astype(int); w=int(w*SN)//2*2
            for a,b in zip(q,q[1:]): cv2.rectangle(m,(int(min(a[0],b[0])-w//2),int(min(a[1],b[1])-w//2)),(int(max(a[0],b[0])+w//2),int(max(a[1],b[1])+w//2)),1,-1)
        s.rugm=getattr(s,'rugm',np.zeros((Hh,W),bool))|(m>0); m=(m>0)&s.F; Y,X=np.mgrid[0:Hh,0:W]; r=fbm=F.fbm(Hh,W,9,len(s.rugs)*7+int(m.sum())%97); s.o[m,:3]=np.where((r>.62)[...,None],RUG[1],np.where((r<.34)[...,None],RUG[3],RUG[2]))[m]; dt=cv2.distanceTransform(np.pad(m,1).astype(np.uint8),cv2.DIST_C,3)[1:-1,1:-1]; s.o[m&(dt<=1),:3]=RUG[0]; s.o[m&(dt>=3)&(dt<=4),:3]=GOL[1]; s.o[m&(dt==4)&((X+Y)%9<2),:3]=GOL[2]; s.o[m&(dt==5),:3]=RUG[1]; q=m&(dt>7)&((X+Y)%16==0)&((X-Y)%16==0); s.o[q,:3]=GOL[1]
        hole=m&(rnd(int(q.sum())%999).rand(Hh,W)<.004); s.o[ndi.binary_dilation(hole)&m,:3]=RUG[0]
    def _tops(s):
        o=s.o; T_=s.T; s.bricksof(T_,TOP,11,17,12); r=rnd(6); a=np.pad(T_,1); up,dn,le,ri=[T_&~np.roll(a,k,ax)[1:-1,1:-1] for k,ax in((1,0),(-1,0),(1,1),(-1,1))]
        s.blend(T_&(cv2.distanceTransform(T_.astype(np.uint8),cv2.DIST_C,3)>16),NIGHT,.30); o[dn,:3]=TOP[1]; o[shift(dn,-1)&T_,:3]=TOP[2]; o[le,:3]=TOP[4]; o[ri,:3]=TOP[1]; o[up,:3]=TOP[5]
        # thick lip that hangs over the wall
        lip=np.zeros_like(T_)
        for k in range(1,5): lip|=shift(T_,k)&(s.face|(s.od>0))
        o[lip,:3]=TOP[1]; q=shift(T_,1)&lip; o[q,:3]=TOP[2]; q=shift(T_,4)&~shift(T_,3)&lip; o[q,:3]=TOP[0]
        # merlons, spread evenly
        w,h=13,10; I=cv2.integral(T_.astype(np.uint8)); ok=np.zeros((Hh,W),bool); ok[:Hh-h,:W-w]=(I[h:,w:]-I[:-h,w:]-I[h:,:-w]+I[:-h,:-w])[:Hh-h,:W-w]==w*h; taken=np.zeros((Hh,W),bool); ys,xs=np.where(ok)
        for y,x in zip(ys,xs):
            if taken[y,x] or y<4: continue
            taken[max(0,y-19):y+20,max(0,x-22):x+23]=True; c=TOP[4] if r.rand()<.7 else TOP[3]; rect(o,x,y-3,x+w,y+h-5,c); rect(o,x,y-3,x+w,y-2,TOP[5]); rect(o,x,y-3,x+1,y+h-5,TOP[5]); rect(o,x,y+h-5,x+w,y+h-1,TOP[2]); rect(o,x,y+h-1,x+w,y+h,TOP[0]); rect(o,x+w-1,y-2,x+w,y+h-1,TOP[1]); 
            if r.rand()<.4: q=r.randint(2,w-4); rect(o,x+q,y+r.randint(0,3),x+q+3,y+1+r.randint(2),TOP[3])
    def _lamps(s):
        """the castle is dark, warm light only where a fire burns; in hard steps"""
        B=F.bayer(Hh,W); L=np.zeros((Hh,W)); Y,X=np.mgrid[0:Hh,0:W]; C=np.zeros((Hh,W,3))
        for x,y,r,a,c in s.lamps:
            y0,y1,x0,x1=int(max(0,y-r)),int(min(Hh,y+r)),int(max(0,x-r)),int(min(W,x+r)); v=np.clip(1-np.hypot((X[y0:y1,x0:x1]-x)/r,(Y[y0:y1,x0:x1]-y)/(r*.8)),0,1)**.9*a; C[y0:y1,x0:x1]+=v[...,None]*np.array(c,float); L[y0:y1,x0:x1]+=v
        k=np.clip(L,0,1); k=np.floor(k*5+B)/5; hue=np.where(L[...,None]>0,C/np.maximum(L,1e-6)[...,None],255.)/255.; m=s.F|s.face|s.T|(s.od>0); p=s.o[...,:3].astype(float); dark=p*[.60,.58,.76]; lit=p*(.55+.62*hue)+hue*10; p=dark*(1-k[...,None])+lit*k[...,None]; s.o[m,:3]=np.clip(p,0,255)[m].astype(np.uint8)
    # ---- for the game
    def solids(s,step=4):
        """rectangles (game pixels) that nobody can walk through"""
        m=s.F; g=m[:Hh//step*step,:W//step*step].reshape(Hh//step,step,W//step,step).mean((1,3))<.5; near=ndi.binary_dilation(~g,np.ones((3,3)),iterations=5); g&=near; g=g.copy(); out=[]
        for y in range(g.shape[0]):
            x=0
            while x<g.shape[1]:
                if g[y,x]:
                    x1=x
                    while x1<g.shape[1] and g[y,x1]: x1+=1
                    y1=y+1
                    while y1<g.shape[0] and g[y1,x:x1].all(): y1+=1
                    g[y:y1,x:x1]=False; out.append((x*step*2,y*step*2,(x1-x)*step*2,(y1-y)*step*2)); x=x1
                else: x+=1
        return out
    def sheet_tiles(s,pic):
        """cut a painted layer into different 16 x 16 tiles: returns the atlas (columns of 32) and the cells"""
        seen={}; L=[]; cells=[]
        for j in range(TH):
            for i in range(TW):
                t=pic[j*16:j*16+16,i*16:i*16+16]
                if t.shape[:2]!=(16,16) or not t[...,3].any(): continue
                k=t.tobytes()
                if k not in seen: seen[k]=len(L); L.append(t.copy())
                n=seen[k]; cells.append((i,j,0,n%64,n//64))
        a=np.zeros((-(-len(L)//64)*16,64*16,4),np.uint8)
        for n,t in enumerate(L): a[n//64*16:n//64*16+16,n%64*16:n%64*16+16]=t
        return a,cells,len(L)
