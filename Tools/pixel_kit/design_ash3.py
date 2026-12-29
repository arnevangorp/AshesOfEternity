"""Design of the volcano, level 2, place 1: the ruins. Layout after ConceptArt/Volcano_level3.png.
Three terraces. The gate of the volcano (top right) is locked; the key lies in the round court (top left)."""
import os; os.environ.setdefault('PLACE','106x60x1.9')
from ash_place import *; import ruins_kit as RK
TAN=ramp('4a3346','7a5660','a57b74','c99e86','ead0ae'); STONE[:]=TAN
if RK.P_ is not STONE: RK.P_[:]=TAN
PLN.SST[:]=ramp('3f2c42','7a5862','a67c76','c79c86','e6caac')
def warm(k,c,t): a=A_[k]; a[...,:3]=np.clip(a[...,:3]*(1-t)+np.array(H(c),float)*t,0,255).astype(np.uint8)
if not getattr(PLC,'_warm',0): warm('path','b98a78',.34); PLC._warm=1
def emblem(w=84,h=44,seed=1):
    """the sign of the old people in the floor: a diamond with a cross, half worn away"""
    o=cv(w,h); Y,X=grid(o); d=np.abs(X-w/2+.5)/(w/2-1)+np.abs(Y-h/2+.5)/(h/2-1); keep_=clump(h,w,seed,3)>.16; c=TAN
    m=(d<1)&(d>.80); o[m&keep_]=(*c[3],255); o[m&keep_&(Y<h/2)]=(*mixc(c[3],c[4],.45),255); m2=((np.abs(X-w/2+.5)<2.6)&(d<.62))|((np.abs(Y-h/2+.5)<1.6)&(d<.62)); o[m2&keep_]=(*c[3],255); m3=(d<.80)&(d>.74); o[m3&keep_]=(*c[1],255); return o
def low(n=5,seed=1):
    """what is left of the walls along the roads"""
    r=rnd(seed); s_=[9 if r.rand()<.62 else (18 if r.rand()<.6 else 9) for _ in range(n)]; return trim(RK.wall(tuple(s_),seed,12))
def facade():
    """the front of the great hall: three high arches still stand, the rest lies in front of it"""
    o=cv(300,190); y=186
    for k,(x,h) in enumerate(((6,96),(62,112),(118,138),(174,120),(230,104))):
        a=RK.arch(30,h-26,16,20+k); o2=cv(300,190); paste(o2,a,x,y-a.shape[0]); paste(o,o2,0,0)
    r=rnd(6)
    for x0,x1,yy,n in((12,120,74,3),(70,232,52,3),(128,226,36,2),(150,190,22,2)):
        for j in range(n):
            x=x0+r.randint(0,6)
            while x<x1-r.randint(0,14): w=r.randint(12,20); RK.box(o,x,yy+j*9+8,w-1,5,9,int(x+yy+j),3 if j==0 else 0,int(r.rand()<.3),0); x+=w
    return trim(outline(o))
def fallen(): return trim(np.rot90(RK.column(64,9,True)).copy())
def goldchest():
    c=trim(ashchest()); z=recolor(c,[H('5a2e2c'),H('9a5a2c'),H('d8952f'),H('ffcf57'),H('fff0a8')]); return z
def bigkey():
    """the key to the volcano: basalt with a glowing vein, a ring like the sun on the gate"""
    o=cv(34,74); Y,X=grid(o); d=np.hypot(X-16.5,Y-15.5); D_,M,L_,G_,W_=[tuple(H(c)) for c in('2c1c30','5a4058','8c6a7c','ff8a2a','ffe08a')]
    r1=(d<14)&(d>7.6); K4=lambda c:(*c,255); o[r1]=K4(M); o[r1&(X+Y<30)]=K4(L_); o[r1&(X+Y>40)]=K4(D_); 
    for a in range(0,360,45): x,y=16.5+15*math.cos(math.radians(a)),15.5+15*math.sin(math.radians(a)); m=np.abs(X-x)+np.abs(Y-y)<2.6; o[m]=K4(M if a<200 else L_)
    m=(d<11.6)&(d>9.8); o[m]=K4(G_); o[m&(X+Y<30)]=K4(W_); m=d<3.6; o[m]=K4(G_); o[d<2]=K4(W_); m=(np.abs(X-16.5)<.9)&(d>3)&(d<9.6); o[m]=K4(G_); m=(np.abs(Y-15.5)<.9)&(d>3)&(d<9.6); o[m]=K4(G_)
    rect(o,13,29,21,70,M); rect(o,13,29,15,70,L_); rect(o,19,29,21,70,D_); rect(o,16,31,18,68,G_); rect(o,16,36,17,60,W_); rect(o,11,30,23,34,M); rect(o,11,30,23,31,L_)
    for y,w in((50,8),(57,5),(63,10)): rect(o,21,y,21+w,y+4,M); rect(o,21,y,21+w,y+1,L_); rect(o,21+w-1,y,21+w,y+4,D_)
    return outline(o)
def lockgate():
    """the way into the volcano, closed: dark doors with a sun of lava in the middle"""
    return magmadoor(54,96)
