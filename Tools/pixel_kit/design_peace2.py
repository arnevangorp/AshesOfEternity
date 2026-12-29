"""Volcano, level 3 "Peace", place 2: a straight road between still water, and on the left a cave with light in it (ConceptArt/Volcano_level7_peace_cave.png). Nobody fights here. Azrael waits in the cave."""
import os; os.environ['PLACE']='66x92x1.9'
from design_peace1 import *
CAVEC=(296,760); EX=(330,250)                                           # middle of the cave and how wide it is
def ring():
    """old rings in the floor, cracked in the middle, and the crack still glows"""
    o=cv(150,64); Y,X=grid(o); d=np.hypot((X-74.5)/74,(Y-31.5)/31); k=clump(64,150,4,3); c=TAN
    for a,b,t in((.90,1.,1),(.70,.76,1),(.46,.52,1)): m=(d<b)&(d>a)&(k>.12); o[m]=(*mixc(c[1],c[2],.5),255); o[m&(Y<31)]=(*c[2],255)
    p=[(40,34),(56,29),(68,35),(80,30),(96,36),(110,31)]; [line(o,a,b,H('8a2f2c'),3) for a,b in zip(p,p[1:])]; [line(o,a,b,H('ff9a3c'),1) for a,b in zip(p,p[1:])]; line(o,(68,35),(64,46),H('d9501f'),1); line(o,(80,30),(88,20),H('d9501f'),1); return o
def plan():
    s=Ash(131); s.add({k:(lambda f=f:trim(f() if callable(f) else f)) for k,f in FAC.items()}); a=trim(AK.lavagate()); s.pic.update(monolith=monolith(),monolith_b=monolith(False),ring=trim(ring()),emblem=emblem(),**{f'lily_{i}':lilies((5,3,7,4)[i],i+3) for i in range(4)},**{f'low_{i}':low((3,4,5,6,7)[i],i+2) for i in range(5)},**{f'col_{i}':trim(RK.column((92,76,58,34)[i],i+4,i>1)) for i in range(4)}); DK.pics(s)
    C=new(); cx,cy=CAVEC; ell(C,cx,cy,EX[0]-50,EX[1]-40); ell(C,cx-60,cy+60,220,170); stroke(C,[(480,790),(640,800)],110); s.cave=C.copy()
    SEA_=new(); ell(SEA_,1010,1240,120,150); ell(SEA_,980,1330,90,70); ell(SEA_,1000,640,110,200); ell(SEA_,1040,480,90,100); ell(SEA_,470,1300,150,80); ell(SEA_,380,1340,110,60); ell(SEA_,520,330,130,80); ell(SEA_,280,610,170,58)
    LV=new(); stroke(LV,[(1060,-20),(1060,180)],50); stroke(LV,[(60,-20),(60,300),(90,400)],44)
    path=new(); keep=new(); stroke(path,[(780,1600),(780,120)],56); stroke(keep,[(780,1600),(780,100)],190); stroke(path,[(780,800),(560,796),(430,800),(330,810)],44); ell(path,cx,cy+50,110,50); keep|=C
    for a in((780,130,150,70),(620,1180,140,80),(930,900,130,70),(600,520,150,80),(620,1440,120,60)): ell(keep,*a)
    T1=poly(new(),[(-20,-90),(1200,-90),(1200,330),(980,330),(960,316),(620,316),(600,330),(420,330),(-20,330)]) if 0 else poly(new(),[(-20,-90),(1200,-90),(1200,260),(960,260),(940,250),(640,250),(620,262),(-20,262)])
    s.terrain(LV,path,keep,[(T1,3)],falls=(),stairs=((1,780,256,3),),bridges=(),sea=SEA_,deep=3); s.bad=s.verify(); return s
def furnish(s):
    I=s.item; ov=dict(over=True); s.hero=(780,1480); cx,cy=CAVEC
    I('lavagate',780,96,0,.2,True,**ov); s.light(780,60,70,(255,190,110),.5); s.flat('ring',cx,cy+50)
    for x,y in((716,1330),(846,1130),(716,930),(846,700),(716,500)): I('monolith',x,y,0,.4,True); s.light(x,y-22,34,(90,230,220),.4)
    for n,x,y in(('gate_a',610,1190),('col_1',540,1200),('col_2',690,1180) if 0 else ('col_2',500,1196),('col_0',920,900),('col_2',960,908),('col_1',560,520),('col_3',620,540),('gate_b',900,350),('col_1',880,1420),('col_2',620,1450)): I(n,x,y,0,.3,True,**ov)
    for n,dx,dy in(('col_1',-206,-60),('col_0',-160,-76),('col_2',176,-70),('col_1',214,-46),('col_3',-240,60),('col_2',238,-10) if 0 else ('col_2',-250,20)): I(n,cx+dx,cy+dy,0,.3,True,**ov)
    for k,x,y in((0,730,1440),(1,840,1370),(2,700,1250),(3,860,1210),(0,680,1060),(2,850,1010),(1,676,1010),(3,840,840),(0,860,600),(2,700,620),(1,690,420),(3,850,420),(2,600,1230),(0,900,960),(1,640,470),(2,cx-150,cy+110),(0,cx-190,cy+40),(3,cx+130,cy+110),(1,cx+170,cy+30),(2,cx-40,cy+140),(0,cx+60,cy+150),(3,cx-120,cy-30),(1,cx+100,cy-36),(2,cx+30,cy-46)): I(f'lily_{k}',x,y,0,0,True)
    for x,y,i,k in((900,1030,3,1),(660,680,4,0),(930,1480,2,1)): DK.drop_(s,x,y,i,k)
    Y,X=np.mgrid[0:Hh,0:W]; s.noplants=(np.abs(X/SN-cx)<120)&(np.abs(Y/SN-cy+20)<95)                # nothing grows behind him
    s.more(); s.finish(4,.10,(70,24,40)); s.top.append(air); return s
