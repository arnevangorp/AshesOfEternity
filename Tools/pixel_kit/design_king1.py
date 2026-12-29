"""Volcano, level 4, place 1: the stairs to the castle of the King, after ConceptArt/Volcano_level8_stairs.png. Four huge flights, a landing with enemies between each two;
you may fight or run past. On both sides a river of lava falls down along the whole mountain."""
import os; os.environ.setdefault('PLACE','104x168x1.9')
from design_ash3 import *; from design_ash4 import hotpillar; from factory_kit import FAC; import ash_place as AP, ash_kit as AK, castle_shot as CS
PLN.SST[:]=ramp('4b3a55','7f6579','a08694','bfa5ab','e0cbc9')
EDGE=(2390,1890,1390,880); ROWS=(9,11,11,12); FX=(880,880,880,880); WIDE=12
def pal(c): return [H(x) for x in c]
def lantern(big=False):
    """a post of pale stone with a fire behind glass, as in his picture"""
    k=1.35 if big else 1.; w,h=int(24*k)//2*2,int(44*k); o=cv(w+4,h+int(16*k)); P_=pal(('3a2a48','584058','775a6c','967682','b4959a','d6b9b4')); y=int(16*k); rect(o,0,h+y-7,w+4,h+y,P_[1]); rect(o,0,h+y-7,w+4,h+y-5,P_[3]); rect(o,2,y,w+2,h+y-6,P_[2]); rect(o,2,y,6,h+y-6,P_[4]); rect(o,w-2,y,w+2,h+y-6,P_[1]); rect(o,0,y,w+4,y+6,P_[4]); rect(o,0,y,w+4,y+1,P_[5]); rect(o,0,y+5,w+4,y+6,P_[1]); a,b=int(w*.32)+1,int(w*.68)+3; rect(o,a-1,y+10,b+1,h+y-13,H('150e1f')); rect(o,a,y+11,b,h+y-14,H('f07a2a')); rect(o,a+1,y+14,b-1,h+y-14,H('ffb545')); rect(o,(a+b)//2-1,y+17,(a+b)//2+1,h+y-15,H('fff0b0'))
    for c,f in(('c8401e',1.),('f07a2a',.72),('ffb545',.44)):
        q=int(15*k*f)
        for i in range(q): t=i/q; ww=5.5*k*f*(1-t)**.7; x=(w+4)/2+math.sin(t*4)*1.6; rect(o,int(x-ww),y-i-1,int(x+ww)+1,y-i,H(c))
    return o
def castlefront():
    """the castle of the opening film, as it stands on the ground"""
    CS.Shot.halo=lambda *a,**k:None; r=[]
    for v in(0.,255.): s=CS.Shot(); s.o[:]=v; s.castle(.4); r.append(s.o.copy())
    a=np.abs(r[0]-r[1]).sum(2)<1; o=np.zeros((*a.shape,4),np.uint8); o[...,:3]=np.clip(r[0],0,255).astype(np.uint8); o[...,3]=a*255; o=o[:331]; o[~a[:331]]=0; return trim(o)
def ringmark(w=230,h=104,seed=1):
    """the sign of the landings: rings with a diamond, worn into the stone"""
    o=cv(w,h); Y,X=np.mgrid[0:h,0:w]; d=np.hypot((X-w/2+.5)/(w/2),(Y-h/2+.5)/(h/2)); e=np.abs(X-w/2+.5)/(w*.17)+np.abs(Y-h/2+.5)/(h*.17); r=rnd(seed).rand(h,w); c=H('6d4c5e'); m=((d>.88)&(d<1.))|((d>.55)&(d<.76))|((e>.62)&(e<1.)); m&=r>.03; o[m]=(*c,255); hi=np.roll(m,1,0)&~m&(d<1.01); o[hi]=(*H('b8929a'),255); return o
