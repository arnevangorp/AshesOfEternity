"""Third island, level 1, place 1: the shore, after ConceptArt/Undead_level1_shore_and_road.png (left). Coordinates are nearly those of his picture (0..1750).
You arrive here with the boat of Azrael. The ones who came before you live here."""
import os; os.environ.setdefault('PLACE','104x104x1.9')
from hollow_kit import *; import pickle
class Hollow(Ash):
    """a place on the third island"""
    def __init__(s,seed=1): super().__init__(seed); s.add({k:(lambda f=f:trim(f())) for k,f in HOL.items()}); s.sandm=None; s.deepsea=None
    def heat(s): s.glow_=np.zeros((Hh,W)); s.under=None
    def terrain(s,water,path,keep,terraces,falls=(),stairs=(),bridges=(),deep=2):
        """like on the volcano, but a beach goes into the water without a cliff"""
        s.ground(path,water,keep,[(np.ones_like(water),deep)]+terraces); chan=np.zeros_like(s.Vw)
        for lv,x,y in falls: s.fall(x,y,lv); a,b,j,k=s.falls[-1]; chan[max(0,j-5):j+k+6,a:b+1]=True
        g=~s.Vw; s.L[0][0][:]=g; high=np.zeros_like(g)
        for m,_ in s.L[1:]: high|=m
        soft=ndi.binary_dilation(at(s.sandm),K8,iterations=2) if s.sandm is not None else np.zeros_like(g)
        d3=(drop(g,deep,np.zeros_like(g))>0)&~chan&~high&~soft; tot=np.zeros_like(g)
        for m,k in s.L[1:]: tot|=(drop(m,k,np.zeros_like(m))>0)
        s.Vw&=~d3&~(tot&~chan); s.lava0=s.Vw.copy()
        for lv,x,y,w in stairs: s.stair(x,y,lv,w)
        for x,y,w,stone in bridges: s.hbridge(x,y,w,stone)
        s.seam=None; AP.TALL['k']=max(k for _,k in s.L); s.paint(); s.sea=np.zeros((Hh,W),bool); s.heat()
    def under_road(s):
        if s.sandm is not None: v=at(s.sandm)&~s.Vw&~s.face; s.tiles('sand',v,None,8)
    quest=()                                                                # lanterns that are out until you light them: they are things of their own in the game
    def lampost(s,x,y,flip=0):
        if (x,y) in s.quest: s.box.append((*s.rect(s.get('lamp'),x,y),'lamp')); return
        s.item('lamp_f' if flip else 'lamp',x,y,0,.5,True,over=True); s.light(x+(-9 if flip else 9),y-30,58,(90,240,215),.50); s.light(x+(-9 if flip else 9),y-6,40,(90,240,215),.28)
    def rocks_and_trees(s,seed=3,trees=.12,gap=(21,13),free=None):
        AK_=s.pic; keep=dict(AK_); q=rnd(seed)
        for i in range(4): AK_[f'pale_{i}']=s.get(f'gnarl_{i}'); AK_[f'red_{i}']=s.get(f'gnarl_{(i+1)%4}'); 
        for i in range(3): AK_[f'burnt_{i}']=s.get(f'gnarl_{i+1}')
        super().rocks_and_trees(seed,trees,gap,free)
    def mist(s,L): s.fogs=L
def fogbank(w,h,seed,a=.5):
    """a slow bank of mist in clean steps; in the game it moves"""
    n=F.fbm(h,w,34,seed)*.7+F.fbm(h,w,12,seed+4)*.3; Y,X=np.mgrid[0:h,0:w]; e=np.clip(1-np.abs(Y/h-.5)/.5,0,1)**.7*np.clip(np.minimum(X,w-1-X)/50.,0,1); v=np.clip((n-.48)*3.2,0,1)*e; return np.floor(v*4+F.bayer(h,w)*.9)/4*a
