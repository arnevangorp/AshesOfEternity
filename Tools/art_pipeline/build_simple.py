"""Enemies in the simple, chunky style of the ogres, from the new front pictures (simple/<id>.png, one pixel = two game pixels).
The same rig as before moves them; its measures are brought to the size of the new picture. Writes characters/enemies/<id>_simple.   python build_simple.py eternal_sentinel"""
from px import *
import sys,json,copy,pickle
from PIL import Image
from build_armor import entry
import build_figs as bf
from rigs import R
ORIG=dict(halo_sentinel=52,eternal_sentinel=120,underworld_sentinel=116,hollow_wanderer=56,lost_wisp=44,spectral_guardian=90,soul_caller=80,radiant_knight=84,paladin_recruit=58,ashbound_warrior=62,magma_golem=108,living_furnace=112,magma_knight=134,azrael=140)
FPS=dict(idle=4,walk=8,attack=10,hurt=6,down=5)
def scaled(r,k):
    q={}
    for a,v in r.items():
        if isinstance(v,list): q[a]=[(x*k,y*k) for x,y in v]
        elif isinstance(v,tuple): q[a]=tuple(x*k for x in v)
        elif a in('hip','lift','bottom','knee','hover'): q[a]=max(1,round(v*k)) if a!='hover' or v else 0
        else: q[a]=v
    return q
def tidy(im):
    lb,c=ndi.label(im[...,3]>0,np.ones((3,3))); a=ndi.sum(im[...,3]>0,lb,range(1,c+1)); im=im.copy()
    for i,v in enumerate(a): 
        if v<14: im[lb==i+1]=0
    return im
def make(n):
    a=np.array(Image.open(f'{HERE}/simple/{n}.png').convert('RGBA')); ys=np.where((a[...,3]>0).any(1))[0]; xs=np.where((a[...,3]>0).any(0))[0]; a=a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; k=a.shape[0]/ORIG[n]
    keep=R[n]; R[n]=scaled(keep,k); bf.D={n:entry(a)}; bf.R=R; f=bf.Fig(n); A=bf.anims(f); R[n]=keep; W,H=f.W,f.H; cols=max(len(v) for v in A.values()); sh=np.zeros((H*len(A),W*cols,4),np.uint8); an={}; T=[]; S_=[]
    for r,(m,fr) in enumerate(A.items()):
        F=[]; an[f'{m}_side']=[{q:[round(z[0]-f.ox-f.w/2,1),round(z[1]-f.ground,1),z[2]] for q,z in anc.items()} for im,anc in fr]
        for i,(im,_) in enumerate(fr): im=tidy(im); sh[r*H:(r+1)*H,i*W:(i+1)*W]=im; S_.append(f'[sub_resource type="AtlasTexture" id="f_{r}_{i}"]\natlas = ExtResource("1")\nregion = Rect2({i*W}, {r*H}, {W}, {H})\n'); F.append('{\n"duration": 1.0,\n"texture": SubResource("f_%d_%d")\n}'%(r,i))
        T.append('{\n"frames": [%s],\n"loop": %s,\n"name": &"%s_side",\n"speed": %.1f\n}'%(', '.join(F),'true' if m in('idle','walk') else 'false',m,FPS[m]))
    id_=n+'_simple'; o=f'{GAME}/assets/characters/enemies/{id_}'; os.makedirs(o,exist_ok=True); Image.fromarray(sh).save(f'{o}/{id_}.png')
    json.dump(dict(id=id_,frame=[W,H],foot=[int(f.ox+f.w/2),int(f.ground)],body=[f.w*2,f.h*2],hover=f.r.get('hover',0)*2,directions=['side'],pixel=2,fall=2,anchors=an),open(f'{o}/{id_}.json','w'),separators=(',',':'))
    open(f'{o}/{id_}_frames.tres','w').write('[gd_resource type="SpriteFrames" load_steps=%d format=3]\n\n[ext_resource type="Texture2D" path="res://assets/characters/enemies/%s/%s.png" id="1"]\n\n%s\n[resource]\nanimations = [%s]\n'%(len(S_)+2,id_,id_,'\n'.join(S_),', '.join(T))); print(n,W,H); return sh
if __name__=='__main__':
    for n in sys.argv[1:]:
        s=make(n)
        if os.path.isdir('/tmp/wd'): b=Image.new('RGB',(s.shape[1],s.shape[0]),(84,82,110)); i=Image.fromarray(s); b.paste(i,(0,0),i); b.resize((s.shape[1]*3,s.shape[0]*3),0).save(f'/tmp/wd/simple_{n}.png')
