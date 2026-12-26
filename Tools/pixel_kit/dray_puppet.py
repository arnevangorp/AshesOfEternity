"""Dray, drawn from joints: every pose is painted new, cape and hair are strings that hang, swing and lag behind. No picture is bent.
One pixel here = 2 game pixels, foot point at (FX,FY). A pose is a dict (see D0); a move is a list of poses with a time in frames.
Views: down (front), right (side), up (back). The second body (sky) uses the same moves and gets stars and veins of light."""
from ender_kit import *
W0,H0,FX,FY=300,230,150,186
D0=dict(x=0.,h=0.,lean=0.,hd=(0.,0.),R=(-14.,21.),L=(13.,22.),th=152.,ln=1.,fl=(-6.,0.),fr=(6.,0.),two=0.,vx=0.,vy=0.,glow=0.,fade=0.,trail=0.,back=0.,stab=0.,sw=1.,bd=0.)
S0=dict(D0,R=(5.,21.),L=(-1.,21.),th=30.,fl=(-6.,0.),fr=(7.,0.))
CS=C('1b0d38','2c1458','44217e','6434a8','8c56cf'); AR_=C('100d1e','1b1630','2b2449','43396c','665a98','9488c6'); GO=C('7a5048','c08c58','f0cc84','fff0c4')
LAB=dict(arm=1,cloth=2,gold=3,skin=4,hair=5,stone=6,sword=7,fx=8)
def lerpv(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b)) if isinstance(a,tuple) else a+(b-a)*t
def mixp(a,b,t): return {k:lerpv(a[k],b[k],t) for k in a}
def ease(t,k): return t if k=='l' else t*t if k=='i' else 1-(1-t)**2 if k=='o' else 1-(1-t)**3 if k=='s' else t*t*(3-2*t)
class Cloth:
    """strings of points; the first one is tied to the body"""
    def __init__(s,n,m,seg): s.n,s.m,s.seg=n,m,seg; s.p=None
    def start(s,an,dirs): s.p=np.array([[a+np.array(d)*s.seg[i]*k for k in range(s.m)] for i,(a,d) in enumerate(zip(an,dirs))],float); s.q=s.p.copy()
    def step(s,an,wind,rest,grav=.55,damp=.80,ground=None,sub=3):
        for _ in range(sub):
            v=(s.p-s.q)*damp; s.q=s.p.copy(); k=np.arange(s.m)[None,:,None]/(s.m-1.); s.p+=v+np.array([0,grav/sub])+np.array(wind)[None,None]*k*.5/sub+(rest[:,None,:]*k*.10/sub)
            for _ in range(5):
                s.p[:,0]=an; d=s.p[:,1:]-s.p[:,:-1]; l=np.sqrt((d**2).sum(-1,keepdims=True))+1e-6; e=d/l*(l-s.seg[:,None,None]); s.p[:,1:]-=e*.62; s.p[:,1:-1]+=e[:,1:]*.38
            if ground is not None: g=s.p[...,1]>ground; s.p[g,1]=ground
class Paint:
    def __init__(s): s.o=cv(W0,H0); s.l=np.zeros((H0,W0),np.uint8); s.tx=np.zeros((H0,W0),bool)
    def P(s,p): return [(FX+x,FY+y) for x,y in p]
    def mask(s,p,sm=False): return pm(W0,H0,s.P(p),sm)
    def put(s,m,c,lab): s.o[m]=(*np.clip(c,0,255).astype(int),255); s.l[m]=LAB[lab]; s.tx[m]=False
    def body(s,p,cols,k,lab,sm=False):
        """flat shape with a lit edge (left, top) and a dark one (right, below)"""
        m=s.mask(p,sm) if not isinstance(p,np.ndarray) else p; s.put(m,cols[k],lab); a=np.pad(m,1); lt=m&~a[1:-1,:-2]; up=m&~a[:-2,1:-1]; rt=m&~a[1:-1,2:]; dn=m&~a[2:,1:-1]; s.put(rt|dn,cols[max(0,k-1)],lab); s.put(lt,cols[min(len(cols)-1,k+1)],lab); s.put(up,cols[min(len(cols)-1,k+2)],lab); return m
    def line(s,p,w,c,lab,w1=None,inside=None):
        m=lm(W0,H0,s.P(p),w,w1,False); m=m if inside is None else m&inside; s.put(m,c,lab); return m
    def limb(s,a,b,w0,w1,cols,k,lab): m=lm(W0,H0,s.P([a,b]),w0,w1,False); return s.body(m,cols,k,lab)
    def stamp(s,pic,x,y,lab): 
        h,w=pic.shape[:2]; X,Y=int(round(FX+x)),int(round(FY+y)); a,b=max(0,-Y),max(0,-X); h=min(h,H0-Y); w=min(w,W0-X)
        if h<=a or w<=b: return
        q=pic[a:h,b:w]; m=q[...,3]>0; s.o[Y+a:Y+h,X+b:X+w][m]=q[m]; s.l[Y+a:Y+h,X+b:X+w][m]=LAB[lab]; s.tx[Y+a:Y+h,X+b:X+w][m]=False
def ik(a,b,l1,l2,side):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=max(1e-3,math.hypot(dx,dy)); r=min(d,l1+l2-.3); b=(a[0]+dx/d*r,a[1]+dy/d*r); d=r; t=(l1*l1-l2*l2+d*d)/(2*d); h=math.sqrt(max(0,l1*l1-t*t))*side; ux,uy=dx/max(1e-3,math.hypot(dx,dy)),dy/max(1e-3,math.hypot(dx,dy)); return (a[0]+ux*t-uy*h,a[1]+uy*t+ux*h),b
SC=.345; _sw={}
def swordpic(th,ln,cos,k):
    key=(int(round(th/4.))%90,int(round(ln*10)),cos,k%4)
    if key not in _sw:
        a=sword(SC,True,key[3],cos); g=int(258*SC); 
        if key[1]!=10: h=a.shape[0]; H=max(4,int(h*key[1]/10)); a=cv2.resize(a,(a.shape[1],H),interpolation=cv2.INTER_NEAREST); g=int(258*SC*key[1]/10)
        c=-(key[0]*4+90.6); q=turn(a,c); r=math.radians(c); ly=g-a.shape[0]/2; _sw[key]=(q,q.shape[0]/2+math.sin(r)*ly,q.shape[0]/2+math.cos(r)*ly)
    return _sw[key]
