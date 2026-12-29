"""The 15 new people of the village: makes their movements from one front picture each (townsfolk/base/*.png, painted by townsfolk/np2.py).
Writes Game/assets/characters/npcs/npc_<name>. Rows: idle, talk, and walk for those who walk about."""
import os,json,numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); N=os.path.normpath(os.path.join(H,'..','..','Game','assets','characters','npcs'))+'/'; B=os.path.join(H,'townsfolk','base'); P=5       # P = free space around
# foot x, chin row, belt row, shadow, solid, moves [(box, [(dx,dy) for 8 frames])]
def up(*v): return [(0,-x) for x in v]
WHO=dict(bram=(16,16,33,13,9,[((28,8,38,43),up(0,0,1,2,2,1,0,0))]),
 wenna=(15,15,28,12,8,[((33,8,44,30),[(0,0),(0,-1),(1,-1),(1,-2),(1,-1),(0,-1),(0,0),(-1,0)]),((0,9,3,13),[(0,0),(1,-1),(2,-2),(1,-3),(0,-2),(-1,-1),(-1,0),(0,1)]),((2,21,4,25),[(0,0),(-1,1),(-2,1),(-3,0),(-2,-1),(-1,-1),(0,-1),(0,0)]),((30,5,33,8),[(0,0),(1,1),(2,1),(2,0),(1,-1),(0,-2),(-1,-1),(0,0)])]),
 pip=(16,14,25,9,7,[((26,6,33,34),[(0,0),(0,-1),(1,-3),(1,-3),(0,-1),(0,0),(0,0),(0,0)])]),
 corvin=(12,16,34,12,8,[]),nonna=(28,12,31,24,14,[((17,20,37,29),[(0,0),(0,1),(0,0),(0,1),(0,0),(0,1),(0,0),(0,0)])]),
 emil=(16,14,31,12,8,[]),fennick=(21,15,30,12,8,[((0,6,4,11),up(0,3,5,6,5,3,0,0)),((38,10,43,15),up(5,3,0,0,0,3,5,6)),((2,16,13,28),up(0,1,1,1,0,0,0,0)),((32,20,42,28),up(1,0,0,0,0,0,1,1))]),
 quill=(12,20,36,12,8,[]),vane=(14,18,36,12,8,[((24,41,39,55),[(0,0),(0,0),(1,0),(1,0),(0,0),(0,0),(-1,0),(-1,0)])]),
 osmund=(14,20,38,13,9,[((25,7,45,28),up(0,0,1,1,1,1,0,0))]),twins=(24,10,24,24,14,[((4,0,19,10),up(0,0,0,0,-1,-1,-1,0)),((31,0,46,10),up(-1,0,0,0,0,0,0,-1))]),
 maribel=(14,18,32,12,8,[((22,11,34,15),[(0,0),(0,-1),(0,0),(1,0),(0,0),(0,-1),(-1,0),(0,0)])]),
 hesta=(14,14,29,13,9,[((27,12,38,43),up(0,0,2,4,4,3,0,-1))]),dov=(21,10,27,12,8,[((0,18,13,34),[(0,0),(1,0),(1,0),(0,0),(0,0),(-1,0),(-1,0),(0,0)]),((31,18,44,33),[(0,0),(0,0),(1,0),(1,0),(0,0),(0,0),(-1,0),(-1,0)])]),
 nyx=(23,15,33,14,9,[((0,14,13,47),[(0,0),(0,0),(1,0),(2,0),(1,0),(0,0),(0,0),(0,0)]),((37,14,46,36),[(0,0),(0,0),(-1,0),(-2,0),(-1,0),(0,0),(0,0),(0,0)])]),
 # the volcano
 cinder=(12,16,31,13,9,[]),ferro=(27,19,31,15,10,[]),ilse=(13,17,34,13,9,[((31,2,40,20),[(0,0),(0,0),(1,0),(1,1),(1,0),(0,0),(0,0),(0,0)])]),aurelio=(14,20,30,12,8,[]))
WALK=dict(emil=(44,15),pip=(33,16))         # hem of the coat, middle between the legs
SRC=dict(bram='cook',wenna='beekeeper',pip='pip',corvin='gravedigger',nonna='knitter',emil='postman',fennick='jester',quill='taxman',vane='doctor',osmund='astronomer',twins='twins',maribel='pilgrim',hesta='smithwoman',dov='glassblower',nyx='mothseller',cinder='cinder',ferro='coalman',ilse='lanternwoman',aurelio='noble')
def down(o,row):        # everything above the row sinks one pixel
    q=o.copy(); q[1:row+1]=o[:row]; q[0]=0; return q
