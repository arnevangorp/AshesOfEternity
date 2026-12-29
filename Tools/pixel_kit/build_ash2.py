"""Volcano, level 1, place 2: The Factory. The plan comes from design_ash2.py, which the owner approved as a picture.
Running it overwrites scenes/world/ashen_2.tscn, scenes/props/factory and assets/environment/factory. Run build_ash1.py first: the ground comes from there."""
import os; os.environ['PLACE']='99x60x1.9'
from ash_level import *; import design_ash2 as D2; from design_ash2 import *; import factory_kit as FK
POTS=[('PotionWay','pedestal_health',268,770),('LilyFont','lily_font',340,712),('PotionYard','pedestal_mana',980,770),('PotionHall','pedestal_health',664,YH+60),('PotionGallery','pedestal_health',1292,YG+62),('PotionEast','pedestal_mana',1444,352),('PotionCrane','pedestal_health',1656,700)]
FOLK=[('Ferro',196,690,'npc_ferro'),('Aurelio',982,868,'npc_aurelio')]
def more(s):
    for n,_,x,y in POTS: reserve(s,x,y,28,34,n)
    for n,x,y,_ in FOLK: reserve(s,x,y,30,56,n)
Ash.more=more
def shutter(k):
    """an iron plate across the gallery, seen from its side. 0 shut, 1 gone into the floor"""
    o=cv(18,96); top=60
    if k==0: rect(o,5,8,13,92,IR[2]); rect(o,5,8,7,92,IR[4]); rect(o,12,8,13,92,IR[0]); [rect(o,5,y,13,y+3,BZ[2]) or rect(o,5,y,13,y+1,BZ[4]) for y in range(20,90,16)]; [rect(o,8,y+7,10,y+10,GL[2]) for y in range(20,84,16)]
    else: rect(o,6,40,12,92,IR[0]); rect(o,6,40,7,92,IR[1])
    for y0,y1 in((0,44),(52,96)): rect(o,2,y0,16,y1,BZ[2]) if k==0 or y0 else rect(o,2,y0,16,y1,BZ[2]); rect(o,2,y0,5,y1,BZ[3]); rect(o,14,y0,16,y1,BZ[1]); rect(o,1,y0,17,y0+4,BZ[4]); rect(o,1,y1-4,17,y1,BZ[1]); rect(o,7,y0+8,11,y0+12,GL[2] if k==0 else H('8fe6ea'))
    return o
def bucket(k): return FK.ladle(52,70,k%6,True) if k<6 else FK.ladle(52,70,0,False)
def turning(R):
    """a gear that turns one tooth further in five pictures"""
    return [FK.gear(R,f*16/10.) for f in range(5)]
def smoking(w,h,seed):
    a=[FK.stack(w,h,seed+30*k) for k in range(3)]; b=FK.stack(w,h,seed,False); return [a[0],a[1],a[2],a[1],b]
