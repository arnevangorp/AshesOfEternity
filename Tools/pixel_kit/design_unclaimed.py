"""The small island between the ogre island and the land of the dead (easter egg mission): all the boats that nobody came to get have washed up here. Same pieces as the third island, but the colour has gone out of it."""
import os; os.environ['PLACE']='76x60x1.9'
import hollow_kit as HK; from hollow_kit import *
turn(GRASS,'201d36','2f2a4a','443c62','665c86','9084ac'); turn(LEAF,'241a3a','3a2a58','5a4480','8468ac','b8a0d8'); turn(WATER,'0a0c1e','10132c','181c40','3a3478','7466bc','d0c0f4'); turn(ROCK,'0e0c1c','191630','272244','3a345e','5a5284'); turn(DIRT,'353052','4c4670','665f8c','827aa8','a8a0c8'); SANDC[:]=[H(c) for c in('3e3858','585072','6e668a','8980a4','aaa2c0')]; AK.LIL[:]=ramp('3c3856','5c5678','7e789a','a8a2c0','d8d2e4')
A_=PLC._at; A_['land']=h2(TR.atlas(mossy(),.20,81,s_moss)); A_['path']=h2(TR.atlas(AK.road(),.22,11,s_road)); A_['water']=h2(TR.atlas(TR.water(),.18,51,s_shore)); A_['woods']=h2(TR.atlas(AK.basalt_tex(),.24,21,AK.s_black)); A_['cliff']=AK.basalt_face(); A_['sand']=h2(TR.atlas(sand(),.22,33,s_sand))
import design_hollow1 as D1; from design_hollow1 import Hollow,fogbank; import unclaimed_folk as UF, unclaimed_cut as U
from scipy import ndimage as ndi
BOATS=UF.boats()
def pool(w,h,seed=1,n=9):
    """black that lies on the ground and does not dry"""
    o=cv(w,h); Y,X=np.mgrid[0:h,0:w]; k=F.fbm(h,w,24,seed)*.6+F.fbm(h,w,9,seed+1)*.4; d=np.hypot((X-w/2)/(w/2-1),(Y-h/2)/(h/2-1))+(k-.5)*.75; o[d<.92]=(*H('5a3aa0'),255); o[d<.89]=(*H('1a1036'),255); o[d<.80]=(*H('08050f'),255); m=(d<.66)&(np.abs(np.sin(X*.10+Y*.22+k*9))>.985); o[m]=(*H('2a1a52'),255); return o
def plan():
    s=Hollow(77); land=new(); poly(land,[(236,470),(300,400),(330,320),(430,300),(470,230),(560,236),(610,180),(740,170),(850,196),(880,260),(980,280),(1040,350),(1010,420),(1090,470),(1110,560),(1040,600),(1050,680),(960,700),(900,770),(800,752),(740,800),(690,860),(600,856),(560,800),(450,810),(400,740),(300,730),(280,650),(190,610),(180,530)]); sea=1-(land>0).astype(np.uint8)
    path=new(); keep=new(); sand=new(); poly(path,[(410,470),(520,420),(640,408),(790,420),(880,470),(890,560),(800,620),(690,650),(560,640),(450,600),(400,540)]); ell(keep,640,520,300,175); stroke(path,[(640,620),(640,740),(640,800)],58); stroke(keep,[(640,640),(640,810)],150); stroke(path,[(640,420),(650,340),(690,270)],50); stroke(keep,[(640,420),(655,330),(700,262)],170); ell(path,700,268,96,34); ell(keep,700,262,170,60)
    for a in((640,770,180,50),(330,560,90,130),(960,560,90,130),(420,700,140,70),(860,690,140,70)): ell(sand,*a); ell(keep,*a)
    T1=poly(new(),[(356,-60),(1030,-60),(1030,330),(1000,345),(880,352),(720,356),(560,352),(420,346),(356,336)]); T1[land==0]=0
    s.sandm=sand; s.terrain(sea,path,keep,[(T1,4)],stairs=((1,652,338,4),),deep=2); s.bad=s.verify(); D1.deepen(s,None,sea,190.); s.sea_=sea; return s
