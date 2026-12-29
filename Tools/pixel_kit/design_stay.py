"""The Garden That Stayed: the hidden valley behind the water, with the broken house of the old Death. Quest The House of the Old Death."""
import os; os.environ['PLACE']='74x58x1.9'
import kit as K1
def turn(r,*h): r[:]=[K1.H(x) for x in h]
turn(K1.GRASS,'2c5452','3f7258','5c935f','8cb468','cbd584')
from plan import *; from cave_kit import *; from lily_kit import *; import stay_kit as SK; from stay_kit import *
def tintland():
    """the grass of this place is a little warmer and brighter than outside"""
    a=atlas_of('land').copy().astype(float); g=a[...,1]>a[...,0]+4; a[g,:3]=np.clip(a[g,:3]*np.array((1.10,1.10,.86))+np.array((8,10,0)),0,255); PLC._at['land']=a.astype(np.uint8)
import place as PLC
def plan():
    s=Plan(21); s.add(CAMP); s.add(CAVE); s.add(LILY); tintland()
    s.add(dict(house=SK.broken(),rosearch=rosearch(),bench2=bench2(),swing=swing(),blossom_a=retint(leaf(120,2),BLOOM),blossom_b=retint(leaf(104,4),BLOOM),wist=retint(leaf(118,3),WIST),well=well()))
    path=new(); keep=new(); water=new()
    IN=[(150,866),(180,800),(260,752),(360,716),(470,690),(560,640),(600,560),(620,470),(626,420)]; R=[(600,590),(720,600),(840,590),(930,560),(1010,520)]
    stroke(path,IN,40); stroke(path,R,30); ell(path,626,424,60,18)
    ell(keep,620,560,400,170); ell(keep,620,430,330,90); ell(keep,360,720,190,80); ell(keep,190,810,120,90); ell(keep,960,540,190,120); ell(keep,560,730,160,60)
    stroke(water,[(980,-20),(980,120),(980,300)],56); ell(water,960,350,118,46); stroke(water,[(940,360),(900,420),(840,500),(800,640),(770,740),(700,820),(690,1000)],46)
    TOP=poly(new(),[(-20,-20),(1300,-20),(1300,300),(1140,290),(1090,262),(860,262),(760,250),(560,252),(400,262),(300,300),(220,380),(120,470),(-20,520)])
    s.ground(path,water,keep,[(TOP,5)]); s.fall(980,262,0); s.hbridge(815,600,3,True); s.paint(greystone2(atlas_of('path')))
    s.put('house',626,410,0,0); s.block(626*SN-90,250*SN,626*SN+90,412*SN)
    s.P('vinecave',150,866,0,0,road=False); s.put('rosearch',300,752,0,.6); s.put('wist',352,470,0,.8); s.put('blossom_a',842,420,0,.8); s.put('blossom_b',246,610,0,.8); s.put('blossom_a',1090,640,1,.8); s.put('wist',1080,430,1,.8); s.put('blossom_b',560,235,1,0)
    s.src.append('assets/environment/field'); s.put('tomb_b',1010,496,0,.7); s.put('swing',398,470,0,.4); s.put('bench2',500,440,0,.7); s.put('well',800,482,0,.8) if 0 else s.put('well',430,560,0,.8)
    for n,x,y,f in(('column_c',470,480,0),('blocks_c',760,452,0),('wall_d',540,700,0),('column_b',880,540,0),('blocks_e',330,640,0),('wall_e',1010,600,0),('column_c',730,680,1)): s.put(n,x,y,f)
    for k,(x,y,w,h,p,d) in enumerate(((470,620,120,34,(BLOOM,ROSEC),1.),(720,520,110,40,(WIST,BLOOM),1.),(700,660,86,30,(ROSEC,BLOOM,LINEN),1.),(300,560,90,30,(WIST,LINEN),1.),(400,510,96,26,(BLOOM,LINEN),1.),(960,480,110,34,(WIST,WIST,LINEN),1.),(990,590,120,36,(ROSEC,BLOOM),1.),(250,700,80,30,(BLOOM,WIST),1.),(430,760,120,36,(WIST,ROSEC),1.),(600,740,120,30,(LINEN,BLOOM),1.),(520,540,80,26,(WIST,BLOOM),1.),(740,440,70,22,(ROSEC,WIST),1.),(230,820,70,30,(BLOOM,LINEN),1.),(880,640,70,40,(WIST,BLOOM),1.),(560,480,60,18,(ROSEC,LINEN),.8),(1080,540,60,40,(LINEN,WIST),1.))): s.pic[f'drift_{k}']=bed(int(w*1.25),int(h*1.3),list(p),k+3,d*1.7); s.flat(f'drift_{k}',x,y)
    for k,(x,y,w,h) in enumerate(((700,462,60,12),(545,452,34,8),(910,440,70,14),(380,640,70,16),(1010,512,70,18),(1060,480,40,20),(960,470,40,20),(640,690,80,16))): s.pic[f'lil_{k}']=lilies(w,h,k+1); s.flat(f'lil_{k}',x,y)
    for x,y in((930,350),(990,360),(1010,340),(880,440),(800,680),(740,800)): s.dec.append((lilypad(),x*SN,y*SN))
    for l,k,g in(([(200,560),(230,680)],1,30),([(480,820),(640,800)],4,36),([(1140,470),(1150,640)],5,30),([(880,720),(1040,700)],6,36)): s.rocks(l,k,g,.3)
    for x,y,r,c,a in((626,560,170,(255,232,180),.20),(960,340,90,(170,220,255),.22),(352,420,60,(210,180,255),.12),(842,380,60,(255,190,210),.12),(1010,470,70,(255,255,240),.24)): s.light(x,y,r,c,a)
    s.hero=(560,560); s.report(); s.goals((150,840),[(626,424),(1010,520)])
    s.forest(s.walk|s.zones|s.pathf,s.wet|s.facef,.9,(27,17),.62); s.scatter(s.walk&~s.pathf&~s.zones,170,60)
    # some of the trees on the rim are in flower as well
    q=rnd(4); ids={id(s.pic[f'leaf_{i}']):i for i in range(1,5) if f'leaf_{i}' in s.pic}
    B_={i:retint(s.pic[f'leaf_{i}'],BLOOM if i%2 else WIST,[tuple(c) for c in LEAFY]) for i in ids.values()} if 0 else {}
    s.top.append(sun); return s