def plan():
    s=Ash(131); PIC=dict(lantern=trim(lantern()),lantern_b=trim(lantern(True)),front=castlefront(),ring=ringmark(),ring_b=ringmark(300,132,2),**{f'low_{i}':low((3,4,5,6,7)[i],i+2) for i in range(5)},**{f'col_{i}':trim(RK.column((92,76,58,34)[i],i+4,i>1)) for i in range(4)},**{f'hot_{i}':trim(hotpillar((104,84,66,50,36)[i],(19,17,15,14,12)[i],i)) for i in range(5)},cross=trim(RK.arch(44,64,13,4)),archway=trim(RK.arch(66,112,20,9)))
    s.add({k:(lambda f=f:trim(f() if callable(f) else f)) for k,f in FAC.items()}); s.pic.update(PIC)
    WR,HR=1751,2829; LV=new()
    for x,w in((150,150),(1560,150)): stroke(LV,[(x,-20),(x,700),(x,1400),(x,HR+20)],w)
    for x,y,a,b in((150,1250,190,70),(1560,1270,190,60),(170,1770,200,66),(1540,1790,230,62),(190,2270,190,76),(1540,2290,210,74),(180,2740,260,76),(1560,2730,270,90)): ell(LV,x,y,a,b)
    path=new(); keep=new(); C=((880,2690,330,104),(880,2225,380,116),(880,1725,420,122),(880,1232,390,118),(880,672,440,150))
    for x,y,a,b in C: ell(path,x,y,a,b); ell(keep,x,y,a+66,b+46)
    for i in range(4): stroke(path,[(C[i][0],C[i][1]),(FX[i],EDGE[i]+260),(FX[i],EDGE[i]-60),(C[i+1][0],C[i+1][1])],170); stroke(keep,[(FX[i],EDGE[i]+250),(FX[i],EDGE[i]-60)],300)
    stroke(path,[(880,1700),(1300,1660),(1690,1650)],56); stroke(keep,[(800,1700),(1690,1650)],120); ell(path,1690,1650,60,44); ell(keep,1690,1640,90,80)        # the rock on the far side
    stroke(path,[(880,1200),(560,1170),(400,1170)],52); stroke(keep,[(880,1190),(400,1170)],110); ell(path,390,1170,80,46); ell(keep,400,1166,110,80)
    stroke(path,[(880,2200),(1200,2170),(1330,2160)],52); stroke(keep,[(880,2200),(1330,2160)],110); ell(path,1340,2160,80,48); ell(keep,1330,2160,120,80)
    stroke(path,[(880,2690),(880,HR+40)],130); stroke(keep,[(880,2690),(880,HR+40)],210)
    r=rnd(3); T=[]
    for e in EDGE: xs=np.arange(-20,2140,60); T.append(poly(new(),[(-20,-90),(2120,-90)]+[(int(x),int(e+r.randint(-13,14))) for x in xs[::-1]]))
    s.terrain(LV,path,keep,[(T[i],ROWS[i]) for i in range(4)],falls=[(i+1,x,EDGE[i]) for i in range(4) for x in(150,1560)],stairs=[(i+1,FX[i],EDGE[i],WIDE) for i in range(4)],bridges=((1560,1655,3,True),),deep=3); s.bad=s.verify(); s.C=C; return s
