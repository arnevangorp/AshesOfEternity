"""Turns a Plan (see plan.py) into a level of the game: tiles, props with collision, stairs, bridges, falls, fences, woods.
build_cave.py, build_camp.py and build_lily.py use it. Every place has its own folder for pictures and one for prop scenes."""
from plan import *; from level_kit import *; import re
G=lambda x,y:(int(round(x*S/2))*2,int(round(y*S/2))*2); i2=lambda v:int(round(v))*2; VA='res://'+VILLAGE+'/'; W_='res://scenes/world/'; WS='res://scripts/world/'
ORDER=('camp','cave','lily','field','fort','front')
class Kit:
    """pictures and prop scenes of one place"""
    def __init__(s,plan,name,road=None,extra=()):
        s.p=plan; s.name=name; s.dir=f'scenes/props/{name}'; s.pic=Pictures(f'assets/environment/{name}',tuple(f'assets/environment/{n}' for n in ORDER if n!=name)+(RUINS,KEEP)); s.R='res://'+s.pic.dir+'/'
        if road is not None: Image.fromarray(np.repeat(np.repeat(road,2,0),2,1)).save(f'{GAME}/{s.pic.dir}/terrain_road.png')
        tileset(f'{s.pic.dir}/{name}_tiles.tres',[('land','res://'+RUINS+'/terrain_land.png',8,8,False),('path',(s.R+'terrain_road.png') if road is not None else VA+'terrain_path.png',8,8,False),('woods',VA+'terrain_woods.png',8,8,True),('cliff','res://'+RUINS+'/terrain_cliff.png',8,6,False),('water',VA+'terrain_water.png',8,8,False),*extra]); s.src={n:i+5 for i,(n,*_) in enumerate(extra)}|{'cliff':3,'land':0}
    def wd(s,n): return s.p.get(n).shape[1]*2
    def prop(s,n,boxes,shadow='round',fades=False,extra=None): s.pic.add(n,s.p.get(n),True); solid_prop(s.pic,n,s.dir,boxes,shadow,fades,extra)
    def sheet(s,n,fr): h=max(x.shape[0] for x in fr); w=max(x.shape[1] for x in fr); w+=w%2; o=np.zeros((h,w*len(fr),4),np.uint8); [paste(o,x,i*w,h-x.shape[0]) for i,x in enumerate(fr)]; s.pic.add(n,o,False); return w,h
    def thing(s,name,node,frames,script,boxes=(),glow=None,z=None,**k):
        """a thing with its own script: sheet of frames, boxes = (node name, x, y, w, h)"""
        w,h=s.sheet(name,frames); q=Scene(); q.n(node,'StaticBody2D',None,script=q.e(SC,script),collision_layer=1,collision_mask=0,**k)
        if glow: q.n('Glow','Sprite2D',texture=q.e(TX,'res://assets/effects/fx_glow.png'),position=Ve(*glow[:2]),scale=Ve(glow[2],glow[2]),modulate=glow[3])
        q.n('Sprite','Sprite2D',texture=q.e(TX,s.pic.path(name)),hframes=len(frames),scale=X2,position=Ve(0,-h)); [q.n(n,'CollisionShape2D',position=Ve(x,y),shape=q.r('RectangleShape2D',size=Ve(a,b))) for n,x,y,a,b in boxes]; q.save(f'{s.dir}/{name}.tscn')
