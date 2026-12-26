"""Shared tools for building a level scene from the pixel kit: scene writer, props, tile layers, forest, small growth.
Level 2 and later use this. (Level 1 has its own older copy of these steps in build_village.py.)"""
import os, base64, struct, json, math
from kit2 import *
GAME=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game')); VILLAGE='assets/environment/village'
T=32; TX,PS,SC='Texture2D','PackedScene','Script'; J=json.dumps; Ve=lambda a,b:f'Vector2({a:g}, {b:g})'; X2='Vector2(2, 2)'
class Scene:
    def __init__(s): s.ext=[]; s.sub=[]; s.nodes=[]
    def e(s,t,p):
        for i,(a,b) in enumerate(s.ext):
            if b==p: return f'ExtResource("{i+1}")'
        s.ext.append((t,p)); return f'ExtResource("{len(s.ext)}")'
    def r(s,t,**k):
        for i,x in enumerate(s.sub):
            if x==(t,k): return f'SubResource("s{i+1}")'
        s.sub.append((t,k)); return f'SubResource("s{len(s.sub)}")'
    def n(s,name,type=None,parent='.',inst=None,**k): s.nodes.append(f'[node name="{name}"'+(f' type="{type}"' if type else '')+(f' parent="{parent}"' if parent else '')+(f' instance={inst}' if inst else '')+']\n'+''.join(f'{a} = {b}\n' for a,b in k.items()))
    def save(s,p):
        o=f'[gd_scene load_steps={len(s.ext)+len(s.sub)+1} format=4]\n\n'+''.join(f'[ext_resource type="{t}" path="{q}" id="{i+1}"]\n' for i,(t,q) in enumerate(s.ext))+'\n'
        for i,(t,k) in enumerate(s.sub): o+=f'[sub_resource type="{t}" id="s{i+1}"]\n'+''.join(f'{a} = {b}\n' for a,b in k.items())+'\n'
        os.makedirs(os.path.dirname(f'{GAME}/{p}'),exist_ok=True); open(f'{GAME}/{p}','w').write(o+'\n'.join(s.nodes))
class Pictures:
    """pictures of this level's own folder, and those of earlier levels"""
    def __init__(s,folder,others=()): s.dir=folder; s.own={}; s.size={}; s.others=(*others,VILLAGE); os.makedirs(f'{GAME}/{folder}',exist_ok=True)
    def add(s,name,o,trim=True):
        if name in s.own: return name
        if trim: ys=np.where((o[...,3]>0).any(1))[0]; o=o[ys[0]:ys[-1]+1]; xs=np.where((o[...,3]>0).any(0))[0]; a=min(xs[0],o.shape[1]-1-xs[-1]); o=o[:,a:o.shape[1]-a] if a else o
        if o.shape[1]%2: o=np.pad(o,((0,0),(0,1),(0,0)))
        s.own[name]=o; Image.fromarray(o).save(f'{GAME}/{s.dir}/{name}.png'); return name
    def home(s,n): return next((d for d in s.others if os.path.exists(f'{GAME}/{d}/{n}.png')),VILLAGE)
    def path(s,n): return 'res://'+(f'{s.dir}/{n}.png' if n in s.own else f'{s.home(n)}/{n}.png')
    def get(s,n):
        if n in s.own: return s.own[n]
        if n not in s.size: s.size[n]=np.array(Image.open(f'{GAME}/{s.home(n)}/{n}.png').convert('RGBA'))
        return s.size[n]
def solid_prop(pics,name,folder,boxes,shadow='round',fades=False,extra=None):
    """one scene per solid thing; boxes = (x, y, width, height) in game pixels, measured from the foot"""
    h=pics.get(name).shape[0]; s=Scene(); s.n(name.title().replace('_',''),'StaticBody2D',None,script=s.e(SC,'res://scripts/world/prop.gd'),collision_layer=1,collision_mask=0,**({'shadow':J(shadow)} if shadow else {}),**({'fades':'true'} if fades else {})); s.n('Sprite','Sprite2D',texture=s.e(TX,pics.path(name)),position=Ve(0,-h),scale=X2)
    for i,(x,y,a,b) in enumerate(boxes): s.n('Shape' if i==0 else f'Shape{i+1}','CollisionShape2D',position=Ve(round(x),round(y)),shape=s.r('RectangleShape2D',size=Ve(round(a),round(b))))
    extra and extra(s,h); s.save(f'{folder}/{name}.tscn')
def corners(c):
    a,b,d,e=[(c>>i)&1 for i in range(4)]; H_=T/2; o=[]
    for (px,py,f),m,nx in(((-H_,-H_,a),(0,-H_),b),((H_,-H_,b),(H_,0),e),((H_,H_,e),(0,H_),d),((-H_,H_,d),(-H_,0),a)):
        if f: o.append((px,py))
        if f!=nx: o.append(m)
    return o
def tileset(file,sources):
    """sources = [(name, picture path, block columns, block rows, solid)]; a block row or column is one tile; 15 blocks = the corner cases 1..15 in a 4 x 4 field"""
    ts=[f'[gd_resource type="TileSet" load_steps={len(sources)*2+1} format=3]\n']+[f'[ext_resource type="Texture2D" path="{p}" id="{i+1}"]' for i,(n,p,_,_,_) in enumerate(sources)]
    for i,(n,p,w,h,solid) in enumerate(sources):
        ts.append(f'\n[sub_resource type="TileSetAtlasSource" id="a{i}"]\nresource_name = "{n}"\ntexture = ExtResource("{i+1}")\ntexture_region_size = Vector2i({T}, {T})')
        for c in range(1,16):
            for y in range(h):
                for x in range(w):
                    X,Y=c%4*w+x,c//4*h+y; ts.append(f'{X}:{Y}/0 = 0')
                    if solid: ts.append(f'{X}:{Y}/0/physics_layer_0/polygon_0/points = PackedVector2Array('+', '.join(f'{v:g}' for p_ in corners(c) for v in p_)+')')
    ts.append('\n[resource]\ntile_size = Vector2i(32, 32)\nphysics_layer_0/collision_layer = 1\nphysics_layer_0/collision_mask = 0'); ts+=[f'sources/{i} = SubResource("a{i}")' for i in range(len(sources))]; open(f'{GAME}/{file}','w').write('\n'.join(ts)+'\n')
def pack(cells): return 'PackedByteArray("'+base64.b64encode(struct.pack('<H',0)+b''.join(struct.pack('<hhHHHH',*c,0) for c in cells)).decode()+'")'
def case(v,j,i): return int(v[j,i])|int(v[j,i+1])<<1|int(v[j+1,i])<<2|int(v[j+1,i+1])<<3
def terrain_cells(v,source,w=8,h=8,row=None):
    o=[]
    for j in range(v.shape[0]-1):
        for i in range(v.shape[1]-1):
            c=case(v,j,i)
            if c: o.append((i,j,source,c%4*w+i%w,c//4*h+(j%h if row is None else row[j,i])))
    return pack(o)
