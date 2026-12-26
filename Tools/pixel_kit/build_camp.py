"""Level 2, room 2: Last Hearth, the ogre camp, the end of level 2. The plan (ground, cliffs, stairs, bridges, every thing and tree) comes from design_camp.py,
which the owner approved as a picture; this script turns it into tiles, props and collision, and makes the hall you can go into.
Running it overwrites scenes/world/level_5.tscn, scenes/world/houses/camp_hall.tscn, scenes/props/camp and assets/environment/camp. Run build_village.py, build_ruins.py and build_keep.py first if their pictures are missing."""
from place_scene import *; from design_camp import *
p=plan(); p.report(); K=Kit(p,'camp'); PRO=K.dir; R=K.R; wd=K.wd; prop=K.prop
for n in('hut_a','hut_b','hut_c','hut_d','hut_e'): prop(n,[(0,-22,wd(n)*.76,36)],'house',True)
prop('rockhall',[(0,-28,wd('rockhall')*.88,52)],'house',True); prop('stilt_a',[(0,-24,wd('stilt_a')*.8,40)],'house',True); prop('stilt_b',[(0,-24,wd('stilt_b')*.8,40)],'house',True)
prop('watchpost',[(0,-12,84,20)],'round',True); prop('awning_r',[(-36,-6,10,10),(36,-6,10,10)],'soft'); prop('awning_w',[(-36,-6,10,10),(36,-6,10,10)],'soft'); prop('flagpole',[(0,-6,14,10)]); prop('menhir',[(0,-11,50,18)]); prop('garden',[(0,-40,wd('garden')*.92,66)],'')
prop('throne',[(0,-10,96,20)],''); prop('weaponrack',[(0,-8,104,14)],''); prop('longtable',[(0,-14,160,26)],'')
q=Scene(); w,h=K.sheet('cookfire',[cookfire(k) for k in range(4)]); q.n('Cookfire','StaticBody2D',None,script=q.e(SC,WS+'prop.gd'),collision_layer=1,collision_mask=0); q.n('Sprite','Sprite2D',texture=q.e(TX,R+'cookfire.png'),hframes=4,scale=X2,position=Ve(0,-h),script=q.e(SC,WS+'mill_sails.gd'),speed='7.0'); q.n('Shape','CollisionShape2D',position=Ve(0,-18),shape=q.r('RectangleShape2D',size=Ve(96,30))); q.n('Fire','Node2D',script=q.e(SC,WS+'fire_glow.gd'),position=Ve(0,-36),scale=Ve(1.5,1.5)); q.save(f'{PRO}/cookfire.tscn')
K.thing('horngate','HornGate',[shutgate(0),shutgate(1)],WS+'village_gate.gd',(('PostWest',-60,-12,36,24),('PostEast',60,-12,36,24),('Door',0,-12,88,24)))
K.thing('keypost','KeyPost',[keypost(1),keypost(0)],WS+'key_post.gd',(('Shape',0,-6,24,12),),(14,-46,2,'Color(1, 0.82, 0.45, 0.4)'))
for k in range(4): n=f'grass_{k}'; K.pic.add(n,GRASSES[n],False); h=GRASSES[n].shape[0]; q=Scene(); q.n('HighGrass','Node2D',None,script=q.e(SC,WS+'high_grass.gd')); q.n('Sprite','Sprite2D',texture=q.e(TX,K.pic.path(n)),scale=X2,offset=Ve(0,-h/2)); q.save(f'{PRO}/{n}.tscn')
Image.fromarray(np.concatenate([wisp(k*1.05) for k in range(6)],1)).save(f'{GAME}/assets/effects/fx_calling.png')
# ------------------------------------------------------------------ inside of the hall, 640 x 360
o,L,T_,R_,B=hall_room(); Image.fromarray(o).save(f'{GAME}/{K.pic.dir}/hall_room.png'); [K.pic.add(n,p.get(n),False) for n in('furs_a','furs_b')]; K.pic.add('goldkey',goldkey(),False)
q=Scene(); q.n('Hall','Node2D',None,script=q.e(SC,WS+'house_room.gd'),exit_point=Ve(320,B*2-26),y_sort_enabled='true'); q.n('Room','Sprite2D',texture=q.e(TX,R+'hall_room.png'),centered='false',scale=X2,z_index=-10)
for n,x,y in(('furs_a',226,122),('furs_b',88,86)): q.n('F'+n[1:],'Sprite2D',texture=q.e(TX,K.pic.path(n)),position=Ve(x*2,y*2),scale=X2,z_index=-9)
q.n('Walls','StaticBody2D',collision_layer=1,collision_mask=0)
for i,(x,y,w,h) in enumerate(((320,T_*2-30,560,76),(L*2-24,220,64,320),(R_*2+24,220,64,320),(160,B*2+24,250,60),(480,B*2+24,250,60),(320,B*2+40,90,30),(L*2+18,B*2-6,40,30),(R_*2-18,B*2-6,40,30),(L*2+14,T_*2+14,30,24),(R_*2-14,T_*2+14,30,24))): q.n(f'Wall{i+1}','CollisionShape2D',parent='Walls',position=Ve(x,y),shape=q.r('RectangleShape2D',size=Ve(w,h)))
PP=lambda n:f'res://{PRO}/{n}.tscn'; VP=lambda n:f'res://scenes/props/village/{n}.tscn'
for n,f,x,y in(('Fire',PP('cookfire'),320,232),('Throne',PP('throne'),320,150),('Rack',PP('weaponrack'),490,140),('Table',PP('longtable'),170,268),('Barrel',VP('barrel'),104,166),('Barrel2',VP('barrel'),134,150),('Crate',VP('crate'),536,186),('Logs',VP('woodpile_small'),520,290)): q.n(n,inst=q.e(PS,f),position=Ve(x,y))
def look(n,x,y,label,text,r=44): q.n(n,'Node2D',script=q.e(SC,WS+'searchable.gd'),position=Ve(x,y),find_id=J('hall_'+n.lower()),label=J(label),text=J(text),reach=f'{r:.1f}')
look('Chair',330,166,'Look at the chair','One trunk, two tusks, worn smooth by a very large back. On the left side the dust is gone, as if somebody often leans over there.',34); look('Meal',170,282,'Look at the table','Bread, meat, a bowl of beans. All of it cut into very exact halves.'); look('Tools',490,150,'Look at the rack','Hammers and hooks. All of them clean. One has a flower scratched into the grip.')
q.n('GoldKey','Node2D',script=q.e(SC,WS+'treasure.gd'),position=Ve(262,142),thing=J('gold_key'),label=J('Reach behind the chair'),text=J('Behind the chair, in a crack of the wall, something is cold as ice. A golden key. Somewhere far away, somebody breathes in.'),again=J('Only the crack in the wall is left. It is still cold.'),goal=J('The golden key! The boat in the south-west goes back to the gold cave.'),reach='38.0')
q.n('Glow','Sprite2D',parent='GoldKey',texture=q.e(TX,'res://assets/effects/fx_glow.png'),position=Ve(0,-22),scale=Ve(1.6,1.6),modulate='Color(0.7, 0.62, 1, 0.4)'); q.n('Key','Sprite2D',parent='GoldKey',texture=q.e(TX,K.pic.path('goldkey')),position=Ve(0,-24),rotation='0.5')
q.n('Call','Node2D',script=q.e(SC,WS+'calling.gd'),position=Ve(236,150),gone_with=J('gold_key')); q.n('Chief','AnimatedSprite2D',script=q.e(SC,WS+'sleeper.gd'),position=Ve(456,262)); q.n('ChiefBody','StaticBody2D',position=Ve(456,254),collision_layer=1,collision_mask=0); q.n('Shape','CollisionShape2D',parent='ChiefBody',shape=q.r('RectangleShape2D',size=Ve(84,22)))
q.save('scenes/world/houses/camp_hall.tscn')
# ------------------------------------------------------------------ the level
S_=LevelScene(K,'Level5',level_id=J('level_5'),level_name=J('Last Hearth'),music=J('music_camp'),objective=J('Talk to the man by the road.'))
S_.ground(); S_.fill(skip=('chest','horngate','boat')); inst,look,ogre=S_.inst,S_.look,S_.ogre
inst('Gate',PP('horngate'),1592,92); inst('KeyPost',PP('keypost'),954,484,label=J('Take the gate key'),find_id=J('camp_key'))
inst('Chest',W_+'chest.tscn',1000,888,weapon_id=J('sword_earth')); inst('LilyFont',W_+'lily_font.tscn',275,138); inst('PotionRoad',W_+'pedestal_health.tscn',402,826); inst('PotionTwins',W_+'pedestal_mana.tscn',446,350); inst('PotionTent',W_+'pedestal_health.tscn',1190,130); inst('PotionYard',W_+'pedestal_health.tscn',1030,652)
look('StoneText',752,482,'camp_stone','Read the stone','One notch for every winter. After a few hundred the notches get careless. The last one is only half a line.',44); look('GardenText',1348,500,'camp_garden','Look at the garden','Cabbages and carrots, in very straight rows. Somebody here gets up early for this.',56)
X,Y=G(886,466); S_.s.n('HallDoor','Node2D',parent='World',script=S_.s.e(SC,WS+'house_door.gd'),position=Ve(X-12,Y),room=S_.s.e(PS,'res://scenes/world/houses/camp_hall.tscn'),title=J('The hall of the chief'))
# the boat back to the cave, and the flames that lead there once you have the golden key
n='boat'; K.pic.add(n,p.get(n),False); X,Y=G(516,892); S_.s.n('BoatPicture','Sprite2D',parent='World',texture=S_.s.e(TX,K.pic.path(n)),position=Ve(X,Y),offset=Ve(0,-18),scale=X2)
S_.node('Boat','travel.gd',480,870,needs=J('gold_key'),label=J('Row back to the gold cave'),shut_label=J('Look at the boat'),shut_text=J("The boatman's boat, hidden under the reeds. There is no reason to go back. Not yet."),to=J('res://scenes/world/level_4.tscn'),arrive=J('GoldSpot'),reach='56.0'); S_.mark('BoatSpot',462,856)
for i,(x,y) in enumerate(((820,506),(600,500),(470,470),(232,500),(196,640),(140,730),(160,846),(290,862),(396,862),(470,884))): S_.node(f'Call{i+1}','calling.gd',x,y,needs=J('gold_key'),until=J('secret'))
inst('Boatman','res://scenes/actors/npc.tscn',136,858,npc_id=J('npc_boatman_camp')); S_.s.n('Quest','Node',script=S_.s.e(SC,WS+'quest.gd'),quest_id=J('camp'),giver='NodePath("../World/Boatman")')
west=(104,440,650,800); terr=(180,200,500,372); hall=(640,430,1240,720); nw=(590,250,860,440); east=(1100,380,1560,680); north=(790,196,1660,420); tent=(840,20,1300,160)
ogre('RoadScout',208,560,west,170,(0,1),[(208,560),(196,650),(208,470)]); ogre('FireBrute',330,580,west,180,(1,0),(),'brute')
ogre('Terrace1',256,268,terr,150,(0,1)); ogre('Terrace2',300,268,terr,150,(-1,0),[(300,268),(236,300),(340,350)])
ogre('Yard1',664,352,nw,150,(1,.3)); ogre('Yard2',738,354,nw,150,(-1,0))
ogre('Hall1',800,512,hall,170,(-1,0),[(800,512),(720,522),(836,530)]); ogre('Hall2',936,534,hall,160,(1,0)); ogre('Hall3',984,520,hall,160,(0,1),[(984,520),(1040,500),(1056,420)])
ogre('Doorman',1040,386,hall,140,(0,1)); ogre('Watcher',1156,512,east,150,(0,1)); ogre('Gardener',1290,508,east,140,(-1,.5)); ogre('YardE',960,664,(780,580,1180,710),150,(1,0),[(960,664),(1100,646)])
ogre('East1',1494,440,east,170,(0,1),[(1494,440),(1420,520),(1476,350)]); ogre('River',1510,712,(1100,596,1620,900),160,(0,-1),[(1510,712),(1370,768)])
ogre('North1',1000,236,north,170,(0,1),[(1000,236),(860,236)]); ogre('North2',1240,272,north,170,(1,0),[(1240,272),(1090,244)]); ogre('North3',1420,268,north,170,(1,0),[(1420,268),(1570,244)])
ogre('Tent1',1000,116,tent,150,(-1,0)); ogre('Tent2',1140,142,tent,140,(-1,-.4))
S_.end('scenes/world/level_5.tscn',64,884)
