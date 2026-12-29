"""Weapons that the workers and spearmen of the volcano leave behind. Drawn after what they carry. Writes Game/assets/weapons."""
import os,json,numpy as np
from PIL import Image
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game','assets','weapons')
C=dict(k='271d30',a='46364f',b='6b5572',c='9a809e',d='cfb8c8',s='3c2834',t='5e3d42',u='85584e',r='6e2a3a',R='a04450',e='b8341f',f='f0642a',g='ffae42',h='fff0b0')
def draw(rows): 
    w=max(map(len,rows)); o=np.zeros((len(rows),w,4),np.uint8)
    for y,r in enumerate(rows):
        for x,c in enumerate(r):
            if c!='.': o[y,x]=(*bytes.fromhex(C[c]),255)
    return o
SPEAR=['...d...','...d...','..cdb..','..chb..','..dgb..','.cdgbb.','.cdfgb.','.ccfga.','.cbfeb.','.bcfgb.','..bfe..','..bga..','.kbfak.','cc.b.bb','..ccb..','..uta..']
SHAFT=['..uts..','..uts..','..Rrs..','..Rrk..','..rRs..','..Rrs..','..uts..','..cba..','..uts..','..uts..']
TAIL=['..ccb..','.kbfak.','..bfa..','..cgb..','.cbfeb.','.ccfga.','..cgb..','..dfb..','..chb..','...c...','...d...']
spear=SPEAR+(SHAFT*4)[:36]+TAIL
HEAD=[r.replace('k','a') for r in ['....kkkkkkkkkk....','...kcccccccccbk...','.kkcddccccccbbakk.','kbkcdccbbfbbbbakak','kckcccbbfgfbbaakbk','fgkccbbfghgfbaakbk','ghkccbfghhgfbaakbk','fgkbcbbfggfbbaakak','kbkbbbbbffbbaaakak','.kkbbbbaabbaaaakk.','...kaaaaaaaaaak...','....kkkkbbkkkk....']]
GRIP=['.......cba........','.......uts........','.......uts........','.......uts........','.......Rrs........','.......rRs........','.......Rrk........','.......uts........']
hammer=HEAD+(GRIP*4)[:29]+['......kcbak.......','......kbaak.......','.......kkk........']
if __name__=='__main__':
    p=f'{W}/weapon_sprites.json'; s=json.load(open(p)); ims=[]
    for n,rows,grip in(('ember_spear',spear,[3.5,38.0]),('forge_hammer',hammer,[8.5,33.0])): o=draw(rows); Image.fromarray(o).save(f'{W}/{n}.png'); s[n]=dict(size=[o.shape[1],o.shape[0]],grip=grip,source='drawn'); ims.append(o); print(n,o.shape)
    raw=open(p).read(); open(p,'w').write(json.dumps(s,indent=1 if '\n ' in raw else None))
    q=Image.new('RGBA',(420,700),(74,58,92,255)); x=20
    for o in ims: i=Image.fromarray(o).resize((o.shape[1]*10,o.shape[0]*10),0); q.alpha_composite(i,(x,10)); x+=i.width+40
    os.path.isdir('/tmp') and q.save('/tmp/w.png')
