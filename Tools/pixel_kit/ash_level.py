"""Turns a volcano design (design_ash1.py, design_ash2.py) into a level of the game. Uses the level writer of the first island (place_scene.py),
but with its own ground: ash, lava that moves, basalt, tall cliffs, the glow beside the lava. build_ash1.py and build_ash2.py use it."""
from ash_place import *; from place_scene import *; import place_scene as PS_, ash_kit as AK
SCENE='res://scenes/actors/ash/'; HOT=('0.95, 0.62, 0.3, 1, 0.9, 0.38, 0.24, 1, 0.78, 0.72, 0.8, 1')
class AshKit(Kit):
    def __init__(s,plan,name):
        s.p=plan; s.name=name; s.dir=f'scenes/props/{name}'; s.pic=Pictures(f'assets/environment/{name}',() if name=='ash' else ('assets/environment/ash',)); s.share(); s.R='res://'+s.pic.dir+'/'; D=f'{GAME}/assets/environment/ash'; os.makedirs(D,exist_ok=True); big=lambda a:np.repeat(np.repeat(a,2,0),2,1)
        for n in('land','path','woods','cliff','water'): Image.fromarray(big(AK.A_[n])).save(f'{D}/terrain_{n}.png')
        old=list(WATER); WATER[:]=SEA; A=TR.atlas(TR.water(),.16,51,TR.s_water); WATER[:]=old; Image.fromarray(A).save(f'{D}/terrain_sea.png'); r='res://assets/environment/ash/terrain_'
        tileset(f'{s.pic.dir}/{name}_tiles.tres',[('land',r+'land.png',8,8,False),('path',r+'path.png',8,8,False),('woods',r+'woods.png',8,8,True),('cliff',r+'cliff.png',8,6,False),('water',r+'water.png',8,8,False),('sea',r+'sea.png',8,8,False)]); s.src={'land':0,'path':1,'woods':2,'cliff':3,'water':4,'sea':5}
        f=f'{D}/lava_edge.tres'; tileset('assets/environment/ash/lava_edge.tres',[('woods',r+'woods.png',8,8,True)]); q=open(f).read().replace('physics_layer_0/collision_layer = 1\n','physics_layer_0/collision_layer = 128\n'); open(f,'w').write(q)      # lava is a wall on its own layer: with the right armor you walk through it
    def share(s):
        """a picture that is the same in the folder of the first place is used from there"""
        P=s.pic; add=P.add
        def one(n,o,trim=True):
            r=add(n,o,trim); f=f'{GAME}/assets/environment/ash/{n}.png'; mine=f'{GAME}/{P.dir}/{n}.png'
            if mine!=f and os.path.exists(f) and n in P.own:
                a=np.array(Image.open(f).convert('RGBA'))
                if a.shape==P.own[n].shape and (a==P.own[n]).all(): del P.own[n]; os.path.exists(mine) and os.remove(mine)
            return r
        P.add=one
    def machine(s,name,frames,loop,rate,part,boxes=(),shadow='soft',foot=0):
        """a moving part of the factory: the frames that move, then one that stands still"""
        w,h=s.sheet(name,frames); q=Scene(); q.n(name.title().replace('_',''),'StaticBody2D',None,script=q.e(SC,WS+'ash/machine.gd'),collision_layer=1 if boxes else 0,collision_mask=0,rate=f'{rate:.1f}',loop=loop,part=part,**({'shadow':J(shadow)} if shadow else {})); q.n('Sprite','Sprite2D',texture=q.e(TX,s.pic.path(name)),hframes=len(frames),scale=X2,position=Ve(0,-h+foot))
        for i,(x,y,a,b) in enumerate(boxes): q.n('Shape' if i==0 else f'Shape{i+1}','CollisionShape2D',position=Ve(x,y),shape=q.r('RectangleShape2D',size=Ve(a,b)))
        q.save(f'{s.dir}/{name}.tscn')
