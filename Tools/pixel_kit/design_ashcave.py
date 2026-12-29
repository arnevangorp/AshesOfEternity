"""Design of the secret place behind the lavafall of the burnt village: the wanderer's cave and the hall of Sylval.
Left the cave (four rooms), right the hall. Between them is only the gate: in the game they are two places in one picture."""
import os; os.environ['PLACE']='104x62x1.9'
from factory_kit import *; from ash_place import *; import ruins_kit as RK
INKD=H('0d0914')
def marks(w=118,h=34,seed=4):
    """a hundred years of days, scratched in the rock: four strokes and one across"""
    o=cv(w,h); r=rnd(seed); x=2; y=2; k=0
    while y<h-7:
        n=5 if not(y>h-14 and x>w*.5) else r.randint(1,5); c=ROCK[4] if r.rand()<.7 else H('b99ab4')
        for i in range(min(4,n)): rect(o,x+i*2,y+r.randint(0,2),x+i*2+1,y+6,c); dot(o,x+i*2+1,y+3,ROCK[0])
        if n==5: line(o,(x-1,y+5),(x+8,y+1),c,1)
        x+=12
        if x>w-10: x=2+r.randint(0,4); y+=9
        if n<5: break
    return o
def slab(w,h,k=0):
    """a broad flat stone in front of a door"""
    o=cv(w,h+5); rect(o,1,0,w-1,h,STONE[3-k]); rect(o,0,1,w,h-1,STONE[3-k]); rect(o,1,0,w-1,1,STONE[4]); rect(o,1,h,w-1,h+4,STONE[1]); rect(o,1,h+3,w-1,h+4,STONE[0]); r=rnd(w); [rect(o,x,1,x+1,h,STONE[2-k if k<2 else 1]) for x in range(17,w-8,19)]; [rect(o,x,h,x+1,h+4,STONE[0]) for x in range(17,w-8,19)]; return o
def bedroll():
    o=cv(40,20); rect(o,3,6,37,17,H('6a3a40')); rect(o,3,6,37,8,H('a9625e')); rect(o,3,15,37,17,H('42242e')); [rect(o,x,8,x+1,15,H('82484c')) for x in(14,20,26,32)]; rect(o,4,7,12,15,H('c9b4b2')); rect(o,4,7,12,9,H('e8dcd6')); return outline(o)
def camp():
    """a small ring of stones with a little fire"""
    o=cv(26,24); [em_(o,x,y,3.4,2.6,) if 0 else rect(o,x-3,y-2,x+3,y+2,ROCK[3]) or rect(o,x-3,y-2,x+3,y-1,ROCK[4]) for x,y in((5,18),(12,21),(20,18))]; Y,X=grid(o); m=(np.abs(X-12.5)<(Y-3)*.42)&(Y>3)&(Y<18); tone(o,m,(Y-3)/16.,[H('ff8a34'),H('ffb84a'),H('ffe08a')],3,.2); return outline(o)
def campfire():
    """little stones with a fire on them"""
    f=CP.CAMP['cookfire']; o=f() if callable(f) else f; return trim(o)
