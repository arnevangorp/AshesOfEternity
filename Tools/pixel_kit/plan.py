"""A place planned on the tile grid. Stairs only exist where a cliff is, bridges only where water is, and both are cut exactly as
wide as the road. check() walks the road from the start to every goal and refuses props that stand on the road, in water or on a cliff."""
from place import *
from cave_kit import *; from lily_kit import ST
G_=S/T                                                                # reference pixels -> grid points
SST=ramp('4a4468','857da4','aaa2c0','cbc5d8','ece8f0')
def stair_pic(iw,h,c=SST,cheek=ROCK,seed=1):
    """stairs seen from the front, a low wall on both sides. iw = width of the steps, h = height of the cliff"""
    q=9; o=cv(iw+2*q+2,h+12); r=rnd(seed); x0=q+1; y0=2; n=max(3,round((h+4)/7)); hs=(h+4)/n
    for i in range(n):
        a,b=int(round(y0+i*hs)),int(round(y0+(i+1)*hs)); k=.0 if i<n*.5 else .12
        rect(o,x0,a,x0+iw,b,c[3]); rect(o,x0,a,x0+iw,a+1,c[4]); rect(o,x0,b-2,x0+iw,b,c[1]); rect(o,x0,b-1,x0+iw,b,c[0])
        for x in range(x0+r.randint(8,18),x0+iw-3,17): rect(o,x,a+1,x+1,b-2,c[2])
        rect(o,x0,a+1,x0+4,b-2,c[2]); rect(o,x0+iw-2,a+1,x0+iw,b-2,c[2])
        for _ in range(iw//18): x=x0+r.randint(3,iw-5); rect(o,x,a+1,x+r.randint(2,5),a+2,c[3])
    for x in(1,x0+iw):                                                 # walls beside it
        rect(o,x,y0-2,x+q,h+8,cheek[2]); rect(o,x,y0-2,x+2,h+8,cheek[4]); rect(o,x+2,y0-2,x+4,h+8,cheek[3]); rect(o,x+q-2,y0-2,x+q,h+8,cheek[1])
        for y in range(y0+7,h+2,9): rect(o,x,y,x+q,y+1,cheek[1]); rect(o,x,y+1,x+q-2,y+2,cheek[4])
        rect(o,x-1,h-2,x+q+1,h+11,cheek[2]); rect(o,x-1,h-2,x+1,h+11,cheek[3]); rect(o,x-1,h-4,x+q+1,h,cheek[4]); rect(o,x+q-1,h,x+q+1,h+11,cheek[1]); rect(o,x-1,h+10,x+q+1,h+11,cheek[0])
    return o
def bridge_h(L,dp,stone=False,seed=1):
    """bridge from left to right: deck as deep as the road, posts on the banks, the side hangs in the water. returns back+deck, front rail"""
    C=SST if stone else WOOD; r=rnd(seed); W=L+4; o=cv(W,dp+44); y0=16; x0=2; P=8 if stone else 6
    for x in range(x0+4,x0+L-3,1):
        if stone: rect(o,x,y0-7,x+1,y0,C[2]); rect(o,x,y0-9,x+1,y0-6,C[4]); rect(o,x,y0-1,x+1,y0,C[0]); (x%14==0) and rect(o,x,y0-6,x+1,y0,C[1])
        else: rect(o,x,y0-8,x+1,y0-6,C[4]); rect(o,x,y0-6,x+1,y0-5,C[1])
    x=x0; k=0
    while x<x0+L:                                                     # deck
        w=min(x0+L-x,7 if not stone else 14); c=(3,3,2,3,4)[r.randint(5)] if not stone else 3
        if stone:
            for j,y in enumerate(range(y0,y0+dp,10)): e=min(y0+dp,y+10); s_=(j%2)*7; rect(o,x,y,x+w,e,C[3 if r.rand()<.7 else 2]); rect(o,x,y,x+w,y+1,C[4]); rect(o,x,e-1,x+w,e,C[1]); rect(o,min(x+w-1,x+s_),y,min(x+w,x+s_+1),e,C[1])
        else: rect(o,x,y0,x+w,y0+dp,C[c]); rect(o,x,y0,x+1,y0+dp,C[min(4,c+1)]); rect(o,x+w-1,y0,x+w,y0+dp,C[1]); dot(o,x+3,y0+3,C[1]); dot(o,x+3,y0+dp-4,C[1]); dot(o,x+2+r.randint(3),y0+r.randint(8,max(9,dp-8)),C[max(0,c-1)])
        x+=w
    rect(o,x0,y0,x0+L,y0+3,mixc(C[2],C[1],.5)); b=y0+dp                # shadow under the back rail, then the side
    if stone:
        rect(o,x0,b,x0+L,b+20,C[2]); rect(o,x0,b,x0+L,b+2,C[4]); Y,X=grid(o); n=max(1,L//54); 
        for y in range(b+7,b+20,6): rect(o,x0,y,x0+L,y+1,C[1])
        for k in range(n): cx=x0+L*(k+.5)/n; a=L/n*.30; m=(np.abs((X-cx)/a)**2+np.abs((Y-b-21)/15.)**2<1); g=(np.abs((X-cx)/(a+5))**2+np.abs((Y-b-21)/20.)**2<1)&(Y>=b+2)&(Y<b+20); o[g]=(*C[3],255); o[g&((X+Y)%8<1)]=(*C[1],255); o[m&(Y>=b+4)]=0
    else:
        rect(o,x0,b,x0+L,b+5,C[1]); rect(o,x0,b,x0+L,b+1,C[2]); rect(o,x0,b+4,x0+L,b+5,C[0])
        for x in range(x0+L//4,x0+L-8,max(18,L//4)): logpost(o,x,b+5,b+17,6)
    f=cv(W,30); n=max(2,round(L/28)); 
    for x in range(x0+4,x0+L-3):
        if stone: rect(f,x,13,x+1,24,C[2]); rect(f,x,11,x+1,14,C[4]); rect(f,x,23,x+1,24,C[1]); (x%14==0) and rect(f,x,14,x+1,24,C[1])
        else: rect(f,x,12,x+1,14,C[4]); rect(f,x,14,x+1,15,C[1])
    for i in range(n+1):
        x=int(round(x0+(L-P)*i/n)); big=i in(0,n)
        for pic,y1 in((o,y0+3),(f,28)):
            hh=(20 if big else 13) if not stone else (18 if big else 0)
            if not hh: continue
            y=y1-hh; rect(pic,x,max(0,y),x+P,y1,C[2]); rect(pic,x,max(0,y),x+2,y1,C[3]); rect(pic,x+P-1,max(0,y),x+P,y1,C[1]); rect(pic,x-1 if big else x,max(0,y),x+P+(1 if big else 0),max(0,y)+3,C[4])
    return o,f
def bridge_v(w,L,seed=2):
    """bridge that goes away from us: planks across the road, a rail on both sides"""
    C=WOOD; r=rnd(seed); o=cv(w+16,L+30); x0=8; y0=12; y=y0
    while y<y0+L: e=min(y0+L,y+7); c=(3,3,2,3,4)[r.randint(5)]; rect(o,x0,y,x0+w,e,C[c]); rect(o,x0,y,x0+w,y+1,C[min(4,c+1)]); rect(o,x0,e-1,x0+w,e,C[1]); dot(o,x0+4,y+3,C[1]); dot(o,x0+w-5,y+3,C[1]); y+=7
    rect(o,x0,y0,x0+4,y0+L,C[1]); rect(o,x0,y0+L,x0+w,y0+L+4,C[1]); rect(o,x0,y0+L+3,x0+w,y0+L+4,C[0]); n=max(2,round(L/30))
    for x in(2,x0+w): rect(o,x+1,y0-6,x+5,y0+L-4,C[3]); rect(o,x+1,y0-6,x+2,y0+L-4,C[4]); rect(o,x+4,y0-6,x+5,y0+L-4,C[1]); [logpost(o,x,int(y0-10+(L-2)*i/n),int(y0+6+(L-2)*i/n+(4 if i==n else 0)),6) for i in range(n+1)]
    return o
class Plan(Place):
    def __init__(s,seed=1): super().__init__(seed); s.stairs=[]; s.bridges=[]; s.falls=[]; s.rep=[]; s.chk=[]
    def ground(s,path,water,keep,levels): s.Vw=at(water); s.Vp=at(path); s.Vk=at(keep); s.L=[[at(q[0]),q[1]] for q in levels]; s.mat=[q[2] if len(q)>2 else ('cliff','land') for q in levels]; s.pass_=np.zeros_like(s.Vw)
    def stair(s,x,y,lv,w=3,up=3,down=3,c=SST,cheek=ROCK):
        """stairs down the edge of level lv, near x,y (reference pixels)"""
        m,k=s.L[lv]; i0=int(round(x*G_-(w-1)/2)); ic=i0+w//2; js=[j for j in range(2,TH-k-3) if m[j,ic] and not m[j+1,ic]]; assert js,('no edge',x,y); j=min(js,key=lambda q:abs(q-y*G_)); a,b=max(0,i0-2),i0+w+2
        m[max(0,j-1):j+1,a:b]=True; m[j+1:j+k+4,a:b]=False; s.Vw[max(0,j-3):j+k+4,a:b]=False; s.Vp[j:j+k+2,max(0,i0-1):i0+w+1]=False; s.Vp[max(0,j-up+1):j+k+down+1,i0:i0+w]=True; s.Vk[max(0,j-up-1):j+k+down+2,max(0,i0-2):i0+w+2]=True
        s.stairs.append((i0,j,w,k,c,cheek,lv)); s.pass_[j:j+k+2,i0:i0+w]=True
    def hbridge(s,x,y,w=3,stone=False,reach=4):
        j0=int(round(y*G_-(w-1)/2)); i=int(round(x*G_)); row=s.Vw[j0+w//2]; i=min(np.where(row)[0],key=lambda q:abs(q-i)); a=b=i
        while row[a-1]: a-=1
        while row[b+1]: b+=1
        r=slice(j0-2,j0+w+2); s.Vw[r,a-reach:b+reach+1]=False; s.Vw[r,a:b+1]=True; s.Vp[j0-1:j0+w+1,a-2:b+3]=False; s.Vp[j0:j0+w,a-reach:b+reach+1]=True; s.Vk[r,a-reach:b+reach+1]=True; s.bridges.append(('h',a,b,j0,w,stone)); s.pass_[j0:j0+w,a-1:b+2]=True
    def vbridge(s,x,y,w=3,reach=3):
        i0=int(round(x*G_-(w-1)/2)); j=int(round(y*G_)); col=s.Vw[:,i0+w//2]; j=min(np.where(col)[0],key=lambda q:abs(q-j)); a=b=j
        while col[a-1]: a-=1
        while col[b+1]: b+=1
        c=slice(i0-2,i0+w+2); s.Vw[a-1:a,c]=False; s.Vw[b+1:b+2,c]=False; s.Vw[a:b+1,c]=True; s.Vp[a-1:b+2,i0-1:i0+w+1]=False; s.Vp[a-reach:b+reach+1,i0:i0+w]=True; s.Vk[a-reach:b+reach+1,c]=True; s.bridges.append(('v',a,b,i0,w,False)); s.pass_[a-1:b+2,i0:i0+w]=True
    def fall(s,x,y,lv,wd=None):
        """the river drops down the edge of level lv: straight channel, rock on both sides"""
        m,k=s.L[lv]; j=int(round(y*G_)); row=s.Vw[j]; i=int(round(x*G_)); i=min(np.where(row)[0],key=lambda q:abs(q-i)); a=b=i
        while row[a-1]: a-=1
        while row[b+1]: b+=1
        s.Vw[j-1:j+k+1,a-3:b+4]=False; s.Vw[max(0,j-5):j+k+6,a:b+1]=True; m[max(0,j-3):j+1,a-3:b+4]=True; m[j+1:j+k+3,a-3:b+4]=False; s.falls.append((a,b,j,k))
    def paint(s,road=None,sand=None):
        Vw=s.Vw; D=[]; top=np.zeros(Vw.shape,int); face=np.zeros_like(Vw); s.tiles('land',np.ones_like(Vw)); s.tiles('water',Vw)
        for n,(m,k) in enumerate(s.L):
            g=m&~Vw; d=drop(m,k,Vw); d[Vw]=0; f=d>0; s.tiles(s.mat[n][0],f|(g&ndi.binary_dilation(f,K8)),rows_of(d),6); s.tiles(s.mat[n][1],g); face=(face|f)&~g; top[g]=n+1; top[f]=0
        s.top_=top; s.face=face; s.Vk&=~face&~Vw; st=np.zeros_like(Vw)
        for i0,j,w,k,*_ in s.stairs: st[j+1:j+k+1,i0:i0+w]=True
        s.Vp&=~Vw&~(face&~st); s.tiles('woods',s.deepwood(~s.Vk&~Vw&~face)&~getattr(s,'nowood',np.zeros_like(Vw))); getattr(s,'under_road',lambda:0)(); s.tiles('path',s.Vp|st,None,8,road)
        s.walk,s.wet,s.facef,s.pathf=full(s.Vk|st),full(Vw),full(face&~st),full(s.Vp|st); s.zones=np.zeros((Hh,W),bool)
        for i0,j,w,k,c,ch,_ in s.stairs: p=stair_pic(w*16,k*16,c,ch,i0+j); x,y=(i0+(w-1)/2)*16,j*16+8; s.dec.append((p,x-p.shape[1]/2,y-3)); s.rec.append(('dec','stair',p,x-p.shape[1]/2,y-3)); s.block(x-w*8-10,y-16,x+w*8+10,y+k*16+24)
        for t,a,b,q,w,stone in s.bridges:
            if t=='h': L=(b-a+1)*16+28; o,f=bridge_h(L,w*16-2,stone); x,y=a*16-8-14-2,q*16-8+1; s.dec.append((o,x,y-16)); s.shade(x,y+w*16+2,L,9,s.wet); s.rec.append(('dec','deck',o,x,y-16)); s.rec.append(('rail',f,x+o.shape[1]/2,y+w*16+4,y+w*16+8)); s.props.append((y+w*16+8,x+o.shape[1]/2,y+w*16+4,f,0)); s.block(x-22,y-18,x+L+26,y+w*16+20)
            else: L=(b-a+1)*16+26; o=bridge_v(w*16-2,L); x,y=q*16-8+1,a*16-8-13; s.shade(x+w*16+4,y+8,8,L-14,s.wet); s.dec.append((o,x-8,y-12)); s.rec.append(('dec','deck',o,x-8,y-12)); s.block(x-12,y-26,x+w*16+12,y+L+24)
        for a,b,j,k in s.falls: w=(b-a+1)*16-4; p=cascade(w,(k*16-6,),a+j,0,12); x=(a+b)/2*16; s.dec.append((p,x-p.shape[1]/2,j*16+6)); s.rec.append(('fall',[cascade(w,(k*16-6,),a+j,f,12) for f in range(6)],x-p.shape[1]/2,j*16+6)); s.block(x-w/2-12,j*16,x+w/2+12,j*16+k*16+12)
    def deepwood(s,v):
        """dark forest floor only where the wood is really deep, no black holes in small groves"""
        e=ndi.binary_erosion(v,K8,iterations=2,border_value=1); l,n=ndi.label(e); c=np.bincount(l.ravel()); return ndi.binary_dilation(e&(c[l]>24),K8)&ndi.binary_erosion(v,K8,border_value=1)
    def shade(s,x,y,w,h,where): 
        x,y,w,h=int(x),int(y),int(w),int(h); s.rec.append(('shade',x,y,where[y:y+h,x:x+w].copy())); t=s.o[y:y+h,x:x+w]; m=where[y:y+h,x:x+w]; t[m,:3]=(t[m,:3]*.62).astype(np.uint8)
    def block(s,a,b,c,d): s.zones[max(0,int(b)):int(d),max(0,int(a)):int(c)]=True
    def free(s,X,Y,w,road=True,water=False,h=0):
        a,b,c,d=int(max(0,X-w/2)),int(min(W-1,X+w/2)),int(max(0,Y-7)),int(min(Hh-1,Y)); 
        if c>=d or a>=b: return True
        z=s.zones[max(0,int(Y-h*.8)):d,a:b].any() if h else s.zones[c:d,a:b].any()
        return not(z or s.facef[c:d,a:b].any() or (not water and s.wet[c:d,a:b].any()) or (road and s.pathf[c:d,a:b].mean()>.06))
    def P(s,n,x,y,flip=0,sh=.9,road=True,water=False,**k):
        """put a solid thing, but only where it can stand; what does not fit is reported"""
        o=s.get(n) if isinstance(n,str) else n; h,w=o.shape[:2]; X,Y=x*SN,y*SN
        if not s.free(X,Y,w*.74,road,water,h): s.rep.append((n if isinstance(n,str) else 'pic',x,y,'road' if s.pathf[int(min(Hh-1,Y-3)),max(0,int(X-w*.37)):int(X+w*.37)].any() else 'cliff/water/stairs'))
        for m,a,b,w2 in s.chk:
            if abs(X-a)<(w+w2)*.34 and abs(Y-b)<9: s.rep.append((n,x,y,'hits '+str(m)))
        s.chk.append((n,X,Y,w)); s.put(n,x,y,flip,sh,**k)
    def rocks(s,line,seed,step=26,big=.5):
        q=rnd(seed); p=smooth(line); L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
        for d in np.arange(0,L[-1],step):
            x,y=np.interp(d,L,p[:,0])+q.randint(-4,5),np.interp(d,L,p[:,1])+q.randint(-3,4); 
            if q.rand()<.28: continue
            n=['rock_small','rock_c','rock_d','rock_a','rock_b','rock_big','rock_tall'][q.randint(5 if q.rand()>big*.5 else 7)]
            for n in(n,'rock_c','rock_small'):
                o=s.get(n); X,Y=x*SN,y*SN
                if s.free(X,Y,o.shape[1]*.9,h=o.shape[0]) and not any(abs(X-a)<(o.shape[1]+w)*.40 and -h*.55<Y-b<o.shape[0]*.55 for a,b,w,h in s.occ): s.put(n,x,y,q.randint(2),.8); break
    def pale(s,line,seed=1,h=30,gap=0):
        n0=len(s.props); m0=len(s.occ); super().pale(line,seed,h); s.props[n0:]=[a for a in s.props[n0:] if s.free(a[1],a[0],8,h=h)]; key={id(v):k for k,v in s.pic.items() if v is not None}; s.rec+=[('log',key[id(a[3])],a[1],a[0]) for a in s.props[n0:]]; s.rec.append(('fence',[(a[1],a[0]) for a in s.props[n0:]]))
    def goals(s,start,pts):
        """walk the road from the start; every goal must be reachable over road, stairs and bridges"""
        from collections import deque
        st=np.zeros_like(s.Vw)
        for i0,j,w,k,*_ in s.stairs: st[j:j+k+2,i0:i0+w]=True
        br=s.pass_&~st; ok=(s.Vp|st|br|(getattr(s,'Ve',np.zeros_like(st))&~s.Vw&~s.face)); g=lambda p:(int(round(p[1]*G_)),int(round(p[0]*G_))); near=lambda p:min(zip(*np.where(ok)),key=lambda q:(q[0]-g(p)[0])**2+(q[1]-g(p)[1])**2); a=near(start); seen={a}; Q=deque([a])
        while Q:
            j,i=Q.popleft()
            for dj,di in((0,1),(0,-1),(1,0),(-1,0)):
                n=(j+dj,i+di)
                if n in seen or not(0<=n[0]<=TH and 0<=n[1]<=TW) or not ok[n]: continue
                if s.top_[n]!=s.top_[j,i] and not(st[n] and st[j,i]) and not(br[n] or br[j,i]): continue
                seen.add(n); Q.append(n)
        for p in pts: n=near(p); print('  goal',p,'OK' if n in seen and abs(n[0]-g(p)[0])+abs(n[1]-g(p)[1])<4 else 'NOT REACHED')
    def verify(s):
        """second look at every pair of stairs and every fall: do they join two levels, is there cliff beside them, is the water below and above as wide as the fall"""
        bad=[]
        for n,(i0,j,w,k,_,_,lv) in enumerate(s.stairs):
            m=s.L[lv][0]; top=s.top_[j-1,i0:i0+w]; low=s.top_[min(TH,j+k+2),i0:i0+w]; e=[]
            if not(top>low.max()).all() : e.append(f'does not go from high to low {top} {low}')
            if s.Vw[max(0,j-3):j+k+4,i0-1:i0+w+1].any(): e.append('water in the way')
            ok=s.Vp|getattr(s,'floorway',np.zeros_like(s.Vp))
            if not ok[j-1,i0:i0+w].all() or not ok[min(TH,j+k+2),i0:i0+w].all(): e.append('no road at one end')
            if not(s.face[j+1:j+k+1,i0-2].all() and s.face[j+1:j+k+1,i0+w+1].all()): e.append('no cliff beside it')
            print(f'  stairs {n+1} at',(round((i0+w/2)/G_),round((j+k/2)/G_)),'steps',k,'OK' if not e else 'BAD: '+'; '.join(e)); bad+=e
        for n,(a,b,j,k) in enumerate(s.falls):
            e=[]; w=b-a+1; up=s.Vw[max(0,j-4)]; l,r=a,b
            while l>0 and up[l-1]: l-=1
            while r<TW and up[r+1]: r+=1
            if w<3: e.append('only a trickle')
            if (a-l)+(r-b)>2 and j>4: e.append(f'river above is {r-l+1} wide')
            if not s.Vw[max(0,j-4):j,a:b+1].all(): e.append('no river above it')
            if not s.Vw[j+k+1:j+k+4,a:b+1].all(): e.append('no water where it lands')
            if s.Vw[j:j+k,a-1].any() or s.Vw[j:j+k,b+1].any(): e.append('water beside the fall')
            if not(s.face[j+1:j+k,a-2].all() and s.face[j+1:j+k,b+2].all()): e.append('no cliff beside it')
            print(f'  fall {n+1} at',(round((a+w/2)/G_),round((j+k/2)/G_)),'wide',w,'high',k,'OK' if not e else 'BAD: '+'; '.join(e)); bad+=e
        return bad
    def report(s): [print('  bad place:',*r) for r in s.rep]
