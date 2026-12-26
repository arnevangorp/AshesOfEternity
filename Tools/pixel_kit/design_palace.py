"""Design of level 4, place 2: inside the palace of King Gorath. Layout after ConceptArt/level_9_palace_inside.png.
Bottom hall - inner gate - corridors around the barracks - feast hall, stores, forge, armoury - the great stairs - the throne hall."""
from castle import *; from palace_kit import *
STAIR=(1394,1500,446,624)          # great stairs: x0, x1, top, bottom
CELLS=((236,'Cell1'),(316,'Cell2'),(396,'Cell3'))
WINCH=((700,452,'WinchBeds'),(1144,484,'WinchForge'),(968,146,'WinchFeast'))
SEA=(1612,178); THRONE=(1442,226); KINGFOOT=(1442,236)
def rooms(s):
    s.box(34,794,800,852,60,6); s.box(470,640,580,690,40); s.way(488,690,562,800)
    s.box(60,612,800,676); s.box(60,330,126,676,61); s.box(60,330,850,374,61); s.box(796,340,852,676)
    s.box(166,436,756,548,48,10); s.way(120,496,170,540); s.way(750,496,800,540)                       # barracks
    s.box(196,126,470,238,54,10); s.box(66,190,150,336,60,8); s.way(140,196,200,238)                  # stores
    s.box(502,120,568,336,60); s.box(606,126,1030,262,78,10); s.way(560,196,612,240); s.way(1024,196,1060,240)  # feast hall
    s.box(1054,140,1106,396,60); s.box(790,338,1106,396,58)
    s.box(884,468,1186,560,52,10); s.way(848,506,890,550)                                                # forge
    s.box(796,624,1664,676); s.box(1216,612,1664,676,150); s.way(STAIR[0],STAIR[2]-4,STAIR[1],STAIR[3]+4)
    s.box(856,742,1192,850,50,10); s.way(1004,670,1048,746); s.box(1256,742,1604,850,50,10); s.way(1186,790,1262,834); s.way(1420,670,1464,746)   # armoury and cellar
    s.room([(1190,172),(1690,172),(1728,214),(1728,392),(1690,432),(1640,446),(1246,446),(1194,432),(1156,392),(1156,214)],112)   # throne hall
