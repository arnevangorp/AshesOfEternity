"""Level 4, place 1: the bridge in front of the palace. The plan comes from design_bridge.py.
Running it overwrites scenes/world/level_8.tscn, scenes/props/front and assets/environment/front."""
from place_scene import *; from design_bridge import *
p=plan(); p.report(); assert not p.bad,p.bad
K=Kit(p,'front',None); PRO=K.dir; R=K.R; wd=K.wd; prop=K.prop; PP=lambda n:f'res://{PRO}/{n}.tscn'
fire=lambda y,s:(lambda q,h:q.n('Fire','Node2D',script=q.e(SC,WS+'fire_glow.gd'),position=Ve(-2,y),scale=Ve(s,s)))
prop('lampost',[(0,-6,22,10)],'round',False,fire(-106,.8)); prop('kingstatue',[(0,-16,118,30)],'soft')
K.thing('palacefront','PalaceFront',[front(0),front(1)],WS+'village_gate.gd',(('WallWest',-520,-14,952,28),('WallEast',520,-14,952,28),('Door',0,-14,92,28)))
S_=LevelScene(K,'Level8',level_id=J('level_8'),level_name=J("The King's Bridge"),music=J('music_keep'),objective=J('Go up to the palace. Two guards stand at the door.'),gatekeepers='[NodePath("World/DoorWest"), NodePath("World/DoorEast")]')
S_.s.n('Dusk','CanvasModulate',color='Color(0.8, 0.72, 0.9, 1)')
S_.ground(); S_.fill(skip={'palacefront_0','chest'}); inst,look,ogre,node=S_.inst,S_.look,S_.ogre,S_.node
inst('Gate',PP('palacefront'),*DOOR); inst('Chest',W_+'chest.tscn',1456,632,weapon_id=J('spear')); S_.mark('DoorSpot',835,366)
inst('BreadWoman','res://scenes/actors/npc.tscn',150,884,npc_id=J('npc_maid'))
inst('LilyFont',W_+'lily_font.tscn',950,500); inst('PotionRoad',W_+'pedestal_health.tscn',560,846); inst('PotionStatue',W_+'pedestal_mana.tscn',760,668); inst('PotionCourt',W_+'pedestal_health.tscn',500,384)
look('StatueText',762,512,'bridge_statue','Look at the statue','The King, larger than he is. Somebody has worn the stone of his right hand smooth. People must have held it.',54); look('WallText',610,400,'bridge_wall','Listen at the wall','Water, deep inside. And somebody who walks up and down, up and down, very slowly.',46); look('ArchText',1410,664,'bridge_arch','Read the arch','To my queen, who sleeps in the lilies. I built her a bridge so that she finds the way back. G.',44)
low=(300,650,1000,900); cross=(640,640,1000,790); east=(960,650,1490,820); gard=(1300,570,1530,740); court=(478,344,1192,412)
ogre('Road1',420,866,low,165,(-1,.1),[(420,866),(560,826)]); ogre('Road2',640,806,low,165,(-1,.4),(),'spear'); ogre('Cross',850,738,cross,165,(-1,.3),[(850,738),(760,756)],'brute')
ogre('Garden1',1090,762,east,160,(1,0),[(1090,762),(1240,756)]); ogre('Garden2',1290,748,east,160,(-1,0),(),'spear'); ogre('Keeper',1396,690,gard,160,(-1,.4),(),'palace')
ogre('DoorWest',786,384,court,175,(0,1),(),'palace'); ogre('DoorEast',884,384,court,175,(0,1),(),'palace'); ogre('Court1',600,378,court,165,(1,.2),[(600,378),(540,392)]); ogre('Court2',1080,382,court,165,(-1,.2),(),'spear')
S_.end('scenes/world/level_8.tscn',30,896,60)
