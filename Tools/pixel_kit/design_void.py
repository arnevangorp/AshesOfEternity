"""The arena of the last fight: a long aisle that climbs to a round hall in front of a window as high as a house. Seen like the other
places (from the front, a little from above), layout after the reference of the owner. Usage: python design_void.py [out.png]"""
import sys; from void_kit import *
W_,H_=1040,680; CX,CY,RX,RY=700,384,272,168; A0,A1=(112,554),(470,382); E2=(62,40); HB=104
PARTS={}
def ell(t,rx=RX,ry=RY): return CX+rx*math.cos(t),CY-ry*math.sin(t)
def column_wall(o,tex,xs,base,us):
    """a painted wall put along a line on the ground, column by column"""
    h=tex.shape[0]; w=tex.shape[1]
    for x,b,u in zip(xs,base,us):
        x,b,u=int(x),int(round(b)),int(u)
        if not(0<=x<o.shape[1] and 0<=u<w): continue
        c=tex[:,u]; y0=b-h; a=max(0,-y0); e=min(h,o.shape[0]-y0)
        if e<=a: continue
        t=o[y0+a:y0+e,x]; m=c[a:e,3]>0; t[m]=c[a:e][m]
def flat(w,h,items,seed=1,spire=True):
    """straight wall picture: items = (kind, x)"""
    top=34; o=cv(w,h+top); o[top:,:,:3]=bricks(h,w,VST,seed,15,8,2); o[top:,:,3]=255; Y,X=grid(o); f=np.clip((Y-top)/h,0,1); o[top:,:,:3]=np.clip(o[top:,:,:3]*(1.06-.28*f[top:,:,None]),0,255); box(o,0,top+8,w,top+10,VST[4]); box(o,0,top+10,w,top+11,VST[1]); box(o,0,h+top-12,w,h+top-9,VST[4]); box(o,0,h+top-12,w,h+top-11,VST[5]); box(o,0,h+top-1,w,h+top,VST[0])
    for k,x in items:
        if k[0]=='w': p=gwindow(32,78,3+int(x)%7); over(o,p,x-16,top+h-14-78)
        if k[0]=='b': p=banner(20,66); over(o,p,x-13,top+14)
    for k,x in items:
        if k[0]=='p': p=pilaster(16,h,30); over(o,p,x-10,top+h-p.shape[0])
    return o
