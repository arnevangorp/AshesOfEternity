"""Volcano, level 2, place 3: the escape. The plan comes from design_ash5.py, which the owner approved as a picture. The lava that follows is not in the ground: it is drawn
by the game (lava_chase.gd, rising_lava.gdshader) with a picture that knows for every spot how far it is from the door.
Running it overwrites scenes/world/ashen_5.tscn, scenes/props/ashrun and assets/environment/ashrun. Run build_ash1.py and build_ash4.py first."""
import os; os.environ['NOWAVE']='1'
import design_ash5 as D5; from ash_level import *; from design_ash5 import *; import design_ash5; import place as PLC5
from build_ash4 import light_map,thin_out
import heapq
START=(196,372); POTS=[('PotionOne','pedestal_health',700,440),('PotionTwo','pedestal_health',1830,392)]
def more(s):
    for n,_,x,y in POTS: reserve(s,x,y,28,34,n)
Ash.more=more; os.environ['PLACE']='150x54x1.9'
def flow(p,q=4):
    """how far every spot of the cave is from the door, in game pixels, around the corners"""
    ok=(full(at(np.clip(p.cave,0,1))))&~p.facef; ok=ndi.binary_dilation(ok,np.ones((3,3)),iterations=6); g=ok[::q,::q]; h,w=g.shape; D=np.full((h,w),1e9); sx,sy=int(160*SN/q),int(318*SN/q); Q=[(0.,sy,sx)]; D[sy,sx]=0; N_=[(a,b,math.hypot(a,b)) for a in(-1,0,1) for b in(-1,0,1) if a or b]
    while Q:
        d,j,i=heapq.heappop(Q)
        if d>D[j,i]: continue
        for a,b,c in N_:
            y,x=j+a,i+b
            if 0<=y<h and 0<=x<w and g[y,x] and d+c<D[y,x]: D[y,x]=d+c; heapq.heappush(Q,(d+c,y,x))
    bad=D>1e8; D[bad]=0; far=D*q*2; near=ndi.distance_transform_edt(bad,return_distances=False,return_indices=True); far=far[near[0],near[1]]; far=cv2.GaussianBlur(cv2.resize(far.astype(np.float32),(W//2,Hh//2),interpolation=cv2.INTER_LINEAR),(0,0),2); rock=cv2.resize(bad.astype(np.uint8),(W//2,Hh//2),interpolation=0)>0
    v=np.clip(far.round(),0,65535).astype(int); o=np.zeros((Hh//2,W//2,4),np.uint8); o[...,0]=v>>8; o[...,1]=v&255; o[...,2]=np.where(rock,255,0); o[...,3]=255; print('  the way is',v[~rock].max(),'pixels'); return o
if __name__=='__main__':
    p=D5.plan(); D5.dark=lambda s:None; D5.rockfall=lambda *a:None; D5.furnish(p); [print('  !',t) for t in p.trouble]; thin_out(p); K=AshKit(p,'ashrun'); PP=lambda n:f'res://{K.dir}/{n}.tscn'
    big=lambda a:np.repeat(np.repeat(a,2,0),2,1); Image.fromarray(big(AK.A_['path'].copy())).save(f'{GAME}/{K.pic.dir}/terrain_path.png'); f=f'{GAME}/{K.pic.dir}/ashrun_tiles.tres'; z=open(f).read().replace('res://assets/environment/ash/terrain_path.png',f'res://{K.pic.dir}/terrain_path.png'); open(f,'w').write(z)
    S_=AshScene(K,'Ashen5',level_id=J('ashen_5'),level_name=J('The Way Out'),music=J('music_escape'),objective=J('Run!'),fixed_weather=J('none'))
    S_.lava(extra_open=doorway(2400,398),skip={'magmadoor','daymouth','chest'}); S_.boxes({'fallen':[(0,-8,120,16)]})
    Image.fromarray(big(AK.lava())).save(f'{GAME}/{K.pic.dir}/lava_tile.png'); K.pic.add('flow',flow(p),False)
    open(f'{GAME}/{K.pic.dir}/flow.png.import','a').close(); os.path.getsize(f'{GAME}/{K.pic.dir}/flow.png.import')==0 and os.remove(f'{GAME}/{K.pic.dir}/flow.png.import')
    d0=trim(magmadoor(66,112)); K.pic.add('arenadoor',d0,False); q=Scene(); h=d0.shape[0]; q.n('ArenaDoor','StaticBody2D',None,collision_layer=1,collision_mask=0); q.n('Sprite','Sprite2D',texture=q.e(TX,K.pic.path('arenadoor')),scale=X2,position=Ve(0,-h)); q.n('Shape','CollisionShape2D',position=Ve(0,-12),shape=q.r('RectangleShape2D',size=Ve(280,24))); q.save(f'{K.dir}/arenadoor.tscn')
    m=trim(D5.daymouth()); K.thing('cavegate','CaveGate',[m,m],WS+'village_gate.gd',(('PostWest',-112,-14,70,28),('PostEast',112,-14,70,28),('Back',0,-80,150,20),('Door',0,-12,150,24)))
    S_.things(); inst,look,N=S_.inst,S_.look,S_.s.n; inst('ArenaDoor',PP('arenadoor'),160,300); inst('Gate',PP('cavegate'),2400,372); inst('Chest1',W_+'chest.tscn',740,410,weapon_id=J('quarterstaff')); inst('Chest2',W_+'chest.tscn',1880,376,weapon_id=J('fire_gauntlet'))
    for n,f_,x,y in POTS: inst(n,W_+f_+'.tscn',x,y)
    look('WayText',1660,650,'run_way','Look at the wall','An arrow, scratched in a hurry. Next to it: "THIS WAY. DO NOT STOP TO READ THIS."',44)
    K.pic.add('dark',light_map(p,.70),False); N('Dark','Sprite2D',texture=S_.s.e(TX,K.pic.path('dark')),centered='false',scale=X2,z_index=25,material=S_.s.r('CanvasItemMaterial',blend_mode=3))
    N('Chase','Node2D',script=S_.s.e(SC,WS+'ash/lava_chase.gd'),z_index=26,flow=S_.s.e(TX,K.pic.path('flow'))); N('Lava','Sprite2D',parent='Chase',texture=S_.s.e(TX,K.pic.path('flow')),centered='false',scale=Ve(4,4),material=S_.s.r('ShaderMaterial',shader=S_.s.e('Shader','res://shaders/rising_lava.gdshader'),**{'shader_parameter/flow':S_.s.e(TX,K.pic.path('flow')),'shader_parameter/tile':S_.s.e(TX,f'res://{K.pic.dir}/lava_tile.png'),'shader_parameter/front':'0.0','shader_parameter/level_size':f'Vector2({PX}, {PY})'}))
    S_.end('scenes/world/ashen_5.tscn',*START,60,HOT,False)