class LevelScene:
    def __init__(s,kit,node,**k):
        s.k=kit; s.p=kit.p; s.s=Scene(); s.cnt={}; s.nt=0; s.s.n(node,'Node2D',None,script=s.s.e(SC,WS+'level.gd'),level_size=f'Vector2i({PX}, {PY})',**k)
    def nm(s,n): b=n.title().replace('_',''); s.cnt[b]=s.cnt.get(b,0)+1; return b+(f'_{s.cnt[b]}' if s.cnt[b]>1 else '')
    def folder(s,n):
        for f in(s.k.dir,*(f'scenes/props/{x}' for x in(*ORDER,'ruins','keep','village'))):
            if os.path.exists(f'{GAME}/{f}/{n}.tscn'): return f
        raise Exception(n)
    def pic_of(s,o,base):
        P=s.k.pic; k=next((n for n,v in P.own.items() if v.shape==o.shape and (v==o).all()),None)
        if k is None: k=f'{base}_{sum(n.startswith(base) for n in P.own)+1}'; P.add(k,np.pad(o,((0,0),(0,o.shape[1]%2),(0,0))),False)
        return k
    def decal(s,n,x,y,w,h,name=None,**k): s.s.n(name or s.nm(n),'Sprite2D',parent='Decals',texture=s.s.e(TX,s.k.pic.path(n)),position=Ve(i2(x)+w,i2(y)+h),scale=X2,**k)
    def ground(s,extra_open=None,shut=None,first=None):
        """tile layers. extra_open / shut = grid points that can be walked on or not, besides the plan"""
        p=s.p; N=s.s.n; TS=s.s.e('TileSet',s.k.R+f'{s.k.name}_tiles.tres'); N('Ground','Node2D',z_index=-20)
        def layer(name,data,**k): N(name,'TileMapLayer',parent='Ground',tile_set=TS,tile_map_data=data,collision_enabled='false',**k)
        st=np.zeros_like(p.Vw)
        for i0,j,w,k,*_ in p.stairs: st[j+1:j+k+1,i0:i0+w]=True
        layer('Grass',terrain_cells(np.ones_like(p.Vw),0)); layer('Water',terrain_cells(p.Vw,4),material=s.s.r('ShaderMaterial',shader=s.s.e('Shader','res://shaders/river.gdshader')))
        for n,(m,k) in enumerate(p.L): g=m&~p.Vw; d=drop(m,k,p.Vw); d[p.Vw]=0; f=d>0; layer(f'Cliff{n+1}',terrain_cells(f|(g&ndi.binary_dilation(f,K8)),s.k.src[p.mat[n][0]],8,6,rows_of(d))); layer(f'High{n+1}',terrain_cells(g,s.k.src[p.mat[n][1]]))
        layer('Woods',terrain_cells(p.deepwood(~(p.Vk|st)&~p.Vw&~p.face)&~getattr(p,'nowood',np.zeros_like(p.Vw)),2)); [layer(n,terrain_cells(v,s.k.src[q])) for n,q,v in getattr(p,'floors_',())]; layer('Path',terrain_cells(p.Vp|st,1))
        Vo=(((p.Vk|p.Vp)&~p.face&~p.Vw)|st|(p.pass_&~(p.face&~st)))
        if shut is not None: Vo&=~shut
        if extra_open is not None: Vo|=extra_open
        Vo[:,0]=Vo[:,-1]=False; Vo[0]=Vo[-1]=False; s.Vo=Vo
        N('Edge','TileMapLayer',parent='Ground',tile_set=TS,tile_map_data=terrain_cells(~Vo,2),self_modulate='Color(1, 1, 1, 0)'); N('Decals','Node2D',z_index=-10); N('Walls','StaticBody2D',collision_layer=1,collision_mask=0); N('World','Node2D',y_sort_enabled='true')
        for i,(x,y,w,h) in enumerate(((-8,PY/2,16,PY),(PX+8,PY/2,16,PY),(PX/2,-8,PX,16),(PX/2,PY+8,PX,16))): N(f'Edge{i+1}','CollisionShape2D',parent='Walls',position=Ve(x,y),shape=s.s.r('RectangleShape2D',size=Ve(w,h)))
    def wall(s,line,r=7,parent='Walls'):
        """solid line through game points"""
        for p,q in zip(line,line[1:]):
            p,q=np.array(p,float),np.array(q,float); L=float(np.hypot(*(q-p)))
            if L>1: s.cnt['F']=s.cnt.get('F',0)+1; c=(p+q)/2; s.s.n(f'Fence{s.cnt["F"]}','CollisionShape2D',parent=parent,position=Ve(round(c[0],1),round(c[1],1)),rotation=f'{math.atan2(q[1]-p[1],q[0]-p[0])+math.pi/2:.4f}',shape=s.s.r('CapsuleShape2D',radius=f'{r:.1f}',height=f'{round((L+2*r)/4)*4:.1f}'))
    def fill(s,skip=(),under=()):
        """everything the plan put down. skip = names that get their own scene, under = pictures that lie at the bottom, as (picture, x, y)"""
        p,N,P,e=s.p,s.s.n,s.k.pic,s.s.e; N('Forest','Node2D',parent='World',y_sort_enabled='true'); N('Fences','Node2D',parent='World',y_sort_enabled='true')
        for o,x,y in under: n=s.pic_of(o,'inside'); s.decal(n,x,y,P.get(n).shape[1],P.get(n).shape[0])
        for r in p.rec:
            if r[0]=='shade': _,x,y,m=r; o=cv(m.shape[1],m.shape[0]); o[m]=(20,14,40,98); n=s.pic_of(o,'shade'); o=P.get(n); s.decal(n,x,y,o.shape[1],o.shape[0])
        for r in p.rec:
            t=r[0]
            if t=='dec': _,b,o,x,y=r; n=s.pic_of(o,b); s.decal(n,x,y,o.shape[1]+o.shape[1]%2,o.shape[0])
            elif t=='fall': _,fr,x,y=r; s.cnt['Fall']=s.cnt.get('Fall',0)+1; n=f'fall_{s.cnt["Fall"]}'; w,h=s.k.sheet(n,fr); s.decal(n,x,y,w,h,name=f'Fall{s.cnt["Fall"]}',hframes=6,script=e(SC,WS+'mill_sails.gd'),speed='9.0')
            elif t=='rail': _,o,X,Y,srt=r; n=s.pic_of(o,'rail'); N(s.nm('BridgeRail'),'Sprite2D',parent='World',texture=e(TX,P.path(n)),position=Ve(i2(X),i2(Y)),offset=Ve(0,-P.get(n).shape[0]/2),scale=X2)
            elif t=='flat': _,n,X,Y,fl=r; n=n if isinstance(n,str) else s.pic_of(n,'floor'); (n in P.own or os.path.exists(f'{GAME}/{P.home(n)}/{n}.png')) or P.add(n,p.get(n),False); N(s.nm(n),'Sprite2D',parent='Decals',texture=e(TX,P.path(n)),position=Ve(i2(X),i2(Y)),scale=X2,**(dict(flip_h='true') if fl else {}))
            elif t=='log':
                _,n,X,Y=r; (n in P.own or os.path.exists(f'{GAME}/{P.home(n)}/{n}.png')) or P.add(n,p.pic[n],False); s.nt+=1; N(f'L{s.nt}','Sprite2D',parent='World/Fences',texture=e(TX,P.path(n)),position=Ve(i2(X),i2(Y)),offset=Ve(0,-P.get(n).shape[0]/2),scale=X2)
            elif t=='hang': _,n,X,Y,Yp=r; n in P.own or P.add(n,p.get(n),False); N(s.nm(n),'Sprite2D',parent='World',texture=e(TX,P.path(n)),position=Ve(i2(X),i2(Y)),offset=Ve(0,-P.get(n).shape[0]/2-(round(Y)-round(Yp))),scale=X2)
            elif t=='torchw': _,X,Y=r; N(s.nm('WallTorch'),parent='World',inst=e(PS,'res://scenes/props/keep/walltorch.tscn'),position=Ve(i2(X),i2(Y)))
            elif t=='tree':
                _,n,X,Y,fl,k=r
                if k:
                    v=f'{n}_deep{k}'
                    if v not in P.own and not os.path.exists(f'{GAME}/{P.home(v)}/{v}.png'): o=P.get(n).copy(); o[...,:3]=mix(o[...,:3].astype(float),(30,48,88),k/6).astype(np.uint8); P.add(v,o,False)
                    n=v
                s.nt+=1; N(f'T{s.nt}','Sprite2D',parent='World/Forest',texture=e(TX,P.path(n)),scale=X2,position=Ve(int(X)*2,int(Y)*2),offset=Ve(0,-P.get(n).shape[0]/2+2),**(dict(flip_h='true') if fl else {}))
            elif t=='fence':
                run=[]; runs=[]
                for q in r[1]:
                    if run and np.hypot(q[0]-run[-1][0],q[1]-run[-1][1])>14: runs.append(run); run=[]
                    run.append(q)
                runs.append(run)
                for run in runs: len(run)>1 and s.wall([(a*2,b*2-5) for a,b in(run[::5]+([run[-1]] if (len(run)-1)%5 else []))])
            elif t=='put':
                _,n,X,Y,fl,sh,z=r
                if isinstance(n,str) and n in skip: continue
                if not isinstance(n,str) or n.startswith('lilies'):
                    if isinstance(n,str): (n in P.own or os.path.exists(f'{GAME}/{P.home(n)}/{n}.png')) or P.add(n,p.get(n),False)
                    else: n=s.pic_of(n,'reeds')
                    N(s.nm(n),'Sprite2D',parent='World',texture=e(TX,P.path(n)),position=Ve(i2(X),i2(Y)),offset=Ve(0,-P.get(n).shape[0]/2),scale=X2,**(dict(flip_h='true') if fl else {})); continue
                N(s.nm(n),parent='World',inst=e(PS,f'res://{s.folder(n)}/{n}.tscn'),position=Ve(i2(X),i2(Y)),**(dict(flip='true') if fl and not n.startswith('grass') else {}))
    def inst(s,name,path,x,y,**k): X,Y=G(x,y); s.s.n(name,parent='World',inst=s.s.e(PS,path if path.startswith('res:') else f'res://{path}'),position=Ve(X,Y),**k)
    def node(s,name,script,x,y,**k): X,Y=G(x,y); s.s.n(name,'Node2D',parent='World',script=s.s.e(SC,script if script.startswith('res:') else WS+script),position=Ve(X,Y),**k)
    def mark(s,name,x,y): X,Y=G(x,y); s.s.n(name,'Marker2D',parent='World',position=Ve(X,Y))
    def look(s,name,x,y,id_,label,text,reach=42): s.node(name,'searchable.gd',x,y,find_id=J(id_),label=J(label),text=J(text),reach=f'{reach:.1f}')
    def room(s,r): a,b=G(r[0],r[1]); c,d=G(r[2],r[3]); return {'metadata/room':f'Rect2({a}, {b}, {c-a}, {d-b})'}
    def ogre(s,name,x,y,room,sight,look_=(0,1),patrol=(),kind='raider'):
        s.inst(name,f'res://scenes/actors/ogres/ogre_{kind}.tscn',x,y,sight=f'{sight:.1f}',look=Ve(*look_),**s.room(room),**(dict(patrol='PackedVector2Array('+', '.join(f'{v*S:g}' for p in patrol for v in(p[0]-x,p[1]-y))+')') if patrol else {}))
    def end(s,path,x,y,petals=70,colors='0.81, 0.84, 0.52, 1, 0.76, 0.72, 0.9, 1, 0.93, 0.75, 0.6, 1',stealth=True):
        N=s.s.n; s.inst('Player','res://scenes/actors/player.tscn',x,y); N('Petals','Node2D',script=s.s.e(SC,'res://scripts/ui/petals.gd'),count=petals,area=Ve(PX,PY),z_index=30,colors=f'PackedColorArray({colors})')
        if stealth: N('Stealth','Node2D',script=s.s.e(SC,WS+'stealth.gd'),z_index=-6)
        N('Hud',inst=s.s.e(PS,'res://scenes/ui/hud.tscn')); N('Menus','CanvasLayer',layer=5); N('PauseMenu',parent='Menus',inst=s.s.e(PS,'res://scenes/ui/pause_menu.tscn'))
        seen={}
        for m in re.finditer(r'\[node name="([^"]*)"[^\n]*','\n'.join(s.s.nodes)): k=(m.group(1),(re.search(r'parent="([^"]*)"',m.group(0)) or [0,''])[1]); seen[k]=seen.get(k,0)+1
        assert max(seen.values())==1,[k for k,v in seen.items() if v>1]
        s.s.save(path); print(path,'trees and logs',s.nt,'pictures',len(s.k.pic.own),'solid lines',s.cnt.get('F',0))
