"""Design of level 4, place 1: the bridge in front of the palace. Two waterfalls come out of the walls, one bridge, one great stair, one door."""
from plan import *; from front_kit import *; from design_camp import tallgrass
HIDE=((560,870,3),(1010,800,3),(1290,820,3),(640,650,2),(1080,650,2),(330,800,2))
DOOR=(835,334)
def plan():
    s=Plan(31); s.add(CAMP); s.add(CAVE); s.add(LILY); s.add(FIELD); s.add(FORT); s.add(FRONT)
    ROAD=[(-20,876),(120,876),(236,874),(380,868),(520,836),(680,790),(790,744),(835,690),(835,590),(835,500),(835,420),(835,340)]
    path=new(); stroke(path,ROAD,58); stroke(path,[(835,712),(960,742),(1110,764),(1260,752),(1370,706),(1430,650)],44); ell(path,835,716,120,34); ell(path,1450,640,70,30); poly(path,[(470,352),(1200,352),(1200,392),(1100,408),(570,408),(470,392)]); ell(path,835,500,90,26)
    water=new(); [stroke(water,[(x,326),(x,420),(x,500)],56) for x in(424,1245)]; stroke(water,[(424,500),(440,560),(560,592),(700,598),(835,598),(970,598),(1110,592),(1230,560),(1245,500)],58); stroke(water,[(440,556),(350,620),(276,700),(240,790),(236,874),(230,960)],56); ell(water,424,522,56,30); ell(water,1245,522,56,30)
    keep=new(); stroke(keep,ROAD,112); stroke(keep,[(835,712),(960,742),(1110,764),(1260,752),(1370,706),(1430,650)],112); poly(keep,[(476,342),(1194,342),(1194,402),(476,402)])
    for a in((835,716,220,66),(1450,640,110,58),(560,846,120,54),(1010,776,120,58),(1290,790,130,56),(640,660,110,34),(1060,662,130,34),(400,850,110,54),(110,872,130,50),(835,500,150,34)): ell(keep,*a)
    T1=poly(new(),smooth([(-20,300),(120,312),(210,350),(300,392),(380,420),(470,432),(620,436),(835,436),(1050,436),(1200,432),(1290,420),(1380,392),(1470,350),(1560,320),(1700,304)]).round().astype(int).tolist()+[(1700,-20),(-20,-20)])
    s.ground(path,water,keep,[(T1,4)]); court=poly(new(),[(300,-20),(1370,-20),(1370,440),(300,440)]); s.nowood=at(poly(new(),[(330,300),(1340,300),(1340,350),(330,350)])); s.noforest|=full(s.nowood)
    s.fall(424,430,0); s.fall(1245,430,0); s.stair(835,436,0,5,2,3); s.vbridge(835,598,5); s.hbridge(236,874,3,True)
    s.paint(); s.bad=s.verify()
    s.put('palacefront_0',DOOR[0],DOOR[1],0,0)
    for x in(690,980): s.P('kingstatue',x,520,0,.6,road=False)
    for x,y in((770,716),(912,672),(748,398),(922,398),(560,398),(1110,398),(560,812),(330,836),(150,848),(1180,734),(70,848)): s.P('lampost',x,y,0,.7,road=False); s.light(x-1,y-52,46,(255,190,110),.5)
    for x,y in((610,366),(1060,366),(690,366),(980,366)): s.P('firebowl',x,y,0,.7,road=False); s.light(x,y-34,40,(255,150,70),.45)
    s.pic['chest']=chest(); s.P('arch_big',1462,606,0,.5,road=False); s.put('chest',1456,628,0,.6)
    for n,x,y in(('arch_small',1330,664),('column_a',1540,650),('blocks_a',1520,690),('blocks_c',1160,820),('tornbanner_b',470,792),('tornbanner_a',1130,690),('column_a',640,742),('blocks_c',760,664),('column_b',985,676),('blocks_a',420,908)): s.P(n,x,y)
    for l,k,g in(([(30,560),(120,600)],1,40),([(1560,560),(1640,600)],2,40),([(60,760),(150,770)],3,40),([(1500,780),(1640,820)],4,44),([(700,920),(1000,910)],5,60),([(1300,900),(1500,900)],6,50),([(560,500),(600,540)],7,30),([(1090,500),(1130,530)],8,30),([(330,470),(350,520)],9,24),([(1320,480),(1350,530)],10,24)): s.rocks(l,k,g,.4)
    for x,y,w in HIDE: tallgrass(s,x,y,w)
    for i,(x,y) in enumerate(((480,530),(380,560),(1190,530),(1300,540),(300,640),(210,760),(280,760),(196,930))): s.put(reeds(i),x,y,0,0,False); s.put(reeds(i+3),x+14,y+3,0,0,False)
    for k,x,y,f in(('ogre_raider',420,862,0),('ogre_raider',620,800,0),('ogre_brute',835,730,0),('ogre_raider',1100,760,0),('ogre_raider',1290,760,1),('ogre_palace',1400,690,1),('ogre_palace',790,384,0),('ogre_palace',884,384,1),('ogre_raider',600,384,0),('ogre_raider',1080,384,1)): s.actor(k,x,y,0,f)
    s.hero=(40,880); s.report(); s.goals((20,876),[(835,740),(1450,640),(835,500),(835,360),(520,380),(1150,380)])
    s.forest(s.walk|s.zones|s.pathf|full(s.Ve) if hasattr(s,'Ve') else s.walk|s.zones|s.pathf,s.wet|s.facef,.9,(27,17),.30); s.scatter(s.walk&~s.pathf&~s.zones&~full((s.top_>0)|s.nowood),120,80); return s
def make(out='/tmp/wd/br.png'): return plan().preview(out)
if __name__=='__main__': make()
