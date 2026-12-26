"""Level 3, place 1: the field of the great sword, with five people who were buried alive. The plan comes from design_field.py.
Running it overwrites scenes/world/level_6.tscn, scenes/props/field and assets/environment/field. Run build_camp.py, build_cave.py, build_lily.py and build_fallen.py first."""
from place_scene import *; from design_field import *; import build_fallen as BF
p=plan(); p.report(); assert not p.bad,p.bad
D=f'{GAME}/assets/environment/field'; os.makedirs(D,exist_ok=True); Image.fromarray(TR.atlas(earth(),.26,81,s_earth)).save(D+'/terrain_earth.png')
K=Kit(p,'field',None,[('earth','res://assets/environment/field/terrain_earth.png',8,8,False)]); PRO=K.dir; R=K.R; wd=K.wd; prop=K.prop; PP=lambda n:f'res://{PRO}/{n}.tscn'
sn=lambda a:math.sin(math.radians(a)); tn=lambda a:math.tan(math.radians(a))
prop('bigsword',[(-64,-24,268,46)],'',True); prop('weepers',[(-6,-20,250,38)],'',False); prop('wheel',[(0,-7,60,12)],'soft')
for n,a,h in(('tornbanner_a',6,78),('tornbanner_b',-9,66),('tornbanner_c',13,56)): prop(n,[(-tn(a)*h,-5,14,8)],'soft')
for n,a,h in(('spear_a',14,54),('spear_b',-18,48),('spear_c',24,34),('blade_a',-10,38),('blade_b',16,32)): prop(n,[(-sn(a)*h,-4,12,8)],'')
for n,w in(('tomb_a',72),('tomb_b',54),('tomb_c',50),('tomb_d',66)): prop(n,[(-4,-10,w,18)],'soft')
prop('stonegrave',[(0,-60,226,104)],'')
K.thing('ruingate','RuinGate',[ruingate(0),ruingate(1)],WS+'village_gate.gd',(('PostWest',-100,-12,68,24),('PostEast',84,-12,72,24),('Door',-10,-12,112,24)))
def grave(name,frames,scale,shape,**k):
    w,h=K.sheet(name,frames); q=Scene(); q.n('Grave','StaticBody2D',None,script=q.e(SC,WS+'grave.gd'),collision_layer=1,collision_mask=0,**k); q.n('Hole','Sprite2D',texture=q.e(TX,R+name+'.png'),hframes=len(frames),scale=Ve(scale,scale),position=Ve(0,-h*scale/2)); q.n('Shape','CollisionShape2D',position=Ve(*shape[:2]),shape=q.r('RectangleShape2D',size=Ve(*shape[2:]))); q.n('Visual','AnimatedSprite2D',script=q.e(SC,'res://scripts/actors/actor_visual.gd')); q.save(f'{PRO}/{name}.tscn')
