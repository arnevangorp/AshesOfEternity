"""Volcano, level 2, place 2: inside the volcano, the round hall of the Magma Knight. The plan comes from design_ash4.py, which the owner approved as a picture.
Running it overwrites scenes/world/ashen_4.tscn, scenes/props/ashhall and assets/environment/ashhall. Run build_ash1.py first."""
import design_ash4 as D4; from ash_level import *; from design_ash4 import *
POTS=[('LilyFont','lily_font',300,892),('PotionLow','pedestal_mana',800,816),('PotionUp','pedestal_health',200,500),('PotionStairs','pedestal_health',1040,820)]
def more(s):
    for n,_,x,y in POTS: reserve(s,x,y,28,34,n)
Ash.more=more
def light_map(s,base=.60,extra=None):
    """how dark it is everywhere, as a picture that is laid over the place (multiplied)"""
    openm=full(at(np.clip(s.cave,0,1))); dist=ndi.distance_transform_edt(~openm); hot=s.wet.astype(np.float32)*(dist<70); L=cv2.GaussianBlur(hot,(0,0),58)*1.0+cv2.GaussianBlur(hot,(0,0),18)*.35; Y,X=np.mgrid[0:Hh,0:W]; warm=np.zeros((Hh,W),np.float32)
    for x,y,r,c,a in s.lights: d=np.hypot(X-x,(Y-y)*1.25); q=np.clip(1-d/(r*2.1),0,1)**1.3*a*1.05; L+=q+np.clip(1.25-d/(r*.55),0,1)*.6; warm+=q
    if extra is not None: L+=extra
    L=base+np.clip(L,0,.5); L=np.where(s.wet,np.maximum(L,.98),L)*np.clip(1-(dist-16)/74.,.03,1); L=np.clip(np.floor(L*20+F.bayer(Hh,W)*.3+.35)/20,0,1); w=np.clip(warm*.5,0,.3)
    o=np.zeros((Hh,W,4),np.uint8); o[...,0]=np.clip(L*255,7,255); o[...,1]=np.clip(L*(.95-w*.25)*255,4,255); o[...,2]=np.clip(L*(1.-w)*255,14,255); o[...,3]=255; return o
def thin_out(p):
    """trees and rocks deep in the black mountain are never seen: leave them out"""
    dist=ndi.distance_transform_edt(~full(at(np.clip(p.cave,0,1)))); n=len(p.rec); p.rec=[r for r in p.rec if r[0]!='tree' or dist[min(Hh-1,max(0,int(r[3])-20)),min(W-1,max(0,int(r[2])))]<84]; print('  left out in the dark',n-len(p.rec))
