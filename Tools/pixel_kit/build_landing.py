"""The Forgotten Landing (easter egg mission): the small island where nobody came to get the dead. The plan is design_unclaimed.py, which the owner approved as a picture ("i really like the island").
Running it overwrites scenes/world/landing.tscn, scenes/props/landing and assets/environment/landing. The people, the boat and what happens there: scripts/world/hollow/landing_quest.gd and unclaimed_fight.gd."""
import design_unclaimed as DU; from design_unclaimed import *; from hollow_level import *
D=f'{GAME}/assets/environment/hollow'; keep={n:open(f'{D}/terrain_{n}.png','rb').read() for n in('land','woods','water')}            # the kit writes the ground of the third island again: put the old one back
class LandingKit(HollowKit):
    def __init__(s,plan,name): super().__init__(plan,name); s.pic=Pictures(f'assets/environment/{name}',()); s.R='res://'+s.pic.dir+'/'
if __name__=='__main__':
    p=DU.plan(); DU.furnish(p,False,True); [print('  !',t) for t in p.trouble]; K=LandingKit(p,'landing'); [open(f'{D}/terrain_{n}.png','wb').write(b) for n,b in keep.items()]
    p.rec=[r for r in p.rec if not(r[0]=='put' and id(r[1]) in [id(v) for v in p.F.values()])]
    S_=HollowScene(K,'Landing',level_id=J('landing'),level_name=J('The Forgotten Landing'),music=J(''),objective=J(''),fixed_weather=J('none')); S_.start=(640,790)
    S_.painted(skip={'chest'},bake=('pool_','stake_','cairn_')); S_.boxes({},()); S_.things(); mark,node,inst=S_.mark,S_.node,S_.inst
    mark('BoatSpot',650,800); mark('BossStart',640,760); mark('OrlaSpot',706,276); mark('YourBoat',704,880); mark('StairFoot',651,436)
    node('Fence','hollow/hands_fence.gd',651,440); S_.s.n('Block','StaticBody2D',parent='World/Fence',collision_layer=1,collision_mask=0); S_.s.n('Shape','CollisionShape2D',parent='World/Fence/Block',shape=S_.s.r('RectangleShape2D',size=Ve(170,20)),disabled='true')
    inst('PotionLeft',W_+'pedestal_health.tscn',470,690); inst('PotionRight',W_+'pedestal_mana.tscn',812,690)
    a,b=G(430,455); c,d=G(860,680); S_.inst('Unclaimed','res://scenes/actors/hollow/unclaimed.tscn',748,556,passive='true',look=Ve(-1,0),**{'metadata/room':f'Rect2({a}, {b}, {c-a}, {d-b})'})
    pools=', '.join(f'{round(q[0]*S)}, {round(q[1]*S)}' for q in DU.FLAT)
    S_.s.n('BossFight','Node',script=S_.s.e(SC,WS+'hollow/unclaimed_fight.gd'),boss='NodePath("../World/Unclaimed")',entry='NodePath("../World/Fence")',exit='NodePath("../World/Fence")',pools=f'PackedVector2Array({pools})',talk_id=J('unclaimed'))
    S_.look('BoatsText',356,650,'la_boats','Look into the boat','Somebody lies in it, wrapped in linen. The flowers are still fresh. The hands are folded very neatly, by somebody who took their time.',52)
    S_.look('BoatsText2',930,650,'la_boats2','Look into the boat','Empty. The linen hangs over the edge, on the side of the stairs. He got tired of waiting.',52)
    S_.look('BowText',560,240,'la_tree','Look at the tree','Marks in the bark, one for every boat. Then the marks stop. After that somebody only scratched, over and over, in the same place.',46) if 0 else None
    S_.end('scenes/world/landing.tscn',640,790,40,NIGHT,False)
