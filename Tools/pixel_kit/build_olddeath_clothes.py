"""The clothes the old Death wears on his last evening (npc_old_death, room 4 of his house), for you: the same purple, in every movement. Reads player, writes player_olddeath (player, free, arm) and the
folded pile that lies in the room. python3 build_olddeath_clothes.py"""
import lean_kit,numpy as np,json,os,shutil; from PIL import Image
G=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game','assets')); S,D=f'{G}/characters/player',f'{G}/characters/player_olddeath'; H=lambda v:np.array([int(v[k:k+2],16) for k in(0,2,4)])
COLS=('0e0a1c','1c1636','2e2656','483c7e','7466ac'); os.makedirs(D,exist_ok=True); j=json.load(open(f'{S}/player.json')); C=np.array([H(c) for c in COLS])
for n in('player','free'):
    a=np.array(Image.open(f'{S}/{n}.png').convert('RGBA')); row=lean_kit.rows(a,j); w,h=j['frame'][:2]; top=np.zeros(a.shape[:2],int)
    for y in range(0,a.shape[0],h):
        for x in range(0,a.shape[1],w): v=np.where(a[y:y+h,x:x+w,3].any(1))[0]; top[y:y+h,x:x+w]=v[0] if len(v) else 0
    here=np.arange(a.shape[0])[:,None]%h; r,g,b=[a[...,i].astype(int) for i in range(3)]; l=a[...,:3]@np.array([.3,.59,.11]); on=a[...,3]>0
    skin=(r>178)&(r-b>26)&(r-b<92)&(g>120); hair=(np.abs(r-b)<34)&(l>140)&((row<20)|(here<top+14)); m=on&~skin&~hair; o=a.copy(); o[m,:3]=C[(np.clip((l-20)/170.,0,.999)*5).astype(int)][m]
    Image.fromarray(o).save(f'{D}/{n}.png'); open(f'{D}/{n}_frames.tres','w').write(open(f'{S}/{n}_frames.tres').read().replace('characters/player/','characters/player_olddeath/'))
shutil.copy(f'{S}/player.json',D)
# folded on a stool: tunic, trousers under it, scarf on top, boots beside it
P=['....4444444.....','...433333334....','..43332233334...','..33223333223...','.444444444444433','.433333333333333','.222222222222222','.333333333333332','.111111111111111']; Q=['.333.333','.322.322','.322.322','.3222322','33222222','2222.222','1111.111']
for n,P in(('old_clothes',P),('old_boots',Q)):
    o=np.zeros((len(P),len(P[0]),4),np.uint8)
    for y,q in enumerate(P):
        for x,c in enumerate(q):
            if c!='.': o[y,x]=(*C[int(c)],255)
    Image.fromarray(o).save(f'{G}/environment/quests/{n}.png')