def night(s,o,fogs=()):
    """blue night over everything, darkness deep in the rock, light only where it comes from; mist last"""
    z=o[...,:3].astype(float); z=z*np.array((.84,.86,.97))+np.array((8,14,34))*.35; far=ndi.distance_transform_edt(~(s.walk|s.pathf|s.wet|s.facef|s.zones)); k=np.clip((far-20)/120.,0,.78); k=(np.floor(k*7+F.bayer(Hh,W)*.9)/7)[...,None]; z=z*(1-k)+np.array((15,18,44))*k; o[...,:3]=np.clip(z,0,255).astype(np.uint8)
    for x,y,r,c,a in s.lights: F.halo(o,x,y,int(r*1.05),np.array(c,float),a*.62,5)
    z=o[...,:3].astype(float)
    for x,y,w,h,seed,a in fogs:
        f=fogbank(int(w*SN),int(h*SN),seed,a); x0,y0=int(x*SN),int(y*SN); H2,W2=f.shape; a0,a1,b0,b1=max(0,y0),min(Hh,y0+H2),max(0,x0),min(W,x0+W2)
        if a1>a0 and b1>b0: f=f[a0-y0:a1-y0,b0-x0:b1-x0][...,None]; z[a0:a1,b0:b1]=z[a0:a1,b0:b1]*(1-f)+np.array((104,140,180))*f
    o[...,:3]=np.clip(z,0,255).astype(np.uint8)
def deepen(s,o0,sea,shore=150.):
    """the sea gets darker and deeper away from the land"""
    d=ndi.distance_transform_edt(s.wet); m=s.wet&full(at(sea)); k=np.clip((d-8)/shore,0,1); k=np.floor(k*5+F.bayer(Hh,W)*.9)/5; z=s.o[...,:3].astype(float); big=F.fbm(Hh,W,150,31)*.7+F.fbm(Hh,W,60,32)*.3; b=np.floor(np.clip((big-.38)*2.6,0,1)*4+F.bayer(Hh,W)*.9)/4; z=np.where(m[...,None],z*(1-.62)+(np.array((16,58,84))*(1-b[...,None])+np.array((30,134,140))*b[...,None])*.62,z); t=z*np.array((.46,.54,.70)); f=(k*.95)[...,None]; z=np.where(m[...,None],z*(1-f)+t*f,z); near=m&(d<26); q=(np.floor(np.clip(1-d/26.,0,1)*3+F.bayer(Hh,W)*.8)/3*.30)[...,None]; z=np.where(near[...,None],z*(1-q)+np.array((90,232,212))*q,z); s.o[...,:3]=np.clip(z,0,255).astype(np.uint8)
LAMPS=((740,560),(1300,470),(960,880),(1330,720),(1420,1190))
HOUSES=(('ruin_0',880,474,0),('ruin_5',620,462,0),('ruin_2',1470,606,0),('ruin_4',800,850,0),('ruin_6',1300,960,0),('ruin_3',1560,1170,0),('ruin_1',1590,960,1))
def plan():
    s=Hollow(141); HR=1751
    sea=new(); poly(sea,[(-30,-30),(760,-30),(640,60),(520,200),(420,300),(300,360),(190,420),(150,520),(120,600),(330,700),(430,760),(520,800),(620,860),(660,900),(600,940),(780,970),(860,1040),(800,1080),(780,1130),(840,1210),(960,1270),(1010,1320),(900,1380),(950,1420),(1180,1440),(1400,1330),(1420,1290),(1780,1240),(1780,1800),(-30,1800)])
    river=new(); stroke(river,[(520,470),(440,480),(360,500),(362,560),(362,700),(350,790)],62)
    path=new(); keep=new(); sand=new()
    R1=[(970,1290),(1040,1190),(1100,1080),(1130,980),(1070,890),(1100,800),(1105,730),(1130,640),(1070,560),(1110,480),(1190,440),(1196,350),(1220,250),(1230,150),(1230,60)]
    stroke(path,R1,70); stroke(keep,R1,170); stroke(path,[(1070,540),(940,506),(860,500),(760,510)],52); stroke(keep,[(980,510),(860,500),(640,520),(560,430)],150); stroke(path,[(1060,560),(1240,600),(1330,620)],44); stroke(keep,[(1060,560),(1240,600),(1360,620),(1560,640)],130)
    stroke(path,[(1100,1060),(1260,1130),(1420,1130)],44); stroke(keep,[(1100,1060),(1260,1140),(1460,1150),(1600,1190)],150); stroke(path,[(1080,850),(900,874),(780,880)],44); stroke(keep,[(1020,840),(860,870),(740,860),(620,800)],110); stroke(path,[(1060,900),(1180,960)],40); stroke(keep,[(1060,900),(1240,960)],110)
    ell(path,1230,235,170,62); ell(keep,1230,200,330,110); ell(path,1010,1270,90,40); ell(keep,1200,1120,240,110); ell(keep,420,400,150,70); stroke(path,[(760,510),(640,480),(540,420),(440,400)],40)
    for p_ in([(1380,622),(1470,628)],[(1190,956),(1300,980)],[(1420,1140),(1560,1188)],[(760,510),(640,480)],[(880,500),(880,486)],[(800,880),(812,858)]): stroke(path,p_,34); stroke(keep,p_,90)
    for a in((620,850,120,70),(780,900,170,70),(860,1100,120,60),(1000,1240,190,100),(1120,1340,160,70),(960,1170,120,80)): ell(sand,*a); ell(keep,*a)
    T1=poly(new(),[(120,-90),(1800,-90),(1800,760),(1500,770),(1260,740),(1200,720),(900,712),(700,690),(560,680),(470,700),(300,690),(180,560),(120,480)])
    T2=poly(new(),[(560,-90),(1800,-90),(1800,330),(1500,336),(1330,320),(1100,320),(960,300),(760,290),(700,240),(640,120)])
    s.terrain(sea|river,path,keep,[(T1,5),(T2,4)],falls=((1,360,650),),stairs=((1,1105,700,4),(2,1195,320,4)),deep=2) if 0 else None
    s.sandm=sand; s.terrain(np.maximum(sea,river),path,keep,[(T1,5),(T2,4)],falls=((1,362,640),),stairs=((1,1105,712,4),(2,1195,322,4)),deep=2); s.bad=s.verify(); deepen(s,None,sea); s.sea_=sea; return s