def move(o,box,d,keep=False):        # keep = inside the body, so nothing may open up behind it
    x0,y0,x1,y1=box; q=o.copy(); c=o[y0:y1,x0:x1].copy(); q[y0:y1,x0:x1]=c if keep else 0; h,w=o.shape[:2]
    for y,x in zip(*np.where(c[...,3]>0)):
        Y,X=y0+y+d[1],x0+x+d[0]
        if 0<=Y<h and 0<=X<w: q[Y,X]=c[y,x]
    return q
def pad(o): return np.pad(o,((P+3,0),(P,P),(0,0)))
def tres(id_,w,h,rows):
    s=f'[gd_resource type="SpriteFrames" load_steps={sum(n for _,n,_ in rows)+2} format=3]\n\n[ext_resource type="Texture2D" path="res://assets/characters/npcs/{id_}/{id_}.png" id="1"]\n'
    for r,(_,n,_) in enumerate(rows):
        for i in range(n): s+=f'\n[sub_resource type="AtlasTexture" id="f_{r}_{i}"]\natlas = ExtResource("1")\nregion = Rect2({i*w}, {r*h}, {w}, {h})\n'
    return s+'\n[resource]\nanimations = ['+', '.join('{\n"frames": ['+', '.join('{\n"duration": 1.0,\n"texture": SubResource("f_%d_%d")\n}'%(r,i) for i in range(n))+'],\n"loop": true,\n"name": &"%s",\n"speed": %.1f\n}'%(a,v) for r,(a,n,v) in enumerate(rows))+']\n'
def make(k):
    fx,chin,belt,sh,solid,mv=WHO[k]; o=np.array(Image.open(f'{B}/{SRC[k]}.png').convert('RGBA'))
    if k=='emil': o[54:,:7]=0; o[54:,30:]=0           # no letters on the ground: he walks
    base=o; o=pad(o); T=P+3; box=lambda b:(b[0]+P,b[1]+T,b[2]+P,b[3]+T); rows=[]
    idle=[]
    for f in range(8):
        q=pad(base)
        for b,d in mv: q=move(q,box(b),d[f],k=='nonna') if d[f]!=(0,0) else q
        idle.append(down(q,belt+T) if f in(3,4,5,6) else q)
    talk=[]
    for f in range(4):
        q=pad(base)
        for b,d in mv: q=move(q,box(b),d[f*2],k=='nonna') if d[f*2]!=(0,0) else q
        q=down(q,belt+T) if f in(2,3) else q; talk.append(down(q,chin+T) if f%2 else q)
    R=[('idle_side',idle,6.),('talk_side',talk,6.)]
    if k in WALK:
        hem,mid=WALK[k]; w=[]
        for f in range(6):
            q=np.zeros_like(o); body=pad(base).copy(); legs=body.copy(); legs[:hem+T]=0; body[hem+T:]=0; keep=body.copy()
            for s,(a,b,l) in enumerate(((0,mid+P,(0,1,3,1,0,0)[f]),(mid+P,o.shape[1],(0,0,0,1,3,1)[f]))):
                for y in range(hem+T,o.shape[0]):
                    if y-l>=0: m=legs[y,a:b,3]>0; q[y-l,a:b][m]=legs[y,a:b][m]
            bob=(0,1,1,0,1,1)[f]; k2=np.zeros_like(keep); k2[:-1 if bob else None]=keep[bob:]
            if bob: q[hem+T-1][(keep[hem+T-1,:,3]>0)]=keep[hem+T-1][(keep[hem+T-1,:,3]>0)]
            m=k2[...,3]>0; q[m]=k2[m]; w.append(q)
        R.append(('walk_side',w,9.))
    h,w=o.shape[:2]; n=max(len(r[1]) for r in R); S=np.zeros((h*len(R),w*n,4),np.uint8)
    for r,(_,fr,_) in enumerate(R):
        for i,q in enumerate(fr): S[r*h:(r+1)*h,i*w:(i+1)*w]=q
    id_='npc_'+k; os.makedirs(N+id_,exist_ok=True); Image.fromarray(S).save(f'{N}{id_}/{id_}.png'); open(f'{N}{id_}/{id_}_frames.tres','w').write(tres(id_,w,h,[(a,len(f),v) for a,f,v in R]))
    json.dump(dict(id=id_,frame=[w,h],foot=[fx+P,h],body=[solid*2,base.shape[0]],hover=0,directions=['side'],anchors={},shadow=sh,solid=solid),open(f'{N}{id_}/{id_}.json','w'),separators=(',',':'))
if __name__=='__main__':
    import sys
    if sys.argv[1:]: [make(k) for k in sys.argv[1:]]; sys.exit()
    for k in WHO: make(k)
    import sys; sys.path.insert(0,os.path.join(H,'..','art_pipeline')); import build_people as BP
    j,o=BP.base('npc_young_woman'); t=j['foot'][1]-53; BP.write('npc_innkeeper','npc_young_woman',BP.recolour(o,[(270,360,0,t+9,28,.55,1.15),(0,360,t+12,t+48,352,.46,1.05)],.66),39); print('people',len(WHO)+1)
