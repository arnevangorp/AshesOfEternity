"""The cloak of King Gorath on the shoulders of the traveler: dark red with a gold edge. Same movements, other colours.
Reads Game/assets/characters/player, writes player_king."""
import lean_kit, numpy as np, json, os, shutil, colorsys
from PIL import Image
G=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game','assets','characters')); S,D=f'{G}/player',f'{G}/player_king'
RAMP=[(0,(30,12,28)),(38,(62,20,40)),(70,(106,31,54)),(105,(140,46,66)),(150,(168,58,76)),(215,(196,84,84)),(244,(240,180,92))]
def tone(l): return np.stack([np.interp(l,[a for a,_ in RAMP],[c[i] for _,c in RAMP]) for i in range(3)],-1)
SHEET=os.environ.get('SHEET','player')        # free = the pictures without arms
if __name__=='__main__':
    a=np.array(Image.open(f'{S}/{SHEET}.png').convert('RGBA')); h,w=json.load(open(f'{S}/player.json'))['frame'][::-1]; rgb=a[...,:3].astype(float); l=(rgb*[.3,.59,.11]).sum(2); r,g,b=rgb[...,0],rgb[...,1],rgb[...,2]; on=a[...,3]>0
    row=lean_kit.rows(a,json.load(open(f'{S}/player.json'))); skin=(r>150)&(r-b>30)&(l>110); cloth=on&~skin&(row>h*.30)            # hair and face stay
    lift=np.where(row>h*.62,l*1.02,l*1.22+4).clip(0,255); o=a.copy(); o[cloth,:3]=tone(lift)[cloth].astype(np.uint8); blue=on&(b>r+8)&(l>32)&~skin&(row>h*.30); o[blue,:3]=(tone(np.clip(l*1.05,0,255))*[.88,.76,1.02]).clip(0,255)[blue].astype(np.uint8)
    os.makedirs(D,exist_ok=True); Image.fromarray(o).save(f'{D}/{SHEET}.png'); shutil.copy(f'{S}/player.json',D); open(f'{D}/{SHEET}_frames.tres','w').write(open(f'{S}/{SHEET}_frames.tres').read().replace('characters/player/','characters/player_king/'))
    q=Image.new('RGB',(w*8,h*2),(86,127,96)); [q.paste(Image.fromarray(p[y*h:y*h+h,:w*8]),(0,k*h),Image.fromarray(p[y*h:y*h+h,:w*8])) for k,p,y in((0,a,0),(1,o,0))]; q.resize((w*24,h*6),0).save('/home/claude/v/kcloak.png') if os.path.isdir('/home/claude/v') else None