TX={}
def tex(v,cos,var=0):
    cos=bool(cos); var=var if cos else 0
    """the approved figure as cloth for the joints: picture, kind of every pixel, middle. v = down, right, up, pose"""
    key=(v,cos,var)
    if key in TX: return TX[key]
    f_=f'/tmp/wd/tex_{v}_{int(bool(cos))}_{var}.npz'
    if os.path.exists(f_): z=np.load(f_); TX[key]=(z['a'],z['l'],float(z['c'])); return TX[key]
    a=ender(v,cos,4+var); b=base(v); on,gold,skin,pur,L=masks(b); h,w=a.shape[:2]; Y,X=grid(a); l=np.zeros((h,w),np.uint8); on=a[...,3]>0; l[on]=1; l[on&pur]=2; l[on&gold]=3; l[on&(Y<10)]=6; cx={'down':23.,'right':14.,'up':22.,'pose':28.}[v]; l[on&(Y>8)&(Y<20)&(np.abs(X-(cx if v!='right' else 17))<7)]=5
    if v=='down':       # the arm that hangs in the picture goes away, the cape takes its place
        z=(Y>=23)&(Y<=56)&(X<cx-6)&(X>=0); xm=np.clip((2*cx-X).astype(int),0,w-1); a2=a.copy(); a2[z]=a[Y[z],xm[z]]; l2=l.copy(); l2[z]=l[Y[z],xm[z]]; a,l=a2,l2
    if v=='pose': z=(Y>=26)&(Y<=41)&(X<20); a=a.copy(); a[z]=0; l[z]=0
    TX[key]=(a,l,cx); np.savez(f_,a=a,l=l,c=cx); return TX[key]
