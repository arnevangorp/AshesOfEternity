"""Level 4, place 2: inside the palace. The plan comes from design_palace.py, the walls from castle.py.
Running it overwrites scenes/world/palace.tscn, scenes/props/palace and assets/environment/palace. Run build_bridge.py first."""
import os; os.environ['PLACE']='120x62x2.16'
from place_scene import *; from design_palace import *
p=plan(); p.report()
K=Kit(p,'palace',None); PRO=K.dir; R=K.R; wd=K.wd; prop=K.prop; PP=lambda n:f'res://{PRO}/{n}.tscn'; KP='res://scenes/props/keep/'
fire=lambda x,y,s:(lambda q,h:q.n('Fire','Node2D',script=q.e(SC,WS+'fire_glow.gd'),position=Ve(x,y),scale=Ve(s,s)))
for n in('bunk_a','bunk_b','bunk_c'): prop(n,[(0,-22,92,42)],'soft')
for n in('shelf_a','shelf_b','shelf_c'): prop(n,[(0,-10,wd(n)*.94,20)],'soft')
for n in('cratepile_a','cratepile_b'): prop(n,[(0,-14,90,26)],'soft')
for n in('sack_a','sack_b'): prop(n,[(0,-8,30,14)],'round')
prop('spears',[(0,-8,84,16)],'soft'); prop('armorrow',[(0,-8,136,14)],'soft'); prop('smithtable',[(0,-16,96,28)],'soft'); prop('eattable',[(0,-16,96,28)],'soft'); prop('feasttable',[(0,-38,316,70)],'soft'); prop('bench_long',[(0,-8,112,12)],'soft')
prop('stairpost',[(0,-10,48,18)],'soft'); prop('bigthrone',[(0,-52,250,100)],'')
def moving(name,frames,box,speed,fire=None):
    w,h=K.sheet(name,frames); q=Scene(); q.n(name.title(),'StaticBody2D',None,script=q.e(SC,WS+'prop.gd'),collision_layer=1,collision_mask=0); q.n('Sprite','Sprite2D',texture=q.e(TX,R+name+'.png'),hframes=len(frames),scale=X2,position=Ve(0,-h),script=q.e(SC,WS+'mill_sails.gd'),speed=speed); q.n('Shape','CollisionShape2D',position=Ve(*box[:2]),shape=q.r('RectangleShape2D',size=Ve(*box[2:]))); fire and q.n('Fire','Node2D',script=q.e(SC,WS+'fire_glow.gd'),position=Ve(*fire),scale=Ve(1.3,1.3)); q.save(f'{PRO}/{name}.tscn')