def build(show_boss=None,bg=None,gate=True):
    PARTS.clear()
    o=sky(W_,H_,C('0d0a20','15102e','1e173e','2a2050'),.8,np.clip(.25+np.mgrid[0:H_,0:W_][0]/H_*.7,0,1)); n=fbm(H_,W_,90,8)*.7+fbm(H_,W_,30,4)*.4; q=n>.58; o[...,:3]=np.where((n+bayer(H_,W_)*.12>.66)[...,None],lerp(o[...,:3],H('3a2468'),.55),o[...,:3]); stars(o,420,5,C('7a6cc0','b8a8f0','ffffff'),H_)
    YY,XX=np.mgrid[0:H_,0:W_]; over(o,clouds(W_,H_,3,CLD[:4],np.clip(.60-np.hypot((XX-130)/330.,(YY-120)/120.)*.45,0,.62),70)); over(o,clouds(W_,H_,9,CLD[:4],np.clip(.60-np.hypot((XX-60)/200.,(YY-370)/90.)*.4,0,.62),60)); over(o,clouds(W_,H_,12,CLD[:4],np.clip(.62-np.hypot((XX-1040)/120.,(YY-60)/90.)*.4,0,.62),50))
    orb=lambda x,y,a,b,t0,t1:[o.__setitem__((int(y+b*math.sin(t)),int(x+a*math.cos(t)),slice(0,3)),GLD[3] if i%5 else GLD[4]) for i,t in enumerate(np.arange(t0,t1,.012)) if 0<=int(y+b*math.sin(t))<H_ and 0<=int(x+a*math.cos(t))<W_ and (i//9)%6!=5]
    orb(390,86,72,26,1.2,5.6); orb(238,196,52,20,1.4,5.2); orb(990,470,46,44,-1.2,1.9); orb(500,560,70,18,.2,2.4)
    for x,y,w,h,s in((398,40,30,34,1),(420,84,12,13,2),(376,96,9,10,3),(196,160,22,28,4),(182,190,8,8,5),(556,470,30,38,6),(592,500,11,12,7),(528,492,9,9,8),(446,566,28,30,9),(420,596,17,16,10),(1000,404,14,18,11)): over(o,rock(w,h,s),x,y)
    if bg is not None: o[...,:3]=bg; o[...,3]=255
    # ---------------- what hangs below the floor: the outer walls with lit arches
    def deep(xs,base,us,seed,h=96):
        w=int(max(us))+2; t=cv(w,h); t[...,:3]=bricks(h,w,VST,seed,15,8,1); t[...,3]=255; 
        for i,x in enumerate(range(24,w-20,44)): q=arch(w,h,x-13,x+13,16,h-8); ink(t,q,VST[2]); q=arch(w,h,x-10,x+10,20,h-8); ink(t,q,VST[0]); q=arch(w,h,x-7,x+7,42,h-10); t[q,:3]=ramp_at(WRM[:4],np.clip((np.mgrid[0:h,0:w][0]-38)/50.,0,1)*.9,bayer(h,w),.8)[q]; ink(t,q&(np.mgrid[0:h,0:w][1]==x),VST[1]); t[q&(np.mgrid[0:h,0:w][0]%14==0),:3]=VST[1]
        for x in range(2,w-6,44): Y,X=np.mgrid[0:h,0:w]; m=(X>=x-6)&(X<x+6); t[m,:3]=ramp_at(VST[:5],.80-(X-x+6)/20.-Y/h*.2,bayer(h,w),.5)[m]; box(t,x-8,0,x+8,6,VST[4]); box(t,x-8,0,x+8,2,VST[5])
        Y,X=np.mgrid[0:h,0:w]; f=np.clip((Y-h*.35)/(h*.65),0,1); warm=(t[...,0].astype(int)-t[...,2]>5); f=np.where(warm,f*.35,f); f=np.floor(f*7+bayer(h,w))/7; t[...,:3]=lerp(t[...,:3],H('17122e'),np.clip(f,0,1)[...,None]*.96); 
        for x,b,u in zip(xs,base,us): 
            y=int(b); e=min(h,H_-y); 
            if 0<=x<W_ and e>0: o[y:y+e,int(x)]=t[:e,int(u)]
    ro=16
    # aisle, front side
    B0=(A0[0]+E2[0],A0[1]+E2[1]); B1=(A1[0]+E2[0],A1[1]+E2[1]); sl=(A1[1]-A0[1])/(A1[0]-A0[0])
    Lx=A0[0]-46; Ly=A0[1]-sl*46                               # left end of the aisle
    xs=np.arange(int(Lx),int(Lx+E2[0]+1)); ys_=Ly+(xs-Lx)*E2[1]/E2[0]
    deep(xs,ys_+12,(xs-Lx),21); xs=np.arange(int(Lx+E2[0]),int(B1[0])+10); deep(xs,Ly+E2[1]+(xs-Lx-E2[0])*sl+12,(xs-Lx-E2[0]),22)
    xs=np.arange(CX-RX-ro+1,CX+RX+ro-1); c=(xs-CX)/(RX+ro); deep(xs,CY+(RY+ro)*np.sqrt(1-c*c)+2,(RX)*(math.pi-np.arccos(np.clip(c,-1,1)))[::1],23)
    # ---------------- floors
    Y,X=np.mgrid[0:H_,0:W_]; u,v=(X+.5-CX)/RX,(Y+.5-CY)/RY; r=np.hypot(u,v); a=np.arctan2(v,u); fl=r<1.02; B=bayer(H_,W_)
    aisle=pm(W_,H_,[(Lx,Ly),(CX-RX+2,A1[1]+sl*(CX-RX+2-A1[0])),(B1[0]+26,B1[1]+sl*26),(Lx+E2[0],Ly+E2[1])],False); allf=fl|aisle
    gu=(X-CX)*.5+(Y-CY)*.86; gv=-(X-CX)*.5+(Y-CY)*.86; su=np.floor(gu/11); sv=np.floor((gv+(su%2)*7)/16); rr=rnd(5).rand(400,400); tone=rr[(su%400).astype(int),(sv%400).astype(int)]
    v0=.52+(tone-.5)*.13+(fbm(H_,W_,8,3)-.5)*.10; light=np.clip(1-np.hypot((X-CX)/120.,(Y-CY+60)/190.),0,1)*.34+np.clip(1-r,0,1)*.08; dark=np.clip((r-.72)/.3,0,1)*.16*fl; g=((gu%11<1)|((gv+(su%2)*7)%16<1)); val=v0+np.where(fl,light-dark,-.02)-g*.13; o[allf,:3]=ramp_at(VFL,val,B,.55)[allf]; o[allf,3]=255
    # golden rings, orbits and the star
    def ring(rad,w=1.2,c=GLD[2],m=None): q=(np.abs(r-rad)*230<w)&fl; q=q if m is None else q&m; o[q,:3]=c
    ring(.955,1.5); ring(.93,.7,GLD[1]); ring(.70,1.4); ring(.665,.7,GLD[1]); ring(.42,1.2); ring(.20,1.)
    for i in range(16):
        t=i*math.pi/8; r0,r1=(.20,.955) if i%4==0 else (.42,.70) if i%2==0 else (.70,.93); q=lm(W_,H_,[ell(t,RX*r0,RY*r0),ell(t,RX*r1,RY*r1)],1.3,1.,False); o[q,:3]=GLD[2 if i%4 else 3]
    star8(o,CX,CY,RX*.36,RY*.36); q=np.hypot(X-CX,(Y-CY)*1.6)<4; o[q,:3]=GLD[4]
    for t,rad in((.5,.70),(1.9,.70),(3.55,.70),(5.2,.70),(4.3,.955),(5.9,.955),(2.7,.955),(3.5,.42),(.9,.42)):
        x,y=ell(t,RX*rad,RY*rad); q=np.hypot(X-x,(Y-y)*1.6); o[q<8,:3]=VFL[3]; o[np.abs(q-7)<1,:3]=GLD[3]; o[q<3.2,:3]=GLD[4]
    # carpet of the aisle with stars, circle on the landing
    P=lambda t,s:(Lx+(A1[0]-Lx)*t+E2[0]*s,Ly+(A1[1]-Ly)*t+E2[1]*s)
    q=pm(W_,H_,[P(.25,.24),P(.90,.24),P(.90,.76),P(.25,.76)],False); cu=(X-CX)*1.; o[q,:3]=ramp_at(PUR,.60+(fbm(H_,W_,7,9)-.5)*.35,B,.7)[q]; e=q&~ndi.binary_erosion(q,np.ones((3,3)),iterations=1); o[e,:3]=GLD[2]; q2=ndi.binary_erosion(q,np.ones((3,3)),iterations=3); e=q2&~ndi.binary_erosion(q2,np.ones((3,3))); o[e,:3]=GLD[1]
    for t in(.33,.455,.58,.705,.83): x,y=P(t,.5); star8(o,x,y,13,9)
    x0,y0=P(.115,.52); d=np.hypot((X-x0)/1.55,Y-y0); [o.__setitem__((aisle&(np.abs(d-k)<.7),slice(0,3)),GLD[2]) for k in(21,16)]; 
    # ---------------- back wall of the aisle
    n=int(CX-RX+4-Lx); it=[('p',10),('w',34),('d',72),('p',112),('b',132)]; x=152
    for i in range(6): it+=[('p',x),('w',x+27)]; x+=54
    it=[q for q in it if q[1]<n+20]; tex=flat(n,HB,it,31)
    xs=np.arange(int(Lx),int(Lx)+n); column_wall(o,tex,xs,Ly+(xs-Lx)*sl+1,xs-Lx)
    # round wall of the hall
    L=int(RX*math.pi); it=[]; mid=L/2
    for k in(-1,1):
        for i,d in enumerate((96,150,204,262,322,384)): it.append(('p',mid+k*d)); i<5 and it.append(('b' if i==0 else 'w',mid+k*(d+(27 if i<2 else 29))))
    tex=flat(L+40,HB+12,it,33); top=34; xs=np.arange(CX-RX,CX+RX+1); c=np.clip((xs-CX)/RX,-1,1); th=np.arccos(c); base=CY-RY*np.sqrt(1-c*c); us=RX*(math.pi-th)
    # thickness: the far side of the wall first
    for k in range(9,0,-1):
        rx=RX+k*1.6; ry=RY+k*1.1; X_=np.arange(int(CX-rx)+1,int(CX+rx)); c2=(X_-CX)/rx; yb=CY-ry*np.sqrt(np.clip(1-c2*c2,0,1))
        for x,y in zip(X_,yb): y1=int(min(y,CY-14)); o[max(0,y1-HB-12):min(H_,y1+2),x,:3]=VST[4] if k%9 else VST[6]
    column_wall(o,tex,xs,np.minimum(base+1,CY-6),us)
    for x in(CX-RX-8,CX+RX+8): p=pilaster(22,HB+22,34); over(o,p,x-13,CY+8-p.shape[0])
    # merlons on the round wall
    for i,t in enumerate(np.arange(.10,math.pi-.05,.115)):
        x,y=ell(t); s=max(4,int(11*math.sin(t)+3)); y-=HB+12
        if abs(x-CX)<96: continue
        box(o,x-s/2,y-7,x+s/2,y+4,VST[5]); box(o,x-s/2,y-7,x+s/2,y-5,VST[6]); box(o,x+s/2-1,y-6,x+s/2,y+4,VST[3])
    # ---------------- the great window with the moon
    ww,wh=158,212; g=cv(ww,wh); ink(g,arch(ww,wh,0,ww,8,wh),VST[4]); ink(g,arch(ww,wh,2,ww,11,wh),VST[2]); ink(g,arch(ww,wh,8,ww-8,18,wh),GLD[2]); ink(g,arch(ww,wh,10,ww-10,20,wh),VST[1]); q=arch(ww,wh,14,ww-14,25,wh-6); g[q,:3]=np.clip(nebula(wh,ww,11)*1.12,0,255)[q]; GY,GX=grid(g); z=g.copy(); halo(z,98,78,56,H('c0a0ff'),.8,6); g[q]=z[q]; moon(g,98,78,25,C('9a8ad8','c0b4ee','e4dcff','ffffff'),4,14)
    lead=np.zeros((wh,ww),bool)
    for x in(46,ww-46): lead|=np.abs(GX-x)<1.3
    lead|=(np.abs(GX-ww/2)<.9)&(GY>62)
    for y in(96,130,164): lead|=np.abs(GY-y)<1
    for x,yy,r_ in((ww/2,48,17),(46,74,13),(ww-46,74,13)): dd=np.hypot(GX-x,GY-yy); lead|=np.abs(dd-r_)<1.1; aa=np.arctan2(GY-yy,GX-x); lead|=(dd<r_)&(np.abs(np.sin(aa*3))<1.1/np.maximum(dd,1)); 
    lead|=np.abs(np.hypot(GX-ww/2,GY-104)-46)<1; g[lead&q,:3]=VST[0]; g[np.roll(lead,1,1)&q&~lead,:3]=lerp(g[np.roll(lead,1,1)&q&~lead,:3],GLD[3],.35)
    by=int(CY-RY+6); over(o,g,CX-ww/2,by-wh)
    for k in(-1,1): p=pilaster(24,168,44); over(o,p,CX+k*(ww/2+6)-14,by+2-p.shape[0])
    # light through the window on the floor
    q=pm(W_,H_,[(CX-62,by+8),(CX+62,by+8),(CX+128,CY+126),(CX-92,CY+126)],False)&fl; vv=np.clip(1-(Y-by)/300.,0,1)*.30; f=np.floor(vv*7+B)/7; o[q,:3]=np.clip(o[q,:3]+np.array(H('c0a4ff'))*f[q][:,None],0,255)
    # shadow of the wall
    for k in range(1,8): q=fl&(Y<=np.interp(X,xs,base)+k+1); o[q&(B<.55),:3]=lerp(o[q&(B<.55),:3],VST[0],.22)
    P_=[]                                                                          # props sorted by their feet
    put=lambda s,x,y: P_.append((y,s,x))
    for k in(-1,1):
        g_=guardian(.92); g_=g_ if k<0 else g_[:,::-1]; x,y=ell(math.pi/2+k*.52); put(g_,x-g_.shape[1]/2,y+16)
        f=fall(24,64,k+1); x,y=ell(math.pi/2+k*.86); put(f,x-18,y+7); PARTS['fall%d'%k]=(int(x-18),int(y+7)-f.shape[0]); b=cv(52,20); [ink(b,em(52,20,26,10+j,25-q,8-q*.7),c) for q,j,c in((0,2,VST[1]),(0,1,VST[4]),(0,0,VST[6]),(3,1,VST[2]),(4,2,WAT[1]),(9,2,WAT[2]))]; b[4:9,22:32,:3]=WAT[4]; put(b,x-26-k*0,y+15)
        for t,s in(((.70,1),(1.05,2),(1.28,3)) if k<0 else ((.70,1),(1.05,2))): x,y=ell(math.pi/2+k*t); put(flowers(34,s+k*3+5),x-17+(-k)*6,y+18)
        for t in((.40,.66,.98,1.20) if k<0 else (.40,.66,.98)): x,y=ell(math.pi/2+k*t); put(candles(3,int(t*9)),x-10-k*3,y+13); 
    x,y=ell(-.35); put(flowers(30,31,False),x-34,y-2); x,y=ell(-.55); put(flowers(34,32,False),x-36,y-4); x,y=ell(.0); put(flowers(26,33,False),x-28,y)
    # throne
    T=throne(.80); put(T,CX-T.shape[1]/2,CY-RY+66); 
    # aisle props along the wall
    wy=lambda x:Ly+(x-Lx)*sl
    for i,x in enumerate((208,262,316,370)): put(flowers(30,40+i),x+12,wy(x+27)+13); put(candles(2,i),x-8,wy(x)+12)
    d=cv(56,96); ink(d,arch(56,96,0,56,0,96),VST[5]); ink(d,arch(56,96,2,56,3,96),VST[3]); ink(d,arch(56,96,5,51,8,96),GLD[2]); q=arch(56,96,8,48,12,96); DY,DX=grid(d); d[q,:3]=ramp_at(WRM,1.05-np.hypot((DX-28)/40.,(DY-66)/70.),bayer(96,56),.7)[q]; l_=q&((np.abs(DX-28)<1)|(np.abs(np.abs(DX-28)-10)<.8)|(DY%22==0)|(np.abs(np.hypot(DX-28,DY-32)-9)<1)); d[l_,:3]=GLD[1]
    dx=int(Lx)+44; sh=cv(56,96+30); 
    for i in range(56): k=int(round(-(i)*sl)); sh[28-k:28-k+96,i]=d[:,i]
    column_wall(o,np.concatenate([d[:,:]],0),np.arange(dx,dx+56),wy(np.arange(dx,dx+56))+1,np.arange(56))
    for x in(dx-24,dx+68): g_=guardian(.86); put(g_,x-g_.shape[1]/2+6,wy(x)+20)
    # gate between aisle and hall
    gx0=374; gw=E2[0]+12; gy0=wy(gx0)+2; gs=E2[1]/E2[0]; G=cv(gw,150); GX_=np.mgrid[0:150,0:gw][1]
    ink(G,arch(gw,150,3,gw-3,34,150),VST[4]); ink(G,arch(gw,150,3,gw-3,36,150),VST[5]); ink(G,arch(gw,150,6,gw-3,40,150),VST[2]); ink(G,arch(gw,150,12,gw-12,48,150),GLD[2]); ink(G,arch(gw,150,14,gw-14,50,150),VST[1]); q=arch(gw,150,17,gw-17,55,150); G[q]=0
    S_=cv(gw,150+int(gw*gs)+2)
    for i in range(gw): k=int(round(i*gs)); S_[k:k+150,i]=G[:,i]
    for x,k in((0,0),(gw-16,1)): p=pilaster(14,98,30); over(S_,p,x-1,int(150+(x+8)*gs)-p.shape[0]+2)
    star8(S_,gw/2,45+gw/2*gs,11); ink(S_,pm(gw,S_.shape[0],[(gw/2-6,36+gw/2*gs),(gw/2,14+gw/2*gs),(gw/2+6,36+gw/2*gs)],False),VST[5])
    PARTS['gate']=(S_,gx0-4,int(gy0+gw*gs)); gate and put(S_,gx0-4,gy0+gw*gs)
    if show_boss is not None: P_+=show_boss
    for y,s,x in sorted(P_,key=lambda q:q[0]): over(o,s,x,y-s.shape[0])
    # ---------------- low walls in front
    def low(p0,p1,seed,h=13,post=46):
        n=int(math.hypot(p1[0]-p0[0],p1[1]-p0[1])); dx,dy=p1[0]-p0[0],p1[1]-p0[1]; q=pm(W_,H_,[p0,p1,(p1[0],p1[1]+13),(p0[0],p0[1]+13)],False); o[q,:3]=bricks(H_,W_,VST,seed,17,30,4)[q]; e=q&~np.roll(q,1,0); o[e,:3]=VST[6]; e=q&~np.roll(q,-1,0); o[e,:3]=VST[2]
        for t in np.arange(0,1.01,1/max(1,round(n/post))): x,y=p0[0]+dx*t,p0[1]+dy*t; box(o,x-8,y-8,x+8,y+15,VST[4]); box(o,x-8,y-8,x+8,y+1,VST[5]); box(o,x-8,y-8,x+8,y-6,VST[6]); box(o,x+6,y+1,x+8,y+15,VST[2]); box(o,x-8,y+14,x+8,y+15,VST[1])
    low((Lx,Ly-2),(Lx+E2[0],Ly+E2[1]-2),51); xe=443; low((Lx+E2[0],Ly+E2[1]-2),(xe,Ly+E2[1]-2+(xe-Lx-E2[0])*sl),52)
    rq=((X-CX)/(RX+ro))**2+((Y-CY)/(RY+ro))**2; q=(rq<1)&(r>=.995)&(Y>CY-6)&~((X<450)&(Y<461)); o[q,:3]=bricks(H_,W_,VST,53,17,30,4)[q]; e=q&(r<1.007); o[e,:3]=VST[6]; e=q&(rq>.985); o[e,:3]=VST[2]
    for t in np.arange(-.02,-2.75,-.166):
        x,y=ell(t,RX+8,RY+8)
        if x<452 and y<468: continue
        box(o,x-9,y-9,x+9,y+13,VST[4]); box(o,x-9,y-9,x+9,y+1,VST[5]); box(o,x-9,y-9,x+9,y-7,VST[6]); box(o,x+7,y+1,x+9,y+13,VST[2]); box(o,x-9,y+12,x+9,y+13,VST[1])
    # ---------------- light of candles and door
    for y,s,x in P_:
        if s.shape[:2]==(30,20): glow(o,x+10,y-24,34,(150,100,50),.75,34); 
        if s.shape[1]==36: glow(o,x+18,y-4,30,(70,90,170),.6,16)
    glow(o,dx+28,wy(dx+28)-34,64,(170,120,60),.75,66); glow(o,dx+34,wy(dx+28)+18,58,(150,110,60),.6,26); glow(o,CX+20,by-130,120,(90,60,170),.5,130)
    if bg is not None: return o
    # clouds in front
    dn=np.clip((YY-548-np.clip(560-XX,0,400)*.28+np.clip(XX-700,0,400)*.16)/150.,0,.74); lowm=(YY>np.where(XX<490,Ly+E2[1]+30+(XX-Lx-E2[0])*sl+34,CY+(RY+ro)*np.sqrt(np.clip(1-((XX-CX)/(RX+ro+2.))**2,0,1))+34))|(XX>CX+RX+22); over(o,clouds(W_,H_,17,CLD[1:],np.where(lowm,dn,0),64)); dn=np.clip((XX-960)/110.+(YY-520)/170.,0,.72); over(o,clouds(W_,H_,41,CLD[1:],np.where(lowm,dn,0),56))
    return o
if __name__=='__main__':
    o=build(); im=Image.fromarray(o[...,:3]); im.save('/tmp/wd/void.png'); im.resize((W_*2,H_*2),0).save(sys.argv[1] if len(sys.argv)>1 else '/tmp/wd/void2.png')