def shelf():
    """what one man collects in a hundred years: stones, sorted by size"""
    o=cv(46,16); x=2; [ (rect(o,x+i*7,15-2-i,x+i*7+4+i//2,15,ROCK[3]),rect(o,x+i*7,15-2-i,x+i*7+4+i//2,14-i,ROCK[4])) for i in range(6)]; return outline(o)
def teeth(s,cavem):
    """rock that hangs from the edge of the roof"""
    r=rnd(8); x=0
    while x<W:
        c=np.where(cavem[:,x]&~np.roll(cavem[:,x],1))[0]
        for y in c:
            if y<20 or r.rand()<.25: continue
            w_=r.randint(8,16); L_=r.randint(18,38) if r.rand()<.35 else r.randint(7,18); m=F.pm(W,Hh,[(x-w_/2,y-3),(x+w_/2,y-3),(x+1,y+L_)],False); xx=np.arange(W)[None]; yy=np.arange(Hh)[:,None]; s.o[m]=(*ROCK[2],255); s.o[m&(xx<x-1)]=(*ROCK[3],255); s.o[m&(xx>x+w_*.2)]=(*ROCK[1],255); s.o[m&(yy>y+L_-6)&(xx<x)]=(*H('8a4a50'),255)
        x+=r.randint(8,15)
def potion(filled=True):
    """a stone bowl with what is left of the golden water"""
    o=cv(34,46); rect(o,9,24,25,44,STONE[2]); rect(o,9,24,12,44,STONE[3]); rect(o,22,24,25,44,STONE[1]); rect(o,5,40,29,45,STONE[2]); rect(o,5,40,29,41,STONE[4]); rect(o,3,16,31,25,STONE[3]); rect(o,3,16,31,18,STONE[4]); rect(o,5,23,29,25,STONE[1]); rect(o,6,14,28,18,H('c98a2c') if filled else STONE[0]); rect(o,7,13,27,16,H('ffd257') if filled else H('2a1c30'))
    if filled: rect(o,10,13,18,14,H('fff3b8')); [dot(o,x,y,H('ffe27a')) for x,y in((12,9),(20,6),(16,2),(24,10))]
    else: rect(o,7,13,27,14,H('8a6a34'))
    return outline(o)
def cell(m): return at(m)
def plan():
    s=Ash(41); s.add({k:(lambda f=f:trim(f() if callable(f) else f)) for k,f in FAC.items()}); s.pic.update(marks=marks(),bedroll=trim(bedroll()),camp=campfire(),shelf=trim(shelf()),bowl=trim(potion()))
    # the open space. everything else is mountain
    C=new()
    ell(C,250,330,190,150); stroke(C,[(230,380),(250,560),(300,680)],190); ell(C,440,770,330,170); stroke(C,[(560,720),(760,700)],200); ell(C,850,660,170,176)
    stroke(C,[(860,540),(850,430)],150); ell(C,810,300,220,150)
    A=new(); ell(A,1400,520,290,290); poly(A,[(1330,760),(1470,760),(1470,930),(1330,930)])
    CAVE=np.clip(C+A,0,1); ROCK_=1-CAVE
    LV=new(); stroke(LV,[(230,-20),(230,240)],64); stroke(LV,[(230,240),(228,330),(236,430),(268,520),(330,610),(380,690)],72); ell(LV,232,350,92,46); ell(LV,440,790,170,150); stroke(LV,[(440,640),(446,960)],250)
    ell(LV,440,770,196,190)
    # the hall: a ring of lava, two falls behind it
    ell(LV,1400,520,300,310); ell(LV,1400,530,218,206,0); stroke(LV,[(1250,-20),(1250,330)],60); stroke(LV,[(1550,-20),(1550,330)],60)
    for m in(LV,): m[(ROCK_>0)&~((np.abs(np.arange(m.shape[1])[None]-230)<36)|(np.abs(np.arange(m.shape[1])[None]-1250)<34)|(np.abs(np.arange(m.shape[1])[None]-1550)<34)|(np.arange(m.shape[0])[:,None]>900)&(np.arange(m.shape[1])[None]<700))]=0
    LV[280:372,1296:1506]=0; ell(LV,1400,530,214,202,0); poly(LV,[(1352,700),(1448,700),(1448,960),(1352,960)],0)
    path=new(); P_=(([(330,330),(334,400),(300,440)],38),([(196,500),(180,540),(170,640),(190,760)],38),([(670,760),(760,740),(860,720),(870,650),(866,560),(860,420),(820,340),(806,290),(806,200)],38),([(1400,900),(1400,740)],44))
    for p,w in P_: stroke(path,p,w)
    ell(path,1400,530,132,114); ell(path,1400,530,100,84,0); ell(path,1400,530,44,36)
    keep=np.clip(CAVE.copy(),0,1); s.hall=A; s.cave=C
    UP=poly(new(),[(560,0),(1100,0),(1100,470),(560,470)])
    UP[(CAVE==0)]=0
    s.terrain(LV,path,keep,[(np.clip(UP,0,1),2),(ROCK_,4)],falls=((2,230,190),(2,1250,220),(2,1550,220)),stairs=((1,860,470,3),)); s.bad=s.verify(); return s
def make(out='/home/claude/v/cave.png'):
    s=furnish(plan()); big=s.show(out); im=Image.fromarray(big[...,:3])
    f='/home/claude/v/wanderer.png'
    if os.path.exists(f): w=Image.open(f); im.paste(w,(int(882*S-w.width/2),int(244*S-w.height)),w)
    im.save(out); return big
def keygate(key=True,opened=False):
    """the gate: an old arch, two heavy iron doors that fill it completely, and the long key that flew into the lock by itself.
    Flat colours and clear edges, no grain."""
    o=RK.arch(54,96,20,2); hq,wq=o.shape[:2]; Y,X=grid(o); on=o[...,3]>0; bot=np.where(on.any(1))[0][-1]; q=on.copy(); q[bot]|=(np.arange(wq)>12)&(np.arange(wq)<wq-26); hole=ndi.binary_fill_holes(q)&~on; hole[bot]=False; lb,n=ndi.label(hole); hole=lb==(np.bincount(lb.ravel())[1:].argmax()+1); hole=ndi.binary_dilation(hole,np.ones((3,3)))&(Y<=bot)
    xs=np.where(hole.any(0))[0]; ys=np.where(hole.any(1))[0]; x0,x1,y0=xs[0],xs[-1]+1,ys[0]; cx=(x0+x1)//2; g=cv(wq,hq)
    if opened: g[hole]=(*H('0d0914'),255); m=hole&(Y>bot-26); g[m]=(*H('2a1420'),255); m=hole&(Y>bot-10); g[m]=(*H('5a2424'),255)
    else:
        def put_m(m,c): g[m&hole]=(*c,255)
        put_m(hole,IR[2]); left=X<cx
        for s_,e in((x0,cx),(cx,x1)):                       # three plates in every door
            w=(e-s_)/3.
            for i in range(3): a_,b_=int(round(s_+i*w)),int(round(s_+(i+1)*w)); put_m((X>=a_)&(X<b_),IR[2]); put_m(X==a_,IR[3]); put_m(X==b_-1,IR[1])
        in_=ndi.binary_erosion(hole,np.ones((3,3)),iterations=1); sh_=hole&~ndi.binary_erosion(hole|(Y>bot-3),np.ones((3,3)),iterations=4)&(Y<bot-3); put_m(sh_,IR[1]); put_m(hole&~in_&(Y<bot),IR[0])      # shadow of the arch
        for yy in(bot-62,bot-16):                            # two broad bands of bronze with nails
            put_m((Y>=yy)&(Y<yy+8),BZ[2]); put_m((Y>=yy)&(Y<yy+2),BZ[3]); put_m((Y>=yy+6)&(Y<yy+8),BZ[1]); put_m(Y==yy+8,IR[0])
            for x in range(cx-24,cx+25,8):
                if abs(x-cx)>2: put_m((X>=x-1)&(X<=x)&(Y>=yy+3)&(Y<=yy+4),BZ[4])
        put_m((X>=cx-1)&(X<=cx),IR[0]); put_m((X==cx)&(Y>y0+6),H('c8502c'))
        r=np.hypot(X-cx+.5,Y-(bot-39)); put_m(r<14,IR[0]); put_m(r<13,BZ[1]); put_m(r<12,BZ[2]); put_m((r<12)&(X+Y<cx+bot-39-7),BZ[3]); put_m((r<12)&(r>=10.6)&(X+Y<cx+bot-39),BZ[4]); put_m((r<8.4)&(r>=7.4),BZ[1]); put_m(r<3.2,INKD); put_m((np.abs(X-cx+.5)<1.6)&(Y>bot-39)&(Y<bot-31),INKD)
    e=on&(o[...,0].astype(int)-o[...,2]>45); o[e&(Y<bot-60)]=0; o[e&(Y>=bot-60)]=(*STONE[2],255); paste(g,o,0,0)                  # nothing grows on it
    if key and not opened:                                  # the key sticks out towards us: teeth in the lock, ring in front
        K_=(H('8a5a2a'),H('f0b440'),H('ffd968'),H('fff3b8')); ax,ay=cx,bot-37
        for i in range(17): x,y=ax+int(i*.62),ay+i; rect(g,x-1,y,x+3,y+1,K_[0]); rect(g,x-1,y,x+2,y+1,K_[1]); rect(g,x-1,y,x,y+1,K_[3])
        rect(g,ax+6,ay+13,ax+13,ay+16,K_[2]); rect(g,ax+6,ay+15,ax+13,ay+16,K_[0]); r=np.hypot(X-(ax+13.),Y-(ay+22.)); m=(r<7.4)&(r>3.4); g[m]=(*K_[1],255); g[m&(X+Y<ax+ay+34)]=(*K_[2],255); g[m&(r>6.2)&(X+Y<ax+ay+32)]=(*K_[3],255); g[m&(X+Y>ax+ay+40)]=(*K_[0],255)
    return g
def dark(s):
    """nothing but lava and crystals gives light in here; the mountain around it is black"""
    glow=list(s.lights); s.lights.clear(); calm=F.bayer(Hh,W)*.34+.33
    openm=full(at(np.clip(s.cave+s.hall,0,1))); dist=ndi.distance_transform_edt(~openm); wet=s.wet.astype(np.float32); hot=wet*(dist<70)
    L=cv2.GaussianBlur(hot,(0,0),58)*1.05+cv2.GaussianBlur(hot,(0,0),18)*.35; Y,X=np.mgrid[0:Hh,0:W]
    for x,y,r,c,a in glow: L+=np.clip(1-np.hypot(X-x,(Y-y)*1.25)/(r*2.1),0,1)**1.3*a*.95
    L=.50+np.clip(L,0,.62); L*=np.clip(1-(dist-16)/74.,.04,1); L=np.floor(L*16+calm)/16; tint=np.stack([L*1.02,L*.93+.0,L*1.0+.03*(dist<30)],-1)
    def f(o):
        z=o[...,:3].astype(float); h=(z[...,0]>205)&(z[...,0]-z[...,2]>95); k=np.where(h[...,None],np.clip(1-(dist-26)/90.,.05,1)[...,None],tint); o[...,:3]=np.clip(z*k+(1-k)*np.array((7,4,14)),0,255)
        for x,y,r,c,a in glow: v=np.clip(1-np.hypot(X-x,(Y-y)*1.2)/(r*1.25),0,1)**1.4*a*.62; v=np.floor(v*20+calm)/20; z=o[...,:3].astype(float); v=np.where(h,0,v)[...,None]; o[...,:3]=np.clip(z+np.array(c,float)*v*.95*(z/255.+.22),0,255)
    s.top.append(f)
def folk():
    """the people of this quest, if they are drawn already"""
    f='/home/claude/v/sylval.pkl'; return pickle.load(open(f,'rb')) if os.path.exists(f) else {}
def furnish(s):
    I=s.item; s.pic.update(keygate=trim(keygate()),sill=slab(66,7),step2=slab(82,7,1)); [s.pic.__setitem__(f'ebush_{i}',trim(basalt(24+4*i,16+3*i,60+i))) for i in range(3)]; R_=folk()
    # 1 behind the lavafall
    I('ecry_b',118,330); I('ecry_a',392,372); s.light(118,320,40,(255,170,80),.4); s.light(392,360,44,(255,170,80),.4); s.hero=(268,376); I('block_1',146,452); I('basalt_h',150,392)
    s.foe('magma_ball',214,600); s.foe('lizard',204,690); s.foe('magma_ball',150,840)
    # 2 the lake: one small island with a potion
    for k,x,y in((0,404,700),(1,372,816),(2,498,836),(0,470,716)): s.flat(f'step_{k%3}',x,y)
    I('basalt_e',330,860,over=True); I('basalt_h',548,846,over=True)
    s.pic['marks_s']=marks(64,18,9); s.flat('marks_s',560,628); s.foe('spearman',690,732); s.foe('magma_ball',700,800)
    # 3 where he sleeps
    I('camp',930,700); s.light(930,690,46,(255,170,80),.6); I('bedroll',978,650); I('shelf',780,590); I('barrel',990,720); I('crate',972,740); I('ecry_b',760,800); s.light(760,790,36,(255,170,80),.35); I('block_2',890,790)
    # 4 the gate and him
    gx=int(806*SN); col=s.facef[:int(330*SN),gx-20:gx+21].any(1); foot=np.where(col)[0][-1]+1; GY_=(foot+9)/SN; s.gate=(806,GY_); s.flat('sill',806,GY_+5); s.flat('step2',806,GY_+13); I('keygate',806+4,GY_,0,0,True,over=True); s.light(806,GY_-8,60,(255,196,96),.55)       # on the floor, not in the rock
    s.pic['marks_a']=marks(132,38,4); s.pic['marks_b']=marks(122,38,12); s.flat('marks_a',668,182); s.flat('marks_b',938,184); I('camp',934,268,name='camp2'); s.light(934,250,50,(255,170,80),.75)
    I('redbanner',712,232,over=True) if 0 else None; I('ecry_a',642,300); s.light(642,290,40,(255,170,80),.4); I('block_3',984,350); I('block_0',700,392)
    # the hall of Sylval
    for x,y,n in((1282,430,'pillar_a'),(1518,430,'pillar_a'),(1288,650,'pillar_b'),(1512,650,'pillar_c')): I(n,x,y)
    I('bowl',1400,352); s.light(1400,330,56,(255,214,110),.6)
    for x in(1336,1464): I('firebowl',x,356,0,.6); s.light(x,326,36,(255,160,80),.45)
    for x in(1362,1438): I('redbanner',x,330,over=True)
    for x in(1322,1478): I('firebowl',x,700,0,.6); s.light(x,670,36,(255,160,80),.45)
    if 'idle' in R_ and not os.environ.get('EMPTY'): I(R_['idle'],1400,506,name='sylval',road=True)
    q=new(); ell(q,1400,530,190,170); s.noplants=cv2.resize(q[:int(Hh/SN)+1,:int(W/SN)+1],(W,Hh))>0
    s.finish(5,0.,(0,10,22)); dark(s); return s
if __name__=='__main__': make()