def night(s,o,fogs):
    z=o[...,:3].astype(float); g=(z@np.array((.3,.59,.11)))[...,None]; z=(z*.72+g*.28)*np.array((.86,.82,.96))+np.array((6,4,18))*.4; o[...,:3]=np.clip(z,0,255).astype(np.uint8)
    for x,y,r,c,a in s.lights: F.halo(o,x,y,int(r*1.05),np.array(c,float),a*.62,5)
    z=o[...,:3].astype(float)
    for x,y,w,h,seed,a in fogs:
        f=fogbank(int(w*SN),int(h*SN),seed,a); x0,y0=int(x*SN),int(y*SN); H2,W2=f.shape; a0,a1,b0,b1=max(0,y0),min(Hh,y0+H2),max(0,x0),min(W,x0+W2)
        if a1>a0 and b1>b0: f=f[a0-y0:a1-y0,b0-x0:b1-x0][...,None]; z[a0:a1,b0:b1]=z[a0:a1,b0:b1]*(1-f)+np.array((112,100,160))*f
    o[...,:3]=np.clip(z,0,255).astype(np.uint8)
FLAT=((520,520,150,60,1),(790,560,120,46,2),(640,600,90,30,3),(420,470,80,34,4),(330,600,110,40,5),(930,480,90,36,6),(700,430,70,24,7))
WRECKS=((0,270,560,0),(2,356,640,1),(1,330,460,0),(3,410,740,0),(4,470,770,1),(1,930,640,1),(0,985,560,1),(3,1000,450,1),(2,900,720,0),(4,820,770,0),(3,860,420,0),(2,250,790,0),(1,1090,640,0),(4,1130,470,1),(3,190,520,0),(2,1060,780,1),(0,330,830,0),(1,980,860,0),(4,150,400,0),(2,1170,300,0),(3,820,900,1))
def furnish(s,monster=True,game=False):
    [s.pic.__setitem__(f'wreck_{i}',o) for i,o in enumerate(BOATS)]; [s.pic.__setitem__(f'pool_{q[4]}',pool(q[2],q[3],q[4])) for q in FLAT]
    I=s.item; ov=dict(over=True); s.hero=(640,740) if monster else (30,1000)
    for x,y,w,h,k in FLAT: I(f'pool_{k}',x,y+h/2/SN,0,0,False,**ov)
    I('pier_a',640,870,0,0,True,**ov) if 0 else None
    for k,x,y,f in WRECKS: I(f'wreck_{k}',x,y,f,.35,True,**ov)
    for i,(x,y) in enumerate(((470,300),(920,310),(250,470),(1010,640),(560,250))): I(f'gnarl_{(0,1,2,2,3)[i]}',x,y,i%2,.5,True,**ov)
    for i,(x,y) in enumerate(((120,620),(80,300),(1200,560),(1160,830),(560,930),(300,930),(740,960),(1060,180),(220,180))): I(f'stake_{i%4}',x,y,0,0,True,**ov)
    for k,x,y in((1,60,760),(0,1230,720),(2,120,120),(1,1000,90),(0,560,70),(2,1180,930)): I(f'cairn_{k}',x,y,0,0,True,**ov)
    monster and I(BOATS[4],704,880,1,0,True,name='yours',**ov); monster and s.light(664,862,30,(255,200,120),.5)
    game or I(UF.orla_lies(),706,276,0,.3,True,name='orla',**ov); s.light(706,262,64,(240,214,190),.22)
    st=UF.staff(); monster and I(st,520,560,0,.3,True,name='staff',**ov); monster and s.light(520,532,44,(150,80,250),.62)
    if monster: q=UF.crop(U.picture()); I(q[:,::-1],760,560,0,.2,True,name='unclaimed',**ov); s.light(684,452,40,(180,110,255),.6)
    for x,y in((300,540),(985,545),(330,815)): s.light(x,y,26,(150,120,200),.3)
    s.more(); s.finish(5,.10,(90,0,0)); s.top.append(lambda o:night(s,o,((-60,60,560,190,3,.55),(860,30,460,200,7,.60),(40,760,520,200,9,.62),(820,800,480,190,11,.60),(300,600,420,120,13,.30),(-80,420,300,160,5,.5),(1060,380,300,170,8,.5)))); s.folk=[]; return s
def make(out='/home/claude/v/uncl.png',monster=True): s=furnish(plan(),monster); s.show(out); s.folk=[('you',640,745,0)]; return s
if __name__=='__main__': s=make(); print(s.bad); a=Image.open('/home/claude/v/uncl.png').convert('RGB'); print(a.size); a.resize((a.width*3//4,a.height*3//4)).save('/tmp/k4/uncl_s.png')
