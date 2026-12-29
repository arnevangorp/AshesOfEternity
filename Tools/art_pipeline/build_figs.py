"""concept art -> animated sprite sheets + meta. Usage: build_figs.py OUT [names...]"""
from paths import *
import sys,json,math,pickle
from px import *; from rigs import R,SIDE
S=8
D=pickle.load(open(CUT+'/D.pkl','rb'))
_pads=None   # set by build_ogres.py
class Fig:
    def __init__(s,n):
        s.n=n; s.r=R[n]; idx,mask,rgb,L=D[n]; s.pal=type('P',(),dict(rgb=rgb,L=L))
        s.h,s.w=idx.shape[0]//S,idx.shape[1]//S
        big=n.startswith('player')
        r=s.r; hover=r.get('hover',0)
        if big: s.W=s.H=64; s.ox=(64-s.w)//2; s.oy=62-s.h
        else:
            mx=max(14,int(s.h*.34)) if not n.startswith('final') else 62; mt=max(10,int(s.h*.30)); s.W=(s.w+2*mx+1)//2*2; s.H=s.h+mt+4+hover; s.ox=(s.W-s.w)//2; s.oy=mt
        s.ground=s.oy+s.h+hover
        if getattr(s,"pad",None): _pads(s)
        z=lambda a:np.zeros((s.H*S,s.W*S),a)
        s.idx=z(np.uint8); s.mask=z(bool)
        a,b=s.oy*S,s.ox*S; s.idx[a:a+s.h*S,b:b+s.w*S]=idx; s.mask[a:a+s.h*S,b:b+s.w*S]=mask
        s.parts={}; left=s.mask.copy()
        def take(k,poly,exclude=None):
            nonlocal left
            m=s.poly(poly)&left
            if exclude is not None: m&=~exclude
            s.parts[k]=m; left=left&~m
        cl=s.poly(r['cloth']) if 'cloth' in r else None
        for k in('armL','armR','arm2L','arm2R','armN'):
            if k in r: take(k,r[k])
        for k in('halo','smoke'):
            if k in r: take(k,r[k])
        if 'head' in r: take('head',r['head'])
        for k in('legL','legR','leg'):
            if k in r: take(k,r[k],cl)
        # little leftovers just outside a limb outline belong to that limb, not to the torso
        if r['kind']!='npc':
            lb,n=ndi.label(left,np.ones((3,3))); ar=ndi.sum(left,lb,range(1,n+1)); tot=s.mask.sum()
            limbs=[k for k in('armL','armR','armN','arm2L','arm2R','head','legL','legR','leg','halo') if k in s.parts]
            for i,o in enumerate(ndi.find_objects(lb)):
                if ar[i]>tot*.035: continue
                o2=tuple(slice(max(0,q.start-10),q.stop+10) for q in o); c=lb[o2]==i+1; g=ndi.binary_dilation(c,np.ones((3,3)),6)
                hit=[(int((s.parts[k][o2]&g).sum()),k) for k in limbs]; best=max(hit) if hit else (0,None)
                if best[0]>0: s.parts[best[1]][o2]|=c; left[o2]&=~c
        s.parts['body']=left
        # body underlay: extend torso colours a little under limbs so moving them never opens a hole
        lim=np.zeros_like(left)
        for k in('armL','armR','armN','head','arm2L','arm2R','legL','legR','leg'):
            if k in s.parts: lim|=s.parts[k]
        dist,(iy,ix)=ndi.distance_transform_edt(~left,return_indices=True)
        reach=(6 if r['kind']=='side' else 3.2)*S*(s.h/90 if s.h>90 else 1)
        if r['kind']=='side': reach=40*S  # near arm lies fully over the torso
        near=lim&(dist<reach)
        for k in('leg','legL','legR'):
            if k in s.parts: near&=~s.parts[k]
        if r['kind']=='side' and 'head' in s.parts: near&=~(s.parts['head']&(dist>4*S))
        if r.get('staff'): near|=s.parts['armR']&(dist<5*S)&s.poly(P2(80,62,112,62,112,132,80,132))
        if 'head' in s.parts: near&=~(s.parts['head']&(np.arange(s.H*S)[:,None]<(r['pH'][1]+s.oy-3)*S))
        if r.get('wings'): near[:]=False
        s.under=near; s.uidx=s.idx.copy(); s.uidx[near]=s.idx[iy[near],ix[near]]
        # darker companion colour for under/far parts
        L=s.pal.L.copy(); L2=L.copy(); L2[:,0]*=.72; s.dark=np.array([((L-c)**2).sum(1).argmin() for c in L2],np.uint8)
        s.uidx[near]=s.dark[s.uidx[near]] if r['kind']!='side' else s.uidx[near]
        s.wave=s.poly(r['wave']) if 'wave' in r else None
    def poly(s,p):
        m=np.zeros(((s.H)*S,(s.W)*S),np.uint8); q=np.array([[(x+s.ox)*S,(y+s.oy)*S] for x,y in p],np.float32).round().astype(np.int32)
        cv2.fillPoly(m,[q],1); return m>0
    def M(s,piv,ang=0,dx=0,dy=0,sx=1,sy=1):
        t=math.radians(ang); px_,py_=(piv[0]+s.ox)*S,(piv[1]+s.oy)*S
        A=np.array([[math.cos(t)*sx,math.sin(t)*sy,0],[-math.sin(t)*sx,math.cos(t)*sy,0]],np.float64)
        A[0,2]=px_-A[0,0]*px_-A[0,1]*py_+dx*S; A[1,2]=py_-A[1,0]*px_-A[1,1]*py_+dy*S; return A
    def pt(s,A,p):
        x,y=(p[0]+s.ox+.5)*S,(p[1]+s.oy+.5)*S; return [(A[0]@[x,y,1])/S,(A[1]@[x,y,1])/S]