grave('mound',[mound(k) for k in range(4)],2,(0,-26,108,34))
CL=ramp('8d7f98','b3a5b8','d2c4d0','efe4e6'); man=BF.soldier(hr=BF.BLK,seed=4,cloth=False); full_=BF.lying(man,7,CL,False)[0]; e_=np.zeros_like(full_); Y,X=grid(e_); hh,ww=e_.shape[:2]; m=(X>ww*.30+np.sin(Y*.9)*1.5)&(X<ww-4)&(Y>hh*.40)&(Y<hh-3-(X%9<4)); tone(e_,m,.5+np.sin(X*.42+Y*.2)*.26,CL,7,.16,1); q_=m&~np.roll(m,1,0); e_[q_]=(*CL[3],255)
grave('clothman',[full_,e_],1,(0,-10,56,14),cloth='true',out='Vector2(-4, 22)')
S_=LevelScene(K,'Level6',level_id=J('level_6'),level_name=J('Field of the Great Sword'),music=J('music_field'),objective=J('Talk to the soldier behind the bridge.'))
S_.ground(); S_.fill(skip={'ruingate_0','chest','mound_0'}); inst,look,ogre,node=S_.inst,S_.look,S_.ogre,S_.node
inst('Gate',PP('ruingate'),1604,112); inst('Chest',W_+'chest.tscn',1574,776,weapon_id=J('greatsword'))
for (n,who),(x,y,k) in zip((('GraveWest','npc_buried_a'),('GraveNorth','npc_buried_b'),('GraveStones','npc_buried_c'),('GraveCloth','npc_buried_d'),('GraveSouth','npc_buried_e')),GRAVES): inst(n,PP('mound') if k=='mound' else PP('clothman'),x if k=='mound' else 1318,y if k=='mound' else 548,npc_id=J(who))
NP='res://scenes/actors/npc.tscn'
for n,x,y,who in(('Sergeant',566,770,'npc_sergeant'),('Fallen1',800,486,'npc_fallen_b'),('Fallen2',716,520,'npc_fallen_c'),('Fallen3',900,574,'npc_fallen_d'),('Fallen4',1176,404,'npc_fallen_e'),('Fallen5',1050,556,'npc_fallen_f'),('Fallen6',760,400,'npc_fallen_d2')): inst(n,NP,x,y,npc_id=J(who))
S_.s.n('Quest','Node',script=S_.s.e(SC,WS+'quest.gd'),quest_id=J('field'),giver='NodePath("../World/Sergeant")')
inst('LilyFont',W_+'lily_font.tscn',470,206); inst('PotionShrine',W_+'pedestal_health.tscn',618,206); inst('PotionWest',W_+'pedestal_health.tscn',326,496); inst('PotionStones',W_+'pedestal_mana.tscn',1230,190); inst('PotionCave',W_+'pedestal_health.tscn',1470,756)
look('SwordText',890,470,'field_sword','Look at the sword','Under the moss, in letters as long as an arm: "Until it is over." Nobody finished the line below.',70); look('ShrineText',540,176,'field_shrine','Look at the statues','Two people of stone, on their knees, forehead to forehead. Between them somebody still lights a candle.',54); look('GraveText',1420,572,'field_grave','Look into the grave','Straight walls, a clean floor. Whoever dug this took his time. At the bottom lies a small bunch of flowers.',60)
west=(150,340,560,580); north=(380,130,860,240); field=(600,270,1300,630); east=(1200,430,1650,640); ne=(1060,130,1660,250); south=(1080,700,1660,860); up=(420,290,740,620)
ogre('WestGuard',450,462,west,160,(-1,0),[(450,462),(420,420),(300,430)],'spear'); ogre('Path1',560,372,up,160,(0,1),[(560,372),(450,400),(620,350)],'raider')
ogre('Shrine1',580,196,north,150,(-1,.2),(),'spear'); ogre('Shrine2',740,208,north,150,(1,0),[(740,208),(560,204)],'raider')
ogre('Field1',760,330,field,170,(1,.3),[(760,330),(1010,300)],'raider'); ogre('Field2',1120,380,field,170,(-1,.3),[(1120,380),(1180,470)],'spear'); ogre('Field3',960,590,field,170,(-1,0),[(960,590),(760,570)],'spear'); ogre('Field4',680,440,field,160,(1,0),(),'raider')
ogre('Digger1',1290,520,east,150,(1,.5),(),'brute'); ogre('Digger2',1370,580,east,150,(-1,-.5),(),'brute'); ogre('East1',1500,560,east,150,(0,1),[(1500,560),(1540,500)],'raider')
ogre('Stones1',1180,200,ne,150,(-1,0),(),'spear'); ogre('Stones2',1400,200,ne,160,(0,1),[(1400,200),(1260,190)],'raider'); ogre('Gate1',1540,170,ne,160,(-1,.3),(),'spear')
ogre('Cave1',1300,800,south,160,(-1,0),[(1300,800),(1480,790)],'raider')
S_.end('scenes/world/level_6.tscn',56,884,60,'0.93, 0.9, 1, 1, 0.76, 0.72, 0.95, 1, 0.81, 0.84, 0.52, 1')
