"""The five people behind the stones: villagers of the game in other clothes. Reads assets/characters/npcs/<base>, writes a new folder per person."""
import numpy as np, os, shutil, cv2; from PIL import Image
N=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game','assets','characters','npcs'))
WHO=dict(npc_berta=('npc_elder_woman',-32,1.35,1.02),npc_anselm=('npc_old_man',-26,1.1,1.02),npc_tam=('npc_wounded_man',24,1.3,.98),npc_lina=('npc_young_woman',-46,1.3,1.02),npc_imps=('npc_twins',160,.8,1.))      # base, turn of the colour, strength, light
for n,(b,h,s,v) in WHO.items():
    a=np.array(Image.open(f'{N}/{b}/{b}.png').convert('RGBA')); r=a[...,:3].astype(int); l=r@np.array((.3,.59,.11)); skin=(r[...,0]>150)&(r[...,0]-r[...,2]>30)&(l>110); sat=(r.max(-1)-r.min(-1))/(r.max(-1)+1); m=(a[...,3]>0)&~skin&(l>40)&(sat>.10); m=(a[...,3]>0)&(r[...,0]-r[...,2]>58)&(l>70) if b=='npc_twins' else m; q=cv2.cvtColor(a[...,:3].astype(np.float32)/255,cv2.COLOR_RGB2HSV); q[...,0]=(q[...,0]+h)%360; q[...,1]=np.clip(q[...,1]*s,0,1); q[...,2]=np.clip(q[...,2]*v,0,1); z=(cv2.cvtColor(q,cv2.COLOR_HSV2RGB)*255).round().astype(np.uint8); a[m,:3]=z[m]; os.makedirs(f'{N}/{n}',exist_ok=True); Image.fromarray(a).save(f'{N}/{n}/{n}.png')
    for e in('.json','_frames.tres'): open(f'{N}/{n}/{n}{e}','w').write(open(f'{N}/{b}/{b}{e}').read().replace(b,n))
