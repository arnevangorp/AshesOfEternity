"""Volcano, level 4, place 1: the long stairs. The plan comes from design_king1.py, which the owner approved as a picture.
Running it overwrites scenes/world/ashen_8.tscn, scenes/props/ashstairs and assets/environment/ashstairs. Run build_ash6.py first (the ground comes from there)."""
import design_king1 as D1; from ash_level import *; from design_king1 import *
from build_peace1 import own_ground
POTS=[('PotionOne','pedestal_health',620,2650),('PotionTwo','pedestal_mana',1180,2262),('PotionThree','pedestal_health',1130,1800),('LilyFont','lily_font',580,1690),('PotionFour','pedestal_health',1190,1270),('PotionWest','pedestal_mana',420,1186),('PotionTop','pedestal_health',620,580)]
def more(s):
    for n,_,x,y in POTS: reserve(s,x,y,28,34,n)
def front(k):
    """the castle; k = how far the bars are up, 0 shut .. 4 open"""
    o=castlefront(); h,w=o.shape[:2]; B=(H('1d1428'),H('3b2948')); x0,x1=220,292; low=h-6-int((h-6-196)*k/4.)
    if k<4:
        for x in range(x0+5,x1,10):
            top=172+max(0,int(abs(x-256)**2*.016)); rect(o,x,top,x+3,low,B[0]); rect(o,x,top,x+1,low,B[1]); rect(o,x,low,x+2,low+4,B[0])
        for y in range(low-10,188,-22): rect(o,x0+2,y,x1-2,y+3,B[0]); rect(o,x0+2,y,x1-2,y+1,B[1])
    return o
if __name__=='__main__':
    p=D1.plan(); Ash.more=more; D1.sky=lambda o:None; D1.furnish(p); [print('  !',t) for t in p.trouble]; K=AshKit(p,'ashstairs'); PP=lambda n:f'res://{K.dir}/{n}.tscn'; own_ground(K,'ashstairs')
    S_=AshScene(K,'Ashen8',level_id=J('ashen_8'),level_name=J('The Long Stairs'),music=J('music_castle'),objective=J('The castle of the King. Go up. Fight or run, that is up to you.'),fixed_weather=J('none'),start_film=J('castle'))
    S_.lava(extra_open=doorway(880,482),skip={'front','chest'})
    arch=lambda w:[(-w,-10,34,18),(w,-10,34,18)]; S_.boxes({'gate_a':arch(58),'gate_b':arch(46),'cross':arch(44),'archway':arch(66)},no_shadow=())
    fr=[front(k) for k in range(5)]; w=fr[0].shape[1]
    K.thing('castlegate','CastleGate',fr,WS+'ash/castle_gate.gd',(('PostWest',-(w+72)/2-0,-30,w-72-4,60),('PostEast',(w+72)/2,-30,w-72-4,60),('Back',0,-86,160,20),('Door',0,-12,148,24)))
    S_.things(); inst,look,foe,N=S_.inst,S_.look,S_.foe,S_.s.n; inst('Gate',PP('castlegate'),880,480); inst('Chest',W_+'chest.tscn',1712,1656,weapon_id=J('ember_spear'))
    for n,f_,x,y in POTS: inst(n,W_+f_+'.tscn',x,y)
    # five landings: nobody follows you further than his own landing and the flight below it
    A,B,C_,D,E=(560,2600,1200,2800),(500,2110,1420,2420),(470,1600,1720,1960),(400,1120,1290,1480),(460,540,1300,1130)
    foe('Ball1','magma_ball',700,2690,A); foe('Spear1','ember_spearman',1060,2650,A,250,(),(-1,.4)); foe('Ball2','magma_ball',1080,2720,A)
    foe('Spear2','ember_spearman',880,2470,(780,2380,980,2620),250); foe('Ash1','ashbound_warrior',720,2230,B,250,[(720,2230),(860,2200)]); foe('Spear3','ember_spearman',1040,2210,B,250); foe('Ball3','magma_ball',1020,2290,B); foe('Ball4','magma_ball',700,2300,B); foe('Lizard1','fire_lizard',1200,2184,B,260,[(1200,2184),(1330,2170)]); foe('Worker1','factory_worker',1350,2150,B,230,(),(-1,0))
    foe('Ball5','magma_ball',900,1980,(780,1880,980,2130)); foe('Golem1','magma_golem',880,1722,C_,250); foe('Spear4','ember_spearman',650,1720,C_,250); foe('Spear5','ember_spearman',1110,1690,C_,250); foe('Ash2','ashbound_warrior',730,1790,C_,250,[(730,1790),(640,1760)]); foe('Ash3','ashbound_warrior',1040,1790,C_,250,[(1040,1790),(1120,1750)]); foe('Ball6','magma_ball',600,1760,C_); foe('Ball7','magma_ball',1170,1740,C_); foe('Lizard2','fire_lizard',1300,1664,C_,260,[(1300,1664),(1440,1656)])
    foe('Ash4','ashbound_warrior',880,1490,(780,1390,980,1640),250); foe('Golem2','magma_golem',880,1236,D,250); foe('Ash5','ashbound_warrior',700,1210,D,250,[(700,1210),(780,1270)]); foe('Ash6','ashbound_warrior',1070,1200,D,250); foe('Spear6','ember_spearman',650,1270,D,250); foe('Spear7','ember_spearman',1110,1260,D,250); foe('Ball8','magma_ball',780,1310,D); foe('Ball9','magma_ball',980,1310,D); foe('Lizard3','fire_lizard',500,1176,D,260,(),(1,0))
    foe('Spear8','ember_spearman',880,980,E,250); foe('Ball10','magma_ball',840,1030,E); foe('Furnace1','living_furnace',880,690,E,260); foe('Golem3','magma_golem',660,650,E,250); foe('Golem4','magma_golem',1100,650,E,250); foe('Spear9','ember_spearman',610,740,E,250); foe('Spear10','ember_spearman',1150,740,E,250); foe('Ball11','magma_ball',750,780,E); foe('Ball12','magma_ball',1010,780,E)
    for n,x,y,id_,l,t,r in (('StepText',766,2640,'stairs_step','Look at the first step','Somebody has scratched a number in the stone: "1". Below it, in another hand: "Do not count them. It makes it worse."',40),('RestText',1262,1716,'stairs_rest','Look at the wall','"I only came to deliver a letter." The rest of the wall is one long line, going down.',44),('TopText',1010,500,'stairs_top','Look at the gate','Words, cut deep into the stone: "Nobody goes in to him. Not one of you. The Shield of the Volcano."',44)): look(n,x,y,id_,l,t,r)
    S_.end('scenes/world/ashen_8.tscn',880,2790,110,HOT,False)
