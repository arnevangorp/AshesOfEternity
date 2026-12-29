"""Design of the volcano, level 2, place 2: inside the volcano. Layout after ConceptArt/Volcano_level4.png.
In at the lower left, along the lava, up the broad stairs into the round arena. The door at the top right stays shut until the fight is over."""
import os; os.environ['PLACE']='106x60x1.9'
from design_ash3 import *; from design_ashcave import teeth,dark
CX,CY,RX,RY=930,462,336,178
def hotpillar(h=80,a=17,seed=1):
    """a thick six-sided column whose top still glows"""
    r=rnd(seed); w=a*2+4; o=cv(w,h+a+4); x=w//2; y=h+a//2+1; t=a//2+2; f0=int(a*.45); b=int(a*.5); rect(o,x-a,t,x-f0,y-1,ROCK[3]); rect(o,x-f0,t,x+f0,y+3,ROCK[2]); rect(o,x+f0,t,x+a,y-1,ROCK[1]); rect(o,x-a,t,x-a+1,y-1,mixc(ROCK[3],ROCK[4],.5)); rect(o,x+a-1,t,x+a,y-1,ROCK[0]); rect(o,x-f0,t,x-f0+1,y+2,mixc(ROCK[2],ROCK[3],.6))
    for yy in range(t+r.randint(16,24),y-6,r.randint(14,22)): rect(o,x-a+1,yy,x+f0,yy+1,ROCK[1])
    for k in range(9): c=(H('c8502c'),H('9a3a34'),H('6e2e3c'))[min(2,k//3)]; (k%2==0 or r.rand()<.6) and rect(o,x-a+1,t+b+k,x+f0,t+b+k+1,c)
    P=lambda q,c:o.__setitem__(F.pm(w,h+a+4,[(x-(a-q),t),(x-(f0-q*.3),t-b+q*.7),(x+(f0-q*.3),t-b+q*.7),(x+a-q-1,t),(x+f0-q*.3,t+b-1-q*.7),(x-f0+q*.3,t+b-1-q*.7)],False),(*H(c),255)); P(0,'b86a4c'); P(2,'ff8a2c'); P(5,'ffb03e'); return outline(o)
def tile(w=44,h=26):
    o=cv(w,h); rect(o,0,0,w,h,TAN[2]); rect(o,0,0,w,1,TAN[4]); rect(o,0,h-2,w,h,TAN[1]); rect(o,4,3,w-4,h-5,TAN[1]); rect(o,5,4,w-5,h-6,TAN[3]); rect(o,9,7,w-9,h-9,TAN[1]); rect(o,10,8,w-10,h-10,TAN[2]); return o
def rings(s):
    """the floor of the arena: worn paving with two rings of pale stones"""
    o=s.o; Y,X=np.mgrid[0:Hh,0:W]; x=(X-CX*SN); y=(Y-CY*SN); ok=~s.wet&~s.facef; r=rnd(5)
    for rx,ry,t,n in((RX*SN*.90,RY*SN*.90,9,58),(RX*SN*.46,RY*SN*.46,7,30)):
        d=np.hypot(x/rx,y/ry); a=(np.degrees(np.arctan2(y/ry,x/rx))+180)/360*n; k=np.floor(a).astype(int)%n; tn=np.array([.0 if r.rand()<.09 else r.choice([.7,.85,1.]) for _ in range(n)])[k]; m=ok&(np.abs(d-1)*ry<t/2*(.62+.38*np.abs(y/ry)/np.maximum(d,.01)*0+.38))&(tn>0); g=m&((a%1)<.10); c=np.where((tn>.9)[...,None],np.array(TAN[3]),np.where((tn>.8)[...,None],np.array(mixc(TAN[2],TAN[3],.5)),np.array(TAN[2]))); o[m,:3]=c[m]; hi=m&~np.roll(m,1,0); o[hi,:3]=TAN[4]; lo=m&~np.roll(m,-1,0); o[lo,:3]=TAN[1]; o[g,:3]=TAN[1]
    for a in(0,90,180,270):
        for q in(.62,.70): px=CX*SN+math.cos(math.radians(a))*RX*SN*q; py=CY*SN+math.sin(math.radians(a))*RY*SN*q; rect(o,int(px-8),int(py-4),int(px+8),int(py+4),TAN[2]); rect(o,int(px-8),int(py-4),int(px+8),int(py-3),TAN[3]); rect(o,int(px),int(py-4),int(px+1),int(py+4),TAN[1])
def plan():
    s=Ash(61); s.pic.update(emblem=emblem(),tile=tile(),tile_b=tile(30,18),magmadoor=trim(magmadoor(66,112)),altar=altar(),**{f'low_{i}':low((3,4,5,6,7)[i],i+2) for i in range(5)},**{f'col_{i}':trim(RK.column((92,76,58,34)[i],i+4,i>1)) for i in range(4)},**{f'hot_{i}':trim(hotpillar((104,84,66,50,36)[i],(19,17,15,14,12)[i],i)) for i in range(5)})
    C=new(); ell(C,CX,410,470,320); stroke(C,[(120,830),(320,836),(520,850),(740,850),(930,850),(1100,850)],190); ell(C,150,824,150,110); stroke(C,[(300,820),(240,700),(230,540),(270,420),(360,310),(470,250),(600,250)],170); stroke(C,[(1200,360),(1330,300),(1450,250),(1530,210)],180); ell(C,1540,190,140,90); stroke(C,[(1200,760),(1300,800),(1420,850),(1420,1010)],250); stroke(C,[(700,900),(1000,900),(1400,900)],190)
    stroke(C,[(CX,640),(CX,860)],270); ell(C,700,760,130,100); CAVE=np.clip(C,0,1); ROCK_=1-CAVE
    LV=new(); ell(LV,CX,CY+22,RX+96,RY+84); stroke(LV,[(CX,-20),(CX,170)],92); LV[664:,:]=0; stroke(LV,[(700,600),(700,750)],110); stroke(LV,[(1180,600),(1180,750)],150); ell(LV,690,776,104,34); ell(LV,1190,800,130,56); stroke(LV,[(1220,810),(1300,880),(1260,950),(1150,1040)],80); stroke(LV,[(1260,830),(1400,870),(1500,1010)],70)
    ell(LV,CX,CY,RX+18,RY+14,0); poly(LV,[(CX-96,600),(CX+96,600),(CX+96,900),(CX-96,900)],0); poly(LV,[(520,262),(690,262),(740,372),(560,360)],0); poly(LV,[(1130,350),(1200,280),(1400,280),(1400,392),(1190,400)],0)
    solid=(ROCK_>0)&~((np.abs(np.arange(LV.shape[1])[None]-CX)<50)&(np.arange(LV.shape[0])[:,None]<200)); LV[solid]=0
    path=new(); P_=(([(110,830),(320,836),(520,846),(740,856),(930,850)],52),([(CX,850),(CX,740)],70),([(CX,700),(CX,620)],70),([(300,830),(240,790),(230,740)],46),([(230,690),(230,560),(270,430),(360,330),(480,290),(600,306),(690,350)],46),([(1190,360),(1330,316),(1450,260),(1540,220)],50))
    for p,w in P_: stroke(path,p,w)
    ell(path,CX,CY,RX,RY); ell(path,1540,210,80,34); ell(path,140,832,90,40)
    keep=CAVE.copy(); UP=poly(new(),[(0,0),(1800,0),(1800,694),(1100,694),(1080,690),(780,690),(760,694),(0,694)]); UP[CAVE==0]=0
    UP2=UP
    s.cave=C; s.hall=new(); s.terrain(LV,path,keep,[(UP2,2),(ROCK_,4)],falls=((2,CX,92),(1,700,690),(1,1180,690)),stairs=((1,CX,690,5),(1,232,690,3))); s.bad=s.verify(); rings(s); s.goals((140,832),[(CX,CY),(1540,210),(600,306)]); return s
FOES=(('ashbound',470,858,1),('spearman',250,570,0),('spearman',326,372,0),('ashbound',1420,306,1),('magma_ball',640,862,0),('magma_ball',250,470,0),('magma_ball',430,316,0))
def furnish(s):
    I=s.item; ov=dict(over=True); fire=lambda x,y:(I('altar',x,y,0,.5,True),s.light(x,y-36,46,(255,165,80),.6)); s.hero=(150,846)
    # daylight from the ruins at the way in
    s.light(50,820,110,(255,176,96),.42); s.light(CX,CY+10,250,(255,190,130),.32)
    I('magmadoor',1562,176,0,0,True,**ov); s.light(1562,110,74,(255,150,60),.62); fire(1470,206); fire(1652,206); fire(CX-78,668); fire(CX+78,668)
    I('gate_b',640,300,0,.3,True,**ov); I('gate_b',1230,318,0,.3,True,**ov); I('colonnade_b',330,232,0,.2,True,**ov); I('colonnade_b',1420,470,0,.2,True,**ov)
    for x in(CX-RX*.80,CX+RX*.80): s.flat('tile',x,CY)
    for y in(CY-RY*.80,CY+RY*.80): s.flat('tile_b',CX,y)
    hot=((0,520,400),(2,480,470),(1,530,590),(3,592,640),(4,632,664),(2,720,214),(3,1130,204),(1,1200,240),(0,1360,520),(2,1320,610),(3,1276,650),(1,1290,770),(2,1098,800),(4,1060,770),(3,176,600),(2,156,520),(3,400,790),(4,330,790),(4,420,930),(3,816,770),(2,1366,800),(0,1500,820),(3,1430,790),(4,560,770))
    for k,x,y in hot: I(f'hot_{k}',x,y,0,.3,True,**ov); s.light(x,y-s.get(f'hot_{k}').shape[0]/SN+8,22,(255,150,60),.34)
    for k,x,y in((3,560,916),(2,700,920),(1,250,906),(2,480,912),(2,800,916),(1,1040,900),(2,1390,356),(1,1480,322),(1,300,480),(2,420,350)): I(f'low_{k}',x,y,0,.2,True,**ov)
    for k,x,y,f in FOES: k in s.F and s.foe(k,x,y,f)
    if os.environ.get('BOSS') and os.path.exists('/home/claude/v/boss.pkl'): pass
    s.more(); q=new(); ell(q,CX,CY,RX,RY); s.noplants=cv2.resize(q[:int(Hh/SN)+1,:int(W/SN)+1],(W,Hh))>0; s.finish(5,0.,(0,0,16)); teeth(s,full(at(1-np.clip(s.cave,0,1)))==0) if 0 else None; dark(s); return s
def make(out='/home/claude/v/a4.png'): return furnish(plan()).show(out)
if __name__=='__main__': make()
