"""villagers in the style of the concept art: painted at 8 x the size, with heads, hands and boots of the concept art, then made small the same way as all other figures"""
import sys; sys.path.insert(0,'/tmp/hold'); from cc import *
S=8
def H(h): return np.array([int(h[i:i+2],16) for i in(0,2,4)],np.float32)
def R(*c): return np.array([H(x) for x in c])
def pm(shape,p):
    m=np.zeros(shape,np.uint8); cv2.fillPoly(m,[(np.array(p,float)*S).round().astype(np.int32)],1); return m>0
def vnoise(h,w,sx,sy,seed): r=np.random.RandomState(seed); a=r.rand(int(h/sy)+4,int(w/sx)+4).astype(np.float32); return cv2.resize(a,(int(a.shape[1]*sx),int(a.shape[0]*sy)),interpolation=cv2.INTER_CUBIC)[:h,:w]
INKC=H('2b2140')
# ---- pieces of the concept art
HEAD=dict(man=('npc_wounded_man',56,[(4,-1),(16.6,-1),(16.6,8.2),(14,9.4),(13.2,10.8),(11.4,11.3),(8.9,10.9),(8,9.8),(4,8.6)],(10.4,11)),
 girl=('npc_young_woman',53,[(2.2,-1),(15.4,-1),(15.4,8.6),(11.8,9.2),(10.5,10.6),(9,10.9),(7.5,9.8),(6.6,8.9),(2.2,8.5)],(9.1,10.5)),
 old=('npc_old_man',51,[(3.8,-1),(16.4,-1),(16.4,4.8),(15,6.6),(14.8,9),(13.8,13),(12.2,17),(10.6,17),(8,13),(7,10.4),(3.8,8)],(11,12)),
 elder=('npc_elder_woman',49,[(9.4,-1),(18,-1),(22.4,4),(22.4,12.6),(20.8,13.6),(20.2,11.6),(17.2,13.2),(14.6,12.6),(13.4,10),(11.6,9.7),(10.6,6.4),(9.4,6.2)],(16,12.6)))
