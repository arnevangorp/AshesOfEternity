"""Level 2, room 1: The Gold Cave, a wooden fortress with the cave behind it. The plan comes from design_cave.py, which the owner approved as a picture.
Running it overwrites scenes/world/level_4.tscn, scenes/props/cave and assets/environment/cave. Run build_camp.py first: huts, grass and the flames come from there."""
from place_scene import *; from design_cave import *
p=plan(); p.report(); K=Kit(p,'cave'); PRO=K.dir; R=K.R; wd=K.wd; prop=K.prop; PP=lambda n:f'res://{PRO}/{n}.tscn'
prop('logtower',[(0,-24,wd('logtower')*.78,40)],'house',True); prop('cavemouth',[(-78,-22,86,40),(78,-22,86,40),(0,-44,120,16)],'')
for n,b in(('crystal_a',58),('crystal_b',52),('crystal_c',62)): prop(n,[(0,-9,b,16)],'round')
for n,b in(('goldpile_a',58),('goldpile_b',80)): prop(n,[(0,-8,b,12)],'soft')
prop('goldtable',[(0,-10,78,16)]); prop('orecart',[(0,-9,92,16)]); prop('mineframe',[(-78,-7,16,12),(78,-7,16,12)],'')
prop('firebowl',[(0,-9,40,16)],'round',False,lambda q,h:q.n('Fire','Node2D',script=q.e(SC,WS+'fire_glow.gd'),position=Ve(-2,-72)))
K.thing('biggate','FortGate',[biggate(False),biggate(True)],WS+'bar_gate.gd',(('PostWest',-86,-12,64,24),('PostEast',86,-12,64,24),('Door',0,-12,108,24)))
K.thing('cavebars','CaveBars',[cavebars(k) for k in range(5)],WS+'cave_bars.gd',(('Shape',0,-10,118,20),))
K.thing('logbar','RoadGate',[logbar(0),logbar(1)],WS+'road_gate.gd',(('Door',-2,-66,22,150),))
# the golden door: its foot is the sill, the steps lie in front of it so that you stand on them
K.pic.add('golddoor',p.get('golddoor'),False); h=PIC_H=K.pic.get('golddoor').shape[0]; q=Scene(); q.n('GoldDoor','StaticBody2D',None,collision_layer=1,collision_mask=0); q.n('Sprite','Sprite2D',texture=q.e(TX,K.pic.path('golddoor')),scale=X2,position=Ve(0,-h+56)); q.n('Shape','CollisionShape2D',position=Ve(0,-10),shape=q.r('RectangleShape2D',size=Ve(330,20))); [q.n(n,'CollisionShape2D',position=Ve(x,16),shape=q.r('RectangleShape2D',size=Ve(50,24))) for n,x in(('PillarWest',-168),('PillarEast',168))]; q.save(f'{PRO}/golddoor.tscn')
S_=LevelScene(K,'Level4',dry='Array[Rect2]([Rect2(1400, 230, 1750, 610), Rect2(1560, 100, 1590, 140), Rect2(1960, 20, 1180, 90)])',level_id=J('level_4'),level_name=J('The Gold Cave'),music=J('music_camp'),objective=J('Talk to the woman by the road.'))
S_.ground(p.cave_walk,p.band_grid); S_.fill(skip={'golddoor','logbar','biggate'}|{f'wisp_{i}' for i in range(12)},under=p.under); inst,look,ogre,node=S_.inst,S_.look,S_.ogre,S_.node
inst('FortGate',PP('biggate'),384,558); inst('Gate',PP('logbar'),1640,482); X,Y=G(1500,238); S_.s.n('GoldDoor',parent='World',inst=S_.s.e(PS,PP('golddoor')),position=Ve(X,Y-56))
inst('CaveBars',PP('cavebars'),735,489); inst('CaveKey','res://scenes/props/camp/keypost.tscn',520,350,find_id=J('cave_key'),label=J('Take the key of the cave'))
node('WayIn','passage.gd',735,484,to='NodePath("../InsideSpot")'); S_.mark('InsideSpot',900,234); node('WayOut','passage.gd',900,220,to='NodePath("../OutsideSpot")'); S_.mark('OutsideSpot',735,504)
node('SecretDoor','travel.gd',1500,218,needs=J('gold_key'),label=J('Open the golden door'),shut_label=J('Look at the golden door'),shut_text=J('Gold, and cold as ice. The lock is as big as a head, and there is no key. When you hold your breath, something behind the door goes on breathing.'),to=J('res://scenes/world/secret_1.tscn'),reach='64.0',sound=J('shrine')); S_.mark('GoldSpot',1500,252)
for i,(x,y) in enumerate(((930,674),(816,640),(800,560),(684,520),(826,262),(1010,262),(1190,300),(1290,262),(1400,290),(1430,262),(1570,262))): node(f'Call{i+1}','calling.gd',x,y,until=J('secret'))
inst('Weaver','res://scenes/actors/npc.tscn',128,880,npc_id=J('npc_weaver_cave')); PR='res://scenes/actors/prisoner.tscn'; inst('Miner1',PR,1104,140,npc_id=J('npc_miner_a')); inst('Miner2',PR,832,378,npc_id=J('npc_miner_b')); inst('Miner3',PR,1604,292,npc_id=J('npc_miner_c'))
S_.s.n('Quest','Node',script=S_.s.e(SC,WS+'quest.gd'),quest_id=J('cave'),giver='NodePath("../World/Weaver")')
inst('Chest',W_+'chest.tscn',1290,730,weapon_id=J('mace')); inst('LilyFont',W_+'lily_font.tscn',1086,536); inst('PotionPond',W_+'pedestal_health.tscn',150,640); inst('PotionFort',W_+'pedestal_health.tscn',590,470); inst('PotionCave',W_+'pedestal_health.tscn',1420,420); inst('PotionLedge',W_+'pedestal_mana.tscn',1286,130)
look('RingText',1086,556,'cave_ring','Look at the stones','A round floor, much older than the fortress. The ogres built their fences around it, not over it. As if they were asked to.',44) if 0 else None
look('CartText',1250,266,'cave_cart','Look at the cart','Gold, heaped up like potatoes. Nobody has bought anything with it for a thousand years.',46); look('BoardText',1290,692,'cave_board','Look at the rock','Deep cuts, all at the height of a neck. Below them somebody practised something else: very small, careful flowers.',56)
west=(6,250,240,590); fort=(110,268,640,556); road=(780,590,1180,800); ring=(1160,600,1440,770); hill=(1440,400,1636,780); pond=(420,740,880,860)
ogre('WestGuard',40,470,west,150,(0,1),[(40,470),(66,360),(96,322),(66,360),(40,470),(44,560)]); ogre('Fort1',290,352,fort,150,(1,0),[(290,352),(250,320),(270,390)]); ogre('Fort2',320,408,fort,150,(1,.2)); ogre('FortBrute',446,366,fort,170,(-1,0),(),'brute'); ogre('Fort3',560,420,fort,150,(0,1),[(560,420),(470,410)])
ogre('Bridge',800,752,road if 0 else (700,600,1180,840),160,(-1,0),[(800,752),(900,710)]); ogre('Mouth',756,520,(660,490,960,600),150,(0,1),[(756,520),(870,544)]); ogre('Road',1050,716,road,160,(1,0),[(1050,716),(1150,766)])
ogre('Drill1',1236,704,ring,140,(1,0)); ogre('Drill2',1348,704,ring,140,(-1,.3)); ogre('Hill1',1560,690,hill,160,(0,1),[(1560,690),(1500,736),(1578,620)]); ogre('Hill2',1564,500,hill,160,(0,1),[(1564,500),(1580,560)])
high=(770,206,1640,300); low=(800,316,1600,436); up=(1080,104,1326,156)
ogre('Cave1',990,250,high,150,(1,0),[(990,250),(1130,240)]); ogre('Cave2',1190,138,up,140,(-1,.2)); ogre('Cave3',1470,284,high,150,(1,0),[(1470,284),(1230,284)]); ogre('Cave4',1070,416,low,150,(-1,0),[(1070,416),(900,390)]); ogre('Cave5',1370,390,low,150,(-1,.2))
S_.end('scenes/world/level_4.tscn',56,896)
