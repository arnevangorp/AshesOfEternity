"""The armor sets of the player: paints the set over the four base pictures of the traveler and lets the same rig make all movements.
Set 1, Ironfang armor, after the second figure of ConceptArt/Main character/73203f24. Also makes the traveler himself again. Writes Game/assets/characters/player and player_ironfang."""
from px import *
import figs, pickle, sys
S=8
COL=dict(g='9d9a5c',G='7c7a4c',d='565440',m='dccfd6',M='a598ae',n='675c7a',b='92706a',B='68505c',k='3f3346',K='2d2538',c='d6c6c2',C='a79498',t='d0b48a',P='4c4258')
COL={a:tuple(int(v[i:i+2],16) for i in(0,2,4)) for a,v in COL.items()}
# rows of each picture, one letter per pixel; . = keep the traveler's pixel
SET=dict(
down={13:'....Gg.....gGg....',14:'..mmGggG.GgggGd...',15:'.mmMMgGggggGgggd..',16:'mmMMMnGgggGGggggd.',17:'mMMnnnkGGggggGggg.',18:'nmmMMnkkdGggGgGggg',19:'mMMnnkBbkkdGggGggg',20:'nmMMnkbBtkbkdGgGgg',21:'nMnnkBbBbtBbkkdGGd',22:'.nnnkBbBBbtBkkkdd.',23:'.ccCkbBbBBbBbkCcc.',24:'cccCkBbBbBBbBkCccc',25:'cCCCKkkkkkkkkKCCcC',26:'....KBBbttbBBK....',27:'....KkkkttkkkK....',28:'....kBbBkkBbBk....',29:'....bBbBbBbBbB....',30:'....BkBbBkBbBk....',31:'....bBbBkBbBbB....',32:'....BbkBbBkBbd....',33:'....dGgGBbBkgG....',34:'...dGggGgBkkgGd...',35:'...GggGggGkPgGd...',36:'..GgGggGdPPPgGd...',37:'..gG.gGd....gGd...',38:'..G..dG.....dGd...',39:'............gG....',40:'............G.....'},
up={14:'.............mm...',15:'............mmMM..',16:'............mMMMn.',17:'...........nmMMnn.',18:'............mmMMMn',19:'............nMMnnn',20:'............kmmMMn',21:'............knMnnn',22:'.dBBk......BkknnC.',23:'.ccCkB...kBbBkCcc.',24:'cccCk.....bBbkcccc',25:'cCCCk......BbkCCcC',26:'....KB..kkbBkK....',27:'....Kkk.kkttkK....',28:'....kBbBbBbBBk....',29:'....bBbBkbBbBk....',30:'....BbBbBbkBbB....',31:'....bBkBbBbBkb....',32:'....BbBbBkbBbB....',33:'...dBgGbBbGgBd....',34:'...GgggGdGgggGd...',35:'...gGgGggGgGggG...',36:'....gGPgGgGPgG....',37:'....G.PPgGPP.G....',38:'........gG........',39:'........G.........'},
right={16:'.....mmmm.......',17:'....mmMMMm......',18:'....mMMMMnn.....',19:'....nnMnnnk.....',20:'....mmMMMnk.....',21:'....nMMMnnkBk...',22:'.....nnnnkkBb...',23:'.....cccCCkbB...',24:'.....cccccCBb...',25:'.....CCCCCCkB...',26:'...........kt...',27:'...........kb...',28:'...........Bb...',29:'...........bB...',30:'...........Bb...',31:'...........bB...',32:'...........Bb...',33:'...........Gg...',34:'...........gG...',35:'....dGgG...gg...',36:'....gGgG.PPGg...',37:'....Gg.....gG...',38:'....g......G....'},
left={18:'....GggggggG....',19:'....gGgggGgg....',20:'....dGggGggd....',21:'....kdGgGGdk....',22:'....BkdGdkBk....',23:'....BkBbBkkk....',24:'....kcccccCk....',25:'....kCCCCCCk....',26:'...tk...........',27:'...bB...........',28:'...Bb...........',29:'...bBk..........',30:'...BbB..........',31:'..bBbBk.........',32:'..BbBb..........',33:'..dGgG..........',34:'..gGgg..........',35:'..GggG...dGGg...',36:'..gPGG...GggG...',37:'..........GgG...',38:'..........Gg....'})
def paint(name,view):
    i,m,p=figs.cut(name); o=down(i,m,S,p); a=o.copy(); L=lab(o[...,:3])
    r,g,b=[o[...,c].astype(int) for c in range(3)]; blue=(o[...,3]>0)&(b>r+8)&(L[...,0]>32); blue[:13]=False; blue[30:]=False      # the scarf
    for y,x in zip(*np.where(blue)): a[y,x,:3]=COL['g' if L[y,x,0]>52 else 'G' if L[y,x,0]>42 else 'd']
    for y,row in SET[view].items():
        for x,ch in enumerate(row[:a.shape[1]]):
            if ch!='.': a[y,x]=(*COL[ch],255)
    if view in('down','up'):                       # studded boots
        for y in(47,50,53):
            for x in range(a.shape[1]):
                if a[y,x,3] and L[y,x,0]>38: a[y,x,:3]=COL['M' if y==47 else 'B']
    else:
        for x in range(a.shape[1]):
            if a[47,x,3]: a[47,x,:3]=COL['M']
    return a
