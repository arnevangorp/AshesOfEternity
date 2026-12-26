"""Pieces for level 3, place 1: the field of the great sword. Giant blade, broken banners, spears, graves, the two who weep. No picture is read."""
from lily_kit import *
import terrain as TR
MAR=ramp('6a5672','94829a','bcaab6','dccfce','f6eee2'); PLM=ramp('3a2048','5c3060','854a76','b06f94','d79fb4'); EAR=ramp('6b5a62','8a7474','a68d84','bfa696','d6bfa8'); STL=ramp('34304e','565478','8486a6','b8bcd0','eceef6')
def lily(o,cx,cy,s,c,shade=None):
    """the sign of the fallen kingdom"""
    h,w=o.shape[:2]; A=o[...,3]>0; q_=lambda p:[(cx+a*s,cy+b*s) for a,b in p]; big=s>=.8
    m=F.pm(w,h,q_([(0,-13.5),(3.1,-8),(1.9,-3),(1.5,1),(-1.5,1),(-1.9,-3),(-3.1,-8)]))
    for k in(-1,1): m|=F.lm(w,h,q_([(k*1.6,1),(k*2.6,-3.4),(k*5.4,-7),(k*8.6,-6.4),(k*8.8,-3.2),(k*7,-2.2)]),3.4*s,2.*s); big and m.__ior__(F.lm(w,h,q_([(k*.6,3),(k*2.4,5.4),(k*4.6,6.4)]),2.2*s,1.4*s))
    m|=F.pm(w,h,q_([(-1.2,2),(1.2,2),(.4,8.5),(-.4,8.5)]),False); m[int(round(cy+.4*s)):int(round(cy+2.6*s))+1,int(round(cx-4.6*s)):int(round(cx+4.6*s))+1]=True; m&=A
    if shade is not None: q=np.roll(m,1,0)|np.roll(m,1,1); q&=A&~m; o[q,:3]=np.array(shade)
    o[m,:3]=np.array(c)
