"""The Unclaimed as a body that moves. The approved picture (unclaimed_cut.py) in parts: body with the faces, boat, lantern, hood, two arms, three small hands. Arms and hood are read again from the owner's drawing
for every angle, so they stay sharp; the body bends row by row; the boat is laid again from its boards. All points are those of the approved picture (176x128, ground at 118)."""
import numpy as np,math,cv2,functools; import unclaimed_cut as U; from unclaimed_cut import ROBE,DARK,LINEN,BONE,WOOD,VIO,curve
from PIL import Image
W,H=256,186; TX_,TY_=38,56; OX,OY=TX_+78,TY_+118; GY=118
import unclaimed_folk as UF
@functools.lru_cache(64)
def src(n,poly,ramp_lo=None,ramp_hi=None):
    a,m=U.sheet(n); pm=np.zeros(m.shape,np.uint8); cv2.fillPoly(pm,[np.array(poly,np.int32)],1); k=pm&m; inv=(pm&(1-m)).astype(np.uint8); c,l,s,_=cv2.connectedComponentsWithStats(inv,connectivity=4); edge=set(np.unique(l[(cv2.erode(pm,np.ones((3,3),np.uint8))==0)&(inv>0)]))
    for i in range(1,c):
        if i not in edge or s[i,4]<260: k[l==i]=1
    L=a.astype(float)@np.array([.30,.55,.15]); v=L[k>0]; ys,xs=np.where(k); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; g=(a[...,1].astype(float)+a[...,2])/2-a[...,0]
    return L[y0:y1,x0:x1].astype(np.float32),k[y0:y1,x0:x1],g[y0:y1,x0:x1].astype(np.float32),x0,y0,np.percentile(v,4) if ramp_lo is None else ramp_lo,np.percentile(v,97) if ramp_hi is None else ramp_hi
def piece(o,n,poly,at,to,p=4.5,rot=0.,flip=False,ramp=ROBE,lo=None,hi=None,sx=1.,glow=True,dark=0.):
    """like unclaimed_cut.piece, only the part of the sheet that it touches; to = point of the approved picture"""
    L,k,G,x0,y0,lo_,hi_=src(n,tuple(map(tuple,poly)),lo,hi); h,w=k.shape; to=(to[0]+TX_,to[1]+TY_); t=math.radians(rot); c,s=math.cos(t),math.sin(t); f=-1 if flip else 1; Q=[]
    for X,Y in((x0,y0),(x0+w,y0),(x0+w,y0+h),(x0,y0+h)): a,b=(X-at[0])/p*sx*f,(Y-at[1])/p; Q.append((a*c-b*s+to[0],a*s+b*c+to[1]))
    Q=np.array(Q); X0,Y0=np.floor(Q.min(0)).astype(int)-1; X1,Y1=np.ceil(Q.max(0)).astype(int)+2; X0,Y0,X1,Y1=max(0,X0),max(0,Y0),min(W,X1),min(H,Y1)
    if X1<=X0 or Y1<=Y0: return
    y,x=np.mgrid[Y0:Y1,X0:X1].astype(np.float32); q=4; V=[];K=[];S=[]
    for v in(np.arange(q)+.5)/q-.5:
        for u in(np.arange(q)+.5)/q-.5: A,B=x+u-to[0],y+v-to[1]; A,B=A*c+B*s,-A*s+B*c; A=A/sx*f; i,j=np.round(at[0]+A*p-x0).astype(int),np.round(at[1]+B*p-y0).astype(int); ok=(i>=0)&(i<w)&(j>=0)&(j<h); i,j=i*ok,j*ok; V.append(L[j,i]); K.append((k[j,i]>0)&ok); S.append(G[j,i])
    V,K,S=np.array(V),np.array(K),np.array(S); on=K.mean(0)>=.5; V=np.where(K,V,np.nan); 
    if not on.any(): return
    m=np.nanmedian(V[:,on],0); g=np.clip((m-lo_)/(hi_-lo_),0,1)-dark; i=np.clip(g*len(ramp),0,len(ramp)-1).astype(int); r=ramp[i].astype(np.uint8)
    if glow: q_=np.nanmedian(np.where(K,S,np.nan)[:,on],0); e=(q_>62)&(m>105); r[e]=VIO[np.clip(((m[e]-105)/45).astype(int),0,2)]
    z=o[Y0:Y1,X0:X1]; z[on]=np.concatenate([r,np.full((len(r),1),255,np.uint8)],1)
