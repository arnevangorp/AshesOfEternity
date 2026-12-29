"""Volcano, level 3, place 1, only its beginning: outside, after the eruption. The plan comes from design_ash6.py. The road ends at rocks that are still too hot (rock_gate.gd).
Also makes what the eruption leaves on the other places: rocks, holes and the destroyed house (scenes/props/ashslope, see eruption_damage.gd). Run build_ash1.py first."""
import design_ash6 as D6; from ash_level import *; from design_ash6 import *; import damage_kit as DK
START=(872,404)
def more(s): reserve(s,820,420,28,34,'PotionOut'); reserve(s,470,470,28,34,'LilyFont')
if __name__=='__main__':
    keep=DK.smoke; SM=[]; DK.smoke=lambda s,x,y,h=90,seed=1:SM.append((x,y)); p=D6.plan(); Ash.more=more; D6.air=lambda o:None; D6.furnish(p); [print('  !',t) for t in p.trouble]; K=AshKit(p,'ashslope'); PP=lambda n:f'res://{K.dir}/{n}.tscn'
    big=lambda a:np.repeat(np.repeat(a,2,0),2,1); Image.fromarray(big(AK.A_['path'].copy())).save(f'{GAME}/{K.pic.dir}/terrain_path.png'); f=f'{GAME}/{K.pic.dir}/ashslope_tiles.tres'; z=open(f).read().replace('res://assets/environment/ash/terrain_path.png',f'res://{K.pic.dir}/terrain_path.png'); open(f,'w').write(z)
    S_=AshScene(K,'Ashen6',level_id=J('ashen_6'),level_name=J('Below the Crater'),music=J('music_ash'),objective=J('You are out. Level 2 is done! The rocks on the road are still too hot to climb over.'),fixed_weather=J('none'))
    S_.lava(extra_open=doorway(872,384),skip={'mouth_','smelter'}); foot=lambda i:[(0,-10-i%5,int(DK.SIZES[i][0]*1.5),22-3*i)]
    S_.boxes({**{f'boulder_{i}_{k}':foot(i) for i in range(5) for k in range(3)},'lamppost':[(0,-5,14,8)]})
    for i in range(5):
        K.pic.add(f'crater_{i}',p.get(f'crater_{i}'),False)
        for k in range(3): K.prop(f'boulder_{i}_{k}',foot(i),'soft' if i<3 else 'round',i<2)
    K.prop('wreck',[(-34,-16,150,34),(70,-22,70,44)],'soft',True); K.prop('smelter',[(0,-34,230,60)],'',True)
    m=trim(D6.mouth_fire()); K.pic.add('cave_out',m,False); q=Scene(); h=m.shape[0]; q.n('CaveOut','StaticBody2D',None,collision_layer=1,collision_mask=0); q.n('Sprite','Sprite2D',texture=q.e(TX,K.pic.path('cave_out')),scale=X2,position=Ve(0,-h)); [q.n(n,'CollisionShape2D',position=Ve(x,y),shape=q.r('RectangleShape2D',size=Ve(a,b))) for n,x,y,a,b in(('PostWest',-112,-14,70,28),('PostEast',112,-14,70,28),('Back',0,-70,150,20))]; q.save(f'{K.dir}/cave_out.tscn')
    q=Scene(); q.n('RockGate','StaticBody2D',None,script=q.e(SC,WS+'ash/rock_gate.gd'),collision_layer=1,collision_mask=0)
    for j,(n,x,y) in enumerate((('boulder_1_0',-20,-46),('boulder_2_1',14,6),('boulder_1_2',-6,58))): im=p.get(n); q.n(f'Rock{j}','Sprite2D',texture=q.e(TX,K.pic.path(n)),scale=X2,position=Ve(x,y-im.shape[0]+6)); q.n(f'Door' if j==1 else f'Shape{j}','CollisionShape2D',position=Ve(x,y-8),shape=q.r('RectangleShape2D',size=Ve(110,60)))
    q.save(f'{K.dir}/rock_gate.tscn')
    S_.things(); inst,look,N=S_.inst,S_.look,S_.s.n; inst('CaveOut',PP('cave_out'),872,356); inst('Smelter',PP('smelter'),176,470); inst('Gate',PP('rock_gate'),52,604); inst('RocksSouth',PP('rock_gate'),962,742) if 0 else None
    inst('PotionOut',W_+'pedestal_health.tscn',820,420); inst('LilyFont',W_+'lily_font.tscn',470,470)
    for i,(x,y) in enumerate(SM): X,Y=G(x,y); N(f'Smoke{i}','Node2D',parent='World',script=S_.s.e(SC,WS+'chimney.gd'),position=Ve(X,Y))
    for i,(x,y) in enumerate(((930,726),(985,732))): X,Y=G(x,y); N(f'SouthRock{i}',parent='World',inst=S_.s.e(PS,PP(('boulder_1_1','boulder_2_0')[i])),position=Ve(X,Y))
    look('StoveText',176,480,'slope_stove','Look at the furnace','It is still burning. Nobody told it to stop, so it did not. You know a few people like that.',84); look('MouthText',760,470,'slope_rock','Look at the big rock','An hour ago this was inside the mountain. It looks surprised.',50)
    S_.end('scenes/world/ashen_6.tscn',*START,110,HOT,False)
