"""The secret quest of the wanderer: the traveler with the Ashbound Helm (player_ashhelm), the wanderer's garb without its key (player_wanderer_nokey, by build_wanderer.py),
and the old wanderer himself, sitting in the cave (npc_oldwanderer_sit) and standing (npc_oldwanderer). Run build_drop_armor.py and build_arms.py first."""
import build_ashhelm as AH; from build_ashhelm import *
N_=f'{G}/npcs'; J=json.load(open(f'{G}/player_ashbound/player.json'))
def helmsheet():
    D=f'{G}/player_ashhelm'; os.makedirs(D,exist_ok=True)
    for name in('player','free'):
        a=np.array(Image.open(f'{G}/player_ashbound/{name}.png').convert('RGBA')); o=a.copy()
        for r,n in enumerate(J['anchors']):
            v=n.rsplit('_',1)[1]
            for f in range(len(J['anchors'][n])): q=np.s_[r*64:r*64+64,f*64:f*64+64]; a[q][...,3].any() and o.__setitem__(q,helm(a[q].copy(),v,n.startswith('down')))
        Image.fromarray(o).save(f'{D}/{name}.png'); open(f'{D}/{name}_frames.tres','w').write(open(f'{G}/player_ashbound/{name}_frames.tres').read().replace('characters/player_ashbound/','characters/player_ashhelm/'))
    shutil.copy(f'{G}/player_ashbound/player.json',D); shutil.copy(f'{G}/player_ashbound/arm.png',D); return o
def npc(id_,A,body,foot,shadow,solid):
    """A = name -> pictures of 64 x 64"""
    w=h=64; cols=max(len(v) for v in A.values()); sh=np.zeros((h*len(A),w*cols,4),np.uint8); subs=[]; an=[]; FP=dict(idle_side=3.,talk_side=5.,walk_side=7.)
    for r,(n,L) in enumerate(A.items()):
        fr=[]
        for i,o in enumerate(L): sh[r*h:r*h+h,i*w:i*w+w]=o; subs.append(f'[sub_resource type="AtlasTexture" id="f_{r}_{i}"]\natlas = ExtResource("1")\nregion = Rect2({i*w}, {r*h}, {w}, {h})\n'); fr.append('{\n"duration": 1.0,\n"texture": SubResource("f_%d_%d")\n}'%(r,i))
        an.append('{\n"frames": [%s],\n"loop": true,\n"name": &"%s",\n"speed": %.1f\n}'%(', '.join(fr),n,FP[n]))
    d=f'{N_}/{id_}'; os.makedirs(d,exist_ok=True); Image.fromarray(sh).save(f'{d}/{id_}.png'); json.dump(dict(id=id_,frame=[w,h],foot=foot,body=body,hover=0,directions=['side'],anchors={},shadow=shadow,solid=solid),open(f'{d}/{id_}.json','w'),separators=(',',':'))
    open(f'{d}/{id_}_frames.tres','w').write('[gd_resource type="SpriteFrames" load_steps=%d format=3]\n\n[ext_resource type="Texture2D" path="res://assets/characters/npcs/%s/%s.png" id="1"]\n\n%s\n[resource]\nanimations = [%s]\n'%(len(subs)+2,id_,id_,'\n'.join(subs),', '.join(an))); return sh
def blink(o,view='down'):
    """eyes shut for one picture"""
    f=F_(o,view,False); z=o.copy(); y0=int(f.top+8); sk=(z[...,0]>190)&(z[...,1]>140)&(f.Y>=y0)&(f.Y<=y0+6); c=np.median(z[sk][:,:3],0) if sk.any() else None
    if c is not None: e=(f.Y>=f.top+9)&(f.Y<=f.top+12)&(np.abs(f.X-f.hx)<5.4)&(z[...,3]>0)&~sk&(z[...,:3].sum(-1)<330); z[e,:3]=(c*np.array((.80,.74,.76))).astype(np.uint8)
    return z
def bob(o,cut,dy):
    """everything above `cut` one pixel down: breathing"""
    z=o.copy(); z[:cut]=0; t=np.zeros_like(o); t[dy:cut+dy]=o[:cut]; m=t[...,3]>0; z[m]=t[m]; return z
def talkhead(o,k):
    """the beard goes up and down"""
    f=F_(o,'down',False); z=o.copy(); 
    if k: y=int(f.top+14); m=(f.Y>=y)&(f.Y<=y+1)&(np.abs(f.X-f.hx)<2.2); z[m,:3]=HA[0]
    return z
if __name__=='__main__':
    s=helmsheet(); st=np.array(Image.open(f'{G}/player_ashbound/player.png').convert('RGBA')); I=[frame_(st,J,'idle_down',i) for i in range(4)]
    a=sitting(I[0]); cut=47; S1=npc('npc_oldwanderer_sit',dict(idle_side=[a,a,bob(a,cut,1),bob(a,cut,1),a,blink(a)],talk_side=[a,talkhead(a,1),a,bob(talkhead(a,1),cut,1)]),[26,40],[32,62],15,12)
    w=[beard(i,'down') for i in I]; S2=npc('npc_oldwanderer',dict(idle_side=w+[blink(w[0])],talk_side=[w[0],talkhead(w[1],1),w[2],talkhead(w[3],1)]),[18,56],[32,62],11,8)
    L=[S1,S2]; o=np.zeros((256,384,4),np.uint8); o[:128,:384]=S1[:,:384]; o[128:256,:320]=S2; bg=Image.new('RGBA',(384,256),(74,62,98,255)); bg.alpha_composite(Image.fromarray(o)); bg.resize((1536,1024),0).save('/tmp/wd/np.png')
    bg=Image.new('RGBA',(s.shape[1],s.shape[0]),(74,62,98,255)); bg.alpha_composite(Image.fromarray(np.array(Image.open(f'{G}/player_ashhelm/player.png')))); bg.save('/tmp/wd/hs.png'); c=bg.size; a=bg.crop((0,0,512,1152)); b=bg.crop((0,1152,512,2304)); q=Image.new('RGB',(1024,1152)); q.paste(a,(0,0)); q.paste(b,(512,0)); q.resize((2048,2304),0).save('/tmp/wd/hs.png')
