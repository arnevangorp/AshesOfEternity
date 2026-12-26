"""Design of level 3, place 1: the field of the great sword. Layout after ConceptArt/level_7_sword.png."""
from plan import *; from field_kit import *; from design_camp import tallgrass
HIDE=((560,470,3),(470,590,2),(700,330,2),(1130,330,2),(1176,580,3),(700,610,3),(1450,380,2),(1180,810,3),(1460,820,3),(840,176,3),(330,470,2))      # high grass: x, y, how many tufts wide
GRAVES=((250,440,'mound'),(700,176,'mound'),(1140,176,'mound'),(1330,470,'cloth'),(1120,610,'mound'))
def plan():
    """the whole place, not painted yet. build_field.py turns this into the level"""
    s=Plan(21); s.add(CAMP); s.add(CAVE); s.add(LILY); s.add(FIELD)
    START=[(-20,900),(60,884),(150,860),(250,836),(360,806),(480,800),(600,800),(650,770),(660,740)]; UP1=[(660,740),(660,620),(640,570),(560,530),(450,500),(410,450),(430,400),(520,360),(620,340),(700,330)]
    SHR=[(620,346),(560,330),(540,300),(540,250),(540,190)]; WEST=[(410,450),(330,430),(270,450)]; NE=[(1230,370),(1330,350),(1400,320),(1420,280),(1420,190),(1480,164),(1560,150),(1604,120)]; EAST=[(1180,470),(1260,500),(1330,520),(1420,540)]
    SOUTH=[(1120,560),(1160,610),(1180,660),(1180,740),(1250,790),(1360,800),(1480,780),(1560,770)]
    path=new(); [stroke(path,p,w) for p,w in((START,46),(UP1,44),(SHR,40),(WEST,34),(NE,44),(EAST,40),(SOUTH,40),([(540,196),(620,190),(700,196)],32),([(1420,190),(1300,176),(1180,186)],32),([(560,530),(700,540),(800,520)],40))]
    for a in((540,190,76,26),(1580,776,54,20),(270,456,50,22),(1420,548,60,22)): ell(path,*a)
    earth_=new(); poly(earth_,smooth([(640,350),(720,300),(860,276),(1000,270),(1130,290),(1240,320),(1290,390),(1270,470),(1190,540),(1080,580),(960,600),(830,590),(720,560),(640,500),(600,420)]).round().astype(int).tolist())
    water=new(); stroke(water,[(200,-20),(200,40),(200,160),(200,290)],56); ell(water,204,296,86,32); stroke(water,[(200,290),(140,330),(96,420),(100,500),(112,560),(112,620)],50); ell(water,120,700,84,32); stroke(water,[(130,700),(260,706),(380,716),(470,740),(486,800),(486,870),(520,980)],52)
    BASE=poly(new(),[(-20,-20),(1720,-20),(1720,650),(1500,650),(1300,650),(1000,650),(760,650),(560,650),(500,606),(400,590),(-20,590)]); HIGH=poly(new(),[(-20,-20),(1720,-20),(1720,262),(1560,258),(1420,240),(1200,234),(1060,216),(900,206),(800,214),(680,240),(540,244),(400,238),(300,190),(-20,184)])
    keep=new(); [stroke(keep,p,w) for p,w in((START,104),(UP1,100),(SHR,92),(WEST,92),(NE,100),(EAST,96),(SOUTH,96))]
    for a in((950,410,390,232),(540,180,220,56),(720,180,90,44),(260,440,130,66),(1180,150,130,56),(1500,150,130,44),(1400,540,170,74),(1580,776,120,64),(70,870,90,50),(330,850,110,40),(620,850,90,50),(1340,840,120,46),(1120,610,120,34),(430,560,90,40),(1440,330,110,70)): ell(keep,*a)
    for x,y,w in HIDE: ell(keep,x+w*13-6,y,w*13+34,38)
    s.ground(path,water,keep,[(BASE,3),(HIGH,3)]); s.Ve=at(earth_)
    s.fall(200,184,1); s.fall(112,596,0); s.stair(660,655,0,3); s.stair(540,246,1,3); s.stair(1420,242,1,3); s.stair(1180,655,0,3); s.hbridge(486,800,3,True)
    A=TR.atlas(earth(),.26,81,s_earth)[::2,::2]; s.earth_atlas=A; s.floors_=[('Earth','earth',s.Ve)]
    def under(): s.floors_=[('Earth','earth',s.Ve&~s.Vw&~s.face)]; s.tiles('earth',s.floors_[0][2],None,8,A)
    s.under_road=under; s.paint(); s.bad=s.verify()
    # the great sword in the middle, and what is left of the battle around it
    s.put('bigsword',930,452,0,.5); s.pathf|=False
    for n,x,y,f in(('tornbanner_a',742,340,0),('tornbanner_b',1110,320,0),('tornbanner_c',690,470,0),('tornbanner_a',1190,430,1),('tornbanner_b',860,596,0),('spear_a',810,310,0),('spear_b',1040,300,0),('spear_a',1090,470,0),('spear_c',800,420,0),('spear_b',760,540,0),('spear_a',1010,560,1),('spear_c',1220,360,0),('blade_a',856,520,0),('blade_b',1050,520,0),('blade_a',1010,330,1),('blade_b',720,390,0),('wheel',770,372,0),('blocks_c',800,390,0),('blocks_a',1140,520,0),('blocks_a',700,430,0),('blocks_b',1090,330,0),('blocks_c',900,560,0),('column_b',650,386,0),('blocks_e',880,310,0),('blocks_c',1210,340,0)): s.P(n,x,y,f,.6,road=False)
    for n,x,y in(('shield_a',884,500),('shield_b',1070,392),('helmets',980,520),('shield_a',670,520),('helmets',780,350),('shield_b',1150,360),('helmets',1210,470)): s.flat(n,x,y)
    for x,y,f in((770,440,0),(1130,420,1)): s.flat('tracks',x,y,f)
    # those who lie here
    for n,x,y in(('blocks_a',640,560),('column_a',1062,436),): s.P(n,x,y,road=False)
    # shrine of the two who weep
    s.P('weepers',540,164,0,.6,road=False); s.light(536,146,40,(255,190,110),.4)
    for n,x,y,f in(('column_a',430,180,0),('column_b',650,150,0),('pillar_c',370,206,0),('tomb_b',770,150,0),('tomb_c',800,186,0),('blocks_a',420,216,0)): s.P(n,x,y,f)
    # north-east: old graves and the gate
    for n,x,y,f in(('tomb_a',1230,140,0),('tomb_b',1290,138,0),('tomb_d',1340,128,0),('tomb_a',1410,130,0),('tomb_c',1090,150,0),('tomb_b',1480,118,0),('tomb_d',1690,190,0),('column_a',1510,220,0),('column_b',1550,232,0),('blocks_c',1290,222,0),('tomb_b',1640,216,0)): s.P(n,x,y,f)
    s.put('ruingate_0',1604,112,0,.5)
    # open grave in the east
    s.put('stonegrave',1420,560,0,.0); s.P('tomb_a',1540,530); s.P('tomb_b',1560,576); s.P('tomb_d',1500,470); s.P('arch_small',1580,440); s.P('column_a',1640,470)
    for x,y,k in GRAVES: k=='mound' and s.P('mound_0',x,y,0,0,road=False)
    # arches on the way in
    for n,x,y,f in(('arch_small',130,800,0),('arch_big',330,440,0) if 0 else ('column_a',350,480,0),('arch_big',480,480,0) if 0 else ('column_b',200,470,0),('arch_small',340,560,0),('pillar_d',500,470,0),('column_a',250,800,0),('blocks_c',196,796,0),('arch_small',750,860,0),('column_a',820,850,0),('blocks_a',700,870,0),('column_b',70,810,0),('pillar_b',600,610,0) if 0 else ('blocks_a',590,620,0),('column_a',330,410,0)): s.P(n,x,y,f)
    s.P('vinecave',1580,744,0,.6,road=False); s.pic['chest']=chest(); s.put('chest',1570,772,0,.6); s.light(1570,766,24,(255,210,110),.35); s.P('column_a',1480,740); s.P('column_b',1660,770)
    for l,k,g in(([(30,240),(110,262)],1,34),([(300,256),(310,300)],2,30),([(180,370),(150,500)],3,34),([(40,450),(50,560)],4,34),([(220,650),(330,664)],5,40),([(230,750),(370,762)],6,40),([(560,720),(600,760)],7,34),([(420,840),(440,900)],8,34),([(560,850),(590,910)],9,34),([(700,730),(900,730)],10,54),([(960,720),(1120,730)],11,50),([(1260,720),(1420,720)],12,50),([(960,180),(1040,176)],13,40),([(1320,420),(1420,430)],14,46),([(1500,600),(1640,600)],15,44),([(1290,870),(1420,890)],17,50)): s.rocks(l,k,g,.3)
    for x,y,w in HIDE: tallgrass(s,x,y,w)
    for i,(x,y) in enumerate(((150,276),(250,272),(80,712),(180,712),(300,724))): s.put(reeds(i),x,y,0,0,False); s.put(reeds(i+3),x+14,y+3,0,0,False)
    for i,(x,y) in enumerate(((470,176),(612,170),(1290,160),(1190,150),(1440,146),(1500,560),(1330,560),(1556,600),(960,480),(1010,470),(310,460),(200,440),(750,190),(1100,190))):
        if s.free(x*SN,y*SN,30): s.put(f'lilies_{"ab"[i%2]}',x,y,0,0,False)
    for x,y,f in((560,360,0),(480,420,0),(420,220,0) if 0 else (610,206,0),(1240,440,1),(1040,590,0),(1500,160,0),(1340,520,0),(1500,530,1),(840,330,0)): s.actor('ogre_raider',x,y,0,f)
    s.hero=(80,880); s.report(); s.goals((20,890),[(540,190),(270,450),(700,360),(1420,548),(1604,124),(1570,776),(700,196),(1180,186)])
    big=np.zeros((Hh,W),bool); s.forest(s.walk|s.zones|s.pathf|full(s.Ve),s.wet|s.facef,.9,(27,17),.42); s.scatter(s.walk&~s.pathf&~s.zones&~full(s.Ve),190,140); return s
def make(out='/home/claude/v/d4.png'): return plan().preview(out)
if __name__=='__main__': make()