PLAIN=('egrass_','ebush_')
class AshScene(LevelScene):
    def folder(s,n):
        if os.path.exists(f'{GAME}/{s.k.dir}/{n}.tscn'): return s.k.dir
        raise Exception(n)
    def boxes(s,B={},no_shadow=()):
        """a prop scene for every name that stands on the ground; the foot of the picture gives the solid part, unless B says otherwise"""
        made=set()
        for r in s.p.rec:
            if r[0]!='put' or not isinstance(r[1],str) or r[1].startswith(PLAIN) or r[1] in made or os.path.exists(f'{GAME}/{s.k.dir}/{r[1]}.tscn.keep') or r[1] in s.skip: continue
            n=r[1]; made.add(n); o=s.p.get(n); h,w=o.shape[:2]; a=o[-9:,:,3].any(0); xs=np.where(a)[0]; c=(xs[0]+xs[-1]+1)/2-w/2; b=B.get(n)
            if n.startswith('house_'): b=[(0,-24,(w-14)*2,44)]
            s.k.prop(n,b if b is not None else [(c*2,-9,max(10,(xs[-1]-xs[0])*2*.94),16)],'' if n in no_shadow else 'house' if n.startswith('house_') else 'soft' if w>40 else 'round',n.startswith('house_') or h>70)
    def lava(s,**k):
        """the ground, with moving lava and a sea; what glows beside the lava lies over it as one picture"""
        p=s.p; s.skip=set(k.pop('skip',())); e=k.pop('extra_open',None); e=p.pass_ if e is None else p.pass_|e; s.ground(extra_open=e|s.plain_ground(e,k.get('shut')),**k); TS=f'ExtResource("{[i+1 for i,(a,b) in enumerate(s.s.ext) if b.endswith("_tiles.tres")][0]}")'
        s.lava_edge()
        s.s.sub=[(t,{a:b.replace('river.gdshader','lava.gdshader') if isinstance(b,str) else b for a,b in q.items()}) for t,q in s.s.sub]; s.s.ext=[(t,q.replace('river.gdshader','lava.gdshader')) for t,q in s.s.ext]
        if p.seam is not None: s.s.n('Sea','TileMapLayer',parent='Ground',tile_set=TS,tile_map_data=terrain_cells(p.seam,s.k.src['sea']),collision_enabled='false',material=s.s.r('ShaderMaterial',shader=s.s.e('Shader','res://shaders/river.gdshader')))
        g=cv(p.o.shape[1],p.o.shape[0]); g[...,:3]=(255,110,50); g[...,3]=np.round(np.clip(p.glow_,0,1)*255).astype(np.uint8); g[g[...,3]==0]=0; s.k.pic.add('glow',g,False); s.under=[(g,0,0)]
    def lava_edge(s):
        """the edge of the walkable ground stays a wall only where there is no lava. The lava itself gets a second wall, on layer 8 (Player.LAVA_LAYER).
        Falls and the lava right beside a bridge stay shut for everybody"""
        p=s.p; L=p.Vw.copy()
        if p.seam is not None: L&=~ndi.binary_dilation(p.seam,K8)
        for a,b,j,k in p.falls: L[max(0,j-1):j+k+1,max(0,a-1):b+2]=False
        for t,a,b,q,w,_ in p.bridges:
            if t=='h': L[max(0,q-2):q+w+2,max(0,a-1):b+2]=False
        L[:,0]=L[:,-1]=False; L[0]=L[-1]=False; s.Lo=L&~s.Vo; q=[i for i,n in enumerate(s.s.nodes) if n.startswith('[node name="Edge" ')]; i=q[0]
        s.s.nodes[i]=re.sub(r'tile_map_data = PackedByteArray\("[^"]*"\)',lambda m:'tile_map_data = '+terrain_cells(~(s.Vo|s.Lo),2),s.s.nodes[i])
        s.s.n('LavaEdge','TileMapLayer',parent='Ground',tile_set=s.s.e('TileSet','res://assets/environment/ash/lava_edge.tres'),tile_map_data=terrain_cells(~s.Vo,0),self_modulate='Color(1, 1, 1, 0)'); s.s.n('LavaWalls','StaticBody2D',collision_layer=128,collision_mask=0)
    def plain_ground(s,extra,shut):
        """no invisible walls: ground that looks open is open. Grows from the places where you can walk to every point of the same height
        that has no rock, tree, thing, lava or cliff on it"""
        p=s.p; st=np.zeros_like(p.Vw)
        for i0,j,w,k,*_ in p.stairs: st[j+1:j+k+1,i0:i0+w]=True
        ok=((p.Vk|p.Vp)&~p.face&~p.Vw)|st|extra; full_=np.zeros((Hh,W),bool); bad=p.wet|p.facef|p.sea
        for x0,y0,x1,y1 in p.wild: full_[max(0,int(y1-max(12,(y1-y0)*.55))):max(0,int(y1)),max(0,int(x0+3)):max(0,int(x1-3))]=True
        men=[id(v) for v in p.F.values()]
        for r in p.rec:
            if r[0]=='put' and id(r[1]) not in men and not(isinstance(r[1],str) and r[1].startswith(PLAIN)): o=p.get(r[1]) if isinstance(r[1],str) else r[1]; h,w=o.shape[:2]; full_[max(0,int(r[3]-min(h,30))):max(0,int(r[3])),max(0,int(r[2]-w/2)):max(0,int(r[2]+w/2))]=True
        free=np.zeros_like(ok)
        for j in range(2,TH-1):
            for i in range(2,TW-1): b=np.s_[max(0,j*16-9):j*16+9,max(0,i*16-9):i*16+9]; free[j,i]=not(bad[b].any() or full_[b].mean()>.12)
        for x0,y0,x1,y1,n in p.box:                            # not behind a gate or a shrine
            if n in('lavagate','tunnel','shrine2','keygate'): free[:int(y1/16)+1,max(0,int(x0/16)-1):int(x1/16)+3]&=np.arange(int(y1/16)+1)[:,None]<int(y0/16)-3
        free&=~p.deepwood(~(p.Vk|st)&~p.Vw&~p.face)            # the dark rock between the basalt is no ground to walk on
        if shut is not None: free&=~ndi.binary_dilation(shut,K8)
        new=ok.copy()
        while True:
            g=np.zeros_like(new)
            for dj,di in((0,1),(0,-1),(1,0),(-1,0)): q=np.roll(new,(dj,di),(0,1)); g|=q&(np.roll(p.top_,(dj,di),(0,1))==p.top_)
            g&=free&~new
            if not g.any(): break
            new|=g
        lab_,n=ndi.label(new&~ok); print('  opened',int((new&~ok).sum()),'points of ground that looked open'); return new&~ok
    def things(s):
        """all the pictures and props of the drawing"""
        p,P=s.p,s.k.pic
        for r in p.rec:                                       # its own pictures first, so that nothing is taken from the green island
            if r[0]=='tree': P.add(r[1],p.get(r[1]),False)
            elif r[0]=='flat' and isinstance(r[1],str): P.add(r[1],p.get(r[1]),False)
        men=[id(v) for v in p.F.values()]; keep=[]; wild=[]                  # the enemies of the drawing walk by themselves here
        for r in p.rec: id(r[1]) in men or (wild if r[0]=='put' and isinstance(r[1],str) and r[1].startswith(PLAIN) else keep).append(r)
        trees=[r for r in keep if r[0]=='tree']; p.rec=[r for r in keep if r[0]!='tree']; s.fill(skip=s.skip,under=s.under)
        for _,n,X,Y,fl,k in trees:                            # deeper in the wood they get darker, by a shader
            s.nt+=1; m=dict(material=s.s.r('ShaderMaterial',shader=s.s.e('Shader','res://shaders/deep_wood.gdshader'),**{'shader_parameter/depth':f'{k/7:.3f}'})) if k else {}; s.s.n(f'T{s.nt}','Sprite2D',parent='World/Forest',texture=s.s.e(TX,P.path(n)),scale=X2,position=Ve(int(X)*2,int(Y)*2),offset=Ve(0,-P.get(n).shape[0]/2+2),**m,**(dict(flip_h='true') if fl else {}))
        for _,n,X,Y,fl,_,_ in wild: P.add(n,p.get(n),False); s.s.n(s.nm(n),'Sprite2D',parent='World',texture=s.s.e(TX,P.path(n)),position=Ve(i2(X),i2(Y)),offset=Ve(0,-P.get(n).shape[0]/2),scale=X2,**(dict(flip_h='true') if fl else {}))
        s.s.n('Lights','Node2D',z_index=2); M=s.s.r('CanvasItemMaterial',blend_mode=1)
        for i,(X,Y,r,c,a) in enumerate(p.lights): q=r*4*1.5/96; s.s.n(f'Light{i+1}','Sprite2D',parent='Lights',material=M,texture=s.s.e(TX,'res://assets/effects/fx_glow.png'),position=Ve(i2(X),i2(Y)),scale=Ve(round(q,2),round(q,2)),modulate=f'Color({c[0]/255:.3f}, {c[1]/255:.3f}, {c[2]/255:.3f}, {a*.75:.3f})')
    def foe(s,name,kind,x,y,room,sight=230,patrol=(),look_=(0,1),**more):
        s.inst(name,SCENE+kind+'.tscn',x,y,sight=f'{sight:.1f}',look=Ve(*look_),**more,**s.room(room),**(dict(patrol='PackedVector2Array('+', '.join(f'{v*S:g}' for p in patrol for v in(p[0]-x,p[1]-y))+')') if patrol else {}))
def reserve(s,x,y,w=26,h=32,name='thing'):
    """keeps a place free for something that is not in the drawing (a potion, somebody to talk to) and tells when it cannot stand there"""
    r=(x*SN-w/2,y*SN-h,x*SN+w/2,y*SN); hit=s.hit(r,1); b=np.s_[max(0,int(r[3]-6)):int(r[3]+3),max(0,int(r[0])):int(r[2])]; bad=[t for q,t in((s.wet,'lava'),(s.facef,'cliff'),(s.zones,'stairs or bridge')) if q[b].any()]
    if hit or bad: s.trouble.append(f'{name} ({x},{y}) in {hit} {bad}')
    s.box.append((*r,name))
def doorway(x,y):
    """grid points in front of and inside a gate, so that you can walk into it"""
    m=np.zeros((TH+1,TW+1),bool)
    for j in range(TH+1):
        for i in range(TW+1): m[j,i]=abs(i*T/S-x)<28 and -26<j*T/S-y<34
    return m
