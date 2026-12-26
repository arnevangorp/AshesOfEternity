"""Pictures of the fight for the owner: the figure sheet, the moves of both phases on the real floor, him on the throne in the arena."""
from ender_film import *; import design_void as DV
def small_armor(ht=56):
    """the traveler in the ash cloak, fifth figure of ConceptArt/Main character/73203f24, on his own pixel grid"""
    figs.F['ash']=('7320',775,975,ht,30,5.0,17); i,m,p=figs.cut('ash'); a=px.down(i.astype(np.int32),m,8,p); q=a[...,3]>0; a[q,:3]=np.clip(a[q,:3]*1.12+6,0,255).astype(np.uint8); return a
ASH=C('3d3248','5c4d68','7d6d86','a99aa6','d3c6c6','f0e6de')
def armor_view(v):
    """the other three sides of the ash cloak, drawn over the traveler"""
    i,m,p=figs.cut('player_'+v); a=px.down(i.astype(np.int32),m,8,p); h,w=a.shape[:2]; o=cv(w+12,h+1); over(o,a,6,0); l=(a[...,:3]*[.3,.59,.11]).sum(2); W_=w+12; r_,g,b=[a[...,c].astype(int) for c in range(3)]; skin=(r_>150)&(r_-b>30)&(l>110); Y=np.mgrid[0:h,0:w][0]; q=(a[...,3]>0)&~skin&(Y>17); q|=(a[...,3]>0)&(Y>12)&(b>r_+6)&(l<135)&((v!='up')|(Y>13)); t=o[:h,6:6+w]; t[q,:3]=np.stack([np.interp(l,[20,60,95,130,175,230],[c[k] for c in ASH]) for k in range(3)],-1)[q]
    P=lambda pts,cols,R=5,ba=.5,sd=1,li=(-.5,-.8): form(o,pm(W_,h+1,pts,False),cols,R,li,1.5,ba,.14,sd,.5); c=W_/2; V=ASH[:3]+[ASH[3]]
    if v=='up':
        P([(c-8,18),(c+8,18),(c+12,32),(c+13,50),(c+11,47),(c+9,53),(c+6,48),(c+3,55),(c,49),(c-3,54),(c-6,48),(c-9,52),(c-11,46),(c-13,49),(c-12,32)],V,8,.36,3); [ink(o,lm(W_,h+1,q_,1),ASH[4]) for q_ in([(c,28),(c,43)],[(c,34),(c-4,30),(c-5,26)],[(c,34),(c+4,30),(c+5,26)],[(c,39),(c-3,37)],[(c,39),(c+3,37)])]; [ink(o,lm(W_,h+1,[(x,y),(x+1,y+4)],1.6),ASH[4]) for x,y in((c-12,45),(c-8,48),(c-3,50),(c+3,50),(c+9,48),(c+12,45))]; P([(c-9,15),(c+9,15),(c+11,24),(c+7,22),(c+4,26),(c,23),(c-4,26),(c-7,22),(c-11,24)],ASH[2:],4,.62,5)
    else:
        s_=-1 if v=='right' else 1; X=lambda pts:[(c+s_*x,y) for x,y in pts]; P(X([(-1,18),(6,18),(9,32),(11,50),(8,46),(6,54),(3,48),(0,52),(-1,40)]),V,6,.36,4); [ink(o,lm(W_,h+1,X([(x,y),(x+1,y+4)]),1.6),ASH[4]) for x,y in((10,45),(6,49),(2,47))]; P(X([(-5,30),(-1,30),(0,46),(-3,50),(-5,44)]),ASH[2:],3,.62,6); P(X([(-5,16),(5,15),(8,24),(4,22),(2,27),(-2,23),(-6,25)]),ASH[2:],4,.62,5); ink(o,em(W_,h+1,c-s_*3.5,20.5,1.1,1.1),ASH[1])
    hd=a[:16]; over(o,hd,6,0); return o
def hero_small():
    """same grid as in the game: 1 pixel here = 1 game pixel for him, so half size in art pixels"""
    return small_armor()
def seated():
    a=ender('down'); h,w=a.shape[:2]; up=a[:46]; lg=a[46:]; lg=cv2.resize(lg,(w,24),interpolation=cv2.INTER_NEAREST); o=cv(w+6,70); over(o,lg,3,46); over(o,up,3,0)
    s,_=scythe_parts(.36); s=turn(s,-4); q=cv(86,74); over(q,o,14,0); over(q,s,-6,6); return np.concatenate([q,cv(86,15)],0)
def flame(o,pts,cols=AUR,w=5):
    h,W_=o.shape[:2]; [ink(o,lm(W_,h,pts,w*u,w*u*.35),c) for u,c in((1.6,cols[0]),(1.,cols[1]),(.6,cols[2]),(.26,cols[4]))]