HEADS={'down':FD,'right':FR}
def upth(th): a=th%360; return 180+a if 0<a<180 else (180-a)
class Rig:
    """keeps cape and hair from frame to frame"""
    def __init__(s,view): s.v=view; s.cape=Cloth(7,7,np.array([8.2,8.9,8.1,9.1,8.2,8.8,8.1]) if view!='right' else np.array([8.0,8.6,8.1,8.9,8.2,8.7,8.4])); s.hair=Cloth(4,5,np.array([5.4,6.2,6.0,5.2])); s.t=0
    def joints(s,p):
        v=s.v; hip=(p['x'],-38+p['h']); a=math.radians(p['lean']); up=(math.sin(a),-math.cos(a)); ch=(hip[0]+up[0]*22,hip[1]+up[1]*22); R,L=p['R'],p['L']; th=p['th']; fl,fr=p['fl'],p['fr']
        if v=='up': R,L=(-R[0],R[1]*.7-1),(-L[0],L[1]*.7-1); th=upth(th); fl,fr=(-fr[0],fr[1]),(-fl[0],fl[1])
        w=10. if v!='right' else 3.; sg=-1 if v=='down' else 1
        sR=(ch[0]+sg*w*math.cos(a),ch[1]+sg*w*math.sin(a)+1) if v!='right' else (ch[0]+1,ch[1]+1); sL=(ch[0]-sg*w*math.cos(a),ch[1]-sg*w*math.sin(a)+1) if v!='right' else (ch[0]-1,ch[1]+1)
        hR=(ch[0]+R[0],ch[1]+R[1]); t=math.radians(th); g=(hR[0]-math.cos(t)*7*p['ln'],hR[1]-math.sin(t)*7*p['ln']); hL=(ch[0]+L[0],ch[1]+L[1]); hL=lerpv(hL,g,p['two'])
        bR=(1 if v=='down' else -1) if v!='right' else 1; eR,hR=ik(sR,hR,13,12.5,bR); eL,hL=ik(sL,hL,13,12.5,-bR if v!='right' else 1)
        hd=(ch[0]+up[0]*10.4+p['hd'][0]*(-1 if v=='up' else 1),ch[1]+up[1]*10.4+p['hd'][1]); feet=[]
        for (fx,fy),k in((fl,-1),(fr,1)): hp=(hip[0]+(k*4 if v!='right' else k*.8),hip[1]+2); kn,ft=ik(hp,(p['x']*.35+fx,fy-3),18.5,18.5,-1 if v=='right' else (.5 if k<0 else -.5)); feet.append((hp,kn,ft))
        return dict(hip=hip,ch=ch,up=up,sR=sR,sL=sL,eR=eR,eL=eL,hR=hR,hL=hL,hd=hd,feet=feet,th=th,a=a)
    def cloth(s,j,p,first=False):
        ch,up=j['ch'],j['up']; v=s.v; nx,ny=-up[1],up[0]
        if v!='right': an=[(ch[0]+nx*u-up[0]*(-1.5)*0,ch[1]+ny*u-1+abs(u)*.12) for u in np.linspace(-11,11,7)]; rest=np.array([(u*1.35,3.) for u in np.linspace(-1.5,1.5,7)])
        else: an=[(ch[0]-6*up[1]*0+u,ch[1]-1+k*.35) for k,u in enumerate(np.linspace(-6.5,1.5,7))]; rest=np.array([(-2.3+k*.32,3.) for k in range(7)])
        wind=(-p['vx']+math.sin(s.t*.6)*.35,-p['vy']); an=np.array(an); hx,hy=j['hd']; ha=np.array([(hx+u-(1.5 if v=='right' else 0),hy-2+abs(u)*.3) for u in((-4.5,-2,2,4.5) if v!='right' else (-4.5,-3.5,-2,-.5))]); hr=np.array([(u*.55-(1.2 if v=='right' else 0),1.5) for u in(-1.5,-.5,.5,1.5)])
        if first: s.cape.start(an,rest/np.linalg.norm(rest,axis=1)[:,None]); s.hair.start(ha,np.tile([0,1.],(4,1)))
        s.cape.step(an,wind,rest,ground=0.); s.hair.step(ha,(wind[0]*.8,wind[1]*.8),hr,.40); s.t+=1
    def drawcape(s,q,cos=False,dim=1.):
        """the torn cape of the picture, laid over the strings"""
        a,l,cx=tex('up',cos,s.t//3%3); P=s.cape.p; n,m=P.shape[:2]; NU,NV=150,170; u=np.linspace(0,1,NU); v=np.linspace(0,1,NV); i=np.minimum((u*(n-1)).astype(int),n-2); fu=u*(n-1)-i; k=np.minimum((v*(m-1)).astype(int),m-2); fv=v*(m-1)-k
        G=lambda I,K:P[I][:,K]; W=(G(i,k)*((1-fu)[:,None]*(1-fv)[None])[...,None]+G(i+1,k)*(fu[:,None]*(1-fv)[None])[...,None]+G(i,k+1)*((1-fu)[:,None]*fv[None])[...,None]+G(i+1,k+1)*(fu[:,None]*fv[None])[...,None])
        ty=np.round(23+v*60).astype(int); lo=np.array([np.where(a[y,:,3]>0)[0][0] for y in ty]); hi=np.array([np.where(a[y,:,3]>0)[0][-1] for y in ty]); tx=np.round(lo[None]+u[:,None]*(hi-lo)[None]).astype(int); T_=np.broadcast_to(ty[None],tx.shape)
        c=a[T_,tx]; L=l[T_,tx].copy(); L[(L==5)|(L==0)]=1; ok=c[...,3]>0; X=np.round(FX+W[...,0]).astype(int); Y=np.round(FY+W[...,1]).astype(int); ok&=(X>=0)&(X<W0)&(Y>=0)&(Y<H0); rgb=c[...,:3].astype(float)
        # thrown up into the air it is a torn thing: long and short strips, holes near the hem
        rise_=float(np.clip((P[:,0,1].mean()-P[:,-1,1].mean())/20.+.3,0,1))
        if rise_>0:
            jag=.5+.5*np.sin(u*23+1.3)*np.sin(u*9.1+.4)+.22*np.sin(u*61+2); end=1-rise_*(.10+.46*np.clip(1-jag,0,1)); ok&=v[None]<=end[:,None]; hole=(np.sin(u*31+.7)[:,None]*np.sin(v*19+u[:,None]*7)>.86)&(v[None]>.45); ok&=~(hole&(rise_>.4)); L=np.where(ok&(v[None]>end[:,None]-.035),1,L); c=c.copy(); hem=ok&(v[None]>end[:,None]-.03); c[hem,:3]=(AUR[1] if not cos else AUR[3])
        rgb=c[...,:3].astype(float)
        fold=1.02+.14*np.sin(u*(n-1)*math.pi*2)[:,None]; rgb=np.clip(rgb*dim*fold[...,None],0,255); q.o[Y[ok],X[ok],:3]=rgb[ok]; q.o[Y[ok],X[ok],3]=255; q.l[Y[ok],X[ok]]=L[ok]; q.tx[Y[ok],X[ok]]=True
    def body(s,q,j,p,cos,which=None,part=(0,84)):
        """the figure itself: head and ring stay stiff, the chest leans, the robe reaches for the feet and lags behind"""
        v=which or s.v; a,l,cx=tex(v,cos,s.t//3%3); h,w=a.shape[:2]; hip,ch,up=j['hip'],j['ch'],j['up']; nx,ny=-up[1],up[0]; f=j['feet']; mid=(f[0][2][0]+f[1][2][0])/2; spread=abs(f[1][2][0]-f[0][2][0]); low=max(-1.,min(0.,max(f[0][2][1],f[1][2][1])+2.5)) if p['vy']<4 else hip[1]+38*.94
        sw=s.cape.p[3][-1][0]-s.cape.p[3][0][0]; sk=max(-9,min(9,sw*.16-p['vx']*.7)); e=.33; ys,xs=np.where(a[...,3]>0); z=(ys>=part[0])&(ys<part[1]); ys,xs=ys[z],xs[z]; C_=a[ys,xs]; Lb=l[ys,xs]; hd=j['hd']; b=j['a']*.55; cb,sb=math.cos(b),math.sin(b); order=(lambda t:np.concatenate([np.where(t>=46)[0],np.where((t>=23)&(t<46))[0],np.where(t<23)[0]]))(ys); ys,xs,C_,Lb=ys[order],xs[order],C_[order],Lb[order]
        for oy in(-e,0,e):
            for ox in(-e,0,e):
                y=ys+oy; x=xs+ox-cx; X=np.empty(len(y)); Y=np.empty(len(y))
                m=y>=46; t=(y[m]-46)/38.; wd=1+np.clip(spread-14,0,40)/34.*t*(1. if s.v=='right' else .6); X[m]=hip[0]+(mid-hip[0])*t+x[m]*wd+sk*t**1.6+np.sin(t*5+s.t*.55)*t*.9; Y[m]=hip[1]+(low-hip[1])*t
                m=(y>=23)&(y<46); t=(46-y[m])/23.; X[m]=hip[0]+up[0]*23*t+nx*x[m]; Y[m]=hip[1]+up[1]*23*t+ny*x[m]
                m=y<23; dy=y[m]-14.; dx=x[m]; X[m]=hd[0]+dx*cb-dy*sb; Y[m]=hd[1]+dx*sb+dy*cb
                if v=='pose': pass
                Xi=np.round(FX+X-.0).astype(int); Yi=np.round(FY+Y).astype(int); ok=(Xi>=0)&(Xi<W0)&(Yi>=0)&(Yi<H0); q.o[Yi[ok],Xi[ok]]=C_[ok]; q.l[Yi[ok],Xi[ok]]=Lb[ok]; q.tx[Yi[ok],Xi[ok]]=True
    def hairtail(s,q,j,cos):
        a,l,cx=tex('up',cos,s.t//3%3); P=s.hair.p; n,m=P.shape[:2]
        for u in np.linspace(0,1,30):
            i=min(int(u*(n-1)),n-2); f=u*(n-1)-i; L_=P[i]*(1-f)+P[i+1]*f
            for t in np.linspace(0,1,60): k=min(int(t*(m-1)),m-2); g=t*(m-1)-k; x,y=L_[k]*(1-g)+L_[k+1]*g; tx,ty=int(round(cx-6+u*12)),int(round(20+t*26)); X,Y=int(round(FX+x)),int(round(FY+y)); q.o[Y,X]=a[ty,tx] if a[ty,tx,3] else (*np.array(HAIR[1]).astype(int),255); q.l[Y,X]=5; q.tx[Y,X]=True
    def drawhair(s,q,back=True):
        P=s.hair.p; [q.put(q.mask([tuple(x) for x in P[i]]+[tuple(x) for x in P[i+1][::-1]]),HAIR[1 if i%2 else 0],'hair') for i in range(3)]; [q.line([tuple(x) for x in P[i]],1.6 if i in(0,3) else 1.,HAIR[(2,3,2,1)[i]],'hair',.8) for i in range(4)]
    def ring(s,q,j):
        hx,hy=j['hd']; r=12.5
        for i,(a0,a1) in enumerate(((-170,-138),(-128,-104),(-96,-80),(-70,-44),(-34,-8))):
            d=1.2*math.sin(s.t*.35+i*1.9); w=s.v=='right'; pts=[((hx+(math.cos(math.radians(a))*(r+d+e)*(.72 if w else 1.)-(2 if w else 0))),hy-3+math.sin(math.radians(a))*(r+d+e)) for e,A in((1.5,np.linspace(a0,a1,5)),(-1.7,np.linspace(a1,a0,5))) for a in A]; q.body(pts,VST,3,'stone'); a=math.radians((a0+a1)/2); q.put(q.mask([(hx+math.cos(a)*(r+d)*(.72 if w else 1)-1-(2 if w else 0),hy-3+math.sin(a)*(r+d)-1),(hx+math.cos(a)*(r+d)*(.72 if w else 1)+1-(2 if w else 0),hy-3+math.sin(a)*(r+d)-1),(hx+math.cos(a)*(r+d)*(.72 if w else 1)-(2 if w else 0),hy-3+math.sin(a)*(r+d)+1)]),GO[1],'gold')
        for i,(x,y) in enumerate(((-19,6),(18,3),(21,12),(-16,16))): x,y=hx+x*(.7 if s.v=='right' else 1),hy+y+1.6*math.sin(s.t*.3+i*2.); q.body([(x-1.4,y),(x,y-2),(x+1.6,y-.4),(x+.5,y+2)],VST,4,'stone')
    def head(s,q,j):
        hx,hy=j['hd']; x,y=int(round(hx)),int(round(hy)); q.limb((hx,hy+4),(j['ch'][0],j['ch'][1]-2),4.,5.,SK,1,'skin') if s.v!='up' else None
        if s.v=='up': q.body([(x-4.4,y-5),(x-2.5,y-7.4),(x+2.5,y-7.4),(x+4.4,y-5),(x+4.6,y+4),(x-4.6,y+4)],HAIR,1,'hair'); return
        R=HEADS[s.v]; C_={'H':(HAIR[0],'hair'),'h':(HAIR[2],'hair'),'S':(SK[2],'skin'),'s':(SK[1],'skin'),'B':(HAIR[0],'hair'),'E':(AUR[2],'fx'),'N':(SK[1],'skin'),'M':(SK[0],'skin')}; ox=x-(4 if s.v=='down' else 4); oy=y-6
        for r,row in enumerate(R):
            for c,ch in enumerate(row):
                if ch!='.': Y,X=FY+oy+r,FX+ox+c; q.o[Y,X]=(*np.array(C_[ch][0]).astype(int),255); q.l[Y,X]=LAB[C_[ch][1]]
        for u in((-4.4,1.6),(4.4,-1.6)) if s.v=='down' else ((-3.4,1.),): q.line([(hx+u[0],hy-4),(hx+u[0]*1.12,hy+3),(hx+u[0]*1.05,hy+9)],1.8,HAIR[1],'hair',.9)
    def leg(s,q,l,far=False):
        hp,kn,ft=l; L_=lambda p0,p1,w0,w1:lm(W0,H0,q.P([p0,p1]),w0,w1,False); s.worn(q,L_(hp,kn,6.6,5.),far,71,.08); s.worn(q,L_(kn,ft,5.4,3.6),far,73,.14)
        s.worn(q,q.mask([(kn[0]-2.8,kn[1]-2.5),(kn[0]+.2,kn[1]-4.4),(kn[0]+3,kn[1]-2.5),(kn[0]+2,kn[1]+2),(kn[0],kn[1]+4),(kn[0]-2,kn[1]+2)]),far,79,.05); d=3.8 if s.v=='right' else (1.4 if ft[0]>hp[0] else -1.4); s.worn(q,q.mask([(ft[0]-2.2,ft[1]-3),(ft[0]+2.2,ft[1]-3),(ft[0]+2.2+max(0,d),ft[1]+2.6),(ft[0]-2.2+min(0,d),ft[1]+2.6)]),far,83,.06)
        if not far: q.line([(kn[0]-2.6,kn[1]+.6),(kn[0],kn[1]+4),(kn[0]+2.6,kn[1]+.6)],.8,GO[1],'gold'); q.line([(ft[0]-2,ft[1]-2.6),(ft[0]+2.2,ft[1]-2.2)],.8,GO[2],'gold'); q.line([(kn[0]*.75+ft[0]*.25,kn[1]*.75+ft[1]*.25+2),(kn[0]*.35+ft[0]*.65,kn[1]*.35+ft[1]*.65)],.7,GO[0],'gold')
    def worn(s,q,m,far=False,seed=1,gold=.13):
        """old dark plate like in the picture: uneven tones, broken golden lines"""
        n=noise2(H0,W0,2.3,seed,2.6); g=noise2(H0,W0,1.7,seed+9,1.7); a=np.pad(m,1); lt=m&(~a[1:-1,:-2]|~a[:-2,1:-1]); rt=m&(~a[1:-1,2:]|~a[2:,1:-1]); k=np.where(n>.62,3,np.where(n>.36,2,1))-(1 if far else 0); k=np.where(lt,k+1,np.where(rt,0,k)); q.o[m,:3]=np.array(AR_)[np.clip(k,0,5)][m]; q.o[m,3]=255; q.l[m]=1; q.tx[m]=False
        if not far: z=m&(g>1-gold*1.9); q.put(z,GO[0],'gold'); q.put(z&(g>1-gold),GO[1],'gold')
    def arm(s,q,a,e,h,far=False,glow=0.):
        L_=lambda p0,p1,w0,w1:lm(W0,H0,q.P([p0,p1]),w0,w1,False); s.worn(q,L_(a,e,5.2,4.2),far,31); dx,dy=h[0]-e[0],h[1]-e[1]; n=max(1.,math.hypot(dx,dy)); ux,uy=dx/n,dy/n; P_=lambda t,u:(e[0]+dx*t-uy*u,e[1]+dy*t+ux*u)
        s.worn(q,q.mask([P_(-.05,-2.6),P_(.25,-3.3),P_(.85,-1.9),P_(1,-2.3),P_(1,2.3),P_(.85,1.9),P_(.25,3.3),P_(-.05,2.6)]),far,47,.16); s.worn(q,q.mask([P_(-.32,0),P_(-.02,-3.2),P_(.22,0),P_(-.02,3.2)]),far,53,.05)
        if not far: q.line([P_(.98,-2.2),P_(.90,0),P_(.98,2.2)],.9,GO[2],'gold'); q.line([P_(.06,-3),P_(.24,0),P_(.06,3)],.8,GO[1],'gold')
        q.put(q.mask([(h[0]-1.6,h[1]-1.6),(h[0]+1.6,h[1]-1.6),(h[0]+1.8,h[1]+1.6),(h[0]-1.8,h[1]+1.6)]),SK[1 if far else 2],'skin'); q.put(q.mask([(h[0]-1.6,h[1]+.6),(h[0]+1.8,h[1]+.6),(h[0]+1.8,h[1]+1.6),(h[0]-1.8,h[1]+1.6)]),SK[0 if far else 1],'skin')
    def pauldron(s,q,x,y,sg,a=0.):
        c,z=math.cos(a),math.sin(a); f=lambda p:[(x+(sg*u)*c-w*z,y+(sg*u)*z+w*c) for u,w in p]; q.body(f([(-5,-2),(0,-5),(6,-5),(10.5,-9),(8,0),(5,5),(0,7),(-4,3)]),AR_,3,'arm'); q.line(f([(-4,3),(0,7),(5,5),(8,0),(10.5,-9)]),1.,GO[1],'gold'); q.line(f([(-3,0),(1,2.6),(5,.6)]),.9,GO[2],'gold')
    def cap(s,q,x,y,sg,a=0.):
        c,z=math.cos(a),math.sin(a); f=lambda p:[(x+(sg*u)*c-w*z,y+(sg*u)*z+w*c) for u,w in p]; s.worn(q,q.mask(f([(-3.5,-2),(0,-3.6),(3.6,-3.2),(6.4,-5.4),(5.,.4),(2.8,3.6),(-1,4.2),(-3.4,2)])),False,61,.07); q.line(f([(-3.2,2.2),(-1,4),(2.6,3.4)]),.8,GO[1],'gold'); q.line(f([(4.6,.8),(6.4,-5.2)]),.8,GO[0],'gold'); q.line(f([(-1,-1),(1.6,.8)]),.7,GO[1],'gold')
    def torso(s,q,j,p):
        hip,ch,up=j['hip'],j['ch'],j['up']; nx,ny=-up[1],up[0]; F=lambda u,t:(hip[0]+(ch[0]-hip[0])*t+nx*u,hip[1]+(ch[1]-hip[1])*t+ny*u); v=s.v; sw=s.cape.p[3][-1][0]-s.cape.p[3][0][0]; sk=max(-5,min(5,(sw*.12)-p['vx']*.6)); low=min(-9,hip[1]*.24)
        if v=='right':
            hem=[(hip[0]-7+sk*1.5,low),(hip[0]-2+sk,low+4),(hip[0]+4+sk*.7,low+1),(hip[0]+8+sk*.4,low+3)]; m=q.body([F(-4.6,.1),F(4.8,.1)]+hem[::-1],AR_,1,'arm'); q.line([F(1,.0),(hip[0]+3+sk*.7,low+1)],.9,AR_[3],'arm'); q.line([F(-2,.0),(hip[0]-3+sk,low+3)],.9,AR_[0],'arm'); q.line(hem,1.,GO[1],'gold'); q.body([F(3.,.06),F(6.,.06),(hip[0]+9+sk*.6,low+1),(hip[0]+7+sk*.6,low+7),(hip[0]+4.6+sk*.6,low+1)],CS,3,'cloth')
            q.body([F(-4.6,0),F(-5.4,.55),F(-5.5,1.02),F(3.6,1.08),F(6.6,.72),F(5.,.0)],AR_,2,'arm'); [q.line([F(-4,t),F(1,t-.10),F(5.8,t+.04)],.9,GO[1],'gold') for t in(.25,.45)]; q.line([F(1,.66),F(6,.70)],1.,GO[2],'gold'); q.line([F(-4.8,.03),F(5,.03)],1.4,GO[1],'gold'); return
        hem=[(hip[0]-13+sk,low+1),(hip[0]-8+sk,low+4),(hip[0]-3+sk,low),(hip[0]+3+sk,low),(hip[0]+8+sk,low+4),(hip[0]+13+sk,low+1)]; q.body([F(-6.4,.1),F(6.4,.1)]+hem[::-1],AR_,1,'arm'); [q.line([F(u*.6,.0),(hip[0]+u*1.35+sk,low+2)],.9,AR_[3 if u<0 else 0],'arm') for u in(-7.5,-4.5,4.5,7.5)]; q.line(hem[:3],1.,GO[1],'gold'); q.line(hem[3:],1.,GO[0],'gold')
        if v=='up':
            q.body([F(-6,0),F(-9.5,.6),F(-10.5,1.),F(-4,1.1),F(4,1.1),F(10.5,1.),F(9.5,.6),F(6,0)],AR_,2,'arm'); q.line([F(-6,.03),F(6,.03)],1.4,GO[1],'gold'); return
        q.body([F(-3.4,.04),F(3.4,.04),(hip[0]+4.2+sk,low-2),(hip[0]+sk,low+7),(hip[0]-4.2+sk,low-2)],CS,3,'cloth'); q.line([F(-3.4,.04),(hip[0]-4.2+sk,low-2),(hip[0]+sk,low+7),(hip[0]+4.2+sk,low-2),F(3.4,.04)],1.,GO[1],'gold'); q.line([(hip[0]+sk*.5,hip[1]*.70),(hip[0]+sk*.8,hip[1]*.45)],1.,GO[2],'gold')
        q.body([F(-6,0),F(-9.5,.6),F(-10.5,1.),F(-4,1.1),F(4,1.1),F(10.5,1.),F(9.5,.6),F(6,0)],AR_,2,'arm'); q.line([F(-8,.62),F(0,.34),F(8,.62)],1.,GO[1],'gold'); q.line([F(-6,.40),F(0,.14),F(6,.40)],1.,GO[0],'gold'); q.line([F(0,.9),F(0,.1)],.9,GO[1],'gold'); q.put(q.mask([F(0,1.02),F(-3,.78),F(0,.55),F(3,.78)]),GO[2],'gold'); q.put(q.mask([F(0,.90),F(-1.2,.78),F(0,.68),F(1.2,.78)]),GO[3],'gold'); q.line([F(-6,.03),F(6,.03)],1.5,GO[1],'gold'); q.put(q.mask([F(0,.08),F(-1.6,.02),F(0,-.05),F(1.6,.02)]),AUR[2],'fx')
        [q.line([F(u,1.02),F(u*.5,1.26)],1.4,AR_[4],'arm') for u in(-5,5)]
    def sword(s,q,j,p,cos):
        if p['sw']<.5: return
        pic,gx,gy=swordpic(j['th'],p['ln'],cos,s.t//2); q.stamp(pic,j['hR'][0]-gx,j['hR'][1]-gy,'sword')
    def swath(s,q,hist,cos):
        """the way of the blade in the last moment: a crescent that is white at the edge and burns away at the tail"""
        H_=[(x,y,math.radians(t),ln) for x,y,t,ln in hist]; n=len(H_)
        if n<4: return
        A_=np.zeros((H0,W0),np.float32); S=4; big_=np.zeros((H0*S,W0*S),np.uint8); lay=[]
        for lev,(r_in,t0) in enumerate(((.42,0.),(.60,.18),(.76,.42),(.88,.62))):
            K=[h for i,h in enumerate(H_) if i/(n-1.)>=t0]; m=len(K)
            if m<3: continue
            out=[];inn=[]
            for i,(x,y,t,ln) in enumerate(K): w=((i+1)/m)**.8; r1=(81+lev*0)*ln; r0=r1*(1-(1-r_in)*w); out.append((x+math.cos(t)*r1,y+math.sin(t)*r1)); inn.append((x+math.cos(t)*r0,y+math.sin(t)*r0))
            z=np.zeros((H0*S,W0*S),np.uint8); cv2.fillPoly(z,[np.round(np.array(q.P(out+inn[::-1]))*S).astype(np.int32)],255); lay.append(cv2.resize(z,(W0,H0),interpolation=cv2.INTER_AREA)>127)
        if not lay: return
        # how far behind the blade every point lies
        x,y,t,ln=H_[-1]; Y,X=np.mgrid[0:H0,0:W0]; an=np.arctan2(Y-FY-y,X-FX-x); sg=1 if H_[-1][2]>=H_[0][2] else -1; span=max(.3,abs(H_[-1][2]-H_[0][2])); beh=((t-an)*sg+.12)%(2*math.pi); age=np.clip(beh/span,0,1); B=bayer(H0,W0); nz=noise2(H0,W0,6,s.t+3,3)
        for i,m in enumerate(lay): keep=m&(B*.5+nz*.75>age*1.15-.10*i); q.put(keep,AUR[(0,1,2,3)[i]],'fx')
        e=lay[-1]&(age<.55)&~ndi.binary_erosion(lay[0],np.ones((3,3))); q.put(e,AUR[4],'fx'); g=rnd(s.t+5)
        for _ in range(16): i=g.randint(0,n); hx,hy,tt,l_=H_[i]; r=81*l_*g.uniform(.72,1.08); px_,py_=hx+math.cos(tt)*r,hy+math.sin(tt)*r; u=g.randint(1,3); q.put(q.mask([(px_,py_),(px_+u,py_),(px_+u,py_+u),(px_,py_+u)]),AUR[g.randint(2,5)],'fx')
    def frame(s,p,hist,cos=False,first=False):
        j=s.joints(p); s.cloth(j,p,first); q=Paint(); v=s.v; far,near=(j['feet'][0],j['feet'][1]) 
        tr=lambda: p['trail']>.5 and len(hist)>1 and s.swath(q,hist,cos)
        if v=='down':
            back=p['back']>.5; ps=p.get('bd',0)>.5; s.drawcape(q,cos,.72); s.drawhair(q); back and (tr(),s.sword(q,j,p,cos)); spread=abs(j['feet'][1][2][0]-j['feet'][0][2][0]); spread>15 and [s.leg(q,l) for l in j['feet']]; s.body(q,j,p,cos,'pose' if ps else None); p.get('sit',0) and [s.leg(q,((sg*5.,-27.),(sg*11.,-21.),(sg*10.,1.))) for sg in(-1,1)]
            ps or p['two']>=.5 or (s.arm(q,j['sL'],j['eL'],j['hL']),s.cap(q,*j['sL'],1,j['a'])); back or (tr(),s.sword(q,j,p,cos)); s.arm(q,j['sR'],j['eR'],j['hR']); s.cap(q,*j['sR'],-1,j['a']); p['two']>=.5 and not ps and (s.arm(q,j['sL'],j['eL'],j['hL']),s.cap(q,*j['sL'],1,j['a']))
        elif v=='up':
            tr(); s.sword(q,j,p,cos); s.arm(q,j['sR'],j['eR'],j['hR']); s.arm(q,j['sL'],j['eL'],j['hL']); [s.leg(q,l) for l in j['feet']]; s.cap(q,*j['sR'],1,j['a']); s.cap(q,*j['sL'],-1,j['a']); s.body(q,j,p,cos,None,(23,46)); s.drawcape(q,cos); s.body(q,j,p,cos,None,(0,23)); s.hairtail(q,j,cos)
        else:
            s.arm(q,j['sL'],j['eL'],j['hL'],True) if p['two']<.5 else None; s.leg(q,j['feet'][0],True); s.drawcape(q,cos,1.); s.drawhair(q); s.leg(q,j['feet'][1]); s.body(q,j,p,cos); back=p['back']>.5; back and (tr(),s.sword(q,j,p,cos)); back or (tr(),s.sword(q,j,p,cos)); s.arm(q,j['sL'],j['eL'],j['hL'],True) if p['two']>=.5 else None; s.arm(q,j['sR'],j['eR'],j['hR']); s.cap(q,j['sR'][0]-1,j['sR'][1],-1,j['a'])
        if p['stab']>.05: t=math.radians(j['th']); hx,hy=j['hR']; L=112*p['stab']; [q.line([(hx+math.cos(t)*24-math.sin(t)*o_,hy+math.sin(t)*24+math.cos(t)*o_),(hx+math.cos(t)*(L-abs(o_)*5),hy+math.sin(t)*(L-abs(o_)*5))],w,c,'fx',.8) for o_,w,c in((-4,1.2,AUR[2]),(4,1.2,AUR[2]),(0,4.4,AUR[1]),(0,2.6,AUR[3]),(0,1.3,AUR[4]))]
        o=q.o; on=o[...,3]>0
        if cos: o=s.sky(q,j,p)
        else: e=on&(q.l<4)&~np.roll(on,1,0)&(q.l>0)&~q.tx; o[e,:3]=np.clip(o[e,:3]*.6+np.array(H('b4a4ea'))*.4,0,255)
        if p['glow']>.05:
            for h in([j['hL']] if p['glow']<1.5 else [j['hL'],j['hR']]): x,y=FX+h[0],FY+h[1]-3; r=3.2+1.2*math.sin(s.t*1.3); [ink(o,em(W0,H0,x,y,r*u,r*u),c) for u,c in((1.5,AUR[1]),(1.,AUR[3]),(.55,AUR[4]))]; [box(o,x+math.cos(s.t*.7+i*1.57)*8-1,y+math.sin(s.t*.7+i*1.57)*4-1,x+math.cos(s.t*.7+i*1.57)*8+1,y+math.sin(s.t*.7+i*1.57)*4+1,AUR[3]) for i in range(4)]
        if p['fade']>.01: o=s.dissolve(o,p['fade'])
        return o,j
    def dissolve(s,o,f):
        """turns into dark stars that blow away upwards"""
        n=noise2(H0,W0,5,77); Y=np.mgrid[0:H0,0:W0][0]; v=n*.75+np.clip((FY-Y)/110.,0,1)*.25; on=o[...,3]>0; keep=on&(v>f); edge=keep&(v<f+.13); r=o.copy(); r[~keep]=0; r[edge,:3]=AUR[2]; r[edge&(v<f+.05),:3]=AUR[4]; g=rnd(int(f*50)); ys,xs=np.where(on&~keep)
        if len(ys):
            for i in g.randint(0,len(ys),min(70,len(ys))): y=int(ys[i]-g.rand()*46*f); x=int(xs[i]+(g.rand()-.5)*34*f); 0<=y<H0-1 and 0<=x<W0-1 and box(r,x,y,x+g.randint(1,3),y+g.randint(1,3),AUR[g.randint(1,5)])
        return r
    def sky(s,q,j,p):
        """second life: armour and cape are a window into the sky, gold is light, the veins glow"""
        o,l=q.o.copy(),q.l; L=(o[...,:3].astype(float)@[.3,.59,.11])/255.; big_=nebula(H0*2,W0*2,41); dx,dy=(s.t*2)%W0,(s.t)%H0; N=(big_[dy:dy+H0,dx:dx+W0]@[.3,.59,.11])/255.; B=bayer(H0,W0)
        def paint(m,v,cols): m=m&~q.tx; o[m,:3]=ramp_at(cols,v,B,.6)[m]
        paint(l==1,L*1.2+N*.40-.10,NEB[:5]); paint(l==2,L*1.0+N*.60-.02,NEB[:5]); paint(l==5,L*1.4+N*.45+.02,NEB[:5]); paint(l==6,L*1.1+.05,NEB[1:]); o[(l==3)&~q.tx,:3]=np.array(H('c79cff')); paint(l==4,L*.95-.05,[H('4a2c96'),H('8a68da'),H('c0a4f4'),H('e8dcff')])
        st=((l==1)|(l==2)|(l==5))&(np.roll(np.roll(rnd(8).rand(H0,W0)<.010,-dx%W0,1),-dy%H0,0)); o[st,:3]=255
        # the picture lights up too much of him at this size: keep the dark, keep the heart and the face
        tx=q.tx&(l>0)&(l<7); yy,xx=np.mgrid[0:H0,0:W0]; c0=j['ch']; h0=j['hd']; near=np.exp(-(((xx-FX-c0[0])/15.)**2+((yy-FY-c0[1]-6)/19.)**2)); face=((xx-FX-h0[0])/6.)**2+((yy-FY-h0[1])/8.)**2<1; bright=(L>.38)&tx&~face; hot=(L>.72)&tx&~face
        o[bright&~hot,:3]=(o[bright&~hot,:3]*(.50+.34*near[bright&~hot][:,None])).astype(np.uint8); far_=hot&(near<.34); o[far_,:3]=np.array(AUR[2]); mid_=hot&(near>=.34)&(near<.6); o[mid_,:3]=np.array(AUR[3])
        body=(l>0)&(l<7); ch=j['ch']; hz=(ch[0]+(1 if s.v=='right' else 0),ch[1]+7); r=rnd(3+s.t//3)
        def vein(P,w=.9): 
            Q=[P[0]]
            for a,b in zip(P,P[1:]):
                for t in(.33,.66,1.): e=0 if t==1. else 1.4; Q.append((a[0]+(b[0]-a[0])*t+r.uniform(-e,e),a[1]+(b[1]-a[1])*t+r.uniform(-e,e)))
            m=lm(W0,H0,q.P(Q),w,None,False)&body; o[m,:3]=AUR[4] if w>.85 else AUR[3]
        f=j['feet']; c=s.cape.p
        if s.v!='up': vein([hz,j['sR'],j['eR'],j['hR']]); (p['bd']<.5 or s.v!='down') and vein([hz,j['sL'],j['eL'],j['hL']])
        else: vein([j['sR'],j['eR'],j['hR']]); vein([j['sL'],j['eL'],j['hL']])
        on=o[...,3]>0; a=np.pad(on,1); e=body&(~a[:-2,1:-1]|~a[1:-1,:-2]|~a[1:-1,2:]); o[e,:3]=np.clip(o[e,:3]*.45+np.array(AUR[2])*.5,0,255); 
        return o
def play(view,keys,n,cos=False,loop=False,base=None):
    """keys: {frame: (pose changes, easing to get there)} -> list of pictures"""
    base=base or (S0 if view=='right' else D0); ks=sorted(keys); full={}; cur=dict(base)
    for k in ks: d,e=keys[k] if isinstance(keys[k],tuple) else (keys[k],'m'); full[k]=(dict(base,**d),e)
    def at(t):
        a=max([k for k in ks if k<=t],default=ks[0]); b=min([k for k in ks if k>=t],default=ks[-1]); 
        if a==b: return dict(full[a][0])
        q=mixp(full[a][0],full[b][0],ease((t-a)/(b-a),full[b][1])); 
        for f in('trail','back','sw','bd'): q[f]=full[b][0][f]
        return q
    r=Rig(view); out=[]; js=[]
    if loop:
        for i in range(n*2): p=at(i%n); r.cloth(r.joints(p),p,i==0)
    else:
        for i in range(16): p=at(0); r.cloth(r.joints(p),dict(p,vx=p['vx']*(i>8)),i==0)
    r.t=0
    for i in range(n):
        p=at(i); H_=[]
        if p['trail']>.5:
            for u in np.linspace(max(0,i-1.7),i+.02,46): z=at(min(n-1,u)); jj=r.joints(z); H_.append((*jj['hR'],jj['th'],z['ln']))
            # keep the angles running through
            for a in range(1,len(H_)):
                while H_[a][2]-H_[a-1][2]>180: H_[a]=(*H_[a][:2],H_[a][2]-360,H_[a][3])
                while H_[a][2]-H_[a-1][2]<-180: H_[a]=(*H_[a][:2],H_[a][2]+360,H_[a][3])
        o,j=r.frame(p,H_,cos); out.append(o); js.append(j)
    return out,js
if __name__=='__main__':
    ims=[]
    for cs in(0,1):
        for v in('down','right','up'): ims+=play(v,{0:{},3:{}},4,bool(cs))[0][3:]
    o=np.concatenate([i[70:200,80:230] for i in ims[:3]],1); o2=np.concatenate([i[70:200,80:230] for i in ims[3:]],1); q=np.concatenate([o,o2],0); b=cv(q.shape[1],q.shape[0]); b[:]=(98,86,150,255); over(b,q); Image.fromarray(big(b,4)[...,:3]).save('/tmp/wd/p.png')