def P2(*a): return [(a[i],a[i+1]) for i in range(0,len(a),2)]
I0=np.array([[1,0,0],[0,1,0]],np.float64)
def compose(f,layers):
    """layers bottom->top: (mask, idx, matrix)"""
    I=np.zeros_like(f.idx); M=np.zeros_like(f.mask)
    for m,ix,A in layers:
        if A is None: mm,ii=m,ix
        else:
            if abs(A-I0).max()<1e-9: mm,ii=m,ix
            else:
                mm=cv2.warpAffine(m.astype(np.uint8),A,(m.shape[1],m.shape[0]),flags=cv2.INTER_NEAREST)>0
                ii=cv2.warpAffine(ix,A,(m.shape[1],m.shape[0]),flags=cv2.INTER_NEAREST)
        I=np.where(mm,ii,I); M|=mm
    return I,M
def rowwave(I,M,region,amp,ph,y0,y1,S=S,freq=2.2):
    """shift rows of region sideways by whole pixels: cloth sway"""
    I,M=I.copy(),M.copy(); rI,rM=I.copy(),M&region; M&=~region
    for y in range(y0*S,min(y1*S,I.shape[0]),S):
        k=(y/S-y0)/max(1,(y1-y0)); d=int(round(amp*k*math.sin(ph-k*freq)))*S
        a=slice(y,y+S); mr=np.roll(rM[a],d,1); ir=np.roll(rI[a],d,1); I[a]=np.where(mr,ir,I[a]); M[a]|=mr
    top=np.zeros_like(M); top[:y0*S]=True; M|=rM&top
    return I,M
def finish(f,I,M,dim=0,pal=None):
    out=down(I.astype(np.int32),M,S,f.pal,.45)
    if dim: out=dimmed(out,dim,f.r.get('glow'))
    return out
def dimmed(o,k,glow):
    a=o[...,3]>0; L=lab(o[...,:3]); C=np.sqrt((L[...,1:]**2).sum(2))
    if glow=='fire': g=(C>38)&(L[...,0]>42)
    elif glow=='cyan': g=(L[...,2]<-6)&(L[...,1]<-6)&(L[...,0]>55)
    else: g=(C>24)&(L[...,0]>70)&(L[...,2]>20)
    L[...,1:]*=1-.38*k; L[...,0]*=1-.14*k; gk={'fire':.5,'cyan':.35,'gold':.12}.get(glow,0)*k
    L[g,0]*=1-gk; L[g,1:]*=1-.2*k
    rgb=(np.clip(cv2.cvtColor(L.astype(np.float32),cv2.COLOR_LAB2RGB),0,1)*255).round().astype(np.uint8); o=o.copy(); o[a,:3]=rgb[a]; return o
