"""Third island, level 1, place 1: The Shore. The plan comes from design_hollow1.py, which the owner approved as a picture.
Running it overwrites scenes/world/hollow_1.tscn, scenes/props/hollow and assets/environment/hollow."""
import os; os.environ['PLACE']='104x104x1.9'
import design_hollow1 as D1; from hollow_level import *; from design_hollow1 import *; import hollow_homes as HH
POTS=[('LilyFont','lily_font',1010,400),('PotionBeach','pedestal_health',1110,1290),('PotionBoards','pedestal_mana',870,1190),('PotionWest','pedestal_health',560,528),('PotionEast','pedestal_health',1500,668),('PotionTop','pedestal_mana',1390,232)]
FOLK=[('Keeper',1180,1086,'npc_you_keeper'),('Echo',960,540,'npc_you_echo'),('Real',1160,436,'npc_you_false'),('Counter',740,900,'npc_you_sitter')]
SCENE='res://scenes/actors/hollow/'
def more(s):
    for n,_,x,y in POTS: reserve(s,x,y,28,34,n)
    for n,x,y,_ in FOLK: reserve(s,x,y,26,56,n)
def strip(L,w):
    """grid points along a line: boards you can walk on"""
    m=np.zeros((TH+1,TW+1),bool)
    for (a,b),(c,d) in zip(L,L[1:]):
        for t in np.linspace(0,1,40):
            x,y=a+(c-a)*t,b+(d-b)*t
            for j in range(TH+1):
                for i in range(TW+1): m[j,i]|=abs(i*T/S-x)<9 and abs(j*T/S-y)<w
    return m
def lampframes():
    """a lantern that is out, and one that burns"""
    a=trim(lantern(False)); o=a.copy(); r,g,b=[o[...,i].astype(int) for i in range(3)]; m=(o[...,3]>0)&(g>110)&(g-r>30); v=(g[m]/255.)[:,None]; o[m,:3]=(np.array((62,60,104))*(.5+v*.6)).astype(np.uint8); return [o,a]
def props(K):
    fr=lampframes(); w,h=K.sheet('questlamp',fr); q=Scene(); q.n('Lantern','StaticBody2D',None,script=q.e(SC,WS+'hollow/lantern.gd'),collision_layer=1,collision_mask=0); q.n('Sprite','Sprite2D',texture=q.e(TX,K.pic.path('questlamp')),hframes=2,scale=X2,position=Ve(0,-h)); q.n('Shape','CollisionShape2D',position=Ve(-14,-5),shape=q.r('RectangleShape2D',size=Ve(14,10))); q.save(f'{K.dir}/questlamp.tscn')
    K.thing('waygate','WayGate',[trim(waygate(0)),trim(waygate(1))],WS+'hollow/way_gate.gd',(('PostWest',-100,-12,48,24),('PostEast',100,-12,48,24),('Back',0,-86,150,20),('Door',0,-12,152,24)))
