"""Pictures of the opening scene (New Game), drawn by code. Text, timing and movement: Game/scripts/ui/intro.gd."""
import sys,os
from film_kit import *
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game','assets','intro'); LAY={}
def save(n,o,fr=1): LAY[n]=(o,fr)
def frames(l): return np.concatenate(l,1)
def death_walk(c,k=1.,sw=0.):
    """Death from the side, walking to the right. c = dark, robe, fold, light"""
    f=Fig(150,150,(66,142),k)
    # cloak behind, blown back
    f.poly([(-4,72),(-14,60),(-20,40),(-30+sw,18),(-46+sw*2,6),(-34+sw,5),(-38+sw,0),(-24,2),(-20,-1),(-6,2),(0,30)],c[0])
    b=f.poly([(-6,99),(3,100),(10,95),(13,88),(11,81),(8,77),(12,70),(13,56),(13,38),(15,20),(21,3),(12,1),(6,3),(-2,0),(-10,3),(-20,0),(-16,20),(-13,42),(-14,60),(-12,73),(-10,84),(-10,93)],c[1])
    for p,w,q in(([(-6,70),(-8,45),(-14,4)],2.4,0),([(3,64),(3,36),(1,3)],2.2,0),([(9,58),(10,32),(14,4)],1.6,0),([(-2,60),(-3,34),(-7,3)],1.3,2),([(7,52),(7,28),(8,4)],1.3,2),([(-9,86),(-6,96),(3,98)],1.2,2)): f.line(p,w,w,c[q],inside=b)
    f.poly([(4,94),(11,91),(12,86),(9,80),(4,81),(1,87)],c[0]); f.poly([(8,90),(11.4,88.5),(11.6,85.5),(9.5,82),(7.4,83),(7,87)],BONE[0]); f.poly([(9.4,89.5),(11.6,88),(11.4,85.5),(9.8,83)],BONE[1]); f.dot(9.6,87.2,c[0],2,1)
    return f
def lily(o,x,y,h,c,seed=0,big=1):
    """white star lily on a stem. c = stem, shade, petal, light"""
    r=rnd(seed); b=r.uniform(-.25,.25); 
    for k in range(h): X=x+b*k*k/h; o[max(0,min(o.shape[0]-1,int(y-k))),max(0,min(o.shape[1]-1,int(X)))]=(*c[0].astype(int),255)
    X,Y=int(x+b*h),int(y-h); L=[(-1,0),(1,0),(0,-1),(-2,-1),(2,-1)] if big==1 else [(-1,0),(1,0),(0,-1),(-2,-1),(2,-1),(-3,-2),(3,-2),(-1,-2),(1,-2),(0,-3),(-4,-1),(4,-1),(0,1)] if big==2 else [(-1,0),(0,-1),(1,-1)]
    for a,q in L:
        if 0<=Y+q<o.shape[0] and 0<=X+a<o.shape[1]: o[Y+q,X+a]=(*c[2 if a<1 else 1].astype(int),255)
    if 0<=Y<o.shape[0] and 0<=X<o.shape[1]: o[Y,X]=(*c[3].astype(int),255)
def grass_edge(o,top,cols,seed,n,hmax=7):
    r=rnd(seed); h,w=o.shape[:2]
    for _ in range(n):
        x=r.randint(w); L=r.randint(2,hmax); b=r.uniform(-.5,.5); c=cols[r.randint(len(cols))]; y0=int(top[x])+1
        for k in range(L): X,Y=int(x+b*k*k/L),y0-k; (0<=X<w and 0<=Y<h) and o.__setitem__((Y,X),(*c.astype(int),255))
def road(o,p,c,seed=1):
    """road seen from the front: p = (x, y, half width) from far to near"""
    h,w=o.shape[:2]; q=curve([(a,b) for a,b,_ in p],False,14); wd=np.interp(np.linspace(0,1,len(q)),np.linspace(0,1,len(p)),[v for _,_,v in p]); m=np.zeros((h,w),bool); L=np.zeros((h,w)); X=np.arange(w)
    for y in range(int(q[:,1].min()),min(h,int(q[:,1].max())+1)):
        i=np.argmin(np.abs(q[:,1]-y)); a,b=q[i,0],wd[i]; s=np.abs(X-a)<b; m[y]|=s; L[y]=np.where(s,(X-a)/max(b,.5),L[y])
    n=fbm(h,w,9,seed,3); v=.55-L*.28+(n-.5)*.9; o[m,:3]=ramp_at(c,v,bayer(h,w),.8)[m]; o[m,3]=255; return m
def child(k,c,hair,flip=False,lamp=True,sw=0,w=70,h=80,foot=(30,74)):
    f=Fig(w,h,foot,k,flip); f.poly([(-7,62),(-12,40),(-18+sw,12),(-22+sw,4),(-10,2),(2,4),(9,2),(8,30),(8,56),(4,64)],c[1]); f.line([(-4,50),(-9,24),(-12+sw,5)],2.4,3,c[0]); f.line([(4,46),(3,24),(2,5)],2,2,c[0]); f.line([(7,54),(7,34),(8,4)],1.6,1.6,c[2])
    f.poly([(-6,5),(0,5),(0,-1),(-7,-1)],c[0],False); f.poly([(3,5),(8,5),(10,-1),(3,-1)],c[0],False)
    f.poly([(-9,78),(-6,90),(2,94),(9,90),(11,80),(9,70),(3,64),(-5,65)],hair[1]); f.poly([(5,80),(11,82),(11,73),(7,67),(2,68),(2,75)],H('d9a69a')); f.poly([(9,80),(12,80),(11,73),(9,70)],H('f4cdb4')); f.poly([(-9,78),(-6,90),(2,94),(9,90),(6,86),(-1,84),(-4,74),(-8,68)],hair[0]); f.line([(-5,88),(2,92),(8,89)],2,2,hair[2]); f.dot(8,77,c[0],1,2)
    return f
def view(L,name,at=None):
    """how a scene looks: layers at (x, y) in a 320 x 138 window"""
    W=cv(320,138); W[:]=(13,10,20,255)
    for o,x,y in L: over(W,o,x,y)
    Image.fromarray(W[...,:3]).resize((1280,552),0).save(f'/home/claude/v/{name}.png')
# ================================================================== 1 the road
def scene1():
    w,h=370,164; o=sky(w,h,[H(x) for x in('141236','1d1a4c','2c2766','443680','6a4a98','9a66a8','cf8fb0','f0bfb4','fae0c4')],.7,np.clip(np.mgrid[0:h,0:w][0]/112.,0,1)); stars(o,120,4,[H('8f86c8'),H('c9c4f0'),H('ffffff')],74); mx,my=214,74
    halo(o,mx,my,120,H('ffd9c8'),.55,7); halo(o,mx,my,70,H('fff0dc'),.5,6)
    for y0,s,n,c in((58,(3,8),9,('5a4490','8a62a4','bb86b0','e6b0b4')),(84,(4,10),12,('8a5f9c','bb82aa','e2a8b2','f8d2c0'))): over(o,cloudbank(w,h,int(y0),[H(x) for x in c],n,s,y0))
    moon(o,mx,my,40,[H(x) for x in('c79ab4','e0b8c0','f3d6cc','fdeedd','fffaf0')],3,20,.2)
    c=cloudbank(w,h,91,[H(x) for x in('7a5698','ad78a8','dda0b0','f8ccbc')],9,(3,9),101); over(o,c)
    save('1_sky',o)
    f=mountains(w,h,128,46,[H('5f4a90'),H('8a68a6'),H('d79fb4')],8); halo(f,mx,112,130,H('f0b8b4'),.5,5,ry=34); f2=mountains(w,h,146,40,[H('3b3270'),H('594888'),H('a87ea8')],15); halo(f2,mx,120,110,H('d79ab0'),.38,5,ry=30); over(f,f2); g_=np.hypot(np.arange(w)-mx,0)<52; f[:112,g_]=0; save('1_far',f)
    w=420; h=150; l=cv(w,h); X=np.arange(w)
    for b,a,sd,cs in((52,9,3,('8f6aa0','6a5490','4a4280','37346c')),(66,8,9,('5f6a90','465482','353f70','292f5c')),(86,9,21,('4a7088','38567a','2b4066','212e52'))):
        t=b+a*np.sin(X*.017+sd)+noise1(w,sd,((30,1),(9,.3)))*2.2; over(l,hill(w,h,t,[H(x) for x in cs],sd,.7,9.))
    R=road(l,[(250,49,1.),(262,54,1.8),(236,60,3.),(222,68,5),(262,80,9),(282,98,16),(228,122,30),(150,152,48)],[H(x) for x in('5d5390','8778ac','b49cc0','dcc0cc','f6e2d8')])
    r=rnd(5)
    for _ in range(620):
        x,y=r.randint(w),int(54+94*r.rand()**.75); 
        if R[y,max(0,x-3):x+4].any() or not l[y,x,3]: continue
        s=(y-50)/95; lily(l,x,y,int(1+6*s),[H('2b4a66'),H('a99ccc'),H('e8dcf0'),H('fffaf0')],r.randint(999),0 if s<.3 else 1 if s<.75 else 2)
    # the gate at the end of the road
    for x in(245,255): l[36:50,x:x+2]=(*H('6b5594').astype(int),255); l[36:50,x]=(*H('c99ab4').astype(int),255)
    l[33:36,243:259]=(*H('7a609c').astype(int),255); l[33,243:259]=(*H('f0c4c0').astype(int),255); l[36:49,247:255]=(*H('fff3e0').astype(int),255); halo(l,251,43,16,H('fff0d8'),.6,4)
    save('1_land',l)
    fr=[]
    for k in range(4):
        sw=[0,1.6,2.4,1][k]; D=[H('15122e'),H('2a2550'),H('453c72'),H('8f86bd')]; f=death_walk(D,1.12,sw); P=cv(190,150); scythe_=Fig(190,150,(60,142),1.12); scythe(scythe_,(-20,2),(-15,97),[H('8a5f70'),H('54395a'),H('c9a078')],[H('b9b4dc'),H('6b659c'),H('f4eefc')],.8,-1,2.4); over(P,scythe_.o)
        over(P,f.o); g=Fig(190,150,(66,142),1.12); g.poly([(0,68),(9,66),(20,52),(27,44),(26,37),(19,38),(10,46),(0,54)],D[1]); g.line([(2,64),(14,54),(25,42)],1.8,1.4,D[2]); g.poly([(24,44),(28,42),(27,36),(23,38)],D[0]); g.line([(26,40),(32,33),(35,31)],2.0,1.6,BONE[1]); a=np.roll(g.o,0,0); over(P,a)
        ch=child(.62,[H('3a2b52'),H('8a4a66'),H('c9787c')],[H('8a5a5c'),H('c4875f'),H('f2c088')],False,True,[0,1,1.5,.6][k]); over(P,ch.o,84,69)
        arm=Fig(190,150,(114,142),.62); arm.line([(4,52),(-3,58),(-13,60)],5,3.6,H('a85c70')); arm.line([(6,50),(14,42),(19,41)],5,3.4,H('c9787c')); over(P,arm.o)
        lx,ly=126,121; P[ly-4:ly,lx]=(*H('3a2b52').astype(int),255); P[ly:ly+7,lx-3:lx+4]=(*H('ffd27a').astype(int),255); P[ly+1:ly+6,lx-1:lx+2]=(*H('fff6d0').astype(int),255); P[ly,lx-3:lx+4]=(*H('54395a').astype(int),255); P[ly+7,lx-3:lx+4]=(*H('54395a').astype(int),255)
        rim(P,H('f3b8b8'),-1,0,.55); rim(P,H('ffd8c8'),0,1,.35); halo(P,lx,ly+3,34,H('ffb45c'),.62,5); fr.append(P)
    save('1_walk',frames(fr),4)
    w=460; o=cv(w,60); t=30+6*np.sin(np.arange(w)*.021)+noise1(w,77,((22,1),(7,.4)))*2; over(o,hill(w,60,t,[H(x) for x in('3c4c78','262e58','191c40','121230')],4,.5,5.)); grass_edge(o,t,[H('3c4c78'),H('262e58'),H('54688c')],3,520,9); r=rnd(8)
    for _ in range(46): x=r.randint(w); lily(o,x,int(t[x])+r.randint(0,14),r.randint(6,14),[H('3f6a7c'),H('9a90c8'),H('ded4ee'),H('fff2dc')],r.randint(999),2)
    save('1_front',o)
    return [(LAY['1_sky'][0],-28,-8),(LAY['1_far'][0],-30,-18),(LAY['1_land'][0],-60,32),(fr[0],12,-20),(LAY['1_front'][0],-60,86)]
