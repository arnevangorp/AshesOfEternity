"""Pieces for the volcano island (Ashen Furnace), in the style of the first island. No picture is read.
Importing this file turns the shared colours into ash, basalt, burnt wood, red leaves and lava, so everything the older kits draw fits here."""
import os; os.environ.setdefault('PLACE','112x56x1.9')
from plan import *; import plan as PLN, place as PLC, terrain as TR, kit as K1, kit2 as K2, ruins_kit as RK, lily_kit as LK, cave_kit as CK, camp_kit as CP, fort_kit as FK, keep_kit as KK, town_kit as TK
def turn(old,*new): old[:]=[H(x) for x in new]
turn(GRASS,'45344f','5d4862','745b76','8d7089','a98ca0'); turn(LEAF,'4c1c34','7c2a3c','a93e42','cf5e4c','f29a6a'); turn(PINE,'231a30','30233e','42304c','573f5a','765468'); turn(TRUNK,'2e2032','49303e','694450','8c5e60')
turn(WOOD,'2f2036','4b3140','70484a','966354','bd8a68'); turn(THATCH,'56203a','842f40','ae4244','cc5f4e','ec9470'); turn(WALL,'5c4c60','806c7c','a68e98','c9b4b2'); turn(STONE,'443650','62506c','84708a','a892a8','d2c2cc')
turn(ROCK,'251a34','382845','4e3a58','6a5072','9374954'[:6]); turn(DIRT,'5b4862','7a657e','917a92','a78fa4','c4aebc'); turn(SOIL,'32222f','4a3240','6a4650','8c6260'); turn(WATER,'b32a26','e2491f','fb7a22','ffa22e','ffc650','ffe894'); turn(FLOOR,'1f1630','2a1e3a','382848')
turn(RK.MOSS if hasattr(RK,'MOSS') else [],'8c4038','c46a3c','e8a04c')
EMB=ramp('6e3240','a04a3a','cc7038','eaa04e','f8d084'); LIL=ramp('5a4a6c','7c6a90','a090b4','c4b8d0','e6deea')
for m_ in(PLN,PLC,RK,LK,CK,CP,FK,KK,TK):
    for n_ in('P_','BL','ST','SST'):
        q_=getattr(m_,n_,None)
        if isinstance(q_,list) and len(q_)>=5:
            L_=ramp('3a2c46','5a4864','7e6a86','9c86a0','c6b4c2','e4d8de'); q_[:]=L_[:len(q_)] if len(q_)<=6 else q_
PLN.SST[:]=ramp('3c2d48','6a5674','907a94','b49eb2','dccbd4')
# maps on this island are wider: the drawing board has to follow
def new(): return np.zeros((max(960,Hh*2),2100),np.uint8)
def at(m): return np.array([[m[min(m.shape[0]-1,int(j*T/S)),min(m.shape[1]-1,int(i*T/S))] for i in range(TW+1)] for j in range(TH+1)],bool)
PLC.new=PLN.new=new; PLC.at=PLN.at=at
SZ=TR.SZ; pn=TR.pn; put_=TR.put
# ------------------------------------------------------------------ ground
def slabs(n,seed,k=(1.,1.5)):
    from scipy.spatial import cKDTree
    r=rnd(seed); p=r.rand(n,2)*SZ
    for _ in range(4):                                                 # push them apart a little, so no slab is tiny
        q=np.concatenate([p+[a*SZ,b*SZ] for a in(-1,0,1) for b in(-1,0,1)]); g=np.stack([TR.xx.ravel(),TR.yy.ravel()],1); _,i=cKDTree(q*k).query(g*k); i%=n; p=np.array([g[i==j].mean(0) if (i==j).any() else p[j] for j in range(n)])*.5+p*.5
    q=np.concatenate([p+[a*SZ,b*SZ] for a in(-1,0,1) for b in(-1,0,1)]); d,i=cKDTree(q*k).query(np.stack([TR.xx.ravel(),TR.yy.ravel()],1)*k,k=2); return (d[:,1]-d[:,0]).reshape(SZ,SZ),r.rand(n)[(i[:,0]%n).reshape(SZ,SZ)]