@functools.lru_cache(2)
def body(awake):
    """what does not change: gown, legs, cloak, linen and the faces. The small hands move on their own"""
    P={**U.REST,'awake':awake}; keep={k:getattr(U,k) for k in('limb','hull','stroke','lantern','bandage')}; none=lambda *a,**k:(np.zeros((40,2)),np.zeros((40,2)),None); op=U.piece
    def only(o,n,poly,*a,**k): return None if poly in(U.HOOD,U.HAND1,U.HAND2) or (poly is U.TOP and k.get('rot')==16) else op(o,n,poly,*a,**k)
    try:
        for k in keep: setattr(U,k,none)
        U.piece=only; EY,U.EYES=getattr(U,'EYES',True),False; return U.picture(P)
    finally:
        for k,v in keep.items(): setattr(U,k,v)
        U.piece=op; U.EYES=EY
R0=dict(nE=(123,74),nH=(131,119),fE=(146,64),fH=(156,113),lean=0.,sq=1.,by=0.,boat=0.,lift=0.,lamp=0.,drop=0.,hx=0.,hy=0.,tilt=8.,mouth=0.,eyes=1.,sink=0.,ph=0.,clip=0.,hold=0.)
NS,FS=(95,58),(116,50)
def warp(P,x,y): h=118-y; return x+P['lean']*max(0.,h/100)**1.3*(1 if h>0 else 0),118-h*P['sq']+P['by']
def polar(P):
    """arms as angles and lengths"""
    q={}
    for s,S0 in(('n',NS),('f',FS)): a=warp(P,*S0); e,h=P[s+'E'],P[s+'H']; q[s]=(math.atan2(e[1]-a[1],e[0]-a[0]),math.hypot(e[0]-a[0],e[1]-a[1]),math.atan2(h[1]-e[1],h[0]-e[0]),math.hypot(h[0]-e[0],h[1]-e[1]))
    return q