# ================================================================== 2 the golden land
def tower(o,x,w,top,base,c,kind='flat',seed=0,win=True,roof=None):
    """building with a lit left side. c = shade, body, light, window"""
    r=rnd(seed+x*7+w); h,W=o.shape[:2]; x0,x1=int(x),int(x+w); top=int(top); base=int(base); R=lambda a,b,d,e,q:o.__setitem__((slice(max(0,int(b)),max(0,int(e))),slice(max(0,int(a)),max(0,int(d)))),(*np.asarray(q).astype(int),255))
    R(x0,top,x1,base,c[1]); R(x0,top,x0+max(1,w*.28),base,c[2]); R(x1-max(1,w*.3),top,x1,base,c[0]); roof=roof or c
    for y in range(top+r.randint(6,12),base,r.randint(13,22)): R(x0-1,y,x1+1,y+1,c[2]); R(x0-1,y+1,x1+1,y+2,c[0])
    if win:
        for y in range(top+4,base-2,6):
            for q in range(x0+2,x1-2,4):
                if r.rand()<.42: R(q,y,q+1+(w>9),y+3,c[3])
    m=(x0+x1)/2; R(x0-1,top-2,x1+1,top,c[2]); R(m,top-2,x1+1,top,c[1])
    if kind=='dome' or kind=='onion':
        rr=w/2+1; H_=int(rr*1.15)
        for k in range(H_): f=rr*math.sqrt(max(0,1-(k/H_)**2)); R(m-f,top-3-k,m+f,top-2-k,roof[1]); R(m-f,top-3-k,m-f*.1,top-2-k,roof[2]); R(m+f*.45,top-3-k,m+f,top-2-k,roof[0])
        L=int(w*.7) if kind=='onion' else 4; [R(m-.5-max(0,(L-k)*.12),top-3-H_-k,m+.5+max(0,(L-k)*.12),top-2-H_-k,roof[2]) for k in range(L)]
    if kind=='spire':
        L=int(w*2.1); [ (R(m-(1-k/L)*(w/2+1),top-3-k,m+(1-k/L)*(w/2+1),top-2-k,roof[1]),R(m-(1-k/L)*(w/2+1),top-3-k,m,top-2-k,roof[2])) for k in range(L)]
    if kind=='flat': [R(q,top-4,q+2,top-2,c[2]) for q in range(x0-1,x1,4)]
def city(w,h,base,seed,c,n,tall,wide,roof=None,shape=None):
    o=cv(w,h); r=rnd(seed); B=[]
    for i in range(n): x=r.randint(-6,w); ww=r.randint(*wide); f=1 if shape is None else shape((x+ww/2)/w); B.append((base-(tall[0]+(tall[1]-tall[0])*r.rand()**1.4)*f,x,ww))
    for t,x,ww in sorted(B): tower(o,x,ww,t,h,c,['dome','spire','flat','onion','dome'][r.randint(5)],seed,True,roof)
    return o
def bird(o,x,y,c,k=0): 
    for a,b in([(-3,-1),(-2,-1),(-1,0),(0,1),(1,0),(2,-1),(3,-1)] if k==0 else [(-2,1),(-1,0),(0,0),(1,0),(2,1)]): o[y+b,x+a]=(*c.astype(int),255)
def person(f,x,c,hh=1.,arm=None,hair=None,wide=1.,cup=None):
    """small robed person seen from behind. arm = angle of the raised arm"""
    k=hh; P=lambda p:[(x+a*k*wide,b*k) for a,b in p]; b=f.poly(P([(-7,58),(-10,46),(-11,20),(-13,0),(13,0),(11,20),(10,46),(7,58),(0,62)]),c[1]); f.line(P([(-4,54),(-6,0)]),1.6*k*f.k*2,1.6*k*f.k*2,c[0],inside=b); f.line(P([(4,50),(5,0)]),1.6*k*f.k*2,1.6*k*f.k*2,c[0],inside=b)
    f.poly(P([(-6,64),(-6,73),(0,78),(6,73),(6,64),(0,60)]),hair if hair is not None else c[0])
    if arm is not None:
        a=math.radians(arm); ex,ey=x+(7+22*math.sin(a))*k,(52+26*math.cos(a))*k; f.line([(x+5*k,52*k),((x+5*k+ex)/2+2*k,(52*k+ey)/2-2*k),(ex,ey)],3.6*k*f.k*1.6,2.4*k*f.k*1.6,c[1])
        if cup is not None: f.poly([(ex-4*k,ey+8*k),(ex+4*k,ey+8*k),(ex+2*k,ey),(ex-2*k,ey)],cup,False)
def scene2():
    w,h=400,190; sx,sy=205,84; Y,X=np.mgrid[0:h,0:w]; o=sky(w,h,[H(x) for x in('8a4a6e','b8607a','d97f74','f0a070','f9c078','fddc92','fff0b8')],.7,np.clip(Y/150.,0,1)); an=np.arctan2(Y-sy,X-sx); ray=(np.sin(an*18)+np.sin(an*31+1)*.6>.35)&(Y<150); d=np.hypot(X-sx,Y-sy); q=ray&(d>66)&(bayer(h,w)<np.clip(1.1-d/210,0,.75)); o[q,:3]=lerp(o[q,:3],H('fff2c0'),.42); halo(o,sx,sy,150,H('fff0b0'),.65,7)
    over(o,cloudbank(w,h,5,[H(x) for x in('c8707a','e89a7c','fac48a','fff0c8')],16,(6,17),60)); over(o,cloudbank(w,h,8,[H(x) for x in('d98078','f0a87c','fcd090','fff6d4')],12,(6,14),104)); m=np.hypot(X-sx,Y-sy)<62; o[m,:3]=ramp_at([H('ffe7a0'),H('fff4c4'),H('fffdf0')],1.15-d/80.,bayer(h,w),.8)[m]
    for x,y,k in((120,50,0),(131,44,0),(142,53,1),(110,60,1),(262,70,0),(274,64,1),(284,74,1)): bird(o,x,y,H('8a4a5c'),k)
    save('2_sky',o)
    far=city(w,170,124,3,[H(x) for x in('dc8e74','eeb07c','fcd696','fff2c0')],58,(14,64),(6,13),[H(x) for x in('cc7c74','e8a078','ffd894')],lambda t:.45+.9*abs(t-.5)+.35*(abs(t-.5)<.16)); save('2_far',far)
    mid=cv(w,190); C2=[H(x) for x in('9c4e62','c87a62','f3b870','ffe9a0')]; RF=[H(x) for x in('7d4c74','b2687a','f0a078')]; 
    over(mid,city(w,190,150,12,C2,40,(12,62),(9,18),RF,lambda t:.35+1.15*abs(t-.5)))
    # the palace in the middle, against the sun
    for x,ww,t,k in((150,16,92,'onion'),(244,16,92,'onion'),(166,14,72,'spire'),(230,14,72,'spire'),(184,42,92,'flat'),(189,32,70,'dome')): tower(mid,x,ww,t,190,C2,k,5,True,RF)
    tower(mid,201,8,34,50,C2,'onion',4,False,RF); g=em(w,190,205,134,9,26)|(np.abs(np.arange(w)[None]-204.5)<9)&(np.mgrid[0:190,0:w][0]>134); mid[g]=(*H('ffe9a0').astype(int),255); halo(mid,205,140,52,H('ffe29a'),.55,5); save('2_mid',mid)
    n=cv(440,150); C3=[H(x) for x in('4f2850','7d3f5c','c06a5c','ffd27c')]; over(n,city(440,150,84,31,C3,30,(4,54),(14,26),[H(x) for x in('43224c','6d3560','a8566a')],lambda t:-.3+2.9*max(0,abs(t-.5)-.12))); save('2_near',n)
    b=cv(440,120); D=[H('2c1636'),H('45214a'),H('7a3a58')]; b[78:]=(*D[1].astype(int),255); b[78:81]=(*H('e89a6c').astype(int),255); b[81:84]=(*D[2].astype(int),255); b[100:104]=(*D[0].astype(int),255)
    b[84:100]=(*D[0].astype(int),255)
    for x in range(4,430,11):
        for yy,(a,q) in enumerate([(1,7),(2,6),(3,5),(3,5),(2,6),(1,7),(0,8),(0,8),(0,8),(1,7),(2,6),(3,5),(3,5),(2,6),(1,7),(1,7)]): b[84+yy,x+a:x+q]=(*D[2].astype(int),255); b[84+yy,x+a:x+a+2]=(*H('d98464').astype(int),255); b[84+yy,x+q-1]=(*D[1].astype(int),255)
    fg=Fig(440,120,(0,80),.62)
    for x,hh,a,hc in((236,1.0,18,'5d2c4c'),(262,1.12,None,'3a1a3e'),(286,.94,-12,'6d3550'),(420,1.06,24,'4a2244'),(446,.96,None,'5d2c4c'),(118,1.05,None,'5d2c4c'),(142,.6,40,'6d3550')): person(fg,x,[H('220f2e'),H('38183e')],hh,a,H(hc),1.,H('ffd27c') if a else None)
    rim(fg.o,H('ffc27a'),-1,0,.75); rim(fg.o,H('ffe0a0'),0,1,.8); q=cv(440,120); over(q,fg.o); over(q,b); save('2_front',q)
    return [(LAY['2_sky'][0],-40,-18),(LAY['2_far'][0],-40,-8),(LAY['2_mid'][0],-45,-22),(LAY['2_near'][0],-60,10),(LAY['2_front'][0],-90,40)]