K.thing('greatgate','GreatGate',[greatgate(0),greatgate(1)],WS+'push_gate.gd',(('PostWest',-110,-14,72,28),('PostEast',110,-14,72,28),('Door',0,-14,148,28)))
K.thing('seagate','SeaGate',[seagate(0),seagate(1)],WS+'village_gate.gd',(('PostWest',-82,-10,56,20),('PostEast',82,-10,56,20),('Door',0,-10,108,20)))
K.thing('winch','Winch',[winch(k) for k in range(5)],WS+'winch.gd',(('Shape',0,-10,88,18),),(0,-52,1.6,'Color(1, 0.8, 0.45, 0.28)'))
K.thing('widebars','WideBars',[widebars(k) for k in range(5)],WS+'grille.gd',(('Shape',0,-10,256,22),))
S_=LevelScene(K,'Palace',level_id=J('palace'),level_name=J("Gorath's Palace"),music=J('music_keep'),objective=J('Talk to the old servant.'),fixed_weather=J('none'),end_film=J('sea'))
N=S_.s.n; e=S_.s.e
# the building itself: the painted plan cut into tiles
atlas,cells,n=p.sheet_tiles(p.o); Image.fromarray(np.repeat(np.repeat(atlas,2,0),2,1)).save(f'{GAME}/{K.pic.dir}/castle.png'); print('different tiles',n,'of',len(cells))
ts=['[gd_resource type="TileSet" load_steps=3 format=3]\n',f'[ext_resource type="Texture2D" path="{R}castle.png" id="1"]','\n[sub_resource type="TileSetAtlasSource" id="a0"]\nresource_name = "castle"\ntexture = ExtResource("1")\ntexture_region_size = Vector2i(32, 32)']+[f'{i%64}:{i//64}/0 = 0' for i in range(n)]+['\n[resource]\ntile_size = Vector2i(32, 32)\nsources/0 = SubResource("a0")']; open(f'{GAME}/{K.pic.dir}/castle.tres','w').write('\n'.join(ts)+'\n')
from level_kit import pack
N('Ground','Node2D',z_index=-20); N('Castle','TileMapLayer',parent='Ground',tile_set=e('TileSet',R+'castle.tres'),tile_map_data=pack(cells),collision_enabled='false'); N('Decals','Node2D',z_index=-10); N('Walls','StaticBody2D',collision_layer=1,collision_mask=0); N('World','Node2D',y_sort_enabled='true')
sol=p.solids(); print('wall boxes',len(sol))
for i,(x,y,w,h) in enumerate(sol): N(f'W{i+1}','CollisionShape2D',parent='Walls',position=Ve(x+w/2,y+h/2),shape=S_.s.r('RectangleShape2D',size=Ve(w,h)))
S_.fill(skip={'cell_back','cell_bars','winch','greatgate_0'}); inst,look,ogre,node=S_.inst,S_.look,S_.ogre,S_.node
inst('GreatGate',PP('greatgate'),525,796); inst('Gate',PP('seagate'),SEA[0],SEA[1])
for x,y,nm in WINCH: inst(nm,PP('winch'),x,y+1)
for (x,nm),who in zip(CELLS,('npc_cell_e','npc_cell_f','npc_cell_g')): inst(nm,KP+'cell.tscn',x,331,npc_id=J(who))
inst('CellKey','res://scenes/props/camp/keypost.tscn',1016,824,find_id=J('palace_key'),label=J('Take the key of the cells'))
inst('StairBars',PP('widebars'),1447,621); inst('Servant','res://scenes/actors/npc.tscn',250,822,npc_id=J('npc_steward')); N('Quest','Node',script=e(SC,WS+'quest.gd'),quest_id=J('palace'),giver='NodePath("../World/Servant")')
S_.mark('BossStart',1447,662); S_.mark('KingSpot',1442,392)
hall=(1180,196,1704,432); inst('King','res://scenes/actors/ogres/gorath.tscn',*KINGFOOT,passive='true',on_throne='true',two_lives='true',**S_.room(hall)); a,b=G(1200,232); c,d=G(1690,400)
N('BossFight','Node',script=e(SC,WS+'king_fight.gd'),boss='NodePath("../World/King")',entry='NodePath("../World/StairBars")',exit='NodePath("../World/StairBars")',ring=f'Rect2({a}, {b}, {c-a}, {d-b})',talk_id=J('king'))
node('WayOut','travel.gd',56,800,label=J('Go outside'),to=J('res://scenes/world/level_8.tscn'),arrive=J('DoorSpot'),reach='34.0',sound=J('ui_select'))
inst('LilyFont',W_+'lily_font.tscn',1300,650); inst('PotionStairsA',W_+'pedestal_health.tscn',1580,640); inst('PotionStairsB',W_+'pedestal_mana.tscn',1620,640); inst('PotionHall',W_+'pedestal_health.tscn',690,812); inst('PotionStore',W_+'pedestal_health.tscn',404,196); inst('PotionFeast',W_+'pedestal_health.tscn',1000,176); inst('PotionForge',W_+'pedestal_mana.tscn',900,498); inst('PotionCellar',W_+'pedestal_health.tscn',1400,840)
look('TableText',812,236,'palace_table','Look at the table','One place is laid with a gold spoon, one with a very small silver one. Nobody has sat in either.',70); look('BedText',444,546,'palace_beds','Look at the beds','They are made so well that you could bounce a coin on them. Nobody has slept in them. They only lie there.',44); look('ShelfText',1356,770,'palace_shelf','Look at the shelf','Medicine. Every bottle is full. It says so on a card: does not help either.',44); look('ThroneText',1330,262,'palace_throne','Look at the window behind the throne','From here you can see the whole island. There is a mark on the glass where somebody leans his forehead.',40)
h_=(300,798,790,850); ring_=(64,616,846,674); up=(64,336,848,372); left=(64,336,124,674); mid=(800,344,850,672); beds=(174,446,746,544); feast=(614,136,1022,256); store=(204,136,462,234); smith=(894,478,1176,554); road=(860,628,1658,674); arm=(866,752,1184,846); cel=(1266,752,1596,846); east=(1058,146,1104,392)
ogre('Hall1',400,826,h_,150,(-1,0),(),'palace'); ogre('Hall2',650,828,h_,150,(-1,0),(),'spear')
ogre('Ring1',300,648,ring_,160,(1,0),[(300,648),(700,648)],'spear'); ogre('Ring2',92,480,left,150,(0,1),[(92,480),(92,380),(92,600)]); ogre('Jailer',330,356,up,165,(1,0),[(330,356),(640,356)],'palace')
ogre('Beds1',400,510,beds,150,(-1,0),(),'raider'); ogre('Beds2',600,512,beds,150,(1,0),[(600,512),(490,512)],'spear'); ogre('Beds3',710,520,beds,140,(0,1),(),'brute')
ogre('Feast1',690,240,feast,160,(1,0),(),'raider'); ogre('Feast2',950,240,feast,160,(-1,0),(),'brute'); ogre('Feast3',930,160,feast,150,(0,1),(),'spear'); ogre('Store1',400,214,store,150,(-1,0),(),'raider')
ogre('East1',1080,280,east,160,(0,1),[(1080,280),(1080,370)],'palace'); ogre('Smith1',976,540,smith,150,(1,0),(),'raider'); ogre('Smith2',1090,528,smith,150,(-1,0),(),'brute')
ogre('Road1',1000,652,road,165,(-1,0),[(1000,652),(1180,652)],'spear'); ogre('Stairs1',1350,650,road,170,(-1,.2),(),'palace'); N_=S_.s.nodes; N_[-1]=N_[-1]+'leaves_outfit = "highorc"\n';      # his armor, always
ogre('Stairs2',1540,650,road,170,(-1,.2),(),'palace')
ogre('Arms1',1090,800,arm,150,(-1,0),[(1090,800),(940,800)],'spear'); ogre('Cellar1',1450,800,cel,150,(0,-1),(),'raider')
S_.end('scenes/world/palace.tscn',70,826,70,'0.62, 0.55, 0.8, 1, 0.9, 0.62, 0.36, 1, 0.5, 0.45, 0.7, 1')
