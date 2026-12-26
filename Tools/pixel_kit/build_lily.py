"""Level 2, the secret place: the lily grave behind the golden door. The plan comes from design_lily.py, which the owner approved as a picture.
Running it overwrites scenes/world/secret_1.tscn, scenes/props/lily and assets/environment/lily. Run build_camp.py and build_cave.py first."""
from place_scene import *; from design_lily import *
p=plan(); p.report(); K=Kit(p,'lily',greystone(atlas_of('path'))); PRO=K.dir; R=K.R; wd=K.wd; prop=K.prop; PP=lambda n:f'res://{PRO}/{n}.tscn'
prop('knight',[(0,-24,420,44)],'house',False); prop('deadtree',[(-14,-16,110,30)],'round',True); prop('vinecave',[(-52,-22,64,40),(52,-22,64,40),(0,-44,80,16)],'')
for n in('signpillar_a','signpillar_b'): prop(n,[(0,-18,wd(n)*.92,34)],'house',True)
# the shrine: you walk up its steps, so it is sorted by its back edge
K.pic.add('shrine',p.get('shrine'),False); h=K.pic.get('shrine').shape[0]; q=Scene(); q.n('Shrine','StaticBody2D',None,collision_layer=1,collision_mask=0); q.n('Sprite','Sprite2D',texture=q.e(TX,K.pic.path('shrine')),scale=X2,position=Ve(0,-h+84)); [q.n(n,'CollisionShape2D',position=Ve(x,y),shape=q.r('RectangleShape2D',size=Ve(w,h_))) for n,x,y,w,h_ in(('Back',0,-6,206,14),('West',-76,22,52,56),('East',74,22,66,56))]; q.save(f'{PRO}/shrine.tscn')
S_=LevelScene(K,'Secret1',fixed_weather=J('none'),level_id=J('secret'),level_name=J('The Lily Grave'),music=J('music_ruins'),objective=J('Follow the flames.'))
# the upper stairs do not lead into the arena: rock between the two
cut=np.zeros_like(p.Vw); cut[0:int(round(300*G_)),int(round(958*G_)):int(round(992*G_))+1]=True
S_.ground(None,cut); S_.fill(skip={'shrine','chest','swirls'}|{f'wisp_{i}' for i in range(20)}); inst,look,node=S_.inst,S_.look,S_.node
for x,y,n in((960,96,'rock_big'),(980,150,'rock_tall'),(966,204,'rock_big'),(986,244,'rock_a')): inst(f'Block{y}',f'res://scenes/props/village/{n}.tscn',x,y)
n='swirls'; K.pic.add(n,p.get(n),False); X,Y=G(1342,196); S_.s.n('Swirls','Sprite2D',parent='World',texture=S_.s.e(TX,K.pic.path(n)),position=Ve(X,Y+2),offset=Ve(0,-K.pic.get(n).shape[0]/2),scale=X2,script=S_.s.e(SC,WS+'cold_light.gd'))
X,Y=G(1484,772); S_.s.n('Shrine',parent='World',inst=S_.s.e(PS,PP('shrine')),position=Ve(X,Y-84)); S_.s.n('Chest',parent='World',inst=S_.s.e(PS,W_+'chest.tscn'),position=Ve(X-8,Y-62),outfit_id=J('lily'),weapon_id=J(''))
i0,j,w,k,*_=p.stairs[3]; gx,gy=((i0+(w-1)/2)*32,j*32+8); S_.s.n('ArenaGrille',parent='World',inst=S_.s.e(PS,'res://scenes/props/keep/grille.tscn'),position=Ve(gx,gy))
S_.node('Gate','lily_exit.gd',1400,626); S_.s.n('Door','Marker2D',parent='World/Gate')
inst('Knight0' if 0 else 'LilyKnight','res://scenes/actors/ogres/lily_knight.tscn',1342,244,passive='true',**S_.room((1080,212,1604,322))); S_.mark('BossStart',1310,436)
a,b=G(1090,214); c,d=G(1600,322); S_.s.n('BossFight','Node',script=S_.s.e(SC,WS+'boss_fight.gd'),boss='NodePath("../World/LilyKnight")',entry='NodePath("../World/ArenaGrille")',exit='NodePath("../World/ArenaGrille")',ring=f'Rect2({a}, {b}, {c-a}, {d-b-24})',reward=J('scythe'),talk_id=J('lily_knight'))
for i,(x,y) in enumerate(((160,850),(300,770),(436,700),(200,350),(390,340),(180,484),(590,384),(556,262),(620,700),(840,694),(906,590),(930,500),(1060,484),(1200,470),(1262,430),(1366,430),(1236,300),(1400,300),(1386,592))): node(f'Call{i+1}','calling.gd',x,y,until=J('secret'))
inst('LilyFont',W_+'lily_font.tscn',506,516); inst('PotionTree',W_+'pedestal_health.tscn',590,470); inst('PotionTop',W_+'pedestal_health.tscn',846,140); inst('PotionRoad',W_+'pedestal_mana.tscn',1040,452)
look('TreeText',300,404,'lily_tree','Look at the tree','No leaf, no bird, no beetle. But the bark is warm. Somebody leaned here for a very long time.',60); look('SignText',130,418,'lily_sign','Read the pillar','"He came to everyone, and he came gently. Here we keep his flowers, until the next one."',60); look('StatueText',866,150,'lily_view','Look around','No wind. No birds. This is not the ogre king\'s land any more. The door led much further than the length of a cave.',40)
def soul(name,kind,x,y,room,sight): inst(name,'res://scenes/actors/enemy.tscn',x,y,enemy_id=J(kind),sight=f'{sight:.1f}',**S_.room(room))
soul('Wanderer1','hollow_wanderer',520,470,(180,300,700,540),150); soul('Wisp1','lost_wisp',600,360,(180,280,720,540),170); soul('Wanderer2','hollow_wanderer',1060,700,(840,640,1300,800),150); soul('Wisp2','lost_wisp',1230,700,(840,640,1420,800),170); soul('Guardian','spectral_guardian',1120,480,(880,400,1420,540),170); soul('Wisp3','lost_wisp',900,440,(850,300,1100,540),170)
S_.end('scenes/world/secret_1.tscn',56,900,90,'0.93, 0.9, 1, 1, 0.76, 0.72, 0.95, 1, 1, 1, 1, 1',False)