def furnish(s):
    I=s.item; ov=dict(over=True); s.hero=(880,2790); C=s.C
    I('front',880,480,0,0,True,**ov); b=s.box.pop(); s.box.append((b[0]+6,b[3]-70,b[2]-6,b[3],'front'))
    for x,y,r,a in((880,430,150,.55),(880,210,120,.5),(790,450,40,.4),(970,450,40,.4)): s.light(x,y,r,(255,160,80),a)
    for i,(x,y,a,b) in enumerate(C): s.flat('ring_b' if i in(2,4) else 'ring',x,y+(22 if i==4 else 0))
    for i in range(4):                                                # fires at the foot and at the head of every flight
        for sx in(-1,1):
            for y,n in((EDGE[i]-14,'lantern'),(EDGE[i]+ROWS[i]*16.84+34,'lantern_b')): I(n,FX[i]+sx*130,y,0,.5,True,**ov); s.light(FX[i]+sx*130,y-40,46,(255,170,84),.5)
        for sx in(-1,1):
            for q in range(3): I(f'low_{(q+i)%5}',FX[i]+sx*(180+q*62),EDGE[i]-6-(q%2)*3,0,.2,True,**ov)
    foot=[2715-0]+[EDGE[i]+ROWS[i]*16.84+22 for i in range(4)]; f0,f1,f2,f3=foot[1:]
    for n,x,y in(('gate_a',600,f0),('gate_b',1150,f0),('col_1',500,f0+30),('col_2',1260,f0+34),('gate_b',560,f1),('archway',1160,f1),('col_0',470,f1+30),('gate_a',480,f2),('gate_b',610,f2),('archway',1180,f2),('col_1',1300,f2+16),('col_0',420,f2+24),('gate_b',620,f3),('gate_a',1160,f3),('col_1',1260,f3+30),('col_2',520,f3+30),('col_0',440,610),('col_0',1320,610),('col_1',400,700),('col_1',1366,700),('archway',1700,1596),('gate_b',400,1116),('gate_b',1350,2100),('gate_a',700,f1)): I(n,x,y,0,.3,True,**ov)
    for i,(x,y) in enumerate(((1250,2640),(420,2620),(500,2780),(1330,2560),(1690,2560),(480,2330),(1260,2300),(1420,2200),(440,1790),(1330,1800),(1420,1700),(480,1290),(1290,1280),(300,1190),(1700,1180),(470,790),(1300,800),(1700,2440),(1700,2160),(1690,1940))): I(f'hot_{i%5}',x,y,0,.3,True,**ov); s.light(x,y-40,34,(255,140,60),.35)
    I('chest',1712,1656,0,.4,True,**ov); s.light(1712,1644,40,(255,210,120),.4)
    F_=s.foe
    for k,x,y,f in(('magma_ball',700,2690,0),('spearman',1060,2660,1),('magma_ball',1080,2740,0),('spearman',880,2470,0),('ashbound',720,2230,0),('spearman',1060,2210,1),('magma_ball',1020,2290,0),('magma_ball',700,2300,0),('lizard',1200,2184,1),('worker',1340,2170,0),('magma_ball',900,1980,0),('golem',880,1722,0),('spearman',640,1700,0),('spearman',1110,1690,1),('ashbound',730,1790,0),('ashbound',1040,1790,1),('magma_ball',600,1770,0),('magma_ball',1170,1750,0),('lizard',1300,1664,1),('ashbound',880,1490,0),('golem',880,1236,1),('ashbound',700,1210,0),('ashbound',1070,1200,1),('spearman',650,1270,0),('spearman',1110,1270,1),('magma_ball',780,1310,0),('magma_ball',980,1310,0),('lizard',480,1176,0),('spearman',880,980,1),('magma_ball',840,1030,0),('furnace',880,690,0),('golem',660,650,0),('golem',1100,650,1),('spearman',610,760,0),('spearman',1150,752,1),('magma_ball',750,780,0),('magma_ball',1010,780,0)): F_(k,x,y,f)
    s.trouble=[t for t in s.trouble if 'stairs' not in t]
    s.more(); s.finish(5,.10,(170,60,40)); s.top.append(sky); return s
def sky(o):
    """evening, heat in the air, embers going up"""
    z=o[...,:3].astype(float); z=z*.95+np.array((90,34,40))*.07; o[...,:3]=np.clip(z,0,255); r=rnd(8)
    for _ in range(420): x,y=r.randint(W-2),r.randint(Hh-2); o[y,x:x+1+(r.rand()<.3),:3]=(255,196,110) if r.rand()<.6 else (255,132,60)
def make(out='/home/claude/v/k1.png'): return furnish(plan()).show(out)
if __name__=='__main__': s=make()
