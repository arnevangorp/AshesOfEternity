"""The Unclaimed (the giant that carries the boat), made like Vorath and Azrael: from pieces of the owner's own undead drawings. A piece is cut out of the drawing, turned and put in place there, and only then read point by point at the size of the ogres. Few tones, no black lines."""
import numpy as np,math,cv2,functools; from PIL import Image
CA='/home/claude/proj/ConceptArt/Undead/'; W,HH,GY=176,128,118; EYES=True
R=lambda s:np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in s.split()])
ROBE=R('161126 211a35 32284c 493b67 645388 8472ab ab9bcc'); DARK=R('110d1f 1a152d 282041 3a2f5b 504378 6c5d98 8f80b6'); LINEN=R('38304a 574e6b 7d7490 a39bb1 c8c2d0 e6e2e8'); BONE=R('2b253a 443c56 645b78 877e98 aca5b8 d0cbd6'); WOOD=R('19121b 2b1f29 41303a 5b464c 78605f 99807a'); MAUVE=R('221a2a 37293f 523c58 6f5274 8f6c90 b490b0'); VIO=R('3d1f78 6d35c4 a866f5 dcb4ff ffffff')
LN=LINEN
@functools.lru_cache(8)
def sheet(n):
    a=np.array(Image.open(CA+{'a':'35ab841a-0989-42ba-95aa-9bf9bf4a4a11.png','b':'23ff486c-aaf6-476f-8482-f160bc171c16.png'}[n]).convert('RGB')); bg=np.median(a[:40,:40].reshape(-1,3),0); d=np.abs(a.astype(int)-bg).sum(2); m=(d>24).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); return a,m
def piece(o,n,poly,at,to,p=4.5,rot=0.,flip=False,ramp=ROBE,lo=None,hi=None,gam=1.,sx=1.,holes=True,glow=True,shear=0.,dark=0.):
    """poly = where it is in the drawing; the point at of the drawing comes to the point to of the sprite; p = pixels of the drawing for one point; rot in degrees"""
    a,m=sheet(n); pm=np.zeros(m.shape,np.uint8); cv2.fillPoly(pm,[np.array(poly,np.int32)],1); k=pm&m
    if holes:
        inv=(pm&(1-m)).astype(np.uint8); c,l,s,_=cv2.connectedComponentsWithStats(inv,connectivity=4); edge=set(np.unique(l[(cv2.erode(pm,np.ones((3,3),np.uint8))==0)&(inv>0)]))
        for i in range(1,c):
            if i not in edge or s[i,4]<260: k[l==i]=1
    y,x=np.mgrid[0:HH,0:W]; q=5; f=(np.arange(q)+.5)/q-.5; t=math.radians(rot); C=[];K=[]
    for v in f:
        for u in f:
            X,Y=x+u-to[0],y+v-to[1]; X,Y=X*math.cos(t)+Y*math.sin(t),-X*math.sin(t)+Y*math.cos(t); X=X-shear*Y; X=(X/sx)*(-1 if flip else 1); sx_,sy_=np.round(at[0]+X*p).astype(int),np.round(at[1]+Y*p).astype(int); ok=(sx_>=0)&(sx_<m.shape[1])&(sy_>=0)&(sy_<m.shape[0]); sx_,sy_=sx_*ok,sy_*ok; C.append(a[sy_,sx_]); K.append(k[sy_,sx_]*ok)
    C=np.array(C).astype(float); K=np.array(K)>0; on=K.mean(0)>=.5; L=C@np.array([.30,.55,.15]); L[~K]=np.nan
    with np.errstate(all='ignore'): import warnings; warnings.simplefilter('ignore'); l=np.nanmedian(L,0); c=np.stack([np.nanmedian(np.where(K,C[...,i],np.nan),0) for i in range(3)],-1)
    v=l[on]
    if not len(v): return on
    lo_=np.percentile(v,3) if lo is None else lo; hi_=np.percentile(v,98) if hi is None else hi; g=np.clip((l-lo_)/(hi_-lo_),0,1)**gam-dark; i=np.clip(np.nan_to_num(g)*len(ramp),0,len(ramp)-1).astype(int); o[on,:3]=ramp[i][on]; o[on,3]=255
    if glow: s=(c[...,1]+c[...,2])/2-c[...,0]; e=on&(s>62)&(l>105); o[e,:3]=VIO[np.clip(((l-105)/45).astype(int),0,2)][e]
    return on