# ================================================================== 3 the spring under the city
def cave_edge(w,h,seed,cols,up=True,amp=26,base=30,light=None):
    """rock that hangs from above or stands on the ground"""
    x=np.arange(w); n=noise1(w,seed,((34,1),(12,.7),(5,.5))); sp=np.maximum(0,noise1(w,seed+9,((9,1),(4,.6))))**1.5*amp*.9; t=base+n*amp*.5+sp; o=cv(w,h); Y=np.mgrid[0:h,0:w][0]; m=Y<t[None] if up else Y>(h-t)[None]; e=fbm(h,w,10,seed+3,26); v=np.clip(.5+(e-.5)*2.4,0,1); o[m,:3]=ramp_at(cols,v,bayer(h,w),.5)[m]; o[m,3]=255; return o
def scene3():
    w,h=400,200; Y,X=np.mgrid[0:h,0:w]; gx,gy=248,134
    v=np.clip(1.1-np.hypot((X-gx)/210.,(Y-gy)/130.),0,1); o=cv(w,h); o[...,:3]=ramp_at([H(x) for x in('081222','0c1c34','12304a','1c4a5c','3a6e68','8c9a6a','e2bc74')],v**1.25*.92+(fbm(h,w,26,3)-.5)*.16,bayer(h,w),.6); o[...,3]=255
    for i,(sd,a,y,c) in enumerate(((4,40,50,('10263c','17364c','27525c')),(9,34,34,('0b1a2e','10263c','1a4050')))): over(o,cave_edge(w,h,sd,[H(q) for q in c],True,a,y))
    save('3_back',o)
    # pillars grown together, the light behind them
    p=cv(w,h); r=rnd(6)
    for x,ww in((38,30),(96,16),(330,20),(372,34),(160,9)):
        t=np.arange(h); a=x+noise1(h,x,((30,1),(9,.5)))*4; b=ww*(.55+.9*np.abs(t/h-.5)**1.5*3)/1.3; q=np.abs(X-a[:,None])<b[:,None]; u=(X-a[:,None])/b[:,None]; vv=.45+.4*u*np.sign(gx-x)+(fbm(h,w,6,x,30)-.5)*.9; p[q,:3]=ramp_at([H('0a1a2e'),H('123248'),H('24565c'),H('6a8a66')],vv,bayer(h,w),.6)[q]; p[q,3]=255
    save('3_pillars',p)
    # the spring: a stone flower, golden water runs over its rim into a lake
    fr=[]
    for k in range(4):
        s=cv(w,h); lake=(Y>158)&(Y<200); s[lake,:3]=ramp_at([H('0e2438'),H('1a4a58'),H('4a8a78'),H('c0a868'),H('ffe08c')],np.clip(1.05-np.abs(X-gx)/(30+(Y-150)*3.2),0,1)*.9+(noise2(h,w,16,20+k,3)-.5)*.5,bayer(h,w),.7)[lake]; s[lake,3]=255
        by=142
        for wv in range(4): x_=30+wv*17+k*4; e=(np.abs(((X-gx)/x_)**2+((Y-168)/(x_*.17))**2-1)<.05)&lake; s[e,:3]=lerp(s[e,:3],H('ffe9a0'),.5)
        def petal(a,L,W_,tip,cols,inner):
            ca,sa=math.sin(a),math.cos(a); bx=gx+ca*30; P=[(bx-W_*.5,by+2),(bx-W_*.62+ca*L*.3,by-sa*L*.45),(bx+ca*L*.62-W_*.2,by-sa*L*.85),(bx+ca*L*tip,by-sa*L),(bx+ca*L*.62+W_*.2,by-sa*L*.85),(bx+W_*.62+ca*L*.3,by-sa*L*.45),(bx+W_*.5,by+2)]; m=pm(w,h,P); v=(by-Y)/max(6,L*abs(sa)+4); u=np.abs(X-(bx+ca*L*.8*np.clip(v,0,1)))/(W_*.5); s[m,:3]=ramp_at(cols,np.clip((1-v*.9 if inner else .15+.3*v)-u*.22,0,1),bayer(h,w),.6)[m]; s[m,3]=255; mid_=m&(np.abs(X-(bx+ca*L*.8*np.clip(v,0,1)))<.7); s[mid_,:3]=lerp(s[mid_,:3],cols[-1] if inner else cols[0],.45); e=m&~(np.roll(m,1,0)&np.roll(m,1,1)&np.roll(m,-1,1)); s[e]=(*(H('ffe9a8') if inner else H('f0b460')).astype(int),255)
        IN=[H(x) for x in('2c5a5c','5a7a62','b09a5c','f0c066','ffe690')]; OU=[H(x) for x in('0e2436','1a3c4a','2e5a5c','6a7c5e')]
        for a in(-1.02,1.02,-.68,.68,-.34,.34,0): petal(a,62,25,1.,IN,True)
        ink(s,em(w,h,gx,by,47,8),H('b8904a')); ink(s,em(w,h,gx,by-.6,44,6.6),H('ffd06a')); ink(s,em(w,h,gx,by-1.4,30,4.2),H('ffeaa0')); ink(s,em(w,h,gx,by-1.8,14,2.4),H('fffbe0'))
        body=pm(w,h,[(gx-47,by),(gx-40,by+13),(gx-20,by+22),(gx,by+24),(gx+20,by+22),(gx+40,by+13),(gx+47,by),(gx+30,by+6),(gx,by+8.4),(gx-30,by+6)]); s[body,:3]=ramp_at(OU,.55-np.abs(X-gx)/90.-(Y-by)/60.,bayer(h,w),.6)[body]; s[body,3]=255
        for a in(-.98,.98,-.56,.56,0):
            x=gx+a*40; y0=by+7-abs(a)*6; L=24-abs(a)*6; m=pm(w,h,[(x-13,y0+3),(x-10+a*4,y0+L*.55),(x+a*12,y0+L),(x+10+a*4,y0+L*.55),(x+13,y0+3),(x+7,y0-3),(x,y0-6),(x-7,y0-3)]); s[m,:3]=ramp_at(OU,.62-(Y-y0)/L*.55-np.abs(X-x-a*5)/40,bayer(h,w),.6)[m]; s[m,3]=255; e=m&~np.roll(m,1,0); s[e]=(*H('ffd98c').astype(int),255); e=m&~np.roll(m,1,1); s[e,:3]=lerp(s[e,:3],H('d8b46c'),.5)
        for x0,b in((gx-31,3),(gx-12,2),(gx+11,3),(gx+30,2)):
            y0=by+4+int(3*(1-abs(x0-gx)/40.)); y1=170
            for q in range(b): c=(np.arange(y0,y1)+k*3+q*5)%12; [s.__setitem__((yy,int(x0+q)),(*(H('fff6cc') if t<4 else H('ffd26a') if t<9 else H('e8a850')).astype(int),255)) for yy,t in zip(range(y0,y1),c)]
            ink(s,em(w,h,x0+b/2,y1,b+4,2),H('ffe9a0'))
        cone=(np.abs(X-gx)<2+(Y-20)*.13)&(Y>20)&(Y<by-2)&(bayer(h,w)<.34-.1*np.sin(k*1.57)); s[cone&(s[...,3]==0)]=(*H('d8c27c').astype(int),255); c2=cone&(s[...,3]>0); s[c2,:3]=lerp(s[c2,:3],H('fff2b8'),.35)
        halo(s,gx,by-8,90,H('ffd878'),.45,6); fr.append(s)
    save('3_spring',frames(fr),4)
    # stairs with the finders
    l=cv(w,200); C=[H('060d1c'),H('0c1a2e'),H('183448'),H('c89a5c')]; top=np.full(w,300.)
    for i in range(22): top[i*7:i*7+7]=92+i*4.0
    top[154:]=np.minimum(300,180+(np.arange(w)[154:]-154)*.9); q=Y[:200]>=top[None]; l[q,:3]=ramp_at(C[:3],.3+(fbm(200,w,9,5,18)-.5)*1.2,bayer(200,w),.6)[q]; l[q,3]=255; e=(Y[:200]>=top[None])&(Y[:200]<top[None]+1); l[e]=(*C[3].astype(int),255); e=(Y[:200]>=top[None]+1)&(Y[:200]<top[None]+3); l[e]=(*H('2c4a50').astype(int),255)
    for i,(sx,hh,a) in enumerate(((52,.62,30),(74,.6,None),(100,.64,None),(118,.5,48))):
        f=Fig(w,200,(sx,top[sx]+1),hh*.62); person(f,0,[H('0a1424'),H('14273c')],1.,a,H('0a1424')); rim(f.o,H('f0b868'),-1,0,.85); rim(f.o,H('ffd890'),0,1,.6); over(l,f.o)
        if a==30: tx,ty=sx+12,int(top[sx]-31); l[ty:ty+5,tx]=(*H('8a5f4a').astype(int),255); l[ty-4:ty,tx-1:tx+2]=(*H('ff9a4c').astype(int),255); l[ty-5:ty-1,tx]=(*H('fff0b0').astype(int),255); halo(l,tx,ty,30,H('ff9a50'),.6,4)
    save('3_stairs',l)
    fo=cave_edge(440,170,31,[H('050a16'),H('070f1e'),H('0b182a')],True,44,14); g=cave_edge(440,170,45,[H('050a16'),H('070f1e'),H('0b182a')],False,26,6); over(fo,g); save('3_front',fo)
    return [(LAY['3_back'][0],-50,-50),(LAY['3_pillars'][0],-50,-50),(fr[0],-50,-50),(LAY['3_stairs'][0],-24,-50),(LAY['3_front'][0],-60,-20)]
# ================================================================== 4 the potion
def flask(k=0):
    """round bottle with golden bands; the light turns inside it"""
    w,h=64,84; o=cv(w,h); Y,X=np.mgrid[0:h,0:w]; cx,cy,R=32,54,24; d=np.hypot(X+.5-cx,Y+.5-cy)/R; m=d<1; nk=(np.abs(X+.5-cx)<5.5)&(Y>18)&(Y<=33); a=np.arctan2(Y-cy,X-cx); lv=cy-9+np.sin(X*.22+k*1.57)*1.3; liq=m&(d<.86)&(Y>lv)
    G=[H(x) for x in('4a2e6a','6d4a92','a486c4','e6d4f4')]; o[m,:3]=ramp_at(G,.36+(cy-Y)/R*.3-(X-cx)/R*.22,bayer(h,w),.5)[m]; o[m|nk,3]=255; o[nk,:3]=ramp_at(G,.5-(X-cx)/14.,bayer(h,w),.4)[nk]
    L=[H(x) for x in('8a2f3c','cf6a3a','f4a848','ffdc7c','fffbe0')]; v=.62-d*.42+.20*np.sin(a*2+d*6-k*math.pi/2)*(d>.2)-(Y-cy)/R*.12; o[liq,:3]=ramp_at(L,v,bayer(h,w),.6)[liq]; t=m&(d<.86)&(np.abs(Y-lv)<1.1); o[t,:3]=H('fff2c0')
    e=m&(d>.9); o[e,:3]=ramp_at(G,.75-(X-cx+Y-cy)/R*.42,bayer(h,w),.4)[e]
    for x,y,a_,b in((cx-12,cy-12,3.4,5),(cx-16,cy-3,1.6,2.6)): ink(o,em(w,h,x,y,a_,b)&(d<.84),H('fff8f0'))
    o[(d>.72)&(d<.8)&(a>.25)&(a<1.2)]=(*H('ffe0a0').astype(int),255)
    GO=[H(x) for x in('7a4430','c08038','f0c060','fff0b0')]
    for y0,y1,wd in((14,19,8),(31,36,10),(74,80,15)): 
        q=(np.abs(X+.5-cx)<wd-((Y==y0)|(Y==y1-1)))&(Y>=y0)&(Y<y1); o[q,:3]=ramp_at(GO,.72-(X-cx)/wd*.5-(Y-y0)/(y1-y0)*.3,bayer(h,w),.4)[q]; o[q,3]=255
    q=pm(w,h,[(27,14),(26,6),(29,3),(32,1),(35,3),(38,6),(37,14)]); ink(o,q,GO[1]); o[q&(X<31),:3]=GO[2]; o[4:7,30:32]=(*GO[3].astype(int),255)
    r=rnd(3)
    for _ in range(16):
        x,y=r.randint(16,48),36+(r.randint(40)-k*4)%40
        if liq[y,x] and d[y,x]<.75: o[y,x,:3]=H('fffbe0')
    return o
