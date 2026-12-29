"""Design film of the fight with Vorath: the cosmos without ground and five of his attacks. python3 star_fight.py [still t t ..]. 640 x 360, like the game; he is in pixels of 2."""
import sys,math,os,subprocess,numpy as np,cv2; from multiprocessing import Pool
import star_rig as R, star_boss_maps as V, hollow_folk as HF; import film_kit as F
from scipy.interpolate import PchipInterpolator; from PIL import Image
Wv,Hv=640,360; Q=R.Q; H=lambda s:np.array([int(s[i:i+2],16) for i in(0,2,4)],float); TAU=2*math.pi; ease=lambda t:max(0.,min(1.,t))**2*(3-2*max(0.,min(1.,t)))
BAY=np.tile(F.bayer(8,8),(Hv//16+1,Wv//16+1))[:Hv//2,:Wv//2]
def cosmos(seed=3,hole=True):
    """the place where he lives: sky above, sky below, and far down something that swallows light"""
    h,w=Hv//2,Wv//2; Y,X=np.mgrid[0:h,0:w].astype(float); n=F.fbm(h,w,60,seed)*.6+F.fbm(h,w,24,seed+1)*.4; n2=F.fbm(h,w,48,seed+7)*.7+F.fbm(h,w,14,seed+8)*.3; q=lambda v,k:np.floor(np.clip(v,0,1)*k+BAY*.95)/k; o=np.zeros((h,w,3)); o[:]=H('0a0820'); o+=q((n-.42)*2.4,5)[...,None]*(H('3a1c74')-H('0a0820')); o+=q((n-.58)*3.2,4)[...,None]*(H('8a3cc0')-H('3a1c74'))*.8; o+=q((n2-.56)*2.8,4)[...,None]*(H('1c5a80')-H('0a0820'))*.8; r=np.random.RandomState(seed)
    if hole:
        cx,cy=w*.5,h*.60; d=np.hypot((X-cx)/118.,(Y-cy)/46.); a=np.arctan2((Y-cy)/46.,(X-cx)/118.); g=np.exp(-((d-1)/.13)**2)*(.62+.38*np.sin(a*3+d*9)); o+=q(g,6)[...,None]*(H('b060f0')-H('2a1050')); g=np.exp(-((d-1.0)/.035)**2); o+=q(g,4)[...,None]*H('8a70a0'); o*=np.where(d<.86,.16+.5*q((d-.55)*2.4,4),1.)[...,None]
    for i in range(320): x,y=r.randint(w),r.randint(h); c=[H('ffffff'),H('c8a8ff'),H('8fe0f0')][r.randint(3)]; o[y,x]=c*(.45+.55*r.rand()); r.rand()<.06 and [o.__setitem__((min(h-1,max(0,y+b)),min(w-1,max(0,x+a))),c*.6) for a,b in((1,0),(-1,0),(0,1),(0,-1))]
    return np.repeat(np.repeat(np.clip(o,0,255),2,0),2,1).astype(np.float32)
BG=cosmos(); ME=HF.frames('player_wanderer'); E={}
def track(K):
    cur={**R.REST}; T=[]; v={}; num=[k for k in R.REST]
    for t,p in K: cur={**({**R.REST} if p.get('_new') else cur),**{k:x for k,x in p.items() if k!='_new'}}; T.append(t); [v.setdefault(k,[]).append(np.array(cur[k],float)) for k in num]
    f={k:PchipInterpolator(T,np.array(x),axis=0) for k,x in v.items()}; return lambda t:{k:(float(g(min(max(t,T[0]),T[-1]))) if np.ndim(R.REST[k])==0 else g(min(max(t,T[0]),T[-1]))) for k,g in f.items()}
STAND=dict(_new=1); GUARD=dict(_new=1,A=Q(600,560),B=Q(860,540),sw=-58.,lean=4.,hip=24.,tw=.15)
UPL=dict(_new=1,B=Q(620,190),A=Q(560,420),sw=-158.,lean=-9.,hip=34.,tw=-.4,wind=-.4); DOWNR=dict(_new=1,B=Q(1010,640),A=Q(400,470),sw=34.,lean=16.,hip=70.,tw=.9,wind=.9); BACKL=dict(_new=1,B=Q(700,560),A=Q(520,520),sw=158.,lean=8.,hip=60.,tw=.1,wind=-.7); UPR=dict(_new=1,B=Q(980,170),A=Q(420,440),sw=-52.,lean=-6.,hip=14.,tw=.6,wind=.8); TOP=dict(_new=1,B=Q(800,120),A=Q(770,200),two=1.,sw=-104.,lean=-9.,hip=4.); SLAM=dict(_new=1,B=Q(970,740),A=Q(900,690),two=1.,sw=44.,lean=24.,hip=96.,wind=1.1,tw=.3)
OPEN=dict(_new=1,A=Q(250,150),B=Q(980,330),sw=84.,lean=-7.,head=-9.,hip=6.); REACH=dict(_new=1,A=Q(980,330),B=Q(800,600),sw=120.,lean=8.,tw=.8,hip=30.); SKY_=dict(_new=1,A=Q(300,60),B=Q(900,60),sw=-90.,lean=-7.,head=-14.,hip=0.,wind=-.6)
CUTS=track([(0,GUARD),(.55,UPL),(.95,UPL),(1.07,DOWNR),(1.35,DOWNR),(1.75,BACKL),(2.0,BACKL),(2.12,UPR),(2.4,UPR),(2.85,TOP),(3.25,TOP),(3.37,SLAM),(4.1,SLAM),(4.8,GUARD)])
HOLE=track([(0,GUARD),(.6,OPEN),(1.0,OPEN),(1.2,REACH),(3.6,REACH),(4.6,GUARD)]); STEP=track([(0,GUARD),(.4,dict(GUARD,hip=60.,lean=12.)),(2.0,TOP),(2.3,TOP),(2.42,SLAM),(3.2,SLAM),(4.,GUARD)]); STARS=track([(0,GUARD),(.7,SKY_),(3.4,SKY_),(4.,GUARD)]); SUN=track([(0,GUARD),(.7,SKY_),(6.4,SKY_),(7.,GUARD)]); CALM=track([(0,STAND),(2.2,STAND),(3.,GUARD)])
SCENES=[('stand',3.,CALM,0),('cuts',4.8,CUTS,0),('hole',4.8,HOLE,0),('step',4.2,STEP,0),('stars',4.4,STARS,0),('sun',7.2,SUN,1)]
def glow(o,x,y,r,c,a=1.,ry=None):
    ry=ry or r; x0,x1,y0,y1=int(max(0,x-r)),int(min(Wv,x+r)),int(max(0,y-ry)),int(min(Hv,y+ry))
    if x1<=x0 or y1<=y0: return
    Y,X=np.mgrid[y0//2*2:y1,x0//2*2:x1]; X2,Y2=X//2*2,Y//2*2; v=np.clip(1-np.hypot((X2-x)/r,(Y2-y)/ry),0,1); v=np.floor(v*5+BAY[(Y//2)%BAY.shape[0],(X//2)%BAY.shape[1]]*.95)/5*a; o[y0//2*2:y1,x0//2*2:x1]+=v[...,None]*np.array(c)
def ring(o,x,y,r,c,w=2,a=1.,sq=.45,dash=0):
    n=int(max(24,r*1.6)); 
    for i in range(n):
        if dash and (i//dash)%2: continue
        t=i/n*TAU; X,Y=int(x+math.cos(t)*r)//2*2,int(y+math.sin(t)*r*sq)//2*2
        if 0<=X<Wv-w and 0<=Y<Hv-w: o[Y:Y+w,X:X+w]=o[Y:Y+w,X:X+w]*(1-a)+np.array(c)*a
def star(o,x,y,l,c=(255,240,255),a=1.):
    x,y=int(x)//2*2,int(y)//2*2
    for d in range(0,int(l),2):
        for dx,dy in((d,0),(-d,0),(0,d),(0,-d),(d//3,d//3),(-d//3,d//3),(d//3,-d//3),(-d//3,-d//3)):
            X,Y=(x+dx)//2*2,(y+dy)//2*2
            if 0<=X<Wv-2 and 0<=Y<Hv-2: k=a*(1-d/max(1,l))**.5; o[Y:Y+2,X:X+2]=o[Y:Y+2,X:X+2]*(1-k)+np.array(c)*k
def line(o,p,q,c,w=2,a=1.,dash=0):
    n=int(max(abs(q[0]-p[0]),abs(q[1]-p[1]))//2)+1
    for i in range(n+1):
        if dash and (i//dash)%2: continue
        X,Y=int(p[0]+(q[0]-p[0])*i/n)//2*2,int(p[1]+(q[1]-p[1])*i/n)//2*2
        if 0<=X<Wv-w and 0<=Y<Hv-w: o[Y:Y+w,X:X+w]=o[Y:Y+w,X:X+w]*(1-a)+np.array(c)*a
def put(o,im,x,y,a=1.,tint=None):
    h,w=im.shape[:2]; x,y=int(x),int(y); x0,y0=max(0,x),max(0,y); x1,y1=min(Wv,x+w),min(Hv,y+h)
    if x1<=x0 or y1<=y0: return
    z=im[y0-y:y1-y,x0-x:x1-x]; m=z[...,3]>0; c=z[...,:3].astype(np.float32); c=c if tint is None else c*(1-tint[1])+np.array(tint[0])*tint[1]; t=o[y0:y1,x0:x1]; t[m]=t[m]*(1-a)+c[m]*a
def boss(o,p,x,y,sky=0,t=0.,a=1.,squash=1.,trail=None,flip=False,tint=None,mirror=.26):
    p=dict(p); p['ph']=t*4.2; p['halo']=5*math.sin(t*1.3); im=V.rgba(R.picture(p,bool(sky),trail)); im=np.repeat(np.repeat(im,2,0),2,1); fx,fy=R.OX*2,R.OY*2
    if flip: im=im[:,::-1]; fx=im.shape[1]-fx
    if squash<1: w=max(2,int(im.shape[1]*squash)); im=cv2.resize(im,(w,im.shape[0]),interpolation=cv2.INTER_NEAREST); fx=int(fx*squash)
    if mirror: m=im[::-1][:120].copy(); k=np.arange(m.shape[0])//2; m[(k%3==2)]=0; put(o,m,x-fx+2*math.sin(t*3),y-(im.shape[0]-fy)+4,mirror*a)
    put(o,im,x-fx,y-fy,a,tint)
def me(o,x,y,d,t,run=True,a=1.):
    L=ME[('run_' if run else 'idle_')+d]; im=L[int(t*(12 if run else 5))%len(L)]; h,w=im.shape[:2]; r=(t*2.4)%1; run and ring(o,x,y,8+r*16,(150,110,230),2,.5*(1-r)); m=im[::-1].copy(); m[::3]=0; put(o,m,x-w//2,y-2,.22*a); put(o,im,x-w//2,y-h+4,a)
SPOTS=[(150,250),(238,296),(330,228),(420,304),(508,236),(560,300),(96,316),(210,206),(470,180)]; LK=[(0,1),(1,2),(2,3),(3,4),(4,5),(1,6),(0,7),(7,2),(4,8)]
def pathp(P,t):
    for (a,p,d),(b,q,_) in zip(P,P[1:]):
        if a<=t<b: k=(t-a)/(b-a); return p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k,d,abs(p[0]-q[0])+abs(p[1]-q[1])>4
    return *P[-1][1],P[-1][2],False
def frame(i,fps=20):
    t=i/fps
    for n,L,f,sky in SCENES:
        if t<L: break
        t-=L
    else: t=L-.01
    o=BG.copy(); T=i/fps; bx,by=250,268; shake=0.; r=np.random.RandomState(i)
    for a in(0,1): star(o,40+((a*317+T*9)%600),60+a*90+20*math.sin(T+a),8,(200,170,255),.5)
    ring(o,320,250,300,(120,80,200),2,.35,.34,2)
    tr=lambda f,t0:[tuple(map(lambda v:v,R.tip(f(max(0,t0-.085*(1-j/19.)))))) for j in range(20)]
    if n=='stand':
        boss(o,f(t),bx,by,0,T); me(o,470,296,'left',T,False); a=ease((t-.5)*2)*ease((2.9-t)*3)
    elif n=='cuts':
        P=[(0,(400,296),'left'),(.6,(400,296),'right'),(1.5,(520,318),'up'),(2.2,(560,220),'up'),(2.8,(570,180),'left'),(3.5,(520,168),'left'),(4.4,(440,176),'left'),(4.8,(420,190),'left')]
        for h,(p,q) in((1.07,((250,300),(540,330))),(2.12,((300,190),(580,262))),(3.37,((330,268),(600,268)))):
            if h-.42<t<h: line(o,p,q,(200,150,255),2,.6,3)
            if h<=t<h+.75: k=(t-h)/.75; line(o,p,q,(255,235,255),4,1-k*.3); line(o,(p[0],p[1]+4),(q[0],q[1]+4),(160,80,250),2,.8)
            if h+.75<=t<h+1.15:
                k=(t-h-.75)/.4; [ (glow(o,p[0]+(q[0]-p[0])*j/7.,p[1]+(q[1]-p[1])*j/7.-10,34*(1-k*.4),(210,130,255),1-k),star(o,p[0]+(q[0]-p[0])*j/7.,p[1]+(q[1]-p[1])*j/7.-18*k,26*(1-k)+4,a=1-k)) for j in range(8)]; shake=4*(1-k)
        fast=any(h-.10<t<h+.05 for h in(1.07,2.12,3.37)); boss(o,f(t),bx+30*ease((t-.9)*4)+34*ease((t-3.2)*5),by,0,T,trail=tr(f,t) if fast else None); x,y,d,m=pathp(P,t); me(o,x,y,d,T,m)
    elif n=='hole':
        hx=350+90*ease((t-1.25)*.9); hy=230; g=ease((t-1.2)*1.4)*(1-ease((t-3.9)*3)); P=[(0,(470,300),'left'),(.8,(470,300),'right'),(2.4,(596,318),'right'),(3.8,(604,318),'right'),(4.8,(560,310),'left')]
        boss(o,f(t),bx-30,by,0,T)
        if g>0:
            rr=54*g; glow(o,hx,hy,rr*2.5,(120,50,220),.7,rr*1.9); Y,X=np.mgrid[0:Hv//2,0:Wv//2]*2.; d=np.hypot(X-hx,Y-hy); a=np.arctan2(Y-hy,X-hx); m=(d<rr*1.75)&(d>rr*.9)&(np.sin(a*3+d*.12-T*9)>.35); m=np.repeat(np.repeat(m,2,0),2,1); o[m]=(200,120,255); m=np.repeat(np.repeat((d<rr*1.02)&(d>rr*.86),2,0),2,1); o[m]=(255,225,255); m=np.repeat(np.repeat(d<=rr*.86,2,0),2,1); o[m]=(6,3,16)
            for j in range(46): a=j*2.4+T*.6; q=((j*37)%100/100.-T*.8)%1.; dd=rr+q*230; X=hx+math.cos(a+q*1.4)*dd; Yy=hy+math.sin(a+q*1.4)*dd*.7; line(o,(X,Yy),(X+math.cos(a+q*1.4)*10,Yy+math.sin(a+q*1.4)*7),(190,150,255),2,.7*(1-q))
        elif 0.6<t<1.25: k=(t-.6)/.65; [star(o,bx+90+math.cos(a+T*5)*60*(1-k),160+math.sin(a+T*5)*50*(1-k),8) for a in(0,1.6,3.1,4.7)]; glow(o,bx+90,160,40*k,(170,90,255),.9)
        x,y,d,m=pathp(P,t); me(o,x,y,d,T,True)
    elif n=='step':
        rifts=[(150,266),(470,214),(520,306)]; P=[(0,(400,290),'left'),(.9,(400,290),'up'),(1.7,(340,206),'left'),(2.6,(230,190),'left'),(3.4,(160,196),'left'),(4.2,(150,200),'left')]; q=ease((t-.4)*3.4)
        for j,(x,y) in enumerate([(bx,by)]+rifts):
            k=ease((t-(.25 if j==0 else .75+.12*j))*5)*(1-ease((t-(1.0 if j==0 else 2.1 if j!=2 else 2.6))*4))
            if k>0:
                hh=int(150*k); w=(15 if j!=2 else 20)*k; [o.__setitem__((slice(max(0,y-hh+u),max(0,y-hh+u+2)),slice(int(max(0,x-w*v))//2*2,int(max(0,x+w*v))//2*2)),(255,240,255) if v<.0 else (24,10,52)) for u in range(0,hh,2) for v in(math.sin(u/hh*math.pi),)]; [line(o,(x+s_*w*math.sin(u/hh*math.pi),y-hh+u),(x+s_*w*math.sin(u/hh*math.pi)+1,y-hh+u+2),(236,190,255) if j!=2 or int(T*16)%2 else (255,255,255),2) for u in range(0,hh,2) for s_ in(-1,1)]; glow(o,x,y-hh/2,60*k,(130,60,220) if j!=2 else (220,140,255),.6*k,90*k); r2=np.random.RandomState(j); [o.__setitem__((slice(yy,yy+2),slice(xx,xx+2)),(255,255,255)) for xx,yy in((int(x+r2.uniform(-w,w)*.6)//2*2,int(y-hh*r2.uniform(.2,.8))//2*2) for _ in range(9))]
        if t<.75: boss(o,f(t),bx,by,0,T,1.,max(.02,1-q))
        elif t>1.55: k=ease((t-1.55)*5); boss(o,f(t),470-40*0,214+40,0,T,1.,max(.02,k),tr(f,t) if 2.3<t<2.46 else None,True)
        if 2.40<t<3.1: k=(t-2.42)/.68; ring(o,350,262,20+130*max(0,k),(240,200,255),4,1-max(0,k)); glow(o,350,250,80,(180,100,255),1-max(0,k)); shake=6*(1-max(0,k))
        x,y,d,m=pathp(P,t); me(o,x,y,d,T,m)
    elif n=='stars':
        P=[(0,(400,290),'left'),(.9,(400,290),'left'),(1.7,(372,264),'left'),(3.3,(372,264),'down'),(4.4,(372,264),'down')]; boss(o,f(t),bx-10,by-46,0,T)
        for j,(x,y) in enumerate(SPOTS):
            if t>.8+j*.08: k=.55+.45*math.sin(T*9+j); ring(o,x,y,14,(180,120,255),2,.9); star(o,x,y-2,9,a=k)
        for j,(a,b) in enumerate(LK):
            if t>1.4+j*.06 and t<2.7: line(o,SPOTS[a],SPOTS[b],(170,120,250),2,.75,3)
            if 2.7<=t<3.5: k=(t-2.7)/.8; line(o,SPOTS[a],SPOTS[b],(255,240,255),6,1-k); line(o,(SPOTS[a][0],SPOTS[a][1]+6),(SPOTS[b][0],SPOTS[b][1]+6),(170,80,255),4,1-k)
        if 2.55<t<3.5:
            for j,(x,y) in enumerate(SPOTS): k=(t-2.55)/.95; h=int(240*(1-ease(k*1.2-.2))); [o.__setitem__((slice(max(0,y-h),y),slice(max(0,x-w),x+w)),o[max(0,y-h):y,max(0,x-w):x+w]*(1-a)+np.array(c)*a) for w,c,a in((10,(150,70,250),.7*(1-k)),(4,(255,235,255),1-k))]; glow(o,x,y,40,(200,120,255),1-k,20)
            shake=5*max(0,1-(t-2.55)/.5)
        x,y,d,m=pathp(P,t); me(o,x,y,d,T,m)
    else:
        P=[(0,(430,300),'left'),(1.4,(430,300),'right'),(2.4,(488,318),'right'),(5.6,(488,318),'left'),(7.2,(470,306),'left')]; g=ease((t-.4)*1.2); sx,sy=320,62; rr=46*g; rocks=[(140,270),(452,280),(300,330)]
        dark=.86*ease(t*2.2); lit=ease((t-3.2)*6)*(1-ease((t-5.4)*2)); boss(o,f(t),320,250,1,T)
        x,y,d,m=pathp(P,t); L=np.zeros((Hv//2,Wv//2)); Y,X=np.mgrid[0:Hv//2,0:Wv//2]*2.; L+=np.clip(1.15-np.hypot(X-x,(Y-y+20)*1.1)/92.,0,1); L+=np.clip(.9-np.hypot(X-330,(Y-150)*.8)/150.,0,1)*.95; k=np.clip(1-dark*(1-np.clip(np.floor(np.clip(L,0,1)*5+BAY*.9)/5,0,1)),0,1)
        if lit>0:
            a=np.arctan2(Y-sy,X-sx); d2=np.hypot(X-sx,Y-sy); sh=np.zeros_like(a,bool)
            for x0,y0 in rocks: b=math.atan2(y0-14-sy,x0-sx); w=math.atan2(26,math.hypot(x0-sx,y0-sy)); sh|=(np.abs(a-b)<w)&(d2>math.hypot(x0-sx,y0-sy)-6)
            v=np.where(sh,0,1)*lit*(.72+.28*np.sin(a*40+T*20))
        o*=np.repeat(np.repeat(k,2,0),2,1)[...,None]
        for x0,y0 in rocks: q=int(3*math.sin(T*2+x0)); w0=30; [line(o,(x0-w0+abs(u)*.6,y0-u*1-24+q),(x0+w0-abs(u)*.6,y0-u-24+q),(62,54,98) if u<6 else (96,84,140) if u<14 else (150,138,190),2) for u in range(-22,20,2)]; ring(o,x0,y0+10,22,(90,60,150),2,.6)
        if lit>0: v2=np.repeat(np.repeat(np.floor(v*4+BAY*.9)/4,2,0),2,1)[...,None]; o=o*(1-v2*.75)+np.array((236,190,255.))*v2*.75; shake=3*lit
        if g>0: glow(o,sx,sy,rr*2.6,(150,70,240),.8+.5*lit); m=np.repeat(np.repeat(np.hypot(X-sx,Y-sy)<rr*1.12,2,0),2,1); o[m]=(255,220,255); m=np.repeat(np.repeat(np.hypot(X-sx,Y-sy)<rr,2,0),2,1); o[m]=(5,2,14)
        x,y,d,mv=pathp(P,t); me(o,x,y,d,T,mv)
    if shake>.4: o=np.roll(o,(int(r.uniform(-shake,shake))//2*2,int(r.uniform(-shake,shake))//2*2),(0,1))
    return np.clip(o,0,255).astype(np.uint8)
TOTAL=sum(s[1] for s in SCENES)
if __name__=='__main__':
    if len(sys.argv)>2: 
        I=[frame(int(float(t)*20)) for t in sys.argv[2:]]; c=3; o=np.zeros((-(-len(I)//c)*364,c*644,3),np.uint8); [o.__setitem__((slice(i//c*364,i//c*364+360),slice(i%c*644,i%c*644+640)),a) for i,a in enumerate(I)]; Image.fromarray(o).save('/tmp/k4/sf.png'); sys.exit()
    n=int(TOTAL*20); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','20','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','/tmp/k4/star_fight.mp4'],stdin=subprocess.PIPE)
    with Pool(2) as pool:
        for a in pool.imap(frame,range(n),4): p.stdin.write(np.repeat(np.repeat(a,2,0),2,1).tobytes())
    p.stdin.close(); p.wait(); print(n,'pictures')
