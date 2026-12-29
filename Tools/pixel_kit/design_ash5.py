"""Design of the volcano, level 2, place 3: the escape. Behind the door of the boss runs a cave out of the mountain. The mountain breaks open and the lava comes after you.
No streams and no special armor (owner): just run. The level ends in the daylight (the cave on the world map)."""
import os; os.environ['PLACE']='150x54x1.9'
from design_ash3 import *; from design_ash4 import hotpillar,low; from design_ashcave import dark
def new(): return np.zeros((1400,2700),np.uint8)
WAVE=470; NOWAVE=bool(os.environ.get('NOWAVE'))
def daymouth():
    """the hole in the mountain with the evening outside"""
    o=cv(170,140); Y,X=grid(o); r=rnd(3); cx,cy=85,134; d=np.hypot((X-cx)/72.,(Y-cy)/104.)+(ndi.zoom(r.rand(11,14),(13,13),order=1)[:140,:170]-.5)*.15; m=(d<1.02)&(Y<cy); L=.70-(X-cx)/170.-(d-.6)*.3+(clump(140,170,5,4)-.5)*.10; tone(o,m,np.clip(L,0,1),ROCK,3,.05)
    q=(d<.72)&(Y<cy); v=(cy-Y)/80.; tone(o,q,np.clip(v,0,1),[H('fff0b8'),H('ffd98a'),H('ffb868'),H('f08a5c'),H('b05a64')],4,.10)
    for h,c,sd,k in((34,'c8707a',1,.09),(22,'8a4a64',2,.13),(12,'5a3050',5,.2)): y_=cy-h-10*np.sin(np.arange(170)*k+sd)-6*np.sin(np.arange(170)*k*2.3+sd*2); mm=q&(Y>y_[None]); o[mm]=(*H(c),255)
    e=q&~ndi.binary_erosion(q|(Y>cy-4),np.ones((3,3)),iterations=2); o[e]=(*H('3a2038'),255); return trim(outline(o))
def plan():
    s=Ash(83); s.pic.update(magmadoor=trim(magmadoor(66,112)),daymouth=daymouth(),altar=altar(),fallen=fallen(),**{f'low_{i}':low((3,4,5,6,7)[i],i+2) for i in range(5)},**{f'col_{i}':trim(RK.column((92,76,58,34)[i],i+4,i>1)) for i in range(4)},**{f'hot_{i}':trim(hotpillar((104,84,66,50,36)[i],(19,17,15,14,12)[i],i)) for i in range(5)})
    MAIN=[(150,350),(300,420),(450,560),(600,680),(800,700),(960,640),(1050,500),(1120,360),(1280,300),(1460,310),(1580,420),(1650,580),(1780,680),(1960,690),(2110,600),(2200,470),(2320,400),(2400,390)]
    C=new(); stroke(C,MAIN,230); ell(C,170,340,150,120); ell(C,790,690,190,130); ell(C,1290,320,200,130); ell(C,1830,680,190,120); ell(C,2380,380,150,120); stroke(C,[(1050,520),(900,400),(760,380)],130); ell(C,740,380,110,84); stroke(C,[(1580,440),(1740,360),(1860,340)],130); ell(C,1870,340,110,80)
    CAVE=np.clip(C,0,1); ROCK_=1-CAVE; ch=np.zeros_like(C)
    # the wave behind you
    LV=new(); w=stroke(new(),MAIN,300); ell(w,170,340,220,190); yy=np.arange(w.shape[0])[:,None]; w[np.arange(w.shape[1])[None]>WAVE+34*np.sin((yy-560)/46.)*np.clip((yy-430)/60.,0,1)+16*np.sin(yy/17.)+np.clip((yy-560)/3.,0,60)]=0; LV|=w
    LV[ROCK_>0]=0; NOWAVE and LV.fill(0)                                            # no other lava in here (owner): it only comes after you
    path=new(); [stroke(path,p,w_) for p,w_ in((MAIN,50),([(1050,520),(900,410),(760,384)],34),([(1580,430),(1740,364),(1860,344)],34))]; keep=CAVE.copy(); s.cave=C; s.hall=new()
    s.terrain(LV,path,keep,[(ROCK_,4)],falls=(),stairs=()); s.bad=s.verify(); return s
FOES=()                                                                                   # nobody is left in here: only you and the lava
def furnish(s):
    I=s.item; ov=dict(over=True); s.hero=(664,704)
    I('magmadoor',160,300,0,0,True,**ov); s.light(160,240,70,(255,150,60),.6)
    I('daymouth',2400,372,0,.2,True,**ov); s.light(2380,410,120,(255,190,120),.34)
    I('chest',740,410,0,.4,True); s.light(740,400,30,(255,210,110),.5); I('chest',1880,376,0,.4,True); s.light(1880,366,30,(255,210,110),.5)
    for k,x,y in((0,470,420),(2,330,520),(1,560,760),(3,620,600),(2,980,740),(4,940,700),(1,960,520),(3,1150,460),(2,1180,250),(1,1440,240),(4,1390,390),(3,1490,410),(2,1540,560),(1,1720,560),(3,1740,770),(2,2060,730),(4,2090,700),(1,2100,500),(3,2260,520),(2,2230,360)): I(f'hot_{k}',x,y,0,.3,True,**ov); s.light(x,y-s.get(f'hot_{k}').shape[0]/SN+8,24,(255,150,60),.4)
    for k,x,y in((1,720,770),(2,880,610),(0,1100,560),(3,1400,270),(1,1620,680),(2,1860,760),(0,2160,640),(1,2300,480)): I(f'low_{k}',x,y,0,.2,True,**ov)
    I('col_1',1200,410,**ov); I('fallen',830,650,**ov); I('low_3',1300,440,0,.2,True,**ov); I('hot_2',1270,240,0,.3,True,**ov); I('hot_1',1930,560,0,.3,True,**ov); I('low_2',1990,760,0,.2,True,**ov); I('fallen',1500,366,**ov); I('col_2',1700,640,**ov); I('gate_b',1056,470,0,.3,True,**ov) if 0 else None
    # rock that comes down: first the shadow, then the stone
    s.rocks_=[]
    for x,y,h in((760,690,60),(1080,420,44),(1450,330,70),(1660,610,52),(1860,700,66),(2170,540,48)): q=trim(basalt(30,22,int(x))); s.rocks_.append((lambda o,x=x,y=y,h=h,q=q:rockfall(o,x,y,h,q)))
    s.more(); s.finish(6,0.,(0,0,60)); dark(s); s.top+=s.rocks_; return s
def rockfall(o,x,y,h,q):
    X,Y=int(x*SN),int(y*SN); yy,xx=np.mgrid[Y-6:Y+7,X-14:X+15]; m=((xx-X)/13.)**2+((yy-Y)/5.)**2<1; t=o[Y-6:Y+7,X-14:X+15]; t[m,:3]=(t[m,:3]*.45).astype(np.uint8); paste(o,q,X-q.shape[1]//2,Y-h-q.shape[0]); 
    for k in range(3): xx_=X-6+k*6; o[Y-h-q.shape[0]-14-k%2*5:Y-h-q.shape[0]-2,xx_:xx_+1,:3]=np.array(ROCK[4],np.uint8)
def make(out='/home/claude/v/a5.png'): return furnish(plan()).show(out)
if __name__=='__main__': make()
