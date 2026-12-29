"""A place on the drawing board: ground, cliffs, water, woods and props after a plan in reference pixels (1672 x 941).
preview() paints it as one picture, so a design can be shown before anything is built in the game."""
import os; import warnings; warnings.filterwarnings('ignore')
from level_kit import *; import terrain as TR; import ruins_kit as RK
from camp_kit import *
_z=os.environ.get('PLACE','99x56x1.9').split('x'); S=float(_z[2]); TW,TH=int(_z[0]),int(_z[1]); PX,PY=TW*T,TH*T; W,Hh=PX//2,PY//2; SN=S/2; RUINS='assets/environment/ruins'; KEEP='assets/environment/keep'; K8=np.ones((3,3),bool)
def smooth(p,n=10):
    r=[p[0]]+list(p)+[p[-1]]; o=[]
    for i in range(1,len(r)-2):
        a,b,c,d=[np.array(v,float) for v in r[i-1:i+3]]
        for k in range(n): t=k/n; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    o.append(np.array(p[-1],float)); return np.array(o)
new=lambda:np.zeros((max(960,Hh*2),max(1700,W)),np.uint8)
def stroke(m,p,w): cv2.polylines(m,[smooth(p).round().astype(np.int32)],False,1,int(w)); return m
def poly(m,p,v=1): cv2.fillPoly(m,[np.array(p,np.int32)],v); return m
def ell(m,x,y,a,b,v=1): cv2.ellipse(m,(int(x),int(y)),(int(a),int(b)),0,0,360,v,-1); return m
at=lambda m:np.array([[m[min(959,int(j*T/S)),min(1699,int(i*T/S))] for i in range(TW+1)] for j in range(TH+1)],bool)
full=lambda v:cv2.resize(v.astype(np.float32),None,fx=16,fy=16,interpolation=cv2.INTER_LINEAR)[8:8+Hh,8:8+W]>.5
def half(p): return np.array(Image.open(f'{GAME}/{p}').convert('RGBA'))[::2,::2]
_at={}
def atlas_of(n):
    if n not in _at: _at[n]=half({'path':VILLAGE+'/terrain_path.png','woods':VILLAGE+'/terrain_woods.png','water':VILLAGE+'/terrain_water.png','land':RUINS+'/terrain_land.png','cliff':RUINS+'/terrain_cliff.png','floor':KEEP+'/terrain_floor.png','wall':KEEP+'/terrain_wall.png'}[n])
    return _at[n]
def drop(m,rows,cover):
    """rows of rock hanging below the edge of a high piece of land"""
    d=np.zeros(m.shape,int)
    for k in range(1,rows+1): z=np.zeros_like(m); z[k:]=m[:-k]; d[z&~m&~cover&(d==0)]=k
    return d
def rows_of(d,K_=6):
    f=d>0; r=np.zeros((TH,TW),int)
    for j in range(TH):
        for i in range(TW): v=[d[b,a] for a in(i,i+1) for b in(j,j+1) if f[b,a]]; r[j,i]=min(max(min(v)-1,0),K_-1) if v else 0
    return r
def stake1(h,k):
    r=rnd(k+3); o=cv(9,h+12); y=h+11; t=y-h-r.randint(-3,4); rect(o,1,t+4,8,y,WOOD[2]); rect(o,1,t+4,3,y,WOOD[3]); rect(o,7,t+4,8,y,WOOD[1])
    for j in range(5): rect(o,4.5-j*.7,t+j,4.5+j*.7+1,t+j+1,WOOD[4]); dot(o,4,t+j,THATCH[4])
    for q in(.36,.70): rect(o,1,y-h*q,8,y-h*q+3,LINEN[0]); rect(o,1,y-h*q,8,y-h*q+1,LINEN[1])
    dot(o,4,t+10+r.randint(6),WOOD[1]); return outline(o)