def sweep(o,cx,cy,rx,ry,a0,a1,w=13,cols=AUR):
    """bright crescent of a sword stroke"""
    Y,X=grid(o); an=np.degrees(np.arctan2((Y-cy)/ry,(X-cx)/rx)); d=np.hypot((X-cx)/rx,(Y-cy)/ry); t=((an-a0)%360)/((a1-a0)%360); q=t<=1; th=w/rx*np.sin(np.clip(t,0,1)*math.pi*.5)**1.3
    for f,c in((1.,cols[0]),(.8,cols[1]),(.55,cols[2]),(.28,cols[3]),(.10,cols[4])): m=q&(d<1)&(d>1-th*f)&((bayer(*d.shape)<.75)|(f<.7)); ink(o,m,c)
def mark(o,x,y,r,col=H('c86ae8'),ry=None,fill=.30):
    Y,X=grid(o); d=np.hypot((X-x)/r,(Y-y)/(ry or r*.6)); m=d<1; q=m&(bayer(*d.shape)<fill); o[q,:3]=lerp(o[q,:3],col,.8); e=np.abs(d-1)<1.2/r; o[e,:3]=np.clip(np.array(col)+40,0,255)
def beamfloor(o,x0,y0,x1,y1,w,cols=AUR):
    h,W_=o.shape[:2]; [ink(o,lm(W_,h,[(x0,y0),(x1,y1)],w*u,w*u,False),c) for u,c in((1.5,cols[0]),(1.1,cols[1]),(.7,cols[2]),(.35,cols[4]))]
def blackhole(o,x,y,r):
    Y,X=grid(o); d=np.hypot(X-x,(Y-y)); an=np.arctan2(Y-y,X-x); sw=(np.sin(an*3+np.log(d+1)*7)>.1)&(d<r*2.6)&(d>r)&(bayer(*d.shape)<1.15-d/(r*2.6)); o[sw,:3]=AUR[2]; ink(o,d<r+2.4,AUR[4]); ink(o,d<r+.8,AUR[2]); ink(o,d<r,C('05030d')[0]); ink(o,(np.hypot((X-x)/(r*2.1),(Y-y)/(r*.5))<1)&(np.hypot((X-x)/(r*1.85),(Y-y)/(r*.28))>1)&~((d<r)&(Y<y)),AUR[3])