def magmadoor(gap=54,h=96,glow=1.):
    o=RK.arch(gap,h,20,9); hq,wq=o.shape[:2]; Y,X=grid(o); on=o[...,3]>0; bot=np.where(on.any(1))[0][-1]; q=on.copy(); q[bot]|=(np.arange(wq)>12)&(np.arange(wq)<wq-26); hole=ndi.binary_fill_holes(q)&~on; hole[bot]=False; lb,n=ndi.label(hole); hole=lb==(np.bincount(lb.ravel())[1:].argmax()+1); hole=ndi.binary_dilation(hole,np.ones((3,3)))&(Y<=bot); xs=np.where(hole.any(0))[0]; ys=np.where(hole.any(1))[0]; cx=(xs[0]+xs[-1])/2; cy=ys[0]+(bot-ys[0])*.42; g=cv(wq,hq)
    P=lambda m,c:g.__setitem__(m&hole,(*H(c),255)); P(hole,'3a2538'); P((X-xs[0])%9==0,'2a1a2c'); P((X-xs[0])%9==1,'4e3448'); P((Y-ys[0])%22==0,'2a1a2c'); P(~ndi.binary_erosion(hole|(Y>bot-3),np.ones((3,3)),iterations=3),'22152a')
    d=np.hypot(X-cx,Y-cy); R=(xs[-1]-xs[0])*.36; a=np.degrees(np.arctan2(Y-cy,X-cx)); hot=((d<R)&(d>R-2.4))|(d<4.2)|((np.abs(X-cx)<1.2))|((d>R)&(d<R*1.38)&(np.abs((a+22.5)%45-22.5)<9-d*.12)); P(((d<R+1.5)&(d>R-4))|(d<6),'6e2a2c'); P(hot,'ff8a2a' if glow>.5 else '6a3a3c'); P(((np.abs(X-cx)<.7)&(d>R))|(d<2.6),'ffe08a' if glow>.5 else '8a4a44'); paste(g,o,0,0); return g
def altar():
    o=cv(30,54); RK.box(o,3,52,18,7,9,3,2,0,0); RK.box(o,5,43,14,6,14,4,0,0,9); RK.box(o,2,29,20,7,6,5,4,0,0); f=KK.flame(1) if hasattr(KK,'flame') else CK.KK.flame(1); paste(o,f,6,2); return trim(outline(o))
def plan():
    s=Ash(53); s.pic.update(emblem=emblem(),emblem_b=emblem(66,34,3),facade=facade(),fallen=fallen(),goldchest=goldchest(),lockgate=trim(lockgate()),altar=altar(),**{f'low_{i}':low((3,4,5,6,7)[i],i+2) for i in range(5)},**{f'col_{i}':trim(RK.column((92,76,58,34)[i],i+4,i>1)) for i in range(4)})
    LV=new()
    stroke(LV,[(690,-20),(690,150),(690,262)],58); ell(LV,672,280,86,16)                                    # left: ends in a pool on the upper terrace
    stroke(LV,[(1120,-20),(1120,640),(1120,700),(1130,800),(1150,1000)],70)                                  # the river in the middle, over all three edges
    stroke(LV,[(1840,500),(1720,516),(1650,548),(1636,640),(1630,740),(1560,840),(1500,1010)],72)
    path=new(); P_=(([(150,800),(300,800),(460,790),(600,822),(760,842),(940,816),(1120,816),(1260,830),(1380,840)],46),([(520,790),(520,730)],46),([(520,640),(520,590),(640,570),(780,566),(960,574),(1120,574),(1260,574),(1410,574)],46),([(520,590),(440,570),(396,540),(396,500)],42),([(396,420),(390,370),(500,362),(640,366),(820,350),(980,352),(1120,356),(1270,360),(1400,356),(1480,340)],46),([(390,370),(410,330),(430,300)],40),([(430,216),(410,180),(360,150)],40),([(1440,560),(1452,500)],42),([(1452,420),(1460,360)],42),([(1500,340),(1510,290)],42),([(1510,216),(1530,170),(1572,140)],42))
    for p,w in P_: stroke(path,p,w)
    for a in((190,792,130,56),(780,562,170,48),(1420,574,96,44),(356,140,96,40),(1400,840,76,40),(1572,140,64,34)): ell(path,*a)
    keep=new(); [stroke(keep,p,w+44) for p,w in P_]
    for a in((190,790,180,84),(780,560,240,70),(1420,576,140,62),(356,140,140,60),(1400,836,120,66),(1572,140,90,50),(960,322,210,40),(170,372,120,50),(700,850,260,50),(300,570,90,40)): ell(keep,*a)
    stroke(keep,[(390,370),(250,374),(170,372)],60); stroke(path,[(390,370),(270,376),(180,372)],36); ell(path,170,372,60,28)
    T1=poly(new(),[(-20,-90),(1900,-90),(1900,640),(1560,640),(1540,652),(1300,652),(1270,640),(420,640),(380,652),(60,652),(40,640),(-20,640)])
    T2=poly(new(),[(-20,-90),(1900,-90),(1900,440),(1700,440),(1660,420),(1240,420),(1000,420),(960,434),(620,434),(580,420),(300,420),(260,432),(60,432),(-20,420)])
    T3=poly(new(),[(-20,-90),(1900,-90),(1900,216),(1330,216),(1290,206),(1200,206),(1180,216),(780,216),(762,150),(612,150),(596,204),(540,216),(220,216),(200,204),(-20,204)])
    s.terrain(LV,path,keep,[(T1,3),(T2,4),(T3,4)],falls=((3,690,150),(3,1120,216),(2,1120,420),(1,1120,640),(1,1636,640)),stairs=((1,520,640,3),(2,396,420,3),(3,430,216,3),(2,1452,420,3),(3,1510,216,3)),bridges=((1120,816,3,True),(1120,574,3,True),(1120,356,3,True)),deep=3); s.bad=s.verify()
    s.goals((150,800),[(356,140),(1572,140),(1400,840),(170,372)]); return s