class Place:
    def __init__(s,seed=1): s.q=rnd(seed); s.o=cv(W,Hh); s.o[...,3]=255; s.pic={}; s.props=[]; s.dec=[]; s.top=[]; s.solid=np.zeros((Hh,W),bool); s.occ=[]; s.src=[KEEP,RUINS,VILLAGE]; s.lights=[]; s.hero=None; s.rec=[]; s.noforest=np.zeros((Hh,W),bool)
    def tiles(s,name,v,row=None,h=8,atlas=None):
        A=atlas if atlas is not None else atlas_of(name)
        for j in range(TH):
            for i in range(TW):
                c=case(v,j,i)
                if not c: continue
                X=(c%4*8+i%8)*16; Y=(c//4*h+(j%h if row is None else row[j,i]))*16; b=A[Y:Y+16,X:X+16]; t=s.o[j*16:j*16+16,i*16:i*16+16]; m=b[...,3]>0; t[m]=b[m]
    def get(s,n):
        if n not in s.pic:
            p=next((f'{GAME}/{d}/{n}.png' for d in s.src if os.path.exists(f'{GAME}/{d}/{n}.png')),None); assert p,n; s.pic[n]=np.array(Image.open(p).convert('RGBA')); s.pic[n]=s.pic[n][:,:s.pic[n].shape[1]//4] if n in('torch','walltorch') else s.pic[n]
        return s.pic[n]
    def add(s,D):
        for n,f in D.items(): s.pic[n]=f() if callable(f) else f
    def put(s,n,x,y,flip=0,sh=.9,occ=True,z=0):
        o=s.get(n) if isinstance(n,str) else n; s.rec.append(('put',n,x*SN,y*SN,int(flip),sh,z)); o=o[:,::-1] if flip else o; X,Y=x*SN,y*SN; s.props.append((Y+z,X,Y,o,sh)); occ and s.occ.append((X,Y,o.shape[1],o.shape[0]))
    def flat(s,n,x,y,flip=0,centre=True): s.rec.append(('flat',n,x*SN,y*SN if centre else None,int(flip))); o=s.get(n) if isinstance(n,str) else n; s.dec.append((o[:,::-1] if flip else o,x*SN-o.shape[1]/2,y*SN-o.shape[0]/2 if centre else y*SN-o.shape[0]))
    def light(s,x,y,r,c,a=.5): s.lights.append((x*SN,y*SN,r,c,a))
    def actor(s,kind,x,y,frame=0,flip=0,anim='idle_down'):
        s.rec.append(('actor',kind,x,y)); d=f'{GAME}/assets/characters/enemies/{kind}'; j=json.load(open(f'{d}/{kind}.json')); im=np.array(Image.open(f'{d}/{kind}.png').convert('RGBA')); w,h=j['frame']; o=im[0:h,w*frame:w*frame+w]; X,Y=x*SN,y*SN; ys=np.where(o[...,3].any(1))[0]; o=o[ys[0]:ys[-1]+1]; s.props.append((Y,X,Y,o[:,::-1] if flip else o,.62)); s.occ.append((X,Y,w,h))
    def forest(s,walk,block,dens=1.,gap=(25,15),leafy=.36,bush=.6,seed=3,pines=True):
        """trees everywhere that is not `walk` or `block` (pixel masks); deeper means bluer"""
        q=rnd(seed); deep=ndi.distance_transform_edt(~(walk)); free=walk|block; ok=~free&~s.noforest; pts=[]
        def tint(n,d):
            k=round(min(.62,max(0,d-14)/170)*6); o=s.get(n)
            if k<=0: return o
            v=f'{n}#{k}'
            if v not in s.pic: o=o.copy(); o[...,:3]=mix(o[...,:3].astype(float),(30,48,88),k/6).astype(np.uint8); s.pic[v]=o
            return s.pic[v]
        def clear(X,Y,h,w,lim=.10): a,b,c,d=int(max(0,Y-h)),int(min(Hh-1,Y-6)),int(max(0,X-w)),int(min(W-1,X+w)); return b<=a or (walk|block)[a:b,c:d].mean()<lim
        near=lambda X,Y:any(abs(X-x)<w/2+7 and -h*.62<Y-y<13 for x,y,w,h in s.occ)
        for y in np.arange(4,Hh+100,gap[1]):
            for x in np.arange(-10,W+20,gap[0]):
                X,Y=x+q.randint(-7,8)+(12 if int(y/gap[1])%2 else 0),y+q.randint(-5,6); xi=int(np.clip(X,0,W-1)); yi=int(min(Y,Hh-1))
                if q.rand()>dens or yi<0 or not ok[yi,xi] or not ok[yi,max(0,xi-8)] or not ok[yi,min(W-1,xi+8)] or any(abs(X-a)<19 and abs(Y-b)<12 for a,b in pts[-160:]) or near(X,Y): continue
                big=[f'leaf_{i}' for i in range(1,5)] if q.rand()<leafy else [f'pine_{i}' for i in range(1,6)]; t=big[q.randint(len(big))]; h,w=s.get(t).shape[:2]; d=deep[yi,xi]*.8; n=None
                if clear(X,Y,h*.92,w*.3): n=t
                else:
                    t=f'pine_s{q.randint(1,4)}'
                    if clear(X,Y,s.get(t).shape[0]*.8,12): n=t
                    elif q.rand()<bush: n=['bush_1','bush_2','bush_3','lilac_1','bush_1','bush_2','rock_small'][q.randint(7)]
                if n: pts.append((X,Y)); o=tint(n,d); fl=q.rand()<.5; s.rec.append(('tree',n,X,Y,int(fl),max(0,round(min(.62,max(0,d-14)/170)*6)))); s.props.append((Y,X,Y+2,o[:,::-1] if fl else o,0))
    def scatter(s,grassy,n1=150,n2=110,seed=5):
        q=rnd(seed); k=0; ok=lambda x,y,a,b:grassy[y-b:y+b,x-a:x+a].all() and not any(abs(x-X)<w_/2+a-2 and -h_*.4<y-Y<b+2 for X,Y,w_,h_ in s.occ)
        for _ in range(14000):
            x,y=q.randint(12,W-12),q.randint(12,Hh-12)
            if k<n1 and ok(x,y,12,8): s.flat(f'flowers_{q.randint(1,7)}',x/SN,y/SN); k+=1
            elif n1<=k<n1+n2 and ok(x,y,5,4): s.flat(f'pebble_{q.randint(1,7)}',x/SN,y/SN); k+=1
    def pale(s,line,seed=1,h=30,gap=0):
        """closed fence of pointed logs along a line, every log on its own so it goes around corners"""
        p=smooth(line,16)*SN; L=np.r_[0,np.cumsum(np.hypot(np.diff(p[:,0]),np.diff(p[:,1])*1.25))]; q=rnd(seed); n=int(L[-1]/6)
        for i in range(n+1): x,y=np.interp(i*6,L,p[:,0]),np.interp(i*6,L,p[:,1]); k=q.randint(6); key=f'log{h}_{k}'; s.pic.setdefault(key,None) if 0 else None; s.pic[key]=s.pic.get(key) if s.pic.get(key) is not None else stake1(h,k); s.props.append((y,x,y,s.pic[key],0)); s.occ.append((x,y,8,h))
    def rocks(s,line,seed,step=26,big=.5):
        """a low ridge of rocks along a line"""
        q=rnd(seed); p=smooth(line); L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
        for d in np.arange(0,L[-1],step): x,y=np.interp(d,L,p[:,0]),np.interp(d,L,p[:,1]); n=['rock_small','rock_c','rock_d','rock_a','rock_b','rock_small','rock_big','rock_tall'][q.randint(6 if q.rand()>big*.5 else 8)]; s.put(n,x+q.randint(-5,6),y+q.randint(-4,5),q.randint(2),.8)
    def preview(s,out,hero=None):
        o=s.o
        for p,x,y in s.dec: paste(o,p,int(x),int(y))
        for _,X,Y,p,sh in sorted(s.props,key=lambda a:a[0]):
            h,w=p.shape[:2]
            if sh:
                a=w*.5*sh; b=min(9,w*.13)+2; low=getattr(s,'low_shadows',False); b=min(3,w*.05)+2 if low else b; Y=Y-1 if low else Y; y0,y1,x0,x1=int(max(0,Y-b)),int(min(Hh,Y+b)),int(max(0,X-a)),int(min(W,X+a+4)); yy,xx=np.mgrid[y0:y1,x0:x1]; m=((xx-X-2)/a)**2+((yy-Y)/b)**2<1; t=o[y0:y1,x0:x1]; t[m,:3]=(t[m,:3]*.72+np.array((30,28,70))*.28*.7).astype(np.uint8)
            paste(o,p,int(X-w/2),int(Y-h+(1 if sh and getattr(s,'low_shadows',False) else 0)))
        for x,y,r,c,a in s.lights: F.halo(o,x,y,r,np.array(c,float),a,5)
        for f in s.top: f(o)
        big=np.repeat(np.repeat(o,2,0),2,1)
        if s.hero:
            j=json.load(open(f'{GAME}/assets/characters/player/player.json')); im=np.array(Image.open(f'{GAME}/assets/characters/player/player.png').convert('RGBA')); w,h=j['frame'][:2]; p=im[:h,:w]; x,y=s.hero; X,Y=int(x*S),int(y*S); ys=np.where(p[...,3].any(1))[0]; p=p[:ys[-1]+1]; yy,xx=np.mgrid[Y-6:Y+7,X-18:X+19]; m=((xx-X)/18.)**2+((yy-Y)/6.)**2<1; big[Y-6:Y+7,X-18:X+19][m,:3]=(big[Y-6:Y+7,X-18:X+19][m,:3]*.7).astype(np.uint8); paste(big,p,X-w//2,Y-p.shape[0])
        Image.fromarray(big[...,:3]).save(out); return big