def scene4():
    w,h=380,170; cx,cy=190,64; Y,X=np.mgrid[0:h,0:w]; d=np.hypot((X-cx)/1.15,Y-cy); o=cv(w,h); o[...,:3]=ramp_at([H(x) for x in('1a0c26','2e1438','541f46','8c3a4a','cc6a48','f4a858','ffd88c')],np.clip(1.05-d/170,0,1)**1.5,bayer(h,w),.6); o[...,3]=255
    # a round window of old glass far behind
    for a in np.arange(12)*math.pi/6: q=(np.abs(np.angle(np.exp(1j*(np.arctan2(Y-cy,X-cx)-a))))*d<1.2)&(d<62); o[q,:3]=lerp(o[q,:3],H('8c3a4a'),.7)
    for rr in(30,46,62): q=np.abs(d-rr)<1.2; o[q,:3]=lerp(o[q,:3],H('7a2f48'),.85)
    save('4_window',o)
    # rays, four pictures that turn
    fr=[]
    for k in range(4):
        q=cv(w,h); an=np.arctan2(Y-cy,X-cx)+k*math.pi*2/48; m=((an*12/(2*math.pi))%1<.42)&(d>24)&(bayer(h,w)<np.clip(.8-d/150,0,.5)); q[m,:3]=ramp_at([H('fff0b8'),H('ffd488'),H('e8905c')],d/120.)[m]; q[m,3]=255; fr.append(q)
    save('4_rays',frames(fr),4)
    p=cv(w,h)
    for i,(x,ww,c) in enumerate(((128,10,('3a1640','6d2c4c','c06050')),(98,15,('2e1238','5a2346','a84e4c')),(56,24,('200c2c','42193c','8a3a48')),(2,38,('14081e','2a1030','6a2a42')))):
        for side in(0,1):
            a=x if not side else w-x-ww; A,B,C=[H(v) for v in c]; u=(X-a)/ww; m=(u>=0)&(u<1); v=u if not side else 1-u; fl=(np.sin(v*math.pi*7)>.2); p[m,:3]=np.where((v>.72)[...,None],C,np.where(fl[...,None],B,A))[m]; p[m,3]=255
            for y0,e,hh in((18+i*-5,3+i,6+i),(h-26+i*3,3+i,30)): q=(X>=a-e)&(X<a+ww+e)&(Y>=y0)&(Y<y0+hh); p[q]=(*B.astype(int),255); q&=(Y<y0+2); p[q]=(*C.astype(int),255)
    ar=(Y<20)&(np.abs(X-cx)>0)&(Y<4+18*np.clip(((np.abs(X-cx)-20)/80.),0,1)**2); p[ar&(p[...,3]==0)]=(*H('3a1640').astype(int),255); save('4_pillars',p)
    a=cv(w,h); st=[(30,128,'c06050'),(44,136,'a84e4c'),(60,145,'8a3a48')]
    for ww,y,c in st: a[y:y+10,cx-ww:cx+ww]=(*H('42193c').astype(int),255); a[y:y+2,cx-ww:cx+ww]=(*H('ffc878').astype(int),255); a[y+2:y+4,cx-ww:cx+ww]=(*H(c).astype(int),255)
    al=pm(w,h,[(cx-15,108),(cx+15,108),(cx+12,113),(cx+8,122),(cx+14,128),(cx-14,128),(cx-8,122),(cx-12,113)],False); a[al,:3]=ramp_at([H('42193c'),H('8a3a48'),H('e08a58')],.5+np.abs(X-cx)/26.-(Y-108)/30,bayer(h,w),.5)[al]; a[al,3]=255; a[106:109,cx-18:cx+18]=(*H('ffd890').astype(int),255); a[155:]=(*H('2a1030').astype(int),255); halo(a,cx,100,120,H('ffb060'),.35,5); save('4_altar',a)
    save('4_flask',frames([flask(k) for k in range(4)]),4)
    fg=Fig(460,110,(0,112),1.); r=rnd(4)
    for row,(y,hh,n,c) in enumerate(((24,.62,17,('2a1030','42193c')),(4,.82,13,('1a0a24','2a1030')),(-18,1.12,9,('0c0512','160a20')))):
        f=Fig(460,110,(0,108-y),1.); 
        for i in range(n):
            x=(i+.5)*460/n+r.uniform(-7,7); k=hh*r.uniform(.92,1.06); up=r.rand()<.62; S=-1 if x<230 else 1; P=lambda p:[(x+a*k,b*k) for a,b in p]; A,B=H(c[0]),H(c[1])
            f.poly(P([(-9,34),(-14,24),(-17,8),(-20,-10),(20,-10),(17,8),(14,24),(9,34),(0,37)]),A); f.poly(P([(-6,37),(-7,45),(0,51),(7,45),(6,37),(0,34)]),B if row<2 else A)
            if up:
                for sd in((-1,1) if r.rand()<.5 else (-S,)): f.line(P([(sd*9,30),(sd*15,42),(sd*(10+r.uniform(0,6)),60+r.uniform(0,8))]),6.5*k,4.5*k,A); 
        rim(f.o,H('ffb868') if row<2 else H('d07a4c'),0,1,.9 if row<2 else .7); lf=np.arange(460)[None]<229; rim(f.o,H('f09a58'),-1,0,.5,np.repeat(lf,110,0)); rim(f.o,H('f09a58'),1,0,.5,np.repeat(np.arange(460)[None]>231,110,0)); over(fg.o,f.o)
    save('4_crowd',fg.o)
    return [(LAY['4_window'][0],-30,-8),(LAY['4_rays'][0][:,:w],-30,-8),(LAY['4_pillars'][0],-30,-8),(LAY['4_altar'][0],-30,-8),(flask(0),128,14),(LAY['4_crowd'][0],-70,48)]