N1,N2=np.random.RandomState(4).rand(64,64)-.5,np.random.RandomState(9).rand(64,64)-.5
def nuv(T,u,v): return cv2.remap(T.astype(np.float32),(u%64).astype(np.float32),(v%64).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
OUT=[(9,88),(10,64),(20,42),(38,25),(62,15),(88,12),(110,13),(126,8),(140,2)]; INN=[(28,86),(31,67),(40,51),(54,40),(71,33),(90,31),(108,29),(124,19),(140,5)]
def hull(o,A,E,n=4,seed=5,gone=((3,1),(3,2))):
    k=len(A); Z=3; N=44; U_=np.full((H*Z,W*Z),-1,np.float32); V=U_.copy(); T=np.array((TX_,TY_))
    for i in range(k-1):
        for j in range(N):
            v0,v1=j/N,(j+1.3)/N; q=((np.array([A[i]+(E[i]-A[i])*v0,A[i+1]+(E[i+1]-A[i+1])*v0,A[i+1]+(E[i+1]-A[i+1])*v1,A[i]+(E[i]-A[i])*v1])+T)*Z).astype(np.int32); cv2.fillConvexPoly(U_,q,(i+.5)/k); cv2.fillConvexPoly(V,q,j/N)
    u,v=U_[Z//2::Z,Z//2::Z],V[Z//2::Z,Z//2::Z]; on=v>=0; Y,X=np.where(on); u,v=u[on],v[on]
    th=np.hypot(*(E-A).T); nn=np.interp(u,np.arange(k)/k,np.where(th>15,n,np.where(th>9,n-1,np.where(th>5,2,1)))).round(); b=np.clip((v*nn).astype(int),0,n-1); f=v*nn-b; hard=nn>1; r=np.random.RandomState(seed); cuts=np.sort(r.uniform(.08,.95,(n,4)),1); s=(u[:,None]>cuts[b]).sum(1); d=np.abs(u[:,None]-cuts[b]).min(1); tone=r.normal(0,.55,(n,5))[b,s]; g=np.random.RandomState(seed+1).rand(27,n*3+3); gr=g[(u*25).astype(int),(v*n*3).astype(int)]
    n1=nuv(N1,u[None]*18,v[None]*3+2)[0]; q=3.9-2.2*v+tone+np.where(gr>.80,-.9,0)+np.where(gr<.10,.6,0)+np.where(f<.22,.9,0)-np.where((f>.72)&hard,2.,0)-np.where(d<.008,1.6,0)+n1*1.3
    miss=np.zeros(len(u),bool)
    for bb,ss in gone: miss|=(b==bb)&(s==ss)
    q=np.where(miss&(u>.2)&(u<.7),.4+(np.floor(u*46)%5==0)*1.4,q); end=(b==n-1)&(nuv(N2,u[None]*44,v[None]*0+7)[0]>.30); i=np.clip(np.round(q),0,len(WOOD)-1).astype(int); o[Y[~end],X[~end],:3]=WOOD[i[~end]]; o[Y[~end],X[~end],3]=255
def stroke(o,p,w0,w1,ramp,b=2.6,seed=1):
    q=curve(p) if len(p)>2 else np.array([np.array(p[0],float)+(np.array(p[1],float)-p[0])*t for t in np.linspace(0,1,24)]); q=q+(TX_,TY_); d=np.gradient(q,axis=0); d/=np.maximum(np.hypot(*d.T)[:,None],1e-6); no=np.stack([-d[:,1],d[:,0]],1); no*=np.where(no[:,1:]>0,1,-1); w=np.linspace(w0,w1,len(q)); m_=int(max(w0,w1))+2; X0,Y0=np.maximum(0,np.floor(q.min(0)).astype(int)-m_); X1,Y1=np.minimum((W,H),np.ceil(q.max(0)).astype(int)+m_)
    if X1<=X0 or Y1<=Y0: return
    Y,X=np.mgrid[Y0:Y1,X0:X1]; D=np.hypot(X[...,None]-q[:,0],Y[...,None]-q[:,1]); i=D.argmin(-1); m=D.min(-1)<w[i]/2; side=((X-q[i,0])*no[i,0]+(Y-q[i,1])*no[i,1])/(w[i]/2); g=np.random.RandomState(seed).rand(len(q)//3+2)[i//3]-.5; t=np.clip(np.round(b-side*1.4+g*1.6),0,len(ramp)-1).astype(int); z=o[Y0:Y1,X0:X1]; z[m,:3]=ramp[t][m]; z[m,3]=255
def bandage(o,a,b,t,w,ramp,seed,hang):
    a,b=np.array(a,float),np.array(b,float); L=np.hypot(*(b-a)); d=(b-a)/max(L,1e-6); n=np.array([-d[1],d[0]]); n=n if n[0]>0 or (abs(n[0])<1e-6 and n[1]<0) else -n; c=a+(b-a)*t; stroke(o,[tuple(c-n*w/2+d*1.6),tuple(c+d*.4),tuple(c+n*w/2-d*1.4)],3.2,3.2,ramp,3.2,seed); low=c-n*w/2+d*1.6 if (n[1]<=0.3) else c+n*w/2-d*1.4; stroke(o,[tuple(low),(low[0]-1.4+hang*.5,low[1]+4),(low[0]-1+hang,low[1]+8+seed%3)],2.4,1.,ramp,2.6,seed+1)
def limb(o,poly,top,length,a,b,ramp,wide,dark=0.,over=0.):
    dx,dy=b[0]-a[0],b[1]-a[1]; L=max(6.,math.hypot(dx,dy)); p=length/(L*(1+over)); piece(o,'b',poly,top,a,p,math.degrees(math.atan2(-dx,dy)),False,ramp,sx=wide*p/4.7,dark=dark)
def rot(p,c,a): t=math.radians(a); x,y=p[0]-c[0],p[1]-c[1]; return c[0]+x*math.cos(t)-y*math.sin(t),c[1]+x*math.sin(t)+y*math.cos(t)
def boat_pts(P,L):
    c=warp(P,66,42); return [rot((lambda q:(q[0],q[1]-P['lift']))(warp(P,*q)),c,P['boat']) for q in L]
def lamp_at(P): x,y=boat_pts(P,[(148,12)])[0]; t=math.radians(P['lamp']); L=7+P['drop']; return x+math.sin(t)*L,min(107.,y+math.cos(t)*L)
def picture(P,awake=False,trail=None):
    """the whole of him, W x H, foot at (OX, OY)"""
    o=np.zeros((H,W,4),np.uint8); ph=P['ph']; hang=math.sin(ph)*2-P['lean']*.10; a=warp(P,*FS); LN=LINEN
    limb(o,U.SHIN,(600,590),160,a,P['fE'],DARK,.72,.14,.14); limb(o,U.FORE_R,(915,385),228,P['fE'],P['fH'],DARK,.86,.10); [bandage(o,P['fE'],P['fH'],q,w,LN[:4],i+40,hang) for i,(q,w) in enumerate(((.14,16),(.30,16),(.45,15)))]
    q=np.array([boat_pts(P,[(z[0]*.55+w_[0]*.45,z[1]*.55+w_[1]*.45)])[0] for z,w_ in zip(INN[:-2],OUT)]+[warp(P,*z) for z in((106,48),(100,74),(60,84),(36,84))])+(TX_,TY_); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.round(q).astype(np.int32)],1); r_=np.mgrid[0:H,0:W]; m=(m>0); o[m,:3]=DARK[np.where(nuv(N1,(r_[1]/5.).astype(np.float32),(r_[0]/13.).astype(np.float32))>.12,1,0)][m]; o[m,3]=255      # dark between the boat and him
    B=body(awake); Y,X=np.mgrid[0:H,0:W].astype(np.float32); y=118-(118+P['by']-(Y-TY_))/P['sq']; h=118-y; low=np.clip((44-h)/44,0,1); x=X-TX_-P['lean']*np.maximum(0,h/100)**1.3-np.sin(ph+y*.16)*1.5*low**1.2*(h>1)-np.sin(ph*1.+y*.09+2)*.7*(h>40); b=cv2.remap(B,np.round(x),np.round(y),cv2.INTER_NEAREST,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)); m=b[...,3]>0; o[m]=b[m]
    for i,(poly,at,to,p,r) in enumerate(((U.HAND1,(135,430),(48,92),4.6,-22),(U.HAND2,(1300,375),(101,86),4.6,-50),(U.HAND1,(135,430),(30,84),4.8,14))): piece(o,'b',poly,at,warp(P,*to),p,r+math.sin(ph+i*2.1)*7,ramp=BONE[:5],dark=.06)
    A,E=curve(boat_pts(P,OUT)),curve(boat_pts(P,INN)); hull(o,A,E); stroke(o,[tuple(v-(0,.6)) for v in A[::10]],3.6,2.8,WOOD,3.9,7); bp=lambda L:boat_pts(P,L)
    for x_,y_,dx,L in((26,38,-5,13),(35,29,-3,10),(75,15,-2,8)): stroke(o,bp([(x_,y_),(x_+dx,y_-L)]),5,1,WOOD,3,x_)
    stroke(o,bp([(54,33),(24,15)]),3,2.6,WOOD,3.6,3); stroke(o,bp([(27,17),(21,13),(15,10),(8,6)]),4,10,WOOD,3.1,4); stroke(o,bp([(26,16),(9,6)]),1.4,1.2,WOOD,1,4); stroke(o,bp([(138,3),(145,3),(148,7),(148,12)]),3,1.4,WOOD,3.2,9)
    s=bp([(148,12)])[0]; l=lamp_at(P); stroke(o,[s,l],1.2,1.2,BONE,2,2); lx,ly=int(round(l[0]))+TX_,int(round(l[1]))+TY_
    if 4<lx<W-5 and 4<ly<H-12: small_lamp(o,lx,ly)
    if P['hold']>.5: bt=UF.boats()[0]; hx,hy=P['nH']; q=np.zeros_like(o); hh,ww=bt.shape[:2]; x0,y0=int(round(hx+TX_-ww/2)),int(round(hy+TY_-hh*.75)); u0,v0=max(0,-x0),max(0,-y0); z=bt[v0:min(hh,H-y0),u0:min(ww,W-x0)]; mm=z[...,3]>0; o[y0+v0:y0+v0+z.shape[0],x0+u0:x0+u0+z.shape[1]][mm]=z[mm]
    if trail: swoosh(o,trail)
    a=warp(P,*NS); limb(o,U.SHIN,(600,590),160,a,P['nE'],ROBE,.86,.0,.14); limb(o,U.FORE_L,(505,350),262,P['nE'],P['nH'],ROBE,.80); [bandage(o,P['nE'],P['nH'],q,w,LN,i,hang) for i,(q,w) in enumerate(((.12,21),(.27,21),(.42,20)))]
    turn=math.degrees(math.atan2(P['nE'][1]-a[1],P['nE'][0]-a[0]))-29.7; piece(o,'a',U.TOP,(740,240),(a[0]+4,a[1]-15),6.2,16+np.clip(turn*.12,-9,9),ramp=ROBE,glow=False,dark=-.04); bandage(o,(a[0]+6,a[1]-14),(a[0]-2,a[1]+12),.55,22,LN,5,hang*.5)
    head(o,P)
    if P['sink']: k=int(round(P['sink'])); o=np.roll(o,k,0); o[:k]=0; o[OY+1:]=0
    o[OY+(2 if P['clip'] else 4):]=0
    o[o[...,3]==0]=0; return o