# ------------------------------------------------------------- pose -> layers
def stepleg(f,kk,hip,by,dx,dy,hx=0):
    """front view: the leg goes from the hip (which sank by `by`) to a foot that stands dx,dy further"""
    n=f.h-hip; sy=(n+dy-by)/n; sh=(dx-hx)/n; top=(hip+f.oy)*S
    return np.array([[1,sh,hx*S-sh*top],[0,sy,top+by*S-sy*top]],np.float64)
def plant(f,drop,near,far,lift=(0,0)):
    """side view: hip `drop` lower, feet at these places before (+) or behind (-) him. Returns thigh and shin angles: the knee always bends forward."""
    r=f.r; a=r['knee']-r['hip']; b=f.h-r['knee']; out=[]
    for x,up in((near,lift[0]),(far,lift[1])):
        y=a+b-drop-up; q=min(a+b-.02,math.hypot(x,y)); at=math.degrees(math.atan2(x,y))
        k=math.degrees(math.acos(max(-1,min(1,(a*a+q*q-b*b)/(2*a*q))))); kn=180-math.degrees(math.acos(max(-1,min(1,(a*a+b*b-q*q)/(2*a*b)))))
        out.append((at+k,-kn,0))
    return dict(near=out[0],far=out[1],by=drop)
def pose(f,bx=0,by=0,hx=0,hy=0,ha=0,aL=0,aR=0,aN=0,a2=0,adL=0,adR=0,lL=0,lR=0,wave=None,sq=1.0,lean=0,near=None,far=None,halo=(0,0,0),hide=(),dim=0,armS=1.0,hipx=0,legx=(0,0),feet=(0,0),fold=1.0):
    """one frame. sq<1 folds everything below the hip (kneel). returns rgba, anchors"""
    r=f.r; p=f.parts; k=r['kind']; anc={}
    hip=r.get('hip',r.get('bottom',f.h)); drop=(f.h-hip)*(1-sq); by=by+round(drop)
    root=(f.w/2,hip)
    B=f.M(root,lean,bx+hipx,by,1,fold)
    def child(A): # A applied first, then body transform
        a=np.vstack([A,[0,0,1]]); b=np.vstack([B,[0,0,1]]); return (b@a)[:2]
    lay=[]
    def leg(kk,dy,dx=0):
        if kk in p: lay.append((p[kk],f.idx,f.M((0,f.h),0,dx,dy,1,sq)))
    if k=='front':
        for kk,dy,dx,ln in(('legL',-lL,legx[0],feet[0]),('legR',-lR,legx[1],feet[1])):      # a foot towards you is lower and the leg longer, from hip to foot
            if kk in p: lay.append((p[kk],f.idx,stepleg(f,kk,hip,by,dx,ln+dy,hipx*.8)) if legx!=(0,0) or feet!=(0,0) else (p[kk],f.idx,f.M((0,f.h),0,0,dy,1,sq)))
    if k=='side':
        piv=r['pLeg']; kn=r['knee']; d=r['dir']; lm=p['leg']; yy=np.zeros_like(lm); yy[:int((kn+1+f.oy)*S)]=True; y2=np.zeros_like(lm); y2[int((kn-.5+f.oy)*S):]=True
        dk=f.dark[f.idx]
        for which,ix in((far,dk),(near,f.idx)):
            if which is None:
                if ix is f.idx: lay.append((lm,ix,f.M((0,f.h),0,0,0,1,sq)))
                continue
            th,sh,ly=which; A=f.M(piv,th*d,hipx,by+ly); a3=np.vstack([A,[0,0,1]]); K=f.M((piv[0],kn),sh*d); 
            lay.append((lm&y2,ix,(a3@np.vstack([K,[0,0,1]]))[:2])); lay.append((lm&yy,ix,A))
    if 'halo' in p and 'halo' not in hide: lay.append((p['halo'],f.idx,child(f.M((f.w/2,12),halo[2],halo[0],halo[1]))))
    if r.get('wings'):
        for kk,pv,a in(('armL','pL',aL),('armR','pR',aR)): lay.append((p[kk],f.idx,child(f.M(r[pv],a,0,adL))))
    if r.get('staff'): pass
    bm=f.under|p['body']
    if sq<1 and k=='front':   # cloth and cape below the hip fold with the legs instead of sinking through the floor
        lo=np.zeros_like(bm); lo[int((hip+f.oy)*S):]=True
        lay.append((bm&lo,f.uidx,f.M((0,f.h),0,bx,0,1,sq))); lay.append((bm&~lo,f.uidx,B))
    else: lay.append((bm,f.uidx,B))
    if 'smoke' in p and 'smoke' not in hide: lay.append((p['smoke'],f.idx,child(f.M((55,17),0,halo[0],halo[1]))))
    H=None
    if 'head' in p: H=child(f.M(r['pH'],ha,hx,hy)); lay.append((p['head'],f.idx,H))
    for kk,pv,hd,a,ad in(('armL','pL','handL',aL,adL),('armR','pR','handR',aR,adR),('armN','pN','handN',aN,adL),('arm2L','p2L',None,a2,0),('arm2R','p2R',None,-a2,0)):
        if kk in p and not (r.get('wings') and kk in('armL','armR')):
            A=child(f.M(r[pv],a,0,ad,1,armS)); lay.append((p[kk],f.idx,A))
            if hd in r: anc[hd[-1]]=[round(v,1) for v in f.pt(A,r[hd])]+[round(a+lean,1)]; anc[hd[-1]+'s']=[round(v,1) for v in f.pt(A,r[pv])]+[0]
    I,M=compose(f,lay)
    if wave is not None:
        amp,ph=wave
        if k=='float': y0=int(r['bottom']+f.oy+by); I,M=rowwave(I,M,np.ones_like(M),amp,ph,y0-int(f.h*.15),f.oy+f.h+int(by)+1)
        elif f.wave is not None:
            ys=[q[1] for q in r['wave']]; I,M=rowwave(I,M,f.wave,amp,ph,int(min(ys)+f.oy),int(max(ys)+f.oy))
    if k=='front' and sq<1: M[(f.ground)*S:]=False
    return finish(f,I,M,dim),anc