HAND=dict(fist=('npc_old_man',51,[(4.2,25.4),(9.8,25.4),(9.8,31),(4.2,31)],(7,28)),low=('npc_wounded_man',56,[(1.4,32),(5.4,32),(5.4,36.8),(1.4,36.8)],(3,32.6)),low2=('npc_old_man',51,[(18,29),(22.6,29),(22.6,35),(18,35)],(20.4,29.4)),fold=('npc_elder_woman',49,[(12,18.6),(20,18.6),(20,24),(12,24)],(16,21)),slim=('npc_young_woman',53,[(.4,28.6),(3.6,28.6),(3.6,34.4),(.4,34.4)],(2,28.8)),flat=('npc_wounded_man',56,[(8.4,19.6),(13,19.6),(13,24),(8.4,24)],(10.6,22)))
BOOT=dict(man=('npc_wounded_man',56,[(2,47.6),(20.4,47.6),(20.4,57),(2,57)],(11.2,56)),girl=('npc_young_woman',53,[(2,45.4),(16.4,45.4),(16.4,54),(2,54)],(9.2,53)),old=('npc_old_man',51,[(8,43.6),(25,43.6),(25,52),(8,52)],(16.4,51)))
def lum(a): return (a.astype(np.float32)*[.3,.59,.11]).sum(-1)
def skinmask(a): f=a.astype(np.float32); return (f[...,0]-f[...,2]>16)&(f[...,0]>118)&(f[...,0]-f[...,1]>14)
def rampmap(l,ramp,lo,hi): k=len(ramp)-1; t=np.clip((l-lo)/(hi-lo),0,1)*k; i=np.clip(t.astype(int),0,k-1); f=(t-i)[...,None]; return ramp[i]*(1-f)+ramp[i+1]*f
SK=dict(pale=R('6f5668','a88a98','cdb4b8','e6d4d0'),dark=R('4a2f3c','7a5048','a0705c','bf9072'),ghost=R('3f5578','6a8bab','9bbccc','cfe4e6'),grey=R('5c5570','8e88a0','b4aebe','d4d0d6'),tan=R('6a4448','a06f5e','c69078','e0b496'))
HAIR=dict(red=R('4a2836','7a3f3c','a85c44','cc8458'),blond=R('5c4448','94704e','c29c62','e2c88c'),black=R('231c34','3a304e','554a68','786c88'),white=R('6c6480','a39cb0','cbc5cc','ebe6e2'),brown=R('3c2a3c','664650','8a6358','ab8468'),grey=R('4c4660','78728a','a29cac','c6c0c6'),ghost=R('3f5578','5f7f9f','8fb0c4','c4dce2'))
class V:
    def __init__(s,w,h): s.w,s.h=w,h; s.eyes=[]; s.c=np.zeros((h*S,w*S,3),np.float32); s.m=np.zeros((h*S,w*S),bool); s.n=0
    def put(s,m,col): s.c[m]=col[m]; s.m|=m
    def contour(s,m,dark,w=.42,on=1.):
        d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5)/S; e=m&(d<w); s.c[e]=s.c[e]*(1-on)+dark*on
    def cloth(s,p,ramp,seed=None,light=(-.5,-.55),fold=.22,fx=1.15,fy=26,rag=0,ragx=1.3,lines=(),con=1.,mask=None,cut=None,dark=None,bias=0,lw=.33):
        """a piece of cloth: tones in steps, folds that run down, dark violet line around it, teeth at the hem"""
        s.n+=1; seed=s.n*7+3 if seed is None else seed; sh=s.m.shape; m=pm(sh,p) if mask is None else mask.copy(); r=np.random.RandomState(seed)
        if cut is not None: m&=~cut
        if rag:
            ys=np.where(m.any(1))[0]; x=0
            while x<sh[1]:
                w=int(r.uniform(.55,1.5)*ragx*S); col=m[:,x:x+w]
                if col.any(): b=np.where(col.any(1))[0][-1]; q=int(r.choice([0,.3,.6,1.])*rag*S); m[max(0,b-q):,x:x+w]&=False if q else m[max(0,b-q):,x:x+w]
                x+=w
        ys,xs=np.where(m); 
        if len(ys)==0: return None
        cy,cx=ys.mean(),xs.mean(); hy,hx=max(8,(ys.max()-ys.min())/2),max(8,(xs.max()-xs.min())/2); Y,X=np.mgrid[0:sh[0],0:sh[1]].astype(np.float32)
        v=.55+.27*con*((X-cx)/hx*light[0]+(Y-cy)/hy*light[1]*.6)+bias; n=vnoise(*sh,fx*S,fy*S,seed)-.5; v+=n*fold*1.5*np.clip(.35+(Y-ys.min())/(ys.max()-ys.min()+1),0,1.1); v+=(vnoise(*sh,2.4*S,1.1*S,seed+1)-.5)*.10
        for (a,b) in lines:      # a deep fold
            q=pm(sh,[(a[0]-.25,a[1]),(a[0]+.3,a[1]),(b[0]+.45,b[1]),(b[0]-.45,b[1])]); v[q]-=.30; q=pm(sh,[(a[0]+.3,a[1]),(a[0]+.8,a[1]),(b[0]+1.2,b[1]),(b[0]+.45,b[1])]); v[q]+=.10
        v=np.repeat(np.repeat(v[1::3,1::3],3,0),3,1); v=np.pad(v,((0,3),(0,3)),mode='edge')[:sh[0],:sh[1]]; k=len(ramp); i=np.clip((np.clip(v,0,.999)*k).astype(int),0,k-1); col=ramp[i]; s.put(m,col); s.contour(m,(ramp[0]*.55+INKC*.45) if dark is None else dark,lw); return None
    def patch(s,x,y,w,h,ramp,seed=1):
        r=np.random.RandomState(seed); p=[]; t=.45
        for i in range(6): p.append((x+w*i/6,y+(r.rand()<.5)*t)); p.append((x+w*(i+1)/6,p[-1][1]))
        for i in range(5): p.append((x+w-(r.rand()<.5)*t,y+h*i/5)); p.append((p[-1][0],y+h*(i+1)/5))
        for i in range(6): p.append((x+w-w*i/6,y+h-(r.rand()<.5)*t)); p.append((x+w-w*(i+1)/6,p[-1][1]))
        for i in range(5): p.append((x+(r.rand()<.5)*t,y+h-h*i/5)); p.append((p[-1][0],y+h-h*(i+1)/5))
        m=pm(s.m.shape,p)&s.m; q=s.cloth(None,ramp,mask=m,fold=.2,seed=seed,lw=.3)
    def line(s,p,ramp,w=1.6,**k):
        m=np.zeros(s.m.shape,np.uint8); P=np.array(p,float); W=w if hasattr(w,'__len__') else [w]*len(P)
        for i in range(len(P)-1):
            n=max(2,int(np.hypot(*(P[i+1]-P[i]))*S/2))
            for j in range(n+1): t=j/n; c=P[i]+(P[i+1]-P[i])*t; cv2.circle(m,(int(c[0]*S),int(c[1]*S)),max(1,int((W[i]+(W[i+1]-W[i])*t)/2*S)),1,-1)
        k.setdefault('fold',.12); k.setdefault('lw',.36); return s.cloth(None,ramp,mask=m>0,**k)
    def ell(s,x,y,a,b,ramp,**k): m=np.zeros(s.m.shape,np.uint8); cv2.ellipse(m,(int(x*S),int(y*S)),(int(a*S),int(b*S)),0,0,360,1,-1); k.setdefault('fold',.1); k.setdefault('lw',.36); k.setdefault('con',1.5); return s.cloth(None,ramp,mask=m>0,**k)
    def piece(s,src,x,y,flip=False,scale=1.,skin=None,hair=None,cloth=None,skinonly=False,rot=0,mute=0,lift=0):
        n,h,p,an=src; a,m=cutrgb(n,h); q=pm(m.shape,p)&m; a=a.astype(np.float32); sk=skinmask(a)&q; sk=ndi.binary_closing(sk,iterations=2)&q; l=lum(a)
        if skinonly: k=ndi.binary_dilation(ndi.binary_opening(sk,iterations=2),iterations=4)&q; lb,c=ndi.label(k); sz=ndi.sum(k,lb,range(1,c+1)); q=lb==1+int(np.argmax(sz)); q=ndi.binary_fill_holes(q); sk&=q
        if skin is not None: z=rampmap(l,SK[skin],70,212); a[sk]=z[sk]
        if hair is not None: t=q&~sk&(l>34); z=rampmap(l,HAIR[hair],*((60,215) if n in('npc_old_man','npc_elder_woman') else (48,140))); a[t]=z[t]
        if cloth is not None: t=q&~sk; z=rampmap(l,cloth,44,190); a[t]=z[t]
        if lift: a=a+lift
        M=cv2.getRotationMatrix2D((an[0]*S,an[1]*S),rot,scale)
        if flip: M=np.array([[-1,0,2*an[0]*S],[0,1,0]],float)@np.vstack([M,[0,0,1]])
        M[0,2]+=(x-an[0])*S; M[1,2]+=(y-an[1])*S; W=(s.w*S,s.h*S); mm=cv2.warpAffine(q.astype(np.uint8),M,W,flags=0)>0; aa=cv2.warpAffine(a,M,W,flags=cv2.INTER_NEAREST); s.put(mm,aa); return mm
    def head(s,k,x,y,**a):
        r=SK[a['skin']] if a.get('skin') else R('7d5a68','b08a90','cda6a2','dcb8ae'); m=pm(s.m.shape,[(x-2.2,y-4),(x+2.4,y-4),(x+3,y+3.4),(x-2.8,y+3.4)])&~s.m; s.cloth(None,np.vstack([r[:3],r[2:3]]),mask=m,bias=-.2,fold=.05) if m.any() else None
        s.kind=k; s.sk=r; z=a.get('scale',1.); q=-1 if a.get('flip') else 1; c=(r[0]*.75+INKC*.25).astype(np.uint8)
        s.eyes=[(x+dx*z*q,y+dy*z,c) for dx,dy in dict(girl=((-1.7,-4.1),(1.3,-4.1)),man=((-1.3,-3.9),(1.8,-3.9)),old=((-1.8,-4),(1.4,-4.1)),elder=((-.2,-3.3),(2.6,-3.4)))[k]]
        return s.piece(HEAD[k],x,y,**a)
    def hand(s,k,x,y,**a): return s.piece(HAND[k],x,y,skinonly=True,**a)
    def boots(s,k,x,y,**a): return s.piece(BOOT[k],x,y,**a)
    def veil(s,p,c,al): m=pm(s.m.shape,p)&s.m; s.c[m]=s.c[m]*(1-al)+H(c)*al
    def big(s):
        """the painting itself, in the pixel size of the concept art"""
        a=np.dstack([np.clip(s.c,0,255).astype(np.uint8),ndi.binary_erosion(s.m).astype(np.uint8)*255]); a=a[1::3,1::3]; return crop(a)
    def dot(s,x,y,c,w=1,h=1): m=pm(s.m.shape,[(x,y),(x+w-.01,y),(x+w-.01,y+h-.01),(x,y+h-.01)]); s.c[m]=H(c) if isinstance(c,str) else c; s.m|=m
    def out(s,k=26,**a):
        a.setdefault('con',1.12); a.setdefault('sat',1.0); a.setdefault('lift',2); o=small(np.clip(s.c,0,255).astype(np.uint8),ndi.binary_erosion(s.m,iterations=1),S,k,blur=0,cover=.45,**a); 
        ys=np.where(o[...,3].any(1))[0][0]; xs=np.where(o[...,3].any(0))[0][0]
        if s.eyes and s.kind=='girl':
            x0,y0,c=s.eyes[0]; sk=s.sk[2:]; best=None
            for y in range(int(y0)-1,int(y0)+3):
                xs_=[x for x in range(int(x0)-3,int(x0)+7) if o[y,x,3] and np.abs(sk-o[y,x,:3].astype(float)).sum(1).min()<66]
                if len(xs_)>=3 and best is None: best=(y,xs_)
            if best: y,xs_=best; y+=0 if len(xs_)<4 else 0; o[y,xs_[0],:3]=c; o[y,xs_[-1] if len(xs_)<5 else xs_[-2],:3]=c; s.eyes=[]
        for x,y,c in s.eyes:
            x,y=int(np.floor(x)),int(np.floor(y))
            if o[y,x,3] and lum(o[y,x,:3])>95: o[y,x,:3]=c
        return crop(o)
