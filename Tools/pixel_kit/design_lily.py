"""Design of level 2, the secret place: the lily grave behind the golden door. Layout after ConceptArt/level_6_secret.png."""
from plan import *; from cave_kit import *; from lily_kit import *; from design_camp import tallgrass
def greystone(im):
    """the road, but of pale stone; the grass between the stones stays green"""
    o=im.copy().astype(int); m=(o[...,3]>0)&(o[...,0]>=o[...,1]-2); l=(o[...,:3]*[.3,.59,.11]).sum(2); v=np.clip((l-108)/(214-108),0,1); i=np.round(v*4).astype(int); o[m,:3]=np.array(ST[1:],int)[i][m]; return o.astype(np.uint8)
def plan():
    """the whole place, not painted yet. build_lily.py turns this into the level"""
    s=Plan(13); s.add(CAMP); s.add(CAVE); s.add(LILY)
    START=[(-20,920),(40,890),(110,864),(180,832),(262,800),(330,748),(400,700),(436,660),(436,520),(410,470)]; BR=[(262,800),(360,800),(460,772),(540,736),(600,720),(800,720),(870,712),(920,700)]
    N_=[(920,700),(920,560),(932,500),(914,440),(884,390),(866,340),(866,190),(846,150)]; E=[(920,700),(1020,712),(1130,704),(1240,690),(1330,664),(1400,630)]; AR=[(926,496),(1010,500),(1120,492),(1220,476),(1290,450),(1310,430),(1310,330)]; CH=[(1130,704),(1180,744),(1250,780),(1350,794),(1476,790)]
    path=new()
    for p,w in((START,46),(BR,46),(N_,44),(E,42),(AR,46),(CH,38)): stroke(path,p,w)
    for a in((404,462,120,62),(1400,622,44,18),(1476,788,84,24),(846,150,54,22)): ell(path,*a)
    water=new(); stroke(water,[(256,-20),(256,70),(256,170)],54); ell(water,300,190,90,30); stroke(water,[(752,-20),(752,120),(764,240),(752,330),(730,420),(738,480),(738,600)],56); ell(water,690,640,96,32); stroke(water,[(690,650),(690,790),(720,840),(820,890),(940,930),(1020,980)],64)
    LEFT=poly(new(),[(-20,-20),(752,-20),(764,240),(752,330),(732,420),(738,548),(620,548),(540,560),(300,548),(160,562),(60,548),(-20,548)]); BACK=poly(new(),[(-20,-20),(752,-20),(752,40),(640,48),(500,60),(400,88),(200,88),(100,72),(-20,60)])
    RIGHT=poly(new(),[(752,-20),(1720,-20),(1720,548),(1560,566),(1440,548),(1330,548),(1200,566),(1080,566),(1000,550),(738,548),(732,420),(752,330),(764,240)]); TOP=poly(new(),[(752,-20),(1720,-20),(1720,336),(1560,350),(1420,350),(1230,350),(1120,330),(1030,290),(980,240),(940,210),(768,206),(752,120)])
    keep=new(); [stroke(keep,p,w) for p,w in((START,100),(BR,104),(N_,96),(E,96),(AR,104),(CH,90))]
    for a in((390,420,270,130),(1342,230,360,130),(1342,110,350,80),(1480,740,150,80),(120,800,110,60),(340,740,90,60),(560,300,140,100),(1010,630,110,60),(1020,460,90,60),(900,170,70,60),(1400,440,200,60),(300,190,130,70),(560,640,90,50),(560,810,80,40),(1400,600,140,40),(300,620,160,30),(130,430,110,110)): ell(keep,*a)
    s.ground(path,water,keep,[(LEFT,4),(RIGHT,4),(BACK,3),(TOP,4)]); Vs=at(ell(new(),1342,216,300,112))
    s.fall(256,88,2); s.fall(738,548,0); a,b,j,k=s.falls[-1]; m=s.L[1][0]; m[max(0,j-3):j+1,a-3:b+4]=True; m[j+1:j+k+3,a-3:b+4]=False
    s.stair(436,556,0,3); s.stair(920,552,1,3); s.stair(866,206,3,3); s.stair(1310,350,3,4); s.hbridge(690,720,3,True); s.paint(greystone(atlas_of('path')))
    # the big round floor and the one who sleeps there
    fl=KK.arena(int(610*SN),int(236*SN)); s.flat(greystone2(fl),1342,216); s.put('knight',1342,196,0,.9); s.light(1342,114,150,(130,110,255),.30); s.put('swirls',1342,196,0,0,False,z=2)
    for n,x,y,f in(('arch_small',1068,186,0),('arch_big',1196,116,0),('arch_big',1500,116,0),('arch_small',1606,190,0),('signpillar_b',1130,142,0),('signpillar_b',1562,142,0),('pillar_d',1026,226,0),('pillar_d',1650,236,0)): s.P(n,x,y,f)
    for a in np.arange(20,164,9.5):
        x=1342+316*math.cos(math.radians(a)); y=212+118*math.sin(math.radians(a))
        if not 1240<x<1380: s.put(('blocks_c','blocks_a')[int(a*7)%2],x,y,0,.7)
    # the garden of the dead tree
    s.P('deadtree',300,396,0,.5); s.flat('lilydisc',404,462)
    for n,x,y,f in(('signpillar_a',130,410,0),('signpillar_a',640,470,0),('pillar_b',70,500,0),('arch_big',560,300,0),('arch_small',210,520,0),('pillar_d',470,290,0),('pillar_c',560,400,0),('column_a',560,500,0),('blocks_a',596,514,0),('blocks_c',194,424,0),('blocks_c',300,532,0),('blocks_a',500,350,0)): s.P(n,x,y,f)
    # road and bridge
    for n,x,y,f in(('arch_small',120,790,0),('column_a',60,800,0),('column_b',300,690,0),('blocks_c',340,680,0),('blocks_a',180,780,0),('arch_small',540,840,0),('column_a',596,836,0),('blocks_c',500,846,0),('arch_small',1010,460,0),('arch_small',1040,672,0),('column_a',1100,664,0),('column_a',800,118,0),('column_b',920,150,0),('blocks_a',1150,440,0),('column_a',1500,470,0),('column_b',1560,500,0),('blocks_c',1530,506,0)): s.P(n,x,y,f)
    s.P('vinecave',1400,622,0,0,road=False)
    # the chest
    s.P('shrine',1484,772,0,.8,road=False); s.put('arch_small',1482,718,0,0); s.P('column_a',1380,744); s.P('column_a',1580,744); s.P('column_b',1356,770); s.P('column_b',1612,776); s.pic['chest']=chest(); s.put('chest',1476,746,0,.0,z=40); s.light(1482,740,26,(255,210,110),.35)
    for l,k,g in(([(560,640),(580,670)],1,34),([(800,630),(810,670)],2,34),([(640,790),(650,870)],4,36),([(760,800),(860,850)],5,36),([(120,640),(240,644)],7,50),([(1190,650),(1290,640)],10,44),([(1530,640),(1640,650)],11,44),([(1180,820),(1300,850)],12,50),([(960,790),(1060,800)],13,50),([(680,300),(690,380)],14,40),([(1420,430),(1600,430)],16,60),([(400,190),(440,180)],17,40)): s.rocks(l,k,g,.3)
    # cold flames that call, white lilies
    for i,(x,y) in enumerate(((200,350),(390,340),(180,484),(590,384),(556,262),(486,690),(840,694),(972,672),(1386,592),(1414,600),(1160,520),(1262,430),(1366,430),(1398,46),(1262,60),(820,300))): s.pic[f'wisp_{i}']=wisp(i); s.put(f'wisp_{i}',x,y,0,0,False,z=8); s.light(x,y-12,20,(150,130,255),.55)
    for i,(x,y) in enumerate(((220,396),(376,392),(250,404),(60,440),(350,530),(530,410),(190,870),(370,770),(976,680),(1340,640),(1470,640),(1290,750),(1560,790),(1060,470),(1084,196),(1190,430),(1440,430),(1160,460),(1630,470),(1600,196),(990,530),(700,500))):
        if s.free(x*SN,y*SN,30): s.put(f'lilies_{"ab"[i%2]}',x,y,0,0,False)
    for x,y in((640,640),(720,652),(330,196),(270,204)): s.dec.append((lilypad(),x*SN,y*SN))
    for x,y,f in((404,706,0),(520,470,0),(930,470,0),(862,160,0),(1230,700,1)): s.actor('ogre_raider',x,y,0,f) if 0 else None
    s.hero=(84,876); s.report(); s.goals((20,900),[(404,462),(846,150),(1310,340),(1400,622),(1476,790)])
    s.forest(s.walk|s.zones|s.pathf|full(Vs),s.wet|s.facef,.9,(27,17),.42); s.scatter(s.walk&~s.pathf&~s.zones&~full(Vs),150,140); return s
def make(out='/home/claude/v/d3.png'): return plan().preview(out)
def greystone2(im): o=im.copy().astype(int); m=(o[...,3]>0)&(o[...,0]>=o[...,1]-2); l=(o[...,:3]*[.3,.59,.11]).sum(2); i=np.round(np.clip((l-90)/130.,0,1)*4).astype(int); o[m,:3]=np.array(ST[1:],int)[i][m]; return o.astype(np.uint8)
def lilypad(): o=cv(16,9); o[em_(o,8,5,7,3.6)]=(*H('6f9a5c'),255); o[em_(o,7,4,5,2)]=(*H('9cc070'),255); rect(o,8,4,10,5,WATER[1]); return o
if __name__=='__main__': make()
