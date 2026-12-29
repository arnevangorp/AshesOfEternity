"""Turns a design of the third island (design_hollow1.py, design_hollow2.py) into a level of the game. What you walk on is one painted picture, exactly the approved design; the tiles under it only say
where you can walk, and let the water move. build_hollow1.py and build_hollow2.py use it."""
from ash_level import *; import place_scene as PS_, hollow_kit as HK, ash_kit as AK
NIGHT='0.55, 0.95, 0.88, 1, 0.72, 0.62, 0.95, 1, 0.85, 0.9, 1, 1'
class HollowKit(Kit):
    def __init__(s,plan,name):
        s.p=plan; s.name=name; s.dir=f'scenes/props/{name}'; s.pic=Pictures(f'assets/environment/{name}',() if name=='hollow' else ('assets/environment/hollow',)); s.R='res://'+s.pic.dir+'/'; D=f'{GAME}/assets/environment/hollow'; os.makedirs(D,exist_ok=True); big=lambda a:np.repeat(np.repeat(a,2,0),2,1)
        for n in('land','woods','water'): Image.fromarray(big(AK.A_[n])).save(f'{D}/terrain_{n}.png')
        r='res://assets/environment/hollow/terrain_'; tileset(f'{s.pic.dir}/{name}_tiles.tres',[('land',r+'land.png',8,8,False),('path',r+'land.png',8,8,False),('woods',r+'woods.png',8,8,True),('cliff',r+'land.png',8,8,False),('water',r+'water.png',8,8,False)]); s.src={'land':0,'path':1,'woods':2,'cliff':3,'water':4,'sand':0,'black':0}
def night_ground(p):
    """the painted ground, with the darkness that lies between the rocks"""
    z=p.o[...,:3].astype(float); far=ndi.distance_transform_edt(~(p.walk|p.pathf|p.wet|p.facef|p.zones)); k=np.clip((far-20)/120.,0,.78); k=(np.floor(k*7+F.bayer(Hh,W)*.9)/7)[...,None]; return np.clip(z*(1-k)+np.array((18,20,46))*k,0,255).astype(np.uint8)
class HollowScene(AshScene):
    def painted(s,extra=None,shut=None,skip=(),bake=()):
        """bake = things nobody can walk behind (boards over the water, posts): they are painted on the ground"""
        p=s.p; s.skip=set(skip)
        wet=p.wet&~p.facef
        for q in sorted([q for q in p.rec if q[0]=='put' and isinstance(q[1],str) and q[1].startswith(tuple(bake) or ('\0',))],key=lambda q:q[3]): o=p.get(q[1]); o=o[:,::-1] if q[4] else o; paste(p.o,o,int(round(q[2]-o.shape[1]/2)),int(round(q[3]-o.shape[0]))); g=cv(W,Hh); paste(g,o,int(round(q[2]-o.shape[1]/2)),int(round(q[3]-o.shape[0]))); wet&=~(g[...,3]>0)
        if bake: p.rec=[q for q in p.rec if not(q[0]=='put' and isinstance(q[1],str) and q[1].startswith(tuple(bake)))]
        base=night_ground(p); e=p.pass_ if extra is None else p.pass_|extra; s.ground(extra_open=e|s.plain_ground(e,shut),shut=shut); s.Lo=np.zeros_like(s.Vo); s.under=[]
        keep=[]                                                             # of the tiles only the walls stay, and a breath of moving water
        for n in s.s.nodes:
            m=re.match(r'\[node name="(\w+)" type="TileMapLayer" parent="Ground"',n)
            if m and m.group(1)!='Edge': continue
            keep.append(n)
        s.s.nodes=keep; Image.fromarray(base).save(f'{GAME}/{s.k.pic.dir}/ground.png'); Image.fromarray((wet*255).astype(np.uint8)).save(f'{GAME}/{s.k.pic.dir}/water_mask.png'); i=next(i for i,n in enumerate(s.s.nodes) if '[node name="Ground"' in n)
        s.s.n('Painted','Sprite2D',parent='Ground',texture=s.s.e(TX,s.k.R+'ground.png'),centered='false',scale=X2,z_index=-1,material=s.s.r('ShaderMaterial',shader=s.s.e('Shader','res://shaders/night_water.gdshader'),**{'shader_parameter/mask':s.s.e(TX,s.k.R+'water_mask.png')})); q=s.s.nodes.pop(); s.s.nodes.insert(i+1,q)
        s.s.n('Night','CanvasModulate',color='Color(0.86, 0.88, 1, 1)')
    def houses(s,H,rooms,titles):
        """every house you can reach has a door. Tells which ones cannot be reached"""
        lab_,_=ndi.label(s.Vo); start=lab_[int(round(s.start[1]*SN/16)),int(round(s.start[0]*SN/16))]; out=[]
        for i,(n,x,y,fl) in enumerate(H):
            if n not in rooms and i not in rooms: continue
            o=s.p.get(n); dx=(door_of(o)-o.shape[1]/2)*(-1 if fl else 1)/SN; g=[(int(round((x+dx)*SN/16)),int(round(y*SN/16))+k) for k in(0,1,2)]; ok=any(0<=b<TH+1 and lab_[b,a]==start for a,b in g); out.append((i,n,x,y,ok)); r=rooms.get(i,rooms.get(n))
            if ok: s.node(f'House{i+1}Door','house_door.gd',x+dx,y+4/SN,room=s.s.e(PS,f'res://scenes/world/houses/{r}.tscn'),title=J(titles[r]))
        [print('  ! nobody can reach house',*q[:4]) for q in out if not q[4]]; print('  doors',sum(q[4] for q in out)); return out
def door_of(o): a=o[-2:,:,3].any(0); return float(np.where(a)[0].mean())
def pyboxes(p): return {f'ruin_{i}':[(0,-24,(p.get(f'ruin_{i}').shape[1]-24)*2,42)] for i in range(7)}
