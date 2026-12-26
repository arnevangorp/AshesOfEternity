"""Level 3, place 2: the horned fortress with the throne hall and the mini boss. The plan comes from design_fort.py.
Running it overwrites scenes/world/level_7.tscn, scenes/props/fort and assets/environment/fort. Run build_field.py first."""
from place_scene import *; from design_fort import *
p=plan(); p.report(); assert not p.bad,p.bad
K=Kit(p,'fort',None,[('earth','res://assets/environment/field/terrain_earth.png',8,8,False),('wall','res://'+KEEP+'/terrain_wall.png',8,6,False),('floor','res://'+KEEP+'/terrain_floor.png',8,8,False)]); PRO=K.dir; R=K.R; wd=K.wd; prop=K.prop; PP=lambda n:f'res://{PRO}/{n}.tscn'; KP='res://scenes/props/keep/'
for n in('horntower_a','horntower_b','horntower_c'): prop(n,[(-6,-20,wd(n)*.72,38)],'house',True)
for n in('stoneogre_a','stoneogre_b'): prop(n,[(0,-14,108,26)],'soft')
for n in('cypress_a','cypress_b'): prop(n,[(0,-6,18,10)],'round')
prop('hedge_a',[(0,-12,96,20)],'soft'); prop('hedge_b',[(0,-12,60,20)],'soft'); prop('hedge_c',[(0,-12,44,18)],'soft'); prop('bench2',[(0,-8,80,12)],'soft')
prop('feasthall',[(0,-14,574,28)],'house'); prop('anvil',[(0,-8,40,14)],'round'); prop('effigy',[(0,-6,20,10)],'round'); prop('goldcolumn',[(-4,-12,62,22)],'round',True); prop('kingseat',[(0,-30,216,54)],'')
for n in('stall_a','stall_b','stall_c'): prop(n,[(0,-22,wd(n)*.92,40)],'house')
def moving(name,frames,box,speed,fire=None,shadow='round'):
    w,h=K.sheet(name,frames); q=Scene(); q.n(name.title(),'StaticBody2D',None,script=q.e(SC,WS+'prop.gd'),collision_layer=1,collision_mask=0,**({'shadow':J(shadow)} if shadow and 0 else {})); q.n('Sprite','Sprite2D',texture=q.e(TX,R+name+'.png'),hframes=len(frames),scale=X2,position=Ve(0,-h),script=q.e(SC,WS+'mill_sails.gd'),speed=speed); q.n('Shape','CollisionShape2D',position=Ve(*box[:2]),shape=q.r('RectangleShape2D',size=Ve(*box[2:]))); fire and q.n('Fire','Node2D',script=q.e(SC,WS+'fire_glow.gd'),position=Ve(*fire),scale=Ve(1.3,1.3)); q.save(f'{PRO}/{name}.tscn')