def box(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def shade(o,m,k): o[m,:3]=(o[m,:3]*k).astype(np.uint8)
FORE_L=[(436,345),(575,345),(580,470),(572,560),(548,612),(440,612),(436,480)]; FORE_R=[(850,385),(945,375),(980,480),(980,615),(912,615),(885,560),(885,520),(860,450)]
LEG_L=[(585,470),(600,395),(700,395),(705,520),(700,620),(670,680),(660,750),(690,828),(515,828),(530,740),(555,640),(585,560)]; LEG_R=[(815,560),(880,555),(890,640),(870,760),(915,822),(752,822),(780,740),(785,650)]
TOP=[(560,560),(610,390),(700,235),(790,205),(835,330),(830,470),(770,480),(690,500),(600,520)]                     # the upper cape of the hunched wanderer
CLOAK=[(495,850),(495,560),(600,380),(700,235),(790,205),(840,330),(830,460),(770,480),(700,600),(640,760)]
GOWN=[(1060,835),(1120,600),(1330,430),(1360,300),(1480,300),(1510,430),(1640,600),(1745,835)]
HOOD=[(140,352),(158,300),(190,240),(205,224),(222,218),(240,224),(256,250),(272,300),(292,352)]
SHIN=[(545,600),(600,585),(668,640),(655,750),(540,755)]; TAB=[(690,440),(812,440),(812,790),(690,790)]; TAIL=[(465,810),(500,690),(560,600),(600,610),(560,700),(520,740)]
WING=[(1035,680),(1035,100),(1265,100),(1262,200),(1225,330),(1215,480),(1100,500)]; HAND1=[(55,530),(60,470),(105,440),(140,425),(150,450),(110,530)]; HAND2=[(1215,460),(1225,415),(1262,385),(1300,372),(1302,410),(1262,465)]
def lum(o): return o[...,:3]@np.array([.3,.55,.15])
def nz(seed,sx,sy): r=np.random.RandomState(seed); return cv2.resize(r.rand(HH//sy+3,W//sx+3).astype(np.float32),(W,HH),interpolation=cv2.INTER_CUBIC)-.5
def limb(o,poly,top,length,a,b,ramp,wide=1.,dark=0.,flip=False,over=0.):
    """a piece that hangs straight down in the drawing, between two points"""
    dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); p=length/(L*(1+over)); return piece(o,'b',poly,top,a,p,math.degrees(math.atan2(-dx,dy)),flip,ramp,sx=wide*p/4.7,dark=dark)
def curve(p,n=10):
    P=np.array(p,float); P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(P)-2):
        for t in np.arange(n)/n: a,b,c,d=P[i-1:i+3]; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[P[-2]])
