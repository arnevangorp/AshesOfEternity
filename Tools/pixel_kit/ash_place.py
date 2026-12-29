"""Laying out a place on the volcano: terraces, lava that runs from the top to the bottom, and things that never stand in each other."""
from ash_kit import *; import pickle
def foes():
    """pictures of the enemies for the drawing; in the build only their size counts"""
    f='/home/claude/v/foes.pkl'; d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ash_parts','foe_sizes.json')
    if os.path.exists(f): F_=pickle.load(open(f,'rb')); json.dump({k:list(v.shape[:2]) for k,v in F_.items()},open(d,'w')); return F_
    return {k:cv(b,a) for k,(a,b) in json.load(open(d)).items()}
def trim(o):
    a=o[...,3]>0; ys=np.where(a.any(1))[0]; xs=np.where(a.any(0))[0]; o=o[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; return np.pad(o,((0,0),(0,o.shape[1]%2),(0,0)))
TALL={}
def rows_tall(d,K_=6):
    """cliffs higher than the six rows of the atlas: the middle repeats, the foot is always the foot"""
    f=d>0; r=np.zeros((TH,TW),int); k=TALL.get('k',4)
    for j in range(TH):
        for i in range(TW):
            v=[d[b,a] for a in(i,i+1) for b in(j,j+1) if f[b,a]]
            if v: q=min(v)-1; r[j,i]=q if k<=6 else (q if q<2 else 5-(k-1-q) if k-1-q<2 else 2+(q%2))
    return r
PLN.rows_of=rows_tall
SEA=ramp('23426c','2a5f8a','3885a8','62b3c4','a4dfdc','eefcf8')
class Ash(Plan):
    def __init__(s,seed=1): super().__init__(seed); s.add({k:(lambda f=f:trim(f() if callable(f) else f)) for k,f in ASH.items()}); s.F=foes(); s.box=[]; s.trouble=[]; s.low_shadows=True
    # ---- ground
    def terrain(s,lava,path,keep,terraces,falls=(),stairs=(),bridges=(),sea=None,deep=3):
        """terraces = [(polygon mask, rows)], from low to high; the first number of falls and stairs is the terrace they are on"""
        s.ground(path,lava,keep,[(np.ones_like(lava),deep)]+terraces); chan=np.zeros_like(s.Vw)
        for lv,x,y in falls: s.fall(x,y,lv); a,b,j,k=s.falls[-1]; chan[max(0,j-5):j+k+6,a:b+1]=True
        g=~s.Vw; s.L[0][0][:]=g; high=np.zeros_like(g)
        for m,_ in s.L[1:]: high|=m
        d3=(drop(g,deep,np.zeros_like(g))>0)&~chan&~high; tot=np.zeros_like(g)
        for m,k in s.L[1:]: tot|=(drop(m,k,np.zeros_like(m))>0)
        s.Vw&=~d3&~(tot&~chan); s.lava0=s.Vw.copy()
        for lv,x,y,w in stairs: s.stair(x,y,lv,w)
        for x,y,w,stone in bridges: s.hbridge(x,y,w,stone)
        s.seam=at(sea) if sea is not None else None; TALL['k']=max(k for _,k in s.L)
        s.paint()
        if s.seam is not None: old=list(WATER); WATER[:]=SEA; A=TR.atlas(TR.water(),.16,51,TR.s_water)[::2,::2]; WATER[:]=old; s.tiles('sea',s.seam,None,8,A); s.sea=full(s.seam); s.wet|=s.sea
        else: s.sea=np.zeros((Hh,W),bool)
        s.heat()
    def heat(s):
        """the lava lights the rock beside it"""
        hot=s.wet&~s.sea; g=cv2.GaussianBlur(hot.astype(np.float32),(0,0),18); v=np.clip(g*1.1,0,.5); v=np.floor(v*7+F.bayer(Hh,W))/7; v[s.wet]=0; s.glow_=v*.5; z=s.o[...,:3].astype(float); s.o[...,:3]=np.clip(z+(np.array((255,110,50))-z)*(v*.5)[...,None],0,255).astype(np.uint8)
    # ---- things
    def rect(s,o,x,y): h,w=o.shape[:2]; return x*SN-w/2,y*SN-h,x*SN+w/2,y*SN
    def hit(s,r,m=0,only=None): return [b[4] for b in s.box if r[0]-m<b[2] and b[0]<r[2]+m and r[1]-m<b[3] and b[1]<r[3]+m]
    def item(s,n,x,y,flip=0,sh=.5,road=False,over=False,name=None,m=1):
        """puts one thing down and complains if it stands in something else"""
        o=s.get(n) if isinstance(n,str) else n; nm=name or (n if isinstance(n,str) else 'pic'); r=s.rect(o,x,y); h=[] if over else s.hit(r,m); h and s.trouble.append(f'{nm} ({x},{y}) in {h}'); b=np.s_[max(0,int(r[3]-6)):max(1,int(r[3]+2)),max(0,int(r[0]+3)):max(1,int(r[2]-3))]
        if not over:
            for t,k in((s.wet,'lava'),(s.facef,'cliff'),(s.zones,'stairs or bridge'))+(() if road else ((s.pathf,'road'),)): q=t[b].mean() if t[b].size else 0; q>.04 and s.trouble.append(f'{nm} ({x},{y}) on {k} {q:.2f}')
        s.put(n,x,y,flip,sh); s.box.append((*r,nm))
    def foe(s,k,x,y,flip=0): s.item(s.F[k],x,y,flip,.6,True,False,k,2); s.rec.append(('foe',k,x,y))
    def flat_(s,n,x,y): o=s.get(n); r=s.rect(o,x,y+o.shape[0]/2/SN); s.hit(r,2) and s.trouble.append(f'{n} ({x},{y}) under {s.hit(r,2)}'); s.flat(n,x,y); s.box.append((*r,n))
    def seal(s):
        """after this only wild things come: they keep away from everything that was placed"""
        z=np.zeros((Hh,W),bool)
        for x0,y0,x1,y1,_ in s.box: z[max(0,int(y0-3)):max(0,int(y1+4)),max(0,int(x0-4)):max(0,int(x1+4))]=True
        s.kept=z
    def rocks_and_trees(s,seed=3,trees=.30,gap=(21,13),free=None):
        q=rnd(seed); free=(s.walk|s.pathf|s.wet|s.facef|s.zones) if free is None else free; deep=ndi.distance_transform_edt(~free); pts=[]; no=s.kept|s.noforest
        def ok(X,Y,h,w,lim): a,b,c,d=int(max(0,Y-h)),int(min(Hh,Y+2)),int(max(0,X-w)),int(min(W-1,X+w)); return b<=a or (free[a:min(b,max(1,Hh-1)),c:d].mean()<lim and not no[a:b,c:d].any())
        big=['basalt_d','basalt_c','basalt_g','basalt_b']; mid=['basalt_a','basalt_f','basalt_e','basalt_b']; small=['basalt_h','basalt_e','ebush_1','ebush_2','basalt_h']
        for y in np.arange(8,Hh+70,gap[1]):
            for x in np.arange(-6,W+16,gap[0]):
                X,Y=x+q.randint(-6,7)+(10 if int(y/gap[1])%2 else 0),y+q.randint(-4,5); xi=int(np.clip(X,0,W-1)); yi=int(min(Y,Hh-1))
                if yi<0 or free[yi,xi] or free[yi,max(0,xi-9)] or free[yi,min(W-1,xi+9)] or any(abs(X-a)<15 and abs(Y-b)<9 for a,b in pts[-190:]): continue
                n=None
                if q.rand()<trees: L=['pale_0','pale_1','pale_2','pale_3']+['red_0','red_1','red_2','red_3']*2+['burnt_0','burnt_1','burnt_2']*2; c=L[q.randint(len(L))]; h,w=s.get(c).shape[:2]; n=c if ok(X,Y,h,w*.42,.12) else None
                if n is None:
                    for G__ in(big,mid):
                        c=G__[q.randint(4)]; h,w=s.get(c).shape[:2]
                        if ok(X,Y,h,w*.5,.04): n=c; break
                if n is None: c=small[q.randint(5)]; h,w=s.get(c).shape[:2]; n=c if ok(X,Y,h,w*.5,.08) else None
                if n:
                    pts.append((X,Y)); k=round(min(.55,max(0,deep[yi,xi]-16)/150)*6); o=s.get(n); v=f'{n}~{k}'
                    if k and v not in s.pic: z=o.copy(); z[...,:3]=mix(z[...,:3].astype(float),(44,28,62),k/7).astype(np.uint8); s.pic[v]=z
                    fl=q.rand()<.5 and not n.startswith('basalt'); o=s.pic[v] if k else o; s.props.append((Y,X,Y+2,o[:,::-1] if fl else o,0)); s.rec.append(('tree',n,X,Y,int(fl),k)); s.wild.append((X-o.shape[1]/2,Y-o.shape[0],X+o.shape[1]/2,Y+2))
    def dress(s,seed=5,n=(150,34,20)):
        """grass and bushes at the foot of the rock, cracks in the open. Everything keeps its own place"""
        q=rnd(seed); z=s.kept.copy(); ground_=s.walk&~s.pathf&~s.zones&~s.wet&~s.facef&~getattr(s,'noplants',np.zeros((Hh,W),bool)); e=ndi.distance_transform_edt(ground_)
        for x0,y0,x1,y1 in s.wild: z[max(0,int(y0)):max(0,int(y1)),max(0,int(x0)):max(0,int(x1))]=True
        kinds=(('ebush_',3,n[1],7,40),('crack_',3,n[2],14,999),('egrass_',4,n[0],3,22))
        for base,m,N,lo,hi in kinds:
            c=t=0
            while c<N and t<30000:
                t+=1; k=f'{base}{q.randint(m)}'; o=s.get(k); h,w=o.shape[:2]; x,y=q.randint(8,W-8),q.randint(10,Hh-6)
                if not(lo<e[y,x]<hi): continue
                a=np.s_[max(0,y-h-1):y+2,max(0,x-w//2-2):x+w//2+2]
                if z[a].any() or not ground_[max(0,y-4):y+1,max(0,x-w//2):x+w//2].all(): continue
                if base=='crack_': s.flat(k,x/SN,(y-h/2)/SN,0)
                else: s.put(k,x/SN,y/SN,q.randint(2),.8 if base=='ebush_' else 0)
                z[a]=True; c+=1
    wild=None; more=lambda s:None      # more = things the game needs besides the drawing (people, potions), set by the builder
    def finish(s,seed,trees=.3,n=(150,34,20)): s.wild=[]; s.seal(); s.rocks_and_trees(seed,trees); s.dress(seed+2,n)
    def show(s,out):
        for t in s.trouble: print('  !',t)
        print('things',len(s.box),'troubles',len(s.trouble)); s.report(); return s.preview(out)
