"""The island after the eruption: the burnt village with one house destroyed, and rocks everywhere."""
import sys
import design_ash1 as D1; from ash_place import *; import damage_kit as DK
D1.DOORS['wreck']=(-2,0); D1.HOUSES=tuple(('wreck',x+20,y+4) if (x,y)==(1330,470) else (n,x,y) for n,x,y in D1.HOUSES)
ROCKS=((1110,606,0,1),(560,846,0,1),(1280,560,1,2),(790,640,2,0),(1846,372,1,2),(380,190,1,0),(740,420,2,1),(1140,700,3,2) if 0 else (1200,560,4,2),(330,880,2,2),(1060,874,3,0),(1660,340,2,1) if 0 else (1570,352,3,1),(130,740,3,1),(700,590,3,2),(560,450,4,0),(1540,846,0,2),(1890,720,1,1) if 0 else (1810,660,3,2),(420,560,4,2),(1010,470,4,0),(300,300,3,0) if 0 else (540,300,3,0),(1700,800,3,1) if 0 else (1520,740,4,1),(860,870,4,2))
def make(out='/home/claude/v/a1b.png'):
    s=D1.plan(); DK.pics(s)
    def more():
        for x,y,i,k in ROCKS: DK.drop_(s,x,y,i,k)
        s.light(1336,440,70,(255,150,70),.55); [DK.smoke(s,x,y,h,q) for x,y,h,q in((1336,420,150,1),(1110,540,90,2),(1846,340,80,3),(560,790,80,4),(1540,780,70,5))]
    s.more=more; D1.furnish(s); s.top.append(air); return s.show(out)
def air(o):
    Y,X=np.mgrid[0:Hh,0:W]; z=o[...,:3].astype(float); hot=(z[...,0]>205)&(z[...,0]-z[...,2]>95); k=np.where(hot,0,.13-.06*Y/Hh)[...,None]; z=z*np.where(hot,1,.90)[...,None]; z=z*(1-k)+np.array((190,60,50))*k; o[...,:3]=np.clip(z,0,255); r=rnd(8)
    for _ in range(520): x,y=r.randint(W-2),r.randint(Hh-2); o[y,x,:3]=(255,196,96) if r.rand()<.3 else (236,110,52) if r.rand()<.3 else (70,50,74)
if __name__=='__main__': make()
