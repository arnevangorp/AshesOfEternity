"""Pack generated art into the Godot project: common canvas per character, SpriteFrames .tres, anchor json."""
from paths import *
import json,os,shutil,glob,sys
import numpy as np
from PIL import Image
G=sys.argv[1] if len(sys.argv)>1 else GAME; FIG=CUT+'/fig'; IT=CUT+'/items'
from rigs import R
groups={}
for n in R:
    if R[n]['kind']=='pose' or n.startswith(('ogre','gorath')): continue   # ogres are packed by build_ogres.py
    d='side'; b=n
    for s in('_down','_right','_up','_left'):
        if n.endswith(s) and (n.startswith(('player','ogre','gorath','final_boss'))): d=s[1:]; b=n[:-len(s)]
    groups.setdefault(b,{})[d]=n
FPS=dict(run=14,idle=4,walk=9,attack=10,cast=10,hurt=6,down=5,talk=5)
def kind(b): return 'player' if b=='player' else 'npcs' if b.startswith('npc') else 'enemies'
for b,dirs in groups.items():
    ms={d:json.load(open(f'{FIG}/{n}.json')) for d,n in dirs.items()}; im={d:np.asarray(Image.open(f'{FIG}/{n}.png')) for d,n in dirs.items()}
    fy=int(max(m['foot'][1] for m in ms.values())); below=int(max(m['h']-m['foot'][1] for m in ms.values())); half=0
    # tighten: only as wide as the widest used pixel
    for d,m in ms.items():
        a=im[d][...,3]>0; W=m['w']; cols=np.zeros(W,bool)
        for c in range(a.shape[1]//W): cols|=a[:,c*W:(c+1)*W].any(0)
        xs=np.where(cols)[0]; half=max(half,m['foot'][0]-xs[0],xs[-1]+1-m['foot'][0])
    half=32 if b=='player' else int(np.ceil(half))+2; W=2*half; H=fy+below; H=64 if b=='player' else H
    sub='player' if b=='player' else f'{kind(b)}/{b}'; out=f'{G}/assets/characters/{sub}'; os.makedirs(out,exist_ok=True)
    order=[(d,a) for d in dirs for a in ms[d]['anims']]; cols=max(ms[d]['anims'][a]['n'] for d,a in order); sheet=np.zeros((H*len(order),W*cols,4),np.uint8)
    meta=dict(id=b,frame=[W,H],foot=[half,fy],body=[max(m['size'][0] for m in ms.values()),max(m['size'][1] for m in ms.values())],hover=max(m['hover'] for m in ms.values()),directions=list(dirs),anchors={})
    subs=[]; anims=[]
    for r,(d,a) in enumerate(order):
        m=ms[d]; A=m['anims'][a]; fr=[]; ox=half-int(round(m['foot'][0])); oy=fy-int(m['foot'][1])
        for i in range(A['n']):
            f=im[d][A['row']*m['h']:(A['row']+1)*m['h'],i*m['w']:(i+1)*m['w']]
            sx0=max(0,-ox); sx1=min(m['w'],W-ox); sheet[r*H+oy:r*H+oy+m['h'],i*W+ox+sx0:i*W+ox+sx1]=f[:H-oy,sx0:sx1]
            sid=f'f_{r}_{i}'; subs.append(f'[sub_resource type="AtlasTexture" id="{sid}"]\natlas = ExtResource("1")\nregion = Rect2({i*W}, {r*H}, {W}, {H})\n'); fr.append('{\n"duration": 1.0,\n"texture": SubResource("%s")\n}'%sid)
        name=f'{a}_{d}'; loop='true' if a in('idle','walk','run','talk') else 'false'
        anims.append('{\n"frames": [%s],\n"loop": %s,\n"name": &"%s",\n"speed": %.1f\n}'%(', '.join(fr),loop,name,FPS[a]))
        an=[{k:[round(v[0]-m['foot'][0],1),round(v[1]-m['foot'][1],1),v[2]] for k,v in x.items()} for x in A['anchors']]
        if any(an): meta['anchors'][name]=an
    Image.fromarray(sheet).save(f'{out}/{b}.png'); json.dump(meta,open(f'{out}/{b}.json','w'),separators=(',',':'))
    rel=f'res://assets/characters/{sub}/{b}.png'
    open(f'{out}/{b}_frames.tres','w').write('[gd_resource type="SpriteFrames" load_steps=%d format=3]\n\n[ext_resource type="Texture2D" path="%s" id="1"]\n\n%s\n[resource]\nanimations = [%s]\n'%(len(subs)+2,rel,'\n'.join(subs),', '.join(anims)))
def cp(pat,dst):
    os.makedirs(f'{G}/{dst}',exist_ok=True)
    for f in glob.glob(pat): shutil.copy(f,f'{G}/{dst}/')
items=json.load(open(f'{IT}/items.json')); hud=items.pop('hud')
os.makedirs(f'{G}/data',exist_ok=True); os.makedirs(f'{G}/assets/weapons',exist_ok=True)
for n in items: shutil.copy(f'{IT}/{n}.png',f'{G}/assets/weapons/')
json.dump(items,open(f'{G}/assets/weapons/weapon_sprites.json','w'),indent=1); 
cp(f'{IT}/hud_t*.png','assets/ui/hud'); json.dump(hud,open(f'{G}/assets/ui/hud/hud_plates.json','w'),indent=1)
cp(f'{IT}/potion_*.png','assets/items'); cp(f'{IT}/fx_*.png','assets/effects'); cp(f'{IT}/prop_*.png','assets/environment/test_room'); cp(f'{IT}/room_floor.png','assets/environment/test_room')
cp(f'{IT}/outfit_*.png','assets/characters/player/outfits_reference')
cp(f'{IT}/dummy.png','assets/environment/test_room'); cp(CUT+'/audio/*','assets/audio')
os.makedirs(f'{G}/assets/fonts',exist_ok=True); F=FONTS
for a,b,l in(('im-fell-english-sc-latin-400-normal','heading_im_fell_english_sc','im-fell-english-sc'),('ashes-body','body_jersey15','jersey-15'),('tiny5-latin-400-normal','small_tiny5','tiny5')):
    shutil.copy(f'{F}/{a}.ttf',f'{G}/assets/fonts/{b}.ttf'); shutil.copy(f'{F}/{l}_LICENSE.txt',f'{G}/assets/fonts/{b}_LICENSE.txt')
tot=sum(os.path.getsize(os.path.join(r,f)) for r,_,fs in os.walk(G) for f in fs); print(len(groups),'characters', round(tot/1e6,2),'MB')
