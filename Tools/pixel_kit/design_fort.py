"""Design of level 3, place 2: the horned fortress. Layout after ConceptArt/level_8_fortress.png."""
from plan import *; from fort_kit import *; from design_camp import tallgrass
HIDE=((300,820,3),(1150,820,3),(1540,820,3),(1440,560,2),(420,130,2),(560,250,2),(960,640,2))
CELLS=((352,'Cell1'),(442,'Cell2'),(532,'Cell3'),(622,'Cell4'))
WALL=('wall','floor'); CST=[BL[0],BL[1],BL[2],BL[4],BL[5]]; CHK=[BL[0],BL[1],BL[2],BL[3],BL[5]]
def plan():
    """the whole place, not painted yet. build_fort.py turns this into the level"""
    s=Plan(23); s.add(CAMP); s.add(CAVE); s.add(LILY); s.add(FIELD); s.add(FORT)
    ROAD=[(-20,900),(40,894),(118,892),(240,888),(360,884),(480,880),(605,876),(800,880),(1000,888),(1200,884),(1330,872),(1430,830),(1480,770),(1480,700),(1500,640),(1560,610)]
    path=new(); [stroke(path,p,w) for p,w in((ROAD,48),([(605,890),(605,820),(605,740)],60),([(1480,700),(1440,670),(1410,650)],42))]; ell(path,605,868,150,30); ell(path,1580,606,60,22)
    yard=new(); [stroke(yard,p,w) for p,w in(([(605,790),(605,700),(560,640),(420,610),(330,590),(330,560)],64),([(605,700),(760,660),(900,650),(1060,640),(1060,600)],64),([(1060,640),(1200,620)],56))]; ell(yard,1080,672,150,46); ell(yard,420,640,190,46)
    water=new(); stroke(water,[(70,-20),(70,60),(70,200)],54); ell(water,70,250,50,34); stroke(water,[(70,230),(62,340),(76,460),(60,580),(74,690),(100,780),(116,840),(118,900),(118,980)],50)
    HW=poly(new(),[(-20,-20),(180,-20),(180,132),(-20,132)]); RING=poly(new(),[(168,470),(202,470),(202,732),(556,732),(556,762),(168,762)]); poly(RING,[(654,732),(1300,732),(1300,500),(1334,500),(1334,762),(654,762)])
    T2=poly(new(),[(118,320),(1364,320),(1364,520),(880,520),(880,482),(118,482)]); T3=poly(new(),[(196,84),(1010,84),(1010,272),(196,272)]); T4=poly(new(),[(1010,60),(1690,60),(1690,342),(1010,342)])
    keep=new(); [stroke(keep,p,w) for p,w in((ROAD,110),([(605,890),(605,820),(605,740)],90),([(1480,700),(1440,670),(1410,650)],100))]
    poly(keep,[(200,545),(1300,545),(1300,734),(200,734)]); poly(keep,[(150,345),(1340,345),(1340,512),(150,512)]); poly(keep,[(226,110),(990,110),(990,264),(226,264)]); poly(keep,[(1040,94),(1640,94),(1640,334),(1040,334)])
    for a in((605,880,200,50),(1580,600,90,60),(330,860,120,44),(1160,850,130,40),(1530,790,120,60),(1450,590,90,50)): ell(keep,*a)
    ell(keep,20,890,60,44)
    for x,y,w in HIDE: y>780 and ell(keep,x+w*13-6,y,w*13+34,38)
    s.ground(path,water,keep,[(HW,4),(RING,4,WALL),(T2,4,WALL),(T3,4,WALL),(T4,5,WALL)]); s.Ve=at(yard)
    castle=poly(new(),[(110,60),(1010,60),(1010,20),(1690,20),(1690,430),(1364,430),(1364,620),(1340,620),(1340,834),(160,834),(160,560),(110,560)]); s.nowood=at(castle); s.noforest|=full(s.nowood)
    s.fall(70,140,0); s.stair(330,482,2,3,2,3,CST,CHK); s.stair(1060,520,2,3,2,3,CST,CHK); s.stair(250,272,3,3,2,2,CST,CHK); s.stair(860,272,3,3,2,2,CST,CHK); s.stair(1290,342,4,4,2,2,CST,CHK); s.hbridge(118,892,3,True)
    A=TR.atlas(earth(),.26,81,s_earth)[::2,::2]; lawn=np.zeros_like(s.Vw); G3=new(); ell(G3,470,186,226,72); lawn=at(G3)
    def under(): t=s.top_; e=s.Ve&~s.Vw&~s.face&(t==0); s.lawn=lawn&(t==4)&~s.pass_; s.floors_=[('Earth','earth',e),('Lawn','land',s.lawn)]; s.tiles('earth',e,None,8,A); s.tiles('land',s.lawn)
    s.under_road=under; gar=new(); stroke(gar,[(250,250),(330,232),(400,200),(470,240),(560,220),(640,200),(720,220),(860,232),(860,262)],34); ell(gar,470,204,92,40); G4=at(gar)&(s.L[3][0]); F_=s.L[2][0]|s.L[4][0]|(s.L[3][0]&~G4); s.floorway=F_&s.Vk; s.Vp&=~F_; s.Vp|=G4&~s.pass_
    s.paint(); s.bad=s.verify(); s.Ve=s.Ve|((s.top_>=3)&s.Vk)
    # ---- outside: river, gate, statues
    s.P('gatehouse_0',605,828,0,.5,road=False)
    for x,n in((490,'stoneogre_a'),(726,'stoneogre_b')): s.P(n,x,852,0,.6,road=False)
    for x in(536,678): s.P('firebowl',x,858,0,.7,road=False); s.light(x,826,40,(255,150,70),.42)
    s.put('horntower_a',182,836,0,.4); s.put('horntower_a',1320,836,0,.4)
    for x in(300,420,800,930,1060,1190): s.rec.append(('hang','hornbanner',x*SN,828*SN,822*SN)); s.props.append((828*SN,x*SN,822*SN,s.get('hornbanner'),0))
    s.P('vinecave',1412,640,0,.5,road=False); s.put('arch_big',1590,600,0,.5); s.pic['chest']=chest(); s.put('chest',1582,616,0,.6); s.light(1582,610,24,(255,210,110),.35)
    for n,x,y in(('arch_small',1560,720),('column_a',1400,760),('column_b',1660,640),('blocks_c',1420,790),('column_a',1500,560),('blocks_a',1640,680),('tornbanner_b',430,920),('blocks_c',980,850)): s.P(n,x,y)
    # ---- lower yard: trade and drill
    for n,x,y,f in(('stall_a',262,652,0),('stall_c',430,592,0),('stall_b',556,612,0),('awning_w',760,612,0),('awning_r',830,604,0),('watchpost',236,716,0)): s.P(n,x,y,f,.7,road=False)
    for n,x,y in(('crate',318,658),('barrel',334,654),('crate',500,596),('crate',760,616),('barrel',838,610),('barrel',610,606),('barrel',1262,640),('crate',1264,700),('barrel',1236,706)): s.put(n,x,y,0,.8)
    for x,y in((1010,664),(1150,664),(1040,706),(1120,706)): s.P('effigy',x,y,0,.6,road=False)
    s.P('campfire',1080,676,road=False); s.light(1080,660,56,(255,150,70),.42); s.put('lowdoor',1214,592,0,0)
    s.pale([(950,684),(960,712),(1010,724),(1080,727),(1150,724),(1204,712)],3,20)
    for x in(640,700,1000,1130): s.put('torch',x,560 if x<880 else 598,0,.7); s.light(x,526 if x<880 else 564,34,(255,150,70),.4)
    # ---- second floor: cells in the west, the forge in the east
    for x,n in CELLS: s.put('cell_back',x,346,0,0); s.put('cell_bars',x,347,0,0) if 0 else None
    for x in(306,397,487,577,668): s.rec.append(('torchw',x*SN,326*SN)); s.props.append((341*SN,x*SN,326*SN,KK.walltorch(1),0)); s.light(x,300,26,(255,160,80),.4)
    s.P('forge',1080,446,0,.5,road=False); s.light(1080,410,50,(255,140,60),.45); s.P('anvil',1130,456); s.P('weaponrack',1190,440); s.P('crate',1040,452); s.P('barrel',1020,460); s.P('weaponrack',960,386,0,.6)
    for n,x,y in(('barrel',160,366),('crate',140,372),('crate',730,360),('barrel',752,364)): s.put(n,x,y,0,.8)
    # ---- third floor: garden and feast hall
    s.P('fountain',470,214,0,.0,road=False); s.P('feasthall',838,172,0,0,road=False)
    for x,y,n in((300,150,'cypress_a'),(360,136,'cypress_b'),(580,136,'cypress_b'),(640,150,'cypress_a'),(280,196,'cypress_b'),(410,128,'cypress_a'),(530,128,'cypress_a')): s.P(n,x,y,0,.7,road=False)
    for x,y,n in((340,176,'hedge_a'),(600,170,'hedge_a'),(400,152,'hedge_b'),(540,152,'hedge_b'),(330,254,'hedge_a'),(600,256,'hedge_a'),(400,256,'hedge_b'),(670,190,'hedge_c')): s.P(n,x,y,0,.5,road=False)
    s.P('bench2',470,140,0,.4,road=False); s.P('bench2',556,196,0,.4,road=False) if 0 else None
    # ---- throne hall
    for x in(1096,1246,1396,1546,1660): s.put('hall' if x%4 else 'hall_b',x,104,0,0)
    s.dec.append((horndisc(int(470*SN),int(158*SN)),1330*SN-int(470*SN)/2,236*SN-int(158*SN)/2)); s.rec.append(('dec','floor',horndisc(int(470*SN),int(158*SN)),1330*SN-int(470*SN)/2,236*SN-int(158*SN)/2))
    c=carpet(36,int(44*SN)); [(s.dec.append((c,x*SN-18,y*SN)),s.rec.append(('dec','floor',c,x*SN-18,y*SN))) for x,y in((1290,298),)]; c2=carpet(36,int(28*SN)); s.dec.append((c2,1330*SN-18,142*SN)); s.rec.append(('dec','floor',c2,1330*SN-18,142*SN))
    s.P('kingseat',1330,146,0,.3,road=False); s.put('exitdoor_0',1566,112,0,0)
    for x in(1070,1190,1470,1636): s.put('goldcolumn',x,134,0,.6)
    for x in(1130,1250,1410,1510): s.rec.append(('hang','hornbanner',x*SN,106*SN,92*SN)); s.props.append((106*SN,x*SN,92*SN,s.get('hornbanner'),0))
    for x,y in((1066,206),(1600,206),(1100,306),(1560,306)): s.put('torch',x,y,0,.7); s.light(x,y-34,40,(255,150,70),.42)
    # ---- parapets and towers
    def rail(x0,x1,y,skip=()):
        x=x0+31
        while x<=x1-30:
            if not any(abs(x-a)<w for a,w in skip): s.put('battlement' if int(x)%2 else 'battlement_b',x,y,0,0)
            x+=67
    rail(132,870,488,((330,64),)); rail(886,1360,526,((1060,64),)); rail(200,1006,278,((250,64),(860,64))); rail(1016,1690,348,((1290,72),))
    x=226
    while x<700: s.put('curtain',x,106,0,0); x+=46
    for n,x,y in(('horntower_c',212,120),('horntower_b',690,112),('horntower_a',142,392),('horntower_b',1400,440),('horntower_c',1024,140) if 0 else ('horntower_b',1016,190),('horntower_b',142,500) if 0 else ('horntower_b',884,540) if 0 else ('horntower_b',1652,360)): s.put(n,x,y,0,.4)
    for y in(150,180,210,240): s.put('stub_a',204,y,0,0)
    for y in(420,448,474): s.put('stub_b',126,y,0,0)
    for y in(462,486,510): s.put('stub_a',1356,y,0,0)
    for y in(236,264,292,320): s.put('stub_a',1022,y,0,0)
    for l,k,g in(([(30,300),(24,380)],1,30),([(110,560),(110,660)],2,34),([(20,600),(20,700)],3,34),([(160,850),(200,860)] if 0 else [(300,920),(360,930)],4,30),([(1400,470),(1640,470)],5,44),([(1620,720),(1650,800)],6,34),([(700,920),(1000,930)],7,60),([(130,240),(150,300)],8,30)): s.rocks(l,k,g,.3)
    for y in range(560,730,28): s.put('stub_a',185,y,0,0); s.put('stub_b',1317,y,0,0)
    for x,y,w in HIDE: y>780 and tallgrass(s,x,y,w)
    for i,(x,y) in enumerate(((40,270),(100,268),(36,500),(150,930))): s.put(reeds(i),x,y,0,0,False); s.put(reeds(i+3),x+14,y+3,0,0,False)
    for k,x,y,f in(('ogre_raider',470,874,0),('ogre_raider',740,874,1),('ogre_raider',400,700,0),('ogre_raider',700,690,0),('ogre_raider',980,630,0),('ogre_brute',1200,690,1),('ogre_raider',420,420,0),('ogre_raider',600,420,1),('ogre_brute',800,430,0),('ogre_raider',1200,480,0),('ogre_raider',330,200,0),('ogre_raider',640,236,1),('ogre_palace',900,214,0),('ogre_brute',1330,232,0)): s.actor(k,x,y,0,f)
    s.hero=(36,896); s.report(); s.goals((10,894),[(605,880),(1580,612),(1412,652)]); s.goals((1214,610),[(605,740),(330,560),(1060,600),(400,380),(250,360),(740,210),(470,240),(860,250),(1200,470),(1290,440),(1330,200),(1566,130)])
    s.forest(s.walk|s.zones|s.pathf|full(s.Ve),s.wet|s.facef,.9,(27,17),.42); s.scatter(s.walk&~s.pathf&~s.zones&~full(s.Ve|(s.top_>0)|s.nowood),120,90); return s
def make(out='/home/claude/v/d5.png'): return plan().preview(out)
if __name__=='__main__': make()