def crop(o): ys=np.where(o[...,3].any(1))[0]; xs=np.where(o[...,3].any(0))[0]; return o[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]
# cloth colours of the villagers: worn, all a little violet
VIO=R('3a3052','54466c','6e6088','8b7da2','a598b6'); PLU=R('3b2744','553a56','6f4f68','8a667a','a37f8c'); BRW=R('3a2a40','574050','725660','8d6c6c','a6857e'); GRN=R('34394a','4c5558','657068','7e8876','98a088'); LIN=R('6a5a72','917f8c','b2a0a4','cdbcb8','e2d5cc'); RUS=R('45283c','6b3c48','8f5250','ad6c5c','c68c74'); BLU=R('2c3454','42506e','5b6c88','7a8ca2','9aabb8'); OCH=R('4a3644','715348','967253','b69263','d0b27c'); BLK=R('231c36','342b4a','473d5e','5e5376','786d8c'); TEA=R('24394c','365860','4e7674','6f938a','93aea0'); LEA=R('38283a','5a3e44','7a564e','98705c','b48e70'); WOD=R('44303c','69494a','8a6456','a67e68','c09a7c'); IRO=R('34324c','545470','767890','9a9cae','bfc0ca'); GLD=R('5e4244','8f6646','ba8e50','d9b468','f0d894')