if __name__=='__main__':
    p=D2.plan(); D2.furnish(p); [print('  !',t) for t in p.trouble]; K=AshKit(p,'factory'); PP=lambda n:f'res://{K.dir}/{n}.tscn'
    ins=p.o.copy(); ins[(p.o[...,:3]==p.before[...,:3]).all(2)]=0
    gx=lambda m:np.array([[m[min(Hh-1,j*16),min(W-1,i*16)] for i in range(TW+1)] for j in range(TH+1)],bool)
    zone=np.zeros((Hh,W),bool); zone[yt:yb+18,x0-8:x1+8]=True; walk=p.inwalk|(p.yard&(np.mgrid[0:Hh,0:W][0]>yh+6)); ex=gx(walk); shut=gx(zone)&~ex
    S_=AshScene(K,'Ashen2',level_id=J('ashen_2'),level_name=J('The Factory'),music=J('music_factory'),objective=J('Talk to the old man with the basket.'),fixed_weather=J('none'))
    MOVE={'ladle':([bucket(k) for k in range(7)],6,10,1,(),''),'conveyor':([FK.conveyor(150,k) for k in range(0,9,2)][:4],4,9,2,((0,-9,280,16),),'soft'),'conveyor_b':([FK.conveyor(120,k,40) for k in range(0,9,2)][:4],4,9,2,((0,-9,220,16),),'soft'),'gear':(turning(26),5,8,2,(),''),'gear_b':(turning(16),5,11,2,(),''),'stack_a':(smoking(24,120,1),4,2.6,2,(),''),'stack_b':(smoking(22,96,5),4,2.6,2,(),'')}
    S_.lava(extra_open=ex|doorway(1590,286),shut=shut,skip={'lavagate','chest','lever',*()})
    S_.under.append((ins,0,0)); SMALL=[(0,-9,60,14)]
    for n,(fr,loop,rate,part,box,sh) in MOVE.items(): fr=[f.astype(np.uint8) for f in fr]; K.machine(n,fr,loop,rate,part,box,sh); S_.skip.add(n)
    S_.boxes({'tunnel':[(-88,-12,60,24),(88,-12,60,24),(0,-30,120,20)],'smelter_b':[(0,-34,280,64)],'boiler':[(0,-12,190,22)],'crane2':[(-46,-16,104,30)],'railing':[(0,-3,112,4)],'irondoor_shut':[(0,-4,96,8)],'lamppost':[(0,-5,14,8)]},no_shadow=('railing','irondoor_shut','tank','tank_b','rooftower','tunnel'))
    S_.skip-=set(MOVE); [K.prop(n,[(0,-8,40,12)],'') for n in ()]
    K.thing('ashgate','AshGate',[trim(AK.lavagate()),trim(AK.tunnel())],WS+'village_gate.gd',(('PostWest',-88,-12,60,24),('PostEast',88,-12,60,24),('Back',0,-78,120,20),('Door',0,-12,118,24)))
    K.thing('factorylever','FactoryLever',[trim(FK.lever(0)),trim(FK.lever(1))],WS+'ash/factory_lever.gd',(('Shape',0,-8,36,14),))
    K.thing('shutter','IronShutter',[shutter(0),shutter(1)],WS+'ash/iron_shutter.gd',(('Shape',0,-92,26,190),))
    q=Scene(); q.n('HeatGate','StaticBody2D',None,script=q.e(SC,WS+'ash/heat_gate.gd'),collision_layer=1,collision_mask=0); q.n('Shape','CollisionShape2D',position=Ve(0,-30),shape=q.r('RectangleShape2D',size=Ve(60,80))); q.save(f'{K.dir}/heat_gate.tscn')
    S_.things(); inst,look,foe=S_.inst,S_.look,S_.foe
    f=lambda x:x*2; ybw=(yb+10)*2-6; S_.wall([(f(x0+2),ybw),(E0*S-34,ybw)],6); S_.wall([(E1*S+34,ybw),(f(x1-2),ybw)],6); [S_.wall([(x*S,ybw),(x*S+1,ybw+3)],9) for x in(E0-6,E1+6)]
    inst('Gate',PP('ashgate'),1590,286); inst('Chest',W_+'chest.tscn',150,310,weapon_id=J('steel_gauntlets'))
    inst('LeverHall',PP('factorylever'),1286,YH+76); inst('LeverGallery',PP('factorylever'),1000,YG+20); inst('HeatGate',PP('heat_gate'),926,YE-2); inst('Shutter',PP('shutter'),X1+4,YE-1)
    S_.s.n('Factory','Node',script=S_.s.e(SC,WS+'ash/factory.gd'),hall_lever='NodePath("../World/LeverHall")',gallery_lever='NodePath("../World/LeverGallery")',hall_gate='NodePath("../World/HeatGate")',gallery_gate='NodePath("../World/Shutter")')
    for n,k,x,y in POTS: inst(n,W_+k+'.tscn',x,y)
    for n,x,y,who in FOLK: inst(n,'res://scenes/actors/npc.tscn',x,y,npc_id=J(who))
    S_.s.n('Quest','Node',script=S_.s.e(SC,WS+'quest.gd'),quest_id=J('factory'),giver='NodePath("../World/Ferro")')
    for n,x,y,id_,l,t,r in (('CrystalText',340,350,'fac_crystal','Look at the crystals','Fire that got tired and lay down. If you hold your ear to it, it hums. Slightly out of tune.',40),
        ('SmelterText',228,YH+102,'fac_smelter','Look at the furnace','A small brass plate: "Please feed me every four minutes." Below it, scratched in with a nail: "Please feed ME."',52),
        ('DoorText',650,YG+12,'fac_door','Look at the iron door','"Office. Back in five minutes." The paper has gone brown, and then black at the edges.',40),
        ('BoilerText',1150,YG+20,'fac_boiler','Look at the boiler','Somebody painted a face on it once, so it would be less scary at night. It did not help.',52),
        ('MouthText',816,YH+14,'fac_mouth','Look into the fire','It looks back. Not angry. More like somebody who hopes you came to take over.',44),
        ('BoardText',1052,722,'fac_board','Look at the crates','Spoons. The next crate: spoons. The one below it is marked "Not spoons". Spoons.',44)): look(n,x,y,id_,l,t,r)
    west=(290,680,560,870); yard=(600,680,1330,880); hall=(560,YH+10,1310,YH+140); gal=(560,YG+4,1310,YE-4); terr=(170,280,520,370); east=(1340,250,1650,370); crane=(1440,640,1690,810)
    foe('Ball1','magma_ball',430,860,west); foe('Worker1','factory_worker',420,836,west,240,[(420,836),(330,806)],(-1,0)); foe('Worker2','factory_worker',480,800,west,240,(),(-1,0)); foe('Ball2','magma_ball',440,790,west)
    foe('Ball3','magma_ball',700,764,yard); foe('Worker3','factory_worker',880,832,yard,240,[(880,832),(740,820)],(-1,0)); foe('Lizard1','fire_lizard',960,836,yard,260,[(960,836),(1130,780)]); foe('Worker4','factory_worker',1140,784,yard,240,[(1140,784),(1000,800)],(-1,0)); foe('Lizard2','fire_lizard',1250,790,yard,260,[(1250,790),(1080,790)]); foe('Ball4','magma_ball',800,824,yard)
    foe('Worker5','factory_worker',752,YH+74,hall,240,[(752,YH+74),(640,YH+90)]); foe('Golem','magma_golem',860,YH+100,hall,250,(),(-1,.2)); foe('Worker6','factory_worker',1010,YH+92,hall,240,[(1010,YH+92),(1140,YH+100)],(-1,0)); foe('Worker7','factory_worker',1200,YH+84,hall,240,[(1200,YH+84),(1240,YH+110)],(-1,0)); foe('Ball5','magma_ball',1070,YH+110,hall)
    foe('Worker8','factory_worker',700,YG+60,gal,230,[(700,YG+60),(780,YG+60)]); foe('Spear1','ember_spearman',820,YG+64,gal,250,(),(-1,0)); foe('Ash1','ashbound_warrior',610,YG+40,gal,200,(),(0,1)) if 0 else None; foe('Worker9','factory_worker',1070,YG+58,gal,230,[(1070,YG+58),(1130,YG+60)],(-1,0)); foe('Furnace','living_furnace',1200,YG+66,gal,240,(),(-1,0))
    foe('Ball6','magma_ball',300,330,terr); foe('Ash1','ashbound_warrior',230,336,terr,240,(),(1,0),leaves_outfit=J('ashbound'))
    foe('Worker10','factory_worker',1444,322,east,240,(),(-1,0)); foe('Lizard3','fire_lizard',1560,340,east,260,[(1560,340),(1420,330)]); foe('Ball7','magma_ball',1512,304,east)
    foe('Spear2','ember_spearman',1520,740,crane,250,(),(-1,.3)); foe('Ball8','magma_ball',1600,740,crane)
    S_.end('scenes/world/ashen_2.tscn',92,640,90,HOT,False)