def small_lamp(o,x,y):
    I=lambda a,b,c,d,col:o.__setitem__((slice(y+c,y+d+1),slice(x+a,x+b+1)),(*col,255)); I(-1,1,-2,-2,BONE[3]); I(-3,3,-1,-1,BONE[4]); I(-3,3,0,0,BONE[1]); I(-3,3,1,8,VIO[0]); I(-2,2,1,8,VIO[1]); I(-1,1,2,7,VIO[2]); I(0,0,2,7,VIO[4]); I(-1,-1,3,6,VIO[3]); I(-3,-3,1,8,BONE[2]); I(3,3,1,8,BONE[1]); I(-3,3,9,9,BONE[3]); I(-2,2,10,10,BONE[1])
HR=np.vstack([np.round(ROBE[:1]*.45),LINEN])
def head(o,P):
    x,y=warp(P,119,50); x+=P['hx']; y+=P['hy']; q=np.zeros_like(o); piece(q,'b',U.HOOD,(222,280),(x,y),3.4,P['tilt'],ramp=HR,glow=False,lo=28,hi=150); m=q[...,3]>0; s=np.roll(np.roll(m,2,1),2,0)&~m&(o[...,3]>0); o[s,:3]=np.round(o[s,:3]*.6+np.array(ROBE[0])*.32).astype(np.uint8); o[m]=q[m]; X,Y=int(round(x))+TX_,int(round(y))+TY_; t=P['tilt']-8; k=lambda i:int(round(i*math.tan(math.radians(t))*.8))
    def put(i,j,c): 0<=X+i<W and 0<=Y+j+k(i)<H and o.__setitem__((Y+j+k(i),X+i),(*c,255))
    if P['eyes']>.3:
        dim=P['eyes']<.8
        for s0,n in((-3,5),(5,5)):
            for i in range(n):
                u=i if s0<0 else n-1-i; j=-2+u//2; put(s0+i,j,VIO[1 if dim else 2]); (not dim) and put(s0+i,j+1,VIO[4 if u in(2,3) else 1]); u>1 and put(s0+i,j+(1 if dim else 2),VIO[0])
    d=P['mouth']
    if d>.12:
        D=int(round(3+7*d)); [put(i,j,HR[0]) for i in range(-3,8) for j in range(5,6+D)]; [put(i,j,VIO[0]*.6) for i in range(-2,7) for j in range(6,5+D)]; [put(i,j,VIO[0]) for i in range(0,5) for j in range(8,5+D)]; [put(i,j,VIO[1]) for i in range(1,4) for j in range(9,4+D)]; [put(2,j,VIO[2]) for j in range(9,3+D)]
        for i in(-3,-1,1,3,5,7): [put(i,j,LINEN[4]) for j in range(5,8-(i%4==1))]; i in(-1,3,5) and D>5 and [put(i,j,LINEN[3]) for j in range(3+D,5+D)]