# ================================================================== 5 Death still came
def scene5():
    w,h=400,176; Y,X=np.mgrid[0:h,0:w]; o=cv(w,h); o[...,:3]=ramp_at([H(x) for x in('0c0f28','141a3e','1e2856','2c3a6e')],.75-np.hypot((X-236)/260.,(Y-60)/150.)+(fbm(h,w,20,3)-.5)*.1,bayer(h,w),.7); o[...,3]=255
    for x in range(0,w,28): o[:120,x]=lerp(o[:120,x],[0,0,20,255],.35).astype(np.uint8)
    # tall window with the moon
    wx=236; win=(np.abs(X-wx)<34)&(Y>34)&(Y<122)|(np.hypot((X-wx)/34.,(Y-36)/34.)<1)&(Y<=36); s_=sky(w,h,[H(x) for x in('1c2a68','2c4690','4a70b4','86a8d0','c8dcea')],.6,np.clip((Y-4)/120.,0,1)); stars(s_,240,5,[H('dfe8ff')],70); moon(s_,250,42,17,[H(x) for x in('a8bcdc','d4e2f0','f0f6fa','ffffff')],2,9,.15); halo(s_,250,42,60,H('dfeeff'),.4,5); m2=mountains(w,h,124,26,[H('2a4080'),H('3c5c9c'),H('7c9cc8')],5); over(s_,m2); o[win]=s_[win]
    fr=win&~ndi.binary_erosion(win,np.ones((5,5))); o[fr]=(*H('10142e').astype(int),255); o[win&(np.abs(X-wx)<1.5)]=(*H('10142e').astype(int),255)
    for y in(48,74,100): o[win&(np.abs(Y-y)<1.2)]=(*H('10142e').astype(int),255)
    ow=ndi.binary_dilation(win,np.ones((7,7)))&~win; o[ow]=(*H('2c3a6e').astype(int),255); o[ow&(X<wx)]=(*H('3c4e86').astype(int),255)
    o[128:]=lerp(o[128:],[8,8,26,255],.45).astype(np.uint8); o[126:129,:,:3]=H('2c3a6e'); 
    beam=(Y>122)&(np.abs(X-(wx-(Y-122)*1.5))<40+(Y-122)*.3); o[beam,:3]=ramp_at([H('2c3a6e'),H('5a78b0'),H('a8c4e0')],.7-(Y-122)/90.-(np.abs(((X+(Y-122)*1.5)-wx)%23-11)<1.5)*.4,bayer(h,w),.7)[beam]
    air=(Y>40)&(Y<150)&(np.abs(X-(wx-(Y-40)*.95-20))<34)&(bayer(h,w)<.2)&~win; o[air,:3]=lerp(o[air,:3],H('a8c4e0'),.3); save('5_room',o)
    # the bed of a rich man
    b=cv(260,170); Z=lambda *a:b.__setitem__((slice(a[1],a[3]),slice(a[0],a[2])),(*H(a[4]).astype(int),255)); y_,x_=np.mgrid[0:170,0:260]
    for x in(6,176): Z(x,8,x+8,150,'3a2444'); Z(x,8,x+3,150,'6a4460'); Z(x-3,2,x+11,9,'8a5f60'); Z(x-3,2,x+11,4,'d0a07a')
    hb=pm(260,170,[(10,60),(14,44),(24,36),(36,30),(48,36),(58,44),(60,60),(60,140),(10,140)]); ink(b,hb,H('4a2c4c')); e=hb&~np.roll(hb,1,0); b[e]=(*H('d0a07a').astype(int),255)
    pl=pm(260,170,[(18,98),(22,78),(34,68),(50,72),(56,90),(52,100)]); b[pl,:3]=ramp_at([H(x) for x in('5a6098','98a4cc','e4ecf6')],.95-(y_-68)/36.,bayer(170,260),.5)[pl]; b[pl,3]=255
    f=Fig(260,170,(66,108),1.); f.poly([(-22,8),(-20,20),(-12,28),(2,27),(14,18),(26,8),(20,0),(-18,0)],H('c4b4cc')); f.line([(-4,24),(2,12),(4,2)],1.6,1.6,H('8a7ca8')); f.line([(4,22),(24,26),(42,34)],6.5,4,H('d8cade')); f.line([(4,20),(24,23),(40,31)],2,1.4,H('8a7ca8')); f.line([(41,34),(47,37),(51,40)],2.4,1.2,H('dcae9c')); f.line([(45,35),(51,35)],1.2,1,H('dcae9c'))
    f.poly([(-14,28),(-17,38),(-14,47),(-6,50),(2,47),(4,40),(6,37),(3,34),(1,28),(-6,25)],H('c89a90')); f.poly([(-5,48),(2,47),(4,40),(6,37),(3,34),(-1,36)],H('ecc4b0')); f.poly([(-4,35),(4,34),(5,28),(1,20),(-6,15),(-10,22),(-9,30)],H('e8eaf4')); f.line([(-6,31),(-5,20)],1.4,1,H('a8acd0')); f.poly([(-16,30),(-19,40),(-14,50),(-8,50),(-12,40),(-11,30)],H('dfe2f0')); f.dot(1,41,H('4a2c4c'),2,1)
    f.poly([(-16,47),(-18,58),(-13,53),(-9,60),(-4,54),(1,59),(3,48),(-6,51)],H('e0a848'),False); f.poly([(-9,60),(-4,54),(1,59),(3,48),(-4,50)],H('ffe08c'),False); f.dot(-7,53,H('d0485c'),2,2); over(b,f.o)
    sh=pm(260,170,[(14,100),(40,94),(90,96),(140,102),(176,108),(184,122),(186,150),(12,150)]); b[sh,:3]=ramp_at([H(x) for x in('2a2450','46407a','7478ac','b8c4dc')],.72-(y_-96)/60.+np.sin(x_*.13+y_*.06)*.16+(x_-60)/500.,bayer(170,260),.6)[sh]; b[sh,3]=255
    bl=pm(260,170,[(70,99),(110,94),(150,101),(180,108),(188,124),(189,146),(180,142),(168,150),(150,143),(130,150),(110,143),(92,149),(78,130)]); b[bl,:3]=ramp_at([H(x) for x in('3a1236','6a1f48','a03a58','dc7a78')],.66-(y_-96)/62.+np.sin(x_*.19-y_*.08)*.2,bayer(170,260),.6)[bl]; b[bl,3]=255; e=bl&~np.roll(bl,1,0); b[e,:3]=H('f0a898')
    fk=Fig(260,170,(120,102),1.); fk.poly([(-8,4),(-4,9),(3,9),(7,4),(4,-2),(-4,-2)],H('8a78b0')); fk.poly([(-7,3),(-1,4),(5,3),(3,-1),(-4,-1)],H('e09a48')); fk.line([(6,5),(14,8)],3,3,H('a898c8')); fk.line([(14,8),(17,9)],4,4,H('f0c060')); fk.dot(-4,7,H('ffffff'),3,1); over(b,fk.o); halo(b,121,98,20,H('ffb868'),.3,3)
    cur=[(0,(-6,-4),(22,-4),(20,40),(10,80),(14,150),(-6,150)),(1,(166,-4),(192,-4),(194,150),(178,150),(182,80),(172,30))]
    for i,*P in cur: m=pm(260,170,P); b[m,:3]=ramp_at([H(x) for x in('2a0e34','541a48','8a3058','c05a6c')],.42+np.sin(x_*.55+np.sin(y_*.05)*2)*.36+(x_%40)/300.,bayer(170,260),.5)[m]; b[m,3]=255
    top_=(y_<14+4*np.abs(np.sin(x_*.11)))&(x_<196); b[top_,:3]=ramp_at([H(x) for x in('2a0e34','541a48','8a3058')],.5+np.sin(x_*.4)*.4,bayer(170,260),.5)[top_]; b[top_,3]=255; q=top_&~np.roll(top_,-1,0); b[q]=(*H('e0a848').astype(int),255); save('5_bed',b)
    fr=[]
    for k in range(4):
        P=cv(170,170); sw=[0,1,1.8,.8][k]; D=[H('070816'),H('10122a'),H('20264a'),H('6a86b8')]; f=Fig(170,170,(96,164),1.36,True); f.poly([(-10,80),(-26,60),(-32,34),(-40-sw,10),(-48-sw,0),(30,0),(20,40),(10,80)],D[0])
        b_=f.poly([(-6,99),(3,100),(10,95),(13,88),(11,81),(8,77),(12,70),(14,56),(14,38),(17,20),(26+sw*.4,3),(14,1),(6,3),(-2,0),(-10,3),(-24,0),(-18,20),(-15,42),(-15,60),(-13,73),(-10,84),(-10,93)],D[1])
        for p,ww,q in(([(-6,70),(-9,45),(-16,4)],3,0),([(3,64),(3,36),(1,3)],3,0),([(9,58),(11,32),(16,4)],2.2,0),([(-2,60),(-4,34),(-9,3)],1.6,2),([(7,52),(7,28),(9,4)],1.6,2),([(-9,86),(-6,96),(3,98)],1.4,2)): f.line(p,ww,ww,D[q],inside=b_)
        f.poly([(4,94),(11,91),(12,86),(9,80),(4,81),(1,87)],D[0]); f.poly([(8.4,90),(11.4,88.5),(11.4,85.5),(9.8,81.6),(8,83),(7.6,87)],H('8a92b8')); f.poly([(9.8,89.5),(11.6,88),(11.2,85),(10,82.4)],H('dfe8f4')); f.dot(11.6,87.2,D[0],3,1)
        S=Fig(170,170,(96,164),1.36,True); scythe(S,(-22,0),(-18,95),[H('6a5a70'),H('3a3048'),H('a88a70')],[H('8ea4cc'),H('4a5a8c'),H('f0f8ff')],.62,-1,2.6); over(P,S.o); over(P,f.o)
        g=Fig(170,170,(96,164),1.36,True); g.poly([(0,69),(9,67),(20,60),(30,56),(33,47),(26,40),(18,38),(8,44),(0,54)],D[1]); g.line([(3,65),(16,58),(30,53)],2,1.6,D[2]); g.poly([(29,55),(33,52),(33,46),(28,45)],D[0]); g.line([(31,50),(38,49),(42,50)],3,2.4,H('b8c4dc')); g.line([(42,50),(47,53)],1.5,1,H('dfe8f4')); g.line([(42,49),(48,49)],1.5,1,H('dfe8f4')); g.line([(41,48),(46,46)],1.5,1,H('b8c4dc')); over(P,g.o); rim(P,H('a8c8ec'),-1,0,.75); rim(P,H('a8c8ec'),0,1,.4); fr.append(P)
    save('5_death',frames(fr),4)
    return [(LAY['5_room'][0],-40,-16),(LAY['5_bed'][0],6,-6),(fr[0],156,-26)]
# ================================================================== 6 the blow
def scene6():
    w,h=400,176; Y,X=np.mgrid[0:h,0:w]; ex,ey=222,70; d=np.hypot(X-ex,Y-ey); o=sky(w,h,[H(x) for x in('16060f','2c0a1a','521022','86202a','c04032','ec7a40','ffc070')],.7,np.clip(Y/150.,0,1)); 
    an=np.arctan2(Y-ey,X-ex); ray=(np.sin(an*13)+np.sin(an*29+2)*.7>.5)&(d>60)&(bayer(h,w)<np.clip(.7-d/260,0,.5)); o[ray,:3]=lerp(o[ray,:3],H('ff9a50'),.4); over(o,cloudbank(w,h,4,[H(x) for x in('3a0c1c','6a1826','a83430','e87848')],13,(8,20),104)); over(o,cloudbank(w,h,14,[H(x) for x in('220812','420e1e','7a2028','c04a38')],12,(8,18),22))
    halo(o,ex,ey,104,H('ff8a48'),.8,8); m=(d<58)&(d>=0); o[m]=(*H('ffd890').astype(int),255); m=d<54; o[m,:3]=ramp_at([H('1a0610'),H('2c0a18'),H('4a1020')],(d/54)**3-(fbm(h,w,18,5)-.5)*.3,bayer(h,w),.6)[m]; q=(d>=52)&(d<58)&(X-ex+Y-ey<-20); o[q]=(*H('fff6d0').astype(int),255); save('6_sky',o)
    f=Fig(300,220,(170,214),.84,True); D=[H('0c0410'),H('1c0a1c'),H('34142c'),H('702a38')]
    # the cloak opens like wings
    f.poly([(-10,170),(-50,178),(-88,160),(-122,120),(-138,70),(-130,44),(-120,60),(-112,28),(-98,50),(-86,14),(-70,38),(-56,4),(-30,20),(0,0),(34,16),(52,4),(62,34),(80,12),(88,46),(102,30),(104,66),(112,60),(100,110),(74,146),(40,166)],D[0])
    for p in([(-20,150),(-60,120),(-92,50)],[(-14,140),(-44,96),(-60,20)],[(24,150),(56,110),(78,40)],[(18,140),(38,90),(50,24)],[(-26,160),(-80,140),(-118,80)]): f.line(p,3,1.4,D[2])
    b=f.poly([(-30,128),(-24,146),(-26,164),(-20,184),(-6,198),(10,200),(24,190),(31,174),(30,158),(26,146),(34,130),(40,96),(36,50),(44,10),(-46,10),(-36,60),(-38,100)],D[1])
    for p,ww,q in(([(-14,140),(-20,90),(-26,12)],6,0),([(8,132),(6,80),(4,12)],6,0),([(24,128),(28,80),(26,14)],5,0),([(-4,132),(-8,80),(-12,14)],2.4,2),([(16,128),(18,70),(16,14)],2.4,2),([(-22,160),(-16,184),(0,196)],3,2),([(-26,128),(-28,90),(-34,20)],2.4,2)): f.line(p,ww,ww,D[q],inside=b)
    f.poly([(0,188),(16,186),(26,172),(26,158),(18,146),(4,146),(-4,160),(-6,176)],D[0]); f.poly([(8,182),(19,180),(25,170),(24,160),(18,151),(10,150),(3,160),(2,172)],BONE[0]*np.array([.8,.55,.6])); f.poly([(13,181),(21,177),(25,169),(24,160),(18,152),(14,160)],H('e8b8a0')); f.poly([(8,172),(13,174),(13,166),(8,165)],D[0]); f.poly([(17,174),(23,172),(22,166),(17,166)],D[0]); f.dot(11,170,H('fff0c0'),2,2); f.dot(19,170,H('fff0c0'),2,2); f.line([(12,157),(21,158)],1.2,1,D[0]); f.line([(15,164),(16,161)],1.6,1,D[0])
    S=Fig(300,220,(170,214),.84,True); scythe(S,(36,70),(-34,206),[H('8a4a40'),H('4a2030'),H('d09060')],[H('d07a58'),H('6a2834'),H('ffe6b0')],1.75,1,4.4)
    A=cv(300,220); over(A,f.o); over(A,S.o); g=Fig(300,220,(170,214),.84,True); 
    for sh,hand,hh in(((-26,142),(-13,166),1),((30,134),(16,109),1)):
        g.poly([(sh[0]-8,sh[1]-16),(sh[0]-4,sh[1]+6),((sh[0]+hand[0])/2,(sh[1]+hand[1])/2+10),(hand[0]+2,hand[1]+8),(hand[0]+6,hand[1]-6),((sh[0]+hand[0])/2+4,(sh[1]+hand[1])/2-20)],D[1]); g.line([sh,((sh[0]+hand[0])/2,(sh[1]+hand[1])/2+5),(hand[0],hand[1]+4)],2.4,2,D[2])
        for q in range(4): g.line([(hand[0]-5,hand[1]+5-q*3.4),(hand[0]+4,hand[1]+7-q*3.4)],2.4,2,H('e8b8a0') if q%2==0 else H('b08078'))
    over(A,g.o); rim(A,H('ff9a58'),1,0,.7); rim(A,H('ffc080'),0,1,.75); save('6_death',A)
    # the hill and the one who came
    W=460; l=cv(W,110); t=np.interp(np.arange(W),[0,40,84,108,132,170,230,460],[64,50,33,27,34,60,86,96])+noise1(W,5,((14,1),(5,.6)))*2; over(l,hill(W,110,t,[H(x) for x in('b04a34','4a1420','240a14','12060e')],7,.8,4.)); grass_edge(l,t,[H('4a1420'),H('240a14'),H('8a2c2a')],3,420,8); save('6_hill',l)
    fr=[]
    for k in range(4):
        sw=[0,2.2,3.4,1.4][k]; f=Fig(110,90,(62,86),.44); C=[H('0a040c'),H('1c0a16'),H('3a1420')]; f.poly([(-4,74),(-20,62),(-40-sw,48),(-66-sw*2,42+sw),(-58-sw,34),(-70-sw*2,24),(-46-sw,22),(-52-sw,8),(-24,16),(-6,30)],C[2]); f.line([(-6,68),(-34,46),(-58-sw,34)],2,1.4,C[0])
        f.line([(-4,40),(-12,20),(-16,0)],6,4,C[0]); f.line([(4,40),(14,22),(15,0)],6,4,C[0]); f.poly([(-9,74),(-10,52),(-8,34),(8,34),(9,54),(8,74)],C[1]); f.poly([(-6,76),(-7,88),(0,94),(7,88),(6,77),(0,73)],C[0]); f.line([(6,70),(20,78),(30,92)],4.4,3.4,C[1]); f.line([(6,66),(18,76),(28,90)],4,3,C[0])
        f.line([(27,86),(52,142)],2.2,1.2,H('fff0d0'),False); f.line([(23,96),(35,90)],1.6,1.6,H('d09060'),False); rim(f.o,H('ffb070'),-1,0,.95); rim(f.o,H('ff9a58'),0,1,.6); fr.append(f.o)
    save('6_figure',frames(fr),4)
    return [(LAY['6_sky'][0],-50,-14),(LAY['6_death'][0],96,-32),(LAY['6_hill'][0],-24,66),(fr[0],24,8)]