def squash(img,f,top,ratio,ground=None):
    """vertical nearest squash of rows >= top (robes settling)"""
    H=img.shape[0]; ground=ground or f.ground; out=np.zeros_like(img); n=ground-top; m=max(1,int(round(n*ratio)))
    low=img[top:ground]; rows=(np.arange(m)+.5)/m*n; out[ground-m:ground]=low[rows.astype(int)]
    up=img[:top]; sh=ground-m-top; out[sh:sh+top]=np.where(up[...,3:]>0,up,out[sh:sh+top]); return out,sh
def anims(f):
    r=f.r; k=r['kind']; T=2*math.pi; A={}
    big=f.h>90; pl=f.n.startswith('player')
    if k in('front','side'):
        side=k=='side'; up=f.n.endswith('_up')
        A['idle']=[pose(f,by=b,hy=h,adL=a,adR=a,wave=(1.6,T*i/4)) for i,(b,h,a) in enumerate([(0,0,0),(0,1,0),(1,0,0),(1,-1,0)] if not pl else [(0,0,0),(0,0,1),(1,0,0),(1,0,-1)])]
        # the player keeps the weapon arm half raised, so a weapon is held and does not drag over the ground
        if pl: A['idle']=[pose(f,by=b,adL=a,adR=a,wave=(1.6,T*i/4),**({'aN':34*r['dir']} if side else {'aR':20} if up else {'aL':-20})) for i,(b,a) in enumerate([(0,0),(0,1),(1,0),(1,-1)])]
        if side:
            th=[26,14,-6,-24,-12,16]; sh=[-6,-10,-6,-18,-52,-42]; g=.62 if not pl else 1; w=[]
            for i in range(6):
                j=(i+3)%6; b=[1,0,0,1,0,0][i]
                w.append(pose(f,by=b,near=(th[i]*g,sh[i]*g,[0,0,0,0,-1,-1][i]),far=(th[j]*g,sh[j]*g,[0,0,0,0,-1,-1][j]),aN=(-th[i]*r['dir']*.8*g) if not pl else (34-th[i]*.3)*r['dir'],hx=0))
            A['walk']=w
        else:
            q=r['lift']; sw=1 if f.h>60 else 0; w=[]
            for i in range(6):
                w.append(pose(f,by=[1,0,0,1,0,0][i],bx=[0,sw,sw,0,-sw,-sw][i],lL=[0,q,q-1,0,0,0][i],lR=[0,0,0,0,q,q-1][i],aL=[4,8,4,-4,-6,-2][i]*(-1 if not pl else -.6)-(20 if pl and not up else 0),aR=[-4,-6,-2,4,8,4][i]*(1 if not pl else -.6)*-1+(20 if pl and up else 0),wave=(2.2,T*i/6)))
            A['walk']=w
        if pl:
            d=r.get('dir',1); rn=[]
            for i in range(8):   # sprint
                t=2*math.pi*i/8; q=math.sin(t); b=[1,2,0,-1,1,2,0,-1][i]
                if side:
                    f1=lambda u:(38*math.cos(u)+4,-62*max(0,-math.sin(u))-8,-2 if math.sin(u)<-.5 else 0)
                    n1,f2=f1(t),f1(t+math.pi); rn.append(pose(f,by=b,lean=-11*d,bx=1*d,near=n1,far=f2,aN=-n1[0]*1.25*d,ha=5*d,wave=None))
                else: rn.append(pose(f,by=b,bx=round(-q),lL=round(6*max(0,q)),lR=round(6*max(0,-q)),aL=(18+22*q)*(-1 if not up else -.7),aR=(18-22*q)*(1 if not up else .7),lean=-2*q,hy=1))
            A['run']=rn
            if side:
                A['attack']=[pose(f,aN=a*d,lean=l*d,bx=x*d,near=(t,s,0),far=(-t,-s*.3,0)) for a,l,x,t,s in[(150,6,-1,-8,-6),(100,-4,1,16,-6),(48,-8,2,22,-8),(25,-3,1,12,-4)]]
                A['cast']=[pose(f,aN=a*d,lean=l*d,bx=x*d) for a,l,x in[(-25,4,-1),(84,-4,1),(80,-2,0)]]
                # real blows: weight on the back foot, a step, the whole body over the front knee, hold, back. (hip down, near foot, far foot, hips, back bent, head, lifted feet)
                bl=lambda rows:[pose(f,aN=40*d,lean=-l*d,hipx=x*d,ha=h*d,**plant(f,dn,n_-x,f_-x,up)) for dn,n_,f_,x,l,h,up in rows]
                A['heavy']=bl(SIDE['heavy']); A['light']=bl(SIDE['light'])
                A['hurt']=[pose(f,aN=-30*d,lean=9*d,bx=-2*d,ha=6*d)]
                kn=[(70,-95,0),(75,-100,0)]
                A['down']=[pose(f,aN=20*d,lean=-6*d,by=2,near=(20,-34,0),far=(-10,-20,0)),pose(f,aN=22*d,lean=-10*d,by=7,ha=-6*d,near=(55,-75,0),far=(-5,-60,0)),pose(f,aN=16*d,lean=-12*d,by=9,ha=-14*d,hy=1,near=(72,-92,0),far=(-4,-78,0),dim=.5),pose(f,aN=16*d,lean=-12*d,by=10,ha=-16*d,hy=1,near=(72,-92,0),far=(-4,-78,0),dim=.5)]
            elif up:
                A['attack']=[pose(f,aR=a,lean=l,bx=x,by=y) for a,l,x,y in[(95,-4,0,1),(140,0,0,0),(172,3,0,-1),(60,2,0,0)]]
                A['cast']=[pose(f,aL=a,by=y) for a,y in[(-30,1),(-168,-1),(-160,0)]]
                bl=lambda rows:[pose(f,aL=-10,aR=10,by=dn,hipx=x,lean=l,fold=fo,hy=h,ha=-l*.6,legx=lx,feet=ft) for dn,x,l,fo,h,lx,ft in rows]
                A['heavy']=bl([(1,2,-7,1,0,(-2,3),(-2,1)),(3,3,-12,1,1,(-3,4),(-2,1)),(0,0,-3,1.04,0,(-2,3),(-3,1)),(3,-1,6,.9,2,(-3,4),(-4,2)),(4,-1,8,.86,3,(-3,4),(-4,2)),(2,0,3,.95,1,(-2,3),(-2,1))])
                A['light']=bl([(1,1,-4,1,0,(-1,2),(-1,1)),(2,2,-8,1,0,(-2,3),(-1,1)),(0,0,-1,1,0,(-1,2),(-2,1)),(2,-1,4,.95,1,(-2,3),(-3,1)),(2,-1,6,.92,1,(-2,3),(-3,1)),(1,0,2,1,0,(-1,1),(-1,0))])
                A['hurt']=[pose(f,aL=-28,aR=28,by=2,lean=5,ha=6)]
                A['down']=[pose(f,by=2,sq=.85,hy=1),pose(f,sq=.6,hy=2,aL=-5,aR=5),pose(f,sq=.45,hy=3,aL=-8,aR=8,dim=.5),pose(f,sq=.45,hy=4,by=1,aL=-8,aR=8,dim=.5)]
            else:
                A['attack']=[pose(f,aL=a,lean=l,bx=x,by=y) for a,l,x,y in[(-105,5,0,0),(-55,2,0,1),(28,-4,1,2),(16,-2,0,1)]]
                A['cast']=[pose(f,aR=a,by=y) for a,y in[(30,1),(-22,2),(-18,1)]]
                bl=lambda rows:[pose(f,aL=-10,aR=10,by=dn,hipx=x,lean=l,fold=fo,hy=h,ha=-l*.6,legx=lx,feet=ft) for dn,x,l,fo,h,lx,ft in rows]
                A['heavy']=bl([(1,-2,7,1,0,(-3,2),(-1,1)),(3,-3,12,1,1,(-4,3),(-2,1)),(0,0,3,1.04,0,(-3,2),(-1,2)),(3,1,-6,.9,2,(-4,3),(-3,2)),(5,1,-8,.86,3,(-4,3),(-3,2)),(2,0,-3,.95,1,(-3,2),(-1,1))])
                A['light']=bl([(1,-1,4,1,0,(-2,1),(0,1)),(2,-2,8,1,0,(-3,2),(-1,1)),(0,0,1,1,0,(-2,1),(0,1)),(2,1,-4,.95,1,(-3,2),(-2,2)),(3,1,-6,.92,1,(-3,2),(-2,2)),(1,0,-2,1,0,(-1,1),(0,0))])
                A['hurt']=[pose(f,aL=-32,aR=32,by=1,lean=-6,ha=-8)]
                A['down']=[pose(f,by=2,sq=.85,hy=1),pose(f,sq=.6,hy=2,aL=6,aR=-6,ha=4),pose(f,sq=.45,hy=3,aL=10,aR=-10,ha=8,dim=.5),pose(f,sq=.45,hy=4,by=1,aL=10,aR=-10,ha=8,dim=.5)]
            return A
        if side:
            A['attack']=[pose(f,aN=a,lean=l,bx=x,by=y,near=n_,far=fa) for a,l,x,y,n_,fa in[(70,3,-1,0,None,None),(150,6,-2,0,(-6,-4,0),(8,-4,0)),(62,-7,4,2,(16,-6,0),(-14,-6,0)),(48,-8,4,3,(16,-6,0),(-14,-6,0)),(18,-2,1,1,None,None)]]
            A['hurt']=[pose(f,aN=-22,lean=7,bx=-2,ha=6)]
        else:
            if r.get('staff'): at=[(-20,0,0,-2,0),(-60,0,0,-5,2),(24,0,2,4,-3),(20,0,2,4,-3),(6,0,0,1,0)]; mv=lambda a,b,x,y,l:pose(f,aL=a,adR=y*1.0 if y<0 else y*.5,bx=x,by=max(0,y//2),lean=l,wave=(2.5,x))
            else: at=[(-60,40,0,0,0),(-125,100,0,-1,0),(22,-16,0,4,0),(18,-14,0,4,0),(6,-4,0,1,0)]; mv=lambda a,b,x,y,l:pose(f,aL=a,aR=b,bx=x,by=y,hy=1 if y>2 else 0,wave=(2.5,y))
            A['attack']=[mv(*q) for q in at]
            A['hurt']=[pose(f,aL=-20,aR=20 if not r.get('staff') else 0,lean=4,ha=7,bx=-2,by=1)]
        # incapacitated: legs fold, head sinks, light goes out - still breathing
        arm_b=max((y for kk in('armL','armR','armN') if kk in r and not(kk=='armR' and r.get('staff')) for x,y in r[kk]),default=0); py=(r.get('pL') or r.get('pN'))[1]
        def kn(sq,hy,ha,dim,br=0):
            dr=(f.h-r['hip'])*(1-sq); aS=min(1,(f.h-dr-br-py)/max(1,arm_b-py)); d=1
            if side: return pose(f,sq=sq,by=br,hy=hy,ha=-ha,aN=4,armS=aS,lean=-5*(1-sq)*2,dim=dim)
            return pose(f,sq=sq,by=br,hy=hy,ha=ha,aL=5,aR=-5 if not r.get('staff') else 0,armS=aS if not r.get('staff') else 1,dim=dim)
        hh=max(2,round(f.h*.045)); A['down']=[kn(.85,1,3,.2),kn(.62,hh//2+1,6,.6),kn(.42,hh,10,1),kn(.42,hh+1,11,1,1)]
    elif k=='float':
        W=r.get('wings'); amp=2.4 if f.h>70 else 1.8; hv=[0,-1,-2,-1] if r['hover'] or r.get('glide') is None else [0,0,1,1]
        fl=[0,3,5,2] if W else [0,1,2,1]
        A['idle']=[pose(f,by=hv[i],aL=-fl[i],aR=fl[i],adL=0,adR=0,halo=(0,[0,0,1,1][i],0),wave=(amp,T*i/4)) for i in range(4)]
        A['walk']=[pose(f,by=[0,-1,-2,-2,-1,0][i],lean=-3,aL=-[0,4,8,5,2,0][i] if W else -4,aR=[0,4,8,5,2,0][i] if W else 4,wave=(amp*1.3,T*i/6)) for i in range(6)]
        s=22 if W else 55
        A['attack']=[pose(f,by=y,aL=-s*a,aR=s*a,a2=-30*a,lean=l,hy=0,wave=(amp*1.4,i)) for i,(y,a,l) in enumerate([(-1,.5,0),(-3,1,3),(2,-.25,-5),(2,-.2,-4),(0,0,0)])]
        A['hurt']=[pose(f,by=1,lean=6,ha=6,aL=-8,aR=8,halo=(1,1,6),wave=(amp,2))]
        gr=f.r['hover']; ims=[]
        b=int(r['bottom'])
        for i,(q,dm,ha,hy,hl,br) in enumerate([(.8,.2,4,1,(0,3,4),0),(.55,.6,8,2,(3,8,12),0),(.36,1,12,3,(6,16,24),0),(.36,1,12,4,(6,16,24),1)]):
            core=f.h<60
            im,an=pose(f,by=0,ha=ha,hy=hy,aL=(14 if W else 6)*(i+1)/3*(1 if W else -1),aR=-(14 if W else 6)*(i+1)/3*(1 if W else -1),halo=(hl[0]*f.h/100,hl[1]*f.h/100,hl[2]),wave=(1,1.0),dim=dm)
            low=int(np.where(im[...,3].any(1))[0][-1])+1; t2=np.zeros_like(im); sh=f.ground-low; t2[sh:]=im[:f.H-sh] if sh>=0 else im
            t=f.oy+int(b*(.62 if core else .8))+sh; im2,_=squash(t2,f,t,q,f.ground)
            if br: # breathing: upper half sinks one pixel
                y=f.ground-int((f.ground-t)*q)-2; u=im2.copy(); u[1:y]=im2[:y-1]; im2=u
            ims.append((im2,{}))
        A['down']=ims
    elif k=='ball':
        body=f.poly(r['body'])&f.mask; fl=f.mask&~body; c=(16.5,41); 
        def b(sx,sy,dy,ph,flame=True,dim=0,ang=0,amp=2):
            lay=[]
            if flame:
                I,M=compose(f,[(fl,f.idx,f.M(c,0,0,dy))]); I,M=rowwave(I,M,np.ones_like(M),amp,ph,f.oy+16,f.oy-1 if False else f.oy+17); 
                lay.append((M,I,None))
            lay.append((body,f.idx,f.M(c,ang,0,dy,sx,sy))); I,M=compose(f,lay); return finish(f,I,M,dim),{}
        g=6 # body floats low; canvas ground is figure bottom
        A['idle']=[b(1,1,y,i) for i,y in enumerate([2,1,0,1])]
        A['walk']=[b(1.08,.92,6,0),b(.96,1.04,1,1),b(.94,1.06,-3,2),b(.96,1.04,-4,3),b(1,1,0,4),b(1.04,.96,4,5)]
        A['attack']=[b(1.14,.84,7,0),b(1.18,.78,8,1),b(.9,1.1,-2,2),b(.92,1.08,0,3),b(1.04,.96,5,4)]
        A['hurt']=[b(1.1,.88,3,1,ang=12)]
        A['down']=[b(1.05,.92,6,1,dim=.3),b(1.1,.82,8,2,flame=False,dim=.7),b(1.14,.72,9,0,flame=False,dim=1),b(1.16,.68,9,0,flame=False,dim=1)]
    elif k=='npc':
        spl=f.oy+r['split']
        def n(d):
            I,M=f.idx,f.mask; im=finish(f,I,M); o=im.copy()
            if d: o[1:spl]=im[:spl-1]
            return o,{}
        def hd(d,h):
            o,_=n(d); y=f.oy+16+d; q=o.copy()
            if h: q[1:y]=o[:y-1]
            return q,{}
        A['idle']=[hd(0,0),hd(0,1),hd(1,0),hd(1,0)]
        A['talk']=[hd(0,0),hd(0,1),hd(0,0),hd(1,0)]
    return A
def build(n,out):
    if R[n]['kind']=='pose': return n,0,0
    f=Fig(n); A=anims(f)
    if n in('final_boss_down','final_boss_right'):
        q=Fig('final_boss_pose'); im=finish(q,q.idx,q.mask); fx,fy=int(q.ox+q.w/2),q.ground; gx,gy=int(f.ox+f.w/2),f.ground
        def put(dy):
            o=np.zeros((f.H,f.W,4),np.uint8); ys,xs=np.where(im[...,3]>0); Y,X=ys-fy+gy+dy,xs-fx+gx; k=(Y>=0)&(Y<f.H)&(X>=0)&(X<f.W); o[Y[k],X[k]]=im[ys[k],xs[k]]; return o,{}
        A['attack']=[A['attack'][0],put(-1),put(0),put(1),A['attack'][4]]
    W,H=f.W,f.H; cols=max(len(v) for v in A.values()); sh=np.zeros((H*len(A),W*cols,4),np.uint8)
    meta=dict(w=W,h=H,foot=[f.ox+f.w/2,f.ground],size=[f.w,f.h],hover=f.r.get('hover',0),anims={})
    for j,(a,fr) in enumerate(A.items()):
        meta['anims'][a]=dict(row=j,n=len(fr),anchors=[x[1] for x in fr])
        for i,(im,_) in enumerate(fr): sh[j*H:(j+1)*H,i*W:(i+1)*W]=im
    Image.fromarray(sh).save(f'{out}/{n}.png'); json.dump(meta,open(f'{out}/{n}.json','w')); return n,W,H
if __name__=='__main__':
    import os; from multiprocessing import Pool
    out=sys.argv[1]; os.makedirs(out,exist_ok=True); names=sys.argv[2:] or list(R)
    with Pool(2) as p: 
        for r in p.starmap(build,[(n,out) for n in names]): print(*r,end=' | ')