def shadow(o,x,y,a,b): Y,X=grid(o); m=(((X-x)/a)**2+((Y-y)/b)**2<1)&(bayer(*X.shape)<.7); o[m,:3]=lerp(o[m,:3],H('140e2c'),.6)
class Scene:
    """a piece of the real arena, 240 x 150"""
    BG=None
    def __init__(s,cosmic=False,x=580,y=330,w=240,h=150):
        if Scene.BG is None: Scene.BG=DV.build([])
        s.o=Scene.BG[y:y+h,x:x+w].copy(); s.L=[]; s.w,s.h=w,h
        if cosmic:
            N=nebula(h,w,31); l=s.o[...,:3].mean(2)/255.; gold=(s.o[...,0].astype(int)-s.o[...,2]>10); s.o[...,:3]=np.clip(N*(.16+l[...,None]*.42)+s.o[...,:3]*.12,0,255); s.o[gold,:3]=AUR[3]
    def put(s,p,x,y,flip=False): s.L.append((y,p[:,::-1] if flip else p,x)); return s
    def boss(s,v,x,y,cos=False,sw=None,flip=False,hand_=(0,0),sc=.34,front=True):
        a=ender(v,cos); a=a[:,::-1] if flip else a; shadow(s.o,x,y-1,20,6); c=cv(200,200); 
        def sword_():
            if sw is None: return
            q=sword(sc,True,0,cos); q=turn(q,sw); n=q.shape[0]; t=math.radians(sw); ly=(258-150)*sc; over(c,q,100+hand_[0]-n/2-math.sin(t)*ly,196+hand_[1]-n/2-math.cos(t)*ly)
        front or sword_(); over(c,a,100-a.shape[1]//2,196-a.shape[0]); front and sword_(); s.L.append((y,c,x-100,4)); return s
    def hero(s,x,y,flip=False,weapon=None):
        a=hero_small(); a=cv2.resize(a[::1],(a.shape[1]//2*1,a.shape[0]//2),interpolation=cv2.INTER_NEAREST) if False else a; s.L.append((y,None,x,a,flip)); shadow(s.o,x,y,9,3); return s
    def done(s):
        """at game size (2 x), the traveler with his own finer pixels"""
        big_=big(s.o,2)
        for e in sorted(s.L,key=lambda q:q[0]):
            if e[1] is None: a=e[3][:,::-1] if e[4] else e[3]; over(big_,a,e[2]*2-a.shape[1]//2,e[0]*2-a.shape[0])
            else: p=big(e[1],2); over(big_,p,e[2]*2,(e[0]+(e[3] if len(e)>3 else 0))*2-p.shape[0])
        return big_
def fx(s): o=cv(s.w,s.h); return o
def m1():
    s=Scene(); f=fx(s); sweep(s.o,112,104,66,40,-10,185,20); s.boss('down',112,96,False,112,hand_=(-14,-42)); s.hero(176,128,True); return s.done()
def m2():
    s=Scene(); beamfloor(s.o,128,116,238,134,8); [flame(s.o,[(x,y+3),(x+3,y-9),(x-1,y-20)],AUR,4) for x,y in((146,119),(166,122),(186,125),(206,128))]; s.boss('right',56,112,False,-104,hand_=(4,-44)); s.hero(206,100,True); return s.done()
def m3():
    s=Scene(); [mark(s.o,x,y,20) for x,y in((178,112),)]; 
    for i in range(5): x=64+i*24; a=ender('right'); g=cv(*a.shape[1::-1]); m=(a[...,3]>0)&(bayer(*a.shape[:2])<.12+.10*i); g[m]=(*AUR[1+(i>2)].astype(int),255); s.put(g,x-14,96+i*3)
    s.boss('right',176,112,False,-92,hand_=(4,-46)); s.hero(214,132,True); return s.done()
def m4():
    s=Scene(); s.boss('pose',112,104,False,140,hand_=(-21,-45)); mark(s.o,112,104,58,AUR[2],30,.12)
    for i,(x,y) in enumerate(((44,66),(176,60),(36,120),(188,112),(112,142))): s.put(soul(.32,i%4,x<112),x-11,y+14)
    s.hero(206,142,True); return s.done()
def m5():
    s=Scene(True); cx,cy=172,64
    for a0 in np.arange(0,6.28,.785): flame(s.o,[(cx+math.cos(a0+t*1.5)*(24+t*62),cy+math.sin(a0+t*1.5)*(16+t*42)) for t in np.linspace(1,0,7)],AUR,1.7)
    blackhole(s.o,cx,cy,15); s.boss('pose',84,122,True,140,hand_=(-21,-45)); s.hero(198,138,False); [s.put(rock(a,b,i),x,y) for i,(x,y,a,b) in enumerate(((128,96,14,12),(204,44,12,10),(140,36,9,8)))]; return s.done()
def m6():
    s=Scene(True)
    for x,y in((46,112),(100,132),(152,116),(206,134),(190,74),(60,60)): mark(s.o,x,y,15,AUR[2])
    for x,y in((46,112),(152,116),(190,74)):
        t=cv(40,110); [ink(t,pm(40,110,[(20-u,108),(20-u*.5,0),(20+u*.5,0),(20+u,108)],False),c) for u,c in((13,AUR[1]),(9,AUR[2]),(4.6,AUR[3]),(2,AUR[4]))]; q=bayer(110,40)>np.clip(np.mgrid[0:110,0:40][0]/60.,0,1); t[q]=0; r_=rock(16,14,3); rim(r_,AUR[4],1,1,1.); over(t,r_,12,92); s.put(t,x-20,y+4)
    s.boss('down',118,112,True,10,hand_=(-15,-42)); s.hero(74,142,False); return s.done()
def m7():
    s=Scene(True); 
    for i,(r,a) in enumerate(((54,0),(78,.5))): 
        Y,X=grid(s.o); d=np.hypot((X-118),(Y-84)/.6); q=np.abs(d-r)<2.4; an=np.arctan2(Y-84,X-118); g=np.abs((an-(.75 if i==0 else -2.4)+math.pi)%(2*math.pi)-math.pi)>.34; ink(s.o,q&g,AUR[2]); ink(s.o,(np.abs(d-r)<.9)&g,AUR[4])
    s.boss('down',118,92,True,180,hand_=(-24,-44)); s.hero(162,136,True); return s.done()
def m8():
    s=Scene(True); s.boss('pose',118,92,True,140,hand_=(-21,-45))
    for i,(x,y) in enumerate(((40,60),(36,116),(196,52),(204,110),(84,132),(150,134))): s.put(soul(.32,i%4,x<118),x-11,y+14)
    for i,t in enumerate(np.linspace(-2.8,-.35,7)): x,y=118+math.cos(t)*62,78+math.sin(t)*52; q=turn(sword(.17,False,0,True),math.degrees(-t)-90+180); s.put(q,x-q.shape[1]/2,y+q.shape[0]/2)
    s.hero(118,146,False); return s.done()
MOVES=[m1,m2,m3,m4,m5,m6,m7,m8]
if __name__=='__main__':
    n=sys.argv[1] if len(sys.argv)>1 else ''
    if n in('','moves'):
        W_=cv(480*2+12,300*4+12*3); 
        for i,f in enumerate(MOVES): over(W_,f(),(i%2)*492,(i//2)*312)
        Image.fromarray(W_[...,:3]).save('/tmp/wd/moves.png')
    if n in('','arena'):
        q=seated(); o=DV.build([(DV.CY-DV.RY+72,q,DV.CX-44)]); g=big(o,2); a=hero_small(); over(g,a,2*147-a.shape[1]//2,2*577-a.shape[0]); Image.fromarray(g[...,:3]).save('/tmp/wd/arena.png'); Image.fromarray(g[340:700,1100:1700,:3]).resize((1200,720),0).save('/tmp/wd/ar2.png'); z=cv(170,60); z[:]=(66,58,96,255); x=2
        for q in(hero_small(),armor_view('right'),armor_view('up'),armor_view('left')): over(z,q,x,59-q.shape[0]); x+=42
        Image.fromarray(big(z,7)[...,:3]).save('/tmp/wd/h.png')
