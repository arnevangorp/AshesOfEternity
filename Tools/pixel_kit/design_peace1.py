"""Volcano, level 3 "Peace", place 1: the road after the eruption, after ConceptArt/Volcano_level6_peace_path.png. Nobody fights here. Five people are shut in behind stones."""
import os; os.environ.setdefault('PLACE','106x60x1.9')
from design_ash3 import *; from design_ash4 import hotpillar; from design_ash5 import daymouth; from factory_kit import FAC; import damage_kit as DK, ash_place as AP, ash_kit as AK
PLN.SST[:]=ramp('3c2d48','6a5674','907a94','b49eb2','dccbd4'); AP.SEA=SEA=ramp('3d3260','574880','7c679c','a486ac','e2a590','ffdcae')
def hole(k=.62):
    """a small cave in a heap of rock, black inside"""
    o=daymouth(); Y,X=grid(o); a=o[...,3]>0; q=a&(np.hypot((X-85)/72.,(134-Y)/104.)<.70)&(Y<134); z=np.hypot((X-85)/60.,(134-Y)/80.); q=q|(a&(o[...,0]>150)&(o[...,0].astype(int)-o[...,2]>24)&(Y>26)&(np.hypot((X-85)/72.,(134-Y)/104.)<.86)); tone(o,q,np.clip(z-.25,0,1),[H('0e0a18'),H('18111f'),H('241a30'),H('3a2a42')],4,.10); o=trim(o); o=np.array(Image.fromarray(o).resize((int(o.shape[1]*k)//2*2,int(o.shape[0]*k)),0)); return o
def monolith(lit=True):
    """a pale stone of the old people, with a line of cold light in it (from his picture)"""
    o=cv(34,66); C5=[H(c) for c in('4d4a78','7c7eac','a6a9ce','cdd0ea','f0f2ff')]; rect(o,3,56,31,64,C5[1]); rect(o,3,56,31,58,C5[3]); rect(o,3,56,6,64,C5[2]); rect(o,1,60,33,65,C5[0]); rect(o,1,60,33,61,C5[2]); rect(o,7,8,27,57,C5[2]); rect(o,7,8,12,57,C5[3]); rect(o,22,8,27,57,C5[1]); rect(o,9,3,25,9,C5[4]); rect(o,7,6,27,9,C5[4]); rect(o,7,9,27,10,C5[3]); rect(o,7,8,8,57,C5[4])
    if lit: rect(o,13,20,21,42,H('2f8a90')); rect(o,14,21,20,41,H('4fd0c8')); rect(o,16,24,18,38,H('eafffa'))
    else: rect(o,13,20,21,42,C5[0]); rect(o,16,24,18,38,C5[1])
    return o
def lilies(n=4,seed=1):
    """white flowers that grow where it is quiet"""
    r=rnd(seed); o=cv(46,30); P_=sorted([(r.randint(6,40),r.randint(16,27)) for _ in range(n)],key=lambda p:p[1])
    for x,y in P_:
        h=r.randint(7,13); rect(o,x,y-h,x+1,y+1,H('5d6a58')); rect(o,x-3,y-3,x,y-2,H('78866a')); rect(o,x+1,y-5,x+4,y-4,H('78866a')); c=y-h; rect(o,x-3,c-1,x+4,c+1,H('e9e2ee')); rect(o,x,c-4,x+1,c+3,H('fffaff')); rect(o,x-2,c-3,x+3,c+2,H('f6f0f8')); rect(o,x-2,c+1,x+3,c+2,H('c9bcd6')); rect(o,x,c-1,x+1,c,H('ffc95e'))
    return trim(o)
def shut_gate():
    """the arch at the end of the road, with a rock in it as big as a house"""
    a=trim(AK.lavagate()); b=DK.boulder(120,92,16); o=cv(max(a.shape[1],b.shape[1]+4)//2*2,a.shape[0]+8); paste(o,a,(o.shape[1]-a.shape[1])//2,0); paste(o,b,(o.shape[1]-b.shape[1])//2,o.shape[0]-b.shape[0]); return o
def open_gate():
    a=trim(AK.lavagate()); q=shut_gate(); o=cv(q.shape[1],q.shape[0]); paste(o,a,(o.shape[1]-a.shape[1])//2,0); r=rnd(5)
    for x,w in((8,22),(o.shape[1]-34,26),(30,12)): b=DK.boulder(w,int(w*.7),x+3); paste(o,b,x,o.shape[0]-b.shape[0])
    return o
SPOTS=dict(Berta=(300,690),Anselm=(1150,692),Tam=(1330,560),Lina=(1610,744),Twins=(700,424))     # who is where: the foot of the cave
def plan():
    s=Ash(117); s.add({k:(lambda f=f:trim(f() if callable(f) else f)) for k,f in FAC.items()}); s.pic.update(hole=hole(),monolith=monolith(),monolith_b=monolith(False),shut=trim(shut_gate()),emblem=emblem(),mouth_=trim(hole(1.)),**{f'lily_{i}':lilies((5,3,7,4)[i],i+3) for i in range(4)},**{f'low_{i}':low((3,4,5,6,7)[i],i+2) for i in range(5)},**{f'col_{i}':trim(RK.column((92,76,58,34)[i],i+4,i>1)) for i in range(4)},**{f'hot_{i}':trim(hotpillar((104,84,66,50,36)[i],(19,17,15,14,12)[i],i)) for i in range(5)}); DK.pics(s)
    LV=new(); stroke(LV,[(1040,-20),(1040,200),(1040,600),(1036,700),(960,740)],66); stroke(LV,[(1036,690),(940,716),(820,700),(700,716),(626,770),(600,850),(560,920),(480,1030)],82); stroke(LV,[(1486,-20),(1486,330)],52); stroke(LV,[(1486,330),(1490,600),(1500,640)],50); stroke(LV,[(1500,630),(1560,700),(1690,700),(1820,690)],50); stroke(LV,[(200,-20),(200,240),(200,330),(110,360),(-20,380)],54)
    LAKE=new(); ell(LAKE,1300,900,150,64); ell(LAKE,1400,930,120,50)
    A=[(60,880),(180,850),(270,790),(330,752),(470,740),(520,716),(540,640)]; A2=[(540,560),(560,500),(650,470),(800,466),(940,460),(1040,456),(1160,452),(1250,430),(1290,380)]; A3=[(1290,300),(1330,250),(1420,240),(1560,236),(1640,200),(1660,150)]
    B=[(470,740),(560,800),(700,812),(840,800),(960,824),(1100,800),(1180,740),(1300,700),(1420,740),(1460,800),(1560,830),(1680,800)]
    side=[([(300,752),(300,716)],34),([(1160,760),(1150,714)],36),([(1290,430),(1330,470),(1330,590)],36),([(1330,470),(1420,470)],34),([(1610,820),(1610,764)],36),([(700,466),(700,448)],36)]
    path=new(); keep=new(); P_=[(A,46),(A2,46),(A3,46),(B,42)]+side
    for p,w in P_: stroke(path,p,w); stroke(keep,p,w+54)
    for a in((150,856,96,40),(1650,150,84,40),(1690,800,80,36),(560,480,64,30)): ell(path,*a)
    for a in((150,840,170,90),(1640,170,150,80),(1690,790,130,84),(600,480,170,80),(820,480,220,70),(960,860,160,70),(300,700,100,80),(1150,720,110,60),(1330,560,120,80),(1610,730,110,70),(700,430,120,50),(1420,250,150,60),(1200,820,150,80)): ell(keep,*a)
    T1=poly(new(),[(-20,-90),(1900,-90),(1900,540),(1700,548),(1560,540),(1440,612),(1220,612),(1180,600),(900,600),(860,612),(640,600),(470,604),(400,560),(250,548),(-20,560)])
    T2=poly(new(),[(-20,-90),(1900,-90),(1900,340),(1220,340),(1180,320),(900,320),(860,260),(560,250),(520,262),(300,250),(-20,240)])
    s.terrain(LV,path,keep,[(T1,3),(T2,4)],falls=((2,200,245),(1,1040,600),(2,1040,320),(2,1486,340),(1,1486,560)) if 0 else ((2,1040,320),(1,1040,600),(2,1486,340),(1,1496,576),(2,200,244)),stairs=((1,540,604,3),(2,1290,340,3)),bridges=((610,808,3,True),(1040,456,3,True),(1486,236,3,True)),sea=LAKE,deep=3); s.bad=s.verify(); return s
def furnish(s):
    I=s.item; ov=dict(over=True); s.hero=(150,850)
    for n,(x,y) in SPOTS.items(): I('hole',x,y,0,.2,True,name='cave '+n)
    for n,(x,y) in SPOTS.items(): [I(f'boulder_{i}_{k}',x+dx,y+dy,0,.3,True,**ov) for i,k,dx,dy in((3,0,-20,10),(3,1,20,12),(2,2,0,26))]
    I('mouth_',70,800,0,.2,True,**ov); s.light(70,770,50,(255,150,70),.35)
    I('shut',1660,130,0,.2,True,**ov); s.light(1660,90,70,(255,170,90),.5)
    for x,y,n in((420,700,'monolith'),(880,436,'monolith'),(1580,214,'monolith'),(1230,770,'monolith_b')): I(n,x,y,0,.4,True); n=='monolith' and s.light(x,y-22,30,(90,230,220),.35)
    I('gate_a',900,790,0,.3,True,**ov); I('gate_b',620,446,0,.3,True,**ov); I('col_1',980,790); I('col_2',1020,792); I('col_1',480,440); I('col_2',430,480); I('col_0',1750,170); I('col_2',1540,300); I('col_1',1780,780); I('col_2',1726,868)
    for k,x,y in((0,220,820),(1,90,900),(2,380,790),(3,700,870),(0,1090,850),(2,1140,880),(1,1440,860),(3,1760,850),(0,470,480),(1,780,500),(2,900,496),(3,1220,480),(0,1380,290),(1,1590,260),(2,1720,200),(3,1240,560),(1,800,440)): I(f'lily_{k}',x,y,0,0,True)
    for x,y,i,k in((330,870,2,1),(820,870,3,0),(1160,520,2,0),(480,560,4,1),(1520,760,3,2),(1440,430,3,0),(870,560,2,2)): DK.drop_(s,x,y,i,k)
    for k,x,y in((3,760,560),(2,950,556),(1,620,590) if 0 else (1,900,584),(4,1240,320),(2,1400,324)): I(f'low_{k}',x,y,0,.2,True,**ov)
    s.more(); s.finish(5,.10,(70,24,40)); s.top.append(air); return s
def air(o):
    """evening after it: warm and still, some ash in the air"""
    z=o[...,:3].astype(float); z=z*.94+np.array((70,34,52))*.10; o[...,:3]=np.clip(z,0,255); r=rnd(8)
    for _ in range(120): x,y=r.randint(W-2),r.randint(Hh-2); o[y,x,:3]=(255,206,150) if r.rand()<.5 else (212,190,214)
def make(out='/home/claude/v/p1.png'): return furnish(plan()).show(out)
if __name__=='__main__': s=make(); None