# ================================================================== 7 the road without an end
def scene7():
    w,h=370,164; mx,my=152,64; Y,X=np.mgrid[0:h,0:w]; o=sky(w,h,[H(x) for x in('10131f','1a2030','28303f','3b4650','56636a','7a8684','a3a89c')],.7,np.clip(Y/118.,0,1)); stars(o,30,4,[H('6d7a88')],60); halo(o,mx,my,90,H('a8b4b0'),.3,5)
    over(o,cloudbank(w,h,7,[H(x) for x in('28303f','3b4650','56636a','7a8684')],16,(6,16),92))
    M=cv(w,h); moon(M,mx,my,40,[H(x) for x in('4a5660','6d7a7e','98a29c','c0c6ba')],3,22,.3); cr=[(mx+6,my-42),(mx-2,my-26),(mx+7,my-12),(mx-5,my+4),(mx+5,my+18),(mx-3,my+42)]; c=lm(w,h,cr,3.4,3.4,False); lf=(X<np.interp(Y,[p[1] for p in cr],[p[0] for p in cr])); 
    for p in([(mx+6,my-12),(mx+22,my-4),(mx+30,my+8)],[(mx-4,my+4),(mx-20,my+10),(mx-30,my+24)]): c|=lm(w,h,p,2,.8,False)
    M[c]=0; H1,H2=M.copy(),M.copy(); H1[~lf]=0; H2[lf]=0; over(o,H1,-3,2); over(o,H2,3,-2); over(o,cloudbank(w,h,91,[H(x) for x in('3b4650','56636a','7a8684')],9,(3,9),104)); save('7_sky',o)
    f=mountains(w,h,130,40,[H('2c3640'),H('3f4c54'),H('6d7a7e')],8); f[:,np.abs(np.arange(w)-mx)<56]=0; ab=(Y>=112+noise1(w,3,((12,1),(5,.5)))[None]*2)&(f[...,3]==0); f[ab,:3]=ramp_at([H('56636a'),H('333e46'),H('1e262d'),H('12171c')],(Y-110)/16.,bayer(h,w),.8)[ab]; f[ab,3]=255; save('7_far',f)
    W=490; hh=150; l=cv(W,hh); x=np.arange(W); 
    for b,a,sd,cs in((52,9,3,('56636a','3f4c54','2f3a44','252e38')),(68,8,9,('4c5a58','36433f','2a3536','20282c')),(88,9,21,('3f4c48','2c3836','20292c','181e24'))):
        t=b+a*np.sin(x*.017+sd)+noise1(W,sd,((30,1),(9,.3)))*2.2
        if sd!=21: t=t+np.where(np.abs(x-256)<np.array(30 if sd==3 else 26),60*(1-np.clip((np.abs(x-256)-18)/10.,0,1)),0)      # the ground has gone where the gate stood
        over(l,hill(W,hh,t,[H(q) for q in cs],sd,.7,9.))
    R=road(l,[(250,58,7),(262,66,10),(246,78,15),(270,96,24),(228,122,34),(150,152,48)],[H(q) for q in('2f3a44','4c5860','76827f','9aa39a','b8bcae')]); over(l,cv(1,1))
    yy,xx=np.mgrid[0:hh,0:W]; edge=R&(yy<62+2*np.sin(xx*1.1)); l[edge]=0
    for a,b,q in((244,51,4),(256,44,3),(249,36,2),(264,53,2)): st=pm(W,hh,[(a-q,b),(a-1,b-q*.7),(a+q,b-1),(a+q*.6,b+q),(a-q*.5,b+q*.9)],False); ink(l,st,H('4c5860')); e=st&~np.roll(st,1,0); l[e]=(*H('9aa39a').astype(int),255)
    r=rnd(5)
    for _ in range(300):
        a,b=r.randint(W),int(60+88*r.rand()**.75)
        if R[b,max(0,a-3):a+4].any() or not l[b,a,3]: continue
        k=(b-50)/95; lily(l,a,b,int(1+5*k),[H('2f3a38'),H('4c5a58'),H('76827f'),H('98a29c')],r.randint(999),0 if k<.35 else 1)
    save('7_land',l)
    # the scythe, close by
    g=cv(330,150); f=Fig(330,150,(0,150),1.); BL=[H('c6d2d6'),H('66747e'),H('f4faf6')]; O_=[(80,44),(86,76),(110,102),(154,116),(210,112),(256,90),(288,52),(306,-6)]; I_=[(282,42),(246,72),(204,90),(160,93),(130,80),(112,62),(108,42)]; M_=[(300,8),(284,48),(250,80),(206,100),(158,104),(122,91),(100,68),(95,43)]
    m=f.poly(O_+I_,BL[1]); in_=f.poly(O_+M_,BL[0],inside=m); f.line([(306,-6)]+I_,1,2.2,BL[2],inside=m)
    n=fbm(150,330,9,4,5)>.60; g_=f.o; q=m&n; g_[q,:3]=lerp(g_[q,:3],H('56636a'),.35)
    for p,ww in(([(178,122),(172,108),(182,101),(173,92),(177,84)],4.),([(172,108),(156,106),(146,98)],1.7),([(182,101),(200,104),(210,96)],1.5),([(96,76),(106,72),(112,62)],1.5),([(262,84),(256,76),(248,72)],1.4)): k=lm(330,150,f.pts(p),ww,ww*.6,False); g_[k&(ww>3)]=0; g_[k&(ww<3)]=(*H('3b4650').astype(int),255)
    rim(f.o,H('f4faf6'),0,1,.6); wd=[H('8a7468'),H('4e4248'),H('b89c84')]
    f.line([(93,46),(88,28),(80,12)],9,8,wd[1],False); f.line([(91,46),(86,28),(78,12)],3,3,wd[0],False)
    for a,b in((72,2),(77,3),(82,5),(86,9)): f.line([(80,13),(a,b)],2.4,.8,wd[2],False)
    f.poly([(76,38),(112,36),(111,49),(78,52)],H('9a8a68'),False); f.poly([(76,49),(112,46),(111,49),(78,52)],H('d8c894'),False); f.poly([(76,38),(112,36),(112,38),(76,40)],H('5e5448'),False)
    over(g,f.o); save('7_scythe',g)
    s_=Fig(170,60,(0,60),1.); s_.line([(10,16),(150,30)],7,7,wd[1],False); s_.line([(10,18),(150,32)],2.6,2.6,wd[0],False); 
    for a,b in((4,20),(2,15),(6,11)): s_.line([(12,16),(a,b)],2,.8,wd[2],False)
    save('7_shaft',s_.o)
    W=460; o=cv(W,70); t=26+5*np.sin(np.arange(W)*.021)+noise1(W,77,((22,1),(7,.4)))*2; over(o,hill(W,70,t,[H(q) for q in('4c5a58','2c3836','1a2226','12171c')],4,.5,5.)); grass_edge(o,t,[H('3f4c48'),H('2c3836'),H('56666a')],3,520,9); r=rnd(8)
    for i in range(40):
        a=r.randint(W); y=int(t[a])+r.randint(0,14); k=r.randint(7,14)
        if i%6==0: lily(o,a,y,k,[H('5a7068'),H('b4bcc0'),H('e8ece6'),H('fffdf0')],r.randint(999),2)
        else:                                     # hanging heads
            sd=1 if r.rand()<.5 else -1; st=[(a,y),(a,y-k*.7),(a+sd*3,y-k),(a+sd*6,y-k+3)]; ink(o,lm(W,70,st,1.2),H('46564e')); ink(o,em(W,70,a+sd*6.5,y-k+4.5,1.8,2.2),H('98a29c'))
    save('7_front',o)
    return [(LAY['7_sky'][0],-28,-8),(LAY['7_far'][0],-30,-18),(LAY['7_land'][0],-126,32),(LAY['7_scythe'][0],-60,-26),(LAY['7_shaft'][0],2,86),(LAY['7_front'][0],-60,96)]