if __name__=='__main__':
    p=D4.plan(); before=p.o.copy(); D4.dark=lambda s:None; D4.furnish(p); [print('  !',t) for t in p.trouble]; thin_out(p); K=AshKit(p,'ashhall'); PP=lambda n:f'res://{K.dir}/{n}.tscn'
    q0=Ash(61); q0.__dict__.update({k:v for k,v in p.__dict__.items() if k not in('o',)}); big=lambda a:np.repeat(np.repeat(a,2,0),2,1); Image.fromarray(big(AK.A_['path'].copy())).save(f'{GAME}/{K.pic.dir}/terrain_path.png'); f=f'{GAME}/{K.pic.dir}/ashhall_tiles.tres'; z=open(f).read().replace('res://assets/environment/ash/terrain_path.png',f'res://{K.pic.dir}/terrain_path.png'); open(f,'w').write(z)
    ring=cv(W,Hh); s2=type('R',(),{})(); keep=p.o; p.o=ring; D4.rings(p); p.o=keep; Y,X=np.mgrid[0:Hh,0:W]; m=(ring[...,:3].sum(2)>0); ring[m,3]=255
    S_=AshScene(K,'Ashen4',level_id=J('ashen_4'),level_name=J('Inside the Volcano'),music=J('music_ash'),objective=J('Somewhere in here the King of the mountain has a door. Find it.'),fixed_weather=J('none'))
    S_.lava(extra_open=doorway(1562,210),skip={'magmadoor','altar'}); S_.under.append((ring,0,0))
    S_.boxes({'gate_b':[(-46,-10,32,18),(46,-10,32,18)]},no_shadow=('colonnade_b',))
    K.prop('altar',[(0,-9,36,16)],'round',False,lambda q,h:q.n('Fire','Node2D',script=q.e(SC,WS+'fire_glow.gd'),position=Ve(0,-h*2+22)))
    op=trim(RK.arch(66,112,20,9)); lit=cv(op.shape[1],op.shape[0]); d0=trim(magmadoor(66,112)); lit=d0.copy(); inner=(d0!=0).any(2)&~((op[...,3]>0) if op.shape==d0.shape else np.zeros(d0.shape[:2],bool)); yy,xx=np.where(inner); lit[inner]=(*H('0d0914'),255); ym=yy.max(); Y2,X2_=np.mgrid[0:lit.shape[0],0:lit.shape[1]]
    for dd,c in((60,'2a1420'),(38,'4a1e28'),(18,'8a3a2c'),(7,'d9682e')): lit[inner&(Y2>ym-dd)]=(*H(c),255)
    K.thing('halldoor','HallDoor',[d0,lit],WS+'village_gate.gd',(('PostWest',-108,-12,64,24),('PostEast',108,-12,64,24),('Back',0,-78,150,20),('Door',0,-12,148,24)))
    q=Scene(); q.n('LavaWall','StaticBody2D',None,script=q.e(SC,WS+'ash/lava_wall.gd'),collision_layer=1,collision_mask=0,wide='180.0'); q.n('Shape','CollisionShape2D',position=Ve(0,-6),disabled='true',shape=q.r('RectangleShape2D',size=Ve(200,24))); q.save(f'{K.dir}/lava_wall.tscn')
    S_.things(); inst,look,foe,node,mark=S_.inst,S_.look,S_.foe,S_.node,S_.mark; N=S_.s.n
    for r in [r for r in p.rec if r[0]=='put' and r[1]=='altar']: S_.cnt['Al']=S_.cnt.get('Al',0)+1; N(f'Altar{S_.cnt["Al"]}',parent='World',inst=S_.s.e(PS,PP('altar')),position=Ve(i2(r[2]),i2(r[3])))
    inst('Gate',PP('halldoor'),1562,176)
    for n,f_,x,y in POTS: inst(n,W_+f_+'.tscn',x,y)
    node('ArenaWalls','ash/fire_walls.gd',CX,CY)
    for n,x,y,w in(('South',CX,722,190),('West',628,330,130),('East',1236,350,130)): a,b=G(x,y); c,d=G(CX,CY); N(n,parent='World/ArenaWalls',inst=S_.s.e(PS,PP('lava_wall')),position=Ve(a-c,b-d),wide=f'{w:.1f}')
    a,b=G(CX,CY); N('ArenaFloor','Node2D',script=S_.s.e(SC,WS+'ash/arena_floor.gd'),position=Ve(a,b)); mark('BossStart',CX,800)
    foe('Spear1','ember_spearman',250,570,(180,470,300,700),230,(),(0,1)); foe('Ash1','ashbound_warrior',470,858,(300,800,700,890),230,(),(-1,0)); foe('Ball1','magma_ball',640,862,(300,800,800,890)); foe('Ball2','magma_ball',250,470,(180,400,330,700)); foe('Spear2','ember_spearman',326,372,(250,290,500,480),230,(),(0,1)); foe('Ball3','magma_ball',430,316,(300,270,560,360))
    look('WallText',560,818,'hall_wall','Look at the wall','The rock is warm and it moves a little, up and down. Like something big that is asleep and does not want to be.',44); look('DoorText',1470,232,'hall_door','Look at the door','"Behind this door: the King. In front of this door: his Right Hand. You are talking to a door. Go home."',40)
    look('ArchText',650,262,'hall_arch','Look at the arch','Somebody counted here how many came this far. Forty-one strokes. Under them: "and none of them wiped their feet."',40)
    r0=(CX-RX*.86,CY-RY*.84,CX+RX*.86,CY+RY*.80); inst('MagmaLord',SCENE+'magma_lord.tscn',CX,CY-40,passive='true',look=Ve(0,1),**S_.room(r0)); a,b=G(CX-RX*.80,CY-RY*.76); c,d=G(CX+RX*.80,CY+RY*.78)
    N('BossFight','Node',script=S_.s.e(SC,WS+'magma_fight.gd'),boss='NodePath("../World/MagmaLord")',entry='NodePath("../World/ArenaWalls")',exit='NodePath("../World/ArenaWalls")',ring=f'Rect2({a}, {b}, {c-a}, {d-b})',talk_id=J('magma_lord'),floor_node='NodePath("../ArenaFloor")')
    K.pic.add('dark',light_map(p,.60),False); N('Dark','Sprite2D',texture=S_.s.e(TX,K.pic.path('dark')),centered='false',scale=X2,z_index=25,material=S_.s.r('CanvasItemMaterial',blend_mode=3))
    S_.end('scenes/world/ashen_4.tscn',140,846,60,HOT,False)
