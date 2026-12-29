"""The older ones of you (people to talk to) and the undead of the third island, with their movements, for the game. The pictures come from hollow_folk.py (after the owner's drawings).
Writes assets/characters/npcs/npc_<name> and assets/characters/enemies/hollow_<name>."""
import os,json,math,numpy as np,cv2; from PIL import Image; import hollow_folk as HF
GAME=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game')); TAU=2*math.pi
def trim(o): a=o[...,3]>0; y=np.where(a.any(1))[0]; x=np.where(a.any(0))[0]; return o[y[0]:y[-1]+1,x[0]:x[-1]+1]
def sheet(kind,id_,F,foot,meta,rate=8.):
    """F = {animation: [pictures of the same size]}"""
    h,w=next(iter(F.values()))[0].shape[:2]; C=max(len(v) for v in F.values()); big=np.zeros((h*len(F),w*C,4),np.uint8); subs=[]; an=[]
    for r,(n,L) in enumerate(F.items()):
        fr=[]
        for i,o in enumerate(L): big[r*h:r*h+h,i*w:i*w+w]=o; subs.append(f'[sub_resource type="AtlasTexture" id="f_{r}_{i}"]\natlas = ExtResource("1")\nregion = Rect2({i*w}, {r*h}, {w}, {h})\n'); fr.append('{\n"duration": 1.0,\n"texture": SubResource("f_%d_%d")\n}'%(r,i))
        an.append('{\n"frames": [%s],\n"loop": %s,\n"name": &"%s",\n"speed": %.1f\n}'%(', '.join(fr),'true' if n.split('_')[0] in('idle','walk','talk') else 'false',n,rate if not n.startswith('idle') else rate*.62))
    d=f'{GAME}/assets/characters/{kind}/{id_}'; os.makedirs(d,exist_ok=True); Image.fromarray(big).save(f'{d}/{id_}.png')
    open(f'{d}/{id_}_frames.tres','w').write('[gd_resource type="SpriteFrames" load_steps=%d format=3]\n\n[ext_resource type="Texture2D" path="res://assets/characters/%s/%s/%s.png" id="1"]\n\n'%(len(subs)+2,kind,id_,id_)+'\n'.join(subs)+'\n[resource]\nanimations = [%s]\n'%', '.join(an))
    json.dump(dict(dict(id=id_,frame=[w,h],foot=foot,hover=0,directions=['side'],anchors={}),**meta),open(f'{d}/{id_}.json','w'))