def ash():
    """old lava that has become ground: big quiet plates, thin cracks, dust"""
    P=np.zeros((SZ,SZ,3),np.uint8); d,t=slabs(34,5); P[:]=GRASS[2]; P[t>.66]=H('7b617c'); P[t<.30]=H('6d5470'); n=pn(32,9)*.6+pn(16,3)*.4; cr=(d<1.2)&(n>.40); P[cr]=GRASS[1]; P[~cr&np.roll(cr,1,0)]=H('846a83'); r=rnd(8); a=r.rand(SZ,SZ); P[a<.010]=GRASS[1]; P[a>.990]=GRASS[3]
    for _ in range(46): x,y=r.randint(SZ),r.randint(SZ); [P.__setitem__((y%SZ,(x+k)%SZ),H('80667f')) for k in range(r.randint(2,6))]
    return P
def lava():
    """bright and slow: a loose web of yellow light over orange, some darker skin"""
    from scipy.spatial import cKDTree
    P=np.zeros((SZ,SZ,3),np.uint8); r=rnd(14); wx=(pn(32,4)-.5)*26+(pn(16,8)-.5)*12; wy=(pn(32,6)-.5)*20+(pn(16,9)-.5)*9; n=20; p=r.rand(n,2)*SZ; k=(1.,1.6)
    q=np.concatenate([p+[a*SZ,b*SZ] for a in(-2,-1,0,1,2) for b in(-2,-1,0,1,2)]); d,_=cKDTree(q*k).query(np.stack([(TR.xx+wx).ravel(),(TR.yy+wy).ravel()],1)*k,k=2); d=(d[:,1]-d[:,0]).reshape(SZ,SZ); e=d+(pn(16,3)-.5)*5
    P[:]=H('f4641e'); P[e>9]=H('ea521e'); P[e>15]=H('d9421f'); P[e<4.4]=H('fb7f24'); P[e<2.3]=H('ffa52e'); P[(e<1.0)]=H('ffd257'); P[(pn(8,21)>.84)&(e>12)]=H('bf3522')
    for _ in range(14): x,y=r.randint(SZ),r.randint(SZ); P[y,x]=P[y,(x+1)%SZ]=H('ffe27a')
    return P
def road(): return recolor(np.dstack([TR.path(),np.full((SZ,SZ),255,np.uint8)]),[DIRT[1],DIRT[2],mixc(DIRT[2],DIRT[3],.5),DIRT[3],mixc(DIRT[3],DIRT[4],.5),DIRT[4]],2,99)[...,:3]
def basalt_tex():
    P=np.zeros((SZ,SZ,3),np.uint8); d,t=slabs(30,24,(1.25,1.)); P[:]=ROCK[2]; P[t>.6]=mixc(ROCK[2],ROCK[3],.4); P[t<.3]=mixc(ROCK[1],ROCK[2],.4); c=d<1.4; P[c]=ROCK[0]; P[~c&np.roll(c,1,0)]=ROCK[3]; return P
def s_ash(t,q,fy,n): put_(t,(q>.5)&(q<.56),GRASS[1]); put_(t,(q>.56)&(q<.62)&(fy>.2),GRASS[3])
def s_lava(t,q,fy,n): e=.64+(n-.5)*.10; put_(t,(q>.5)&(q<e),ROCK[1]); put_(t,(q>.55)&(q<e)&(n>.55),ROCK[2]); put_(t,(q>.5)&(q<.54),ROCK[0]); put_(t,(q>=e-.05)&(q<e),H('8a2430')); put_(t,(q>=e)&(q<e+.06),WATER[4]); put_(t,(q>=e+.06)&(q<e+.15)&(n>.35),WATER[3])
def s_black(t,q,fy,n): put_(t,(q>.42)&(q<=.5),ROCK[0]); put_(t,(q>.36)&(q<=.42)&(n>.5),GRASS[1])
def s_road(t,q,fy,n): put_(t,(q>.5)&(q<.56),DIRT[1]); put_(t,(q>.5)&(q<.56)&(fy>.2),DIRT[0]); put_(t,(q>.44)&(q<=.5),GRASS[1]); put_(t,(q>.40)&(q<=.44)&(fy<-.2)&(n>.5),GRASS[1])
def recolor(im,cols,lo=3,hi=98):
    o=im.copy(); m=o[...,3]>0; l=(o[...,:3]*[.3,.59,.11]).sum(2); v=(l-np.percentile(l[m],lo))/(np.percentile(l[m],hi)-np.percentile(l[m],lo)); i=np.clip(np.round(np.clip(v,0,1)*(len(cols)-1)),0,len(cols)-1).astype(int); o[m,:3]=np.array(cols,np.uint8)[i][m]; return o