def lilypad(): o=cv(16,9); o[em_(o,8,5,7,3.6)]=(*H('6f9a5c'),255); o[em_(o,7,4,5,2)]=(*H('9cc070'),255); rect(o,8,4,10,5,WATER[1]); return o
def greystone2(im): o=im.copy().astype(int); m=(o[...,3]>0)&(o[...,0]>=o[...,1]-2); l=(o[...,:3]*[.3,.59,.11]).sum(2); i=np.round(np.clip((l-90)/130.,0,1)*4).astype(int); o[m,:3]=np.array(ST[1:],int)[i][m]; return o.astype(np.uint8)
def sun(o):
    """late sun from the upper left, in steps, and petals in the air"""
    h,w=o.shape[:2]; Y,X=np.mgrid[0:h,0:w]; z=o[...,:3].astype(float); B=F.bayer(h,w); k=np.zeros((h,w))
    for c,wd in((60,26),(150,44),(250,30),(360,52)): d=np.abs((X-Y*.62)-c); k+=np.clip(1-d/wd,0,1)
    k=np.floor(np.clip(k*np.clip(1-Y/h*.9,0,1)*4+B*.9,0,4))/4; z+=k[...,None]*np.array((44,34,8)); z=z*np.array((1.03,1.0,.97)); q=rnd(8)
    for _ in range(90): x,y=q.randint(4,w-6),q.randint(4,h-6); z[y:y+1,x:x+2]=BLOOM[q.randint(2,5)]
    o[...,:3]=np.clip(z,0,255).astype(np.uint8)
if __name__=='__main__': s=plan(); h=s.hero; s.hero=None; import copy; q=s.o.copy(); s.preview('/home/claude/v/stay_empty.png'); s.o=q; s.hero=h; s.preview('/home/claude/v/stay.png'); print(s.verify()); a=Image.open('/home/claude/v/stay.png'); print(a.size); a.resize((a.width*3//4,a.height*3//4)).save('/tmp/h/stay.png')