def swoosh(o,T):
    """the air behind a fast hand: T = where it was, oldest first"""
    T=np.array(T,float)+(TX_,TY_); n=len(T); Z=3
    for c,w in((DARK[3],17.),(DARK[5],11.),(LINEN[3],4.)):
        m=np.zeros((H*Z,W*Z),np.uint8)
        for i in range(n-1): u=(i+1)/n; cv2.line(m,tuple((T[i]*Z).astype(int)),tuple((T[i+1]*Z).astype(int)),1,max(1,int(w*Z*u**1.5)))
        k=m[Z//2::Z,Z//2::Z]>0; r=np.mgrid[0:H,0:W]; keep=k&((r[0]*3+r[1])%7>0); o[keep,:3]=np.round(c); o[keep,3]=255
if __name__=='__main__':
    import time; t=time.time(); P=dict(R0); a=picture(P); print('one',time.time()-t); t=time.time(); [picture(dict(R0,ph=i)) for i in range(4)]; print((time.time()-t)/4)
    L=[a,picture(dict(R0,nE=(112,28),nH=(140,-8),fE=(138,30),fH=(166,-4),lean=-9,boat=-5,mouth=.6,lift=3)),picture(dict(R0,nE=(130,68),nH=(152,119),fE=(152,62),fH=(174,115),lean=15,sq=.93,tilt=15,boat=6,mouth=1.)),picture(dict(R0,sq=.5,lean=6,boat=8,eyes=0,nE=(112,104),nH=(134,119),fE=(126,102),fH=(152,117),hx=-8,hy=6,tilt=24)),picture(dict(R0,sq=.9,lean=11,tilt=18,hy=5,eyes=.5,drop=70,nE=(120,86),nH=(130,119))),picture(dict(R0,nE=(142,76),nH=(180,108),lean=12),False,[(72,100),(90,116),(120,122),(150,119),(180,108)])]
    S=Image.new('RGB',(3*W*3,2*H*3),(110,100,150))
    for i,o in enumerate(L): im=Image.fromarray(o).resize((W*3,H*3),0); S.paste(im,(i%3*W*3,i//3*H*3),im)
    S.save('/tmp/k5/rig.png')