# ================================================================== 8 nobody can die
def bent(f,x,c,k=1.,kind='cane',seed=0):
    """tired people walking to the left"""
    P=lambda p:[(x+a*k,b*k) for a,b in p]; A,B,C_,SK=c; q=rnd(seed); T=1.*k*f.k
    if kind=='crutch': f.line(P([(16,64),(20,0)]),2.4*T,2.4*T,H('6d5a4a')); f.line(P([(11,64),(21,63)]),2.6*T,2.6*T,H('6d5a4a'))
    f.line(P([(2,30),(6,14),(8,0)]),6*T,4.6*T,A); f.line(P([(8,0),(2,0)]),3*T,3*T,A)
    if kind=='crutch': f.line(P([(-4,30),(-8,18),(-2,8)]),5.6*T,4*T,H('b8b09c')); [f.line(P([(-9,20-i*4),(-2,17-i*4)]),1*T,1*T,H('7a7468')) for i in range(3)]
    else: f.line(P([(-4,30),(-9,15),(-8,0)]),6*T,4.6*T,B); f.line(P([(-8,0),(-14,0)]),3*T,3*T,B)
    b=f.poly(P([(-12,58),(-18,44),(-14,22),(-18,10),(-8,13),(0,9),(8,14),(14,8),(13,32),(12,52),(6,66),(-4,68)]),B); f.line(P([(-2,60),(-4,34),(-6,12)]),2.6*T,2.6*T,A,inside=b); f.line(P([(7,56),(7,34),(8,14)]),3*T,3*T,A,inside=b); f.line(P([(-12,54),(-14,38),(-12,20)]),1.8*T,1.8*T,C_,inside=b)
    f.poly(P([(-26,58),(-25,68),(-18,74),(-10,72),(-7,64),(-11,56),(-20,53)]),SK if kind!='hood' else B)
    if kind=='hood': f.poly(P([(-26,58),(-25,66),(-19,68),(-15,62),(-18,55)]),A); f.dot(x-22*k,62*k,H('d8e0b0'),1,1)
    else:
        f.poly(P([(-19,75),(-9,73),(-5,64),(-9,55),(-12,62),(-16,69)]),H('b8bcae') if kind!='king' else H('d8dcd0')); f.dot(x-23*k,64*k,A,2,1); kind in('cane','king') and f.poly(P([(-24,58),(-20,46),(-14,56)]),H('b8bcae'))
    if kind=='king': f.poly(P([(-25,71),(-27,81),(-21,77),(-17,83),(-14,77),(-8,80),(-9,71),(-17,75)]),H('c8a050'),False); f.poly(P([(-17,83),(-14,77),(-8,80),(-9,71),(-14,73)]),H('8a6a40'),False)
    if kind in('cane','king'): f.line(P([(-32,40),(-31,0)]),2*T,2*T,H('6d5a4a')); f.line(P([(-10,52),(-22,44),(-31,41)]),4.6*T,3*T,C_); f.dot(x-32*k,41*k,SK,2,2)
    elif kind=='crutch': f.line(P([(6,58),(14,48),(17,40)]),4.6*T,3*T,C_)
    elif kind=='hood': f.line(P([(-8,54),(-14,40),(-24,38)]),4.6*T,3*T,C_); f.dot(x-25*k,39*k,SK,2,2)
    if kind=='crutch': f.line(P([(-25,69),(-8,69)]),3*T,3*T,H('c8c2ac'))
def dead_tree(o,x,y,L,a,w0,c,seed,dep=0):
    r=rnd(seed); 
    if L<4 or dep>6: return
    x2=x+math.cos(a)*L; y2=y-math.sin(a)*L; mx_=(x+x2)/2+r.uniform(-.12,.12)*L; m=lm(o.shape[1],o.shape[0],[(x,y),(mx_,(y+y2)/2),(x2,y2)],w0,w0*.66); ink(o,m,c)
    for i in range(2 if dep else 3): dead_tree(o,x2,y2,L*r.uniform(.6,.82),a+r.uniform(.25,.75)*(1 if i%2 else -1)+r.uniform(-.1,.1),w0*.64,c,seed*3+i+1,dep+1)
def scene8():
    w,h=420,170; Y,X=np.mgrid[0:h,0:w]; sx,sy=250,52; o=sky(w,h,[H(x) for x in('14181a','20282a','2f3b38','465446','66745a','8a9470','b0b48a')],.7,np.clip(Y/126.,0,1)); halo(o,sx,sy,96,H('ccd09a'),.45,6); over(o,cloudbank(w,h,3,[H(x) for x in('20282a','2f3b38','465446','6d7a5e')],18,(8,20),40)); m=np.hypot(X-sx,Y-sy)<19; o[m]=(*H('dfe2b0').astype(int),255); over(o,cloudbank(w,h,12,[H(x) for x in('2f3b38','465446','66745a','98a078')],14,(6,14),66)); save('8_sky',o)
    f=cv(w,h); C=[H('38463f'),H('4c5c4c'),H('66745a')]; t=104+6*np.sin(X[0]*.02)+noise1(w,4,((20,1),(6,.4)))*3; r=rnd(9)
    for i in range(15):      # houses that fell in on themselves
        a=r.randint(0,w); ww=r.randint(14,30); hh_=r.randint(12,34); y=int(t[min(w-1,a)])+6; P=[(a,y),(a,y-hh_),(a+ww*.2,y-hh_-r.randint(0,6)),(a+ww*.35,y-hh_*.7),(a+ww*.5,y-hh_-r.randint(4,16)),(a+ww*.8,y-hh_*.8),(a+ww,y-hh_*.9),(a+ww,y)]; m=pm(w,h,P,False); ink(f,m,C[0]); e=m&~np.roll(m,-1,1); f[m&~np.roll(m,1,1)]=(*C[1].astype(int),255); wd=em(w,h,a+ww*.5,y-hh_*.4,2,3); f[wd&m]=(*H('1c2422').astype(int),255)
    over(f,hill(w,h,t,[H('66745a'),H('4c5c4c'),H('38463f')],5,.6,8.)); halo(f,sx,100,120,H('8a9470'),.35,4); save('8_ruins',f)
    m_=cv(520,150); t=88+4*np.sin(np.arange(520)*.03)+noise1(520,6,((24,1),(8,.4)))*2; over(m_,hill(520,150,t,[H('56644e'),H('38463c'),H('28332e'),H('1c2422')],6,.6,9.)); r=rnd(3); D=[H('1a2220'),H('28332e'),H('46543f'),H('6d7258')]; g=Fig(520,150,(0,0),.42)
    for i in range(22): a=12+i*23+r.randint(-5,6); g.f=(a,t[min(519,a)]+3); bent(g,0,D,r.uniform(.8,1.),['cane','hood','crutch','hood'][r.randint(4)],i)
    rim(g.o,H('98a078'),0,1,.5); over(m_,g.o); save('8_far',m_)
    T=cv(200,170); dead_tree(T,96,172,46,1.62,13,H('10161a'),7); rim(T,H('465446'),-1,0,.6); save('8_tree',T)
    p=cv(620,130); t=112+noise1(620,9,((30,1),(8,.4)))*2.4; over(p,hill(620,130,t,[H('3c4a3e'),H('222c2a'),H('161d1f'),H('0e1316')],8,.6,5.)); grass_edge(p,t,[H('222c2a'),H('3c4a3e')],4,300,7); r=rnd(7)
    for i in range(90): a=r.randint(620); b=r.randint(118,129); p[b,a:a+r.randint(1,4)]=(*H('2f3b38').astype(int),255)
    g=Fig(620,130,(0,0),1.)
    for a,k,kind,c in((66,.98,'hood',('151a20','2c3038','4a4e58','c8b4a0')),(140,1.,'cane',('1c1a1e','40343a','6a5456','cfa890')),(212,1.02,'crutch',('16201e','2e4440','547064','d8b49c')),(288,.98,'king',('24141e','522638','8a4050','c8a898')),(366,.94,'hood',('16181c','30343a','50545c','b8a898')),(434,1.,'cane',('1a1e16','3c4430','626c4c','cfa890')),(506,.96,'crutch',('1e1814','4a3a2c','745c44','d0ac94')),(574,1.,'hood',('151a20','2c3038','4a4e58','c8b4a0'))): g.f=(a,t[a]+2); bent(g,0,[H(q) for q in c],k,kind,a)
    rim(g.o,H('b0b48a'),0,1,.5); rim(g.o,H('7a8460'),-1,0,.35); over(p,g.o); save('8_people',p)
    return [(LAY['8_sky'][0],-60,-14),(LAY['8_ruins'][0],-60,-14),(LAY['8_far'][0],-70,-6),(LAY['8_tree'][0],200,-30),(LAY['8_people'][0],-120,12)]
def traveler(k):
    """the hero from behind, his cloak and hair in the wind. k = 0..5"""
    a=k*math.pi/3; s1,s2=math.sin(a)*2.2,math.sin(a-1.1)*3.2; f=Fig(170,130,(104,124),.8); D=[H('1a1830'),H('36324e'),H('544e6c'),H('8a86a0')]
    f.line([(-5,30),(-6,14),(-7,0)],6.4,5.4,D[0]); f.line([(6,30),(9,14),(10,0)],6.4,5.4,D[0]); f.line([(-7,1),(-3,1)],3.4,3.4,H('4a3430')); f.line([(10,1),(14,1)],3.4,3.4,H('4a3430'))
    b=f.poly([(-13,74),(-16,56),(-14,40),(-24+s1*.4,24),(-44+s1,14+s2*.5),(-58+s1,18+s2),(-50+s1,8+s2),(-60+s1*1.4,4+s2*1.2),(-34+s1,3),(-30+s1,-1),(-12,8),(0,12),(12,14),(14,40),(15,58),(12,74),(0,80)],D[1])
    for p,ww,q in(([(-6,72),(-8,46),(-24+s1*.6,18),(-46+s1,8+s2)],2.6,0),([(3,72),(2,44),(-8,14)],2.6,0),([(9,66),(9,44),(8,16)],2,0),([(-1,70),(-3,44),(-16,16)],1.4,2),([(-11,66),(-12,46),(-30+s1*.6,22),(-50+s1,15+s2)],1.4,2)): f.line(p,ww,ww,D[q],inside=b)
    f.poly([(-14,74),(-8,82),(0,84),(8,82),(14,73),(10,66),(0,69),(-10,66)],D[2]); f.line([(-12,73),(0,77),(12,72)],1.6,1.6,D[0])
    # the sword on his back
    f.line([(-16,38),(9,74)],4.6,4.6,H('4a3a4c'),False); f.line([(-15,41),(8,75)],1.4,1.4,H('8a7080'),False); f.line([(4,80),(15,71)],2.8,2.8,H('c0a070'),False); f.line([(10,77),(17,87)],2.6,2.6,H('5a4048'),False); f.dot(16,90,H('ffe0a0'),3,3)
    # white hair in the wind
    f.poly([(-9,82),(-14+s1*.4,90),(-16+s1*.6,97+s2*.3),(-11,96),(-9,102),(-3,101),(1,105),(6,100),(10,97),(10,88),(7,81),(0,79)],H('b8b0cc')); f.poly([(-7,84),(-10,92),(-7,99),(-2,99),(1,103),(6,98),(9,95),(8,88),(4,90),(0,86),(-3,91)],H('e6e0ee')); f.line([(-2,98),(-4,90),(-3,84)],1.4,1,H('8a86a8')); f.line([(5,96),(4,90)],1.2,1,H('b8b0cc')); f.poly([(-13,92),(-22+s1,95+s2*.6),(-15,96)],H('b8b0cc'))
    return f
