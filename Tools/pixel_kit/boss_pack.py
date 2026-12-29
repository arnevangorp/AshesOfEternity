"""Shared by the bosses of the long quests: a movement is a list of (time, pose) with a smooth curve through it; every pose is painted, equal pictures are kept once, and everything goes on one sheet with
at most 255 colours. The json gets the start of every picture ("times") and the moments that matter ("marks"), like unclaimed.json."""
import os,json,math,numpy as np; from PIL import Image; from multiprocessing import Pool; from scipy.interpolate import PchipInterpolator
GAME=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game')
class Track:
    def __init__(s,K,rest):
        s.K=K; T=[t for t,_ in K]; s.end=T[-1]; s.step={k for k,v in rest.items() if isinstance(v,(bool,str))}; s.f={k:PchipInterpolator(T,[{**rest,**p}[k] for _,p in K]) for k in rest if k not in s.step}; s.rest=rest
    def __call__(s,t):
        t=min(max(t,0.),s.end); i=max(j for j,(u,_) in enumerate(s.K) if u<=t+1e-6); return {**{k:float(f(t)) for k,f in s.f.items()},**{k:{**s.rest,**s.K[i][1]}[k] for k in s.step}}
_F=None
def _one(j): return j[0],j[1],_F(j[2])
def build(id_,painter,moves,loops,rest,size,foot,body,fall=18,fps=30.,extra=None,show=None):
    """moves: name -> ([(t, pose)], marks); loops: name -> (seconds, pictures, function of 0..1)"""
    global _F; _F=painter; J=[]; TM={}; MK={}
    for n,(K,mk) in moves.items(): f=Track(K,rest); c=int(math.ceil(f.end*fps-1e-6)); ts=[i/fps for i in range(c)]; J+=[(n,i,f(t)) for i,t in enumerate(ts)]; TM[n]=[*[round(t,4) for t in ts],round(f.end,4)]; MK[n]=mk
    for n,(T_,c,fn) in loops.items(): J+=[(n,i,{**rest,**fn(i/c)}) for i in range(c)]; TM[n]=[*[round(T_*i/c,4) for i in range(c)],T_]
    if show: J=[j for j in J if j[0] in show[0]][::show[1]]
    with Pool(2) as p: L=p.map(_one,J,6)
    W,H=size
    if show: cols=7; r=-(-len(L)//cols); o=Image.new('RGB',(W*cols,H*r),(96,112,104)); [o.paste(im:=Image.fromarray(a),(i%cols*W,i//cols*H),im) for i,(_,_,a) in enumerate(L)]; o.save(show[2]); print(len(L),o.size); return
    px=np.concatenate([a[a[...,3]>0][:,:3] for _,_,a in L[::3]]); u,c=np.unique(px,axis=0,return_counts=True)
    if len(u)>255: q=Image.fromarray(px[np.random.RandomState(1).randint(0,len(px),(600,600))]).quantize(255,0,0,0); P=np.array(q.getpalette()[:765]).reshape(-1,3)
    else: P=u
    print(id_,len(L),'pictures',len(u),'colours'); from scipy.spatial import cKDTree; tree=cKDTree(P); cut=[]
    for n,k,a in L:
        o=np.zeros(a.shape[:2],np.uint8); m=a[...,3]>0; o[m]=tree.query(a[m][:,:3])[1]+1
        if not m.any(): o[foot[1],foot[0]]=1
        ys=np.where(o.any(1))[0]; xs=np.where(o.any(0))[0]; cut.append((n,k,xs[0],ys[0],o[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]))
    cut.sort(key=lambda c:-c[4].shape[0]); SW=4000; big=np.zeros((14000,SW),np.uint8); x=y=h=0; pos={}; seen={}
    for n,k,mx,my,o in cut:
        q=(o.shape,o.tobytes())
        if q in seen: pos[n,k]=(*seen[q],mx,my); continue
        if x+o.shape[1]+2>SW: x=0; y+=h+2; h=0
        big[y:y+o.shape[0],x:x+o.shape[1]]=o; seen[q]=(x,y,o.shape[1],o.shape[0]); pos[n,k]=(*seen[q],mx,my); x+=o.shape[1]+2; h=max(h,o.shape[0])
    big=big[:y+h]; subs=[]; an=[]
    for a,n in enumerate(TM):
        fr=[]
        for i in range(len(TM[n])-1): X,Y,w,h_,mx,my=pos[n,i]; subs.append(f'[sub_resource type="AtlasTexture" id="f_{a}_{i}"]\natlas = ExtResource("1")\nregion = Rect2({X}, {Y}, {w}, {h_})\nmargin = Rect2({mx}, {my}, {W-w}, {H-h_})\n'); fr.append('{\n"duration": %.4f,\n"texture": SubResource("f_%d_%d")\n}'%((TM[n][i+1]-TM[n][i])*10,a,i))
        an.append('{\n"frames": [%s],\n"loop": %s,\n"name": &"%s_side",\n"speed": 10.0\n}'%(', '.join(fr),'true' if n in loops else 'false',n))
    d=f'{GAME}/assets/characters/enemies/{id_}'; os.makedirs(d,exist_ok=True); im=Image.fromarray(big,'P'); pal=np.zeros((256,3),np.uint8); pal[1:1+len(P)]=P; im.putpalette(pal.tobytes()); im.save(f'{d}/{id_}.png',transparency=0)
    open(f'{d}/{id_}_frames.tres','w').write('[gd_resource type="SpriteFrames" load_steps=%d format=3]\n\n[ext_resource type="Texture2D" path="res://assets/characters/enemies/%s/%s.png" id="1"]\n\n'%(len(subs)+2,id_,id_)+'\n'.join(subs)+'\n[resource]\nanimations = [%s]\n'%', '.join(an))
    json.dump(dict(id=id_,frame=[W,H],foot=list(foot),body=list(body),hover=0,directions=['side'],pixel=2,fall=fall,anchors={},times=TM,marks=MK,**(extra or {})),open(f'{d}/{id_}.json','w')); print(big.shape)