def warp(o,pad=(14,10),shear=0.,sy=1.,sx=1.,wave=0.,ph=0.,lift=0.,top=0.,feet=0):
    """bends a picture: shear = the head goes forward, sy = lower, wave = the cloth moves, more at the bottom; lift = floats up; feet = one step (-1 left, 1 right)"""
    h,w=o.shape[:2]; px,py=pad; H_,W_=h+py*2,w+px*2; Y,X=np.mgrid[0:H_,0:W_].astype(np.float32); y0=H_-3.-lift; v=(y0-Y)/sy; t=np.clip(1-v/h,0,1); x=(X-W_/2-shear*(v/h)**1.3-wave*np.sin(ph+v*.35)*(t**1.6 if not top else (1-t)**1.4))/sx+w/2; y=h-1-v
    if feet: low=t>.68; side=np.sign(x-w/2); y=np.where(low&(side==feet),y+2.4*np.clip((t-.68)/.2,0,1),y); x=np.where(low,x-side*0+feet*.9*np.where(side==feet,1,-1)*np.clip((t-.68)/.3,0,1),x)
    return cv2.remap(o,np.round(x).astype(np.float32),np.round(y).astype(np.float32),cv2.INTER_NEAREST,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
def person(id_,o,solid=9):
    o=np.pad(trim(o),((4,0),(3,3),(0,0))); h,w=o.shape[:2]; hip=int(h*.66)
    def br(k,d=1,part=1.): q=o.copy(); c=int(hip*part); q[d:c+d]=o[:c]; q[:d]=0; q[c+d:]=o[c+d:]; return q if k else o
    f=[o,o,br(1),br(1)]; talk=[o,br(1,1,.45),o,br(1,1,.9)]; a=o[-2:,:,3].any(0); fx=int(np.where(a)[0].mean()); sheet('npcs',id_,dict(idle_side=f,talk_side=talk,walk_side=[o,br(1),o,br(1)]),[fx,h],dict(body=[18,h-6],shadow=13,solid=solid),7.)
def foe(id_,o,ghost,body,pad=(16,12)):
    W_=lambda **k:warp(o,pad,**k); h=o.shape[0]
    if ghost:
        idle=[W_(wave=1.8,ph=TAU*i/8,lift=2+1.6*math.sin(TAU*i/8)) for i in range(8)]; walk=[W_(shear=h*.12,wave=2.4,ph=TAU*i/8,lift=2+1.4*math.sin(TAU*i/8)) for i in range(8)]; down=[W_(sy=s,wave=w,ph=i,shear=c) for i,(s,w,c) in enumerate(((.96,1,-2),(.84,2,-1),(.68,3,2),(.50,3,4),(.38,3,5),(.32,2,5),(.32,1.4,5),(.33,1.4,5)))]
    else:
        idle=[W_(sy=1-.018*max(0,math.sin(TAU*i/6)),wave=.5,ph=TAU*i/6) for i in range(6)]; walk=[W_(shear=2+1.2*math.sin(TAU*i/8*2),feet=(1 if i<4 else -1) if i%4 in(1,2) else 0,lift=1 if i%4==2 else 0,wave=.7,ph=TAU*i/8) for i in range(8)]; down=[W_(sy=s,shear=c) for s,c in((.97,-2),(.90,0),(.78,3),(.68,5),(.62,6),(.60,6),(.60,6),(.612,6))]
    k=h/40.; att=[W_(shear=-4*k,sy=.97,wave=1.,ph=1),W_(shear=-7*k,sy=.93,wave=1.6,ph=2),W_(shear=9*k,sy=.95,sx=1.06,wave=1.4,ph=3),W_(shear=8*k,sy=.92,sx=1.05,wave=1.,ph=4),W_(shear=3*k,sy=.96,wave=.8,ph=5)]
    F=dict(idle_side=idle,walk_side=walk,attack_side=att,hurt_side=[W_(shear=-5*k),W_(shear=-4*k,wave=1),W_(shear=-2*k)],down_side=down); H_,Wd=idle[0].shape[:2]; sheet('enemies',id_,F,[Wd//2,H_-2],dict(body=body,pixel=2,fall=6),9.)
if __name__=='__main__':
    for n,f in(('fisher',HF.fisher),('echo',HF.echo),('keeper',HF.keeper),('false',HF.false_),('sitter',HF.sitter)): person('npc_you_'+n,f())
    # the one before you: his own picture, hood down, for the talk before and after the fight
    o=np.pad(trim(HF.other()),((4,0),(6,6),(0,0))); h,w=o.shape[:2]; br=lambda k:o if not k else np.concatenate([np.zeros((1,w,4),np.uint8),o[:int(h*.5)],o[int(h*.5)+1:]],0); L=[br(0),br(0),br(0),br(1),br(1),br(1)]; sheet('enemies','one_before',dict(idle_side=L,walk_side=L,attack_side=[o]*5,hurt_side=[o]*3,down_side=L),[w-26,h],dict(body=[24,58],pixel=1,fall=4,shadow=13),6.); U=HF.undead(); T={k:trim(v) for k,v in U.items()}
    foe('hollow_wisp',T['wisp'],True,[30,56],(14,14)); foe('hollow_ghoul',T['ghoul'],False,[42,66]); foe('hollow_guard',T['guard'],True,[60,92]); foe('hollow_caller',T['caller'],True,[44,84]); foe('hollow_sentinel',T['sentinel'],False,[84,124],(20,12))
    L=[Image.open(f'{GAME}/assets/characters/enemies/hollow_{n}/hollow_{n}.png') for n in('ghoul','guard','sentinel')]; c=Image.new('RGB',(max(i.width for i in L)*2,sum(i.height for i in L)*2),(50,60,96)); y=0
    for i in L: q=i.resize((i.width*2,i.height*2),0); c.paste(q,(0,y),q); y+=q.height
    c.save('/tmp/k4/foes.png'); print(c.size)
