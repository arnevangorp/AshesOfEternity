"""Pictures of the easter egg mission as they would look in the game (640 x 360): the fight on the island, the staff, the meetings."""
import os,glob,math,numpy as np; from PIL import Image,ImageDraw,ImageFont
import hollow_folk as HF, unclaimed_cut as U, unclaimed_folk as UF; from unclaimed_folk import crop
VV='/home/claude/v/'; ST='/root/.local/share/godot/app_userdata/Ashes of Eternity/self_test/'; BGM=None; Y,X=np.mgrid[0:360,0:640]; X2,Y2=X//2*2,Y//2*2; import film_kit as F; B=np.repeat(np.repeat(F.bayer(180,320),2,0),2,1)
VIOL=(176,100,255); PAL_=(232,196,255); DARK=(8,5,16)
def island(cx,cy):
    global BGM
    if BGM is None: BGM=np.array(Image.open(VV+'uncl_empty.png').convert('RGB'))
    x,y=int(cx*1.9)-320,int(cy*1.9)-180; return BGM[y:y+360,x:x+640].astype(float).copy()
def shot(n): return np.array(Image.open(glob.glob(ST+n+'*.png')[0]).convert('RGB').resize((640,360),0)).astype(float)
def up(o,k=2): return np.repeat(np.repeat(o,k,0),k,1)
def put(o,s,x,y,a=1.,k=1,flip=False,tint=None,sh=True):
    s=up(s,k); s=s[:,::-1] if flip else s; h,w=s.shape[:2]
    if sh: m=((X2-x)/(w*.42))**2+((Y2-y+1)/(max(5,w*.10)))**2<1; o[m]*=.62
    x0,y0=int(x-w//2),int(y-h); a0,a1,b0,b1=max(0,-y0),min(h,360-y0),max(0,-x0),min(w,640-x0); z=o[y0+a0:y0+a1,x0+b0:x0+b1]; q=s[a0:a1,b0:b1]; m=q[...,3]>0; c=q[...,:3].astype(float); c=c if tint is None else c*np.array(tint); z[m]=z[m]*(1-a)+c[m]*a
def glow(o,x,y,r,c,a,ry=None): d=np.hypot((X2-x)/r,(Y2-y)/(ry or r)); v=np.floor(np.clip(1-d,0,1)*a*6+B*.9)/6; o+=v[...,None]*np.array(c)
def disc(o,x,y,r,ry,c,a=1.): m=((X2-x)/r)**2+((Y2-y)/ry)**2<1; o[m]=o[m]*(1-a)+np.array(c)*a; return m
def ring(o,x,y,r,ry,c,w=2.,a=1.): d=np.hypot((X2-x)/r,(Y2-y)/ry); m=np.abs(d-1)<w/r*1.3; o[m]=o[m]*(1-a)+np.array(c)*a
def line(o,p,q,c,w=2,a=1.,dash=0):
    n=int(max(abs(q[0]-p[0]),abs(q[1]-p[1]))/2)+1
    for i in range(n+1):
        if dash and (i//dash)%2: continue
        x,y=int(p[0]+(q[0]-p[0])*i/n)//2*2,int(p[1]+(q[1]-p[1])*i/n)//2*2; z=o[max(0,y-w//2):y+max(1,w//2),max(0,x-w//2):x+max(1,w//2)]; z[:]=z*(1-a)+np.array(c)*a
def black(o,x,y,r,ry,t=0.,seed=1,edge=(106,38,196),eyes=0):
    """black that lies on the ground, with a restless edge"""
    an=np.arctan2((Y2-y)/ry,(X2-x)/r); d=np.hypot((X2-x)/r,(Y2-y)/ry); e=1+.05*np.sin(an*7+t*3+seed)+.035*np.sin(an*13-t*4+seed*2); m=d<e; o[(d<e+.035)&~m]=edge; o[m]=DARK; q=m&(np.abs(np.sin(d*17-t*4+np.sin(an*3+seed)*1.4))>.985); o[q]=(38,20,74); r_=np.random.RandomState(seed)
    for i in range(eyes): a=r_.rand()*7; q=.75*r_.rand()**.5; ex,ey=int(x+math.cos(a)*r*q)//2*2,int(y+math.sin(a)*ry*q)//2*2; o[ey:ey+2,ex:ex+4]=VIOL; o[ey:ey+2,ex+8:ex+12]=VIOL
    return m
# ---- the people as black figures: only their eyes are left
HERO=HF.frames('player'); SHAPES=[crop(HF.npc(n)) for n in('npc_old_man','npc_weaver','npc_chief','npc_miner_a','npc_grandmother','npc_smith')]
def figure(k,rise=1.,reach=0.):
    s=SHAPES[k%6]; h,w=s.shape[:2]; o=np.zeros((h,w+16,4),np.uint8); a=s[...,3]>0; l=HF.lum(s); o[:,8:-8][a]=np.concatenate([np.array(((14,8,32),(24,14,52),(40,24,84)))[np.clip((l[a]/85).astype(int),0,2)],np.full((a.sum(),1),255)],1); e=a&~np.roll(a,1,1); o[:,8:-8][e|(a&~np.roll(a,1,0))]=(140,88,232,255); e=a&~np.roll(a,-1,1); o[:,8:-8][e]=(70,38,140,255); y=np.where(a.any(1))[0][0]+8; x=int(np.where(a[y])[0].mean())+8
    for dx in(-3,1): o[y:y+1,x+dx:x+dx+2]=(*PAL_,255)
    if reach>0: yy=y+12; L=int(8+4*reach); o[yy:yy+2,x+4:x+4+L]=(16,10,34,255); o[yy-1:yy+3,x+3+L:x+5+L]=(16,10,34,255); o[yy:yy+1,x+4:x+4+L]=(74,40,140,255)
    n=int(h*rise); return o[:max(1,n)]
def hero(o,x,y,n='idle_right',k=0,flip=False): put(o,crop(HERO[n][k%len(HERO[n])]),x,y,flip=flip)
def boss(o,x,y,P=None,flip=True,**k): s=U.picture(P,**k); s=s[:U.GY+3]; put(o,s,x,y,1.,2,flip,sh=False)
def arm(z=1.,a=-1.57,curl=.3,L=44,seed=1):
    """an arm that comes up out of the black"""
    return crop(U.pool_arm(a,L,z,seed,curl)[:111])
def slim(o): return Image.fromarray(np.clip(o,0,255).astype(np.uint8))
# ---- the attacks
def a_reach():
    o=island(640,540); [black(o,x,y,r,r*.42,1.,i,(176,100,255) if i<3 else (106,38,196)) for i,(x,y,r) in enumerate(((200,262,74),(330,300,58),(110,190,50),(470,320,60)))]; boss(o,500,250,U.POSES['cry'])
    for x,y,a,c,L,s in((180,268,-1.4,.4,50,1),(226,262,-1.8,.35,40,3),(330,302,-1.5,.3,46,5),(108,192,-1.3,.5,40,7)): put(o,arm(1.,a,c,L,s),x,y,1.,2,sh=False)
    hero(o,268,214); return o
def a_slam():
    o=island(640,540); boss(o,300,262,U.POSES['slam']); [ring(o,250,262,r,r*.42,c,w,a) for r,c,w,a in((206,PAL_,4,.95),(200,VIOL,6,.6),(130,VIOL,3,.5))]
    an=np.arctan2((Y2-262)/.42,X2-250); m=(np.abs(np.hypot((X2-250)/203.,(Y2-262)/(203*.42))-1)<.07)&(np.abs(np.arctan2(np.sin(an-.55),np.cos(an-.55)))<.42); q=island(640,540); o[m]=q[m]; hero(o,428,306,flip=True); return o
def a_boats():
    o=island(640,540); y=262
    for s in(-26,26): line(o,(20,y+s),(470,y+s),PAL_,4,.8,4)
    boss(o,520,270,U.POSES['grab']); L=UF.boats(); put(o,L[0],210,y+14,1.,2,flip=True); [line(o,(262+i*3,y-20+i*9),(330+i*12,y-20+i*9),(150,120,200),2,.6) for i in range(5)]; hero(o,140,330); return o
def a_sink():
    o=island(640,540); black(o,190,250,96,40,2.,3,VIOL); black(o,480,250,124,50,2.,4); s=U.picture(U.POSES['rest']); s=s[:76]; put(o,s,480,262,1.,2,True,sh=False); q=o.copy(); black(q,480,250,124,50,2.,4); m=(Y2>246)&(np.abs(X2-480)<140)&(Y2<306); o[m]=np.where((np.hypot((X2-480)/132.,(Y2-250)/54.)<1.02)[...,None],q,o)[m]
    [put(o,arm(.8,-1.57+i*.3,.4,16+i*4,i),160+i*34,256,1.,2,sh=False) for i in range(3)]; ring(o,190,250,112,47,PAL_,3,.8); hero(o,300,306); return o
def a_lamp():
    o=island(640,540); dark_=o*.45; cx,cy=302,84; an=np.degrees(np.arctan2((Y2-cy)*1.6,X2-cx)); d=np.hypot(X2-cx,(Y2-cy)*1.6); m=(np.abs(an-124)<21)&(d<470); o=np.where(m[...,None],o*1.05+np.array((70,36,110))*np.clip(1-d/520,0,1)[...,None],dark_); boss(o,420,272); glow(o,cx,cy-4,46,(190,120,255),1.)
    for i,(x,y) in enumerate(((96,236),(170,286),(66,300),(196,222))): put(o,figure(i,(.72,1.,.9,.5)[i],1.),x,y,sh=False)
    hero(o,268,330,flip=True); return o
def a_cry():
    o=island(640,540)*.72; boss(o,360,276,U.POSES['cry'],awake=True); [ring(o,300,196,r,r*.62,(214,190,236),3,a) for r,a in((70,.9),(120,.75),(176,.6),(238,.42),(300,.28))]; r=np.random.RandomState(4)
    hero(o,500,300,flip=True); return o
def a_fall():
    o=island(640,540); boss(o,330,280,U.POSES['rest'],lamp=70); glow(o,214,232,34,(150,100,230),.6); hero(o,150,300); return o
def a_end():
    o=island(640,540); black(o,330,250,150,44,1.,6,(70,40,120)); L=UF.boats(); put(o,L[1],250,214,1.,2); put(o,L[2],440,226,1.,2,True); r=np.random.RandomState(1)
    for i,(x,y,k) in enumerate(((210,262,0),(290,286,1),(372,268,2),(452,290,3),(330,246,4),(170,300,5),(520,262,1))): s=np.rot90(SHAPES[k],1 if i%2 else 3); s=s.copy(); m=s[...,3]>0; l=HF.lum(s); s[m,:3]=np.clip(np.array(U.LN)[np.clip((l[m]/52).astype(int),0,4)],0,255); put(o,s,x,y)
    for i in range(16): glow(o,150+r.rand()*400,120+r.rand()*150,5,(232,214,255),1.); 
    hero(o,330,330,'idle_up'); return o
# ---- the staff
STAFF=UF.staff()
def staff_scene(t,n=0):
    """t in seconds: 0 you lift it, .4 it goes into the ground, then the black opens, they come up and hold everybody, 5.2 it closes"""
    o=island(640,690) if n==0 else island(640,540); ex=((452,214,'hollow_ghoul'),(186,246,'hollow_ghoul'),(430,300,'hollow_wisp'),(236,142,'hollow_ghoul')); hx_,hy=320,232; k=min(1,max(0,(t-.45)/.45))*min(1,max(0,(5.4-t)/.4)); k=k*k*(3-2*k); R=172*k
    if k>0: black(o,hx_,hy,max(6,R),max(3,R*.44),t,2,VIOL,int(14*k))
    people=[]
    for i,(x,y,n_) in enumerate(ex):
        d=math.hypot(x-hx_,(y-hy)/.44); inside=R>d-20; w=0 if inside else math.sin(t*2+i)*4; x2=x+(hx_-x)*.10*min(1,t/.8); people.append((y,'foe',x2+w,i,inside,n_))
        if k>.5 and inside:
            u=min(1,max(0,(t-.95-i*.12)/.35))*min(1,max(0,(5.0-t)/.3))
            for s in(-1,1): u>0 and people.append((y+(2 if s>0 else -3),'fig',x2+s*(17+3*math.sin(t*5+i+s)),i*2+(s>0),u,s))
    for i,(x,y) in enumerate(((320-92,232+34),(320+96,232-22),(320+30,232+58),(320-60,232-40))):
        u=min(1,max(0,(t-1.05-i*.15)/.35))*min(1,max(0,(5.0-t)/.3)); u>0 and k>.6 and people.append((y,'fig',x+math.sin(t*2+i)*10,i+1,u,1))
    people.append((hy+1,'me',hx_,0,0,0))
    for p in sorted(people,key=lambda p:p[0]):
        y,w,x,i,a,b=p
        if w=='foe': s=FOE[b]; put(o,s,x+(math.sin(t*31+i)*1.5 if a and t>1.2 else 0),y,1.,2,flip=x>320,tint=(.62,.5,.9) if a and t>1.2 else None)
        elif w=='fig': put(o,figure(i,a,1.),x,y,sh=False,flip=b>0)
        else:
            f=HERO['idle_down'][0]; put(o,crop(f),hx_,hy); z=STAFF; dy=-26 if t<.25 else (-26+int((t-.25)/.15*30) if t<.4 else 4); put(o,z,hx_+17,hy+dy,1.,1,sh=False); glow(o,hx_+17,hy-50+dy,14+3*math.sin(t*7),(150,80,250),.8); .38<t<.62 and ring(o,hx_+17,hy+2,20+(t-.38)*260,8+(t-.38)*110,PAL_,3,.9)
    r=np.random.RandomState(5)
    for i in range(int(40*k)):
        a=r.rand()*7; q=r.rand()**.5; u=(r.rand()+t*.6)%1; x,y=int(hx_+math.cos(a)*R*q)//2*2,int(hy+math.sin(a)*R*.44*q-u*46)//2*2
        if 0<=x<638 and 0<=y<358: o[y:y+2,x:x+2]=o[y:y+2,x:x+2]*u+np.array(VIOL)*(1-u)
    return o
D_=__import__('pickle').load(open(VV+'hollow_folk.pkl','rb')); FOE=dict(hollow_ghoul=D_['ghoul'],hollow_wisp=D_['wisp'])
if __name__=='__main__':
    L=[a_reach(),a_slam(),a_boats(),a_sink(),a_lamp(),a_cry(),a_fall(),a_end(),staff_scene(.5),staff_scene(2.2),staff_scene(.85),staff_scene(5.2)]; W=Image.new('RGB',(3*644,4*364)); [W.paste(slim(o),(i%3*644,i//3*364)) for i,o in enumerate(L)]; W.save('/tmp/k4/us.png')
