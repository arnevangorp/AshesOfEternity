"""The secret place of the volcano: The Wanderer's Cave and the hall of Sylval, one scene. The plan comes from design_ashcave.py, which the owner approved as a picture.
Running it overwrites scenes/world/ashen_secret.tscn, scenes/props/ashcave and assets/environment/ashcave. Run build_ash1.py first."""
import os; os.environ['PLACE']='104x62x1.9'; os.environ['EMPTY']='1'
import design_ashcave as DC; from ash_level import *
POTS=[('LilyFont','lily_font',664,372),('PotionCamp','pedestal_health',770,650),('PotionLake','pedestal_mana',150,720),('PotionHall','pedestal_health',1346,860)]
HIM=(884,250)
def more(s):
    for n,_,x,y in POTS: reserve(s,x,y,28,34,n)
    reserve(s,*HIM,34,40,'wanderer'); reserve(s,300,376,26,30,'climb')
Ash.more=more
def light_map(s):
    """how dark it is everywhere, as a picture that is laid over the place (multiplied): lava, crystals and fires give light, the mountain is black"""
    openm=full(at(np.clip(s.cave+s.hall,0,1))); dist=ndi.distance_transform_edt(~openm); hot=s.wet.astype(np.float32)*(dist<70); hall=cv2.GaussianBlur(full(at(s.hall)).astype(np.float32),(0,0),14)
    L=cv2.GaussianBlur(hot,(0,0),58)*1.05+cv2.GaussianBlur(hot,(0,0),18)*.35; Y,X=np.mgrid[0:Hh,0:W]; warm=np.zeros((Hh,W),np.float32)
    for x,y,r,c,a in s.lights: d=np.hypot(X-x,(Y-y)*1.25); q=np.clip(1-d/(r*2.1),0,1)**1.3*a*1.05; L+=q+np.clip(1.25-d/(r*.55),0,1)*.6; warm+=q
    L=.56+.19*hall+np.clip(L,0,.5); L=np.where(s.wet,np.maximum(L,.98),L)*np.clip(1-(dist-16)/74.,.03,1); L=np.clip(np.floor(L*20+F.bayer(Hh,W)*.3+.35)/20,0,1); w=np.clip(warm*.5,0,.3)
    o=np.zeros((Hh,W,4),np.uint8); o[...,0]=np.clip(L*255,7,255); o[...,1]=np.clip(L*(.95-w*.25)*255,4,255); o[...,2]=np.clip(L*(1.-w)*255,14,255); o[...,3]=255; return o
