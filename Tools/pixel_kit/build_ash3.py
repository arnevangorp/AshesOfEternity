"""Volcano, level 2, place 1: the ruins. The plan comes from design_ash3.py, which the owner approved as a picture.
Running it overwrites scenes/world/ashen_3.tscn, scenes/props/ashruin and assets/environment/ashruin. Run build_ash1.py first: the ground comes from there."""
import os; os.environ['PLACE']='106x60x1.9'
from ash_level import *; import design_ash3 as D3; from design_ash3 import *
POTS=[('PotionStart','pedestal_health',384,832),('LilyFont','lily_font',150,392),('PotionCourt','pedestal_mana',1004,606),('PotionHall','pedestal_health',1290,330),('PotionEast','pedestal_health',1332,606)]
def more(s):
    for n,_,x,y in POTS: reserve(s,x,y,28,34,n)
Ash.more=more
if __name__=='__main__':
    p=D3.plan(); D3.furnish(p); [print('  !',t) for t in p.trouble]; path_atlas=AK.A_['path'].copy(); K=AshKit(p,'ashruin'); PP=lambda n:f'res://{K.dir}/{n}.tscn'
    big=lambda a:np.repeat(np.repeat(a,2,0),2,1); Image.fromarray(big(path_atlas)).save(f'{GAME}/{K.pic.dir}/terrain_path.png')          # its own warmer road
    f=f'{GAME}/{K.pic.dir}/ashruin_tiles.tres'; q=open(f).read().replace('res://assets/environment/ash/terrain_path.png',f'res://{K.pic.dir}/terrain_path.png'); open(f,'w').write(q)
    S_=AshScene(K,'Ashen3',level_id=J('ashen_3'),level_name=J('The Ruins of the Sun'),music=J('music_ash'),objective=J(''),fixed_weather=J('none')); ov={}
    S_.lava(extra_open=doorway(1578,150),skip={'lockgate','chest','goldchest','altar'})
    arch=lambda w:[(-w,-10,34,18),(w,-10,34,18)]
    S_.boxes({'gate_a':arch(58),'gate_b':arch(46),'redbanner':[(-22,-5,12,8)],'facade':[(-280+118*i,-10,40,20) for i in range(6)],'fallen':[(0,-8,120,16)]},no_shadow=('facade',))
    K.prop('altar',[(0,-9,36,16)],'round',False,lambda q,h:q.n('Fire','Node2D',script=q.e(SC,WS+'fire_glow.gd'),position=Ve(0,-h*2+22)))
    op=RK.arch(54,96,20,9); g=cv(op.shape[1],op.shape[0]); shut=trim(lockgate()); lit=trim(AK.lavagate())
    K.thing('sungate','SunGate',[shut,lit],WS+'village_gate.gd',(('PostWest',-88,-12,60,24),('PostEast',88,-12,60,24),('Back',0,-78,120,20),('Door',0,-12,118,24)))
    ch=trim(goldchest()); emp=ch.copy(); emp[...,:3]=(emp[...,:3]*.55).astype(np.uint8); k=trim(bigkey()); k=np.array(Image.fromarray(k).resize((k.shape[1]*3//5,k.shape[0]*3//5),0)); h=max(ch.shape[0]+k.shape[0]-4,1); w=max(ch.shape[1],k.shape[1]); w+=w%2; a=cv(w,h); paste(a,ch,(w-ch.shape[1])//2,h-ch.shape[0]); paste(a,k,(w-k.shape[1])//2,0); b=cv(w,h); paste(b,emp,(w-ch.shape[1])//2,h-ch.shape[0])
    K.thing('sunkey','SunKey',[a,b],WS+'key_post.gd',(('Shape',0,-9,ch.shape[1]*2-6,16),),glow=(0,-70,1.5,'Color(1, 0.72, 0.36, 0.4)'),find_id=J('sun_key'),label=J('Take the key of the volcano'))
    S_.things(); inst,look,foe=S_.inst,S_.look,S_.foe
    inst('Gate',PP('sungate'),1578,116); inst('SunKey',PP('sunkey'),356,118); inst('Chest',W_+'chest.tscn',1420,846,weapon_id=J('knight_sword'))
    for r in [r for r in p.rec if r[0]=='put' and r[1]=='altar']: S_.cnt['Al']=S_.cnt.get('Al',0)+1; S_.s.n(f'Altar{S_.cnt["Al"]}',parent='World',inst=S_.s.e(PS,PP('altar')),position=Ve(i2(r[2]),i2(r[3])))
    for n,f_,x,y in POTS: inst(n,W_+f_+'.tscn',x,y)
    S_.s.n('Quest','Node',script=S_.s.e(SC,WS+'quest.gd'),quest_id=J('sunruins'))
    for n,x,y,id_,l,t,r in (('SunText',222,806,'sun_floor','Look at the floor','A sign in the stone, worn thin by feet. They stood here every morning, a thousand years ago, and waited for the sun. Nobody told them it would come anyway.',46),
        ('HallText',906,330,'sun_hall','Look at the great hall','Five arches, and room for five more. Above the middle one stands: "FOR OUR KING, WHO KEEPS US WARM." The word "warm" was carved again, much deeper, by somebody else.',60),
        ('BannerText',900,532,'sun_banner','Look at the banner','The mark of the King of the mountain. Somebody sewed a small patch on it, very neatly, where it had burned.',40),
        ('CornerText',180,384,'sun_corner','Look around','From here you can see the whole valley. There is one stone seat, and it faces the wrong way: to the road. Somebody was waiting for visitors.',44),
        ('GateText',1660,150,'sun_gate','Look at the wall beside the gate','Scratched into the stone: "No visitors. No sellers. No heroes. By order of the Right Hand." And below it, smaller: "Especially no heroes."',36)): look(n,x,y,id_,l,t,r)
    low_=(300,770,1080,880); east=(1180,790,1470,880); mid=(560,520,1060,640); court=(1200,540,1540,640); up_=(330,300,1070,420); upe=(1180,300,1500,420); top=(240,110,480,206)
    foe('Spear1','ember_spearman',420,806,low_,240,[(420,806),(560,820)],(-1,0)); foe('Ball1','magma_ball',850,840,low_); foe('Spear2','ember_spearman',676,836,low_,240,[(676,836),(900,826)],(-1,0)); foe('Lizard1','fire_lizard',1236,846,east,260,[(1236,846),(1370,840)])
    foe('Ash1','ashbound_warrior',866,574,mid,230,(),(-1,0)); foe('Ball2','magma_ball',700,600,mid); foe('Spear3','ember_spearman',1400,606,court,240,[(1400,606),(1250,580)],(-1,0)); foe('Ball3','magma_ball',1290,590,court)
    foe('Spear4','ember_spearman',476,376,up_,240,[(476,376),(640,370)],(1,0)); foe('Ash2','ashbound_warrior',790,390,up_,230,(),(-1,0)); foe('Ball4','magma_ball',620,392,up_); foe('Spear5','ember_spearman',1216,364,upe,240,[(1216,364),(1380,370)],(-1,0)); foe('Lizard2','fire_lizard',1330,384,upe,250,[(1330,384),(1440,360)]); foe('Golem','magma_golem',330,186,top,190,(),(1,0))
    S_.end('scenes/world/ashen_3.tscn',150,812,90,HOT,False)