def entry(a):
    """picture -> the format the rig wants: palette numbers at 8 times the size"""
    m=a[...,3]>0; pal,inv=np.unique(a[m][:,:3],axis=0,return_inverse=True); idx=np.zeros(m.shape,np.int32); idx[m]=inv.ravel(); up=lambda v:np.repeat(np.repeat(v,S,0),S,1)
    return up(idx),up(m),pal.astype(np.uint8),to_labc(pal.astype(np.float32))
def handless(im):
    """the old hand leaves a little skin on the hip: cloth instead"""
    r,b=im[...,0].astype(int),im[...,2].astype(int); on=im[...,3]>0; top=np.where(on.any(1))[0][0]; sk=on&(r>150)&(r-b>22)&(np.arange(im.shape[0])[:,None]>top+21)
    if sk.any(): _,(iy,ix)=ndi.distance_transform_edt(~(on&~sk),return_indices=True); im=im.copy(); im[sk]=im[iy[sk],ix[sk]]
    return im
def frames(made,W,H):
    """the SpriteFrames file for these movements, one row each"""
    FPS=dict(run=14,idle=4,walk=9,attack=10,cast=10,hurt=6,down=5)
    subs=[]; anims=[]
    for r,(name,n) in enumerate(made):
        a=name.rsplit('_',1)[0]; subs+=[f'[sub_resource type="AtlasTexture" id="f_{r}_{i}"]\natlas = ExtResource("1")\nregion = Rect2({i*W}, {r*H}, {W}, {H})\n' for i in range(n)]
        fr=', '.join('{\n"duration": 1.0,\n"texture": SubResource("f_%d_%d")\n}'%(r,i) for i in range(n))
        anims.append('{\n"frames": [%s],\n"loop": %s,\n"name": &"%s",\n"speed": %.1f\n}'%(fr,'true' if a in('idle','walk','run') else 'false',name,FPS.get(a,10)))
    return '[gd_resource type="SpriteFrames" load_steps=%d format=3]\n\n[ext_resource type="Texture2D" path="res://assets/characters/player/player.png" id="1"]\n\n%s\n[resource]\nanimations = [%s]\n'%(len(subs)+2,'\n'.join(subs),', '.join(anims))
def write(folder,pictures):
    """runs the rig over four pictures and writes sheet, hand positions and frames in the player's layout"""
    from PIL import Image
    import json
    D={}
    for v,a in pictures.items(): D['player_'+v]=a if isinstance(a,tuple) else entry(a)
    old=CUT+'/D.pkl'; keep=open(old,'rb').read() if os.path.exists(old) else None
    pickle.dump(D,open(old,'wb')); import build_figs as bf; bf.D=D
    P=GAME+'/assets/characters/player'; out=GAME+'/assets/characters/'+folder; os.makedirs(out,exist_ok=True)
    ref=json.load(open(P+'/player.json')); W,H=ref['frame']; ref['anchors']={}; made=[]; sheet=np.zeros((H*4*20,W*8,4),np.uint8); row=0; fx,fy=ref['foot']
    free=np.zeros_like(sheet); held={}        # the same movements once more without arms: they are drawn to the weapon while playing
    for v in('down','up','right','left'):
        f=bf.Fig('player_'+v); foot=(f.ox+f.w/2,f.ground)
        A2={n:[z for z in fr] for n,fr in bf.anims(f).items()}; keep_={k:f.parts.pop(k) for k in('armL','armR','armN') if k in f.parts}; B2=bf.anims(f); f.parts.update(keep_)
        for k,fr in bf.anims(f).items():
            made.append((f'{k}_{v}',len(fr)))
            for c,(im,anc) in enumerate(fr): sheet[row*H:row*H+H,c*W:c*W+W]=im
            for c,(im,_) in enumerate(B2[k]): free[row*H:row*H+H,c*W:c*W+W]=handless(im)
            held[f'{k}_{v}']=[{q:[round(z[0]-foot[0],1),round(z[1]-foot[1],1)] for q,z in anc.items() if q[-1]=='s'} for im,anc in fr]
            ref['anchors'][f'{k}_{v}']=[{q:[round(z[0]-foot[0],1),round(z[1]-foot[1],1),z[2]] for q,z in anc.items() if q[-1]!='s'} for im,anc in fr]; row+=1
    sheet,free=sheet[:row*H],free[:row*H]; tres=frames(made,W,H)
    Image.fromarray(sheet).save(out+'/player.png'); json.dump(ref,open(out+'/player.json','w'),separators=(',',':'))
    Image.fromarray(free).save(out+'/free.png'); folder=='player' and json.dump(held,open(out+'/shoulders.json','w'),separators=(',',':')); open(out+'/free_frames.tres','w').write(tres.replace('characters/player/player.png',f'characters/{folder}/free.png'))
    open(out+'/player_frames.tres','w').write(tres.replace('characters/player/player.png',f'characters/{folder}/player.png'))
    if keep is None: os.remove(old)
    else: open(old,'wb').write(keep)
    print(folder,row,'movements')
def plain(v): i,m,p=figs.cut('player_'+v); return i,m,p.rgb,p.L
if __name__=='__main__':
    V=('down','up','right','left')
    write('player',{v:plain(v) for v in V})
    write('player_ironfang',{v:paint('player_'+v,v) for v in V})