if __name__=='__main__':
    p=DC.plan(); keep=DC.dark; DC.dark=lambda s:None; DC.furnish(p); [print('  !',t) for t in p.trouble]; K=AshKit(p,'ashcave'); PP=lambda n:f'res://{K.dir}/{n}.tscn'; gx,gy=p.gate
    dist=ndi.distance_transform_edt(~full(at(np.clip(p.cave+p.hall,0,1)))); n=len(p.rec); p.rec=[r for r in p.rec if r[0]!='tree' or dist[min(Hh-1,max(0,int(r[3])-20)),min(W-1,max(0,int(r[2])))]<84]; print('  left out in the dark',n-len(p.rec))
    S_=AshScene(K,'AshenSecret',level_id=J('ashen_secret'),level_name=J("The Wanderer's Cave"),music=J('music_ash'),objective=J(''),fixed_weather=J('none'))
    S_.lava(extra_open=None,skip={'keygate','bowl','camp','bedroll'}); S_.boxes({'gate_b':[(-46,-10,32,18),(46,-10,32,18)],'redbanner':[(-22,-5,12,8)],'firebowl':[(0,-9,34,16)]})
    K.prop('firebowl',[(0,-9,34,16)],'round',False,lambda q,h:q.n('Fire','Node2D',script=q.e(SC,WS+'fire_glow.gd'),position=Ve(-2,-56)))
    kw=K.sheet('keygate',[trim(DC.keygate()),trim(DC.keygate(False,True))])[0]
    K.thing('keygate','KeyGate',[trim(DC.keygate()),trim(DC.keygate(False,True))],WS+'ash/key_gate.gd',(('PostWest',-86,-12,48,24),('PostEast',70,-12,48,24),('Back',-8,-66,112,20),('Door',-8,-12,112,24)))
    w,h=K.sheet('bowl',[trim(DC.potion()),trim(DC.potion(False))]); q=Scene(); q.n('GoldenBowl','Sprite2D',None,texture=q.e(TX,K.R+'bowl.png'),hframes=2,scale=X2,offset=Ve(0,-h/2)); q.n('Body','StaticBody2D',collision_layer=1,collision_mask=0); q.n('Shape','CollisionShape2D',parent='Body',position=Ve(0,-4),shape=q.r('RectangleShape2D',size=Ve(24,9))); q.save(f'{K.dir}/bowl.tscn')
    fr=[trim(CP.cookfire(k)) for k in range(4)]; w,h=K.sheet('campfire',fr); q=Scene(); q.n('Campfire','StaticBody2D',None,collision_layer=1,collision_mask=0); q.n('Sprite','Sprite2D',texture=q.e(TX,K.R+'campfire.png'),hframes=4,scale=X2,position=Ve(0,-h),script=q.e(SC,WS+'mill_sails.gd'),speed='8.0'); q.n('Shape','CollisionShape2D',position=Ve(0,-10),shape=q.r('RectangleShape2D',size=Ve(64,18))); q.save(f'{K.dir}/campfire.tscn')
    q=Scene(); q.n('LavaWall','StaticBody2D',None,script=q.e(SC,WS+'ash/lava_wall.gd'),collision_layer=1,collision_mask=0,wide='250.0'); q.n('Shape','CollisionShape2D',position=Ve(0,-6),disabled='true',shape=q.r('RectangleShape2D',size=Ve(280,20))); q.save(f'{K.dir}/lava_wall.tscn')
    S_.things(); inst,look,foe,node,mark=S_.inst,S_.look,S_.foe,S_.node,S_.mark; N=S_.s.n
    K.pic.add('bedroll',p.get('bedroll'),False); X,Y=G(978,650); N('Bedroll','Sprite2D',parent='Decals',texture=S_.s.e(TX,K.pic.path('bedroll')),position=Ve(X,Y-16),scale=X2)
    inst('KeyGate',PP('keygate'),gx+4,gy); inst('GoldenBowl',PP('bowl'),1400,352); inst('CampFire1',PP('campfire'),930,700); inst('CampFire2',PP('campfire'),934,268); inst('LavaWall',PP('lava_wall'),1400,760)
    for n,f,x,y in POTS: inst(n,W_+f+'.tscn',x,y)
    node('Gate','ash/cave_exit.gd',303,386); N('Door','Marker2D',parent='World/Gate'); mark('Landing',318,404); mark('WandererSpot',*HIM); mark('GateFront',gx,gy+27); mark('BossStart',1400,872); mark('HallEnd',1400,906)
    look('MarksText1',560,668,'cave_marks_a','Look at the wall','Four strokes and one across, very neat. Under it stands: "Day 5. Somebody will come."',70); look('MarksText2',690,270,'cave_marks_b','Look at the wall','Thousands of strokes. Somewhere in the middle one says "Tuesday?" and after that they get less neat.',56)
    look('BedText',978,668,'cave_bed','Look at the bed','A bed roll, folded very well. Somebody has had a lot of time to learn how to fold it.',44); look('StonesText',780,600,'cave_stones','Look at the stones','Stones, from small to big. The biggest one has a face drawn on it. It looks like good company.',44)
    lake=(100,540,330,860); shore=(640,640,900,850); hall_=(1190,350,1610,730)
    foe('Ball1','magma_ball',214,600,lake); foe('Lizard1','fire_lizard',190,700,lake,240,[(190,700),(180,600)],(0,1)); foe('Ball2','magma_ball',160,830,lake); foe('Spear1','ember_spearman',700,736,shore,230,(),(-1,0)); foe('Ball3','magma_ball',720,800,shore); foe('Ball4','magma_ball',800,690,shore)
    inst('Sylval',SCENE+'sylval.tscn',1400,470,passive='true',look=Ve(0,1),**S_.room(hall_))
    a,b=G(1230,420); c,d=G(1570,730); N('BossFight','Node',script=S_.s.e(SC,WS+'boss_fight.gd'),boss='NodePath("../World/Sylval")',entry='NodePath("../World/LavaWall")',exit='NodePath("../World/LavaWall")',ring=f'Rect2({a}, {b}, {c-a}, {d-b})',reward=J('molten_greatsword'),talk_id=J('sylval'))
    K.pic.add('dark',light_map(p),False); N('Dark','Sprite2D',texture=S_.s.e(TX,K.pic.path('dark')),centered='false',scale=X2,z_index=25,material=S_.s.r('CanvasItemMaterial',blend_mode=3))
    S_.end('scenes/world/ashen_secret.tscn',318,404,60,HOT,False)