def furnish(s):
    I=s.item; ov=dict(over=True); s.hero=(980,1262)
    # the house in the water
    I('hut',330,1120,0,0,True,**ov); s.light(300,1020,80,(110,250,225),.7); s.light(330,1130,120,(60,200,200),.22); I('walkway',624,1136,0,0,True,**ov); s.lampost(500,1046); s.lampost(778,1090,1)
    I('pier_a',1250,1500,0,0,True,**ov); I('pier_b',1330,1556,0,0,True,**ov); I('pier_a',1520,1400,0,0,True,**ov); I('pier_c',1610,1440,0,0,True,**ov); I('spout',370,1470,0,0,True,**ov); s.light(370,1440,90,(90,250,225),.7)
    for i,(x,y) in enumerate(((120,1290),(180,1330),(470,1360),(520,1330),(830,1450),(870,1530),(940,1490),(1390,1640),(1430,1600),(1040,1610),(1080,1590),(1320,1680),(1720,1330),(620,1600),(520,1620),(640,1290),(600,1330),(260,1250))): I(f'stake_{i%4}',x,y,0,0,True,**ov)
    for k,x,y in((0,150,880),(1,90,1470),(2,200,1660),(1,420,1720),(2,1420,1720),(1,1640,1630),(0,760,1540),(2,1010,1460),(0,60,1180),(1,40,640),(2,690,1700),(0,1130,1700)): I(f'cairn_{k}',x,y,0,0,True,**ov)
    # the houses, from the picture
    for n,x,y,f in HOUSES: I(n,x,y,f,.3,True,**ov)
    for x,y,f in((1080,420,0),(740,560,0),(1300,470,0),(960,880,0),(1240,1180,1),(1330,720,0),(1420,1190,0)): s.lampost(x,y,f)
    I('colonnade',1290,1300,0,.3,True,**ov); I('gate_a',470,400,0,.3,True,**ov); I('pillar_a',560,380,0,.3,True,**ov); I('banner',1010,560,0,.3,True,**ov); I('banner',1450,1160,0,.3,True,**ov)
    for n,x,y in(('mono_1',800,190),('mono_3',870,205),('mono_1',930,235),('mono_2',1050,180),('mono_2',1380,190),('mono_5',1470,180),('mono_1',1560,260),('mono_3',1430,310),('mono_4',1010,150),('mono_4',1330,130),('mono_3',1620,190)):
        I(n,x,y,0,.4,True,**ov); pk=n in('mono_0','mono_1'); n not in('mono_3','mono_4') and s.light(x,y-46,36,(230,110,220) if pk else (90,240,220),.45)
    I('waygate',1230,190,0,.4,True,**ov); s.light(1230,120,110,(200,120,250),.6); s.lampost(1128,236,1); s.lampost(1336,236,0); I('banner',1160,330,0,.3,True,**ov) if 0 else None
    for i,(x,y) in enumerate(((370,420),(640,820),(1680,230),(1690,820),(1700,520),(250,470),(1240,640))): I(f'gnarl_{(0,1,0,2,3,2,2)[i]}',x,y,i%2,.5,True,**ov)
    for i,(x,y) in enumerate(((760,190),(720,570),(1290,660),(1020,960),(690,860),(1700,1200),(1230,520),(960,600),(1560,420),(1400,840),(1640,620),(1180,1000),(480,520),(1450,1320))): I(f'lilac_{i%3}',x,y,0,.5,True,**ov)
    for i,(x,y) in enumerate(((820,480),(690,480),(1000,460),(1360,540),(1190,800),(900,930),(1190,1060),(1360,1180),(560,440),(1110,250),(1380,250),(960,650),(1240,790),(1500,1050),(1040,640),(700,640))): I(f'glow_{i%4}',x,y,0,0,True,**ov); s.light(x,y-3,18,(120,240,215),.3)
    I('barrel',930,890,0,.5,True,**ov); I('barrel',905,884,0,.5,True,**ov); I('block_0',1210,640,0,.3,True,**ov); I('block_1',1270,560,0,.3,True,**ov); I('block_3',900,1040,0,.3,True,**ov); I('block_2',930,1070,0,.3,True,**ov); I('wallruin',1420,870,0,.3,True,**ov); I('wallruin',1140,1240,0,.3,True,**ov); I('pillar_b',1000,1060,0,.3,True,**ov); I('pillar_b',1180,880,0,.3,True,**ov)
    crowd(s)
    s.more(); s.finish(5,.16,(120,0,0)); s.top.append(lambda o:night(s,o,((60,120,620,200,3,.40),(1330,300,460,220,7,.55),(1200,690,560,200,9,.55),(1380,1240,420,220,11,.36),(-60,330,360,160,13,.36)))); return s
