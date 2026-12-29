"""The first place of volcano level 3, only its beginning: you come out of the mountain. After the point on the world map that the owner sent (cave, lava down the slope, iron bridge, furnace)."""
import os; os.environ['PLACE']='70x42x1.9'
from design_ash3 import *; from design_ash4 import hotpillar; from design_ash5 import daymouth; from factory_kit import FAC; import damage_kit as DK
PLN.SST[:]=ramp('3c2d48','6a5674','907a94','b49eb2','dccbd4')
def mouthfire():
    o=daymouth(); m=(o[...,0]>150)&(o[...,2]<190)&(o[...,0].astype(int)-o[...,2]>30); return o
def plan():
    s=Ash(91); s.add({k:(lambda f=f:trim(f() if callable(f) else f)) for k,f in FAC.items()}); o=mouth_fire(); s.pic.update(mouth_=o,altar=altar(),**{f'low_{i}':low((3,4,5,6,7)[i],i+2) for i in range(5)},**{f'hot_{i}':trim(hotpillar((104,84,66,50,36)[i],(19,17,15,14,12)[i],i)) for i in range(5)})
    LV=new(); stroke(LV,[(560,-20),(560,300),(570,380),(620,450),(640,520),(640,640),(600,760)],74); stroke(LV,[(300,-20),(300,240)],54); stroke(LV,[(300,240),(300,330),(250,372)],54); ell(LV,226,376,96,26); stroke(LV,[(1076,-20),(1076,240),(1076,360),(1064,440),(1100,560),(1080,760)],62); stroke(LV,[(760,-20),(760,84),(800,130)],30) if 0 else None
    path=new(); P_=(([(870,360),(850,430),(780,500),(640,520),(480,510),(360,560),(200,590),(20,600)],50),([(850,430),(930,520),(960,640),(960,760)],44))
    for p,w in P_: stroke(path,p,w)
    ell(path,872,376,80,34); keep=new(); [stroke(keep,p,w+90) for p,w in P_]; [ell(keep,*a) for a in((870,390,190,80),(420,470,200,110),(240,600,240,90),(900,600,150,120))]
    T1=poly(new(),[(-20,-90),(1300,-90),(1300,250),(1040,250),(1020,262),(720,262),(700,250),(460,250),(440,236),(-20,236)])
    s.terrain(LV,path,keep,[(T1,5)],falls=((1,560,250),(1,300,236),(1,1076,250)),bridges=((640,520,3,'iron'),)); s.bad=s.verify(); return s
def mouth_fire():
    o=daymouth(); Y,X=grid(o); a=o[...,3]>0; cy=o.shape[0]-3; cx=o.shape[1]/2; q=a&(np.hypot((X-cx)/50.,(cy-Y)/73.)<1.02)&(Y<cy); z=np.hypot((X-cx)/50.,(cy-8-Y)/76.); inside_=q&((o[...,0]>140)|(o[...,0].astype(int)-o[...,2]>-30)&(np.hypot((X-cx)/50.,(cy-Y)/73.)<.96)); tone(o,inside_,np.clip(1.04-z,0,1),[H('4a1a30'),FIRE[0],FIRE[1],FIRE[2],FIRE[3],FIRE[4]],4,.14); return o
def furnish(s):
    I=s.item; ov=dict(over=True); s.hero=(872,404); I('mouth_',872,356,0,.2,True,**ov); s.light(872,310,90,(255,150,60),.6)
    I('smelter',176,470,0,.3,True,**ov); s.light(176,440,70,(255,150,70),.5); I('lamppost',420,480,0,.3); I('cratepile',300,484,0,.3); I('barrel',404,560) if 0 else None
    for k,x,y in((0,700,340),(2,1006,372),(3,1000,480),(1,500,330),(4,520,600),(3,720,620),(2,1130,560),(3,120,360),(4,420,360)): I(f'hot_{k}',x,y,0,.3,True,**ov); s.light(x,y-s.get(f'hot_{k}').shape[0]/SN+8,20,(255,150,60),.35)
    for k,x,y in((1,760,560),(2,560,590),(0,330,620),(3,860,680)): I(f'low_{k}',x,y,0,.2,True,**ov)
    DK.pics(s); None
    for x,y,i,k in((752,440,0,1),(470,600,1,0),(1000,560,1,2),(884,680,2,1),(330,660,3,2),(80,540,2,0),(620,640,4,1) if 0 else (700,660,3,0),(930,440,4,2),(400,500,4,0)): DK.drop_(s,x,y,i,k)
    DK.smoke(s,760,380,90,2); DK.smoke(s,470,560,70,3); DK.smoke(s,1000,520,70,4)
    s.finish(4,.16,(60,10,26)); s.top.append(lambda o:air(o)); return s
def air(o):
    Y,X=np.mgrid[0:Hh,0:W]; z=o[...,:3].astype(float); hot=(z[...,0]>205)&(z[...,0]-z[...,2]>95); k=np.where(hot,0,.20-.10*Y/Hh)[...,None]; z=z*np.where(hot,1,.84)[...,None]; z=z*(1-k)+np.array((190,50,46))*k; o[...,:3]=np.clip(z,0,255); r=rnd(8)
    for _ in range(300): x,y=r.randint(W-2),r.randint(Hh-2); o[y,x,:3]=(255,196,96) if r.rand()<.35 else (236,110,52) if r.rand()<.4 else (52,34,52)
def make(out='/home/claude/v/a6.png'): return furnish(plan()).show(out)
if __name__=='__main__': make()