def plan():
    s=Castle(23); s.add(CAMP); s.add(CAVE); s.add(FORT); s.add(PAL); rooms(s); s.build()
    wall=[]; O=lambda n,x,y,dy=0: wall.append((n,x,y,dy))
    def torch(x,y,r=74,a=.85): s.rec.append(('torchw',x*SN,(y-14)*SN)); s.props.append((y*SN,x*SN,(y-14)*SN,KK.walltorch(1),0)); s.lamp(x,y-16,r,a)
    def bowl(x,y,r=86): s.P('firebowl',x,y,0,.7); s.lamp(x,y-22,r,.95,(255,166,84))
    def win(x,y,big=False): O('bigwindow' if big else 'litwindow',x,y,-14 if not big else -22); s.lamp(x,y-24,44 if not big else 60,.55,(255,196,120))
    # ---- bottom hall with the inner gate
    s.rug([(60,824),(420,824)],30); s.rug([(620,824),(770,824)],30)
    
    for x in(100,196): win(x,794)
    O('smalldoor',148,794); O('smalldoor',736,794); [O('pilaster',x,794) for x in(60,256,330,420,632,690,786)]; [O('wallbanner_s',x,794,-6) for x in(292,376,660)]
    for x in(122,174,310): torch(x,794)
    torch(710,794); [s.P(n,x,814,0,.6) for x,n in((436,'stoneogre_a'),(616,'stoneogre_b'))]; bowl(470,816); bowl(582,816)
    # ---- ring around the barracks
    s.rug([(92,646),(824,646)],30,([(92,646),(92,352),(824,352)],30),([(824,352),(824,646)],30),([(824,648),(1640,648)],34),([(1080,366),(1080,180)],28),([(824,366),(1080,366)],28),([(535,352),(535,140)],28),([(526,646),(526,850)],40))
    O('smalldoor',250,612); O('smalldoor',650,612); [win(x,612) for x in(330,480)]; [O('pilaster',x,612) for x in(166,290,390,440,540,600,700,754)]
    for x in(210,290,415,570,690): torch(x,612)
    for x,n in CELLS: s.put('cell_back',x,331,0,0); s.put('cell_bars',x,332,0,0)
    for x in(196,276,356,436): torch(x,330,66)
    O('pilaster',480,330); O('smalldoor',462,330) if 0 else None; [torch(x,338) for x in(640,776,930,1034)]; [O('pilaster',x,330 if x<790 else 338) for x in(612,670,740,812,870,960,1006)]; win(706,330); win(586,330) if 0 else None; win(900,338); win(980,338); O('wallbanner_s',841,338,-6); O('smalldoor',535,120); torch(512,120,60); torch(558,120,60); O('smalldoor',1080,140); torch(1059,140,60); torch(1101,140,60)
    [O('pilaster',x,624) for x in(870,960,1050,1140,1200)]; [torch(x,624) for x in(915,1005,1170)]; win(1095,624)
    # ---- barracks
    for i,x in enumerate((206,290,374,458,542,626)): s.P(('bunk_a','bunk_b','bunk_c')[i%3],x,474,0,.5)
    for i,x in enumerate((230,330,560,660)): s.P(('bunk_c','bunk_a','bunk_b','bunk_a')[i],x,546,0,.5)
    for x in(248,332,416,500,584,668): torch(x,436,64,.75)
    for n,x,y in(('eattable',444,538),('crate',188,532),('barrel',736,476),('crate',280,544),('sack_a',500,540)): s.P(n,x,y,0,.7)
    # ---- stores
    for n,x,y in(('shelf_a',232,136),('shelf_b',296,136),('shelf_c',366,136),('cratepile_a',436,146),('cratepile_b',226,232),('cratepile_a',300,234),('sack_a',340,232),('sack_b',356,234),('barrel',452,196),('barrel',452,214),('crate',446,234),('cratepile_b',100,206),('barrel',82,240),('barrel',136,214) if 0 else ('sack_b',84,264),('crate',80,290)): s.P(n,x,y,0,.7)
    for x in(264,330,404): torch(x,126,70)
    torch(134,190,60)
    # ---- feast hall
    [O('pilaster',x,126,0) for x in(620,700,756,868,924,1016)]; [win(x,126,True) for x in(660,968-8)] ; [O('wallbanner',x,126,-4) for x in(728,896)]; [torch(x,126,80) for x in(784,842)]
    s.rug([(672,196),(954,196)],96); s.P('feasttable',812,206,0,.4); s.P('bench_long',772,226,0,.6); s.P('bench_long',852,226,0,.6); s.lamp(812,180,110,.9); s.P('eattable',648,146,0,.6); s.P('barrel',628,250); s.P('cratepile_b',1000,254)
    s.rec.append(('hang','chandelier',812*SN,250*SN,150*SN)); s.props.append((250*SN,812*SN,150*SN,s.get('chandelier'),0))
    # ---- forge
    s.P('forge',1060,492,0,.5); s.lamp(1060,480,120,1.,(255,140,70)); s.P('anvil',1010,512); s.P('weaponrack',926,482,0,.6); s.P('smithtable',1000,552,0,.6) if 0 else None; s.P('smithtable',930,552,0,.6); s.P('barrel',1100,488); s.P('crate',1170,548); s.P('cratepile_a',1130,554); torch(976,468,60); torch(1112,468,60) if 0 else None
    # ---- armoury and cellar
    for n,x,y in(('spears',886,754),('armorrow',958,756),('spears',1084,754),('spears',1130,754),('smithtable',900,840),('smithtable',1120,838),('cratepile_b',1170,770)): s.P(n,x,y,0,.6)
    for x in(920,1000,1052,1108): torch(x,742,66)
    for n,x,y in(('shelf_b',1292,754),('shelf_a',1356,754),('barrel',1396,758),('sack_a',1408,770),('shelf_c',1512,754),('cratepile_a',1570,766),('cratepile_b',1572,812),('cratepile_a',1566,846),('sack_b',1284,840),('sack_a',1300,844),('cratepile_b',1340,846),('barrel',1480,756)): s.P(n,x,y,0,.7)
    for x in(1324,1416,1468,1546): torch(x,742,66)
    # ---- the wall of the great stairs
    O('greatstairs',1447,624); O('cheek',STAIR[0]-4,624); O('cheek',STAIR[1]+4,624)
    for x in(1240,1330,1564,1650): O('pilaster_l',x,612,0)
    for x in(1285,1607): O('wallbanner',x,612,-44); O('litwindow',x,612,-10); s.lamp(x,590,50,.6,(255,196,120))
    for x in(1355,1540): win(x,612,True)
    for x in(1262,1308,1584,1630): torch(x,612,80)
    for x in(1374,1520): s.P('stairpost',x,636,0,.5); s.lamp(x,610,60,.5)
    for x in(1374,1520): s.put('stairpost',x,452,0,.4)
    # ---- throne hall
    s.dec.append((s.get('ringfloor'),1442*SN-150,338*SN-95)); s.ring=(1442*SN-150,338*SN-95)
    s.rug([(1447,440),(1447,420)],32); s.rug([(1442,250),(1442,236)],32)
    for x in(1206,1300,1362,1522): O('pilaster_l',x,172,0)
    for x in(1253,1334): O('wallbanner',x,172,-22)
    
    for x in(1226,1282,1376,1510,1542): torch(x,172,90)
    O('seagate_0',*SEA[:1],172,4)
    for x in(1206,1300,1562,1668): s.put('goldcolumn',x,196,0,.6)
    s.P('bigthrone',*THRONE,0,.2)
    for x,y in((1340,232),(1544,232),(1180,300),(1704,300),(1200,420),(1684,420),(1344,428),(1550,428)): bowl(x,y,104)
    s.put('greatgate_0',525,796,0,0) ; s.walls_=wall; pt=s._tops
    def with_walls():
        for n,x,y,dy in wall: p=s.get(n); X,Y=int(round(x*SN-p.shape[1]/2)),int(round(y*SN+dy-p.shape[0]+(1 if dy==0 else 0))); paste(s.o,p,X,Y)
        for p,x,y in s.dec: paste(s.o,p,int(round(x)),int(round(y)))
        pt()
    s._tops=with_walls; s.dec_=s.dec; s.paint(); s.dec=[]
    for k,x,y,f in((('king',*KINGFOOT,0)),('ogre_palace',360,818,0),('ogre_palace',690,816,1),('ogre_raider',400,520,0),('ogre_raider',700,520,1),('ogre_brute',980,232,1),('ogre_raider',700,240,0),('ogre_palace',1090,300,0),('ogre_raider',420,190,0),('ogre_brute',980,540,0),('ogre_raider',330,360,0),('ogre_palace',1240,650,0),('ogre_raider',1060,800,0),('ogre_raider',1430,810,0),('ogre_palace',1560,650,1),('ogre_raider',100,480,0)): s.actor(k,x,y,0,f,'sit_down' if k=='king' else 'idle_down')
    for x,y,n in WINCH: s.put('winch',x,y,0,.5)
    s.hero=(60,826); return s