def bigsword(h=292,tilt=11):
    """a blade as high as a tower, driven into the ground a thousand years ago. It leans"""
    W=210; H_=h+12; o=cv(W,H_); a=math.radians(tilt); u=np.array((math.sin(a),-math.cos(a))); v=np.array((math.cos(a),math.sin(a))); b=np.array((74.,h-16.)); Y,X=grid(o); P=lambda s,t:tuple(b+v*s+u*t); L=h*.97
    mk=lambda p,sm=False:F.pm(W,H_,[P(*q) for q in p],sm); S_=(X-b[0])*v[0]+(Y-b[1])*v[1]; T_=(X-b[0])*u[0]+(Y-b[1])*u[1]; g=L*.625
    bl=mk([(-27,-30),(-25,g),(25,g),(27,-30)]); r=rnd(4); n=clump(H_,W,5,3)
    lt=bl&(S_<-3); rt=bl&(S_>=3); mid=bl&~lt&~rt; tone(o,lt,.80-T_/L*.0+(n-.5)*.14-(T_<30)*.12,MAR,3,.10); tone(o,rt,.42+(n-.5)*.14-(T_<30)*.12,MAR,4,.10); tone(o,mid,np.full_like(S_,.20,dtype=float),MAR,5,.06)
    e=bl&(np.abs(S_+4)<1.1); o[e]=(*MAR[4],255); e=bl&(S_<-21.5); o[e]=(*MAR[4],255); e=bl&(S_<-19.6)&(S_>=-21.5); o[e]=(*MAR[2],255); e=bl&(S_>21.5); o[e]=(*MAR[0],255); e=bl&(S_>19.6)&(S_<=21.5); o[e]=(*MAR[2],255)
    for t in(34,66,104,140):                                         # courses: the blade was built, not forged
        e=bl&(np.abs(T_-t-S_*.12)<.8)&(n>.18); o[e]=(*MAR[1],255); e=bl&(np.abs(T_-t+1.5-S_*.12)<.7)&(S_<0)&(n>.4); o[e]=(*MAR[4],255)
    t=o.copy(); [lily(t,*P(0 if k%2 else -1,q),1.5,MAR[4],MAR[0]) for k,q in enumerate((52,88,124,158))]; k=(t!=o).any(2)&bl; o[k]=t[k]
    for x0,t0 in((-26,72),(26,118),(-26,146),(26,40)):               # bites out of the edge, long cracks
        m=mk([(x0*1.1,t0-6),(x0*.72,t0),(x0*1.1,t0+8)]); o[m]=0
        x,y=P(x0*.7,t0); 
        for j in range(26): dot(o,int(x),int(y),MAR[0]); x+=(-1 if x0>0 else 1)*r.randint(0,2); y+=r.randint(0,2)
    # guard, grip, pommel: old gold
    gd=mk([(-72,g-4),(-76,g+8),(-60,g+15),(-30,g+17),(0,g+22),(30,g+17),(60,g+15),(76,g+8),(72,g-4),(58,g+2),(28,g-1),(0,g-10),(-28,g-1),(-58,g+2)],True); G3=ramp('7a5a50','ab8464','d2ad78','eed49c','fff2cc')
    gr=mk([(-9,g+14),(-7.5,g+66),(7.5,g+66),(9,g+14)]); tone(o,gr,.56-S_/22.+np.where((T_+S_*.8)%11<2.4,-.30,0),G3,6,.08)
    pm_=np.hypot(S_,T_-g-78)<15; tone(o,pm_,.66-S_/34.+(T_-g-78)/60.,G3,8,.08); q=np.hypot(S_,T_-g-78); e=pm_&(np.abs(q-9)<1.1); o[e]=(*G3[0],255); e=mk([(-10,g+61),(10,g+61),(10,g+68),(-10,g+68)]); tone(o,e,.7-S_/26.,G3,2,.05)
    tone(o,gd,.62-S_/170.+(T_-g)/40.,G3,7,.10); e=gd&~np.roll(gd,1,0); o[e]=(*G3[4],255); e=gd&~np.roll(gd,-1,0); o[e]=(*G3[0],255)
    for s_ in(-1,1): q=np.hypot(S_-s_*69,T_-g-3); m=q<10.5; tone(o,m,.6-S_/170.+(T_-g)/36.,G3,9,.08); o[m&(np.abs(q-6)<1.2)]=(*G3[0],255); o[m&(q<2.2)]=(*G3[0],255)
    dm=mk([(0,g-9),(-13,g+7),(0,g+23),(13,g+7)]); tone(o,dm,.8-(S_/26.),G3,3,.05); e=dm&~ndi.binary_erosion(dm,np.ones((3,3))); o[e]=(*G3[0],255); dm=mk([(0,g-1),(-6,g+7),(0,g+15),(6,g+7)]); o[dm]=(*PLM[3],255); o[dm&(S_<0)]=(*PLM[4],255)
    for s_,k in((-52,1),(38,2),(60,3)): c=ragcloth(16,46,k); x,y=P(s_,g); paste(o,c,x-c.shape[1]//2,y+2)
    for s_,t0,L_ in((-7,g+60,60),(8,g+62,44),(-60,g+4,40),(-24,g+4,70),(20,g+4,56),(66,g+4,26),(-22,130,60),(24,150,50),(-14,90,40)):      # ivy
        x,y=P(s_,t0)
        for j in range(L_): c=MOSS[r.randint(3)]; ax=int(x+math.sin(j*.3+s_)*2); dot(o,ax,int(y+j),c); (j%3==0) and [dot(o,ax+d,int(y+j)+(abs(d)==2),MOSS[r.randint(1,3)]) for d in(-2,-1,1,2)]
    moss(o,7,26); y=h+10
    for i,(x,dy,fw,sw,hh) in enumerate(((12,-14,20,8,34),(120,-14,20,9,28),(34,-10,15,6,46),(100,-10,17,8,40),(20,-2,18,8,20),(44,-1,20,8,14),(70,0,22,9,18),(98,0,18,8,14),(124,-3,16,7,18),(6,-4,12,5,12))): box(o,x,y+dy,fw,sw,hh,i+3,4,i%2,14); 
    moss(o,17,10); tufts(o,3,16); return outline(o)
def ragcloth(w=16,h=40,seed=1,sign=False,c=PLM):
    o=cv(w+4,h+4); r=rnd(seed); lens=[h-abs((x+seed*3)%9-4)*2-r.randint(0,5) for x in range(w)]
    for x in range(w):
        for y in range(max(4,lens[x])): f=math.sin(x*.75+y*.05+seed); k=2 if f>-.2 else 1; k=3 if f>.72 else k; k=max(0,k-(y>h*.72)); dot(o,2+x+int(math.sin(y*.12+seed)*1.2),y,c[k])
    for _ in range(3): x,y=r.randint(3,w),r.randint(int(h*.45),int(h*.9)); o[y:y+r.randint(3,7),x:x+r.randint(1,3)]=0
    rect(o,2,0,w+2,1,c[4])
    if sign: lily(o,2+w/2,h*.44,w/20,THATCH[3])
    return o
def tornbanner(tilt=6,h=74,seed=1,w=24):
    """a banner nobody carried home"""
    W=90; o=cv(W,h+6); a=math.radians(tilt); y=h+4; x=W/2-math.tan(a)*h*.5; tx=x+math.sin(a)*h; ty=y-math.cos(a)*h
    m=F.lm(W,h+6,[(x,y),(tx,ty)],3.2,3.2,False); o[m]=(*WOOD[2],255); e=m&~np.roll(m,1,1); o[e]=(*WOOD[3],255); c=ragcloth(w,int(h*.62),seed,True)
    by=ty+7; bx=tx-math.sin(a)*7; line(o,(bx-w/2-3,by+math.sin(a)*(w/2)),(bx+w/2+3,by+math.sin(a)*-(w/2)*.4),WOOD[3],2); t=o.copy(); paste(t,c,int(bx-w/2-2),int(by+1)); o=t
    rect(o,tx-2,ty-3,tx+2,ty+1,GLD[2]); dot(o,int(tx),int(ty)-4,GLD[4]); rect(o,x-4,y-2,x+5,y+1,EAR[1]); return outline(o)
def spearstuck(tilt=14,h=52,broken=False,seed=1):
    W=46; o=cv(W,h+5); a=math.radians(tilt); y=h+3; x=W/2-math.sin(a)*h/2; tx=x+math.sin(a)*h; ty=y-math.cos(a)*h; m=F.lm(W,h+5,[(x,y),(tx,ty)],2.4,2.2,False); o[m]=(*WOOD[2],255); e=m&~np.roll(m,1,1); o[e]=(*WOOD[4],255)
    if not broken: p=F.pm(W,h+5,[(tx-3+math.sin(a)*2,ty+3),(tx+math.sin(a)*9,ty-7),(tx+3+math.sin(a)*2,ty+3)],False); o[p]=(*STL[3],255); o[p&(np.mgrid[0:h+5,0:W][1]>tx+1)]=(*STL[1],255); rect(o,tx-2,ty+3,tx+2,ty+5,GLD[2])
    else: dot(o,int(tx)+1,int(ty)-2,WOOD[4]); dot(o,int(tx)-1,int(ty)-1,WOOD[4])
    if seed%2: c=ragcloth(7,13,seed); paste(o,c,int(tx-math.sin(a)*8)-4,int(ty)+8)
    rect(o,x-3,y-1,x+4,y+1,EAR[1]); return outline(o)
def bladestuck(tilt=-10,h=38):
    W=34; o=cv(W,h+5); a=math.radians(tilt); y=h+3; x=W/2-math.sin(a)*h/2; q=lambda t,s=0:(x+math.sin(a)*t+math.cos(a)*s,y-math.cos(a)*t+math.sin(a)*s); g=h*.66
    m=F.pm(W,h+5,[q(0,-2.2),q(g,-2.8),q(g,2.8),q(0,2.2)],False); o[m]=(*STL[3],255); m2=F.pm(W,h+5,[q(0,.3),q(g,.3),q(g,2.8),q(0,2.2)],False); o[m2]=(*STL[1],255); line(o,q(g,-6),q(g,6),GLD[2],2); line(o,q(g),q(g+9),TRUNK[1],2); a_=q(g+10); rect(o,a_[0]-1,a_[1]-1,a_[0]+2,a_[1]+2,GLD[3]); rect(o,x-3,y-1,x+4,y+1,EAR[1]); return outline(o)
def wheel():
    o=cv(44,42); Y,X=grid(o); d=np.hypot((X-21.5)/1.,(Y-20.5)*1.03); m=(d<19)&(d>13.5); tone(o,m,.6-(X-21)/60.-(Y-20)/60.,WOOD,2,.1)
    for k in range(4): an=k*math.pi/4+.2; line(o,(21-math.cos(an)*14,20-math.sin(an)*14),(21+math.cos(an)*14,20+math.sin(an)*14),WOOD[2],3); line(o,(21-math.cos(an)*14,19-math.sin(an)*14),(21+math.cos(an)*14,19+math.sin(an)*14),WOOD[3],1)
    e=(np.abs(d-18.4)<.8); o[e]=(*IRN[2],255); m=d<4.6; o[m]=(*WOOD[3],255); o[d<2]=(*IRN[1],255); o[38:,:]=0; rect(o,9,37,34,39,EAR[1]); return outline(o)
def shieldlost(seed=0):
    o=cv(26,26); Y,X=grid(o); m=(((X-12.5)/11.5)**2+((Y-13)/11.)**2<1); tone(o,m,.6-(X-12)/40.-(Y-12)/40.,[STL[0],STL[1],PLM[2],PLM[3],PLM[3]] if seed==0 else STL,3,.08); q=((X-12.5)/11.5)**2+((Y-13)/11.)**2; e=m&(q>.74); o[e]=(*STL[3],255); o[e&(X+Y>27)]=(*STL[1],255); lily(o,12.5,15,.72,GLD[3] if seed==0 else STL[4]); 
    if seed: o[(X>16)&(Y<9)]=0
    o[23:,:]=0; return outline(o)
def helmets():
    o=cv(42,22); Y,X=grid(o)
    for x,s in((10,0),(28,1)): m=(((X-x)/8.)**2+((Y-13)/8.5)**2<1)&(Y<19); tone(o,m,.7-(X-x)/26.-(Y-12)/40.,STL,x,.08); rect(o,x-6,13,x+7,15,STL[0]); rect(o,x-1,13,x+1,19,STL[0]); s and [rect(o,x-1+k//3,3-k//4+2,x+1+k//2,6,PLM[3]) for k in range(6)]
    return outline(o)
def tomb(kind=0,seed=1):
    """headstones with the lily; the names are gone"""
    w,h=((34,62),(24,34),(22,24),(30,50))[kind]; o=cv(w+16,h+8); y=h+6; box(o,2,y,w+4,8,7,seed,3,0,0)
    if kind<2:
        m=F.pm(w+16,h+8,[(5,y-7),(5,y-h*.72),(5+w*.12,y-h*.9),(5+w*.42,y-h),(5+w*.72,y-h*.9),(w-1,y-h*.72),(w-1,y-7)],False); sd=np.zeros_like(m); [sd.__ior__(np.roll(np.roll(m,-(k+1)//2,0),k,1)) for k in range(1,7)]; o[sd&~m]=(*P_[1],255); Y,X=grid(o); tone(o,m,.72-(X-5)/w*.26-(Y-y+h)/h*.14,P_[1:],seed,.14,3); e=m&~np.roll(m,1,1); o[e]=(*P_[4],255); e=m&~np.roll(m,1,0); o[e]=(*P_[4],255)
        lily(o,5+(w-6)/2,y-h*.42,w/26,P_[4],P_[0]); [rect(o,9,y-13-k*4,w-6-(k*3)%7,y-12-k*4,P_[1]) for k in range(2)] if kind==0 else None
    elif kind==2: box(o,6,y-6,14,6,h-10,seed,0,0,0); [rect(o,6+k*2,y-h+2-(k*7)%5,8+k*2,y-h+6,P_[3]) for k in range(7)]
    else: box(o,8,y-6,16,8,h-12,seed,5,1,12); lily(o,16,y-h*.42,.9,P_[4],P_[0])
    moss(o,seed+2,4); tufts(o,seed+4,4); return outline(o)
def weepers():
    """two hooded figures of stone on their knees, face to face under an arch"""
    w,h=150,142; o=cv(w,h); y=h-2; box(o,8,y,122,12,8,2,4,0,0); a=arch(66,104,22,4); paste(o,a,w//2-a.shape[1]//2-2,y-6-a.shape[0]); Y,X=grid(o); cx=w/2-4
    lb,_=ndi.label((o[...,3]==0)&(Y<y-5)); bk=lb==lb[y-40,int(cx)]; tone(o,bk,.32+(Y-40)/320.,[H('2c2648'),H('3d365e'),H('524a76')],6,.10); t=o.copy(); lily(t,cx,y-58,2.4,P_[2],H('2c2648')); o=t
    for s_ in(-1,1):
        q=lambda p:[(cx+s_*a,y-9-b) for a,b in p]; m=F.pm(w,h,q([(30,0),(31,14),(27,30),(20,40),(13,43),(8,38),(9,30),(12,24),(8,16),(4,9),(5,0)])); tone(o,m,.60-(X-cx-s_*18)/34.-(Y-y+30)/110.,ST[1:],8+s_,.10); e=m&~np.roll(m,1,0); o[e]=(*ST[5],255)
        for p in(((25,30),(23,14),(27,1)),((19,34),(16,18),(18,1)),((13,20),(11,8),(12,1))): z=F.lm(w,h,q(p),1.2,2.); o[z&m]=(*ST[1],255)
        z=F.pm(w,h,q([(8,38),(7,33),(10,30),(13,33),(12,38)])); o[z]=(*ST[0],255); z=F.pm(w,h,q([(12,24),(3,22),(2,18),(6,17),(13,19)])); tone(o,z,np.full(z.shape,.8),ST[1:],3,.1)
    rect(o,cx-3,y-26,cx+3,y-14,FIRE[2]); rect(o,cx-2,y-30,cx+2,y-22,FIRE[3]); rect(o,cx-1,y-28,cx+1,y-18,FIRE[4]); box(o,int(cx)-6,y-7,11,3,5,4,2,0,0); moss(o,5,16); tufts(o,7,10); return outline(o)
def mound(k,seed=1,deep=0):
    """a fresh grave with a stone at its head. k = 0 shut, 1 and 2 half dug, 3 open and empty"""
    w,h=70,58; o=cv(w,h); Y,X=grid(o); t=tomb(1,seed); paste(o,t[:-2],w//2-t.shape[1]//2+2,0); cx,cy=w/2,h-17
    d=((X-cx)/29.)**2+((Y-cy)/13.)**2; m=d<1; E_=ramp('3c2c44','57404e','775a5c','99776a','b8977e'); n=clump(h,w,seed+5,2)
    if k==0: m=(((X-cx)/29.)**2+((Y-cy+(X-cx)**2*0-(4))/16.)**2<1)&(Y<cy+13); tone(o,m,.70-(Y-cy+13)/34.+(n-.5)*.4-(X-cx)/110.,E_,seed,.2); e=m&~np.roll(m,1,0); o[e]=(*E_[4],255)
    else:
        for s_ in(-1,1): z=(((X-cx-s_*27)/(6+k*2.4))**2+((Y-cy-2)/(6+k*1.6))**2<1); tone(o,z,.66-(Y-cy)/26.+(n-.5)*.4,E_,seed+s_,.2)
        f=[0,.55,.78,1][k]; z=((X-cx)/(24*f+3))**2+((Y-cy)/(10*f+2))**2<1; tone(o,z,.24+(Y-cy)/40.+(n-.5)*.14,[H('1c1430'),H('2c2140'),H('42304a'),H('5c4452')],seed,.1); e=z&~np.roll(z,-1,0); o[e]=(*E_[3],255)
    return outline(o)
def stonegrave():
    """a grave with a rim of blocks, open"""
    w,h=126,74; o=cv(w,h); Y,X=grid(o); A=(14,18); B=(w-14,h-14); m=(X>=A[0])&(X<B[0])&(Y>=A[1])&(Y<B[1]); tone(o,m,.05+(Y-A[1])/60.,[H('17102a'),H('261b3a'),H('3a2a48'),H('523c50')],3,.10); q=m&(Y<A[1]+10); tone(o,q,.7-(Y-A[1])/16.,[H('2a1f40'),H('46344e'),H('604858')],4,.12)
    r=rnd(4); x=6
    while x<w-18: b=r.randint(11,17); box(o,x,A[1]+1,min(b,w-12-x),5,9+r.randint(3),x,4,0,0); x+=b+1
    for yy in range(A[1]+12,B[1]+4,11): box(o,4,yy,9,4,8,yy,3,0,0); box(o,w-16,yy,9,4,8,yy+3,3,0,0)
    x=5
    while x<w-16: b=r.randint(11,17); box(o,x,h-4,min(b,w-10-x),5,8+r.randint(3),x+9,4,0,0); x+=b+1
    moss(o,4,10); tufts(o,9,9); return outline(o)
def ruingate(open_):
    """arch in the old wall, bars in it"""
    a=arch(56,96,22,2); h,w=a.shape[:2]; o=cv(w+36,h+2); Y,X=grid(o); ox=18; paste(o,a,ox,2); box(o,3,h+1,17,7,42,5,5,0,12); box(o,w+9,h+1,17,7,34,6,5,0,12); y=h+1; free=o[...,3]==0; cx=ox+w/2-5
    lb,_=ndi.label(free&(Y<y)); hole=lb==lb[y-30,int(cx)]
    if open_: tone(o,hole,.95-(Y-24)/90.,[H('4a7a60'),H('6fa868'),H('a9cf78'),H('d8e88f'),H('f6f6bf')],5,.14); q=hole&(Y>y-22)&(np.abs(X-cx)<14+(Y-y+22)*.5); o[q]=(*DIRT[3],255)
    else:
        tone(o,hole,.2+(Y-20)/300.,[H('1d1632'),H('2b2347'),H('3d3460')],5,.10); t=cv(w+36,h+2); KK.bars(t,int(cx)-29,int(cx)+29,24,y,True,8); k=(t[...,3]>0)&hole; o[k]=t[k]; rect(o,cx-6,y-40,cx+6,y-28,IRN[1]); rect(o,cx-6,y-40,cx+6,y-38,IRN[3]); rect(o,cx-1,y-35,cx+1,y-31,H('14102a'))
    moss(o,6,10); tufts(o,2,8); return outline(o)
def earth():
    """trampled ground"""
    n=TR.SZ; r=rnd(12); k=TR.pn(32,21)*.6+TR.pn(16,22)*.4; f=TR.pn(8,23)*.5+TR.pn(4,24)*.5; P=np.zeros((n,n,3),np.uint8); P[:]=EAR[2]; P[k>.58]=mixc(EAR[2],EAR[3],.40); P[k<.40]=mixc(EAR[2],EAR[1],.30); P[f>.80]=mixc(EAR[2],EAR[1],.42); P[f<.20]=mixc(EAR[2],EAR[3],.5)
    for _ in range(300): x,y=r.randint(n),r.randint(n); L=r.randint(1,5); c=EAR[4] if r.rand()<.5 else EAR[1]; P[y,np.arange(x,x+L)%n]=mixc(tuple(P[y,x]),c,.55)
    for _ in range(26):
        x,y=r.randint(n),r.randint(n); a,b=r.randint(3,6),r.randint(2,4)
        for j in range(b): P[(y+j)%n,np.arange(x+(j in(0,b-1)),x+a)%n]=P_[3 if j==0 else 2]
        P[(y+b)%n,np.arange(x+1,x+a)%n]=EAR[1]
    for _ in range(40):
        x,y=r.randint(n),r.randint(n); [P.__setitem__(((y-j)%n,(x+i)%n),GRASS[2 if i else 3]) for i in range(3) for j in range(r.randint(1,4))]
    return P
def s_earth(t,q,fy,n): TR.put(t,(q>.5)&(q<.58)&(n>.35),GRASS[1]); TR.put(t,(q>.55)&(q<.63)&(n>.62),GRASS[2]); TR.put(t,(q>.5)&(q<.54),EAR[1])
def tracks(): 
    o=cv(120,30); r=rnd(3)
    for d in(0,9):
        for i in range(110): y=22-int(i*.16)+d-4+int(math.sin(i*.08)*1.5); (r.rand()<.86) and rect(o,4+i,y,5+i,y+3,EAR[1]); (r.rand()<.4) and dot(o,4+i,y-1,EAR[4])
    return o
FIELD=dict(bigsword=lambda:bigsword(),tornbanner_a=lambda:tornbanner(6,78,1),tornbanner_b=lambda:tornbanner(-9,66,2,20),tornbanner_c=lambda:tornbanner(13,56,4,18),spear_a=lambda:spearstuck(14,54),spear_b=lambda:spearstuck(-18,48,False,2),spear_c=lambda:spearstuck(24,34,True,3),blade_a=lambda:bladestuck(-10),blade_b=lambda:bladestuck(16,32),wheel=wheel,shield_a=lambda:shieldlost(0),shield_b=lambda:shieldlost(1),helmets=helmets,tomb_a=lambda:tomb(0,1),tomb_b=lambda:tomb(1,2),tomb_c=lambda:tomb(2,3),tomb_d=lambda:tomb(3,4),weepers=weepers,mound_0=lambda:mound(0),mound_1=lambda:mound(1),mound_2=lambda:mound(2),mound_3=lambda:mound(3),stonegrave=stonegrave,ruingate_0=lambda:ruingate(0),ruingate_1=lambda:ruingate(1),tracks=tracks)
if __name__=='__main__': sheet(FIELD,'/home/claude/v/field.png',760,2,(85,127,96,255)); Image.fromarray(np.tile(earth(),(2,3,1))).resize((1152,768),0).save('/home/claude/v/earth.png')