PEOPLE=('fisher','echo','keeper','false','sitter')
def crowd(s,L=(('fisher',560,1086,0),('echo',930,530,0),('keeper',1190,1040,0),('false',1160,430,1),('sitter',730,890,0),('ghoul',880,960,1),('ghoul',1010,850,0),('ghoul',1290,690,1),('wisp',1190,610,0),('wisp',790,540,0),('ghoul',1330,1130,1),('wisp',1480,1140,0),('guard',1230,280,0),('ghoul',1370,1250,0))):
    """the older ones of you, and what they cannot get rid of. The people are in the fine pixels of the player, they are put in at the end (people)"""
    f='/home/claude/v/hollow_folk.pkl'; s.folk=[]
    if not os.path.exists(f): return
    s.D=pickle.load(open(f,'rb'))
    for k,x,y,fl in L:
        if k in PEOPLE or k in('you','cloak'): s.folk.append((k,x,y,fl))
        else: s.item(s.D[k],x,y,fl,.6,True,over=True,name=k)
def people(s,out):
    im=np.array(Image.open(out).convert('RGB'))
    for k,x,y,fl in s.folk:
        o=s.D[k]; o=o[:,::-1] if fl else o; h,w=o.shape[:2]; X,Y=int(x*S),int(y*S); yy,xx=np.mgrid[Y-6:Y+7,X-17:X+18]; m=((xx-X)/17.)**2+((yy-Y)/6.)**2<1; im[Y-6:Y+7,X-17:X+18][m]=(im[Y-6:Y+7,X-17:X+18][m]*.68).astype(np.uint8); z=im[Y-h+2:Y+2,X-w//2:X-w//2+w]; a=o[...,3]>0; z[a]=np.clip(o[a][:,:3]*np.array((.90,.93,1.0)),0,255).astype(np.uint8)
    Image.fromarray(im).save(out)
def hut_door(p):
    """where the door of the house in the water is, in the units of the plan"""
    o=p.get('hut'); return 330+(88-o.shape[1]/2)/SN
def make(out='/home/claude/v/h1.png'): s=furnish(plan()); s.show(out); people(s,out); return s
if __name__=='__main__': make(); a=Image.open('/home/claude/v/h1.png').convert('RGB'); print(a.size); a.resize((1664,1664)).save('/tmp/k4/h1s.png')