def caveroof(s):
    """the mountain around the cave, cut open so that you can look inside: thick rock, black towards the inside, with teeth of stone hanging from the upper edge"""
    cx,cy=CAVEC; Y,X=np.mgrid[0:Hh,0:W]; x,y=X/SN,Y/SN; an=np.arctan2(y-cy,x-cx); n=(clump(Hh,W,21,16)-.5)*.16+(clump(Hh,W,22,5)-.5)*.05; d=np.hypot((x-cx)/(EX[0]-34),(y-cy)/(EX[1]-20)); q=d+n; gap=(x>cx+60)&(np.abs(y-798+(clump(Hh,W,23,8)-.5)*26)<52)
    r=rnd(31); G_=15; gy,gx=np.mgrid[0:Hh//G_+3,0:W//G_+3]; sx=gx*G_-G_+r.randint(0,G_,gx.shape)+(gy%2)*7; sy=gy*G_-G_+r.randint(0,G_-3,gx.shape); from scipy.spatial import cKDTree; dd,ii=cKDTree(np.c_[sx.ravel(),sy.ravel()*1.25]).query(np.c_[X.ravel(),Y.ravel()*1.25],k=2); cell=ii[:,0].reshape(Hh,W); near=(dd[:,1]-dd[:,0]).reshape(Hh,W)<1.7      # faceted lumps of rock
    qc=q.ravel()[np.clip(sy.ravel(),0,Hh-1)*W+np.clip(sx.ravel(),0,W-1)][cell]; m=(qc>1.02)&(qc<1.34)&~gap; o=np.zeros((Hh,W,4),np.uint8); t=np.clip((qc-1.0)/.34,0,1); var=r.rand(sx.size)[cell]; lum=.02+.74*t+(var-.5)*.30; pal=[H('0f0a17'),H('1a1324'),H('2a2036'),ROCK[1],ROCK[2],mixc(ROCK[2],ROCK[3],.6)]; k=np.clip((lum*6.6).astype(int),0,5)
    for i,c in enumerate(pal): o[m&(k==i)]=(*c,255)
    e=m&near; [o.__setitem__(e&(k==i),(*pal[max(0,i-1)],255)) for i in range(6)]; hi=m&~near&np.roll(near,1,0); [o.__setitem__(hi&(k==i),(*(pal+[ROCK[4]])[i+1],255)) for i in range(1,6)]
    top=m&~np.roll(m,1,0); o[top&(t>.5)]=(*ROCK[4],255); r=rnd(8); xx=int((cx-EX[0])*SN)
    while xx<(cx+EX[0]-30)*SN:                                             # teeth
        c=np.where(m[:,min(W-1,max(0,xx))]&(Y[:,0]<cy*SN))[0]
        if len(c) and 0<xx<W: y0=c[-1]; w_=r.randint(7,14); L_=r.randint(16,46) if r.rand()<.5 else r.randint(6,16); z=F.pm(W,Hh,[(xx-w_/2,y0-4),(xx+w_/2,y0-4),(xx+1,y0+L_)],False); o[z]=(*H('2a2036'),255); o[z&(X<xx-1)]=(*ROCK[1],255); o[z&(X>xx+w_*.2)]=(*H('1a1324'),255)
        xx+=r.randint(7,16)
    return o
def light_map(s):
    """outside it is evening; in the cave it is dark, and one beam of light falls through the roof on the ring"""
    cx,cy=CAVEC; Y,X=np.mgrid[0:Hh,0:W]; x,y=X/SN,Y/SN; d=np.hypot((x-cx)/EX[0],(y-cy)/EX[1]); inn=np.clip((1.12-d)/.20,0,1)*np.clip((560-x)/80.,0,1); beam=np.clip(1.25-np.hypot((x-cx)/150.,(y-cy-50)/84.),0,1); up=np.clip(1.3-np.abs(x-cx-(cy+50-y)*.12)/118.,0,1)*np.clip((y-(cy-175))/50.,0,1)*(y<cy+50); beam=np.maximum(beam,up*.78); dark=.38+.62*np.clip(beam*1.2,0,1); sea=cv2.GaussianBlur(s.sea.astype(np.float32),(0,0),10); dark=np.maximum(dark,.44+.08*sea); edge=np.clip((d-.96)/.24,0,1)*inn; L=1-inn*(1-dark); L=np.floor(L*18+F.bayer(Hh,W)*.6+.2)/18; L=np.clip(L,.10,1); w=inn*np.clip(beam,0,1)
    o=np.zeros((Hh,W,4),np.uint8); o[...,0]=np.clip(L*(1-.12*inn*(1-w))*255,0,255); o[...,1]=np.clip(L*(1-.10*inn*(1-w))*255,0,255); o[...,2]=np.clip(np.maximum(L,(L*.8+.18)*(inn>0))*255*(1-.12*w),0,255); o[...,3]=255; return o
def dark_(s): return lambda o:o.__setitem__((Ellipsis,slice(0,3)),(o[...,:3].astype(float)*light_map(s)[...,:3]/255.).astype(np.uint8))
def make(out='/home/claude/v/p2.png'): s=furnish(plan()); R=caveroof(s); s.top.append(lambda o:o.__setitem__(R[...,3]>0,R[R[...,3]>0])); s.top.append(dark_(s)); return s.show(out)
if __name__=='__main__': make()