def hull(o,out,inn,n,seed,gone=(),ramp=WOOD):
    """a broken boat from old boards. Every point knows how far along the board it lies, so the grain runs with the bend"""
    A,E=curve(out),curve(inn); k=len(A); Z=4; U=np.full((HH*Z,W*Z),np.nan,np.float32); V=U.copy(); N=60
    for i in range(k-1):
        for j in range(N):
            v0,v1=j/N,(j+1.2)/N; q=np.array([A[i]+(E[i]-A[i])*v0,A[i+1]+(E[i+1]-A[i+1])*v0,A[i+1]+(E[i+1]-A[i+1])*v1,A[i]+(E[i]-A[i])*v1])*Z; m=[q.astype(np.int32)]; cv2.fillPoly(U,m,(i+.5)/k); cv2.fillPoly(V,m,j/N)
    U,V=U[Z//2::Z,Z//2::Z],V[Z//2::Z,Z//2::Z]; on=~np.isnan(V); u,v=np.nan_to_num(U),np.nan_to_num(V); th=np.hypot(*(E-A).T); nn=np.interp(u,np.arange(k)/k,np.where(th>15,n,np.where(th>9,n-1,np.where(th>5,2,1)))).round(); b=np.clip((v*nn).astype(int),0,n-1); f=v*nn-b; hard=nn>1; r=np.random.RandomState(seed); cuts=np.sort(r.uniform(.08,.95,(n,4)),1); s=(u[...,None]>cuts[b]).sum(-1); d=np.abs(u[...,None]-cuts[b]).min(-1); tone=r.normal(0,.55,(n,5))[b,s]
    g=np.random.RandomState(seed+1).rand(26,n*3+2).astype(np.float32); gr=cv2.remap(g,(v*(n*3)).astype(np.float32),(u*25).astype(np.float32),cv2.INTER_NEAREST); q=3.9-2.2*v+tone+np.where(gr>.80,-.9,0)+np.where(gr<.10,.6,0)+np.where(f<.22,.9,0)-np.where((f>.72)&hard,2.,0)-np.where(d<.008,1.6,0)+nz(seed+2,9,6)*1.2
    miss=np.zeros(on.shape,bool)
    for bb,ss in gone: miss|=(b==bb)&(s==ss)
    end=on&((b==n-1)&(nz(seed+5,4,3)+.5>.80)); q=np.where(miss&(U>.2)&(U<.7),.4+(np.floor(u*46)%5==0)*1.4,q); on&=~end; i=np.clip(np.round(q),0,len(ramp)-1).astype(int); o[on,:3]=ramp[i][on]; o[on,3]=255; return A,E,on
def stroke(o,p,w0,w1,ramp,b=2.6,seed=1):
    q=curve(p) if len(p)>2 else np.array([np.array(p[0])+(np.array(p[1])-p[0])*t for t in np.linspace(0,1,24)],float); d=np.gradient(q,axis=0); d/=np.maximum(np.hypot(*d.T)[:,None],1e-6); no=np.stack([-d[:,1],d[:,0]],1); no*=np.where(no[:,1:]>0,1,-1); w=np.linspace(w0,w1,len(q)); Y,X=np.mgrid[0:HH,0:W]; D=np.sqrt((X[...,None]-q[:,0])**2+(Y[...,None]-q[:,1])**2); i=D.argmin(-1); m=D.min(-1)<w[i]/2; side=((X-q[i,0])*no[i,0]+(Y-q[i,1])*no[i,1])/(w[i]/2); g=np.random.RandomState(seed).rand(len(q)//3+2)[i//3]-.5; t=np.clip(np.round(b-side*1.4+g*1.6),0,len(ramp)-1).astype(int); o[m,:3]=ramp[t][m]; o[m,3]=255; return m
def lantern(o,x,y):
    Y,X=np.mgrid[0:HH,0:W]; I=lambda a,b,c,d,col:(o.__setitem__((slice(y+c,y+d+1),slice(x+a,x+b+1)),(*col,255)))
    for k in range(5): I(0,0,-7+k,-7+k,BONE[2+k%2])
    I(-1,1,-2,-2,BONE[3]); I(-3,3,-1,-1,BONE[4]); I(-3,3,0,0,BONE[1]); I(-3,3,1,8,VIO[0]); I(-2,2,1,8,VIO[1]); I(-1,1,2,7,VIO[2]); I(0,0,2,7,VIO[4]); I(-1,-1,3,6,VIO[3]); I(-3,-3,1,8,BONE[2]); I(3,3,1,8,BONE[1]); I(-3,3,9,9,BONE[3]); I(-2,2,10,10,BONE[1])
FACE=['...33443...','..2344432..','.223333321.','.332222221.','33443333221','23bccccb211','22cddccca21','21ccbcbca11','21kkbckkb11','22bccbccb11','.1cccbcb11.','.1bckkcb1..','..1bccb11..','...1bb1....']
WAKE=['...33443...','..2344432..','.223333321.','.332222221.','33443333221','23bccccb211','22kkcbkkb21','21kVkckVk11','21kkbckkb11','22bccbccb11','.1cbkkbb11.','.1bkvvkb1..','..1kvvk11..','...1kk1....']
def face(o,x,y,tilt=0.,flip=False,awake=False,dim=0):
    """somebody who sleeps in it, wrapped in linen"""
    for r,row in enumerate(WAKE if awake else FACE):
        for c,ch in enumerate(row[::-1] if flip else row):
            X,Y=int(round(x-5+c+(r-7)*tilt)),y-7+r
            if ch=='.' or not(0<=X<W and 0<=Y<HH): continue
            o[Y,X]=(*({'k':ROBE[0],'V':VIO[3],'v':VIO[1]}[ch] if ch in 'kVv' else BONE[max(0,'abcd'.index(ch)+2-dim)] if ch in 'abcd' else LINEN[max(0,int(ch)-dim)]),255)
REST=dict(near=((95,58),(123,74),(131,119)),far=((116,50),(146,64),(156,113)),head=(119,50),tilt=8,mouth=0.,small=0.,sink=0,awake=False,lamp=0)
POSES=dict(rest={},slam=dict(near=((96,50),(118,34),(139,2)),far=((114,46),(138,36),(164,8)),mouth=1.,head=(119,54)),grab=dict(near=((96,58),(122,70),(165,78)),far=((114,50),(138,58),(172,62)),mouth=.6),cry=dict(near=((94,60),(112,82),(108,120)),far=((114,54),(140,74),(148,118)),head=(119,46),mouth=1.2,awake=True),sink=dict(sink=46,near=((96,58),(112,70),(140,58)),far=((114,52),(140,58),(164,66))))
def deep(o,m,k): m=m&(o[...,3]>0); o[m,:3]=np.round(o[m,:3]*k+np.array(ROBE[0])*(1-k)*.8).astype(np.uint8)
def ell(x,y,a,b): Y,X=np.mgrid[0:HH,0:W]; return ((X-x)/a)**2+((Y-y)/b)**2<1
def bandage(o,a,b,t,w,ramp,seed):
    """a strip of linen around an arm, with a loose end"""
    a,b=np.array(a,float),np.array(b,float); d=(b-a)/np.hypot(*(b-a)); n=np.array([-d[1],d[0]]); n=n if n[0]>0 else -n; c=a+(b-a)*t; q=[tuple(c-n*w/2+d*1.6),tuple(c+d*.4),tuple(c+n*w/2-d*1.4)]; m=stroke(o,q,3.2,3.2,ramp,3.2,seed); e=c-n*w/2+d*1.6; stroke(o,[tuple(e),(e[0]-1.4,e[1]+4),(e[0]-1,e[1]+8+seed%3)],2.4,1.,ramp,2.6,seed+1)
def picture(P=None,**k):
    P={**REST,**(P or {}),**k}; o=np.zeros((HH,W,4),np.uint8); hx,hy=P['head']; t=P['small']; LD=LINEN[:5]
    a,b,c=P['far']; limb(o,SHIN,(600,590),160,a,b,DARK,.72,.14,over=.14); limb(o,FORE_R,(915,385),228,b,c,DARK,.86,.10); [bandage(o,b,c,q,w,LINEN[:4],i+40) for i,(q,w) in enumerate(((.14,16),(.30,16),(.45,15)))]
    m=np.zeros((HH,W),np.uint8); cv2.fillPoly(m,[np.array([(24,84),(30,60),(42,44),(56,36),(84,30),(108,30),(118,44),(112,80),(60,92)])],1); g=nz(31,3,11)+nz(32,9,9); o[m>0,:3]=DARK[np.clip(np.round(1.1+g*2.2),0,3).astype(int)][m>0]; o[m>0,3]=255
    piece(o,'b',GOWN,(1420,300),(74,18),5.2,ramp=DARK,sx=.82,glow=False,dark=.05); piece(o,'b',GOWN,(1420,300),(66,34),6.1,ramp=DARK,sx=1.0,glow=False,flip=True,dark=.10)
    piece(o,'b',LEG_R,(835,822),(98,GY),4.9,ramp=DARK,dark=.03); piece(o,'b',LEG_L,(605,828),(56,GY),4.9,ramp=ROBE,dark=.10)
    piece(o,'a',CLOAK,(700,300),(94,45),4.7,rot=40,ramp=ROBE,glow=False,sx=1.25,dark=.06); piece(o,'a',TOP,(740,240),(70,34),5.4,rot=-6,ramp=ROBE,glow=False,sx=1.15,dark=.06)
    piece(o,'b',WING,(1250,110),(36,62),9.5,ramp=ROBE,glow=False,rot=8,dark=.16)
    for x,y,p,f in((54,36,8.2,0),(87,30,9.,1)): piece(o,'b',TAB,(750,440),(x,y),p,ramp=LD,flip=bool(f),glow=False,dark=.06,rot=math.sin(t+x)*3)
    for x,y,tl,f in((47,74,-.12,0),(67,64,.05,0),(64,88,.10,1),(83,87,.0,1)): deep(o,ell(x+1,y+2,10,11),.72); deep(o,ell(x+1,y+3,7.6,9),.6); face(o,x,y,tl,bool(f),P['awake'])
    piece(o,'b',HAND1,(135,430),(48,92),4.6,ramp=BONE[:5],rot=-22,dark=.06); piece(o,'b',HAND2,(1300,375),(101,86),4.6,ramp=BONE[:5],rot=-50,dark=.06); piece(o,'b',HAND1,(135,430),(30,84),4.8,ramp=BONE[:5],rot=14,dark=.06)
    Y,X=np.mgrid[0:HH,0:W]; o[(X<np.where(Y<90,11,5+np.abs(Y-100)*.35+nz(50,40,2)*9))]=0                  # nothing sticks out behind the boat, and the train of the cloak ends in rags
    A,E,_=hull(o,[(9,88),(10,64),(20,42),(38,25),(62,15),(88,12),(110,13),(126,8),(140,2)],[(28,86),(31,67),(40,51),(54,40),(71,33),(90,31),(108,29),(124,19),(140,5)],4,5,gone=((3,1),(3,2)))
    stroke(o,[tuple(v-(0,.6)) for v in A[::10]],3.6,2.8,WOOD,3.9,7)
    for x,y,dx,L in((26,38,-5,13),(35,29,-3,10),(75,15,-2,8)): stroke(o,[(x,y),(x+dx,y-L)],5,1,WOOD,3,x)
    stroke(o,[(54,33),(24,15)],3,2.6,WOOD,3.6,3); stroke(o,[(27,17),(21,13),(15,10),(8,6)],4,10,WOOD,3.1,4); stroke(o,[(26,16),(9,6)],1.4,1.2,WOOD,1,4)
    stroke(o,[(138,3),(145,3),(148,7),(148,12)],3,1.4,WOOD,3.2,9); lantern(o,148,19+int(P['lamp']))
    a,b,c=P['near']; limb(o,SHIN,(600,590),160,a,b,ROBE,.86,.0,over=.14); limb(o,FORE_L,(505,350),262,b,c,ROBE,.80); [bandage(o,b,c,q,w,LINEN,i) for i,(q,w) in enumerate(((.12,21),(.27,21),(.42,20)))]
    piece(o,'a',TOP,(740,240),(a[0]+4,a[1]-15),6.2,rot=16,ramp=ROBE,glow=False,sx=1.0,dark=-.04); bandage(o,(a[0]+6,a[1]-14),(a[0]-2,a[1]+12),.55,22,LINEN,5)
    # the head, over everything: a hood, and nobody in it
    hr=np.vstack([np.round(ROBE[:1]*.45),LINEN]); q=np.zeros_like(o); piece(q,'b',HOOD,(222,280),(hx,hy),3.4,ramp=hr,rot=P['tilt'],glow=False,lo=28,hi=150); m=q[...,3]>0; deep(o,np.roll(np.roll(m,2,1),2,0)&~m,.6); o[m]=q[m]; Y,X=np.mgrid[0:HH,0:W]
    for s,n in((-3,5),(5,5)) if EYES else ():
        for i in range(n): u=i if s<0 else n-1-i; y=hy-2+u//2; x=hx+s+i; o[y,x]=(*VIO[2],255); o[y+1,x]=(*VIO[4 if u in(2,3) else 1],255); u>1 and o.__setitem__((y+2,x),(*VIO[0],255))
    d=P['mouth']
    if d>0:
        D=int(round(5+5*d)); I=lambda x0,x1,y0,y1,c:o.__setitem__((slice(hy+y0,hy+y1+1),slice(hx+x0,hx+x1+1)),(*c,255)); I(-3,7,5,5+D,hr[0]); I(-2,6,6,4+D,VIO[0]*.6); I(0,4,8,4+D,VIO[0]); I(1,3,9,3+D,VIO[1]); I(2,2,9,2+D,VIO[2])
        for x in(-3,-1,1,3,5,7): I(x,x,5,7-(x%4==1),LINEN[4]); x in(-1,3,5) and I(x,x,3+D,4+D,LINEN[3])
    if P['sink']: k=int(P['sink']); o=np.roll(o,k,0); o[:k]=0; o[GY+1:]=0
    return o
@functools.lru_cache(64)
def _pool(a_,L,z,seed,curl):
    o=np.zeros((HH,W,4),np.uint8); x,y=60,110; h=(x+math.cos(a_)*L*.6,y-L*1.25); b=(x+math.cos(a_)*2,y+4); limb(o,FORE_L if seed%2 else FORE_R,(505,350) if seed%2 else (915,385),262 if seed%2 else 228,b,h,ROBE if seed%2 else DARK,.80*z if seed%2 else .86*z); [bandage(o,b,h,q,20*z if seed%2 else 16*z,LINEN,seed+i) for i,q in enumerate((.18,.36))]; return o
def pool_arm(a_,L,z,seed,curl): return _pool(a_,L,z,seed,curl).copy()
if __name__=='__main__':
    import json; z=8; o=picture(); G='../../Game/assets/characters/enemies/'; S=Image.new('RGB',(W*z+1500,HH*z+300),(52,58,84)); x=0
    def put(o,x,y=0): o=Image.fromarray(o); o=o.crop(o.getbbox()); b=o.resize((o.width*z,o.height*z),0); S.paste(b,(x,S.height-20-b.height),b); return x+b.width+40
    x=put(o,20)
    for n in('king','azrael'): j=json.load(open(G+n+f'/{n}.json')); x=put(np.array(Image.open(G+n+f'/{n}.png').convert('RGBA'))[:j['frame'][1],:j['frame'][0]],x)
    S=S.crop((0,0,min(x,S.width),S.height)); S.save('/tmp/k5/c.png'); L=[picture(POSES[k]) for k in('slam','grab','cry','sink')]; S=Image.new('RGB',(2*W*5,2*HH*5+10),(52,58,84))
    for i,o in enumerate(L): im=Image.fromarray(o).resize((W*5,HH*5),0); S.paste(im,(i%2*W*5,i//2*HH*5),im)
    S.save('/tmp/k5/p.png')
