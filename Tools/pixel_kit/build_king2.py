"""Volcano, level 4, place 2: inside the castle of the King of the Volcano, the biggest place of the game. The plan comes from design_king2.py, which the owner approved as a picture.
Running it overwrites scenes/world/ashen_boss.tscn, scenes/props/kingcastle and assets/environment/kingcastle. Run build_ash4.py (lava_wall) and build_coldcave.py first."""
import os; os.environ['PLACE']='190x108x3.64'
import design_king2 as D2; D2.IN_GAME=True
from place_scene import *; from design_king2 import *; from ash_level import AshScene, SCENE, HOT
import math
from ash_place import trim
# lamps and fires with frames of their own: the same drawing, the flames a bit further each time
_fl=D2.flames; PH=[0.]
def flames_(o,x,y,w,h,ph=0.): _fl(o,x,y,w,h*(1+.06*math.sin(PH[0]*2+ph)),ph+PH[0])
D2.flames=flames_
def frames(f,n=6):
    r=[]
    for i in range(n): PH[0]=-2*math.pi*i/n; r.append(f())
    PH[0]=0.; return r
def skydoor(open_=False):
    """the door beside the throne: dark iron and wood, and behind it the evening over the sea"""
    w,h=104,150; o=cv(w,h); T=CA.TOP; C=CA.WAL; Y,X=np.mgrid[0:h,0:w]; a=lambda q:((np.abs(X-w/2+.5)<34+q)&(Y>=52)&(Y<h))|(np.hypot(X-w/2+.5,Y-52)<34+q)&(Y<52)
    o[a(14)]=(*T[1],255); o[a(12)]=(*T[3],255); o[a(12)&~np.roll(a(12),1,0)]=(*T[5],255); o[a(12)&((np.degrees(np.arctan2(Y-52,X-w/2+.5))%22<1.6)&(Y<52)|(Y>=52)&(Y%17==0))]=(*T[1],255); o[a(4)]=(*T[1],255); o[a(2)]=(*RCK[0],255); m=a(0)
    if open_:
        hz=104; v=np.clip((Y-18)/(hz-18.),0,1); B=F.bayer(h,w); sk=F.ramp_at([H('2a1f4a'),H('5a3a6e'),H('a8567a'),H('ec8a5c'),H('ffd08a')],v,B,.9); o[m,:3]=sk[m]; q=m&(Y>=hz); o[q,:3]=F.ramp_at([H('ffb878'),H('a0648c'),H('4e4a86'),H('2c2f62')],np.clip((Y-hz)/40.,0,1),B,.9)[q]; q=m&(np.hypot(X-w*.5,Y-hz)<9)&(Y<hz); o[q,:3]=H('fff2c4'); q=m&(Y>hz)&(np.abs(X-w*.5)<3+(Y-hz)*.4)&((X*3+Y*7)%11<4); o[q,:3]=H('ffe2a4')
        for x0,b,c in((30,13,'3a2f5e'),(70,18,'32284f')): q=m&(Y<hz)&(Y>hz-b+np.abs(X-x0)*.9); o[q,:3]=H(c)
        for sx in(0,1): x0=(w//2-34 if sx==0 else w//2+27); q=m&(X>=x0)&(X<x0+7); o[q,:3]=H('2c1a22'); q=m&(X==(x0+6 if sx==0 else x0)); o[q,:3]=H('7a4a3c')
    else:
        o[m,:3]=H('4a2c2c'); q=m&(X%9<1); o[q,:3]=H('2c1a22'); q=m&(X%9==1); o[q,:3]=H('6e4436'); q=m&(np.abs(X-w/2+.5)<1.2); o[q,:3]=RCK[0]
        for y in(44,84,124): q=m&(Y>=y)&(Y<y+7); o[q,:3]=RCK[2]; q=m&(Y==y); o[q,:3]=RCK[5]; q=m&(Y>y+1)&(Y<y+5)&(X%10>6); o[q,:3]=FIRE[1]
        for sx in(-1,1): x=w//2+sx*7; rect(o,x-2,98,x+3,108,FIRE[2]); rect(o,x-1,100,x+2,106,RCK[0])
    return o
def cavehole():
    """the hole behind the rock, frost on its edge"""
    w,h=74,54; o=cv(w,h); Y,X=np.mgrid[0:h,0:w]; r=rnd(3).rand(h,w); n=np.abs(((X*7)%13)-6)*.7; d=np.where(Y>=30,np.abs(X-w/2),np.hypot(X-w/2,(Y-30)*1.05)); o[d<33-n*.5]=(*H('80b0c8'),255); o[(d<33-n*.5)&(r<.35)]=(*H('ecfaf8'),255); o[d<30-n]=(*H('34557f'),255); o[d<27-n]=(*H('16203a'),255); o[(d<22-n)&(Y<h-4)]=(*H('0a0f20'),255); o[(d<20)&(Y>h-9)&(r<.5)]=(*H('22355a'),255); return o
ROCK=(118,622)
POTS=[('PotionIn','pedestal_health',694,900),('PotionHallA','pedestal_health',578,440),('PotionHallB','pedestal_mana',934,440),('PotionBalcony','pedestal_health',758,150),('PotionBeds','pedestal_health',428,480),('PotionForge','pedestal_mana',110,252),('PotionStore','pedestal_health',606,206),('PotionTrain','pedestal_health',444,700),('PotionArms','pedestal_health',900,212),('PotionMap','pedestal_mana',984,710),('PotionLow','pedestal_health',1310,730),('PotionStairsA','pedestal_health',1372,634),('PotionStairsB','pedestal_mana',1440,634),('LilyFont','lily_font',1180,632)]
if __name__=='__main__':
    p=D2.plan(); p.report()
    torches=[q for q in p.props if q[4]==0 and q[3].shape==K_.shape] if (K_:=CA.KK.walltorch(1)) is not None else []; [paste(p.o,q,int(round(x)),int(round(y))) for q,x,y in p.dec]; hole=cavehole(); paste(p.o,hole,int(ROCK[0]*SN-hole.shape[1]/2),int(600*SN-hole.shape[0]+1))
    K=Kit(p,'kingcastle',None); PRO=K.dir; R=K.R; PP=lambda n:f'res://{PRO}/{n}.tscn'; wd=K.wd
    S_=LevelScene(K,'AshenBoss',level_id=J('ashen_boss'),level_name=J('The Castle of the King'),music=J('music_castle'),objective=J('Somewhere in here he sits. Find the big stairs in the east.'),fixed_weather=J('none'),end_film=J('crossing')); N=S_.s.n; e=S_.s.e; foe=lambda *a,**k:AshScene.foe(S_,*a,**k)
    done=set()
    def prop(n,boxes,shadow='soft'): done.add(n); K.prop(n,boxes,shadow)
    def moving(n,fr,boxes,speed,glow,shadow='soft'):
        """a thing with fire in it"""
        done.add(n); w,h=K.sheet(n,fr); q=Scene(); q.n(n.title().replace('_',''),'StaticBody2D',None,script=q.e(SC,WS+'prop.gd'),collision_layer=1,collision_mask=0,**({'shadow':J(shadow)} if shadow else {})); q.n('Sprite','Sprite2D',texture=q.e(TX,R+n+'.png'),hframes=len(fr),scale=X2,position=Ve(0,-h),script=q.e(SC,WS+'mill_sails.gd'),speed=f'{speed:.1f}')
        for i,(x,y,a,b) in enumerate(boxes): q.n('Shape' if i==0 else f'Shape{i+1}','CollisionShape2D',position=Ve(x,y),shape=q.r('RectangleShape2D',size=Ve(a,b)))
        for i,(x,y,s) in enumerate(glow): q.n('Fire' if i==0 else f'Fire{i+1}','Node2D',script=q.e(SC,WS+'fire_glow.gd'),position=Ve(x,y),scale=Ve(s,s))
        q.save(f'{PRO}/{n}.tscn')
    moving('brazier',frames(lambda:D2.brazier()),[(0,-14,56,26)],9,[(0,-150,1.6)]); moving('stairpost',frames(lambda:D2.post()),[(0,-12,72,24)],9,[(0,-200,1.1)])
    for i in range(3): moving(f'oven_{i}',frames(lambda i=i:furnace(i)),[(0,-14,180,28)],8,[(0,-46,2.4)],'')
    prop('lavathrone',[(0,-46,640,92)],'')
    names={r[1] for r in p.rec if r[0]=='put' and isinstance(r[1],str)}-done
    for n in sorted(names):
        o=p.get(n); a=o[-9:,:,3].any(0); xs=np.where(a)[0]; c=(xs[0]+xs[-1]+1)/2-o.shape[1]/2; deep=dict(maptable=70,bunk_a=44,bunk_b=44,bunk_c=44,eattable=32,smithtable=30,orecart=26).get(n,20); prop(n,[(c*2,-deep/2,max(12,(xs[-1]-xs[0])*2*.96),deep)],'soft' if o.shape[1]>24 else 'round')
    K.thing('skydoor','SkyDoor',[skydoor(False),skydoor(True)],WS+'village_gate.gd',(('PostWest',-84,-12,40,24),('PostEast',84,-12,40,24),('Door',0,-12,128,24)))
    rk=D2.rockpic(); K.pic.add('coldrock',trim(rk),False); h=trim(rk).shape[0]; q=Scene(); q.n('ColdRock','StaticBody2D',None,script=q.e(SC,WS+'ash/cold_rock.gd'),collision_layer=1,collision_mask=0,room=q.e(PS,'res://scenes/world/cold_cave.tscn')); q.n('Sprite','Sprite2D',texture=q.e(TX,K.pic.path('coldrock')),position=Ve(0,14),offset=Ve(0,-h/2),scale=X2); q.n('Rock','CollisionShape2D',position=Ve(0,-22),shape=q.r('RectangleShape2D',size=Ve(190,72))); q.save(f'{PRO}/coldrock.tscn')
    # the building: the painted plan cut into tiles
    atlas,cells,n=p.sheet_tiles(p.o); Image.fromarray(np.repeat(np.repeat(atlas,2,0),2,1)).save(f'{GAME}/{K.pic.dir}/castle.png'); print('different tiles',n,'of',len(cells),atlas.shape)
    ts=['[gd_resource type="TileSet" load_steps=3 format=3]\n',f'[ext_resource type="Texture2D" path="{R}castle.png" id="1"]','\n[sub_resource type="TileSetAtlasSource" id="a0"]\nresource_name = "castle"\ntexture = ExtResource("1")\ntexture_region_size = Vector2i(32, 32)']+[f'{i%64}:{i//64}/0 = 0' for i in range(n)]+['\n[resource]\ntile_size = Vector2i(32, 32)\nsources/0 = SubResource("a0")']; open(f'{GAME}/{K.pic.dir}/castle.tres','w').write('\n'.join(ts)+'\n')
    from level_kit import pack
    N('Ground','Node2D',z_index=-20); N('Castle','TileMapLayer',parent='Ground',tile_set=e('TileSet',R+'castle.tres'),tile_map_data=pack(cells),collision_enabled='false'); N('Decals','Node2D',z_index=-10); N('Walls','StaticBody2D',collision_layer=1,collision_mask=0); N('LavaWalls','StaticBody2D',collision_layer=128,collision_mask=0); N('World','Node2D',y_sort_enabled='true')
    sol=p.solids(); print('wall boxes',len(sol))
    for i,(x,y,w,h) in enumerate(sol): N(f'W{i+1}','CollisionShape2D',parent='Walls',position=Ve(x+w/2,y+h/2),shape=S_.s.r('RectangleShape2D',size=Ve(w,h)))
    for i,(x0,y0,x1,y1) in enumerate(((14,8,26,84),(26,54,98,66),(98,8,110,66),(290,4,302,66),(224,54,290,66),(352,0,364,84),(302,30,352,42))): a,b=G(62+x0,178+y0); c,d=G(62+x1,178+y1); N(f'L{i+1}','CollisionShape2D',parent='LavaWalls',position=Ve((a+c)/2,(b+d)/2),shape=S_.s.r('RectangleShape2D',size=Ve(c-a+8,d-b+8)))
    S_.fill(); inst,look,node,mark=S_.inst,S_.look,S_.node,S_.mark
    for i,(ys,x,y,_,_) in enumerate(torches): N(f'WallTorch{i+1}',parent='World',inst=e(PS,'res://scenes/props/keep/walltorch.tscn'),position=Ve(i2(x),i2(y)))
    for n,f_,x,y in POTS:
        if not p.free(x*SN,y*SN,20): print('  ! no floor for',n)
        inst(n,W_+f_+'.tscn',x,y)
    inst('Gate',PP('skydoor'),1562,271); inst('ColdRock',PP('coldrock'),*ROCK); inst('Chest',W_+'chest.tscn',1125,204,weapon_id=J('forge_hammer'))
    node('ArenaWalls','ash/fire_walls.gd',1419,574); N('South',parent='World/ArenaWalls',inst=e(PS,'res://scenes/props/ashhall/lava_wall.tscn'),position=Ve(0,0),wide='250.0',scale=Ve(1.25,1)); mark('BossStart',1419,622)
    hall=(1216,300,1626,540); inst('King',SCENE+'volcano_king.tscn',1418,312,passive='true',look=Ve(0,1),**S_.room(hall)); a,b=G(1240,320); c,d=G(1600,500); mx,my=G(1420,424)
    N('BossFight','Node',script=e(SC,WS+'ash/volcano_fight.gd'),boss='NodePath("../World/King")',entry='NodePath("../World/ArenaWalls")',exit='NodePath("../World/ArenaWalls")',ring=f'Rect2({a}, {b}, {c-a}, {d-b})',talk_id=J('volcano_king'),middle=Ve(mx,my))
    # who lives here: everybody stays in his own room
    gh=(566,430,944,712); bal=(704,140,814,300); lng=(140,608,552,636); tr=(172,704,458,784); mid=(256,350,302,600); fo=(178,196,300,258); fo2=(376,190,440,258); cor=(92,318,468,344); up=(484,176,522,470); sto=(560,164,654,228); arm=(874,168,1062,230); ac=(970,306,1006,470); e1=(1010,360,1180,386); e2=(1104,190,1146,350); e3=(1010,448,1158,474); e4=(1122,480,1160,600); road=(1122,608,1460,638); low=(800,752,1322,782); lowe=(1290,644,1326,746); maps=(976,696,1088,716); lw=(484,752,712,782)
    foe('Hall1','ember_spearman',690,540,gh,230,[(690,540),(690,640)]); foe('Hall2','ember_spearman',830,540,gh,230,[(830,640),(830,540)]); foe('Hall3','ashbound_warrior',640,650,gh,220,(),(1,0)); foe('Hall4','ashbound_warrior',872,650,gh,220,(),(-1,0)); foe('Hall5','magma_golem',758,470,gh,260); foe('Hall6','magma_ball',700,690,gh); foe('Hall7','magma_ball',820,690,gh)
    foe('Balcony1','ember_spearman',730,200,bal,220); foe('Balcony2','ember_spearman',788,200,bal,220)
    foe('Long1','ashbound_warrior',420,626,lng,230,[(420,626),(520,626)],(1,0)); foe('Long2','ember_spearman',330,626,lng,230,(),(1,0)); foe('Long3','fire_lizard',200,626,lng,240,[(200,626),(290,626)],(1,0))
    foe('Mid1','ashbound_warrior',280,480,mid,220); foe('Mid2','ember_spearman',280,400,mid,220)
    foe('Train1','ashbound_warrior',290,730,tr,220); foe('Train2','ashbound_warrior',330,768,tr,220,(),(-1,0)); foe('Train3','ember_spearman',392,764,tr,220,(),(-1,0)); foe('Low0','factory_worker',620,772,lw,220,[(620,772),(520,772)],(-1,0))
    foe('Forge1','factory_worker',190,212,fo,220,(),(0,-1)); foe('Forge2','factory_worker',250,246,fo,220,[(250,246),(190,250)]); foe('Furnace','living_furnace',330,250,(300,250,350,258),240); foe('Forge3','factory_worker',392,250,fo2,220,(),(0,-1)); foe('Cor1','magma_ball',140,332,cor); foe('Cor2','ashbound_warrior',420,332,cor,230,[(420,332),(330,332)],(-1,0))
    foe('Up1','magma_ball',503,280,up); foe('Up2','ember_spearman',503,400,up,230); foe('Store1','fire_lizard',610,222,sto,230,[(610,222),(580,218)])
    foe('Arms1','ashbound_warrior',930,210,arm,220); foe('Arms2','ashbound_warrior',1010,210,arm,220,(),(-1,0)); foe('Arms3','ember_spearman',988,380,ac,230,[(988,380),(988,330)],(0,1)); foe('East1','magma_ball',1090,374,e1); foe('East2','ember_spearman',1125,290,e2,230); foe('East3','ashbound_warrior',1070,462,e3,230,[(1070,462),(1130,462)],(-1,0)); foe('East4','ember_spearman',1140,560,e4,230,(),(0,-1))
    foe('Road1','ashbound_warrior',1240,626,road,230,[(1240,626),(1160,626)],(-1,0)); foe('Road2','magma_golem',1320,624,road,250,(),(-1,0)); foe('Low1','magma_ball',930,770,low); foe('Low2','fire_lizard',1000,770,low,240,[(1000,770),(1080,770)],(-1,0)); foe('Low3','ember_spearman',1110,770,low,230,(),(-1,0)); foe('Low4','ashbound_warrior',1210,770,low,230,(),(-1,0)); foe('Low5','magma_ball',1308,700,lowe); foe('Map1','ashbound_warrior',1060,708,maps,200,(),(-1,0))
    for n,x,y,id_,l,t,r in (('BedText',208,476,'kc_beds','Look at the beds','Every bed has a name, burnt into the wood with one finger. He knew all of them.',50),('TableText',1032,696,'kc_map','Look at the map','Five islands. Under the third one somebody has written: "Nobody comes back from here."',60),('BannerText',670,424,'kc_banner','Look at the banner','An arrow that points up. They fought under it for a mountain that never let them go.',40),('SwordText',896,182,'kc_swords','Look at the weapons','Forty-one swords, all of them bent by the heat. He kept every single one.',44),('OvenText',276,192,'kc_oven','Look at the oven','It has been burning for four hundred years. Nobody here remembers who lit it.',44),('EffigyText',378,730,'kc_effigy','Look at the dolls','Dolls of straw to train on. All of them are burnt on the same side.',44),('DoorText',1380,614,'kc_stairs','Look at the wall','"He never sleeps. If he sleeps, the mountain wakes."',40),('BalconyText',758,142,'kc_window','Look out of the window','From here you can see all the stairs. He has watched you the whole way up.',40)): look(n,x,y,id_,l,t,r)
    S_.end('scenes/world/ashen_boss.tscn',758,892,120,HOT,False)