def basalt_face(): 
    """cliff of basalt: the columns of the first island, in dark plum, with some light from the lava at the foot"""
    a=half(RUINS+'/terrain_cliff.png'); return recolor(a,[ROCK[0],ROCK[1],ROCK[1],ROCK[2],ROCK[2],ROCK[3],ROCK[3],ROCK[4]])
A_=PLC._at; h2=lambda a:a[::2,::2]
A_['land']=h2(TR.atlas(ash(),.20,81,s_ash)); A_['path']=h2(TR.atlas(road(),.20,11,s_road)); A_['water']=h2(TR.atlas(lava(),.16,51,s_lava)); A_['woods']=h2(TR.atlas(basalt_tex(),.24,21,s_black)); A_['cliff']=basalt_face()
# ------------------------------------------------------------------ rock and plants
def basalt(w=60,h=60,seed=1,glow=0):
    """a stand of basalt columns: six-sided, flat tops at different heights, light from the upper left"""
    r=rnd(seed); W=w+14; Hq=h+26; o=cv(W,Hq); a=r.randint(8,12)+(w>55)*3; cols=[]; n=max(2,int(w/(a*1.72)))
    for j in range(3):
        for i in range(n-(j%2)): x=8+a+(i+.5*(j%2))*a*1.86; u=abs(x-W/2)/(w/2); cols.append((Hq-12+j*4.6-(2-0)*0,x,max(10,(h*(1-.55*u**1.6)*(1-.30*j))*r.uniform(.62,1.08))))
    for y,x,hh in sorted(cols):
        y=int(y); x=int(x); t=int(y-hh); b=max(3,int(a*.5)); f0=int(a*.45)
        rect(o,x-a,t,x-f0,y-1,ROCK[3]); rect(o,x-f0,t,x+f0,y+1,ROCK[2]); rect(o,x+f0,t,x+a,y-1,ROCK[1]); rect(o,x-a,t,x-a+1,y-1,mixc(ROCK[3],ROCK[4],.5)); rect(o,x+a-1,t,x+a,y-1,ROCK[0]); rect(o,x-f0,t,x-f0+1,y,mixc(ROCK[2],ROCK[3],.6))
        for yy in range(t+r.randint(8,16),y-4,r.randint(11,19)): rect(o,x-a+1,yy,x+f0,yy+1,ROCK[1]); rect(o,x-a+1,yy+1,x-f0,yy+2,ROCK[4]) if r.rand()<.6 else None
        m=F.pm(W,Hq,[(x-a,t),(x-f0,t-b),(x+f0,t-b),(x+a-1,t),(x+f0,t+b-1),(x-f0,t+b-1)],False); o[m]=(*mixc(ROCK[3],ROCK[4],.55),255); e=m&~np.roll(m,1,0); o[e]=(*ROCK[4],255); q=m&(clump(Hq,W,seed+x,2)>.72); o[q]=(*ROCK[3],255)
        if glow: 
            for k in range(7): c=(H('a83428'),H('7e2c34'),H('5e2a3e'))[min(2,k//2)]; (k%2==0 or r.rand()<.6) and rect(o,x-a+1,y-1-k,x+f0,y-k,c)
    return outline(o)
def baretree(h=96,seed=1,c=LIL):
    """leafless and pale, as if it was dipped in ash"""
    w=int(h*1.05); o=cv(w,h+6); r=rnd(seed); bx=w//2; segs=[]
    def grow(x,y,L,a,w0,d):
        if L<5 or d>5: return
        x2,y2=x+math.cos(a)*L,y-math.sin(a)*L*.92; segs.append((x,y,x2,y2,w0,d)); n=3 if d==0 else 2
        for i in range(n): grow(x2,y2,L*r.uniform(.66,.84),a+(i-(n-1)/2)*(.74 if d<2 else .62)+r.uniform(-.2,.2),w0*.70,d+1)
    grow(bx,h,h*.27,math.pi/2+r.uniform(-.1,.1),max(6,h*.095),0)
    for x,y,x2,y2,w0,d in segs:
        W=max(1,int(round(w0))); n=int(max(abs(x2-x),abs(y2-y)))+1
        for i in range(n+1):
            t=i/n; X,Y=x+(x2-x)*t,y+(y2-y)*t; ww=max(1,int(round(W*(1-.3*t)))); rect(o,X-ww//2,Y,X-ww//2+ww,Y+1,c[2] if d<5 else c[3]); 
            if ww>1: dot(o,X-ww//2,Y,c[3]); dot(o,X-ww//2+ww-1,Y,c[1]); (ww>3) and dot(o,X-ww//2+1,Y,c[4] if (i%5) else c[3])
    for s_ in(-1,1): line(o,(bx,h-3),(bx+s_*int(h*.11),h+4),c[2 if s_<0 else 1],3)
    return outline(o)
def scorched(h=60,seed=1): return baretree(h,seed+40,ramp('231a30','32243c','463248','5e4458','806070'))
def emberbush(seed=1,w=36,h=24): return K1.bush(seed,w,h)
def embergrass(seed=0,n=6):
    r=rnd(seed); o=cv(26,14)
    for i in range(n): paste(o,tuft(seed*7+i,EMB),r.randint(0,18),r.randint(0,7))
    return o
def crack(seed=1,w=60):
    """glowing crack in the ground"""
    r=rnd(seed); o=cv(w,24); x,y=2.,12.; 
    while x<w-3:
        L=r.randint(4,10); y2=np.clip(y+r.randint(-6,7),4,19); line(o,(x,y),(x+L,y2),H('8a2a30'),3); line(o,(x,y),(x+L,y2),WATER[2],1)
        if r.rand()<.4: line(o,(x+L,y2),(x+L+r.randint(-3,6),np.clip(y2+r.choice([-7,7]),1,22)),H('a83428'),1)
        x+=L; y=y2
    m=(o[...,:3]==np.array(WATER[2])).all(-1)&(clump(24,w,seed,3)>.6); o[m]=(*WATER[4],255); return o
def stepstone(seed=1,w=30):
    r=rnd(seed); o=cv(w+4,26); Y,X=grid(o); cx=w/2+2; m=F.pm(w+4,26,[(2,9),(8,3),(w-6,2),(w+2,8),(w-4,14),(8,15)],False); s_=np.zeros_like(m)
    for k in range(1,10): s_|=np.roll(m,k,0)
    s_&=~m; tone(o,s_,.62-(X-cx)/w*.6-(Y-9)/40.,ROCK[:4],seed,.1); e=s_&~np.roll(s_,-1,0); o[e]=(*H('ffb236'),255); tone(o,m,.75-(X-cx)/w*.2,[GRASS[1],GRASS[2],GRASS[3]],seed+2,.3); e=m&~np.roll(m,1,0); o[e]=(*GRASS[4],255); return o
# ------------------------------------------------------------------ what people built
def burn(o,seed,holes,lit=()):
    """holes in the roof with the bare beams inside, fire light behind some openings"""
    r=rnd(seed); Hq,W=o.shape[:2]; o=o.copy(); a=o[...,3]>0; Y,X=grid(o)
    for x,y,w,h in holes:
        p=[(x+w*(.5+.5*math.cos(t)*r.uniform(.72,1.1)),y+h*(.5+.5*math.sin(t)*r.uniform(.72,1.1))) for t in np.linspace(0,6.28,11)[:-1]]; m=F.pm(W,Hq,p,False)&a; o[m]=(*H('24182e'),255)
        for k in range(int(x)-6,int(x+w),9): b=m&(np.abs(X-k-(Y-y)*.15)<1.6); o[b]=(*WOOD[1],255); b=m&(np.abs(X-k-(Y-y)*.15+1)<.6); o[b]=(*WOOD[2],255)
        e=ndi.binary_dilation(m,np.ones((3,3)))&a&~m; o[e]=(*THATCH[0],255); e=m&~np.roll(m,1,0); o[e]=(*H('120c1c'),255)
    for x,y,w,h in lit: m=(X>=x)&(X<x+w)&(Y>=y)&(Y<y+h)&a; tone(o,m,1.-(Y-y)/h*.2-np.abs(X-x-w/2)/w*.7,[FIRE[0],FIRE[1],FIRE[2],FIRE[3]],seed,.3)
    s_=a&(clump(Hq,W,seed+5,2)>.93); o[s_,:3]=(o[s_,:3]*.72).astype(np.uint8); return o
def ruinhouse(kind=0):
    if kind==0: o=K2.house_front(96,3,.60,(.18,),None,None,False,37,44,False,0,True,True,False); return burn(o,3,[(30,28,30,20),(76,44,18,14)],[(28,75,12,10)])
    if kind==1: o=K2.house_front(82,5,.26,(.74,),None,.72,False,36,40,False,0,True,True,False); return burn(o,5,[(20,30,22,18)],[(63,72,12,10)])
    if kind==2: o=K2.house_gable(66,2,False,False,True,36,48,True); return burn(o,2,[(44,20,18,20)],[])
    o=K2.house_front(70,8,.40,(),None,None,False,30,36,False,0,True,True,False); return burn(o,8,[(48,26,22,18)],[])
def redbanner(w=20,h=56):
    o=cv(w+8,h+10); logpost(o,2,2,h+9,4); rect(o,2,6,w+7,9,WOOD[3]); rect(o,2,6,w+7,7,WOOD[4]); Y,X=grid(o); m=(X>=7)&(X<w+5)&(Y>=9)&(Y<h-8+np.abs((X-6-w/2+1))*.6-(clump(h+10,w+8,2,3)*6)); tone(o,m,.62-(X-6)/w*.4+np.sin(X*.9)*.14,ramp('5a2036','8a2c3c','b84040','dc6a50'),2,.08); m2=m&(np.abs(X-6-w/2)+np.abs(Y-28)<6)&(np.abs(X-6-w/2)+np.abs(Y-28)>2.6); o[m2]=(*EMB[3],255); return outline(o)
def lavafall(w=40,h=60,f=0,seed=1):
    """lava that drops down a cliff: slow bright strands, spray of light at the foot. f = picture 0..5"""
    o=cv(w+12,h+12); Y,X=grid(o); r=rnd(seed); ph=r.rand(w+12)*20; a=(X>=6)&(X<w+6); edge=np.minimum(X-6,w+5-X); m=a&(Y>=2)&(Y<h+4)&(edge>=((np.sin(Y*.5+X)>.4)&(edge<1)))
    v=.50+.26*np.sin(X*.9+ph[X]*.3)+.20*np.sin((Y-f*h/18.)*.22+ph[X])-np.clip(2.5-edge,0,3)*.16; tone(o,m,np.clip(v,0,1),[H('d9421f'),WATER[2],H('ff9a2c'),WATER[3],WATER[4]],seed,.12); q=a&(Y<4)&(Y>=0); o[q]=(*WATER[4],255)
    for i in range(w//3): x=6+r.randint(0,w); y=h+1+r.randint(0,8); rect(o,x-1,y,x+r.randint(2,6),y+2,WATER[4 if r.rand()<.6 else 5])
    return o
def firewell():
    o=K1.well(); return o
def shrine2():
    """the forgotten place behind the lava: an arch with a figure that still has its hands together"""
    o=cv(150,120); y=118; g=RK.arch(46,74,16,4); 
    for x,h in((6,40),(26,58),(112,54),(132,36)): c=RK.column(h,int(x)+3,h<45); paste(o,c,x-4,y-c.shape[0])
    paste(o,g,75-g.shape[1]//2,y-g.shape[0]); Y,X=grid(o); cx=76
    body=F.pm(150,120,[(cx-10,y-2),(cx-9,y-24),(cx-6,y-36),(cx+6,y-36),(cx+9,y-24),(cx+11,y-2)]); tone(o,body,.72-(X-cx)/26.+np.sin(X*.8)*.12,STONE,3,.1); hd=em_(o,cx,y-42,6,7); tone(o,hd,.7-(X-cx)/14.,STONE,4,.1); rect(o,cx-3,y-42,cx+4,y-38,STONE[0]); rect(o,cx-3,y-28,cx+4,y-22,STONE[4]); rect(o,cx,y-28,cx+1,y-20,STONE[1])
    rect(o,cx-18,y-6,cx+20,y,STONE[2]); rect(o,cx-18,y-6,cx+20,y-4,STONE[4]); rect(o,cx-18,y-1,cx+20,y,STONE[0]); return outline(o)
def tunnel():
    """the same arch, but dark: you come out of the mountain here"""
    o=RK.arch(54,96,20,12); g=cv(o.shape[1],o.shape[0]); Y,X=grid(g); y=g.shape[0]-4; cx=52; m=(np.abs(X-cx)<29)&(Y<y)&(Y>y-86)&(((X-cx)/29.)**2+(np.clip(y-58-Y,0,99)/28.)**2<1); tone(g,m,(Y-y+86)/86.*.8-np.abs(X-cx)/80.,[H('140e20'),H('1e152e'),H('2c2040'),H('44345a'),GRASS[2]],3,.12); paste(g,o,0,0); return g
def lavagate():
    """way on: a great arch, behind it the light of the furnace"""
    o=RK.arch(54,96,20,9); g=cv(o.shape[1],o.shape[0]); Y,X=grid(g); y=g.shape[0]-4; cx=5+20+27; m=(np.abs(X-cx)<29)&(Y<y)&(Y>y-86)&(((X-cx)/29.)**2+(np.clip(y-58-Y,0,99)/28.)**2<1); z=np.hypot((X-cx)/30.,(y-14-Y)/74.); tone(g,m,1.08-z,[H('5a1e34'),FIRE[0],FIRE[1],FIRE[2],FIRE[3],FIRE[4]],3,.16); paste(g,o,0,0); return g
em_=CK.em_
def ashchest(): return chest()
ASH=dict(chest=ashchest,shrine2=shrine2,lavagate=lavagate,tunnel=tunnel,redbanner=redbanner,gate_a=lambda:RK.arch(44,78,18,1),gate_b=lambda:RK.arch(34,56,14,5),well2=firewell,colonnade=lambda:RK.colonnade(4,2),colonnade_b=lambda:RK.colonnade(3,7))
ASH.update({f'house_{"abcd"[k]}':(lambda k=k:ruinhouse(k)) for k in range(4)}); ASH.update({f'basalt_{"abcdefgh"[i]}':(lambda i=i:basalt((44,60,78,96,40,64,84,30)[i],(40,58,74,92,64,36,52,26)[i],i+2)) for i in range(8)}); ASH.update({f'glowrock_{"abc"[i]}':(lambda i=i:basalt((40,58,76)[i],(24,34,44)[i],i+20,1)) for i in range(3)})
ASH.update({f'pale_{i}':(lambda i=i:baretree((104,92,80,66)[i],i+1)) for i in range(4)}); ASH.update({f'red_{i}':(lambda i=i:K2.leaf((92,78,66,54)[i],i+3)) for i in range(4)}); ASH.update({f'burnt_{i}':(lambda i=i:K2.pine((86,72,60)[i],i+5)) for i in range(3)}); ASH.update({f'scorch_{i}':(lambda i=i:scorched((62,50,40)[i],i)) for i in range(3)})
ASH.update({f'ebush_{i}':(lambda i=i:emberbush(i,(38,30,24)[i],(26,22,17)[i])) for i in range(3)}); ASH.update({f'egrass_{i}':(lambda i=i:embergrass(i,5+i)) for i in range(4)}); ASH.update({f'crack_{i}':(lambda i=i:crack(i+1,(60,44,30)[i])) for i in range(3)}); ASH.update({f'step_{i}':(lambda i=i:stepstone(i,(34,28,24)[i])) for i in range(3)})
ASH['dock']=lambda:CP.dock(74); ASH.update({f'pillar_{"abc"[i]}':(lambda i=i:RK.column((54,40,28)[i],i+2,i>0)) for i in range(3)}); ASH.update({f'block_{i}':(lambda i=i:RK.blocks(i)) for i in range(4)}); ASH.update(barrel=barrel,crate=crate,cart=cart,firebowl=CK.firebowl,wallruin=lambda:RK.wall(),fence_a=lambda:fence(3,0,1),fence_b=lambda:fence(2,0,3))
if __name__=='__main__':
    sheet({k:v for k,v in ASH.items()},'/home/claude/v/ash.png',950,2,(116,91,118,255)); t=np.zeros((SZ,SZ*4,3),np.uint8)
    for i,f in enumerate((ash,lava,basalt_tex,road)): t[:,i*SZ:(i+1)*SZ]=f()
    Image.fromarray(np.repeat(np.repeat(t,3,0),3,1)).save('/home/claude/v/ash_tex.png'); a=A_['cliff']; Image.fromarray(a).save('/home/claude/v/cliff.png')