# ================================================================== 9 the traveler
def scene9():
    w,h=400,190; Y,X=np.mgrid[0:h,0:w]; sx,sy=226,96; o=sky(w,h,[H(x) for x in('1c1c44','30306a','564a8a','8a649c','c4809c','f0a48c','ffcf90','fff0c0')],.7,np.clip(Y/98.,0,1)); stars(o,60,9,[H('a8a4e0'),H('ffffff')],44); an=np.arctan2(Y-sy,X-sx); ray=(np.sin(an*22)+np.sin(an*37+1)*.6>.55)&(bayer(h,w)<np.clip(.6-np.hypot(X-sx,Y-sy)/300,0,.4)); o[ray,:3]=lerp(o[ray,:3],H('fff0c0'),.35); halo(o,sx,sy,120,H('ffdca0'),.6,7,ry=80)
    over(o,cloudbank(w,h,6,[H(x) for x in('6a5490','a86c98','e89a90','ffd8a0')],18,(7,18),48)); over(o,cloudbank(w,h,16,[H(x) for x in('8a609c','cc8094','f8b48c','ffe8b0')],14,(4,11),76)); m=np.hypot(X-sx,Y-sy)<24; o[m]=(*H('fffbe4').astype(int),255); hz=98
    v=np.clip((Y-hz)/60.,0,1); sea=Y>=hz; o[sea,:3]=ramp_at([H(x) for x in('f0b090','c4889c','8a6ea0','54558c','30407a')],v+(noise2(h,w,22,4,3)-.5)*.35,bayer(h,w),.7)[sea]
    gl=sea&(np.abs(X-sx)<10+(Y-hz)*.75)&(noise2(h,w,9,8,2)>.44+np.abs(X-sx)/160.); o[gl]=(*H('fff0c0').astype(int),255); gl2=sea&(np.abs(X-sx)<22+(Y-hz)*1.1)&(noise2(h,w,11,28,2)>.60); o[gl2&~gl]=(*H('ffc894').astype(int),255); save('9_sky',o)
    # five islands: ogres, fire, the crossing, gold, shadow
    f=cv(w,h)
    def isle(x,y,ww,hh_,c,seed):
        n=noise1(ww*2+1,seed,((10,1),(4,.6)))*2; top=[]; xs=np.arange(-ww,ww+1); u=xs/ww; tp=y-hh_*np.sqrt(np.clip(1-u*u,0,1))-n*np.clip(1-u*u,0,1); 
        for i,a in enumerate(xs+x):
            if 0<=a<w: q=int(tp[i]); L=max(1,y-q); f[q:y,a]=(*(c[1] if (i*7+seed)%9<6 else c[0]).astype(int),255); f[q:q+1+(L>5),a]=(*c[2].astype(int),255); f[y:y+1,a]=(*lerp(c[0],H('fff0d0'),.55).astype(int),255)
    B=lambda a,b,c_,d,q:f.__setitem__((slice(int(b),int(d)),slice(int(a),int(c_))),(*H(q).astype(int),255))
    isle(52,112,40,13,[H('44406e'),H('5a5284'),H('8a8a90')],3)
    for a,t_,ww in((36,92,5),(44,82,8),(55,88,6),(64,94,5)): B(a,t_,a+ww,102,'4a4478'); B(a,t_,a+1,102,'8a78a0'); [B(q,t_-2,q+1,t_,'4a4478') for q in range(a,a+ww,2)]
    B(47,88,49,91,'ffc070')
    isle(140,106,30,8,[H('5a3a62'),H('74486c'),H('a86a78')],5); vol=pm(w,h,[(116,104),(132,78),(136,73),(145,73),(149,79),(166,104)],False); ink(f,vol,H('5e3c66')); f[vol&(X>141+(Y-73)*.1)]=(*H('8a5274').astype(int),255); [ink(f,lm(w,h,p,2.2,1.4),H('ff9a58')) for p in([(140,73),(142,84),(138,96),(141,104)],[(143,74),(149,86),(155,98)])]; B(136,72,146,74,'ffd890'); halo(f,140,72,18,H('ff8a50'),.5,4)
    isle(304,106,30,7,[H('4a6090'),H('5e7ea4'),H('98bcc4')],7)
    for a in range(282,328,6): B(a,92+(a%4),a+1,101,'5a6c98'); B(a-1,95+(a%4),a+2,96+(a%4),'5a6c98')
    B(298,86,310,101,'54709c'); [B(298+k//2,85-k,310-k//2,86-k,'6d8ab0') for k in range(12)]; B(303,90,305,95,'c4f0ec')
    isle(356,116,38,12,[H('a8785c'),H('d09c64'),H('ffdc90')],9)
    for a,t_,ww in((338,90,6),(347,80,10),(360,86,7),(370,93,5)): B(a,t_,a+ww,106,'d8a468'); B(a,t_,a+2,106,'ffe09a'); B(a+ww-2,t_,a+ww,106,'a8705c'); [B(a+k,t_-1-k,a+ww-k,t_-k,'f0c078') for k in range(ww//2+1)]
    isle(214,103,22,4,[H('3c2a5c'),H('4c346c'),H('70508c')],11); [B(a,b,a+2,100,'3c2a5c') for a,b in((204,92),(209,85),(214,79),(219,87),(224,93))]; [B(a,b-3,a+1,b,'3c2a5c') for a,b in((204,92),(209,85),(214,79),(219,87),(224,93))]
    halo(f,sx,100,120,H('ffd0a0'),.28,4,ry=50); save('9_isles',f)
    W=460; c=cv(W,150); t=np.interp(np.arange(W),[0,60,120,170,196,208,216,460],[70,58,52,50,54,70,150,150])+noise1(W,5,((16,1),(6,.5)))*2; yy,xx=np.mgrid[0:150,0:W]; mm=yy>=t[None]; e=fbm(150,W,9,6,26); vv=.62-(yy-t[None])/130.+(e-.5)*1.3; c[mm,:3]=ramp_at([H(x) for x in('17142e','28224a','43386a','6a5488')],vv,bayer(150,W),.6)[mm]; c[mm,3]=255; tp=mm&(yy<t[None]+5+(fbm(150,W,6,3)-.5)*4)&(xx<210); c[tp,:3]=ramp_at([H('28344a'),H('3f5a5e'),H('7a8a70')],1-(yy-t[None])/5.,bayer(150,W),.7)[tp]; grass_edge(c,t,[H('3f5a5e'),H('28344a'),H('a89a78')],5,260,7) if 1 else 0; c[:, 212:][yy[:,212:]<60]=0
    rr=mm&~np.roll(mm,-1,1)|mm&(xx>np.interp(yy,[50,54,70,150],[190,197,207,215])); c[rr&(xx>180)]=(*H('ffb890').astype(int),255); r=rnd(4)
    for _ in range(34): a=r.randint(6,196); lily(c,a,int(t[a])+r.randint(0,5),r.randint(3,8),[H('3f5a5e'),H('c8a8c0'),H('f4dce0'),H('fffaf0')],r.randint(999),1 if r.rand()<.6 else 2)
    save('9_cliff',c)
    fr=[]
    for k in range(6):
        f=traveler(k)
        rim(f.o,H('ffd8a0'),-1,0,.85); rim(f.o,H('ffc49a'),0,1,.4); fr.append(f.o)
    save('9_traveler',frames(fr),6)
    return [(LAY['9_sky'][0],-40,-30),(LAY['9_isles'][0],-40,-30),(LAY['9_cliff'][0],-30,40),(fr[0],-10,-32)]
# ================================================================== 10 the name
def scene10():
    w,h=360,150; Y,X=np.mgrid[0:h,0:w]; o=sky(w,h,[H(x) for x in('080814','0e0e22','171634','22204a','332c60','4a3c74')],.7,np.clip(Y/140.,0,1)); stars(o,130,3,[H('5a5890'),H('a8a4d8'),H('ffffff')],110); halo(o,180,128,110,H('8a74b8'),.4,6); over(o,mountains(w,h,150,34,[H('141232'),H('1e1a40'),H('332c60')],9)); t=126+4*np.sin(X[0]*.03)+noise1(w,4,((20,1),(6,.5)))*2; over(o,hill(w,h,t,[H('2a2850'),H('161632'),H('0c0c1e'),H('070712')],3,.5,5.)); grass_edge(o,t,[H('2a2850'),H('161632'),H('46447a')],3,330,8); save('10_night',o)
    fr=[]
    for k in range(4):
        f=Fig(90,70,(45,68),1.); q=[0,.6,1,.6][k]; f.line([(0,0),(1.5+q,14),(q,28)],2.2,1.6,H('4a7a6c')); f.poly([(1,8),(10,16),(17,15),(9,10)],H('3a6260')); f.poly([(1,5),(-9,13),(-15,11),(-8,6)],H('4a7a6c')); cx,cy=q,31
        for a,L,W_,c in((-1.25,17,5,'9a92c8'),(1.25,17,5,'9a92c8'),(-.72,20,5.6,'c8c0e4'),(.72,20,5.6,'b8b0dc'),(0,22,5.8,'e6e0f6'),(-1.02,14,4.4,'e6e0f6'),(1.02,14,4.4,'d4ccee'),(-.36,16,4.6,'fffaff'),(.36,16,4.6,'f2ecfc')):
            sa,ca=math.sin(a),math.cos(a); tx,ty=cx+sa*L,cy+ca*L-abs(sa)*abs(sa)*5; nx,ny=ca,-sa; f.poly([(cx,cy-3),(cx+sa*L*.5-nx*W_*.6,cy+ca*L*.5-ny*W_*.6),(tx,ty),(cx+sa*L*.5+nx*W_*.6,cy+ca*L*.5+ny*W_*.6)],H(c)); f.line([(cx,cy),(tx,ty)],.8,.8,H('b8b0dc'))
        for a in(-.5,-.16,.2,.52): f.line([(cx,cy),(cx+math.sin(a)*13,cy+math.cos(a)*13)],1,1,H('ffd890')); f.dot(cx+math.sin(a)*13,cy+1+math.cos(a)*13,H('ffb060'),2,2)
        fr.append(f.o)
    save('10_lily',frames(fr),4)
    return [(LAY['10_night'][0],-20,-6),(fr[0],115,60)]
if __name__=='__main__':
    which=sys.argv[1:] or [str(i) for i in range(1,11)]
    for k in which: view(globals()['scene'+k](),'film'+k)
    if len(which)>9: os.makedirs(OUT,exist_ok=True); [Image.fromarray(o).save(f'{OUT}/{n}.png') for n,(o,_) in LAY.items()]; print({n:(o.shape[1]//f,o.shape[0],f) for n,(o,f) in LAY.items()})