moving('fountain',[fountain(k) for k in range(6)],(0,-46,206,72),'8.0'); moving('forge',[forge(k) for k in range(4)],(0,-14,116,26),'7.0',(0,-40))
K.thing('gatehouse','Gatehouse',[gatehouse(0),gatehouse(1)],WS+'bar_gate.gd',(('PostWest',-124,-14,110,28),('PostEast',124,-14,110,28),('Door',0,-14,140,28)))
K.thing('exitdoor','ExitDoor',[exitdoor(0),exitdoor(1)],WS+'village_gate.gd',(('PostWest',-56,-12,34,24),('PostEast',56,-12,34,24),('Door',0,-12,80,24)))
K.pic.add('lowdoor',lowdoor(),False)
S_=LevelScene(K,'Level7',level_id=J('level_7'),level_name=J('The Horned Fortress'),music=J('music_keep'),objective=J('Talk to the captain by the bridge.'))
S_.ground(); S_.fill(skip={'gatehouse_0','exitdoor_0','cell_back','chest','lowdoor'}); inst,look,ogre,node=S_.inst,S_.look,S_.ogre,S_.node
inst('FortGate',PP('gatehouse'),605,828); inst('Gate',PP('exitdoor'),1566,112); inst('Chest',W_+'chest.tscn',1586,620,weapon_id=J('war_hammer'))
X,Y=G(1214,590); S_.s.n('LowDoor','Sprite2D',parent='Decals',texture=S_.s.e(TX,K.pic.path('lowdoor')),position=Ve(X,Y-60),scale=X2)
node('WayIn','passage.gd',1412,638,to='NodePath("../InsideSpot")'); S_.mark('InsideSpot',1214,616); node('WayOut','passage.gd',1214,598,to='NodePath("../OutsideSpot")'); S_.mark('OutsideSpot',1412,664)
for (x,n),who in zip(CELLS,('npc_cell_a','npc_cell_b','npc_cell_c','npc_cell_d')): inst(n,KP+'cell.tscn',x,347,npc_id=J(who))
inst('CellKey','res://scenes/props/camp/keypost.tscn',756,204,find_id=J('fort_key'),label=J('Take the key of the cells'))
i0,j,w,k,*_=p.stairs[4]; gx,gy=((i0+(w-1)/2)*32,j*32+8); S_.s.n('StairGrille',parent='World',inst=S_.s.e(PS,KP+'grille.tscn'),position=Ve(gx,gy))
inst('Captain','res://scenes/actors/npc.tscn',196,868,npc_id=J('npc_captain')); S_.s.n('Quest','Node',script=S_.s.e(SC,WS+'quest.gd'),quest_id=J('fortress'),giver='NodePath("../World/Captain")')
hall=(1056,152,1636,322); inst('Morr','res://scenes/actors/ogres/throne_keeper.tscn',1330,172,passive='true',on_throne='true',**S_.room(hall)); S_.mark('BossStart',1290,452)
a,b=G(1060,156); c,d=G(1630,318); S_.s.n('BossFight','Node',script=S_.s.e(SC,WS+'boss_fight.gd'),boss='NodePath("../World/Morr")',entry='NodePath("../World/StairGrille")',exit='NodePath("../World/StairGrille")',ring=f'Rect2({a}, {b}, {c-a}, {d-b})',reward=J('halberd'),talk_id=J('throne_keeper'))
inst('LilyFont',W_+'lily_font.tscn',1170,494); inst('PotionRoad',W_+'pedestal_health.tscn',1540,610); inst('PotionYard',W_+'pedestal_health.tscn',870,620); inst('PotionCells',W_+'pedestal_mana.tscn',720,376); inst('PotionGarden',W_+'pedestal_health.tscn',930,240); inst('PotionForge',W_+'pedestal_health.tscn',1040,480)
look('FountainText',470,224,'fort_fountain','Look at the fountain','Coins on the floor of the basin. Every one of them was a wish. The oldest ones say the same thing as the new ones.',64); look('EffigyText',1080,700,'fort_effigy','Look at the straw men','Somebody has painted a smile on one of them. It has been hit less than the others.',50) ; look('ForgeText',1080,452,'fort_forge','Look at the forge','No swords. Nails, hinges, a very small spoon.',50); look('HallText',900,190,'fort_hall','Look into the hall','Bread, meat, a hundred cups. The dust on the plates is as old as the plates. Every evening they still lay the table for the King.',60)
road=(220,846,1420,920); bend=(1400,560,1660,860); yard=(210,560,1294,732); two=(150,350,900,478); forge_=(880,424,1340,516); gard=(230,120,990,264)
ogre('Gate1',500,880,road,160,(-1,.2),(),'spear'); ogre('Gate2',720,880,road,160,(1,.2),(),'spear'); ogre('Road1',1010,890,road,160,(1,0),[(1010,890),(1240,884)]); ogre('Bend1',1480,740,bend,160,(0,1),[(1480,740),(1440,820)])
ogre('Yard1',420,686,yard,160,(-1,0),[(420,686),(260,704),(540,690)]); ogre('Yard2',700,690,yard,160,(-1,0),(),'spear'); ogre('Drill1',1010,692,yard,140,(0,-1)); ogre('Drill2',1160,696,yard,140,(-1,-.4),(),'spear'); ogre('YardBrute',900,664,yard,160,(-1,0),[(900,664),(760,680)],'brute')
ogre('Jail1',400,408,two,160,(1,0),[(400,408),(600,408)],'spear'); ogre('Jail2',250,420,two,150,(0,-1)); ogre('Jailer',800,420,two,160,(-1,0),(),'palace')
ogre('Forge1',1130,492,forge_,150,(-1,0),[(1130,492),(960,480)]); ogre('Forge2',1240,470,forge_,150,(0,1),(),'spear')
ogre('Garden1',330,212,gard,150,(1,0),[(330,212),(260,240)]); ogre('Garden2',610,226,gard,150,(-1,0),[(610,226),(720,232)],'spear'); ogre('Feast1',900,218,gard,160,(-1,.2),(),'palace')
S_.end('scenes/world/level_7.tscn',28,896,60)