def common(p): return {**pyboxes(p),'gate_a':[(-60,-10,40,18),(60,-10,40,18)],'gate_b':[(-46,-10,32,18),(46,-10,32,18)],'colonnade':[(0,-10,int(p.get('colonnade').shape[1]*1.85),18)],'banner':[(-22,-5,12,8)],'lamp':[(-14,-5,14,10)],'lamp_f':[(14,-5,14,10)]}
if __name__=='__main__':
    HH.build(); Hollow.more=more; Hollow.quest=D1.LAMPS; D1.PEOPLE_=(); p=D1.plan(); 
    D1.crowd=lambda s,*a:setattr(s,'folk',[]) ; D1.furnish(p); [print('  !',t) for t in p.trouble]; K=HollowKit(p,'hollow'); PP=lambda n:f'res://{K.dir}/{n}.tscn'
    S_=HollowScene(K,'Hollow1',level_id=J('hollow_1'),level_name=J('The Shore'),music=J('music_hollow'),objective=J('Talk to the one with the lantern.'),fixed_weather=J('none')); S_.start=(1010,1270)
    boards=strip([(262,1080),(440,1080)],28)|strip([(440,1074),(560,1074),(640,1088),(690,1098),(850,1104)],28)
    S_.painted(extra=boards|doorway(1230,176),skip={'waygate','chest'},bake=('hut','walkway','pier_','stake_','spout'))
    S_.boxes(common(p),no_shadow=('glow_0','glow_1','glow_2','glow_3')); props(K); S_.things(); inst,look,foe,node=S_.inst,S_.look,S_.foe,S_.node
    inst('Gate',PP('waygate'),1230,190)
    for L in(((264,1072),(264,1098),(425,1098),(604,1100),(622,1118),(790,1118)),((264,1070),(310,1070)),((346,1070),(384,1070),(386,1060),(425,1060),(604,1062),(628,1080),(780,1080))): S_.wall([(a*S,b*S) for a,b in L],5)
    for i,(x,y) in enumerate(D1.LAMPS): r=((600,480,900,590),(1190,430,1420,520),(840,830,1060,960),(1240,650,1460,760),(1290,1110,1520,1230))[i]; inst(f'Lantern{i+1}',PP('questlamp'),x,y,**S_.room(r))
    for n,f,x,y in POTS: inst(n,W_+f+'.tscn',x,y)
    for n,x,y,who in FOLK: inst(n,'res://scenes/actors/npc.tscn',x,y,npc_id=J(who))
    inst('Fisher','res://scenes/actors/npc.tscn',508,1071,npc_id=J('npc_you_fisher'))
    S_.s.n('Quest','Node',script=S_.s.e(SC,WS+'quest.gd'),quest_id=J('lanterns'),giver='NodePath("../World/Keeper")')
    S_.houses(D1.HOUSES,HH.PLACE1,HH.TITLES); node('HutDoor','house_door.gd',HUT_X,1079,room=S_.s.e(PS,f'res://scenes/world/houses/{HH.HUT}.tscn'),title=J(HH.TITLES[HH.HUT])) if (HUT_X:=D1.hut_door(p)) else None
    W1=(600,480,900,590); W2=(1190,430,1440,540); W3=(700,830,1060,960); W4=(1210,600,1480,770); W5=(1290,1090,1540,1240)
    def f(n,k,x,y,r,sight=210,pat=(),lk=(0,1)): S_.inst(n,SCENE+k+'.tscn',x,y,sight=f'{sight:.1f}',look=Ve(*lk),**S_.room(r),**(dict(patrol='PackedVector2Array('+', '.join(f'{v*S:g}' for q in pat for v in(q[0]-x,q[1]-y))+')') if pat else {}))
    f('Wisp1','hollow_wisp',790,544,W1); f('Ghoul1','hollow_ghoul',690,520,W1,200,[(690,520),(800,524)],(1,0)); f('Wisp2','hollow_wisp',650,540,W1)
    f('Ghoul2','hollow_ghoul',1260,452,W2,200,(),(-1,0)); f('Wisp3','hollow_wisp',1236,506,W2); f('Ghoul3','hollow_ghoul',1200,470,W2,200,(),(1,0))
    f('Ghoul4','hollow_ghoul',880,900,W3,200,[(880,900),(1000,880)],(1,0)); f('Wisp4','hollow_wisp',930,930,W3); f('Wisp5','hollow_wisp',1010,860,W3)
    f('Ghoul5','hollow_ghoul',1290,680,W4,200,(),(0,-1)); f('Guard1','hollow_guard',1400,650,W4,220,(),(-1,0)); f('Wisp6','hollow_wisp',1260,630,W4)
    f('Ghoul6','hollow_ghoul',1330,1140,W5,200,[(1330,1140),(1450,1150)],(-1,0)); f('Caller1','hollow_caller',1480,1150,W5,230,(),(-1,0)); f('Ghoul7','hollow_ghoul',1400,1220,W5,200,(),(0,-1))
    look('BoatText',960,1290,'h1_shore','Look at the water','No boat. He does not wait. He never did.',46); look('SpoutText',610,1084,'h1_spout','Look at the light in the water','Something down there breathes, very slowly. Every time it breathes out, the lanterns get a little brighter.',46); look('ColonnadeText',1290,1312,'h1_wall','Look at the wall','Lines, scratched in rows of five. Somebody counted the days here. After four hundred rows he started again at one.',56)
    look('ArchText',470,414,'h1_arch','Look at the arch','A sickle above the door, half chiselled away. Below it, newer: a star. Somebody changed his mind about who lives here.',56); look('RoadText',1130,240,'h1_road','Look at the monolith','"One road. Go up. If you meet yourself, be polite."',44)
    S_.end('scenes/world/hollow_1.tscn',1010,1280,60,NIGHT,False)