def furnish(s):
    I=s.item; ov=dict(over=True); fire=lambda x,y,n='altar':(I(n,x,y,0,.5,True),s.light(x,y-36,40,(255,165,80),.5))
    # the court where you come in
    s.hero=(158,812); I('gate_a',72,772,0,.3,True,**ov); I('gate_b',150,742,0,.3,True,**ov); I('col_1',272,744); I('col_2',314,756); fire(46,836); fire(222,748); s.flat('emblem',222,800)
    # the road below, and the broken gate at the end
    I('col_0',800,776); I('col_2',996,770); I('gate_a',1462,812,0,.3,True,**ov); I('col_1',1340,784); I('chest',1420,846,0,.5,True); s.light(1420,838,26,(255,210,110),.45); I('block_1',1488,880); I('fallen',640,884)
    # the middle court: arches with red cloth
    I('gate_a',640,528,0,.3,True,**ov); I('gate_b',728,516,0,.3,True,**ov); I('gate_a',828,522,0,.3,True,**ov); I('redbanner',694,520,0,0,True,**ov); I('redbanner',900,526,0,0,True,**ov); I('col_2',944,534); fire(1020,536); s.flat('emblem',780,566); I('col_1',560,536); I('block_2',590,546)
    # the right court
    I('col_0',1546,548); I('col_2',1330,532); fire(1500,548); fire(1250,540); s.flat('emblem_b',1430,592); I('col_3',1540,604)
    # the upper road and the great hall
    I('facade',906,322,0,.3,True); I('redbanner',918,318,0,0,True,**ov); I('fallen',860,330,0,.4,True,**ov) if 0 else None; I('block_3',1064,326) if 0 else None; I('col_0',620,344) if 0 else None; I('col_1',1240,322); I('col_0',1364,318); I('col_2',1580,384); I('block_1',1620,416)
    # left: a court with nothing but a view
    I('gate_b',120,350,0,.3,True,**ov); I('col_1',196,340); I('col_2',250,350); fire(56,392); 
    # the round court with the key
    I('gate_b',262,104,0,.3); I('col_1',330,84); I('col_1',420,88); I('col_2',470,112); fire(268,140); fire(452,150); s.flat('emblem_b',356,152); I('goldchest',356,118,0,.4,True); s.light(356,108,36,(255,214,110),.6)
    # the gate of the volcano
    I('lockgate',1578,116,0,0,True); s.light(1578,70,60,(255,150,60),.5); I('col_1',1470,112); I('col_2',1434,120); fire(1512,130); fire(1648,130)
    # low walls along the edges
    r=rnd(12)
    for y,L in((652,((300,2),(452,1),(610,3),(700,4),(800,3),(980,2),(1220,1),(1310,3),(1400,2),(1500,3))),(433,((180,2),(330,1),(470,3),(560,2),(660,4),(760,2),(860,4),(950,1),(1040,2),(1200,2),(1290,3),(1380,1),(1520,2))),(216,((260,2),(340,2),(500,1),(1430,1),(1590,2)))):
        for x,k in L: I(f'low_{k}',x,y-3,0,.2,True,**ov)
    for k,x,y in((3,420,858),(2,540,872),(4,760,900),(1,900,868),(2,1030,866),(3,1290,884)): I(f'low_{k}',x,y,0,.3)
    F_=s.F
    for k,x,y,f in FOES: k in F_ and s.foe(k,x,y,f)
    s.more(); s.finish(7,.10,(70,14,26)); return s
FOES=(('spearman',420,800,0),('magma_ball',850,840,0),('spearman',676,836,0),('lizard',1236,846,1),('ashbound',866,574,0),('magma_ball',700,600,0),('spearman',1390,612,1),('spearman',476,376,0),('ashbound',790,392,1),('magma_ball',620,396,0),('spearman',1220,392,1),('lizard',1330,384,0),('magma_ball',1390,398,0),('golem',318,186,0))      # only enemies the game already has (owner)
def make(out='/home/claude/v/a3.png'): return furnish(plan()).show(out)
if __name__=='__main__': make()
